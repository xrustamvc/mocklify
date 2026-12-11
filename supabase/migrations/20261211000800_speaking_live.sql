-- Speaking (jonli AI imtihonchi): audio saqlanmaydi, har javob uchun gapirilgan vaqt va matn saqlanadi.
-- p_answers = {exercise_id: {"sec": 23, "transcript": "..."}}. 2+ soniya gapirilgan javob hisoblanadi, har biri 3 XP.
create or replace function public.submit_speaking_live(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); att uuid; it record; a jsonb; sec int; txt text; done int := 0; gained int;
  prof public.profiles; today date := (now() at time zone 'Asia/Tashkent')::date;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.exams where id = p_exam_id and is_published and section = 'speaking') then
    raise exception 'exam not available';
  end if;

  insert into public.attempts (user_id, exam_id, status, submitted_at)
  values (uid, p_exam_id, 'submitted', now()) returning id into att;

  for it in
    select i.exercise_id from public.exam_sections s join public.exam_items i on i.section_id = s.id
    where s.exam_id = p_exam_id order by i.sort_order
  loop
    a := p_answers -> it.exercise_id::text;
    sec := least(greatest(coalesce((a ->> 'sec')::int, 0), 0), 300);
    txt := left(coalesce(a ->> 'transcript', ''), 5000);
    insert into public.attempt_answers (attempt_id, exercise_id, response)
    values (att, it.exercise_id, jsonb_build_object('sec', sec, 'transcript', txt));
    if sec >= 2 then done := done + 1; end if;
  end loop;

  gained := done * 3;
  select * into prof from public.profiles where id = uid for update;
  update public.profiles set
    xp = xp + gained,
    streak_days = case when prof.last_active_on = today then prof.streak_days
                       when prof.last_active_on = today - 1 then prof.streak_days + 1 else 1 end,
    last_active_on = today
  where id = uid;
  if gained > 0 then insert into public.xp_events (user_id, amount, reason) values (uid, gained, 'speaking_submit'); end if;

  return jsonb_build_object('attempt_id', att, 'answered', done, 'xp', gained);
end $$;
revoke execute on function public.submit_speaking_live(uuid, jsonb) from public, anon;
grant execute on function public.submit_speaking_live(uuid, jsonb) to authenticated;
