-- O'yinlar: real odam bilan 1v1. Raqib faqat bir xil ligada (division) va bir xil darajada (A1–C1) topiladi.
-- O'yinlar: word_rush, true_false, paraphrase, streak, sentence, duel.
-- Savollar va javob kalitlari serverda; javoblar faqat game_answer orqali tekshiriladi.

create table if not exists public.game_bank (
  level text primary key check (level in ('A1','A2','B1','B2','C1')),
  data  jsonb not null
);

create table if not exists public.game_rooms (
  id          uuid primary key default gen_random_uuid(),
  game        text not null check (game in ('word_rush','true_false','paraphrase','streak','sentence','duel')),
  level       text not null,
  division    smallint not null,
  status      text not null default 'waiting' check (status in ('waiting','playing','done','cancelled')),
  host        uuid not null references public.profiles(id) on delete cascade,
  questions   jsonb not null default '[]'::jsonb,
  created_at  timestamptz not null default now(),
  started_at  timestamptz,
  ends_at     timestamptz,
  finished_at timestamptz,
  winner      uuid
);
create index if not exists game_rooms_wait_idx on public.game_rooms (game, level, division, created_at) where status = 'waiting';

create table if not exists public.game_keys (
  room_id uuid not null references public.game_rooms(id) on delete cascade,
  idx     int not null,
  answer  jsonb not null,
  primary key (room_id, idx)
);

create table if not exists public.game_players (
  room_id     uuid not null references public.game_rooms(id) on delete cascade,
  user_id     uuid not null references public.profiles(id) on delete cascade,
  score       int not null default 0,
  correct     int not null default 0,
  answered    int not null default 0,
  streak      int not null default 0,
  best_streak int not null default 0,
  alive       boolean not null default true,
  finished_at timestamptz,
  xp          int,
  gems        int,
  primary key (room_id, user_id)
);
create index if not exists game_players_user_idx on public.game_players (user_id);

create table if not exists public.game_answers (
  room_id uuid not null references public.game_rooms(id) on delete cascade,
  user_id uuid not null,
  idx     int not null,
  correct boolean not null,
  points  int not null default 0,
  at      timestamptz not null default now(),
  primary key (room_id, user_id, idx)
);

-- Hammasi faqat RPC orqali
alter table public.game_bank enable row level security;
alter table public.game_rooms enable row level security;
alter table public.game_keys enable row level security;
alter table public.game_players enable row level security;
alter table public.game_answers enable row level security;
revoke all on public.game_bank, public.game_rooms, public.game_keys, public.game_players, public.game_answers from anon, authenticated;
grant all on public.game_bank, public.game_rooms, public.game_keys, public.game_players, public.game_answers to service_role;

-- O'yin sozlamalari: davomiylik (soniya) va savollar soni
create or replace function public._game_conf(p_game text) returns jsonb
language sql immutable set search_path = '' as $$
  select case p_game
    when 'word_rush'  then '{"dur":60,"n":40}'::jsonb
    when 'true_false' then '{"dur":60,"n":50}'::jsonb
    when 'paraphrase' then '{"dur":150,"n":8}'::jsonb
    when 'streak'     then '{"dur":120,"n":60}'::jsonb
    when 'sentence'   then '{"dur":120,"n":12}'::jsonb
    when 'duel'       then '{"dur":120,"n":10,"step":12}'::jsonb
  end;
$$;

-- Bitta savol yasash. t: wr (so'z → tarjima), tf (to'g'ri/noto'g'ri), pp (paraphrase), sb (gap yig'ish)
create or replace function public._game_q(p_bank jsonb, p_type text, p_used text[]) returns jsonb
language plpgsql volatile set search_path = '' as $$
declare w jsonb; o jsonb; truth boolean; opts jsonb; ans jsonb; s jsonb; p jsonb; ord int[];
begin
  if p_type = 'wr' then
    select v into w from jsonb_array_elements(p_bank -> 'words') v where not (v ->> 'k' = any(p_used)) order by random() limit 1;
    if w is null then select v into w from jsonb_array_elements(p_bank -> 'words') v order by random() limit 1; end if;
    select jsonb_agg(k order by random()) into opts from (
      select w ->> 'k' k union all
      (select v ->> 'k' from jsonb_array_elements(p_bank -> 'words') v where v ->> 'k' <> w ->> 'k' order by random() limit 3)) x;
    return jsonb_build_object('q', jsonb_build_object('t','wr','en', w ->> 'en','a', w ->> 'a','o', opts), 'ans', to_jsonb(w ->> 'k'), 'key', w ->> 'k');
  elsif p_type = 'tf' then
    select v into w from jsonb_array_elements(p_bank -> 'words') v where not (v ->> 'k' = any(p_used)) order by random() limit 1;
    if w is null then select v into w from jsonb_array_elements(p_bank -> 'words') v order by random() limit 1; end if;
    truth := random() < 0.5;
    if truth then o := w;
    else select v into o from jsonb_array_elements(p_bank -> 'words') v where v ->> 'k' <> w ->> 'k' order by random() limit 1; end if;
    return jsonb_build_object('q', jsonb_build_object('t','tf','en', w ->> 'en','a', w ->> 'a','k', o ->> 'k'), 'ans', to_jsonb(truth), 'key', w ->> 'k');
  elsif p_type = 'pp' then
    select v into p from jsonb_array_elements(p_bank -> 'para') v where not (v ->> 's' = any(p_used)) order by random() limit 1;
    if p is null then select v into p from jsonb_array_elements(p_bank -> 'para') v order by random() limit 1; end if;
    select array_agg(i order by random()) into ord from generate_series(0, 2) i;
    return jsonb_build_object('q', jsonb_build_object('t','pp','s', p ->> 's','o', jsonb_build_array(p -> 'o' -> ord[1], p -> 'o' -> ord[2], p -> 'o' -> ord[3])),
                              'ans', to_jsonb(array_position(ord, 0) - 1), 'key', p ->> 's');
  else -- sb
    select v into s from jsonb_array_elements(p_bank -> 'sents') v where not (v ->> 'k' = any(p_used)) order by random() limit 1;
    if s is null then select v into s from jsonb_array_elements(p_bank -> 'sents') v order by random() limit 1; end if;
    select jsonb_agg(x order by random()) into opts from jsonb_array_elements_text(s -> 'w') x;
    return jsonb_build_object('q', jsonb_build_object('t','sb','k', s ->> 'k','a', s ->> 'a','w', opts),
                              'ans', to_jsonb(public.norm_text(s ->> 'en')), 'key', s ->> 'k');
  end if;
end $$;

-- Xona uchun savollar va kalitlarni yaratish
create or replace function public._game_fill(p_room uuid) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.game_rooms; bank jsonb; n int; i int; t text; g jsonb; used text[] := '{}'; qs jsonb := '[]'::jsonb;
  mix text[];
begin
  select * into r from public.game_rooms where id = p_room;
  select data into bank from public.game_bank where level = r.level;
  n := (public._game_conf(r.game) ->> 'n')::int;
  mix := case r.game
    when 'word_rush' then array['wr'] when 'true_false' then array['tf'] when 'paraphrase' then array['pp']
    when 'sentence' then array['sb'] when 'streak' then array['wr','tf','wr','tf','sb']
    else array['wr','tf','sb','pp','wr','tf','sb','wr','pp','tf'] end;
  for i in 0 .. n - 1 loop
    t := mix[1 + (case when r.game in ('streak') then floor(random() * array_length(mix, 1))::int else i % array_length(mix, 1) end)];
    g := public._game_q(bank, t, used);
    used := used || (g ->> 'key');
    qs := qs || jsonb_build_array(g -> 'q');
    insert into public.game_keys (room_id, idx, answer) values (p_room, i, g -> 'ans');
  end loop;
  update public.game_rooms set questions = qs where id = p_room;
end $$;

-- Foydalanuvchi darajasi va ligasi
create or replace function public._game_bucket(p_user uuid) returns table (level text, division smallint)
language sql stable security definer set search_path = '' as $$
  select public.daily_start_level(p_user), p.division from public.profiles p where p.id = p_user;
$$;

-- O'yinni yakunlash: g'olib, XP (kuniga 50 tagacha) va olmos (g'alaba uchun 1, kuniga 3 tagacha)
create or replace function public._game_finalize(p_room uuid) returns void
language plpgsql security definer set search_path = '' as $$
declare r public.game_rooms; pl record; top int; cnt int; win uuid; today_start timestamptz; got int; cap int; v_xp int; v_gm int;
begin
  select * into r from public.game_rooms where id = p_room for update;
  if r.status <> 'playing' then return; end if;
  select max(score), count(*) filter (where score = (select max(score) from public.game_players where room_id = p_room))
    into top, cnt from public.game_players where room_id = p_room;
  if cnt = 1 then select user_id into win from public.game_players where room_id = p_room and score = top; end if;
  update public.game_rooms set status = 'done', finished_at = now(), winner = win where id = p_room;
  today_start := ((now() at time zone 'Asia/Tashkent')::date)::timestamp at time zone 'Asia/Tashkent';
  for pl in select * from public.game_players where room_id = p_room loop
    if pl.answered = 0 then
      update public.game_players set xp = 0, gems = 0, finished_at = coalesce(finished_at, now()) where room_id = p_room and user_id = pl.user_id;
      continue;
    end if;
    v_xp := case when win = pl.user_id then 10 when win is null then 6 else 3 end;
    select coalesce(sum(amount), 0) into got from public.xp_events where user_id = pl.user_id and reason = 'game' and created_at >= today_start;
    v_xp := greatest(0, least(v_xp, 50 - got));
    perform public._give_xp(pl.user_id, v_xp, 'game');
    v_gm := 0;
    if win = pl.user_id then
      select count(*) into cap from public.gem_events where user_id = pl.user_id and reason = 'game_win' and created_at >= today_start;
      if cap < 3 then v_gm := public._give_gems(pl.user_id, 1, 'game_win', p_room::text); end if;
    end if;
    update public.game_players set xp = v_xp, gems = v_gm, finished_at = coalesce(finished_at, now()) where room_id = p_room and user_id = pl.user_id;
  end loop;
end $$;

-- Holat: savollar (o'yin boshlangach), o'yinchilar, natija
create or replace function public.game_state(p_room uuid) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); r public.game_rooms; players jsonb; done_all boolean;
begin
  if me is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.game_players where room_id = p_room and user_id = me) then raise exception 'not_in_room'; end if;
  select * into r from public.game_rooms where id = p_room;
  if r.status = 'playing' then
    select bool_and(finished_at is not null or not alive) into done_all from public.game_players where room_id = p_room;
    if now() > r.ends_at + interval '2 seconds' or done_all then
      perform public._game_finalize(p_room);
      select * into r from public.game_rooms where id = p_room;
    end if;
  end if;
  select jsonb_agg(public._card(p) || jsonb_build_object('me', gp.user_id = me, 'score', gp.score, 'correct', gp.correct, 'answered', gp.answered,
           'streak', gp.streak, 'best_streak', gp.best_streak, 'alive', gp.alive, 'finished', gp.finished_at is not null,
           'xp', gp.xp, 'gems', gp.gems, 'level', r.level) order by gp.user_id = me desc)
    into players from public.game_players gp join public.profiles p on p.id = gp.user_id where gp.room_id = p_room;
  return jsonb_build_object('id', r.id, 'game', r.game, 'status', r.status, 'level', r.level, 'division', r.division,
    'now', now(), 'started_at', r.started_at, 'ends_at', r.ends_at, 'winner', r.winner, 'conf', public._game_conf(r.game),
    'questions', case when r.status in ('playing','done') and now() >= r.started_at - interval '1 second' then r.questions else null end,
    'players', players);
end $$;

-- Raqib qidirish: bir xil o'yin, daraja va liga. Topilmasa — kutish xonasi ochiladi.
create or replace function public.game_find(p_game text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); b record; r public.game_rooms; conf jsonb;
begin
  if me is null then raise exception 'not authenticated'; end if;
  conf := public._game_conf(p_game);
  if conf is null then raise exception 'bad_game'; end if;
  select * into b from public._game_bucket(me);
  if not exists (select 1 from public.game_bank where level = b.level) then raise exception 'no_bank'; end if;

  -- eski kutish xonalarini yopamiz; davom etayotgan o'yinim bo'lsa — o'shani qaytaramiz
  update public.game_rooms set status = 'cancelled' where host = me and status = 'waiting' and (created_at < now() - interval '60 seconds' or game <> p_game);
  select gr.* into r from public.game_rooms gr join public.game_players gp on gp.room_id = gr.id and gp.user_id = me
   where gr.status = 'playing' and gr.ends_at > now() order by gr.started_at desc limit 1;
  if found then return public.game_state(r.id); end if;
  select * into r from public.game_rooms where host = me and status = 'waiting' and game = p_game limit 1;
  if found then return public.game_state(r.id); end if;

  select * into r from public.game_rooms
   where status = 'waiting' and game = p_game and level = b.level and division = b.division and host <> me
     and created_at > now() - interval '60 seconds'
   order by created_at limit 1 for update skip locked;
  if found then
    insert into public.game_players (room_id, user_id) values (r.id, me) on conflict do nothing;
    perform public._game_fill(r.id);
    update public.game_rooms set status = 'playing', started_at = now() + interval '4 seconds',
      ends_at = now() + interval '4 seconds' + make_interval(secs => (conf ->> 'dur')::int) where id = r.id;
    return public.game_state(r.id);
  end if;

  insert into public.game_rooms (game, level, division, host) values (p_game, b.level, b.division, me) returning * into r;
  insert into public.game_players (room_id, user_id) values (r.id, me);
  return public.game_state(r.id);
end $$;

create or replace function public.game_cancel(p_room uuid) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  update public.game_rooms set status = 'cancelled' where id = p_room and host = auth.uid() and status = 'waiting';
  -- boshlangan o'yindan chiqish: o'yinchi tugatgan hisoblanadi
  update public.game_players set finished_at = coalesce(finished_at, now())
   where room_id = p_room and user_id = auth.uid() and exists (select 1 from public.game_rooms where id = p_room and status = 'playing');
end $$;

-- Javob: serverda tekshiriladi. Poyga o'yinlarida savollar ketma-ket; duelda har savolga belgilangan vaqt.
create or replace function public.game_answer(p_room uuid, p_idx int, p_answer jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); r public.game_rooms; pl public.game_players; k jsonb; ok boolean; conf jsonb;
  step int; cur int; pts int := 0; left_s numeric; given text;
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into r from public.game_rooms where id = p_room;
  if r.status <> 'playing' or now() < r.started_at or now() > r.ends_at + interval '1 second' then raise exception 'not_running'; end if;
  select * into pl from public.game_players where room_id = p_room and user_id = me for update;
  if not found then raise exception 'not_in_room'; end if;
  if not pl.alive or pl.finished_at is not null then raise exception 'finished'; end if;
  conf := public._game_conf(r.game);

  if r.game = 'duel' then
    step := (conf ->> 'step')::int;
    cur := floor(extract(epoch from now() - r.started_at) / step)::int;
    if p_idx <> cur and not (p_idx = cur - 1 and extract(epoch from now() - r.started_at) - cur * step < 1.5) then raise exception 'wrong_question'; end if;
    if exists (select 1 from public.game_answers where room_id = p_room and user_id = me and idx = p_idx) then raise exception 'already'; end if;
  elsif p_idx <> pl.answered then raise exception 'wrong_question';
  end if;

  select answer into k from public.game_keys where room_id = p_room and idx = p_idx;
  if k is null then raise exception 'no_question'; end if;
  if jsonb_typeof(k) = 'string' and jsonb_typeof(p_answer) = 'array' then
    select string_agg(x, ' ' order by o) into given from jsonb_array_elements_text(p_answer) with ordinality t(x, o);
    ok := public.norm_text(given) = k #>> '{}';
  elsif jsonb_typeof(k) = 'string' then ok := (p_answer #>> '{}') = (k #>> '{}');
  else ok := p_answer = k;
  end if;

  if r.game = 'duel' then
    left_s := greatest(0, (p_idx + 1) * step - extract(epoch from now() - r.started_at));
    pts := case when ok then 100 + round(50 * left_s / step) else 0 end;
  else pts := case when ok then 1 else 0 end;
  end if;

  insert into public.game_answers (room_id, user_id, idx, correct, points) values (p_room, me, p_idx, ok, pts);
  update public.game_players set
    answered = answered + 1, correct = correct + ok::int, score = score + pts,
    streak = case when ok then streak + 1 else 0 end,
    best_streak = greatest(best_streak, case when ok then streak + 1 else 0 end),
    alive = case when r.game = 'streak' and not ok then false else alive end,
    finished_at = case when (r.game = 'streak' and not ok) or (r.game <> 'duel' and answered + 1 >= jsonb_array_length(r.questions)) then now() else finished_at end
  where room_id = p_room and user_id = me returning * into pl;

  return jsonb_build_object('correct', ok, 'answer', k, 'score', pl.score, 'streak', pl.streak, 'alive', pl.alive);
end $$;

-- Lobbi: mening darajam/ligam, har o'yinda hozir kutayotganlar soni, bugungi o'yinlar
create or replace function public.game_lobby() returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); b record; today_start timestamptz;
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into b from public._game_bucket(me);
  today_start := ((now() at time zone 'Asia/Tashkent')::date)::timestamp at time zone 'Asia/Tashkent';
  return jsonb_build_object('level', b.level, 'division', b.division,
    'waiting', coalesce((select jsonb_object_agg(game, n) from (select game, count(*) n from public.game_rooms
        where status = 'waiting' and level = b.level and division = b.division and host <> me and created_at > now() - interval '60 seconds' group by game) x), '{}'::jsonb),
    'today', (select jsonb_build_object('played', count(*), 'won', count(*) filter (where r.winner = me),
        'xp', coalesce(sum(gp.xp), 0), 'gems', coalesce(sum(gp.gems), 0))
        from public.game_players gp join public.game_rooms r on r.id = gp.room_id
        where gp.user_id = me and r.status = 'done' and r.finished_at >= today_start));
end $$;

revoke execute on function public._game_conf(text), public._game_q(jsonb, text, text[]), public._game_fill(uuid),
  public._game_bucket(uuid), public._game_finalize(uuid) from public, anon, authenticated;
revoke execute on function public.game_state(uuid), public.game_find(text), public.game_cancel(uuid),
  public.game_answer(uuid, int, jsonb), public.game_lobby() from public, anon;
grant execute on function public.game_state(uuid), public.game_find(text), public.game_cancel(uuid),
  public.game_answer(uuid, int, jsonb), public.game_lobby() to authenticated;
