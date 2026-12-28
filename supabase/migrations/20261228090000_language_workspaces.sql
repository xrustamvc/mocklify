-- Til kurslari: ingliz, rus va koreys tili uchun alohida workspace va kurs importi
alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'lang-en', 'lang-ru', 'lang-ko']));

CREATE OR REPLACE FUNCTION public.set_workspace(p_ws text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'lang-en', 'lang-ru', 'lang-ko') then raise exception 'bad_workspace'; end if;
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
     where x in ('en', 'ru', 'ko') order by i limit 1;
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
  if trk not in ('english', 'russian', 'korean') then raise exception 'bad_track'; end if;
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
