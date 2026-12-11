-- Reading testini ixcham JSON'dan import qilish (faqat server/admin uchun, mijozlarga yopiq).
-- p: {"n":1,"title":"...","paras":[["A","..."]],"tfng":[[stmt,ans,expl]],"mcq":[[q,[opts],idx,expl]],"words":"ONE WORD","comp":[[q,[accepted],expl]]}
create or replace function public.import_reading_test(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare
  v_exam uuid; sec uuid; ex uuid; num int := 0; x jsonb; ntf int; nmc int; ncp int;
  tf_i text := 'Do the following statements agree with the information given in the passage? Write TRUE if the statement agrees with the information, FALSE if the statement contradicts the information, or NOT GIVEN if there is no information on this.';
begin
  select e.id into v_exam from public.exams e join public.tracks t on t.id = e.track_id
   where t.slug = 'ielts' and e.kind = 'practice' and e.number = (p->>'n')::int;
  if v_exam is null then raise exception 'exam % not found', p->>'n'; end if;
  ntf := jsonb_array_length(p->'tfng'); nmc := jsonb_array_length(p->'mcq'); ncp := jsonb_array_length(p->'comp');

  delete from public.exam_sections s where s.exam_id = v_exam;
  delete from public.exercises where content->>'source_key' like 'reading/' || (p->>'n') || '/%';

  insert into public.exam_sections (exam_id, title, sort_order, content)
  values (v_exam, 'Reading Passage', 1, jsonb_build_object('title', p->>'title',
          'paragraphs', (select jsonb_agg(jsonb_build_object('label', a->>0, 'text', a->>1)) from jsonb_array_elements(p->'paras') a)))
  returning id into sec;

  for x in select * from jsonb_array_elements(p->'tfng') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order) values ('multiple_choice', x->>0,
      jsonb_build_object('source_key', 'reading/' || (p->>'n') || '/' || num, 'number', num, 'options', '["TRUE","FALSE","NOT GIVEN"]'::jsonb,
        'group', jsonb_build_object('id', 1, 'kind', 'tfng', 'title', 'Questions 1–' || ntf, 'instructions', tf_i)),
      'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, jsonb_build_object('value', x->>1), x->>2);
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;

  for x in select * from jsonb_array_elements(p->'mcq') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order) values ('multiple_choice', x->>0,
      jsonb_build_object('source_key', 'reading/' || (p->>'n') || '/' || num, 'number', num, 'options', x->1, 'letters', true,
        'group', jsonb_build_object('id', 2, 'kind', 'mcq', 'title', 'Questions ' || (ntf + 1) || '–' || (ntf + nmc),
                                    'instructions', 'Choose the correct letter, A, B, C or D.')),
      'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, jsonb_build_object('value', x->1->((x->>2)::int)), x->>3);
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;

  for x in select * from jsonb_array_elements(p->'comp') loop
    num := num + 1;
    insert into public.exercises (type, prompt, content, status, source, sort_order) values ('fill_blank', x->>0,
      jsonb_build_object('source_key', 'reading/' || (p->>'n') || '/' || num, 'number', num, 'words', p->>'words',
        'group', jsonb_build_object('id', 3, 'kind', 'completion', 'title', 'Questions ' || (ntf + nmc + 1) || '–' || (ntf + nmc + ncp),
                                    'instructions', 'Complete the sentences below. Choose NO MORE THAN ' || (p->>'words') || ' from the passage for each answer.')),
      'approved', 'manual', num) returning id into ex;
    insert into public.exercise_answers values (ex, jsonb_build_object('value', x->1->>0, 'accepted', x->1), x->>2);
    insert into public.exam_items (section_id, exercise_id, sort_order, points) values (sec, ex, num, 1);
  end loop;
  return num;
end $$;
revoke execute on function public.import_reading_test(jsonb) from public, anon, authenticated;
