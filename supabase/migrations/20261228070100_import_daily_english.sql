-- Admin import: build_daily.py json → GitHub → pg_net → select public.import_daily_english(content::jsonb)
create or replace function public.import_daily_english(p jsonb) returns jsonb
language plpgsql security definer set search_path to ''
as $$
declare lv jsonb; u jsonb; l jsonb; e jsonb; lvl uuid; ku uuid[]; kl uuid[]; ke uuid[]; nu int := 0; nl int := 0; ne int := 0;
begin
  for lv in select * from jsonb_array_elements(p) loop
    select x.id into lvl from public.levels x join public.tracks t on t.id = x.track_id where t.slug = 'english' and x.code = lv->>'code';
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
end $$;
revoke all on function public.import_daily_english(jsonb) from public, anon, authenticated;
