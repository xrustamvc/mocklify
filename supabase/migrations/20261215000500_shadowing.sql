-- Shadowing: YouTube videolar kutubxonasi (transkript vaqt belgilari bilan) va saqlanganlar
create table if not exists public.shadow_videos (
  id          uuid primary key default gen_random_uuid(),
  youtube_id  text not null unique check (youtube_id ~ '^[A-Za-z0-9_-]{11}$'),
  title       text not null default '',
  channel     text not null default '',
  category    text not null default 'other',
  level       text,
  duration    int,
  segments    jsonb,
  status      text not null default 'processing' check (status in ('processing', 'ready', 'failed')),
  error       text,
  featured    boolean not null default false,
  added_by    uuid references public.profiles (id) on delete set null,
  created_at  timestamptz not null default now()
);
create index if not exists shadow_videos_cat_idx on public.shadow_videos (category, created_at desc);
alter table public.shadow_videos enable row level security;
create policy "shadow: tayyorlarini hamma ko'radi, o'zinikini ham" on public.shadow_videos for select to authenticated
  using (status = 'ready' or added_by = (select auth.uid()));

create table if not exists public.shadow_saves (
  user_id    uuid not null references public.profiles (id) on delete cascade,
  video_id   uuid not null references public.shadow_videos (id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, video_id)
);
alter table public.shadow_saves enable row level security;
create policy "shadow_saves: o'zinikini" on public.shadow_saves for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Mashq natijasi: har bir video bo'yicha takrorlangan gaplar soni va o'rtacha aniqlik
create table if not exists public.shadow_progress (
  user_id    uuid not null references public.profiles (id) on delete cascade,
  video_id   uuid not null references public.shadow_videos (id) on delete cascade,
  reps       int not null default 0,
  score_sum  numeric not null default 0,
  updated_at timestamptz not null default now(),
  primary key (user_id, video_id)
);
alter table public.shadow_progress enable row level security;
create policy "shadow_progress: o'zinikini o'qish" on public.shadow_progress for select to authenticated
  using (user_id = (select auth.uid()));

-- Har bir takrorlangan gap: aniqlik 70% dan yuqori bo'lsa 2 XP (kuniga ko'pi bilan 60 XP), streak yangilanadi
create or replace function public.shadow_record(p_video uuid, p_score numeric) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  me uuid := auth.uid(); s numeric := greatest(0, least(1, coalesce(p_score, 0))); r public.shadow_progress;
  today date := (now() at time zone 'Asia/Tashkent')::date; prof public.profiles; got int := 0; todays int;
begin
  if me is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.shadow_videos where id = p_video and status = 'ready') then raise exception 'no_video'; end if;
  insert into public.shadow_progress as sp (user_id, video_id, reps, score_sum) values (me, p_video, 1, s)
  on conflict (user_id, video_id) do update set reps = sp.reps + 1, score_sum = sp.score_sum + s, updated_at = now()
  returning * into r;
  if s >= 0.7 then
    select coalesce(sum(amount), 0) into todays from public.xp_events
      where user_id = me and reason = 'shadowing' and created_at >= (today::timestamp at time zone 'Asia/Tashkent');
    got := case when todays < 60 then 2 else 0 end;
  end if;
  select * into prof from public.profiles where id = me for update;
  update public.profiles set xp = xp + got,
    streak_days = case when prof.last_active_on = today then prof.streak_days
                       when prof.last_active_on = today - 1 then prof.streak_days + 1 else 1 end,
    last_active_on = today
  where id = me;
  if got > 0 then insert into public.xp_events (user_id, amount, reason) values (me, got, 'shadowing'); end if;
  return jsonb_build_object('reps', r.reps, 'avg', round(r.score_sum / r.reps, 2), 'xp', got);
end $$;
revoke execute on function public.shadow_record(uuid, numeric) from public, anon;
grant execute on function public.shadow_record(uuid, numeric) to authenticated;

grant select, insert, update, delete on public.shadow_videos, public.shadow_saves, public.shadow_progress to service_role;
grant select on public.shadow_videos, public.shadow_progress to authenticated;
grant select, insert, delete on public.shadow_saves to authenticated;
