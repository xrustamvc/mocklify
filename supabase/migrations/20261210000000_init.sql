-- Mocklify — boshlang'ich sxema (Supabase / PostgreSQL)
-- Foydalanuvchilar Supabase Auth (auth.users) orqali; profil public.profiles da.
-- To'g'ri javoblar alohida exercise_answers jadvalida, o'quvchiga hech qachon yuborilmaydi:
-- tekshiruv check_answer() funksiyasi orqali serverda bo'ladi.

-- ═══════════════════════════ ENUMLAR ═══════════════════════════
create type public.user_role      as enum ('student', 'teacher', 'admin');
create type public.teacher_status as enum ('pending', 'approved', 'rejected');
create type public.goal           as enum ('language', 'subject', 'exam');
create type public.track_type     as enum ('language', 'subject', 'exam');
create type public.exercise_type  as enum ('multiple_choice', 'word_order', 'fill_blank', 'matching',
                                           'listen_write', 'speak', 'numeric', 'essay');
create type public.content_status as enum ('draft', 'approved', 'rejected');
create type public.content_source as enum ('ai', 'manual', 'teacher');
create type public.exam_kind      as enum ('placement', 'unit_test', 'mock');
create type public.attempt_status as enum ('in_progress', 'submitted', 'graded', 'expired');
create type public.sub_status     as enum ('active', 'expired', 'canceled');
create type public.pay_provider   as enum ('click', 'payme');
create type public.pay_status     as enum ('pending', 'paid', 'failed', 'refunded');
create type public.ai_job_status  as enum ('queued', 'running', 'done', 'failed');

-- ═══════════════════════════ FOYDALANUVCHILAR ═══════════════════════════
create table public.profiles (
  id              uuid primary key references auth.users (id) on delete cascade,
  full_name       text,
  avatar_url      text,
  role            public.user_role not null default 'student',
  teacher_status  public.teacher_status,
  locale          text not null default 'uz',
  xp              int  not null default 0,
  streak_days     int  not null default 0,
  last_active_on  date,
  onboarded       boolean not null default false,
  created_at      timestamptz not null default now(),
  updated_at      timestamptz not null default now()
);

create table public.user_goals (
  user_id uuid references public.profiles (id) on delete cascade,
  goal    public.goal,
  primary key (user_id, goal)
);

-- ═══════════════════════════ KATALOG ═══════════════════════════
create table public.tracks (
  id           uuid primary key default gen_random_uuid(),
  slug         text unique not null,
  title        text not null,
  type         public.track_type not null,
  description  text,
  icon_url     text,
  sort_order   int not null default 0,
  is_published boolean not null default false,
  is_premium   boolean not null default false,
  created_at   timestamptz not null default now()
);

create table public.levels (
  id         uuid primary key default gen_random_uuid(),
  track_id   uuid not null references public.tracks (id) on delete cascade,
  code       text not null,
  title      text not null,
  sort_order int not null default 0,
  unique (track_id, code)
);

create table public.units (
  id         uuid primary key default gen_random_uuid(),
  level_id   uuid not null references public.levels (id) on delete cascade,
  title      text not null,
  sort_order int not null default 0
);

create table public.lessons (
  id           uuid primary key default gen_random_uuid(),
  unit_id      uuid not null references public.units (id) on delete cascade,
  title        text not null,
  topic        text,
  sort_order   int not null default 0,
  xp_reward    int not null default 10,
  is_published boolean not null default false
);

-- ═══════════════════════════ O'QITUVCHI GURUHLARI ═══════════════════════════
create table public.groups (
  id          uuid primary key default gen_random_uuid(),
  teacher_id  uuid not null references public.profiles (id) on delete cascade,
  name        text not null,
  invite_code text unique not null default upper(substr(md5(gen_random_uuid()::text), 1, 6)),
  created_at  timestamptz not null default now()
);

create table public.group_members (
  group_id  uuid references public.groups (id) on delete cascade,
  user_id   uuid references public.profiles (id) on delete cascade,
  joined_at timestamptz not null default now(),
  primary key (group_id, user_id)
);

-- ═══════════════════════════ AI KONTENT ═══════════════════════════
create table public.ai_generation_jobs (
  id          uuid primary key default gen_random_uuid(),
  created_by  uuid not null references public.profiles (id) on delete cascade,
  track_id    uuid not null references public.tracks (id) on delete cascade,
  lesson_id   uuid references public.lessons (id) on delete set null,
  topic       text not null,
  types       public.exercise_type[] not null default '{}',
  count       int not null default 20,
  model       text not null,
  status      public.ai_job_status not null default 'queued',
  error       text,
  created_at  timestamptz not null default now(),
  finished_at timestamptz
);

-- ═══════════════════════════ MASHQLAR ═══════════════════════════
create table public.exercises (
  id           uuid primary key default gen_random_uuid(),
  lesson_id    uuid references public.lessons (id) on delete set null,
  type         public.exercise_type not null,
  prompt       text not null,
  content      jsonb not null default '{}',   -- variantlar, so'zlar, juftliklar...
  audio_url    text,
  image_url    text,
  difficulty   int not null default 1 check (difficulty between 1 and 5),
  status       public.content_status not null default 'draft',
  source       public.content_source not null default 'manual',
  created_by   uuid references public.profiles (id) on delete set null,
  reviewed_by  uuid references public.profiles (id) on delete set null,
  reviewed_at  timestamptz,
  group_id     uuid references public.groups (id) on delete cascade, -- o'qituvchining shaxsiy mashqi
  ai_job_id    uuid references public.ai_generation_jobs (id) on delete set null,
  sort_order   int not null default 0,
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);
create index on public.exercises (lesson_id, status);

-- To'g'ri javob va izoh (o'quvchi to'g'ridan-to'g'ri o'qiy olmaydi)
create table public.exercise_answers (
  exercise_id uuid primary key references public.exercises (id) on delete cascade,
  answer      jsonb not null,   -- {"value": ...}, numeric uchun {"value": 12.5, "tolerance": 0.01}
  explanation text
);

-- ═══════════════════════════ IMTIHONLAR ═══════════════════════════
create table public.exams (
  id           uuid primary key default gen_random_uuid(),
  track_id     uuid not null references public.tracks (id) on delete cascade,
  level_id     uuid references public.levels (id) on delete set null,
  unit_id      uuid references public.units (id) on delete set null,
  kind         public.exam_kind not null,
  title        text not null,
  duration_min int,
  scoring      jsonb,          -- xom ballni IELTS band / SAT / DTM shkalasiga o'tkazish
  is_published boolean not null default false,
  is_premium   boolean not null default true,
  created_at   timestamptz not null default now()
);

create table public.exam_sections (
  id           uuid primary key default gen_random_uuid(),
  exam_id      uuid not null references public.exams (id) on delete cascade,
  title        text not null,
  sort_order   int not null default 0,
  duration_min int
);

create table public.exam_items (
  id          uuid primary key default gen_random_uuid(),
  section_id  uuid not null references public.exam_sections (id) on delete cascade,
  exercise_id uuid not null references public.exercises (id) on delete cascade,
  sort_order  int not null default 0,
  points      numeric not null default 1,
  unique (section_id, exercise_id)
);

create table public.attempts (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references public.profiles (id) on delete cascade,
  exam_id      uuid not null references public.exams (id) on delete cascade,
  status       public.attempt_status not null default 'in_progress',
  started_at   timestamptz not null default now(),
  submitted_at timestamptz,
  raw_score    numeric,
  max_score    numeric,
  scaled_score text
);
create index on public.attempts (user_id, exam_id);

create table public.attempt_answers (
  id          uuid primary key default gen_random_uuid(),
  attempt_id  uuid not null references public.attempts (id) on delete cascade,
  exercise_id uuid not null references public.exercises (id) on delete cascade,
  response    jsonb not null,
  is_correct  boolean,
  points      numeric,
  feedback    text,
  unique (attempt_id, exercise_id)
);

-- ═══════════════════════════ PROGRESS VA GAMIFIKATSIYA ═══════════════════════════
create table public.enrollments (
  user_id          uuid references public.profiles (id) on delete cascade,
  track_id         uuid references public.tracks (id) on delete cascade,
  current_level_id uuid references public.levels (id) on delete set null,
  started_at       timestamptz not null default now(),
  primary key (user_id, track_id)
);

create table public.lesson_progress (
  user_id      uuid references public.profiles (id) on delete cascade,
  lesson_id    uuid references public.lessons (id) on delete cascade,
  best_score   numeric not null default 0,  -- 0..1
  attempts     int not null default 0,
  completed_at timestamptz,
  primary key (user_id, lesson_id)
);

create table public.review_items (
  user_id       uuid references public.profiles (id) on delete cascade,
  exercise_id   uuid references public.exercises (id) on delete cascade,
  due_at        timestamptz not null default now(),
  interval_days int not null default 1,
  lapses        int not null default 0,
  primary key (user_id, exercise_id)
);
create index on public.review_items (user_id, due_at);

create table public.xp_events (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references public.profiles (id) on delete cascade,
  amount     int not null,
  reason     text not null,
  created_at timestamptz not null default now()
);
create index on public.xp_events (user_id, created_at);
create index on public.xp_events (created_at);

create table public.assignments (
  id         uuid primary key default gen_random_uuid(),
  group_id   uuid not null references public.groups (id) on delete cascade,
  lesson_id  uuid references public.lessons (id) on delete cascade,
  exam_id    uuid references public.exams (id) on delete cascade,
  title      text not null,
  due_at     timestamptz,
  created_at timestamptz not null default now(),
  check (lesson_id is not null or exam_id is not null)
);

-- ═══════════════════════════ OBUNA VA TO'LOV ═══════════════════════════
create table public.plans (
  id           uuid primary key default gen_random_uuid(),
  code         text unique not null,
  title        text not null,
  for_role     public.user_role not null default 'student',
  price_uzs    int not null,
  period_days  int not null default 30,
  max_students int,
  is_active    boolean not null default true
);

create table public.subscriptions (
  id         uuid primary key default gen_random_uuid(),
  user_id    uuid not null references public.profiles (id) on delete cascade,
  plan_id    uuid not null references public.plans (id),
  status     public.sub_status not null default 'active',
  starts_at  timestamptz not null,
  ends_at    timestamptz not null,
  created_at timestamptz not null default now()
);
create index on public.subscriptions (user_id, status, ends_at);

create table public.payments (
  id              uuid primary key default gen_random_uuid(),
  user_id         uuid not null references public.profiles (id) on delete cascade,
  subscription_id uuid references public.subscriptions (id) on delete set null,
  provider        public.pay_provider not null,
  amount_uzs      int not null,
  status          public.pay_status not null default 'pending',
  provider_tx_id  text,
  raw             jsonb,
  created_at      timestamptz not null default now(),
  paid_at         timestamptz,
  unique (provider, provider_tx_id)
);

-- ═══════════════════════════ YORDAMCHI FUNKSIYALAR ═══════════════════════════
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.profiles where id = auth.uid() and role = 'admin');
$$;

create or replace function public.is_approved_teacher() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.profiles
                 where id = auth.uid() and role = 'teacher' and teacher_status = 'approved');
$$;

create or replace function public.is_group_teacher(gid uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.groups where id = gid and teacher_id = auth.uid());
$$;

create or replace function public.is_group_member(gid uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.group_members where group_id = gid and user_id = auth.uid());
$$;

create or replace function public.has_active_subscription(uid uuid default auth.uid()) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.subscriptions
                 where user_id = uid and status = 'active' and now() between starts_at and ends_at);
$$;

-- updated_at ni avtomatik yangilash
create or replace function public.touch_updated_at() returns trigger
language plpgsql set search_path = '' as $$
begin new.updated_at = now(); return new; end $$;

create trigger profiles_touch  before update on public.profiles  for each row execute function public.touch_updated_at();
create trigger exercises_touch before update on public.exercises for each row execute function public.touch_updated_at();

-- Ro'yxatdan o'tganda profil yaratish. Rol metadata'dan olinadi, lekin hech qachon 'admin' bo'lmaydi.
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  wants_teacher boolean := coalesce(new.raw_user_meta_data ->> 'role', '') = 'teacher';
begin
  insert into public.profiles (id, full_name, avatar_url, role, teacher_status)
  values (
    new.id,
    coalesce(new.raw_user_meta_data ->> 'full_name', new.raw_user_meta_data ->> 'name'),
    new.raw_user_meta_data ->> 'avatar_url',
    case when wants_teacher then 'teacher'::public.user_role else 'student'::public.user_role end,
    case when wants_teacher then 'pending'::public.teacher_status end
  );
  return new;
end $$;

create trigger on_auth_user_created
  after insert on auth.users for each row execute function public.handle_new_user();

-- ═══════════════════════════ RPC: O'QUVCHI AMALLARI ═══════════════════════════

-- Javobni normallashtirish: matn → kichik harf, ortiqcha bo'shliqsiz
create or replace function public.normalize_answer(v jsonb) returns jsonb
language sql immutable set search_path = '' as $$
  select case jsonb_typeof(v)
    when 'string' then to_jsonb(lower(regexp_replace(trim(v #>> '{}'), '\s+', ' ', 'g')))
    when 'array'  then (select coalesce(jsonb_agg(public.normalize_answer(e) order by o), '[]'::jsonb)
                        from jsonb_array_elements(v) with ordinality as t(e, o))
    else v end;
$$;

-- Bitta mashqni tekshirish. Natija: {correct, correct_answer, explanation}
create or replace function public.check_answer(p_exercise_id uuid, p_response jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  ex  public.exercises;
  ans public.exercise_answers;
  ok  boolean;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;

  select * into ex from public.exercises where id = p_exercise_id;
  if not found or ex.status <> 'approved'
     or (ex.group_id is not null and not (public.is_group_member(ex.group_id) or public.is_group_teacher(ex.group_id)))
  then raise exception 'exercise not available'; end if;

  select * into ans from public.exercise_answers where exercise_id = p_exercise_id;
  if not found then raise exception 'answer key missing'; end if;

  if ex.type in ('essay', 'speak') then
    return jsonb_build_object('correct', null, 'pending_review', true);
  elsif ex.type = 'numeric' then
    ok := abs((p_response #>> '{}')::numeric - (ans.answer ->> 'value')::numeric)
          <= coalesce((ans.answer ->> 'tolerance')::numeric, 0);
  elsif ans.answer ? 'accepted' then  -- bir nechta to'g'ri javob varianti
    ok := exists (select 1 from jsonb_array_elements(ans.answer -> 'accepted') a
                  where public.normalize_answer(a) = public.normalize_answer(p_response));
  else
    ok := public.normalize_answer(ans.answer -> 'value') = public.normalize_answer(p_response);
  end if;

  -- Xato bo'lsa — qayta takrorlash navbatiga; to'g'ri bo'lsa — intervalni oshirish
  if ok then
    update public.review_items
       set interval_days = least(interval_days * 2, 60),
           due_at = now() + make_interval(days => least(interval_days * 2, 60))
     where user_id = auth.uid() and exercise_id = p_exercise_id;
  else
    insert into public.review_items (user_id, exercise_id, due_at, interval_days, lapses)
    values (auth.uid(), p_exercise_id, now() + interval '1 day', 1, 1)
    on conflict (user_id, exercise_id)
    do update set due_at = now() + interval '1 day', interval_days = 1,
                  lapses = public.review_items.lapses + 1;
  end if;

  return jsonb_build_object('correct', ok, 'correct_answer', ans.answer -> 'value',
                            'explanation', ans.explanation);
exception when invalid_text_representation then
  return jsonb_build_object('correct', false, 'correct_answer', ans.answer -> 'value',
                            'explanation', ans.explanation);
end $$;

-- Darsni yakunlash: progress, XP va streak
create or replace function public.complete_lesson(p_lesson_id uuid, p_correct int, p_total int) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid     uuid := auth.uid();
  score   numeric;
  reward  int;
  first   boolean;
  prof    public.profiles;
  today   date := (now() at time zone 'Asia/Tashkent')::date;
  gained  int;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_total <= 0 or p_correct < 0 or p_correct > p_total then raise exception 'bad score'; end if;

  select xp_reward into reward from public.lessons where id = p_lesson_id and is_published;
  if not found then raise exception 'lesson not available'; end if;

  score := round(p_correct::numeric / p_total, 3);
  select not exists (select 1 from public.lesson_progress
                     where user_id = uid and lesson_id = p_lesson_id and completed_at is not null)
    into first;

  insert into public.lesson_progress (user_id, lesson_id, best_score, attempts, completed_at)
  values (uid, p_lesson_id, score, 1, case when score >= 0.6 then now() end)
  on conflict (user_id, lesson_id) do update
    set best_score   = greatest(public.lesson_progress.best_score, excluded.best_score),
        attempts     = public.lesson_progress.attempts + 1,
        completed_at = coalesce(public.lesson_progress.completed_at, excluded.completed_at);

  -- birinchi marta to'liq XP, takrorlaganda kamroq
  gained := case when first then ceil(reward * score) else ceil(reward * score / 3) end;

  select * into prof from public.profiles where id = uid for update;
  update public.profiles set
    xp = xp + gained,
    streak_days = case
      when prof.last_active_on = today then prof.streak_days
      when prof.last_active_on = today - 1 then prof.streak_days + 1
      else 1 end,
    last_active_on = today
  where id = uid
  returning * into prof;

  if gained > 0 then
    insert into public.xp_events (user_id, amount, reason) values (uid, gained, 'lesson_complete');
  end if;

  return jsonb_build_object('score', score, 'xp_gained', gained,
                            'xp_total', prof.xp, 'streak', prof.streak_days);
end $$;

-- Taklif kodi orqali guruhga qo'shilish
create or replace function public.join_group(p_invite_code text) returns uuid
language plpgsql security definer set search_path = '' as $$
declare gid uuid;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  select id into gid from public.groups where invite_code = upper(trim(p_invite_code));
  if gid is null then raise exception 'invalid invite code'; end if;
  insert into public.group_members (group_id, user_id) values (gid, auth.uid()) on conflict do nothing;
  return gid;
end $$;

-- Haftalik reyting
create or replace function public.weekly_leaderboard(p_limit int default 50)
returns table (user_id uuid, full_name text, avatar_url text, xp bigint)
language sql stable security definer set search_path = '' as $$
  select p.id, p.full_name, p.avatar_url, sum(e.amount)::bigint
  from public.xp_events e join public.profiles p on p.id = e.user_id
  where e.created_at >= date_trunc('week', now())
  group by p.id
  order by 4 desc
  limit least(p_limit, 100);
$$;

-- ═══════════════════════════ RUXSATLAR (GRANT) ═══════════════════════════
revoke all on all tables in schema public from anon, authenticated;
revoke execute on all functions in schema public from public, anon, authenticated;
-- RLS qoidalari ichida ishlatiladigan yordamchilar
grant execute on function public.is_admin() to anon;
grant execute on function public.is_group_member(uuid), public.is_group_teacher(uuid) to authenticated;

-- Katalog: hamma (mehmon ham) o'qiy oladi
grant select on public.tracks, public.levels, public.units, public.lessons, public.plans to anon, authenticated;

-- Tizimga kirganlar
grant select on public.exercises, public.exams, public.exam_sections, public.exam_items,
               public.groups, public.group_members, public.assignments,
               public.attempts, public.attempt_answers, public.enrollments, public.lesson_progress,
               public.review_items, public.xp_events, public.subscriptions, public.payments,
               public.user_goals, public.profiles
  to authenticated;
grant select, insert, update, delete on public.exercise_answers, public.ai_generation_jobs to authenticated;
grant insert, update, delete on public.tracks, public.levels, public.units, public.lessons,
                               public.exercises, public.exams, public.exam_sections, public.exam_items,
                               public.plans, public.groups, public.group_members, public.assignments
  to authenticated;
grant insert, delete on public.user_goals to authenticated;
grant insert, update on public.enrollments to authenticated;
grant insert on public.attempts, public.attempt_answers to authenticated;
-- profilda faqat shu ustunlarni o'zgartirish mumkin (rol, XP, streak — yo'q)
grant update (full_name, avatar_url, locale, onboarded) on public.profiles to authenticated;

grant execute on function public.check_answer(uuid, jsonb), public.complete_lesson(uuid, int, int),
                          public.join_group(text), public.weekly_leaderboard(int),
                          public.has_active_subscription(uuid), public.is_admin(),
                          public.is_approved_teacher()
  to authenticated;

-- ═══════════════════════════ RLS ═══════════════════════════
alter table public.profiles           enable row level security;
alter table public.user_goals         enable row level security;
alter table public.tracks             enable row level security;
alter table public.levels             enable row level security;
alter table public.units              enable row level security;
alter table public.lessons            enable row level security;
alter table public.groups             enable row level security;
alter table public.group_members      enable row level security;
alter table public.ai_generation_jobs enable row level security;
alter table public.exercises          enable row level security;
alter table public.exercise_answers   enable row level security;
alter table public.exams              enable row level security;
alter table public.exam_sections      enable row level security;
alter table public.exam_items         enable row level security;
alter table public.attempts           enable row level security;
alter table public.attempt_answers    enable row level security;
alter table public.enrollments        enable row level security;
alter table public.lesson_progress    enable row level security;
alter table public.review_items       enable row level security;
alter table public.xp_events          enable row level security;
alter table public.assignments        enable row level security;
alter table public.plans              enable row level security;
alter table public.subscriptions      enable row level security;
alter table public.payments           enable row level security;

-- profiles
create policy "profil: o'zi, admin, guruh o'qituvchisi" on public.profiles for select to authenticated
  using (id = (select auth.uid()) or (select public.is_admin())
         or exists (select 1 from public.group_members gm join public.groups g on g.id = gm.group_id
                    where gm.user_id = profiles.id and g.teacher_id = (select auth.uid())));
create policy "profil: o'zini tahrirlash" on public.profiles for update to authenticated
  using (id = (select auth.uid())) with check (id = (select auth.uid()));

-- user_goals
create policy "maqsadlar: o'ziniki" on public.user_goals for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- katalog
create policy "yo'nalishlar: e'lon qilingan" on public.tracks for select to anon, authenticated
  using (is_published or (select public.is_admin()));
create policy "darajalar: ko'rish" on public.levels for select to anon, authenticated
  using (exists (select 1 from public.tracks t where t.id = track_id and (t.is_published or (select public.is_admin()))));
create policy "bo'limlar: ko'rish" on public.units for select to anon, authenticated using (true);
create policy "darslar: e'lon qilingan" on public.lessons for select to anon, authenticated
  using (is_published or (select public.is_admin()));
create policy "planlar: faol" on public.plans for select to anon, authenticated
  using (is_active or (select public.is_admin()));

create policy "admin: tracks"   on public.tracks   for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: levels"   on public.levels   for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: units"    on public.units    for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: lessons"  on public.lessons  for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: plans"    on public.plans    for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: ai jobs"  on public.ai_generation_jobs for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

-- groups
create policy "guruh: o'qituvchi yoki a'zo ko'radi" on public.groups for select to authenticated
  using (teacher_id = (select auth.uid()) or public.is_group_member(id) or (select public.is_admin()));
create policy "guruh: tasdiqlangan o'qituvchi ochadi" on public.groups for insert to authenticated
  with check (teacher_id = (select auth.uid()) and (select public.is_approved_teacher()));
create policy "guruh: o'qituvchi tahrirlaydi" on public.groups for update to authenticated
  using (teacher_id = (select auth.uid())) with check (teacher_id = (select auth.uid()));
create policy "guruh: o'qituvchi o'chiradi" on public.groups for delete to authenticated
  using (teacher_id = (select auth.uid()));

create policy "a'zolar: ko'rish" on public.group_members for select to authenticated
  using (user_id = (select auth.uid()) or public.is_group_teacher(group_id) or (select public.is_admin()));
create policy "a'zolar: o'qituvchi chiqaradi yoki o'zi chiqadi" on public.group_members for delete to authenticated
  using (user_id = (select auth.uid()) or public.is_group_teacher(group_id));

create policy "vazifa: ko'rish" on public.assignments for select to authenticated
  using (public.is_group_teacher(group_id) or public.is_group_member(group_id));
create policy "vazifa: o'qituvchi boshqaradi" on public.assignments for all to authenticated
  using (public.is_group_teacher(group_id)) with check (public.is_group_teacher(group_id));

-- exercises
create policy "mashq: tasdiqlangan" on public.exercises for select to authenticated
  using ((status = 'approved' and (group_id is null or public.is_group_member(group_id)))
         or (group_id is not null and public.is_group_teacher(group_id))
         or (select public.is_admin()));
create policy "mashq: admin" on public.exercises for all to authenticated
  using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "mashq: o'qituvchi o'z guruhiga" on public.exercises for all to authenticated
  using (group_id is not null and public.is_group_teacher(group_id))
  with check (group_id is not null and public.is_group_teacher(group_id) and source = 'teacher');

create policy "javob kaliti: admin yoki guruh o'qituvchisi" on public.exercise_answers for all to authenticated
  using ((select public.is_admin()) or exists (select 1 from public.exercises e
          where e.id = exercise_id and e.group_id is not null and public.is_group_teacher(e.group_id)))
  with check ((select public.is_admin()) or exists (select 1 from public.exercises e
          where e.id = exercise_id and e.group_id is not null and public.is_group_teacher(e.group_id)));

-- exams
create policy "imtihon: e'lon qilingan" on public.exams for select to authenticated
  using (is_published or (select public.is_admin()));
create policy "imtihon bo'limi: ko'rish" on public.exam_sections for select to authenticated using (true);
create policy "imtihon savoli: ko'rish" on public.exam_items for select to authenticated using (true);
create policy "admin: exams"    on public.exams         for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: sections" on public.exam_sections for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "admin: items"    on public.exam_items    for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

-- urinishlar
create policy "urinish: o'ziniki" on public.attempts for select to authenticated
  using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy "urinish: boshlash" on public.attempts for insert to authenticated
  with check (user_id = (select auth.uid()) and status = 'in_progress' and raw_score is null);
create policy "urinish javoblari: o'ziniki" on public.attempt_answers for select to authenticated
  using (exists (select 1 from public.attempts a where a.id = attempt_id and a.user_id = (select auth.uid())));
create policy "urinish javoblari: yozish" on public.attempt_answers for insert to authenticated
  with check (is_correct is null and points is null and exists (select 1 from public.attempts a
              where a.id = attempt_id and a.user_id = (select auth.uid()) and a.status = 'in_progress'));

-- progress
create policy "yozilish: o'ziniki" on public.enrollments for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "dars progressi: o'ziniki" on public.lesson_progress for select to authenticated
  using (user_id = (select auth.uid()));
create policy "takrorlash: o'ziniki" on public.review_items for select to authenticated
  using (user_id = (select auth.uid()));
create policy "xp: o'ziniki" on public.xp_events for select to authenticated
  using (user_id = (select auth.uid()));

-- obuna va to'lov: faqat ko'rish (yozish Edge Function orqali, service role bilan)
create policy "obuna: o'ziniki" on public.subscriptions for select to authenticated
  using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy "to'lov: o'ziniki" on public.payments for select to authenticated
  using (user_id = (select auth.uid()) or (select public.is_admin()));
