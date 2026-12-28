-- Daily English Duolingo tuzilishida: bo'lim → tugun (node) → 3 ta dars (part); bo'lim o'rtasida kichik sandiq.
alter table public.lessons add column if not exists node smallint, add column if not exists part smallint;
update public.lessons set node = sort_order, part = 1 where node is null;
alter table public.unit_progress add column if not exists mid_opened_at timestamptz, add column if not exists mid_reward jsonb;

create or replace function public.open_unit_chest(p_unit uuid, p_kind text default 'end')
returns jsonb language plpgsql security definer set search_path to ''
as $$
declare uid uuid := auth.uid(); up public.unit_progress; roll numeric := random(); reward jsonb; n int; p public.profiles; half int;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_kind = 'mid' then
    select ceil(max(node) / 2.0) into half from public.lessons where unit_id = p_unit and is_published;
    if exists (select 1 from public.lessons l where l.unit_id = p_unit and l.is_published and l.node <= half
               and not exists (select 1 from public.lesson_progress lp where lp.user_id = uid and lp.lesson_id = l.id and lp.completed_at is not null))
      then raise exception 'chest_locked'; end if;
    insert into public.unit_progress (user_id, unit_id) values (uid, p_unit) on conflict do nothing;
    select * into up from public.unit_progress where user_id = uid and unit_id = p_unit for update;
    if up.mid_opened_at is not null then return up.mid_reward; end if;
    n := 5 + floor(random() * 3)::int * 5;
    perform public._give_gems(uid, n, 'unit_mid_chest', p_unit::text);
    reward := jsonb_build_object('type', 'gems', 'n', n);
    update public.unit_progress set mid_opened_at = now(), mid_reward = reward where user_id = uid and unit_id = p_unit;
    return reward;
  end if;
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
drop function if exists public.open_unit_chest(uuid);
revoke all on function public.open_unit_chest(uuid, text) from public, anon;
grant execute on function public.open_unit_chest(uuid, text) to authenticated;
