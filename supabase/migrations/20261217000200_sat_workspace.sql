-- SAT workspace: Digital SAT ko'rinishidagi testlar.
-- Har bir test (bo'lim + raqam) uchta moduldan iborat: 1-modul (sort_order 1), 2-modul oson (2) va 2-modul qiyin (3).
-- 1-modul natijasiga qarab server 2-modulni tanlaydi (moslashuvchan). Ball: 200–800 har bo'limga, jami 400–1600.

-- 1) Workspace
alter table public.profiles drop constraint if exists profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check check (workspace in ('ielts', 'cefr', 'sat'));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

update public.profiles set workspace = 'sat'
 where workspace = 'ielts' and onboarding_answers ->> 'cert' = 'sat';

-- 'sat' yo'nalishi (tracks) allaqachon mavjud

-- 2) Ilova sozlamalari (ochiq kalitlar, masalan Desmos API key — u brauzerda ishlatiladi)
create table if not exists public.app_config (key text primary key, value text not null);
alter table public.app_config enable row level security;
drop policy if exists "config: hamma o'qiydi" on public.app_config;
create policy "config: hamma o'qiydi" on public.app_config for select to authenticated using (true);
grant select on public.app_config to authenticated;

-- 3) Javobni tekshirish: harf (A–D) yoki son (kasr/o'nli kasr teng bo'lsa to'g'ri)
create or replace function public._sat_num(t text) returns numeric
language plpgsql immutable set search_path = '' as $$
declare s text := replace(replace(trim(coalesce(t, '')), ' ', ''), ',', ''); p text[];
begin
  if s = '' then return null; end if;
  if s ~ '^-?\d+/\d+$' then p := string_to_array(s, '/'); if p[2]::numeric = 0 then return null; end if; return p[1]::numeric / p[2]::numeric; end if;
  if s ~ '^-?(\d+\.?\d*|\.\d+)$' then return s::numeric; end if;
  return null;
exception when others then return null;
end $$;

create or replace function public._sat_ok(p_answer jsonb, p_resp jsonb) returns boolean
language plpgsql immutable set search_path = '' as $$
declare r text; v numeric; a jsonb;
begin
  if p_resp is null or jsonb_typeof(p_resp) <> 'string' then return false; end if;
  r := trim(p_resp #>> '{}');
  if r = '' then return false; end if;
  if p_answer ? 'value' then return upper(r) = upper(p_answer ->> 'value'); end if;
  v := public._sat_num(r);
  for a in select * from jsonb_array_elements(coalesce(p_answer -> 'accepted', '[]'::jsonb)) loop
    if lower(replace(r, ' ', '')) = lower(replace(a #>> '{}', ' ', '')) then return true; end if;
    if v is not null and public._sat_num(a #>> '{}') is not null and abs(v - public._sat_num(a #>> '{}')) < 0.0005 then return true; end if;
  end loop;
  return false;
end $$;

-- 4) Ball: 1-modul + tanlangan 2-modul. Qiyin yo'l 800 gacha, oson yo'l ~640 gacha.
create or replace function public.sat_scale(p_correct numeric, p_total numeric, p_hard boolean) returns int
language sql immutable set search_path = '' as $$
  select (round(case when p_total <= 0 then 200
    when p_hard then 330 + p_correct / p_total * 470
    else 200 + p_correct / p_total * 440 end / 10) * 10)::int
$$;

-- Modul savollari bo'yicha to'g'ri javoblar soni
create or replace function public._sat_module_correct(p_exam uuid, p_sort int, p_answers jsonb) returns int
language sql stable security definer set search_path = '' as $$
  select count(*)::int from public.exam_sections s join public.exam_items i on i.section_id = s.id
  join public.exercise_answers a on a.exercise_id = i.exercise_id
  where s.exam_id = p_exam and s.sort_order = p_sort and public._sat_ok(a.answer, p_answers -> i.exercise_id::text)
$$;
create or replace function public._sat_module_total(p_exam uuid, p_sort int) returns int
language sql stable security definer set search_path = '' as $$
  select count(*)::int from public.exam_sections s join public.exam_items i on i.section_id = s.id where s.exam_id = p_exam and s.sort_order = p_sort
$$;

-- 1-modul tugagach: qaysi 2-modul? (60% va undan ko'p — qiyin)
create or replace function public.sat_route(p_exam uuid, p_answers jsonb) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare c int; n int;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  c := public._sat_module_correct(p_exam, 1, coalesce(p_answers, '{}'::jsonb)); n := public._sat_module_total(p_exam, 1);
  if n = 0 then raise exception 'exam has no questions'; end if;
  return jsonb_build_object('hard', c >= ceil(n * 0.6), 'module', case when c >= ceil(n * 0.6) then 3 else 2 end);
end $$;

-- Bo'limni topshirish (ikkala modul javoblari). Yo'l serverda qaytadan hisoblanadi.
create or replace function public.sat_submit(p_exam uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); ex public.exams; trk text; att uuid; hard boolean; m2 int; it record; resp jsonb; ok boolean;
  c int := 0; n int := 0; c1 int := 0; c2 int := 0; score int; results jsonb := '[]'::jsonb; rw jsonb; dom jsonb := '{}'::jsonb; d text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into ex from public.exams where id = p_exam and is_published;
  if not found then raise exception 'exam not available'; end if;
  select slug into trk from public.tracks where id = ex.track_id;
  if trk <> 'sat' then raise exception 'not a sat exam'; end if;
  p_answers := coalesce(p_answers, '{}'::jsonb);
  hard := (public.sat_route(p_exam, p_answers) ->> 'hard')::boolean;
  m2 := case when hard then 3 else 2 end;

  insert into public.attempts (user_id, exam_id, status) values (uid, p_exam, 'in_progress') returning id into att;
  for it in
    select s.sort_order sec, i.exercise_id, e.content, a.answer, a.explanation
    from public.exam_sections s join public.exam_items i on i.section_id = s.id
    join public.exercises e on e.id = i.exercise_id join public.exercise_answers a on a.exercise_id = e.id
    where s.exam_id = p_exam and s.sort_order in (1, m2) order by s.sort_order, i.sort_order
  loop
    resp := p_answers -> it.exercise_id::text;
    ok := public._sat_ok(it.answer, resp);
    n := n + 1;
    if ok then c := c + 1; if it.sec = 1 then c1 := c1 + 1; else c2 := c2 + 1; end if; end if;
    d := coalesce(it.content ->> 'domain', 'other');
    dom := jsonb_set(dom, array[d], jsonb_build_object(
      'n', coalesce((dom #>> array[d, 'n'])::int, 0) + 1, 'c', coalesce((dom #>> array[d, 'c'])::int, 0) + case when ok then 1 else 0 end));
    insert into public.attempt_answers (attempt_id, exercise_id, response, is_correct, points)
    values (att, it.exercise_id, coalesce(resp, 'null'::jsonb), ok, case when ok then 1 else 0 end);
    results := results || jsonb_build_object('exercise_id', it.exercise_id, 'module', case when it.sec = 1 then 1 else 2 end, 'correct', ok,
      'response', resp, 'correct_answer', coalesce(it.answer -> 'value', it.answer -> 'accepted' -> 0), 'explanation', it.explanation);
  end loop;
  if n = 0 then raise exception 'exam has no questions'; end if;

  score := public.sat_scale(c, n, hard);
  update public.attempts set status = 'graded', submitted_at = now(), raw_score = c, max_score = n, scaled_score = score::text where id = att;
  rw := public._practice_reward(uid, p_exam, att, (score - 200) / 600.0, 30, 'practice_submit');
  return jsonb_build_object('attempt_id', att, 'score', score, 'raw', c, 'max', n, 'm1', c1, 'm2', c2, 'hard', hard,
    'domains', dom, 'xp', rw -> 'xp', 'gems', rw -> 'gems', 'results', results);
end $$;

-- 5) Full Mock: bir xil raqamdagi R&W va Math
create or replace function public.sat_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  with ex as (
    select e.number, e.section::text sec, e.id, e.title from public.exams e join public.tracks t on t.id = e.track_id
    where t.slug = 'sat' and e.kind = 'practice' and e.is_published and e.number is not null
      and exists (select 1 from public.exam_sections s join public.exam_items i on i.section_id = s.id where s.exam_id = e.id))
  select coalesce(jsonb_agg(x order by (x ->> 'number')::int), '[]'::jsonb) from (
    select jsonb_build_object('number', number,
      'exams', jsonb_object_agg(sec, jsonb_build_object('id', id, 'title', title)),
      'best', (select max(overall) from public.mock_results m where m.user_id = auth.uid() and m.track = 'sat' and m.number = ex.number),
      'tries', (select count(*) from public.mock_results m where m.user_id = auth.uid() and m.track = 'sat' and m.number = ex.number)) x
    from ex group by number having count(distinct sec) = 2) y;
$$;

create or replace function public.finish_sat_mock(p_number int, p_attempts uuid[]) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); r record; sc jsonb := '{}'::jsonb; total int; first boolean; rw jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  for r in
    select e.section::text sec, a.scaled_score from public.attempts a join public.exams e on e.id = a.exam_id join public.tracks t on t.id = e.track_id
    where a.id = any(p_attempts) and a.user_id = uid and t.slug = 'sat' and e.number = p_number and a.status = 'graded'
      and a.started_at > now() - interval '5 hours'
  loop
    sc := sc || jsonb_build_object(r.sec, nullif(r.scaled_score, '')::int);
  end loop;
  if not (sc ? 'rw' and sc ? 'math') then raise exception 'mock_incomplete'; end if;
  total := (sc ->> 'rw')::int + (sc ->> 'math')::int;
  select not exists (select 1 from public.mock_results where user_id = uid and track = 'sat' and number = p_number) into first;
  rw := public._mock_reward(uid, 'sat/' || p_number, (total - 400) / 1200.0, first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, 'sat', p_number, sc, total, (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  return jsonb_build_object('scores', sc, 'overall', total, 'xp', rw -> 'xp', 'gems', rw -> 'gems', 'first', first);
end $$;

-- 6) Import (faqat admin). p: {"section": "rw"|"math", "n", "title", "duration", "modules": [{"sort": 1|2|3, "title", "time", "items": [...]}]}
-- item: {"type": "multiple_choice"|"numeric", "prompt", "content": {...}, "answer": {"value"} | {"accepted": [...]}, "expl"}
create or replace function public.import_sat_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare v_track uuid; v_exam uuid; sec uuid; ex uuid; num int := 0; m jsonb; x jsonb; key text; k int;
begin
  select id into v_track from public.tracks where slug = 'sat';
  key := 'sat/' || (p->>'section') || '/' || (p->>'n');
  select e.id into v_exam from public.exams e
   where e.track_id = v_track and e.kind = 'practice' and e.section = (p->>'section')::public.ielts_section and e.number = (p->>'n')::int;
  if v_exam is null then
    insert into public.exams (track_id, kind, title, duration_min, is_published, is_premium, section, number)
    values (v_track, 'practice', p->>'title', (p->>'duration')::int, true, false, (p->>'section')::public.ielts_section, (p->>'n')::int)
    returning id into v_exam;
  else
    update public.exams set title = p->>'title', duration_min = (p->>'duration')::int, is_published = true where id = v_exam;
  end if;
  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like key || '/%';
  for m in select * from jsonb_array_elements(p->'modules') loop
    insert into public.exam_sections (exam_id, title, sort_order, content)
    values (v_exam, m->>'title', (m->>'sort')::int, jsonb_build_object('format', 'sat', 'module', m->'sort', 'time', m->'time', 'section', p->'section'))
    returning id into sec;
    k := 0;
    for x in select * from jsonb_array_elements(m->'items') loop
      num := num + 1; k := k + 1;
      insert into public.exercises (type, prompt, content, status, source, sort_order)
      values ((x->>'type')::public.exercise_type, x->>'prompt', (x->'content') || jsonb_build_object('source_key', key || '/' || num, 'number', k),
              'approved', 'manual', k) returning id into ex;
      insert into public.exercise_answers values (ex, x->'answer', x->>'expl');
      insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, k, 1);
    end loop;
  end loop;
  return num;
end $$;

revoke execute on function public.import_sat_test(jsonb) from public, anon, authenticated;
revoke execute on function public._sat_module_correct(uuid, int, jsonb), public._sat_module_total(uuid, int) from public, anon, authenticated;
revoke execute on function public.sat_route(uuid, jsonb), public.sat_submit(uuid, jsonb), public.sat_mocks(), public.finish_sat_mock(int, uuid[]) from public, anon;
grant execute on function public.sat_route(uuid, jsonb), public.sat_submit(uuid, jsonb), public.sat_mocks(), public.finish_sat_mock(int, uuid[]) to authenticated;
