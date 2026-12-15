-- Profil (Instagram uslubida), obunalar, foydalanuvchi qidiruvi va 7 divizionli haftalik ligalar

-- ═══════════ Profil ═══════════
alter table public.profiles
  add column if not exists bio text check (char_length(bio) <= 150),
  add column if not exists division smallint not null default 1 check (division between 1 and 7);

-- Profil rasmlari: hamma ko'ra oladi, har kim faqat o'z papkasiga yozadi
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('avatars', 'avatars', true, 2097152, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update set public = true, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;

create policy "avatar: o'z papkasiga yuklash" on storage.objects for insert to authenticated
  with check (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy "avatar: o'zinikini yangilash" on storage.objects for update to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy "avatar: o'zinikini o'chirish" on storage.objects for delete to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);

-- ═══════════ Obunalar ═══════════
create table if not exists public.follows (
  follower_id  uuid not null references public.profiles (id) on delete cascade,
  following_id uuid not null references public.profiles (id) on delete cascade,
  created_at   timestamptz not null default now(),
  primary key (follower_id, following_id),
  check (follower_id <> following_id)
);
create index if not exists follows_following_idx on public.follows (following_id);
alter table public.follows enable row level security;
-- Jadvalga to'g'ridan-to'g'ri kirish yo'q: hamma narsa quyidagi funksiyalar orqali

-- Boshqalarga ko'rinadigan qisqa profil
create or replace function public._card(p public.profiles) returns jsonb
language sql stable set search_path = '' as $$
  select jsonb_build_object('id', p.id, 'username', p.username, 'full_name', p.full_name,
    'avatar_url', p.avatar_url, 'division', p.division,
    'is_following', exists (select 1 from public.follows f where f.follower_id = auth.uid() and f.following_id = p.id));
$$;

create or replace function public.search_users(p_q text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare q text := lower(trim(coalesce(p_q, '')));
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  q := regexp_replace(q, '^@', '');
  if char_length(q) < 1 then return '[]'::jsonb; end if;
  q := replace(replace(replace(q, '\', '\\'), '%', '\%'), '_', '\_');
  return coalesce((
    select jsonb_agg(public._card(p) order by (p.username = q) desc, (p.username like q || '%') desc, p.xp desc)
    from (select * from public.profiles p
          where p.username is not null and p.onboarded
            and (p.username like q || '%' or lower(p.full_name) like '%' || q || '%')
          order by (p.username like q || '%') desc, p.xp desc limit 20) p
  ), '[]'::jsonb);
end $$;

create or replace function public.public_profile(p_username text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare p public.profiles; me uuid := auth.uid();
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into p from public.profiles where username = lower(trim(p_username));
  if not found then return null; end if;
  return public._card(p) || jsonb_build_object(
    'bio', p.bio, 'xp', p.xp, 'streak_days', p.streak_days, 'created_at', p.created_at,
    'is_me', p.id = me,
    'follows_me', exists (select 1 from public.follows f where f.follower_id = p.id and f.following_id = me),
    'followers', (select count(*) from public.follows f where f.following_id = p.id),
    'following', (select count(*) from public.follows f where f.follower_id = p.id),
    'tests', (select count(distinct a.exam_id) from public.attempts a where a.user_id = p.id and a.status <> 'in_progress'),
    'lessons', (select count(*) from public.lesson_progress l where l.user_id = p.id and l.completed_at is not null),
    'bands', (select coalesce(jsonb_object_agg(section, band), '{}'::jsonb) from (
        select e.section::text section, max(a.scaled_score::numeric) band
        from public.attempts a join public.exams e on e.id = a.exam_id
        where a.user_id = p.id and a.status <> 'in_progress' and e.section is not null and a.scaled_score ~ '^[0-9]+(\.[0-9]+)?$'
        group by e.section) b),
    'results', (select coalesce(jsonb_agg(r order by r->>'at' desc), '[]'::jsonb) from (
        select jsonb_build_object('exam_id', e.id, 'title', e.title, 'number', e.number, 'section', e.section,
                 'band', max(a.scaled_score) filter (where a.scaled_score ~ '^[0-9]+(\.[0-9]+)?$'),
                 'at', max(coalesce(a.submitted_at, a.started_at))) r
        from public.attempts a join public.exams e on e.id = a.exam_id
        where a.user_id = p.id and a.status <> 'in_progress'
        group by e.id, e.title, e.number, e.section) x));
end $$;

create or replace function public.follow_user(p_user uuid, p_on boolean) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid();
begin
  if me is null then raise exception 'not authenticated'; end if;
  if p_user = me then raise exception 'cannot_follow_self'; end if;
  if p_on then
    insert into public.follows (follower_id, following_id) values (me, p_user) on conflict do nothing;
  else
    delete from public.follows where follower_id = me and following_id = p_user;
  end if;
  return jsonb_build_object('is_following', p_on,
    'followers', (select count(*) from public.follows where following_id = p_user));
end $$;

create or replace function public.follow_list(p_username text, p_kind text) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare uid uuid;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  select id into uid from public.profiles where username = lower(trim(p_username));
  if uid is null then return '[]'::jsonb; end if;
  return coalesce((
    select jsonb_agg(public._card(p) order by f.created_at desc)
    from public.follows f join public.profiles p on p.id = case when p_kind = 'following' then f.following_id else f.follower_id end
    where (p_kind = 'following' and f.follower_id = uid) or (p_kind <> 'following' and f.following_id = uid)
  ), '[]'::jsonb);
end $$;

create or replace function public.update_profile(p_full_name text, p_username text, p_bio text, p_avatar_url text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); u text := lower(trim(p_username)); base text;
begin
  if me is null then raise exception 'not authenticated'; end if;
  if char_length(trim(coalesce(p_full_name, ''))) not between 1 and 60 then raise exception 'bad_name'; end if;
  if u !~ '^[a-z0-9_.]{3,20}$' then raise exception 'bad_username'; end if;
  if exists (select 1 from public.profiles where username = u and id <> me) then raise exception 'username_taken'; end if;
  if char_length(coalesce(p_bio, '')) > 150 then raise exception 'bad_bio'; end if;
  base := '/storage/v1/object/public/avatars/' || me::text || '/';
  if p_avatar_url is not null and p_avatar_url <> '' and position(base in p_avatar_url) = 0 then raise exception 'bad_avatar'; end if;
  update public.profiles set full_name = trim(p_full_name), username = u, bio = nullif(trim(p_bio), ''),
    avatar_url = nullif(p_avatar_url, ''), updated_at = now() where id = me;
  return public.public_profile(u);
end $$;

-- ═══════════ Ligalar: 7 divizion, har haftada 30 kishilik guruhlar ═══════════
-- 1 Bronze, 2 Silver, 3 Gold, 4 Sapphire, 5 Ruby, 6 Emerald, 7 Diamond
-- Hafta oxirida: eng yaxshi 7 tasi yuqori divizionga, oxirgi 5 tasi (va 0 ochkolilar) pastga tushadi.
create table if not exists public.league_members (
  week       date not null,
  user_id    uuid not null references public.profiles (id) on delete cascade,
  division   smallint not null,
  cohort     int not null,
  final_rank int,
  final_xp   int,
  outcome    text check (outcome in ('up', 'down', 'stay')),
  seen       boolean not null default false,
  primary key (week, user_id)
);
create index if not exists league_cohort_idx on public.league_members (week, division, cohort);
alter table public.league_members enable row level security;

create or replace function public._league_week(t timestamptz default now()) returns date
language sql immutable set search_path = '' as $$
  select date_trunc('week', t at time zone 'Asia/Tashkent')::date;
$$;

create or replace function public._week_xp(p_user uuid, p_week date) returns int
language sql stable set search_path = '' as $$
  select coalesce(sum(amount), 0)::int from public.xp_events
  where user_id = p_user
    and created_at >= (p_week::timestamp at time zone 'Asia/Tashkent')
    and created_at <  ((p_week + 7)::timestamp at time zone 'Asia/Tashkent');
$$;

-- Tugagan haftaning bitta guruhini yakunlaydi (bir marta)
create or replace function public._finalize_cohort(p_week date, p_division smallint, p_cohort int) returns void
language plpgsql security definer set search_path = '' as $$
declare n int; r record;
begin
  perform 1 from public.league_members where week = p_week and division = p_division and cohort = p_cohort and outcome is null for update;
  if not found then return; end if;
  select count(*) into n from public.league_members where week = p_week and division = p_division and cohort = p_cohort;
  for r in
    select m.user_id, public._week_xp(m.user_id, p_week) xp,
           row_number() over (order by public._week_xp(m.user_id, p_week) desc, m.user_id) rk
    from public.league_members m where m.week = p_week and m.division = p_division and m.cohort = p_cohort
  loop
    update public.league_members set final_rank = r.rk, final_xp = r.xp,
      outcome = case
        when p_division < 7 and r.rk <= 7 and r.xp > 0 then 'up'
        when p_division > 1 and (r.xp = 0 or (n >= 10 and r.rk > n - 5)) then 'down'
        else 'stay' end
    where week = p_week and user_id = r.user_id;
  end loop;
  update public.profiles p set division = greatest(1, least(7, p.division + case m.outcome when 'up' then 1 when 'down' then -1 else 0 end))
  from public.league_members m
  where m.week = p_week and m.division = p_division and m.cohort = p_cohort and m.user_id = p.id and m.outcome <> 'stay';
end $$;

create or replace function public.league_status() returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  me uuid := auth.uid(); wk date := public._league_week(); r record; mem public.league_members;
  div smallint; c int; last jsonb; my_xp int;
begin
  if me is null then raise exception 'not authenticated'; end if;
  -- O'tgan haftalarni yakunlash (lazy)
  for r in select week, division, cohort from public.league_members where user_id = me and week < wk and outcome is null loop
    perform public._finalize_cohort(r.week, r.division, r.cohort);
  end loop;
  -- Ko'rilmagan oxirgi natija
  select jsonb_build_object('week', week, 'division', division, 'rank', final_rank, 'xp', final_xp, 'outcome', outcome)
    into last from public.league_members where user_id = me and week < wk and outcome is not null and not seen
    order by week desc limit 1;
  select division into div from public.profiles where id = me;
  my_xp := public._week_xp(me, wk);
  select * into mem from public.league_members where week = wk and user_id = me;
  -- Shu haftada birinchi ochko yig'ilgach ligaga qo'shiladi
  if not found and my_xp > 0 then
    perform pg_advisory_xact_lock(hashtext('league:' || wk::text || ':' || div::text));
    select m.cohort into c from public.league_members m where m.week = wk and m.division = div
      group by m.cohort having count(*) < 30 order by m.cohort limit 1;
    if c is null then select coalesce(max(cohort), 0) + 1 into c from public.league_members where week = wk and division = div; end if;
    insert into public.league_members (week, user_id, division, cohort) values (wk, me, div, c) returning * into mem;
  end if;
  return jsonb_build_object(
    'division', coalesce(mem.division, div), 'joined', mem.user_id is not null, 'my_xp', my_xp,
    'week_start', wk, 'ends_at', ((wk + 7)::timestamp at time zone 'Asia/Tashkent'),
    'last_result', last,
    'members', case when mem.user_id is null then '[]'::jsonb else (
      select jsonb_agg(x order by (x->>'xp')::int desc, x->>'id') from (
        select public._card(p) || jsonb_build_object('xp', public._week_xp(p.id, wk), 'streak_days', p.streak_days, 'is_me', p.id = me) x
        from public.league_members m join public.profiles p on p.id = m.user_id
        where m.week = wk and m.division = mem.division and m.cohort = mem.cohort) s) end);
end $$;

create or replace function public.league_seen() returns void
language sql security definer set search_path = '' as $$
  update public.league_members set seen = true where user_id = auth.uid() and outcome is not null and not seen;
$$;

revoke execute on function public._card(public.profiles), public._finalize_cohort(date, smallint, int),
  public._week_xp(uuid, date), public._league_week(timestamptz) from public, anon, authenticated;
grant execute on function public.search_users(text), public.public_profile(text), public.follow_user(uuid, boolean),
  public.follow_list(text, text), public.update_profile(text, text, text, text), public.league_status(), public.league_seen()
  to authenticated;
