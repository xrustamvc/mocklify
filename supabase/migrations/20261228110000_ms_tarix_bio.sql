-- Milliy sertifikat · Tarix va Biologiya: ona tili mock tizimi fanlar bo'yicha umumlashtiriladi (mso_mocks.subject).
-- Tarix: 45 topshiriq, 90 daqiqa, 100 ball; 1–32 bir javobli, 33–35 umumiy A–F ro'yxatdan, 36–45 a/b ochiq javob, esse yo'q.

alter table public.mso_mocks add column if not exists subject text not null default 'ona';
alter table public.mso_mocks drop constraint if exists mso_mocks_subject_check;
alter table public.mso_mocks add constraint mso_mocks_subject_check check (subject in ('ona', 'tarix', 'bio'));

create or replace function public._mso_track(p_subject text) returns text
language sql immutable set search_path = '' as $$ select case p_subject when 'tarix' then 'mstarix' when 'bio' then 'msbio' else 'msona' end $$;

alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es']));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

create or replace function public.finish_onboarding(p_goal text, p_items text[], p_answers jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a jsonb := coalesce(p_answers, '{}'::jsonb); mins int; tb numeric; ws text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if pg_column_size(a) > 8000 then raise exception 'answers_too_big'; end if;
  perform public.finish_onboarding(p_goal, p_items);
  mins := case when (a->>'time') ~ '^\d{1,3}$' then (a->>'time')::int end;
  tb := case when a->>'cert' = 'ielts' and (a->>'target') ~ '^\d(\.\d)?$' then (a->>'target')::numeric end;
  ws := case when a->>'cert' in ('ielts', 'cefr', 'sat') then a->>'cert'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-math'] then 'msmath'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-mother-tongue'] then 'msona'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-history'] then 'mstarix'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-biology'] then 'msbio' end;
  if ws is null and p_goal = 'language' then
    select 'lang-' || x into ws from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('en', 'ru', 'ko', 'zh', 'tr', 'de', 'ar', 'ja', 'fr', 'es') order by i limit 1;
  end if;
  if ws is null then
    select case x when 'ms-math' then 'msmath' when 'ms-mother-tongue' then 'msona' when 'ms-history' then 'mstarix' when 'ms-biology' then 'msbio' else x end into ws
      from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat', 'ms-math', 'ms-mother-tongue', 'ms-history', 'ms-biology') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;

update public.profiles set workspace = 'mstarix'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-history'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ?| array['ms-math', 'ms-mother-tongue'];
update public.profiles set workspace = 'msbio'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-biology'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ?| array['ms-math', 'ms-mother-tongue', 'ms-history'];

-- Maksimal ball fan bo'yicha (Ona tili, Tarix — 100; Biologiya — 150: test qismi 75 + yozma ish 75). Daraja 75 ballik shkalada: p75 = jami × 75 / max.
alter table public.mso_mocks add column if not exists max_points numeric not null default 100;

create or replace function public._mso_total(r jsonb) returns jsonb
language plpgsql immutable set search_path = '' as $$
declare cl numeric := coalesce((r->>'closed')::numeric, 0); op numeric := 0; wr numeric := 0; es numeric := coalesce((r->>'essay')::numeric, 0);
  mx numeric := coalesce(nullif((r->>'max')::numeric, 0), 100); q text; it jsonb; tot numeric; p75 numeric;
begin
  for q, it in select * from jsonb_each(coalesce(r->'items', '{}'::jsonb)) loop
    if it ? 'sa' then op := op + coalesce((it->>'sa')::numeric, 0) + coalesce((it->>'sb')::numeric, 0); end if;
    if it ? 'ps' then wr := wr + coalesce((select sum(v::numeric) from jsonb_array_elements_text(it->'ps') v), 0); end if;
  end loop;
  tot := round(cl + op + wr + es, 1);
  p75 := round(tot * 75 / mx, 1);
  return r || jsonb_build_object('open', round(op, 1), 'written', round(wr, 1), 'total', tot, 'p75', p75, 'level', public._mso_level(p75));
end $$;

drop function if exists public.mso_mocks();
create or replace function public.mso_mocks(p_subject text default 'ona') returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'number', m.number, 'title', m.title, 'minutes', m.minutes, 'max', m.max_points, 'nq', jsonb_array_length(m.questions),
    'best', (select max(r.overall) from public.mock_results r where r.user_id = auth.uid() and r.track = public._mso_track(m.subject) and r.number = m.number),
    'tries', (select count(*) from public.mock_results r where r.user_id = auth.uid() and r.track = public._mso_track(m.subject) and r.number = m.number),
    'last', (select a.id from public.mso_mock_attempts a where a.user_id = auth.uid() and a.number = m.number and a.finished_at is not null order by a.finished_at desc limit 1),
    'open', (select jsonb_build_object('id', a.id, 'deadline', a.deadline) from public.mso_mock_attempts a
             where a.user_id = auth.uid() and a.number = m.number and a.finished_at is null and a.deadline > now() order by a.started_at desc limit 1)
  ) order by m.number), '[]'::jsonb) from public.mso_mocks m where m.subject = coalesce(p_subject, 'ona');
$$;
revoke execute on function public.mso_mocks(text) from public, anon;
grant execute on function public.mso_mocks(text) to authenticated;

create or replace function public.mso_mock_start(p_number int) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); m public.mso_mocks; a public.mso_mock_attempts;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into m from public.mso_mocks where number = p_number;
  if not found then raise exception 'no_mock'; end if;
  select * into a from public.mso_mock_attempts where user_id = uid and number = p_number and finished_at is null and deadline > now()
    order by started_at desc limit 1;
  if not found then
    insert into public.mso_mock_attempts (user_id, number, deadline) values (uid, p_number, now() + make_interval(mins => m.minutes)) returning * into a;
  end if;
  return jsonb_build_object('attempt', a.id, 'number', m.number, 'subject', m.subject, 'max', m.max_points, 'title', m.title, 'deadline', a.deadline, 'now', now(),
    'passages', m.passages, 'questions', m.questions, 'answers', a.answers);
end $$;
revoke execute on function public.mso_mock_start(int) from public, anon;
grant execute on function public.mso_mock_start(int) to authenticated;

create or replace function public.mso_mock_finish(p_attempt uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a public.mso_mock_attempts; subj text; trk text; k jsonb; ans jsonb; q text; kv jsonb; uv jsonb;
  items jsonb := '{}'::jsonb; ok boolean; pts numeric; got numeric; closed numeric := 0; cmax numeric := 0; nright int := 0; hit int; nsub int;
  sa numeric; sb numeric; first boolean; rw jsonb; res jsonb; essay text; words int; has_essay boolean; mx numeric;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into a from public.mso_mock_attempts where id = p_attempt and user_id = uid for update;
  if not found then raise exception 'no_attempt'; end if;
  if a.finished_at is not null then return a.result; end if;
  select subject, max_points into subj, mx from public.mso_mocks where number = a.number;
  trk := public._mso_track(subj);
  ans := case when now() < a.deadline + interval '2 minutes' and jsonb_typeof(p_answers) = 'object' and length(p_answers::text) <= 40000 then p_answers else a.answers end;
  select key into k from public.mso_mock_keys where number = a.number;
  has_essay := exists (select 1 from jsonb_each(k) e where e.value->>'t' = 'essay');
  for q, kv in select * from jsonb_each(k) loop
    uv := ans -> q; pts := coalesce((kv->>'pts')::numeric, 0);
    if kv->>'t' = 'mc' then
      ok := uv is not null and jsonb_typeof(uv) = 'string' and upper(uv #>> '{}') = kv->>'a';
      got := case when ok then pts else 0 end; closed := closed + got; cmax := cmax + pts; nright := nright + ok::int;
      items := items || jsonb_build_object(q, jsonb_build_object('ok', ok, 'got', got, 'pts', pts, 'your', uv, 'a', kv->'a', 's', kv->'s'));
    elsif kv->>'t' = 'match' then
      select count(*) filter (where upper(coalesce(uv->>e.key, '')) = e.value), count(*) into hit, nsub from jsonb_each_text(kv->'a') e;
      got := round(pts * hit / greatest(nsub, 1), 2); closed := closed + got; cmax := cmax + pts; nright := nright + (hit = nsub)::int;
      items := items || jsonb_build_object(q, jsonb_build_object('ok', hit = nsub, 'hit', hit, 'of', nsub, 'got', got, 'pts', pts, 'your', uv, 'a', kv->'a', 's', kv->'s'));
    elsif kv->>'t' = 'open' then
      sa := case when public._mso_acc(uv->>'a', kv->'acca') then (kv->>'pa')::numeric else 0 end;
      sb := case when public._mso_acc(uv->>'b', kv->'accb') then (kv->>'pb')::numeric else 0 end;
      items := items || jsonb_build_object(q, jsonb_build_object('sa', sa, 'sb', sb, 'pa', kv->'pa', 'pb', kv->'pb', 'your', uv,
        'ka', kv->'ka', 'kb', kv->'kb', 's', kv->'s', 'ai', false));
    elsif kv->>'t' = 'task' then
      -- Yozma masala: faqat AI baholaydi (yechim usuli + hisob); yechimsiz javobga ball berilmaydi
      items := items || jsonb_build_object(q, jsonb_build_object(
        'ps', (select jsonb_agg(0) from jsonb_array_elements(kv->'parts')),
        'pp', (select jsonb_agg(e->'pts') from jsonb_array_elements(kv->'parts') e),
        'ks', (select jsonb_agg(e->'k') from jsonb_array_elements(kv->'parts') e),
        'your', uv, 's', kv->'s', 'ai', false));
    end if;
  end loop;
  essay := case when has_essay then coalesce(ans->>'45', '') else '' end;
  words := coalesce(array_length(regexp_split_to_array(nullif(trim(essay), ''), '\s+'), 1), 0);
  res := jsonb_build_object('number', a.number, 'subject', subj, 'max', mx, 'closed', round(closed, 1), 'cmax', cmax, 'right', nright, 'items', items,
    'essay', case when not has_essay then null when words = 0 then 0 else null end, 'words', words,
    'ai', case when words = 0 and not exists (select 1 from jsonb_each(k) e where e.value->>'t' = 'open'
                and (coalesce(ans->e.key->>'a', '') <> '' or coalesce(ans->e.key->>'b', '') <> ''))
              and not exists (select 1 from jsonb_each(k) e where e.value->>'t' = 'task' and jsonb_typeof(ans->e.key) = 'object'
                and exists (select 1 from jsonb_each_text(ans->e.key) x where trim(x.value) <> '')) then 'none' else 'pending' end,
    'seconds', extract(epoch from least(now(), a.deadline) - a.started_at)::int);
  res := public._mso_total(res);
  select not exists (select 1 from public.mock_results where user_id = uid and track = trk and number = a.number) into first;
  rw := public._mock_reward(uid, trk || '/' || a.number, closed / greatest(cmax, 1), first);
  res := res || jsonb_build_object('xp', rw -> 'xp', 'gems', rw -> 'gems', 'first', first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, trk, a.number, jsonb_build_object('attempt', a.id, 'closed', res->'closed', 'total', res->'total'), round((res->>'total')::numeric), (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  update public.mso_mock_attempts set answers = ans, finished_at = now(), result = res where id = a.id;
  return res;
end $$;
revoke execute on function public.mso_mock_finish(uuid, jsonb) from public, anon;
grant execute on function public.mso_mock_finish(uuid, jsonb) to authenticated;

create or replace function public.mso_ai_apply(p_attempt uuid, p_ai jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare a public.mso_mock_attempts; r jsonb; it jsonb; o jsonb; q text; pa numeric; pb numeric; sa numeric; sb numeric;
  c jsonb; c2 jsonb; es numeric := 0; i int; v numeric; words int; ps jsonb; fs jsonb;
begin
  select * into a from public.mso_mock_attempts where id = p_attempt for update;
  if not found or a.finished_at is null then raise exception 'no_attempt'; end if;
  r := a.result;
  for o in select * from jsonb_array_elements(coalesce(p_ai->'open', '[]'::jsonb)) loop
    q := o->>'n'; it := r->'items'->q;
    if it is null or not it ? 'pa' then continue; end if;
    pa := (it->>'pa')::numeric; pb := (it->>'pb')::numeric;
    sa := greatest(0, least(pa, round(coalesce((o->>'a')::numeric, 0) * 10) / 10));
    sb := greatest(0, least(pb, round(coalesce((o->>'b')::numeric, 0) * 10) / 10));
    sa := greatest(sa, (it->>'sa')::numeric); sb := greatest(sb, (it->>'sb')::numeric);
    r := jsonb_set(r, array['items', q], it || jsonb_build_object('sa', sa, 'sb', sb, 'fa', left(o->>'fa', 400), 'fb', left(o->>'fb', 400), 'ai', true));
  end loop;
  for o in select * from jsonb_array_elements(coalesce(p_ai->'task', '[]'::jsonb)) loop
    q := o->>'n'; it := r->'items'->q;
    if it is null or not it ? 'pp' then continue; end if;
    ps := '[]'::jsonb; fs := '[]'::jsonb;
    for i in 0..jsonb_array_length(it->'pp') - 1 loop
      v := greatest(0, least((it->'pp'->>i)::numeric, round(coalesce((o->'s'->>i)::numeric, 0) * 2) / 2));
      ps := ps || to_jsonb(v); fs := fs || to_jsonb(left(coalesce(o->'f'->>i, ''), 500));
    end loop;
    r := jsonb_set(r, array['items', q], it || jsonb_build_object('ps', ps, 'fs', fs, 'ai', true));
  end loop;
  words := coalesce((r->>'words')::int, 0);
  if words > 0 and p_ai ? 'essay' then
    c := coalesce(p_ai->'essay'->'c', '[]'::jsonb);
    if words < 100 then es := 2; c := '[]'::jsonb;
    else
      c2 := '[]'::jsonb;
      for i in 0..11 loop
        v := coalesce((c->>i)::numeric, 0); v := greatest(0, least(2, round(v * 2) / 2)); es := es + v;
        c2 := c2 || to_jsonb(v);
      end loop;
      c := c2;
    end if;
    r := r || jsonb_build_object('essay', es, 'essay_fb', jsonb_build_object('c', c,
      'summary', left(p_ai->'essay'->>'summary', 800),
      'strengths', coalesce(p_ai->'essay'->'strengths', '[]'::jsonb), 'improvements', coalesce(p_ai->'essay'->'improvements', '[]'::jsonb),
      'fixes', coalesce(p_ai->'essay'->'fixes', '[]'::jsonb), 'offtopic', coalesce((p_ai->'essay'->>'offtopic')::boolean, false)));
    if coalesce((p_ai->'essay'->>'offtopic')::boolean, false) then r := r || jsonb_build_object('essay', 2); end if;
  end if;
  r := public._mso_total(r || jsonb_build_object('ai', 'done'));
  update public.mso_mock_attempts set result = r, ai = p_ai where id = a.id;
  update public.mock_results set overall = round((r->>'total')::numeric), scores = scores || jsonb_build_object('total', r->'total', 'level', r->'level')
   where user_id = a.user_id and track in ('msona', 'mstarix', 'msbio') and scores->>'attempt' = a.id::text;
  return r;
end $$;
revoke execute on function public.mso_ai_apply(uuid, jsonb) from public, anon, authenticated;

create or replace function public.mso_mock_review(p_attempt uuid) returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('result', a.result, 'answers', a.answers, 'passages', m.passages, 'questions', m.questions,
    'title', m.title, 'number', m.number, 'subject', m.subject)
  from public.mso_mock_attempts a join public.mso_mocks m on m.number = a.number
  where a.id = p_attempt and a.user_id = auth.uid() and a.finished_at is not null;
$$;
revoke execute on function public.mso_mock_review(uuid) from public, anon;
grant execute on function public.mso_mock_review(uuid) to authenticated;

create or replace function public.import_mso_mock(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare n int := (p ->> 'number')::int;
begin
  insert into public.mso_mocks (number, subject, title, minutes, max_points, passages, questions)
  values (n, coalesce(p ->> 'subject', 'ona'), p ->> 'title', coalesce((p ->> 'minutes')::int, 180), coalesce((p ->> 'max')::numeric, 100), coalesce(p -> 'passages', '{}'::jsonb), p -> 'questions')
  on conflict (number) do update set subject = excluded.subject, title = excluded.title, minutes = excluded.minutes, max_points = excluded.max_points,
    passages = excluded.passages, questions = excluded.questions;
  insert into public.mso_mock_keys (number, key) values (n, p -> 'key') on conflict (number) do update set key = excluded.key;
  return n;
end $$;
revoke execute on function public.import_mso_mock(jsonb) from public, anon, authenticated;
