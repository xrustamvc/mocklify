alter table public.profiles add column if not exists badge text;

CREATE OR REPLACE FUNCTION public._shop_price(p_item text)
 RETURNS TABLE(price integer, kind text, premium_only boolean)
 LANGUAGE sql IMMUTABLE SET search_path TO ''
AS $function$
  select v.price, v.kind, v.premium_only from (values
    ('freeze_1', 50, 'freeze', false), ('freeze_3', 130, 'freeze', false),
    ('repair', 200, 'repair', false), ('amulet', 100, 'amulet', false), ('wager', 50, 'wager', false),
    ('boost_15', 40, 'boost', false), ('boost_30', 80, 'boost', false), ('boost_60', 140, 'boost', false), ('boost_180', 340, 'boost', false),
    ('chest', 100, 'chest', false),
    ('bundle_start', 260, 'bundle', false), ('bundle_exam', 380, 'bundle', false), ('bundle_style', 520, 'bundle', false),
    ('premium_week', 1200, 'premium', false), ('premium_month', 4000, 'premium', false),
    ('frame_mono', 120, 'frame', false), ('frame_gold', 150, 'frame', false), ('frame_neon', 200, 'frame', false), ('frame_fire', 250, 'frame', false),
    ('frame_ice', 250, 'frame', false), ('frame_emerald', 300, 'frame', false), ('frame_ruby', 300, 'frame', false), ('frame_orbit', 400, 'frame', false),
    ('frame_crown', 600, 'frame', false), ('frame_diamond', 900, 'frame', false), ('frame_aurora', 0, 'frame', true),
    ('banner_mono', 100, 'banner', false), ('banner_sunset', 120, 'banner', false), ('banner_ocean', 120, 'banner', false), ('banner_forest', 120, 'banner', false),
    ('banner_mountains', 150, 'banner', false), ('banner_dunes', 150, 'banner', false), ('banner_galaxy', 250, 'banner', false), ('banner_city', 250, 'banner', false),
    ('banner_library', 250, 'banner', false), ('banner_northern', 400, 'banner', false), ('banner_gold', 0, 'banner', true),
    ('name_silver', 120, 'name_color', false), ('name_ocean', 150, 'name_color', false), ('name_sunset', 150, 'name_color', false), ('name_gold', 180, 'name_color', false),
    ('name_ruby', 200, 'name_color', false), ('name_emerald', 200, 'name_color', false), ('name_fire', 300, 'name_color', false), ('name_aurora', 0, 'name_color', true),
    ('title_scholar', 100, 'title', false), ('title_nightowl', 100, 'title', false), ('title_early', 100, 'title', false), ('title_reader', 120, 'title', false),
    ('title_ielts', 150, 'title', false), ('title_speaker', 150, 'title', false), ('title_grammar', 150, 'title', false), ('title_polyglot', 200, 'title', false),
    ('title_marathon', 250, 'title', false), ('title_mentor', 300, 'title', false), ('title_legend', 500, 'title', false),
    ('badge_book', 120, 'badge', false), ('badge_pen', 120, 'badge', false), ('badge_mic', 120, 'badge', false), ('badge_headphones', 120, 'badge', false),
    ('badge_flame', 200, 'badge', false), ('badge_star', 200, 'badge', false), ('badge_globe', 250, 'badge', false), ('badge_trophy', 400, 'badge', false),
    ('badge_diamond', 0, 'badge', true)
  ) v(item, price, kind, premium_only) where v.item = p_item;
$function$;

CREATE OR REPLACE FUNCTION public._shop_bundle(p_item text) RETURNS text[] LANGUAGE sql IMMUTABLE SET search_path TO ''
AS $f$ select case p_item when 'bundle_start' then array['freeze_3','boost_30','title_scholar']
  when 'bundle_exam' then array['boost_180','amulet','freeze_1']
  when 'bundle_style' then array['frame_ice','banner_city','name_ocean'] end $f$;

CREATE OR REPLACE FUNCTION public._shop_deal() RETURNS text LANGUAGE sql STABLE SET search_path TO ''
AS $function$
  select (array['frame_neon','banner_galaxy','boost_60','frame_fire','name_gold','freeze_3','banner_city','title_polyglot','frame_ice','chest',
                'frame_emerald','banner_library','badge_globe','name_ruby','frame_orbit','banner_northern','badge_trophy','title_mentor'])
    [1 + (((now() at time zone 'Asia/Tashkent')::date - date '2026-01-01') % 18)];
$function$;

CREATE OR REPLACE FUNCTION public.shop_state()
 RETURNS jsonb LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path TO ''
AS $function$
declare me uuid := auth.uid(); p public.profiles; today date := (now() at time zone 'Asia/Tashkent')::date;
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into p from public.profiles where id = me;
  return jsonb_build_object(
    'gems', p.gems, 'streak_days', p.streak_days, 'streak_freezes', p.streak_freezes, 'premium_until', p.premium_until,
    'xp_boost_until', p.xp_boost_until, 'frame', p.frame, 'banner', p.banner, 'title', p.title, 'name_color', p.name_color, 'badge', p.badge, 'now', now(),
    'repair_available', case when p.streak_lost > 0 and p.streak_lost_on >= today - 2 then p.streak_lost else 0 end,
    'amulet_until', p.amulet_until,
    'wager', case when p.wager_start is null then null else jsonb_build_object('start', p.wager_start, 'base', p.wager_base,
       'progress', greatest(0, p.streak_days - p.wager_base), 'ready', p.streak_days - p.wager_base >= 7) end,
    'deal', public._shop_deal(),
    'owned', (select coalesce(jsonb_agg(item), '[]'::jsonb) from public.user_items where user_id = me));
end $function$;

CREATE OR REPLACE FUNCTION public._shop_grant(me uuid, it text) RETURNS void LANGUAGE plpgsql SECURITY DEFINER SET search_path TO ''
AS $f$
declare k text; today date := (now() at time zone 'Asia/Tashkent')::date; sunday date;
begin
  select kind into k from public._shop_price(it);
  if k = 'freeze' then
    update public.profiles set streak_freezes = least(5, streak_freezes + case when it = 'freeze_3' then 3 else 1 end) where id = me;
  elsif k = 'amulet' then
    sunday := today + case when extract(isodow from today) = 7 then 7 else 7 - extract(isodow from today)::int end;
    update public.profiles set amulet_until = greatest(coalesce(amulet_until, sunday), sunday) where id = me;
  elsif k = 'boost' then
    update public.profiles set xp_boost_until = greatest(coalesce(xp_boost_until, now()), now())
      + case it when 'boost_180' then interval '180 minutes' when 'boost_60' then interval '60 minutes' when 'boost_30' then interval '30 minutes' else interval '15 minutes' end where id = me;
  elsif k in ('frame','banner','name_color','title','badge') then
    insert into public.user_items (user_id, item) values (me, it) on conflict do nothing;
  end if;
end $f$;
revoke all on function public._shop_grant(uuid, text) from public, anon, authenticated;

CREATE OR REPLACE FUNCTION public.shop_buy(p_item text)
 RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path TO ''
AS $function$
declare me uuid := auth.uid(); pr record; p public.profiles; prem boolean; cost int; reward jsonb := null; roll numeric;
  today date := (now() at time zone 'Asia/Tashkent')::date; fr text; it text;
begin
  if me is null then raise exception 'not authenticated'; end if;
  select * into pr from public._shop_price(p_item);
  if not found then raise exception 'unknown_item'; end if;
  select * into p from public.profiles where id = me for update;
  prem := p.premium_until is not null and p.premium_until > now();
  cost := case when p_item = public._shop_deal() then round(pr.price * 0.7) else pr.price end;
  if pr.premium_only and not prem then raise exception 'premium_only'; end if;
  if pr.kind in ('frame', 'banner', 'name_color', 'title', 'badge') and exists (select 1 from public.user_items where user_id = me and item = p_item) then raise exception 'owned'; end if;
  if pr.kind = 'bundle' and p_item = 'bundle_style' and (select count(*) from public.user_items where user_id = me and item = any(public._shop_bundle(p_item))) = 3 then raise exception 'owned'; end if;
  if pr.kind = 'freeze' and p.streak_freezes >= 5 then raise exception 'freeze_max'; end if;
  if pr.kind = 'repair' and not (p.streak_lost > 0 and p.streak_lost_on >= today - 2) then raise exception 'nothing_to_repair'; end if;
  if pr.kind = 'amulet' and p.amulet_until is not null and p.amulet_until >= today then raise exception 'amulet_active'; end if;
  if pr.kind = 'wager' and p.wager_start is not null then raise exception 'wager_active'; end if;
  if p.gems < cost then raise exception 'not_enough_gems'; end if;

  update public.profiles set gems = gems - cost where id = me;
  if pr.kind in ('freeze', 'amulet', 'boost') then
    perform public._shop_grant(me, p_item);
  elsif pr.kind = 'bundle' then
    foreach it in array public._shop_bundle(p_item) loop perform public._shop_grant(me, it); end loop;
  elsif pr.kind = 'repair' then
    update public.profiles set streak_days = p.streak_lost + greatest(p.streak_days, 0), streak_lost = null, streak_lost_on = null where id = me;
  elsif pr.kind = 'wager' then
    update public.profiles set wager_start = today, wager_base = p.streak_days where id = me;
  elsif pr.kind = 'chest' then
    roll := random();
    if roll < 0.5 then
      reward := jsonb_build_object('type', 'gems', 'n', 40 + floor(random() * 13)::int * 10);
      update public.profiles set gems = gems + (reward->>'n')::int where id = me;
    elsif roll < 0.7 and p.streak_freezes < 5 then
      reward := jsonb_build_object('type', 'freeze', 'n', 1);
      update public.profiles set streak_freezes = streak_freezes + 1 where id = me;
    elsif roll < 0.9 then
      reward := jsonb_build_object('type', 'boost', 'n', 15);
      update public.profiles set xp_boost_until = greatest(coalesce(xp_boost_until, now()), now()) + interval '15 minutes' where id = me;
    else
      select x into fr from unnest(array['frame_gold','frame_neon','frame_ice','frame_fire','frame_emerald','frame_ruby']) x
        where not exists (select 1 from public.user_items u where u.user_id = me and u.item = x) order by random() limit 1;
      if fr is not null then
        insert into public.user_items (user_id, item) values (me, fr);
        reward := jsonb_build_object('type', 'item', 'item', fr);
      else
        reward := jsonb_build_object('type', 'gems', 'n', 250);
        update public.profiles set gems = gems + 250 where id = me;
      end if;
    end if;
  elsif pr.kind = 'premium' then
    update public.profiles set premium_until = greatest(coalesce(premium_until, now()), now())
      + case when p_item = 'premium_month' then interval '30 days' else interval '7 days' end,
      streak_freezes = least(5, streak_freezes + case when p_item = 'premium_month' then 2 else 1 end) where id = me;
  else
    insert into public.user_items (user_id, item) values (me, p_item) on conflict do nothing;
    if pr.kind = 'frame' then update public.profiles set frame = p_item where id = me;
    elsif pr.kind = 'banner' then update public.profiles set banner = p_item where id = me;
    elsif pr.kind = 'name_color' then update public.profiles set name_color = p_item where id = me;
    elsif pr.kind = 'badge' then update public.profiles set badge = p_item where id = me;
    else update public.profiles set title = p_item where id = me; end if;
  end if;
  insert into public.shop_purchases (user_id, item, price) values (me, p_item, cost);
  return public.shop_state() || jsonb_build_object('reward', reward);
end $function$;

CREATE OR REPLACE FUNCTION public.shop_equip(p_slot text, p_item text)
 RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path TO ''
AS $function$
declare me uuid := auth.uid(); prem boolean; pr record;
begin
  if me is null then raise exception 'not authenticated'; end if;
  if p_slot not in ('frame', 'banner', 'name_color', 'title', 'badge') then raise exception 'bad_slot'; end if;
  if p_item is not null then
    select * into pr from public._shop_price(p_item);
    if not found or pr.kind <> p_slot then raise exception 'unknown_item'; end if;
    select premium_until is not null and premium_until > now() into prem from public.profiles where id = me;
    if not (exists (select 1 from public.user_items where user_id = me and item = p_item) or (pr.premium_only and prem)) then
      raise exception 'not_owned';
    end if;
  end if;
  if p_slot = 'frame' then update public.profiles set frame = p_item where id = me;
  elsif p_slot = 'banner' then update public.profiles set banner = p_item where id = me;
  elsif p_slot = 'name_color' then update public.profiles set name_color = p_item where id = me;
  elsif p_slot = 'badge' then update public.profiles set badge = p_item where id = me;
  else update public.profiles set title = p_item where id = me; end if;
  return public.shop_state();
end $function$;

CREATE OR REPLACE FUNCTION public._card(p profiles)
 RETURNS jsonb LANGUAGE sql STABLE SET search_path TO ''
AS $function$
  select jsonb_build_object('id', p.id, 'username', p.username, 'full_name', p.full_name,
    'avatar_url', p.avatar_url, 'division', p.division, 'frame', p.frame, 'banner', p.banner,
    'title', p.title, 'name_color', p.name_color, 'badge', p.badge,
    'premium', p.premium_until is not null and p.premium_until > now(),
    'is_following', exists (select 1 from public.follows f where f.follower_id = auth.uid() and f.following_id = p.id));
$function$;
