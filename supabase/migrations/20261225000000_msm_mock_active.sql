-- Mocklarni faollashtirish/arxivlash: arxivdagilar ro'yxatda ko'rinmaydi va yangidan boshlanmaydi,
-- lekin ularning eski natijalari (msm_mock_review) ochilaveradi.
alter table public.msm_mocks add column if not exists active boolean not null default true;
alter table public.msm_mocks add column if not exists sort int;

create or replace function public.msm_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'number', m.number, 'title', m.title, 'minutes', m.minutes,
    'best', (select max(r.overall) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msmath' and r.number = m.number),
    'tries', (select count(*) from public.mock_results r where r.user_id = auth.uid() and r.track = 'msmath' and r.number = m.number),
    'last', (select a.id from public.msm_mock_attempts a where a.user_id = auth.uid() and a.number = m.number and a.finished_at is not null order by a.finished_at desc limit 1),
    'open', (select jsonb_build_object('id', a.id, 'deadline', a.deadline) from public.msm_mock_attempts a
             where a.user_id = auth.uid() and a.number = m.number and a.finished_at is null and a.deadline > now() order by a.started_at desc limit 1)
  ) order by coalesce(m.sort, m.number)), '[]'::jsonb) from public.msm_mocks m where m.active;
$$;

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
    if not m.active then raise exception 'mock_archived'; end if;
    insert into public.msm_mock_attempts (user_id, number, deadline) values (uid, p_number, now() + make_interval(mins => m.minutes)) returning * into a;
  end if;
  return jsonb_build_object('attempt', a.id, 'number', m.number, 'title', m.title, 'deadline', a.deadline, 'now', now(),
    'questions', m.questions, 'answers', a.answers);
end $$;

create or replace function public.import_msm_mock(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare n int := (p ->> 'number')::int;
begin
  insert into public.msm_mocks (number, title, minutes, questions, active, sort)
  values (n, p ->> 'title', coalesce((p ->> 'minutes')::int, 150), p -> 'questions', coalesce((p ->> 'active')::boolean, true), (p ->> 'sort')::int)
  on conflict (number) do update set title = excluded.title, minutes = excluded.minutes, questions = excluded.questions,
    active = excluded.active, sort = excluded.sort;
  insert into public.msm_mock_keys (number, key) values (n, p -> 'key') on conflict (number) do update set key = excluded.key;
  return n;
end $$;
revoke execute on function public.import_msm_mock(jsonb) from public, anon, authenticated;
