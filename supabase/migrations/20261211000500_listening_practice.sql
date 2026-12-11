-- IELTS Listening: import va transcript. Transcript faqat test topshirilgandan keyin ochiladi.
create table if not exists public.listening_scripts (
  section_id uuid not null references public.exam_sections (id) on delete cascade,
  part       int  not null,
  script     jsonb not null,
  primary key (section_id, part)
);
alter table public.listening_scripts enable row level security;
create policy "admin: listening_scripts" on public.listening_scripts for all to authenticated
  using ((select public.is_admin())) with check ((select public.is_admin()));

-- Topshirgan foydalanuvchiga transcript qaytaradi (topshirmagan bo'lsa bo'sh).
create or replace function public.listening_transcript(p_exam_id uuid)
returns table (part int, script jsonb)
language sql stable security definer set search_path = '' as $$
  select ls.part, ls.script
  from public.listening_scripts ls
  join public.exam_sections s on s.id = ls.section_id
  where s.exam_id = p_exam_id
    and exists (select 1 from public.attempts a where a.exam_id = p_exam_id and a.user_id = auth.uid()
                 and a.status in ('graded', 'submitted'))
  order by ls.part;
$$;
grant execute on function public.listening_transcript(uuid) to authenticated;

-- p: {"n","title","p1":{title,context,audio,names,script,form,qs:[[q,[accepted],expl]]},"p2":{...,qs:[[q,[opts],idx,expl]]}}
create or replace function public.import_listening_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare
  v_exam uuid; sec uuid; ex uuid; num int := 0; x jsonb; n1 int; n2 int;
begin
  select e.id into v_exam from public.exams e join public.tracks t on t.id = e.track_id
   where t.slug = 'ielts' and e.kind = 'practice' and e.section = 'listening' and e.number = (p->>'n')::int;
  if v_exam is null then raise exception 'listening exam % not found', p->>'n'; end if;
  n1 := jsonb_array_length(p->'p1'->'qs'); n2 := jsonb_array_length(p->'p2'->'qs');

  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like 'listening/' || (p->>'n') || '/%';

  insert into public.exam_sections (exam_id, title, sort_order, content)
  values (v_exam, 'Listening', 1, jsonb_build_object('title', p->>'title', 'parts', jsonb_build_array(
      (p->'p1') - 'qs' - 'script' || jsonb_build_object('part', 1),
      (p->'p2') - 'qs' - 'script' || jsonb_build_object('part', 2))))
  returning id into sec;
  insert into public.listening_scripts values (sec, 1, p->'p1'->'script'), (sec, 2, p->'p2'->'script');

  for x in select * from jsonb_array_elements(p->'p1'->'qs') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order) values ('fill_blank', x->>0,
      jsonb_build_object('source_key', 'listening/' || (p->>'n') || '/' || num, 'number', num, 'words', 'ONE WORD AND/OR A NUMBER',
        'group', jsonb_build_object('id', 1, 'part', 1, 'kind', 'form', 'form', p->'p1'->>'form', 'title', 'Questions 1–' || n1,
                 'instructions', 'Complete the form below. Write ONE WORD AND/OR A NUMBER for each answer.')),
      'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, jsonb_build_object('value', x->1->>0, 'accepted', x->1), x->>2);
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;

  for x in select * from jsonb_array_elements(p->'p2'->'qs') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order) values ('multiple_choice', x->>0,
      jsonb_build_object('source_key', 'listening/' || (p->>'n') || '/' || num, 'number', num, 'options', x->1, 'letters', true,
        'group', jsonb_build_object('id', 2, 'part', 2, 'kind', 'mcq', 'title', 'Questions ' || (n1 + 1) || '–' || (n1 + n2),
                 'instructions', 'Choose the correct letter, A, B or C.')),
      'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, jsonb_build_object('value', x->1->((x->>2)::int)), x->>3);
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;
  return num;
end $$;
revoke execute on function public.import_listening_test(jsonb) from public, anon, authenticated;
