-- CEFR (Multilevel) workspace: profil sozlamasi, 75 ballik shkala, umumiy test importi.

-- 1) Workspace: IELTS yoki CEFR. Profilda tanlanadi.
alter table public.profiles add column if not exists workspace text not null default 'ielts' check (workspace in ('ielts', 'cefr'));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;
revoke execute on function public.set_workspace(text) from public, anon;
grant execute on function public.set_workspace(text) to authenticated;

-- Onboardingda CEFR sertifikatini tanlaganlar uchun boshlang'ich workspace
update public.profiles set workspace = 'cefr'
 where workspace = 'ielts' and onboarding_answers ->> 'cert' = 'cefr';

-- 2) Multilevel 75 ballik shkala (Listening/Reading, 35 savol). Chegaralar: B1 38, B2 51, C1 65.
-- To'g'ri javoblar: 10 → 38, 18 → 51, 28 → 65, 35 → 75; oraliqlar chiziqli.
create or replace function public.cefr_score(p_raw numeric, p_max numeric) returns int
language sql immutable set search_path = '' as $$
  with x as (select case when p_max > 0 then p_raw / p_max * 35 else 0 end v)
  select round(case
    when v <= 10 then v * 3.8
    when v <= 18 then 38 + (v - 10) * 13 / 8.0
    when v <= 28 then 51 + (v - 18) * 14 / 10.0
    else 65 + (v - 28) * 10 / 7.0 end)::int from x;
$$;

create or replace function public.cefr_level(p_score numeric) returns text
language sql immutable set search_path = '' as $$
  select case when p_score >= 65 then 'C1' when p_score >= 51 then 'B2' when p_score >= 38 then 'B1' else 'B1 dan past' end;
$$;

-- 3) Testlarni topshirish: CEFR testlari 75 ballik shkalada baholanadi
create or replace function public.submit_practice(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); ex public.exams; att uuid; it record; resp jsonb; ok boolean; trk text;
  raw numeric := 0; maxp numeric := 0; band numeric; results jsonb := '[]'::jsonb; rw jsonb; lvl text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into ex from public.exams where id = p_exam_id and is_published;
  if not found then raise exception 'exam not available'; end if;
  select slug into trk from public.tracks where id = ex.track_id;

  insert into public.attempts (user_id, exam_id, status) values (uid, p_exam_id, 'in_progress') returning id into att;
  for it in
    select i.exercise_id, i.points, e.type, a.answer, a.explanation
    from public.exam_sections s join public.exam_items i on i.section_id = s.id
    join public.exercises e on e.id = i.exercise_id left join public.exercise_answers a on a.exercise_id = e.id
    where s.exam_id = p_exam_id order by s.sort_order, i.sort_order
  loop
    resp := p_answers -> it.exercise_id::text;
    maxp := maxp + it.points;
    if resp is null or resp = 'null'::jsonb or resp = '""'::jsonb then ok := false;
    elsif it.answer ? 'accepted' then
      ok := exists (select 1 from jsonb_array_elements(it.answer -> 'accepted') x where public.normalize_answer(x) = public.normalize_answer(resp));
    else ok := public.normalize_answer(it.answer -> 'value') = public.normalize_answer(resp);
    end if;
    if ok then raw := raw + it.points; end if;
    insert into public.attempt_answers (attempt_id, exercise_id, response, is_correct, points)
    values (att, it.exercise_id, coalesce(resp, 'null'::jsonb), ok, case when ok then it.points else 0 end);
    results := results || jsonb_build_object('exercise_id', it.exercise_id, 'correct', ok, 'response', resp,
                 'correct_answer', it.answer -> 'value', 'explanation', it.explanation);
  end loop;

  if maxp = 0 then raise exception 'exam has no questions'; end if;
  if trk = 'cefr' then
    band := public.cefr_score(raw, maxp); lvl := public.cefr_level(band);
    update public.attempts set status = 'graded', submitted_at = now(), raw_score = raw, max_score = maxp, scaled_score = band::text where id = att;
  else
    band := public.ielts_band_40(round(raw / maxp * 40));
    update public.attempts set status = 'graded', submitted_at = now(), raw_score = raw, max_score = maxp, scaled_score = to_char(band, 'FM9.0') where id = att;
  end if;

  rw := public._practice_reward(uid, p_exam_id, att, raw / maxp, 30, 'practice_submit');
  return jsonb_build_object('attempt_id', att, 'raw', raw, 'max', maxp, 'band', band, 'scale', case when trk = 'cefr' then 'cefr' else 'ielts' end,
    'level', lvl, 'xp', rw -> 'xp', 'gems', rw -> 'gems', 'results', results);
end $$;

-- 4) Umumiy import (faqat admin/postgres). p:
-- {"section","n","title","level","duration","content":{...mijoz uchun...},"scripts":[...],
--  "items":[{"type","prompt","content":{...},"answer":{"value","accepted"},"expl"}]}
create or replace function public.import_cefr_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare v_track uuid; v_exam uuid; sec uuid; ex uuid; num int := 0; x jsonb; key text;
begin
  select id into v_track from public.tracks where slug = 'cefr';
  key := 'cefr/' || (p->>'section') || '/' || (p->>'n');
  select e.id into v_exam from public.exams e
   where e.track_id = v_track and e.kind = 'practice' and e.section = (p->>'section')::public.ielts_section and e.number = (p->>'n')::int;
  if v_exam is null then
    insert into public.exams (track_id, kind, title, duration_min, is_published, is_premium, section, level, number)
    values (v_track, 'practice', p->>'title', (p->>'duration')::int, true, false, (p->>'section')::public.ielts_section, p->>'level', (p->>'n')::int)
    returning id into v_exam;
  else
    update public.exams set title = p->>'title', duration_min = (p->>'duration')::int, level = p->>'level', is_published = true where id = v_exam;
  end if;

  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like key || '/%';
  insert into public.exam_sections (exam_id, title, sort_order, content)
  values (v_exam, initcap(p->>'section'), 1, p->'content') returning id into sec;
  if p ? 'scripts' then
    insert into public.listening_scripts (section_id, part, script)
    select sec, (s->>'part')::int, s->'script' from jsonb_array_elements(p->'scripts') s;
  end if;

  for x in select * from jsonb_array_elements(p->'items') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order)
    values ((x->>'type')::public.exercise_type, x->>'prompt', (x->'content') || jsonb_build_object('source_key', key || '/' || num, 'number', num),
            'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, x->'answer', x->>'expl');
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;
  return num;
end $$;
revoke execute on function public.import_cefr_test(jsonb) from public, anon, authenticated;
