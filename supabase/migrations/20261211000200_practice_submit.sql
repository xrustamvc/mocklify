-- Bo'lim matni (Reading passage, Listening transkripti va h.k.)
alter table public.exam_sections add column content jsonb not null default '{}';

-- IELTS Academic Reading / Listening: 40 talik xom ball → band
create or replace function public.ielts_band_40(raw40 numeric) returns numeric
language sql immutable set search_path = '' as $$
  select case
    when raw40 >= 39 then 9.0 when raw40 >= 37 then 8.5 when raw40 >= 35 then 8.0
    when raw40 >= 33 then 7.5 when raw40 >= 30 then 7.0 when raw40 >= 27 then 6.5
    when raw40 >= 23 then 6.0 when raw40 >= 19 then 5.5 when raw40 >= 15 then 5.0
    when raw40 >= 13 then 4.5 when raw40 >= 10 then 4.0 when raw40 >= 8 then 3.5
    when raw40 >= 6 then 3.0 when raw40 >= 4 then 2.5 else 2.0 end;
$$;

-- Testni topshirish: javoblar serverda tekshiriladi, natija saqlanadi, XP beriladi.
-- p_answers: {"<exercise_id>": <javob>, ...}
create or replace function public.submit_practice(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid     uuid := auth.uid();
  ex      public.exams;
  att     uuid;
  it      record;
  resp    jsonb;
  ok      boolean;
  raw     numeric := 0;
  maxp    numeric := 0;
  band    numeric;
  results jsonb := '[]'::jsonb;
  gained  int;
  prof    public.profiles;
  today   date := (now() at time zone 'Asia/Tashkent')::date;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into ex from public.exams where id = p_exam_id and is_published;
  if not found then raise exception 'exam not available'; end if;

  insert into public.attempts (user_id, exam_id, status) values (uid, p_exam_id, 'in_progress') returning id into att;

  for it in
    select i.exercise_id, i.points, e.type, a.answer, a.explanation
    from public.exam_sections s
    join public.exam_items i on i.section_id = s.id
    join public.exercises e on e.id = i.exercise_id
    left join public.exercise_answers a on a.exercise_id = e.id
    where s.exam_id = p_exam_id
    order by s.sort_order, i.sort_order
  loop
    resp := p_answers -> it.exercise_id::text;
    maxp := maxp + it.points;
    if resp is null or resp = 'null'::jsonb or resp = '""'::jsonb then
      ok := false;
    elsif it.answer ? 'accepted' then
      ok := exists (select 1 from jsonb_array_elements(it.answer -> 'accepted') x
                    where public.normalize_answer(x) = public.normalize_answer(resp));
    else
      ok := public.normalize_answer(it.answer -> 'value') = public.normalize_answer(resp);
    end if;
    if ok then raw := raw + it.points; end if;

    insert into public.attempt_answers (attempt_id, exercise_id, response, is_correct, points)
    values (att, it.exercise_id, coalesce(resp, 'null'::jsonb), ok, case when ok then it.points else 0 end);

    results := results || jsonb_build_object('exercise_id', it.exercise_id, 'correct', ok, 'response', resp,
                 'correct_answer', it.answer -> 'value', 'explanation', it.explanation);
  end loop;

  if maxp = 0 then raise exception 'exam has no questions'; end if;
  band := public.ielts_band_40(round(raw / maxp * 40));

  update public.attempts set status = 'graded', submitted_at = now(), raw_score = raw, max_score = maxp,
         scaled_score = to_char(band, 'FM9.0')
   where id = att;

  -- XP: har bir to'g'ri javob uchun 2 XP, streak yangilanadi
  gained := (raw * 2)::int;
  select * into prof from public.profiles where id = uid for update;
  update public.profiles set
    xp = xp + gained,
    streak_days = case when prof.last_active_on = today then prof.streak_days
                       when prof.last_active_on = today - 1 then prof.streak_days + 1 else 1 end,
    last_active_on = today
  where id = uid;
  if gained > 0 then insert into public.xp_events (user_id, amount, reason) values (uid, gained, 'practice_submit'); end if;

  return jsonb_build_object('attempt_id', att, 'raw', raw, 'max', maxp, 'band', band, 'xp', gained, 'results', results);
end $$;

revoke execute on function public.submit_practice(uuid, jsonb) from public, anon;
grant execute on function public.submit_practice(uuid, jsonb) to authenticated;
revoke execute on function public.ielts_band_40(numeric) from public, anon;
