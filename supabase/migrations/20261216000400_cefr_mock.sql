-- CEFR Full Mock: bir xil raqamdagi Listening, Reading, Writing va Speaking testlari ketma-ket.
create table if not exists public.mock_results (
  id         bigserial primary key,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  track      text not null,
  number     int not null,
  scores     jsonb not null,
  overall    int,
  xp         int, gems int,
  created_at timestamptz not null default now()
);
create index if not exists mock_results_user_idx on public.mock_results (user_id, track, number);
alter table public.mock_results enable row level security;
drop policy if exists "mock: o'zimnikini ko'raman" on public.mock_results;
create policy "mock: o'zimnikini ko'raman" on public.mock_results for select to authenticated using (user_id = auth.uid());
revoke insert, update, delete on public.mock_results from anon, authenticated;
grant select on public.mock_results to authenticated;
grant all on public.mock_results to service_role;
grant usage on sequence public.mock_results_id_seq to service_role;

-- To'liq mocklar ro'yxati: to'rttala bo'limi bor raqamlar va eng yaxshi natija
create or replace function public.cefr_mocks() returns jsonb
language sql stable security definer set search_path = '' as $$
  with ex as (
    select e.number, e.section::text sec, e.id, e.title from public.exams e join public.tracks t on t.id = e.track_id
    where t.slug = 'cefr' and e.kind = 'practice' and e.is_published and e.number is not null
      and exists (select 1 from public.exam_sections s join public.exam_items i on i.section_id = s.id where s.exam_id = e.id))
  select coalesce(jsonb_agg(x order by (x ->> 'number')::int), '[]'::jsonb) from (
    select jsonb_build_object('number', number,
      'exams', jsonb_object_agg(sec, jsonb_build_object('id', id, 'title', title)),
      'best', (select max(overall) from public.mock_results m where m.user_id = auth.uid() and m.track = 'cefr' and m.number = ex.number),
      'tries', (select count(*) from public.mock_results m where m.user_id = auth.uid() and m.track = 'cefr' and m.number = ex.number)) x
    from ex group by number having count(distinct sec) = 4) y;
$$;
revoke execute on function public.cefr_mocks() from public, anon;
grant execute on function public.cefr_mocks() to authenticated;

-- Mockni yakunlash: mijoz to'rtta urinish id'sini yuboradi; ballar serverdagi urinishlardan olinadi.
-- Umumiy (taxminiy) ball — Listening va Reading o'rtachasi (Writing va Speaking avtomatik baholanmaydi).
create or replace function public.finish_cefr_mock(p_number int, p_attempts uuid[]) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); r record; sc jsonb := '{}'::jsonb; l int; rd int; overall int; first boolean; rw jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  for r in
    select e.section::text sec, a.scaled_score, a.status from public.attempts a join public.exams e on e.id = a.exam_id join public.tracks t on t.id = e.track_id
    where a.id = any(p_attempts) and a.user_id = uid and t.slug = 'cefr' and e.number = p_number and a.started_at > now() - interval '5 hours'
  loop
    sc := sc || jsonb_build_object(r.sec, case when r.sec in ('listening', 'reading') then to_jsonb(nullif(r.scaled_score, '')::int) else to_jsonb(r.status) end);
  end loop;
  if not (sc ? 'listening' and sc ? 'reading' and sc ? 'writing' and sc ? 'speaking') then raise exception 'mock_incomplete'; end if;
  l := (sc ->> 'listening')::int; rd := (sc ->> 'reading')::int;
  overall := round((l + rd) / 2.0);
  select not exists (select 1 from public.mock_results where user_id = uid and track = 'cefr' and number = p_number) into first;
  rw := public._mock_reward(uid, 'cefr/' || p_number, overall / 75.0, first);
  insert into public.mock_results (user_id, track, number, scores, overall, xp, gems)
  values (uid, 'cefr', p_number, sc, overall, (rw ->> 'xp')::int, (rw ->> 'gems')::int);
  return jsonb_build_object('scores', sc, 'overall', overall, 'level', public.cefr_level(overall), 'xp', rw -> 'xp', 'gems', rw -> 'gems', 'first', first);
end $$;
revoke execute on function public.finish_cefr_mock(int, uuid[]) from public, anon;
grant execute on function public.finish_cefr_mock(int, uuid[]) to authenticated;
