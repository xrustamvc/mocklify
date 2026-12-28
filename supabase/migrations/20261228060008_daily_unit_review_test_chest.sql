-- Daily English: har bo'lim oxirida takror (15 mashq), bo'lim sinovi (20 mashq, 80%) va sandiq.
create table if not exists public.unit_progress (
  user_id uuid not null references public.profiles(id) on delete cascade,
  unit_id uuid not null references public.units(id) on delete cascade,
  review_best numeric, review_done_at timestamptz,
  test_best numeric, test_passed_at timestamptz, test_attempts int not null default 0,
  chest_opened_at timestamptz, chest_reward jsonb,
  primary key (user_id, unit_id)
);
alter table public.unit_progress enable row level security;
drop policy if exists "own unit progress" on public.unit_progress;
create policy "own unit progress" on public.unit_progress for select to authenticated using (user_id = auth.uid());
revoke insert, update, delete on public.unit_progress from anon, authenticated;

-- Bo'limdagi barcha darslar tugatilganmi
create or replace function public._unit_lessons_done(p_user uuid, p_unit uuid) returns boolean language sql stable set search_path to ''
as $$ select exists (select 1 from public.lessons l where l.unit_id = p_unit and l.is_published)
  and not exists (select 1 from public.lessons l where l.unit_id = p_unit and l.is_published
       and not exists (select 1 from public.lesson_progress p where p.user_id = p_user and p.lesson_id = l.id and p.completed_at is not null)) $$;

-- Takror (15) va sinov (20) uchun mashqlar: bo'limdagi darslardan aralash; sinovda qiyin turlar ko'proq
create or replace function public.unit_items(p_unit uuid, p_kind text)
returns jsonb language plpgsql stable security definer set search_path to ''
as $$
declare uid uuid := auth.uid(); n int;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_kind not in ('review', 'test') then raise exception 'bad_kind'; end if;
  if not public._unit_lessons_done(uid, p_unit) then raise exception 'unit_locked'; end if;
  n := case when p_kind = 'test' then 20 else 15 end;
  return (select jsonb_build_object(
    'unit', (select jsonb_build_object('id', u.id, 'title', u.title, 'title_en', u.title_en, 'title_k', u.title_k, 'level', lv.code)
             from public.units u join public.levels lv on lv.id = u.level_id where u.id = p_unit),
    'exercises', coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'type', x.type, 'prompt', x.prompt, 'content', x.content, 'audio_url', x.audio_url)), '[]'::jsonb))
    from (
      select e.id, e.type, e.prompt, e.content, e.audio_url
      from public.exercises e join public.lessons l on l.id = e.lesson_id
      where l.unit_id = p_unit and l.is_published and e.status = 'approved'
      order by case when p_kind = 'test' and (e.type in ('fill_blank', 'listen_write', 'speak') or (e.type = 'word_order' and e.content->>'mode' in ('translate', 'native'))) then 0 else 1 end * random()
      limit n
    ) x);
end $$;
revoke all on function public.unit_items(uuid, text) from public, anon;
grant execute on function public.unit_items(uuid, text) to authenticated;

-- Natijani saqlash: takror — XP; sinov (80%+) — XP, olmos va sandiq ochiladi
create or replace function public.complete_unit(p_unit uuid, p_kind text, p_correct int, p_total int)
returns jsonb language plpgsql security definer set search_path to ''
as $$
declare uid uuid := auth.uid(); score numeric; first boolean; gained int := 0; gems int := 0; passed boolean := false; prof public.profiles; up public.unit_progress;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_kind not in ('review', 'test') or p_total <= 0 or p_correct < 0 or p_correct > p_total then raise exception 'bad score'; end if;
  if not public._unit_lessons_done(uid, p_unit) then raise exception 'unit_locked'; end if;
  score := round(p_correct::numeric / p_total, 3);
  insert into public.unit_progress (user_id, unit_id) values (uid, p_unit) on conflict do nothing;
  select * into up from public.unit_progress where user_id = uid and unit_id = p_unit for update;
  if p_kind = 'review' then
    first := up.review_done_at is null;
    update public.unit_progress set review_best = greatest(coalesce(review_best, 0), score), review_done_at = coalesce(review_done_at, now())
      where user_id = uid and unit_id = p_unit;
    gained := case when first then ceil(15 * score) else ceil(5 * score) end;
    perform public._give_xp(uid, gained, 'unit_review');
    passed := true;
  else
    passed := score >= 0.8;
    first := up.test_passed_at is null and passed;
    update public.unit_progress set test_best = greatest(coalesce(test_best, 0), score), test_attempts = test_attempts + 1,
      test_passed_at = case when passed then coalesce(test_passed_at, now()) else test_passed_at end
      where user_id = uid and unit_id = p_unit;
    gained := case when first then ceil(30 * score) else ceil(8 * score) end;
    perform public._give_xp(uid, gained, 'unit_test');
    if passed then gems := gems + public._give_gems(uid, 5, 'unit_test', p_unit::text); end if;
  end if;
  select * into prof from public.profiles where id = uid;
  return jsonb_build_object('score', score, 'passed', passed, 'xp_gained', gained, 'gems_gained', gems, 'xp_total', prof.xp, 'gems_total', prof.gems, 'streak', prof.streak_days);
end $$;
revoke all on function public.complete_unit(uuid, text, int, int) from public, anon;
grant execute on function public.complete_unit(uuid, text, int, int) to authenticated;

-- Bo'lim sandig'i: sinovdan o'tgandan keyin bir marta ochiladi
create or replace function public.open_unit_chest(p_unit uuid)
returns jsonb language plpgsql security definer set search_path to ''
as $$
declare uid uuid := auth.uid(); up public.unit_progress; roll numeric := random(); reward jsonb; n int; p public.profiles;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into up from public.unit_progress where user_id = uid and unit_id = p_unit for update;
  if up.test_passed_at is null then raise exception 'chest_locked'; end if;
  if up.chest_opened_at is not null then return up.chest_reward; end if;
  select * into p from public.profiles where id = uid;
  if roll < 0.55 or (roll < 0.8 and p.streak_freezes >= 5) then
    n := 20 + floor(random() * 4)::int * 10;
    perform public._give_gems(uid, n, 'unit_chest', p_unit::text);
    reward := jsonb_build_object('type', 'gems', 'n', n);
  elsif roll < 0.8 then
    update public.profiles set streak_freezes = least(5, streak_freezes + 1) where id = uid;
    reward := jsonb_build_object('type', 'freeze', 'n', 1);
  else
    update public.profiles set xp_boost_until = greatest(coalesce(xp_boost_until, now()), now()) + interval '15 minutes' where id = uid;
    reward := jsonb_build_object('type', 'boost', 'n', 15);
  end if;
  update public.unit_progress set chest_opened_at = now(), chest_reward = reward where user_id = uid and unit_id = p_unit;
  return reward;
end $$;
revoke all on function public.open_unit_chest(uuid) from public, anon;
grant execute on function public.open_unit_chest(uuid) to authenticated;
