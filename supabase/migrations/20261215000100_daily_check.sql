-- Daily English uchun javob tekshiruvi:
--  * tinish belgilari va katta-kichik harf hisobga olinmaydi ("Hello!" = "hello")
--  * speak: tanib olingan gapda kutilgan so'zlarning kamida 70% bo'lsa — to'g'ri
create or replace function public.norm_text(t text) returns text
language sql immutable set search_path = '' as $$
  select trim(regexp_replace(regexp_replace(lower(replace(replace(coalesce(t, ''), '’', ''''), '‘', '''')),
         '[.,!?;:"«»()]', ' ', 'g'), '\s+', ' ', 'g'));
$$;

create or replace function public.norm_answer(v jsonb) returns jsonb
language sql immutable set search_path = '' as $$
  select case jsonb_typeof(v)
    when 'string' then to_jsonb(public.norm_text(v #>> '{}'))
    when 'array'  then (select coalesce(jsonb_agg(public.norm_answer(e) order by o), '[]'::jsonb)
                        from jsonb_array_elements(v) with ordinality as t(e, o)
                        where public.norm_text(e #>> '{}') <> '' or jsonb_typeof(e) <> 'string')
    else v end;
$$;

create or replace function public.check_answer(p_exercise_id uuid, p_response jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  ex  public.exercises;
  ans public.exercise_answers;
  ok  boolean;
  want text[]; got text[]; hit int;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;

  select * into ex from public.exercises where id = p_exercise_id;
  if not found or ex.status <> 'approved'
     or (ex.group_id is not null and not (public.is_group_member(ex.group_id) or public.is_group_teacher(ex.group_id)))
  then raise exception 'exercise not available'; end if;

  select * into ans from public.exercise_answers where exercise_id = p_exercise_id;
  if not found then raise exception 'answer key missing'; end if;

  if ex.type = 'essay' then
    return jsonb_build_object('correct', null, 'pending_review', true);
  elsif ex.type = 'speak' then
    want := string_to_array(public.norm_text(ans.answer ->> 'value'), ' ');
    got  := string_to_array(public.norm_text(p_response #>> '{}'), ' ');
    select count(*) into hit from unnest(want) w where w = any(got);
    ok := cardinality(want) > 0 and hit::numeric / cardinality(want) >= 0.7;
    return jsonb_build_object('correct', ok, 'correct_answer', ans.answer -> 'value', 'explanation', ans.explanation,
                              'heard', p_response, 'missed', (select coalesce(jsonb_agg(w), '[]') from unnest(want) w where not w = any(got)));
  elsif ex.type = 'numeric' then
    ok := abs((p_response #>> '{}')::numeric - (ans.answer ->> 'value')::numeric)
          <= coalesce((ans.answer ->> 'tolerance')::numeric, 0);
  elsif ans.answer ? 'accepted' then
    ok := exists (select 1 from jsonb_array_elements(ans.answer -> 'accepted') as a(v)
                  where public.norm_answer(a.v) = public.norm_answer(p_response));
  else
    ok := public.norm_answer(ans.answer -> 'value') = public.norm_answer(p_response);
  end if;

  if ok then
    update public.review_items
       set interval_days = least(interval_days * 2, 60),
           due_at = now() + make_interval(days => least(interval_days * 2, 60))
     where user_id = auth.uid() and exercise_id = p_exercise_id;
  else
    insert into public.review_items (user_id, exercise_id, due_at, interval_days, lapses)
    values (auth.uid(), p_exercise_id, now() + interval '1 day', 1, 1)
    on conflict (user_id, exercise_id)
    do update set due_at = now() + interval '1 day', interval_days = 1,
                  lapses = public.review_items.lapses + 1;
  end if;

  return jsonb_build_object('correct', ok, 'correct_answer', ans.answer -> 'value',
                            'explanation', ans.explanation);
exception when invalid_text_representation then
  return jsonb_build_object('correct', false, 'correct_answer', ans.answer -> 'value',
                            'explanation', ans.explanation);
end $$;
