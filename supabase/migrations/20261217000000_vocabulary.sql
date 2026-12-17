-- Vocabulary: har kuni darajaga mos 10 ta yangi so'z, takrorlash (interval bilan) va tarjimon.
-- So'zlar banki: vocab_words (A1–C2). Tarjimalar: vocab_tr (til bo'yicha, edge function to'ldiradi).
-- Foydalanuvchi so'zlari: user_words. Bosqich (stage): 0 — bugun berildi, 1..5 — takrorlanmoqda, 6 — yodlangan.

create table if not exists public.vocab_words (
  id      serial primary key,
  level   text not null check (level in ('A1','A2','B1','B2','C1','C2')),
  sort    int not null,
  word    text not null,
  pos     text not null,
  def     text not null,
  example text not null,
  form    text not null,           -- misol gapdagi aynan shakli (bo'sh joy mashqi uchun)
  unique (word, pos)
);
create index if not exists vocab_words_level on public.vocab_words (level, sort);
alter table public.vocab_words enable row level security;
drop policy if exists "vocab: hamma o'qiydi" on public.vocab_words;
create policy "vocab: hamma o'qiydi" on public.vocab_words for select to authenticated using (true);
grant select on public.vocab_words to authenticated;
grant select on public.vocab_words to service_role;

create table if not exists public.vocab_tr (
  word_id int not null references public.vocab_words(id) on delete cascade,
  lang    text not null,
  tr      text not null,
  ex_tr   text,
  primary key (word_id, lang)
);
alter table public.vocab_tr enable row level security;
drop policy if exists "vocab_tr: hamma o'qiydi" on public.vocab_tr;
create policy "vocab_tr: hamma o'qiydi" on public.vocab_tr for select to authenticated using (true);
grant select on public.vocab_tr to authenticated;
grant all on public.vocab_tr to service_role;

create table if not exists public.user_words (
  user_id  uuid not null references public.profiles(id) on delete cascade,
  word_id  int not null references public.vocab_words(id) on delete cascade,
  stage    smallint not null default 0,
  due      date not null,
  added_on date not null,
  ok       int not null default 0,
  bad      int not null default 0,
  primary key (user_id, word_id)
);
create index if not exists user_words_due on public.user_words (user_id, due);
alter table public.user_words enable row level security;
drop policy if exists "user_words: o'zimniki" on public.user_words;
create policy "user_words: o'zimniki" on public.user_words for select to authenticated using (user_id = auth.uid());
revoke insert, update, delete on public.user_words from anon, authenticated;
grant select on public.user_words to authenticated;

-- Kunlik mukofot hisobi (XP chegarasi)
create table if not exists public.vocab_days (
  user_id    uuid not null references public.profiles(id) on delete cascade,
  day        date not null,
  learn_done boolean not null default false,
  review_xp  int not null default 0,
  primary key (user_id, day)
);
alter table public.vocab_days enable row level security;
revoke all on public.vocab_days from anon, authenticated;

alter table public.profiles add column if not exists vocab_level text
  check (vocab_level is null or vocab_level in ('A1','A2','B1','B2','C1','C2'));

create or replace function public._vocab_today() returns date language sql stable set search_path = '' as $$
  select (now() at time zone 'Asia/Tashkent')::date
$$;

create or replace function public._vocab_lvl(l text) returns int language sql immutable set search_path = '' as $$
  select array_position(array['A1','A2','B1','B2','C1','C2'], l)
$$;

create or replace function public.vocab_level() returns text
language sql stable security definer set search_path = '' as $$
  select coalesce(p.vocab_level, public.daily_start_level(p.id)) from public.profiles p where p.id = auth.uid()
$$;

create or replace function public.set_vocab_level(p_level text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_level is not null and p_level not in ('A1','A2','B1','B2','C1','C2') then raise exception 'bad level'; end if;
  update public.profiles set vocab_level = p_level where id = auth.uid();
  -- bugungi hali o'rganilmagan so'zlarni yangi daraja uchun qaytadan tanlash
  delete from public.user_words where user_id = auth.uid() and stage = 0 and added_on = public._vocab_today();
end $$;

-- So'z qatorini JSON ko'rinishida (tarjima bilan)
create or replace function public._vocab_json(w public.vocab_words, p_lang text) returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('id', w.id, 'word', w.word, 'pos', w.pos, 'def', w.def, 'example', w.example,
    'form', w.form, 'level', w.level, 'tr', t.tr, 'ex_tr', t.ex_tr)
  from (select 1) x left join public.vocab_tr t on t.word_id = w.id and t.lang = p_lang
$$;

-- Asosiy holat: bugungi 10 so'z (kerak bo'lsa tanlab beradi), takrorlash soni, statistika
create or replace function public.vocab_home(p_lang text default null) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); d date := public._vocab_today(); lvl text; n int; res jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  lvl := public.vocab_level();
  select count(*) into n from public.user_words where user_id = uid and added_on = d;
  if n = 0 then
    insert into public.user_words (user_id, word_id, stage, due, added_on)
    select uid, w.id, 0, d, d from public.vocab_words w
    where public._vocab_lvl(w.level) >= public._vocab_lvl(lvl)
      and not exists (select 1 from public.user_words u where u.user_id = uid and u.word_id = w.id)
    order by public._vocab_lvl(w.level), w.sort limit 10;
  end if;
  select jsonb_build_object(
    'level', lvl,
    'own_level', (select vocab_level from public.profiles where id = uid),
    'today', coalesce((select jsonb_agg(public._vocab_json(w, p_lang) || jsonb_build_object('stage', u.stage) order by w.level, w.sort)
              from public.user_words u join public.vocab_words w on w.id = u.word_id where u.user_id = uid and u.added_on = d), '[]'::jsonb),
    'learn_done', coalesce((select learn_done from public.vocab_days where user_id = uid and day = d), false),
    'due', (select count(*) from public.user_words where user_id = uid and stage between 1 and 5 and due <= d),
    'learning', (select count(*) from public.user_words where user_id = uid and stage between 1 and 5),
    'mastered', (select count(*) from public.user_words where user_id = uid and stage >= 6),
    'level_left', (select count(*) from public.vocab_words w where w.level = lvl
                    and not exists (select 1 from public.user_words u where u.user_id = uid and u.word_id = w.id))
  ) into res;
  return res;
end $$;

-- Takrorlash uchun so'zlar (muddati kelganlar)
create or replace function public.vocab_review(p_lang text default null, p_limit int default 20) returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(x.j), '[]'::jsonb) from (
    select public._vocab_json(w, p_lang) || jsonb_build_object('stage', u.stage) j
    from public.user_words u join public.vocab_words w on w.id = u.word_id
    where u.user_id = auth.uid() and u.stage between 1 and 5 and u.due <= public._vocab_today()
    order by u.due, u.stage limit least(greatest(p_limit, 1), 40)) x
$$;

-- Mashq uchun noto'g'ri variantlar (shu darajadan tasodifiy so'zlar)
create or replace function public.vocab_pool(p_levels text[], p_lang text default null, p_n int default 40) returns jsonb
language sql volatile security definer set search_path = '' as $$
  select coalesce(jsonb_agg(public._vocab_json(w, p_lang)), '[]'::jsonb) from (
    select * from public.vocab_words where level = any(p_levels) order by random() limit least(greatest(p_n, 4), 60)) w
$$;

-- Natijani yozish. p_mode: 'learn' (bugungi so'zlar) yoki 'review'.
-- p_results: [{"id": 12, "ok": true, "known": false}, ...]
create or replace function public.vocab_finish(p_mode text, p_results jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); d date := public._vocab_today(); r jsonb; st int; okc int := 0; xp int := 0; gm int := 0; v_day public.vocab_days;
  gaps int[] := array[1, 3, 7, 14, 30, 90];
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_mode not in ('learn', 'review') then raise exception 'bad mode'; end if;
  insert into public.vocab_days (user_id, day) values (uid, d) on conflict do nothing;
  select * into v_day from public.vocab_days where user_id = uid and day = d for update;

  for r in select * from jsonb_array_elements(coalesce(p_results, '[]'::jsonb)) loop
    select stage into st from public.user_words where user_id = uid and word_id = (r->>'id')::int;
    if st is null then continue; end if;
    if p_mode = 'learn' then
      if st <> 0 then continue; end if;
      if coalesce((r->>'known')::boolean, false) then
        update public.user_words set stage = 6, due = d + 90 where user_id = uid and word_id = (r->>'id')::int;
      else
        update public.user_words set stage = 1, due = d + 1,
          ok = ok + case when (r->>'ok')::boolean then 1 else 0 end, bad = bad + case when (r->>'ok')::boolean then 0 else 1 end
        where user_id = uid and word_id = (r->>'id')::int;
      end if;
    else
      if st < 1 or st > 5 then continue; end if;
      if (r->>'ok')::boolean then
        okc := okc + 1;
        update public.user_words set stage = st + 1, due = d + gaps[st + 1], ok = ok + 1 where user_id = uid and word_id = (r->>'id')::int;
      else
        update public.user_words set stage = greatest(1, st - 1), due = d + 1, bad = bad + 1 where user_id = uid and word_id = (r->>'id')::int;
      end if;
    end if;
  end loop;

  if p_mode = 'learn' and not v_day.learn_done
     and not exists (select 1 from public.user_words where user_id = uid and added_on = d and stage = 0) then
    update public.vocab_days set learn_done = true where user_id = uid and day = d;
    xp := 15; gm := public._give_gems(uid, 1, 'vocab_learn', d::text);
  elsif p_mode = 'review' then
    xp := least(okc * 2, greatest(0, 20 - v_day.review_xp));
    update public.vocab_days set review_xp = review_xp + xp where user_id = uid and day = d;
  end if;
  if xp > 0 then perform public._give_xp(uid, xp, 'vocab_' || p_mode); end if;
  return jsonb_build_object('xp', xp, 'gems', gm);
end $$;

revoke execute on function public._vocab_json(public.vocab_words, text) from public, anon, authenticated;
revoke execute on function public.vocab_home(text), public.vocab_review(text, int), public.vocab_pool(text[], text, int),
  public.vocab_finish(text, jsonb), public.set_vocab_level(text), public.vocab_level() from public, anon;
grant execute on function public.vocab_home(text), public.vocab_review(text, int), public.vocab_pool(text[], text, int),
  public.vocab_finish(text, jsonb), public.set_vocab_level(text), public.vocab_level() to authenticated;
