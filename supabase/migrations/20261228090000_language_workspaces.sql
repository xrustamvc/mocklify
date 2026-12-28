-- Til kurslari: 10 ta til (ingliz, rus, koreys, xitoy, turk, nemis, arab, yapon, fransuz, ispan) uchun
-- alohida workspace, kurs importi va javob tekshiruvida shu tillarning tinish belgilari
alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es']));

CREATE OR REPLACE FUNCTION public.set_workspace(p_ws text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $function$;

CREATE OR REPLACE FUNCTION public.finish_onboarding(p_goal text, p_items text[], p_answers jsonb)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare uid uuid := auth.uid(); a jsonb := coalesce(p_answers, '{}'::jsonb); mins int; tb numeric; ws text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if pg_column_size(a) > 8000 then raise exception 'answers_too_big'; end if;
  perform public.finish_onboarding(p_goal, p_items);
  mins := case when (a->>'time') ~ '^\d{1,3}$' then (a->>'time')::int end;
  tb := case when a->>'cert' = 'ielts' and (a->>'target') ~ '^\d(\.\d)?$' then (a->>'target')::numeric end;
  ws := case when a->>'cert' in ('ielts', 'cefr', 'sat') then a->>'cert'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-math'] then 'msmath' end;
  if ws is null and p_goal = 'language' then
    select 'lang-' || x into ws from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('en', 'ru', 'ko', 'zh', 'tr', 'de', 'ar', 'ja', 'fr', 'es') order by i limit 1;
  end if;
  if ws is null then
    select case when x = 'ms-math' then 'msmath' else x end into ws
      from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat', 'ms-math') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $function$;

CREATE OR REPLACE FUNCTION public.import_course(p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare trk text := p->>'track'; lv jsonb; u jsonb; l jsonb; e jsonb; lvl uuid; ku uuid[]; kl uuid[]; ke uuid[]; nu int := 0; nl int := 0; ne int := 0;
begin
  if trk not in ('english', 'russian', 'korean', 'chinese', 'turkish', 'german', 'arabic', 'japanese', 'french', 'spanish') then raise exception 'bad_track'; end if;
  for lv in select * from jsonb_array_elements(p->'levels') loop
    select x.id into lvl from public.levels x join public.tracks t on t.id = x.track_id where t.slug = trk and x.code = lv->>'code';
    if lvl is null then raise exception 'level % not found', lv->>'code'; end if;
    ku := '{}'; kl := '{}'; ke := '{}';
    for u in select * from jsonb_array_elements(lv->'units') loop
      insert into public.units (id, level_id, title, title_en, title_k, sort_order)
      values ((u->>'id')::uuid, lvl, u->>'title', u->>'title_en', u->>'title_k', (u->>'sort')::int)
      on conflict (id) do update set level_id = excluded.level_id, title = excluded.title, title_en = excluded.title_en, title_k = excluded.title_k, sort_order = excluded.sort_order;
      ku := ku || (u->>'id')::uuid; nu := nu + 1;
      for l in select * from jsonb_array_elements(u->'lessons') loop
        insert into public.lessons (id, unit_id, title, title_k, vocab, topic, sort_order, node, part, xp_reward, is_published)
        values ((l->>'id')::uuid, (u->>'id')::uuid, l->>'title', l->>'title_k', l->'vocab', l->>'topic', (l->>'sort')::int, (l->>'node')::smallint, (l->>'part')::smallint, (l->>'xp')::int, true)
        on conflict (id) do update set unit_id = excluded.unit_id, title = excluded.title, title_k = excluded.title_k, vocab = excluded.vocab, topic = excluded.topic,
          sort_order = excluded.sort_order, node = excluded.node, part = excluded.part, xp_reward = excluded.xp_reward, is_published = true;
        kl := kl || (l->>'id')::uuid; nl := nl + 1;
        for e in select * from jsonb_array_elements(l->'ex') loop
          insert into public.exercises (id, lesson_id, type, prompt, content, audio_url, status, source, sort_order)
          values ((e->>'id')::uuid, (l->>'id')::uuid, (e->>'type')::public.exercise_type, e->>'prompt', e->'content', e->>'audio', 'approved', 'manual', (e->>'sort')::int)
          on conflict (id) do update set lesson_id = excluded.lesson_id, type = excluded.type, prompt = excluded.prompt, content = excluded.content,
            audio_url = excluded.audio_url, status = 'approved', sort_order = excluded.sort_order;
          insert into public.exercise_answers (exercise_id, answer, explanation) values ((e->>'id')::uuid, e->'answer', null)
          on conflict (exercise_id) do update set answer = excluded.answer, explanation = excluded.explanation;
          ke := ke || (e->>'id')::uuid; ne := ne + 1;
        end loop;
      end loop;
    end loop;
    delete from public.exercises where lesson_id in (select ls.id from public.lessons ls join public.units x on x.id = ls.unit_id where x.level_id = lvl) and id <> all(ke);
    delete from public.lessons where unit_id in (select id from public.units where level_id = lvl) and id <> all(kl);
    delete from public.units where level_id = lvl and id <> all(ku);
  end loop;
  return jsonb_build_object('units', nu, 'lessons', nl, 'exercises', ne);
end $function$;

revoke all on function public.import_course(jsonb) from public, anon, authenticated;

-- Yangi til kurslari (A1 darajasi)
insert into public.tracks (slug, title, type, sort_order, is_published, is_premium)
select v.slug, v.title, 'language', v.ord, true, false
  from (values ('chinese', 'Xitoy tili', 4), ('turkish', 'Turk tili', 5), ('german', 'Nemis tili', 6), ('arabic', 'Arab tili', 7),
               ('japanese', 'Yapon tili', 8), ('french', 'Fransuz tili', 9), ('spanish', 'Ispan tili', 10)) as v(slug, title, ord)
 where not exists (select 1 from public.tracks t where t.slug = v.slug);
insert into public.levels (track_id, code, title, sort_order)
select t.id, 'A1', '1-daraja', 1 from public.tracks t
 where t.slug in ('chinese', 'turkish', 'german', 'arabic', 'japanese', 'french', 'spanish')
   and not exists (select 1 from public.levels l where l.track_id = t.id and l.code = 'A1');

-- Javob tekshiruvi: ispan (¿¡), arab (،؟ va harakatlar), xitoy/yapon (。，！？、) tinish belgilari ham hisobga olinmaydi
create or replace function public.norm_text(t text) returns text
language sql immutable set search_path = '' as $$
  select trim(regexp_replace(regexp_replace(regexp_replace(lower(replace(replace(coalesce(t, ''), '’', ''''), '‘', '''')),
         '[\u064B-\u0652\u0640]', '', 'g'),
         '[.,!?;:"«»()¿¡،؟。，！？、「」“”]', ' ', 'g'), '\s+', ' ', 'g'));
$$;

CREATE OR REPLACE FUNCTION public.check_answer(p_exercise_id uuid, p_response jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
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
    if coalesce((ans.answer ->> 'chars')::boolean, false) then   -- xitoy/yapon: belgi bo'yicha
      want := regexp_split_to_array(replace(public.norm_text(ans.answer ->> 'value'), ' ', ''), '');
      got  := regexp_split_to_array(replace(public.norm_text(p_response #>> '{}'), ' ', ''), '');
    else
      want := string_to_array(public.norm_text(ans.answer ->> 'value'), ' ');
      got  := string_to_array(public.norm_text(p_response #>> '{}'), ' ');
    end if;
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
end $function$;
