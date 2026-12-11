-- Writing testini import qilish: {"n":3,"t1":{"prompt":"...","chart":{...}},"t2":{"prompt":"..."}}
create or replace function public.import_writing_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare v_exam uuid; sec uuid; ex uuid; k int;
begin
  select e.id into v_exam from public.exams e join public.tracks t on t.id = e.track_id
   where t.slug = 'ielts' and e.kind = 'practice' and e.section = 'writing' and e.number = (p->>'n')::int;
  if v_exam is null then raise exception 'writing exam % not found', p->>'n'; end if;

  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like 'writing/' || (p->>'n') || '/%';

  for k in 1..2 loop
    insert into public.exam_sections (exam_id, title, sort_order, content)
    values (v_exam, 'Task ' || k, k, jsonb_build_object('task', k)) returning id into sec;
    insert into public.exercises (type, prompt, content, status, source, sort_order)
    values ('essay', p->('t' || k)->>'prompt',
            jsonb_build_object('source_key', 'writing/' || (p->>'n') || '/' || k, 'task', k,
                               'min_words', case when k = 1 then 150 else 250 end,
                               'minutes', case when k = 1 then 20 else 40 end,
                               'chart', p->('t' || k)->'chart'),
            'approved', 'manual', k) returning id into ex;
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, 1, 1);
  end loop;
  return 2;
end $$;
revoke execute on function public.import_writing_test(jsonb) from public, anon, authenticated;

-- Writing'ni topshirish: matnlar saqlanadi (baholash keyinroq AI orqali), har bir yozilgan topshiriq uchun 10 XP
create or replace function public.submit_writing(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); att uuid; it record; txt text; done int := 0; gained int;
  prof public.profiles; today date := (now() at time zone 'Asia/Tashkent')::date;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.exams where id = p_exam_id and is_published and section = 'writing') then
    raise exception 'exam not available';
  end if;

  insert into public.attempts (user_id, exam_id, status, submitted_at)
  values (uid, p_exam_id, 'submitted', now()) returning id into att;

  for it in
    select i.exercise_id from public.exam_sections s join public.exam_items i on i.section_id = s.id
    where s.exam_id = p_exam_id order by s.sort_order
  loop
    txt := left(coalesce(p_answers ->> it.exercise_id::text, ''), 20000);
    insert into public.attempt_answers (attempt_id, exercise_id, response) values (att, it.exercise_id, to_jsonb(txt));
    if length(trim(txt)) > 0 then done := done + 1; end if;
  end loop;

  gained := done * 10;
  select * into prof from public.profiles where id = uid for update;
  update public.profiles set
    xp = xp + gained,
    streak_days = case when prof.last_active_on = today then prof.streak_days
                       when prof.last_active_on = today - 1 then prof.streak_days + 1 else 1 end,
    last_active_on = today
  where id = uid;
  if gained > 0 then insert into public.xp_events (user_id, amount, reason) values (uid, gained, 'writing_submit'); end if;

  return jsonb_build_object('attempt_id', att, 'tasks_done', done, 'xp', gained);
end $$;
revoke execute on function public.submit_writing(uuid, jsonb) from public, anon;
grant execute on function public.submit_writing(uuid, jsonb) to authenticated;
