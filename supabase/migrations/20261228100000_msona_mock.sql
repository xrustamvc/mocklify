-- Milliy sertifikat · Ona tili va adabiyot: workspace va to'liq mocklar (45 topshiriq, 180 daqiqa, 100 ball).
-- 1–32 bir javobli test, 33–35 moslashtirish (4 band, 6 javob), 36–44 a/b qismli ochiq javob, 45 esse (24 ball).
-- Yopiq topshiriqlar serverda baholanadi; ochiq javoblar va esse AI (speaking-ai, action mso_grade) orqali, natija mso_ai_apply bilan yoziladi.

alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'msona', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es']));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'msona', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

-- Onboardingda Milliy sertifikat · Ona tili tanlansa, shu workspace ochiladi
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
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-mother-tongue'] then 'msona' end;
  if ws is null and p_goal = 'language' then
    select 'lang-' || x into ws from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('en', 'ru', 'ko', 'zh', 'tr', 'de', 'ar', 'ja', 'fr', 'es') order by i limit 1;
  end if;
  if ws is null then
    select case when x = 'ms-math' then 'msmath' when x = 'ms-mother-tongue' then 'msona' else x end into ws
      from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat', 'ms-math', 'ms-mother-tongue') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;

-- Avval Milliy sertifikat · Ona tilini tanlab ro'yxatdan o'tganlar
update public.profiles set workspace = 'msona'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-mother-tongue'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-math';

create table if not exists public.mso_mocks (
  number     int primary key,
  title      text not null,
  minutes    int not null default 180,
  passages   jsonb not null default '{}'::jsonb,
  questions  jsonb not null,
  created_at timestamptz not null default now()
);
alter table public.mso_mocks enable row level security;
revoke all on public.mso_mocks from anon, authenticated;
grant all on public.mso_mocks to service_role;

create table if not exists public.mso_mock_keys (
  number int primary key references public.mso_mocks(number) on delete cascade,
  key    jsonb not null
);
alter table public.mso_mock_keys enable row level security;
revoke all on public.mso_mock_keys from anon, authenticated;
grant all on public.mso_mock_keys to service_role;

create table if not exists public.mso_mock_attempts (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(id) on delete cascade,
  number      int not null references public.mso_mocks(number) on delete cascade,
  started_at  timestamptz not null default now(),
  deadline    timestamptz not null,
  answers     jsonb not null default '{}'::jsonb,
  finished_at timestamptz,
  result      jsonb,
  ai          jsonb
);
create index if not exists mso_mock_attempts_user_idx on public.mso_mock_attempts (user_id, number, started_at desc);
alter table public.mso_mock_attempts enable row level security;
revoke all on public.mso_mock_attempts from anon, authenticated;
grant all on public.mso_mock_attempts to service_role;

-- 75 ballik shkala bo'yicha taxminiy daraja (rasmiy chegaralar)
create or replace function public._mso_level(p75 numeric) returns text
language sql immutable set search_path = '' as $$
  select case when p75 >= 70 then 'A+' when p75 >= 65 then 'A' when p75 >= 60 then 'B+'
              when p75 >= 55 then 'B' when p75 >= 50 then 'C+' when p75 >= 46 then 'C' else null end;
$$;

create or replace function public.mso_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'number', m.number, 'title', m.title, 'minutes', m.minutes,
    'best', (select max(r.overall) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msona' and r.number = m.number),
    'tries', (select count(*) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msona' and r.number = m.number),
    'last', (select a.id from public.mso_mock_attempts a where a.user_id = auth.uid() and a.number = m.number and a.finished_at is not null order by a.finished_at desc limit 1),
    'open', (select jsonb_build_object('id', a.id, 'deadline', a.deadline) from public.mso_mock_attempts a
             where a.user_id = auth.uid() and a.number = m.number and a.finished_at is null and a.deadline > now() order by a.started_at desc limit 1)
  ) order by m.number), '[]'::jsonb) from public.mso_mocks m;
$$;
revoke execute on function public.mso_mocks() from public, anon;
grant execute on function public.mso_mocks() to authenticated;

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
  return jsonb_build_object('attempt', a.id, 'number', m.number, 'title', m.title, 'deadline', a.deadline, 'now', now(),
    'passages', m.passages, 'questions', m.questions, 'answers', a.answers);
end $$;
revoke execute on function public.mso_mock_start(int) from public, anon;
grant execute on function public.mso_mock_start(int) to authenticated;

create or replace function public.mso_mock_save(p_attempt uuid, p_answers jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if jsonb_typeof(p_answers) <> 'object' or length(p_answers::text) > 40000 then raise exception 'bad_answers'; end if;
  update public.mso_mock_attempts set answers = p_answers
   where id = p_attempt and user_id = auth.uid() and finished_at is null and now() < deadline + interval '2 minutes';
  return found;
end $$;
revoke execute on function public.mso_mock_save(uuid, jsonb) from public, anon;
grant execute on function public.mso_mock_save(uuid, jsonb) to authenticated;

-- Ochiq javobni oddiy solishtirish (AI ishlamasa zaxira): katta-kichik harf, tinish belgilari va apostrof shakllari hisobga olinmaydi
create or replace function public._mso_norm(t text) returns text
language sql immutable set search_path = '' as $$
  select trim(regexp_replace(regexp_replace(translate(lower(coalesce(t, '')), '‘’ʻʼ`´', ''''''''''''), '[.,!?;:"«»()—–-]', ' ', 'g'), '\s+', ' ', 'g'));
$$;
create or replace function public._mso_acc(p_user text, p_acc jsonb) returns boolean
language sql immutable set search_path = '' as $$
  select coalesce(public._mso_norm(p_user) <> '' and exists (
    select 1 from jsonb_array_elements_text(coalesce(p_acc, '[]'::jsonb)) x where public._mso_norm(x) = public._mso_norm(p_user)), false);
$$;

-- Ball yig'indisi va daraja (natija obyektini yangilaydi)
create or replace function public._mso_total(r jsonb) returns jsonb
language plpgsql immutable set search_path = '' as $$
declare cl numeric := coalesce((r->>'closed')::numeric, 0); op numeric := 0; es numeric := coalesce((r->>'essay')::numeric, 0);
  q text; it jsonb; tot numeric; p75 numeric;
begin
  for q, it in select * from jsonb_each(coalesce(r->'items', '{}'::jsonb)) loop
    if it ? 'sa' then op := op + coalesce((it->>'sa')::numeric, 0) + coalesce((it->>'sb')::numeric, 0); end if;
  end loop;
  tot := round(cl + op + es, 1);
  p75 := round(tot * 0.75, 1);
  return r || jsonb_build_object('open', round(op, 1), 'total', tot, 'p75', p75, 'level', public._mso_level(p75));
end $$;

create or replace function public.mso_mock_finish(p_attempt uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a public.mso_mock_attempts; k jsonb; ans jsonb; q text; kv jsonb; uv jsonb;
  items jsonb := '{}'::jsonb; ok boolean; pts numeric; got numeric; closed numeric := 0; nright int := 0; hit int; nsub int;
  sa numeric; sb numeric; first boolean; rw jsonb; res jsonb; essay text; words int;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into a from public.mso_mock_attempts where id = p_attempt and user_id = uid for update;
  if not found then raise exception 'no_attempt'; end if;
  if a.finished_at is not null then return a.result; end if;
  ans := case when now() < a.deadline + interval '2 minutes' and jsonb_typeof(p_answers) = 'object' and length(p_answers::text) <= 40000 then p_answers else a.answers end;
  select key into k from public.mso_mock_keys where number = a.number;
  for q, kv in select * from jsonb_each(k) loop
    uv := ans -> q; pts := coalesce((kv->>'pts')::numeric, 0);
    if kv->>'t' = 'mc' then
      ok := uv is not null and jsonb_typeof(uv) = 'string' and upper(uv #>> '{}') = kv->>'a';
      got := case when ok then pts else 0 end; closed := closed + got; nright := nright + ok::int;
      items := items || jsonb_build_object(q, jsonb_build_object('ok', ok, 'got', got, 'pts', pts, 'your', uv, 'a', kv->'a', 's', kv->'s'));
    elsif kv->>'t' = 'match' then
      select count(*) filter (where upper(coalesce(uv->>e.key, '')) = e.value), count(*) into hit, nsub from jsonb_each_text(kv->'a') e;
      got := round(pts * hit / greatest(nsub, 1), 2); closed := closed + got; nright := nright + (hit = nsub)::int;
      items := items || jsonb_build_object(q, jsonb_build_object('ok', hit = nsub, 'hit', hit, 'of', nsub, 'got', got, 'pts', pts, 'your', uv, 'a', kv->'a', 's', kv->'s'));
    elsif kv->>'t' = 'open' then
      -- zaxira baholash: aniq mos javob bo'lsa to'liq ball; qolganini AI tekshiradi
      sa := case when public._mso_acc(uv->>'a', kv->'acca') then (kv->>'pa')::numeric else 0 end;
      sb := case when public._mso_acc(uv->>'b', kv->'accb') then (kv->>'pb')::numeric else 0 end;
      items := items || jsonb_build_object(q, jsonb_build_object('sa', sa, 'sb', sb, 'pa', kv->'pa', 'pb', kv->'pb', 'your', uv,
        'ka', kv->'ka', 'kb', kv->'kb', 's', kv->'s', 'ai', false));
    end if;
  end loop;
  essay := coalesce(ans->>'45', '');
  words := coalesce(array_length(regexp_split_to_array(nullif(trim(essay), ''), '\s+'), 1), 0);
  res := jsonb_build_object('number', a.number, 'closed', round(closed, 1), 'right', nright, 'items', items,
    'essay', case when words = 0 then 0 else null end, 'words', words,
    'ai', case when words = 0 and not exists (select 1 from jsonb_each(k) e where e.value->>'t' = 'open' and (coalesce(ans->e.key->>'a', '') <> '' or coalesce(ans->e.key->>'b', '') <> '')) then 'none' else 'pending' end,
    'seconds', extract(epoch from least(now(), a.deadline) - a.started_at)::int);
  res := public._mso_total(res);
  select not exists (select 1 from public.mock_results where user_id = uid and track = 'msona' and number = a.number) into first;
  rw := public._mock_reward(uid, 'msona/' || a.number, closed / 59.9, first);
  res := res || jsonb_build_object('xp', rw -> 'xp', 'gems', rw -> 'gems', 'first', first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, 'msona', a.number, jsonb_build_object('attempt', a.id, 'closed', res->'closed', 'total', res->'total'), round((res->>'total')::numeric), (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  update public.mso_mock_attempts set answers = ans, finished_at = now(), result = res where id = a.id;
  return res;
end $$;
revoke execute on function public.mso_mock_finish(uuid, jsonb) from public, anon;
grant execute on function public.mso_mock_finish(uuid, jsonb) to authenticated;

-- AI natijasini yozish (faqat service_role, speaking-ai funksiyasidan). Qiymatlar chegaralanadi.
create or replace function public.mso_ai_apply(p_attempt uuid, p_ai jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare a public.mso_mock_attempts; r jsonb; it jsonb; o jsonb; q text; pa numeric; pb numeric; sa numeric; sb numeric;
  c jsonb; c2 jsonb; es numeric := 0; i int; v numeric; words int;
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
    -- aniq mos kelgan javobni AI pasaytira olmaydi
    sa := greatest(sa, (it->>'sa')::numeric); sb := greatest(sb, (it->>'sb')::numeric);
    r := jsonb_set(r, array['items', q], it || jsonb_build_object('sa', sa, 'sb', sb, 'fa', left(o->>'fa', 400), 'fb', left(o->>'fb', 400), 'ai', true));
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
   where user_id = a.user_id and track = 'msona' and scores->>'attempt' = a.id::text;
  return r;
end $$;
revoke execute on function public.mso_ai_apply(uuid, jsonb) from public, anon, authenticated;

-- AI kutilayotgan bo'lsa, foydalanuvchi qayta so'rashi uchun holat
create or replace function public.mso_ai_failed(p_attempt uuid) returns void
language sql security definer set search_path = '' as $$
  update public.mso_mock_attempts set result = result || '{"ai":"failed"}'::jsonb where id = p_attempt and result->>'ai' = 'pending';
$$;
revoke execute on function public.mso_ai_failed(uuid) from public, anon, authenticated;

create or replace function public.mso_mock_review(p_attempt uuid) returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('result', a.result, 'answers', a.answers, 'passages', m.passages, 'questions', m.questions, 'title', m.title, 'number', m.number)
  from public.mso_mock_attempts a join public.mso_mocks m on m.number = a.number
  where a.id = p_attempt and a.user_id = auth.uid() and a.finished_at is not null;
$$;
revoke execute on function public.mso_mock_review(uuid) from public, anon;
grant execute on function public.mso_mock_review(uuid) to authenticated;

create or replace function public.import_mso_mock(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare n int := (p ->> 'number')::int;
begin
  insert into public.mso_mocks (number, title, minutes, passages, questions)
  values (n, p ->> 'title', coalesce((p ->> 'minutes')::int, 180), coalesce(p -> 'passages', '{}'::jsonb), p -> 'questions')
  on conflict (number) do update set title = excluded.title, minutes = excluded.minutes, passages = excluded.passages, questions = excluded.questions;
  insert into public.mso_mock_keys (number, key) values (n, p -> 'key') on conflict (number) do update set key = excluded.key;
  return n;
end $$;
revoke execute on function public.import_mso_mock(jsonb) from public, anon, authenticated;
