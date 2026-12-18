-- Milliy sertifikat · Matematika: to'liq mocklar (45 topshiriq, 150 daqiqa).
-- Savollar ochiq jadvalda (javobsiz), kalit va yechimlar alohida yopiq jadvalda; baholash serverda.

create table if not exists public.msm_mocks (
  number     int primary key,
  title      text not null,
  minutes    int not null default 150,
  questions  jsonb not null,
  created_at timestamptz not null default now()
);
alter table public.msm_mocks enable row level security;
revoke all on public.msm_mocks from anon, authenticated;
grant all on public.msm_mocks to service_role;

create table if not exists public.msm_mock_keys (
  number int primary key references public.msm_mocks(number) on delete cascade,
  key    jsonb not null
);
alter table public.msm_mock_keys enable row level security;
revoke all on public.msm_mock_keys from anon, authenticated;
grant all on public.msm_mock_keys to service_role;

create table if not exists public.msm_mock_attempts (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(id) on delete cascade,
  number      int not null references public.msm_mocks(number) on delete cascade,
  started_at  timestamptz not null default now(),
  deadline    timestamptz not null,
  answers     jsonb not null default '{}'::jsonb,
  finished_at timestamptz,
  result      jsonb
);
create index if not exists msm_mock_attempts_user_idx on public.msm_mock_attempts (user_id, number, started_at desc);
alter table public.msm_mock_attempts enable row level security;
revoke all on public.msm_mock_attempts from anon, authenticated;
grant all on public.msm_mock_attempts to service_role;

-- Ro'yxat: har bir mock, eng yaxshi natija, urinishlar soni va tugallanmagan urinish
create or replace function public.msm_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'number', m.number, 'title', m.title, 'minutes', m.minutes,
    'best', (select max(r.overall) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msmath' and r.number = m.number),
    'tries', (select count(*) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msmath' and r.number = m.number),
    'last', (select a.id from public.msm_mock_attempts a where a.user_id = auth.uid() and a.number = m.number and a.finished_at is not null order by a.finished_at desc limit 1),
    'open', (select jsonb_build_object('id', a.id, 'deadline', a.deadline) from public.msm_mock_attempts a
             where a.user_id = auth.uid() and a.number = m.number and a.finished_at is null and a.deadline > now() order by a.started_at desc limit 1)
  ) order by m.number), '[]'::jsonb) from public.msm_mocks m;
$$;
revoke execute on function public.msm_mocks() from public, anon;
grant execute on function public.msm_mocks() to authenticated;

-- Boshlash yoki davom ettirish
create or replace function public.msm_mock_start(p_number int) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); m public.msm_mocks; a public.msm_mock_attempts;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into m from public.msm_mocks where number = p_number;
  if not found then raise exception 'no_mock'; end if;
  select * into a from public.msm_mock_attempts where user_id = uid and number = p_number and finished_at is null and deadline > now()
    order by started_at desc limit 1;
  if not found then
    insert into public.msm_mock_attempts (user_id, number, deadline) values (uid, p_number, now() + make_interval(mins => m.minutes)) returning * into a;
  end if;
  return jsonb_build_object('attempt', a.id, 'number', m.number, 'title', m.title, 'deadline', a.deadline, 'now', now(),
    'questions', m.questions, 'answers', a.answers);
end $$;
revoke execute on function public.msm_mock_start(int) from public, anon;
grant execute on function public.msm_mock_start(int) to authenticated;

-- Javoblarni saqlash (vaqt tugaguncha, kichik zaxira bilan)
create or replace function public.msm_mock_save(p_attempt uuid, p_answers jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if jsonb_typeof(p_answers) <> 'object' or length(p_answers::text) > 20000 then raise exception 'bad_answers'; end if;
  update public.msm_mock_attempts set answers = p_answers
   where id = p_attempt and user_id = auth.uid() and finished_at is null and now() < deadline + interval '2 minutes';
  return found;
end $$;
revoke execute on function public.msm_mock_save(uuid, jsonb) from public, anon;
grant execute on function public.msm_mock_save(uuid, jsonb) to authenticated;

-- Ochiq javobni tekshirish: mijoz ifodani songa aylantirib yuboradi ({"t": matn, "v": son})
create or replace function public._msm_num_ok(p_user jsonb, p_key jsonb) returns boolean
language sql immutable set search_path = '' as $$
  select case when p_user is null or jsonb_typeof(p_user -> 'v') <> 'number' then false
    else abs((p_user ->> 'v')::numeric - (p_key ->> 'v')::numeric) <= 0.000001 * greatest(1, abs((p_key ->> 'v')::numeric)) end;
$$;

-- Yakunlash: baholash, natijani saqlash va mukofot
create or replace function public.msm_mock_finish(p_attempt uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a public.msm_mock_attempts; k jsonb; ans jsonb; q text; kv jsonb; uv jsonb;
  items jsonb := '{}'::jsonb; ok boolean; oka boolean; okb boolean; raw int := 0; total int := 0; mc int := 0; op int := 0;
  pct int; first boolean; rw jsonb; res jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into a from public.msm_mock_attempts where id = p_attempt and user_id = uid for update;
  if not found then raise exception 'no_attempt'; end if;
  if a.finished_at is not null then return a.result; end if;
  ans := case when now() < a.deadline + interval '2 minutes' and jsonb_typeof(p_answers) = 'object' then p_answers else a.answers end;
  select key into k from public.msm_mock_keys where number = a.number;
  for q, kv in select * from jsonb_each(k) loop
    uv := ans -> q;
    if kv ? 'a' and jsonb_typeof(kv -> 'a') = 'string' then
      ok := uv is not null and jsonb_typeof(uv) = 'string' and upper(uv #>> '{}') = kv ->> 'a';
      total := total + 1; if ok then raw := raw + 1; mc := mc + 1; end if;
      items := items || jsonb_build_object(q, jsonb_build_object('ok', ok, 'your', uv, 'a', kv -> 'a', 's', kv -> 's'));
    else
      oka := public._msm_num_ok(uv -> 'a', kv -> 'pa'); okb := public._msm_num_ok(uv -> 'b', kv -> 'pb');
      total := total + 2; raw := raw + oka::int + okb::int; op := op + oka::int + okb::int;
      items := items || jsonb_build_object(q, jsonb_build_object('oka', oka, 'okb', okb, 'your', uv,
        'pa', kv -> 'pa' -> 't', 'pb', kv -> 'pb' -> 't', 's', kv -> 's'));
    end if;
  end loop;
  pct := round(100.0 * raw / greatest(total, 1));
  select not exists (select 1 from public.mock_results where user_id = uid and track = 'msmath' and number = a.number) into first;
  rw := public._mock_reward(uid, 'msmath/' || a.number, raw::numeric / greatest(total, 1), first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, 'msmath', a.number, jsonb_build_object('raw', raw, 'total', total, 'closed', mc, 'open', op), pct, (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  res := jsonb_build_object('number', a.number, 'raw', raw, 'total', total, 'closed', mc, 'open', op, 'percent', pct,
    'xp', rw -> 'xp', 'gems', rw -> 'gems', 'first', first, 'items', items,
    'seconds', extract(epoch from least(now(), a.deadline) - a.started_at)::int);
  update public.msm_mock_attempts set answers = ans, finished_at = now(), result = res where id = a.id;
  return res;
end $$;
revoke execute on function public.msm_mock_finish(uuid, jsonb) from public, anon;
grant execute on function public.msm_mock_finish(uuid, jsonb) to authenticated;

-- Avvalgi natijani qayta ko'rish (savollar bilan)
create or replace function public.msm_mock_review(p_attempt uuid) returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('result', a.result, 'answers', a.answers, 'questions', m.questions, 'title', m.title, 'number', m.number)
  from public.msm_mock_attempts a join public.msm_mocks m on m.number = a.number
  where a.id = p_attempt and a.user_id = auth.uid() and a.finished_at is not null;
$$;
revoke execute on function public.msm_mock_review(uuid) from public, anon;
grant execute on function public.msm_mock_review(uuid) to authenticated;

-- Import (faqat service_role)
create or replace function public.import_msm_mock(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare n int := (p ->> 'number')::int;
begin
  insert into public.msm_mocks (number, title, minutes, questions) values (n, p ->> 'title', coalesce((p ->> 'minutes')::int, 150), p -> 'questions')
  on conflict (number) do update set title = excluded.title, minutes = excluded.minutes, questions = excluded.questions;
  insert into public.msm_mock_keys (number, key) values (n, p -> 'key') on conflict (number) do update set key = excluded.key;
  return n;
end $$;
revoke execute on function public.import_msm_mock(jsonb) from public, anon, authenticated;
