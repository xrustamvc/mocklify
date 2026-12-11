-- Onboarding v2: ism/familiya/yosh, username, asosiy yo'nalish va tanlovlar.
alter table public.profiles
  add column if not exists first_name text,
  add column if not exists last_name  text,
  add column if not exists birth_year int,
  add column if not exists username   text,
  add column if not exists main_goal  text;

alter table public.profiles drop constraint if exists profiles_username_format;
alter table public.profiles add constraint profiles_username_format
  check (username is null or username ~ '^[a-z0-9_.]{3,20}$');
alter table public.profiles drop constraint if exists profiles_main_goal_check;
alter table public.profiles add constraint profiles_main_goal_check
  check (main_goal is null or main_goal in ('language', 'certificate', 'subject', 'dtm', 'teacher'));
create unique index if not exists profiles_username_key on public.profiles (username);

create table if not exists public.user_interests (
  user_id uuid not null references public.profiles (id) on delete cascade,
  kind    text not null,
  item    text not null,
  primary key (user_id, kind, item)
);
alter table public.user_interests enable row level security;
create policy "qiziqishlar: o'ziniki" on public.user_interests for select to authenticated
  using (user_id = (select auth.uid()) or (select public.is_admin()));
grant select on public.user_interests to authenticated;

-- Har bir yo'nalish uchun ruxsat etilgan tanlovlar (frontenddagi ro'yxat bilan bir xil)
create or replace function public.interest_items(p_goal text) returns text[]
language sql immutable set search_path = '' as $$
  select case p_goal
    when 'language' then array['en','ru','ko','zh','tr','de','ar','ja','fr','es']
    when 'certificate' then array['ielts','sat','cefr','toefl','duolingo','topik','hsk','jlpt','goethe',
      'ms-math','ms-history','ms-mother-tongue','ms-biology','ms-chemistry','ms-law','ms-physics','ms-english']
    when 'subject' then array['math','physics','chemistry','biology','history','mother-tongue','geography',
      'law','informatics','english']
    when 'dtm' then array['math','physics','chemistry','biology','history','mother-tongue','english',
      'geography','law','russian']
    when 'teacher' then array['en','ru','ko','zh','tr','de','math','physics','chemistry','biology','history',
      'mother-tongue','geography','law','informatics','ielts','sat','cefr']
  end;
$$;

create or replace function public.username_available(p_username text) returns boolean
language sql stable security definer set search_path = '' as $$
  select lower(p_username) ~ '^[a-z0-9_.]{3,20}$'
     and not exists (select 1 from public.profiles where username = lower(p_username) and id <> auth.uid());
$$;
revoke execute on function public.username_available(text) from public, anon;
grant execute on function public.username_available(text) to authenticated;

create or replace function public.save_profile(p_first text, p_last text, p_age int, p_username text) returns void
language plpgsql security definer set search_path = '' as $$
declare f text := nullif(trim(p_first), ''); l text := nullif(trim(p_last), ''); u text := lower(trim(p_username));
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if f is null or length(f) > 50 or l is null or length(l) > 50 then raise exception 'invalid_name'; end if;
  if p_age is null or p_age < 7 or p_age > 99 then raise exception 'invalid_age'; end if;
  if u !~ '^[a-z0-9_.]{3,20}$' then raise exception 'invalid_username'; end if;
  if exists (select 1 from public.profiles where username = u and id <> auth.uid()) then raise exception 'username_taken'; end if;
  update public.profiles set first_name = f, last_name = l, full_name = f || ' ' || l,
         birth_year = extract(year from now())::int - p_age, username = u, updated_at = now()
   where id = auth.uid();
exception when unique_violation then raise exception 'username_taken';
end $$;
revoke execute on function public.save_profile(text, text, int, text) from public, anon;
grant execute on function public.save_profile(text, text, int, text) to authenticated;

create or replace function public.finish_onboarding(p_goal text, p_items text[]) returns void
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); allowed text[] := public.interest_items(p_goal); items text[];
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if allowed is null then raise exception 'invalid_goal'; end if;
  if not exists (select 1 from public.profiles where id = uid and username is not null) then raise exception 'profile_incomplete'; end if;
  select coalesce(array_agg(distinct x), '{}') into items from unnest(p_items) x where x = any(allowed);
  if cardinality(items) = 0 then raise exception 'pick_one'; end if;
  if p_goal = 'dtm' and cardinality(items) > 2 then raise exception 'dtm_max_two'; end if;

  delete from public.user_interests where user_id = uid;
  insert into public.user_interests (user_id, kind, item) select uid, p_goal, x from unnest(items) x;

  delete from public.user_goals where user_id = uid;
  insert into public.user_goals (user_id, goal) values (uid, case p_goal
    when 'language' then 'language'::public.goal when 'subject' then 'subject'::public.goal else 'exam'::public.goal end);

  update public.profiles set main_goal = p_goal, onboarded = true, updated_at = now(),
         role = case when p_goal = 'teacher' and role = 'student' then 'teacher'::public.user_role else role end,
         teacher_status = case when p_goal = 'teacher' and role = 'student' then 'pending'::public.teacher_status else teacher_status end
   where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[]) from public, anon;
grant execute on function public.finish_onboarding(text, text[]) to authenticated;
