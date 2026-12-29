-- Sozlamalar, fikr-mulohaza va admin panel.
-- 1) profiles.settings: foydalanuvchi sozlamalari (hozircha: yopiq profil). Faqat save_settings orqali yoziladi.
alter table public.profiles add column if not exists settings jsonb not null default '{}'::jsonb;

create or replace function public.save_settings(p jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); s jsonb; m int;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if jsonb_typeof(p) <> 'object' then raise exception 'bad_settings'; end if;
  select settings into s from public.profiles where id = uid;
  if p ? 'private' then s := s || jsonb_build_object('private', coalesce((p->>'private')::boolean, false)); end if;
  m := case when (p->>'daily_minutes') ~ '^\d{1,3}$' then (p->>'daily_minutes')::int end;
  update public.profiles
     set settings = coalesce(s, '{}'::jsonb),
         daily_minutes = case when m between 1 and 240 then m else daily_minutes end,
         updated_at = now()
   where id = uid;
  return (select jsonb_build_object('settings', settings, 'daily_minutes', daily_minutes) from public.profiles where id = uid);
end $$;
revoke execute on function public.save_settings(jsonb) from public, anon;
grant execute on function public.save_settings(jsonb) to authenticated;

-- 2) Yopiq profil: obuna bo'lmagan boshqa foydalanuvchilar faqat qisqa kartani ko'radi
do $$
begin
  if not exists (select 1 from pg_proc where proname = '_public_profile_full' and pronamespace = 'public'::regnamespace) then
    alter function public.public_profile(text) rename to _public_profile_full;
  end if;
end $$;
revoke execute on function public._public_profile_full(text) from public, anon, authenticated;

create or replace function public.public_profile(p_username text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare p public.profiles; me uuid := auth.uid();
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into p from public.profiles where username = lower(trim(p_username));
  if not found then return null; end if;
  if p.id <> me and coalesce((p.settings->>'private')::boolean, false)
     and not exists (select 1 from public.follows f where f.follower_id = me and f.following_id = p.id)
     and not public.is_admin() then
    return public._card(p) || jsonb_build_object('private', true, 'is_me', false,
      'follows_me', exists (select 1 from public.follows f where f.follower_id = p.id and f.following_id = me),
      'followers', (select count(*) from public.follows f where f.following_id = p.id),
      'following', (select count(*) from public.follows f where f.follower_id = p.id));
  end if;
  return public._public_profile_full(p_username) || jsonb_build_object('private', coalesce((p.settings->>'private')::boolean, false));
end $$;
revoke execute on function public.public_profile(text) from public, anon;
grant execute on function public.public_profile(text) to authenticated;

-- 3) Fikr-mulohaza: foydalanuvchi faqat yozadi (kuniga 10 tagacha), admin o'qiydi
create table if not exists public.feedback (
  id         bigint generated always as identity primary key,
  user_id    uuid references public.profiles (id) on delete set null,
  kind       text not null check (kind in ('idea', 'bug', 'content', 'other')),
  message    text not null check (char_length(message) between 3 and 2000),
  page       text check (char_length(page) <= 200),
  meta       jsonb not null default '{}'::jsonb,
  status     text not null default 'new' check (status in ('new', 'seen', 'done')),
  created_at timestamptz not null default now()
);
create index if not exists feedback_created_idx on public.feedback (created_at desc);
create index if not exists feedback_user_idx on public.feedback (user_id, created_at desc);
alter table public.feedback enable row level security;
-- Jadvalga to'g'ridan-to'g'ri kirish yo'q: send_feedback va admin_* funksiyalari orqali

create or replace function public.send_feedback(p_kind text, p_message text, p_page text default null, p_meta jsonb default '{}'::jsonb) returns boolean
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if (select count(*) from public.feedback where user_id = uid and created_at > now() - interval '1 day') >= 10 then
    raise exception 'feedback_limit';
  end if;
  insert into public.feedback (user_id, kind, message, page, meta)
  values (uid, coalesce(nullif(p_kind, ''), 'other'), trim(p_message), left(p_page, 200),
          case when jsonb_typeof(p_meta) = 'object' and pg_column_size(p_meta) < 2000 then p_meta else '{}'::jsonb end);
  return true;
end $$;
revoke execute on function public.send_feedback(text, text, text, jsonb) from public, anon;
grant execute on function public.send_feedback(text, text, text, jsonb) to authenticated;

-- 4) Admin panel: umumiy ko'rsatkichlar, so'nggi fikrlar va foydalanuvchilar (faqat role = 'admin')
create or replace function public.admin_overview() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'forbidden'; end if;
  return jsonb_build_object(
    'users', (select count(*) from public.profiles),
    'new_7d', (select count(*) from public.profiles where created_at > now() - interval '7 days'),
    'active_today', (select count(*) from public.profiles where last_active_on = current_date),
    'onboarded', (select count(*) from public.profiles where onboarded),
    'mocks_7d', (select count(*) from public.mock_results where created_at > now() - interval '7 days'),
    'feedback_new', (select count(*) from public.feedback where status = 'new'),
    'workspaces', (select coalesce(jsonb_object_agg(coalesce(workspace, '—'), n), '{}'::jsonb) from (
        select workspace, count(*) n from public.profiles group by workspace) w),
    'signups', (select coalesce(jsonb_agg(jsonb_build_object('d', d, 'n', n) order by d), '[]'::jsonb) from (
        select created_at::date d, count(*) n from public.profiles
         where created_at > now() - interval '14 days' group by 1) s),
    'feedback', (select coalesce(jsonb_agg(f order by f.created_at desc), '[]'::jsonb) from (
        select fb.id, fb.kind, fb.message, fb.page, fb.status, fb.created_at,
               p.full_name, p.username
          from public.feedback fb left join public.profiles p on p.id = fb.user_id
         order by fb.created_at desc limit 50) f),
    'recent', (select coalesce(jsonb_agg(u order by u.created_at desc), '[]'::jsonb) from (
        select id, full_name, username, workspace, xp, role, created_at, last_active_on
          from public.profiles order by created_at desc limit 20) u)
  );
end $$;
revoke execute on function public.admin_overview() from public, anon;
grant execute on function public.admin_overview() to authenticated;

create or replace function public.admin_feedback_status(p_id bigint, p_status text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'forbidden'; end if;
  update public.feedback set status = p_status where id = p_id and p_status in ('new', 'seen', 'done');
  return found;
end $$;
revoke execute on function public.admin_feedback_status(bigint, text) from public, anon;
grant execute on function public.admin_feedback_status(bigint, text) to authenticated;
