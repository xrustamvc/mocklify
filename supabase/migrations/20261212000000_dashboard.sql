-- Dashboard: olmoslar va bitta chaqiruvda kerakli statistika.
alter table public.profiles add column if not exists gems int not null default 0;

-- Joriy foydalanuvchi uchun: 1 yillik faollik, haftalik testlar, eng uzun streak, bugungi Daily English.
create or replace function public.dashboard_summary() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  today date := (now() at time zone 'Asia/Tashkent')::date;
  act jsonb; best int := 0; cur int := 0; run int := 0; prev date; d record;
begin
  if uid is null then raise exception 'not authenticated'; end if;

  select coalesce(jsonb_agg(jsonb_build_object('d', day, 'xp', xp) order by day), '[]') into act
  from (
    select (created_at at time zone 'Asia/Tashkent')::date as day, sum(amount)::int as xp
    from public.xp_events where user_id = uid and created_at >= now() - interval '371 days'
    group by 1
  ) s;

  for d in
    select distinct (created_at at time zone 'Asia/Tashkent')::date as day
    from public.xp_events where user_id = uid and amount > 0 order by 1
  loop
    run := case when prev is not null and d.day = prev + 1 then run + 1 else 1 end;
    best := greatest(best, run);
    prev := d.day;
  end loop;
  cur := case when prev >= today - 1 then run else 0 end;

  return jsonb_build_object(
    'activity', act,
    'best_streak', best,
    'current_streak', cur,
    'tests_week', (select count(*) from public.attempts a join public.exams e on e.id = a.exam_id
                   where a.user_id = uid and e.kind = 'practice' and a.status in ('graded', 'submitted')
                     and a.submitted_at >= date_trunc('week', now() at time zone 'Asia/Tashkent') at time zone 'Asia/Tashkent'),
    'tests_total', (select count(distinct a.exam_id) from public.attempts a
                    where a.user_id = uid and a.status in ('graded', 'submitted')),
    'tests_today', (select coalesce(jsonb_agg(distinct a.exam_id), '[]') from public.attempts a
                    where a.user_id = uid and a.status in ('graded', 'submitted')
                      and (a.submitted_at at time zone 'Asia/Tashkent')::date = today),
    'daily_done_today', exists (select 1 from public.lesson_progress lp where lp.user_id = uid
                                and (lp.completed_at at time zone 'Asia/Tashkent')::date = today)
  );
end $$;
revoke execute on function public.dashboard_summary() from public, anon;
grant execute on function public.dashboard_summary() to authenticated;
