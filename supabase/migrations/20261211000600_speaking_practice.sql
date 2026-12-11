-- IELTS Speaking: import, yozuvlar uchun xususiy storage bucket va topshirish.
-- p: {"n","title","audio","p1":{topic,qs[]},"p2":{card,bullets[],explain},"p3":{topic,qs[]}}
create or replace function public.import_speaking_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare v_exam uuid; sec uuid; num int := 0; q jsonb; i int;
begin
  select e.id into v_exam from public.exams e join public.tracks t on t.id = e.track_id
   where t.slug = 'ielts' and e.kind = 'practice' and e.section = 'speaking' and e.number = (p->>'n')::int;
  if v_exam is null then raise exception 'speaking exam % not found', p->>'n'; end if;

  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like 'speaking/' || (p->>'n') || '/%';

  insert into public.exam_sections (exam_id, title, sort_order, content)
  values (v_exam, 'Speaking', 1, jsonb_build_object('title', p->>'title', 'audio', p->>'audio',
          'p1_topic', p->'p1'->>'topic', 'p3_topic', p->'p3'->>'topic'))
  returning id into sec;

  i := 0;
  for q in select * from jsonb_array_elements(p->'p1'->'qs') loop
    i := i + 1; num := num + 1;
    perform public._speaking_item(sec, num, q #>> '{}', jsonb_build_object('part', 1, 'key', 'p1-' || i,
            'source_key', 'speaking/' || (p->>'n') || '/' || num, 'max_sec', 45));
  end loop;

  num := num + 1;
  perform public._speaking_item(sec, num, p->'p2'->>'card', jsonb_build_object('part', 2, 'key', 'p2-intro',
          'bullets', p->'p2'->'bullets', 'explain', p->'p2'->>'explain', 'prep_sec', 60, 'max_sec', 120,
          'source_key', 'speaking/' || (p->>'n') || '/' || num));

  i := 0;
  for q in select * from jsonb_array_elements(p->'p3'->'qs') loop
    i := i + 1; num := num + 1;
    perform public._speaking_item(sec, num, q #>> '{}', jsonb_build_object('part', 3, 'key', 'p3-' || i,
            'source_key', 'speaking/' || (p->>'n') || '/' || num, 'max_sec', 75));
  end loop;
  return num;
end $$;

create or replace function public._speaking_item(sec uuid, num int, prompt text, c jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare ex uuid;
begin
  insert into public.exercises (type, prompt, content, status, source, sort_order)
  values ('speak', prompt, c || jsonb_build_object('number', num), 'approved', 'manual', num) returning id into ex;
  insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
end $$;
revoke execute on function public.import_speaking_test(jsonb) from public, anon, authenticated;
revoke execute on function public._speaking_item(uuid, int, text, jsonb) from public, anon, authenticated;

-- Yozuvlar: speaking/{user_id}/{attempt}/{n}.webm — har kim faqat o'z papkasini ko'radi.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('speaking', 'speaking', false, 10485760, array['audio/webm', 'audio/ogg', 'audio/mp4', 'audio/mpeg', 'audio/wav'])
on conflict (id) do nothing;

create policy "speaking: own upload" on storage.objects for insert to authenticated
  with check (bucket_id = 'speaking' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy "speaking: own read" on storage.objects for select to authenticated
  using (bucket_id = 'speaking' and ((storage.foldername(name))[1] = (select auth.uid())::text or (select public.is_admin())));
create policy "speaking: own delete" on storage.objects for delete to authenticated
  using (bucket_id = 'speaking' and (storage.foldername(name))[1] = (select auth.uid())::text);

-- Topshirish: p_answers = {exercise_id: "storage/path"}. Har bir yozilgan javob uchun 3 XP.
create or replace function public.submit_speaking(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); att uuid; it record; path text; done int := 0; gained int;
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
    path := p_answers ->> it.exercise_id::text;
    -- faqat o'z papkasidagi yo'l qabul qilinadi
    if path is not null and split_part(path, '/', 1) <> uid::text then path := null; end if;
    insert into public.attempt_answers (attempt_id, exercise_id, response)
    values (att, it.exercise_id, jsonb_build_object('audio', path));
    if path is not null then done := done + 1; end if;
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
revoke execute on function public.submit_speaking(uuid, jsonb) from public, anon;
grant execute on function public.submit_speaking(uuid, jsonb) to authenticated;
