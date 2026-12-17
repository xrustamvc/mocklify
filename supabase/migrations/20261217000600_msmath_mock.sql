-- Milliy sertifikat · Matematika: Full Mock (45 topshiriq, 150 daqiqa).
-- 1–32: yopiq test (A–D), 33–35: moslashtirish (A–F), 36–45: ochiq javobli, har biri a) va b) qismli.
-- Javoblar faqat serverda (exercise_answers) va shu yerda tekshiriladi. Ball: to'g'ri javoblar soni (55 dan),
-- rasmiy Rasch shkalasi bilan hisoblanmaydi.

-- Ochiq javob: o'quvchi ifoda yozadi, sayt uning son qiymatini hisoblab yuboradi: {"t": "7pi/3", "v": 7.3303...}.
-- Kalitdagi qiymat bilan juda kichik farq (1e-6 nisbiy) ichida bo'lsa to'g'ri.
create or replace function public._msm_part_ok(p_key jsonb, p_resp jsonb) returns boolean
language plpgsql immutable set search_path = '' as $$
declare v numeric; k numeric;
begin
  if p_key is null or p_resp is null or jsonb_typeof(p_resp) <> 'object' or jsonb_typeof(p_resp -> 'v') <> 'number' then return false; end if;
  v := (p_resp ->> 'v')::numeric; k := (p_key ->> 'v')::numeric;
  return abs(v - k) <= 0.000001 * greatest(1, abs(k));
exception when others then return false;
end $$;

-- Ro'yxat: chop etilgan mocklar va foydalanuvchining eng yaxshi natijasi
create or replace function public.msm_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(x order by x ->> 'date', (x ->> 'number')::int), '[]'::jsonb) from (
    select jsonb_build_object('id', e.id, 'number', e.number, 'label', e.scoring ->> 'label', 'title', e.title, 'duration', e.duration_min,
      'source', e.scoring ->> 'source', 'date', e.scoring ->> 'date', 'max', (e.scoring ->> 'max')::int,
      'best', (select max(overall) from public.mock_results m where m.user_id = auth.uid() and m.track = 'msmath' and m.number = e.number),
      'tries', (select count(*) from public.mock_results m where m.user_id = auth.uid() and m.track = 'msmath' and m.number = e.number)) x
    from public.exams e join public.tracks t on t.id = e.track_id
    where t.slug = 'milliy-sertifikat' and e.kind = 'mock' and e.section = 'math' and e.is_published and e.number is not null
      and exists (select 1 from public.exam_sections s join public.exam_items i on i.section_id = s.id where s.exam_id = e.id)) y;
$$;

-- Topshirish: p_answers = {exercise_id: "C"} yopiq/moslashtirish uchun, {exercise_id: [{"t","v"}, {"t","v"}]} ochiq uchun
create or replace function public.msm_mock_submit(p_exam uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); ex public.exams; att uuid; it record; resp jsonb; ok boolean; pts int; qk text;
  oks jsonb; k int; c_closed int := 0; c_match int := 0; c_open int := 0; mx int := 0; total int;
  results jsonb := '[]'::jsonb; first boolean; rw jsonb; sc jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into ex from public.exams where id = p_exam and is_published and kind = 'mock' and section = 'math';
  if not found or not exists (select 1 from public.tracks where id = ex.track_id and slug = 'milliy-sertifikat') then
    raise exception 'exam not available';
  end if;
  p_answers := coalesce(p_answers, '{}'::jsonb);
  if pg_column_size(p_answers) > 20000 then raise exception 'answers_too_big'; end if;

  insert into public.attempts (user_id, exam_id, status) values (uid, p_exam, 'in_progress') returning id into att;
  for it in
    select i.exercise_id, i.points, e.content, a.answer, a.explanation
    from public.exam_sections s join public.exam_items i on i.section_id = s.id
    join public.exercises e on e.id = i.exercise_id join public.exercise_answers a on a.exercise_id = e.id
    where s.exam_id = p_exam order by s.sort_order, i.sort_order
  loop
    resp := p_answers -> it.exercise_id::text;
    qk := it.content ->> 'kind';
    mx := mx + it.points::int;
    if qk = 'open' then
      oks := '[]'::jsonb; pts := 0;
      for k in 0 .. jsonb_array_length(it.answer -> 'parts') - 1 loop
        ok := jsonb_typeof(resp) = 'array' and public._msm_part_ok(it.answer -> 'parts' -> k, resp -> k);
        oks := oks || to_jsonb(ok);
        if ok then pts := pts + 1; end if;
      end loop;
      c_open := c_open + pts;
      ok := pts = jsonb_array_length(it.answer -> 'parts');
      results := results || jsonb_build_object('exercise_id', it.exercise_id, 'n', it.content -> 'n', 'kind', qk,
        'correct', ok, 'parts', oks, 'response', resp,
        'correct_answer', (select jsonb_agg(p -> 'tex') from jsonb_array_elements(it.answer -> 'parts') p),
        'explanation', it.explanation);
    else
      ok := resp is not null and jsonb_typeof(resp) = 'string' and upper(trim(resp #>> '{}')) = upper(it.answer ->> 'value');
      pts := case when ok then 1 else 0 end;
      if ok then if qk = 'match' then c_match := c_match + 1; else c_closed := c_closed + 1; end if; end if;
      results := results || jsonb_build_object('exercise_id', it.exercise_id, 'n', it.content -> 'n', 'kind', qk,
        'correct', ok, 'response', resp, 'correct_answer', it.answer -> 'value', 'explanation', it.explanation);
    end if;
    insert into public.attempt_answers (attempt_id, exercise_id, response, is_correct, points)
    values (att, it.exercise_id, coalesce(resp, 'null'::jsonb), ok, pts);
  end loop;
  if mx = 0 then raise exception 'exam has no questions'; end if;

  total := c_closed + c_match + c_open;
  update public.attempts set status = 'graded', submitted_at = now(), raw_score = total, max_score = mx, scaled_score = total::text where id = att;
  sc := jsonb_build_object('closed', c_closed, 'match', c_match, 'open', c_open, 'total', total, 'max', mx);
  select not exists (select 1 from public.mock_results where user_id = uid and track = 'msmath' and number = ex.number) into first;
  rw := public._mock_reward(uid, 'msmath/' || ex.number, total::numeric / mx, first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, 'msmath', ex.number, sc, total, (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  return jsonb_build_object('attempt_id', att, 'scores', sc, 'total', total, 'max', mx, 'first', first,
    'xp', rw -> 'xp', 'gems', rw -> 'gems', 'results', results);
end $$;

-- Import (faqat admin). p: {"n", "label", "title", "duration", "source", "date", "items": [{"type", "prompt", "points", "content", "answer", "expl"}]}
-- expl — manbadagi yechim (bo'lsa); natijada javob bilan birga ko'rsatiladi.
-- supabase/content/msmock/build_msmock.py shu formatni supabase/content/msmock_import.json ga yozadi.
create or replace function public.import_msm_mock(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare v_track uuid; v_exam uuid; sec uuid; ex uuid; num int := 0; x jsonb; key text; mx int := 0;
begin
  select id into v_track from public.tracks where slug = 'milliy-sertifikat';
  key := 'msmath/mock/' || (p->>'n');
  select coalesce(sum(coalesce((i->>'points')::int, 1)), 0) into mx from jsonb_array_elements(p->'items') i;
  select e.id into v_exam from public.exams e
   where e.track_id = v_track and e.kind = 'mock' and e.section = 'math' and e.number = (p->>'n')::int;
  if v_exam is null then
    insert into public.exams (track_id, kind, title, duration_min, is_published, is_premium, section, number, scoring)
    values (v_track, 'mock', p->>'title', (p->>'duration')::int, true, false, 'math', (p->>'n')::int,
            jsonb_build_object('source', p->>'source', 'date', p->>'date', 'label', p->>'label', 'max', mx))
    returning id into v_exam;
  else
    update public.exams set title = p->>'title', duration_min = (p->>'duration')::int, is_published = true,
      scoring = jsonb_build_object('source', p->>'source', 'date', p->>'date', 'label', p->>'label', 'max', mx) where id = v_exam;
  end if;
  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like key || '/%';
  insert into public.exam_sections (exam_id, title, sort_order, content)
  values (v_exam, p->>'title', 1, jsonb_build_object('format', 'msmath', 'source', p->>'source', 'date', p->>'date'))
  returning id into sec;
  for x in select * from jsonb_array_elements(p->'items') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order)
    values ((x->>'type')::public.exercise_type, x->>'prompt', (x->'content') || jsonb_build_object('source_key', key || '/' || num),
            'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers (exercise_id, answer, explanation) values (ex, x->'answer', nullif(x->>'expl', ''));
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, coalesce((x->>'points')::int, 1));
  end loop;
  return num;
end $$;

revoke execute on function public.import_msm_mock(jsonb) from public, anon, authenticated;
revoke execute on function public._msm_part_ok(jsonb, jsonb) from public, anon, authenticated;
revoke execute on function public.msm_mocks(), public.msm_mock_submit(uuid, jsonb) from public, anon;
grant execute on function public.msm_mocks(), public.msm_mock_submit(uuid, jsonb) to authenticated;
