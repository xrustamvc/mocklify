-- SAT Daily: har kuni 10 ta savol (5 Reading and Writing + 5 Math), alohida savollar bazasidan.
-- Qiyinlik har bo'lim bo'yicha foydalanuvchining oxirgi javoblariga moslashadi,
-- zaif domenlardan ko'proq savol beriladi. Javob darhol tekshiriladi va izoh ko'rsatiladi.

create table if not exists public.sat_daily_q (
  id uuid primary key default gen_random_uuid(),
  code text unique not null,
  section text not null check (section in ('rw', 'math')),
  domain text not null,
  difficulty smallint not null check (difficulty between 1 and 3),
  passage text,
  question text not null,
  options jsonb,                 -- ["A matni", "B", "C", "D"] yoki null (javob yoziladi)
  answer jsonb not null,         -- {"value":"B"} yoki {"accepted":["3/2","1.5"]}
  explanation text,
  tbl jsonb,
  created_at timestamptz not null default now()
);
create index if not exists sat_daily_q_pick on public.sat_daily_q (section, domain, difficulty);
alter table public.sat_daily_q enable row level security;   -- to'g'ridan-to'g'ri o'qib bo'lmaydi (javoblar yashirin)

create table if not exists public.sat_daily_assign (
  user_id uuid not null references auth.users on delete cascade,
  day date not null,
  pos smallint not null,
  q_id uuid not null references public.sat_daily_q on delete cascade,
  response text,
  correct boolean,
  answered_at timestamptz,
  primary key (user_id, day, pos)
);
create index if not exists sat_daily_assign_q on public.sat_daily_assign (user_id, q_id);
alter table public.sat_daily_assign enable row level security;

create table if not exists public.sat_daily_days (
  user_id uuid not null references auth.users on delete cascade,
  day date not null,
  correct int not null,
  total int not null,
  xp int not null default 0,
  gems int not null default 0,
  finished_at timestamptz not null default now(),
  primary key (user_id, day)
);
alter table public.sat_daily_days enable row level security;
drop policy if exists sat_daily_days_own on public.sat_daily_days;
create policy sat_daily_days_own on public.sat_daily_days for select to authenticated using (user_id = auth.uid());

-- Bo'lim bo'yicha maqsadli qiyinlik: oxirgi 20 javob aniqligiga qarab
create or replace function public._sat_daily_level(p_user uuid, p_section text) returns int
language sql stable security definer set search_path = '' as $$
  select case when count(*) < 5 then 2
              when avg(case when x.correct then 1 else 0 end) >= 0.75 then 3
              when avg(case when x.correct then 1 else 0 end) >= 0.45 then 2
              else 1 end
  from (select a.correct from public.sat_daily_assign a join public.sat_daily_q q on q.id = a.q_id
         where a.user_id = p_user and q.section = p_section and a.correct is not null
         order by a.answered_at desc limit 20) x;
$$;

-- Bir bo'lim uchun bugungi 5 ta savolni tanlaydi
create or replace function public._sat_daily_pick(p_user uuid, p_day date, p_section text, p_start int) returns void
language plpgsql security definer set search_path = '' as $$
declare lvl int := public._sat_daily_level(p_user, p_section); doms text[]; plan_d text[]; plan_l int[]; k int; q uuid;
begin
  -- domenlarni zaifidan kuchliga qarab saralaymiz (kam javob berilgani zaif deb hisoblanadi)
  select array_agg(d.domain order by d.acc, random()) into doms from (
    select q.domain, coalesce(avg(case when a.correct then 1.0 when a.correct = false then 0 end), 0.5) acc
      from public.sat_daily_q q
      left join public.sat_daily_assign a on a.q_id = q.id and a.user_id = p_user and a.correct is not null
     where q.section = p_section group by q.domain) d;
  if doms is null then return; end if;
  plan_d := array[doms[1], doms[1], doms[least(2, cardinality(doms))], doms[least(3, cardinality(doms))], doms[least(4, cardinality(doms))]];
  plan_l := array[greatest(lvl - 1, 1), lvl, lvl, lvl, least(lvl + 1, 3)];

  for k in 1..5 loop
    q := null;
    -- 1) ko'rilmagan, shu domen va qiyinlikda
    select x.id into q from public.sat_daily_q x
     where x.section = p_section and x.domain = plan_d[k] and x.difficulty = plan_l[k]
       and not exists (select 1 from public.sat_daily_assign a where a.user_id = p_user and a.q_id = x.id)
     order by random() limit 1;
    -- 2) ko'rilmagan, shu bo'limda, qiyinligi eng yaqini
    if q is null then
      select x.id into q from public.sat_daily_q x
       where x.section = p_section
         and not exists (select 1 from public.sat_daily_assign a where a.user_id = p_user and a.q_id = x.id)
       order by abs(x.difficulty - plan_l[k]), (x.domain = plan_d[k]) desc, random() limit 1;
    end if;
    -- 3) hammasi ko'rilgan bo'lsa: avval xato qilinganlar, keyin eng eski ko'rilganlar (bugungilar bundan mustasno)
    if q is null then
      select x.id into q from public.sat_daily_q x
        join lateral (select bool_or(a.correct = false) wrong, max(a.day) last_day from public.sat_daily_assign a
                       where a.user_id = p_user and a.q_id = x.id) s on true
       where x.section = p_section
         and not exists (select 1 from public.sat_daily_assign a where a.user_id = p_user and a.q_id = x.id and a.day = p_day)
       order by s.wrong desc nulls last, s.last_day nulls first, random() limit 1;
    end if;
    if q is not null then
      insert into public.sat_daily_assign (user_id, day, pos, q_id) values (p_user, p_day, p_start + k - 1, q);
    end if;
  end loop;
end $$;

create or replace function public._sat_daily_item(a public.sat_daily_assign) returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('pos', a.pos, 'id', q.id, 'section', q.section, 'domain', q.domain, 'difficulty', q.difficulty,
           'passage', q.passage, 'question', q.question, 'options', q.options, 'tbl', q.tbl,
           'response', a.response, 'correct', a.correct)
         || case when a.answered_at is not null then jsonb_build_object(
              'answer', coalesce(q.answer->>'value', q.answer->'accepted'->>0), 'explanation', q.explanation) else '{}'::jsonb end
  from public.sat_daily_q q where q.id = a.q_id;
$$;

create or replace function public.sat_daily_today() returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); today date := (now() at time zone 'Asia/Tashkent')::date; items jsonb; fin public.sat_daily_days;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.sat_daily_assign where user_id = uid and day = today) then
    perform pg_advisory_xact_lock(hashtext('sat_daily' || uid::text));
    if not exists (select 1 from public.sat_daily_assign where user_id = uid and day = today) then
      perform public._sat_daily_pick(uid, today, 'rw', 1);
      perform public._sat_daily_pick(uid, today, 'math', 6);
    end if;
  end if;
  select coalesce(jsonb_agg(public._sat_daily_item(a) order by a.pos), '[]') into items
    from public.sat_daily_assign a where a.user_id = uid and a.day = today;
  select * into fin from public.sat_daily_days where user_id = uid and day = today;
  return jsonb_build_object(
    'day', today, 'items', items,
    'finished', fin.user_id is not null,
    'result', case when fin.user_id is not null then jsonb_build_object('correct', fin.correct, 'total', fin.total, 'xp', fin.xp, 'gems', fin.gems) end,
    'levels', jsonb_build_object('rw', public._sat_daily_level(uid, 'rw'), 'math', public._sat_daily_level(uid, 'math')),
    'days_done', (select count(*) from public.sat_daily_days where user_id = uid),
    'streak', (select streak_days from public.profiles where id = uid));
end $$;

create or replace function public.sat_daily_answer(p_pos int, p_response text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); today date := (now() at time zone 'Asia/Tashkent')::date; a public.sat_daily_assign; q public.sat_daily_q; ok boolean;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_response is null or length(trim(p_response)) = 0 or length(p_response) > 40 then raise exception 'bad_response'; end if;
  select * into a from public.sat_daily_assign where user_id = uid and day = today and pos = p_pos for update;
  if not found then raise exception 'not_assigned'; end if;
  if a.answered_at is null then
    select * into q from public.sat_daily_q where id = a.q_id;
    ok := public._sat_ok(q.answer, to_jsonb(trim(p_response)));
    update public.sat_daily_assign set response = trim(p_response), correct = ok, answered_at = now()
     where user_id = uid and day = today and pos = p_pos returning * into a;
  end if;
  return public._sat_daily_item(a);
end $$;

create or replace function public.sat_daily_finish() returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); today date := (now() at time zone 'Asia/Tashkent')::date;
        n int; c int; open int; xp int; gems int := 0; fin public.sat_daily_days;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into fin from public.sat_daily_days where user_id = uid and day = today;
  if found then
    return jsonb_build_object('correct', fin.correct, 'total', fin.total, 'xp', fin.xp, 'gems', fin.gems, 'again', true,
                              'streak', (select streak_days from public.profiles where id = uid));
  end if;
  select count(*), count(*) filter (where correct), count(*) filter (where answered_at is null)
    into n, c, open from public.sat_daily_assign where user_id = uid and day = today;
  if n = 0 then raise exception 'not_assigned'; end if;
  if open > 0 then raise exception 'not_finished'; end if;
  xp := 10 + 2 * c;
  perform public._give_xp(uid, xp, 'sat_daily');
  if c >= ceil(n * 0.6) then gems := gems + public._give_gems(uid, 1, 'sat_daily', today::text); end if;
  if c = n then gems := gems + public._give_gems(uid, 1, 'sat_daily_perfect', today::text); end if;
  insert into public.sat_daily_days (user_id, day, correct, total, xp, gems) values (uid, today, c, n, xp, gems);
  return jsonb_build_object('correct', c, 'total', n, 'xp', xp, 'gems', gems, 'again', false,
                            'streak', (select streak_days from public.profiles where id = uid));
end $$;

-- Admin import (pg_net orqali): kod bo'yicha yangilaydi
create or replace function public.import_sat_daily(p jsonb) returns int
language plpgsql security definer set search_path = '' as $$
declare x jsonb; n int := 0;
begin
  for x in select * from jsonb_array_elements(p) loop
    insert into public.sat_daily_q (code, section, domain, difficulty, passage, question, options, answer, explanation, tbl)
    values (x->>'code', x->>'section', x->>'domain', (x->>'difficulty')::smallint, x->>'passage', x->>'question',
            x->'options', x->'answer', x->>'explanation', x->'tbl')
    on conflict (code) do update set section = excluded.section, domain = excluded.domain, difficulty = excluded.difficulty,
      passage = excluded.passage, question = excluded.question, options = excluded.options, answer = excluded.answer,
      explanation = excluded.explanation, tbl = excluded.tbl;
    n := n + 1;
  end loop;
  return n;
end $$;

-- Dashboard: SAT Daily ham "bugungi daily bajarildi" hisoblanadi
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
                        or exists (select 1 from public.sat_daily_days sd where sd.user_id = uid and sd.day = today)
  );
end $$;

revoke execute on function public._sat_daily_level(uuid, text), public._sat_daily_pick(uuid, date, text, int),
  public._sat_daily_item(public.sat_daily_assign), public.import_sat_daily(jsonb) from public, anon, authenticated;
revoke execute on function public.sat_daily_today(), public.sat_daily_answer(int, text), public.sat_daily_finish() from public, anon;
grant execute on function public.sat_daily_today(), public.sat_daily_answer(int, text), public.sat_daily_finish() to authenticated;
