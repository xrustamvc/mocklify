-- Daily English v2: tarjima tili (ona tili) bo'yicha mashqlar, darajaga mos boshlash, XP va olmos mukofotlari.

-- 1) Tarjima tili va lug'at
alter table public.profiles add column if not exists native_lang text
  check (native_lang is null or native_lang ~ '^[a-z]{2,3}(-[A-Za-z]{2,4})?$');
alter table public.units   add column if not exists title_en text, add column if not exists title_k text;
alter table public.lessons add column if not exists title_k text, add column if not exists vocab jsonb not null default '[]'::jsonb;

-- Kurs matnlarining tarjimalari: dict = {kalit: matn}. uz qatori manbadan to'g'ridan-to'g'ri, qolganlari daily-translate orqali.
create table if not exists public.daily_glossary (
  lang       text primary key check (lang ~ '^[a-z]{2,3}(-[A-Za-z]{2,4})?$'),
  name       text not null,
  dict       jsonb not null default '{}'::jsonb,
  source     jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.daily_glossary enable row level security;
drop policy if exists "lug'at: hamma o'qiydi" on public.daily_glossary;
create policy "lug'at: hamma o'qiydi" on public.daily_glossary for select to anon, authenticated using (true);
revoke insert, update, delete on public.daily_glossary from anon, authenticated;
grant select on public.daily_glossary to anon, authenticated;
grant all on public.daily_glossary to service_role;

create or replace function public.set_native_lang(p_lang text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_lang is null or p_lang !~ '^[a-z]{2,3}(-[A-Za-z]{2,4})?$' or p_lang = 'en' then raise exception 'bad_lang'; end if;
  update public.profiles set native_lang = p_lang, updated_at = now() where id = auth.uid();
end $$;
revoke execute on function public.set_native_lang(text) from public, anon;
grant execute on function public.set_native_lang(text) to authenticated;

-- Har xil yozuvlardagi tinish belgilarini ham olib tashlaydigan normallashtirish
create or replace function public.norm_text_intl(t text) returns text
language sql immutable set search_path = '' as $$
  select trim(regexp_replace(regexp_replace(lower(replace(replace(coalesce(t, ''), '’', ''''), '‘', '''')),
         '[.,!?;:"«»()¿¡؟،。，！？、：；「」“”]', ' ', 'g'), '\s+', ' ', 'g'));
$$;

-- 2) Javob tekshiruvi: tarjima tiliga bog'liq mashqlar (ona tiliga tarjima) uchun p_lang
create or replace function public.check_answer(p_exercise_id uuid, p_response jsonb, p_lang text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  ex public.exercises; ans public.exercise_answers; want text; got text; ok boolean;
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  select * into ans from public.exercise_answers where exercise_id = p_exercise_id;
  if not found or not (ans.answer ? 'value_key') then
    return public.check_answer(p_exercise_id, p_response);
  end if;
  select * into ex from public.exercises where id = p_exercise_id;
  if not found or ex.status <> 'approved' then raise exception 'exercise not available'; end if;

  select g.dict ->> (ans.answer ->> 'value_key') into want from public.daily_glossary g where g.lang = coalesce(p_lang, 'uz');
  if want is null then raise exception 'no_translation'; end if;
  got := case jsonb_typeof(p_response)
           when 'array' then (select string_agg(e #>> '{}', ' ' order by o) from jsonb_array_elements(p_response) with ordinality t(e, o))
           else p_response #>> '{}' end;
  ok := public.norm_text_intl(got) = public.norm_text_intl(want)
        or replace(public.norm_text_intl(got), ' ', '') = replace(public.norm_text_intl(want), ' ', '');

  if ok then
    update public.review_items set interval_days = least(interval_days * 2, 60), due_at = now() + make_interval(days => least(interval_days * 2, 60))
     where user_id = auth.uid() and exercise_id = p_exercise_id;
  else
    insert into public.review_items (user_id, exercise_id, due_at, interval_days, lapses)
    values (auth.uid(), p_exercise_id, now() + interval '1 day', 1, 1)
    on conflict (user_id, exercise_id) do update set due_at = now() + interval '1 day', interval_days = 1, lapses = public.review_items.lapses + 1;
  end if;
  return jsonb_build_object('correct', ok, 'correct_answer', want, 'explanation', null);
end $$;
revoke execute on function public.check_answer(uuid, jsonb, text) from public, anon;
grant execute on function public.check_answer(uuid, jsonb, text) to authenticated;

-- 3) Daily English qaysi darajadan boshlanadi: daraja testi (band) yoki onboardingda aytilgan daraja
create or replace function public.daily_start_level(p_user uuid default auth.uid()) returns text
language sql stable security definer set search_path = '' as $$
  select case
    when p.placement_band is not null then
      case when p.placement_band < 4 then 'A1' when p.placement_band < 5 then 'A2' when p.placement_band < 6 then 'B1'
           when p.placement_band < 7 then 'B2' else 'C1' end
    when upper(p.onboarding_answers ->> 'level') in ('A1','A2','B1','B2','C1') then upper(p.onboarding_answers ->> 'level')
    when upper(p.onboarding_answers ->> 'level') = 'C2' then 'C1'
    else 'A1' end
  from public.profiles p where p.id = p_user;
$$;
revoke execute on function public.daily_start_level(uuid) from public, anon;
grant execute on function public.daily_start_level(uuid) to authenticated;

-- 4) Mukofotlar. XP — reyting (liga) uchun, olmos — do'kon uchun.
-- Olmos faqat bir marta beriladi: (foydalanuvchi, sabab, manba) noyob.
create table if not exists public.gem_events (
  id         bigserial primary key,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  amount     int not null check (amount > 0),
  reason     text not null,
  ref        text not null,
  created_at timestamptz not null default now(),
  unique (user_id, reason, ref)
);
alter table public.gem_events enable row level security;
drop policy if exists "olmos: o'zimnikini ko'raman" on public.gem_events;
create policy "olmos: o'zimnikini ko'raman" on public.gem_events for select to authenticated using (user_id = auth.uid());
revoke insert, update, delete on public.gem_events from anon, authenticated;
grant select on public.gem_events to authenticated;
grant all on public.gem_events to service_role;
grant usage on sequence public.gem_events_id_seq to service_role;

-- Olmos berish (takror chaqirilsa — 0). Qaytaradi: berilgan miqdor.
create or replace function public._give_gems(p_user uuid, p_amount int, p_reason text, p_ref text) returns int
language plpgsql security definer set search_path = '' as $$
declare n int;
begin
  if p_amount <= 0 then return 0; end if;
  insert into public.gem_events (user_id, amount, reason, ref) values (p_user, p_amount, p_reason, p_ref)
  on conflict (user_id, reason, ref) do nothing;
  get diagnostics n = row_count;
  if n = 0 then return 0; end if;
  update public.profiles set gems = gems + p_amount where id = p_user;
  return p_amount;
end $$;

-- XP berish va streakni yangilash
create or replace function public._give_xp(p_user uuid, p_amount int, p_reason text) returns void
language plpgsql security definer set search_path = '' as $$
declare prof public.profiles; today date := (now() at time zone 'Asia/Tashkent')::date;
begin
  select * into prof from public.profiles where id = p_user for update;
  update public.profiles set
    xp = xp + greatest(p_amount, 0),
    streak_days = case when prof.last_active_on = today then prof.streak_days
                       when prof.last_active_on = today - 1 then prof.streak_days + 1 else 1 end,
    last_active_on = today
  where id = p_user;
  if p_amount > 0 then insert into public.xp_events (user_id, amount, reason) values (p_user, p_amount, p_reason); end if;
end $$;
revoke execute on function public._give_gems(uuid, int, text, text) from public, anon, authenticated;
revoke execute on function public._give_xp(uuid, int, text) from public, anon, authenticated;

-- Dars: XP = dars mukofoti × aniqlik (takrorlaganda 1/3).
-- Olmos: dars birinchi marta tugatilganda 1, xatosiz bo'lsa +1, bo'lim (unit) tugasa +5, daraja tugasa +20.
create or replace function public.complete_lesson(p_lesson_id uuid, p_correct int, p_total int) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); score numeric; reward int; first boolean; gained int; gems int := 0;
  v_unit uuid; v_level uuid; prof public.profiles; passed boolean;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_total <= 0 or p_correct < 0 or p_correct > p_total then raise exception 'bad score'; end if;

  select l.xp_reward, l.unit_id, u.level_id into reward, v_unit, v_level
    from public.lessons l join public.units u on u.id = l.unit_id where l.id = p_lesson_id and l.is_published;
  if not found then raise exception 'lesson not available'; end if;

  score := round(p_correct::numeric / p_total, 3);
  passed := score >= 0.6;
  select not exists (select 1 from public.lesson_progress where user_id = uid and lesson_id = p_lesson_id and completed_at is not null) into first;

  insert into public.lesson_progress (user_id, lesson_id, best_score, attempts, completed_at)
  values (uid, p_lesson_id, score, 1, case when passed then now() end)
  on conflict (user_id, lesson_id) do update
    set best_score = greatest(public.lesson_progress.best_score, excluded.best_score),
        attempts = public.lesson_progress.attempts + 1,
        completed_at = coalesce(public.lesson_progress.completed_at, excluded.completed_at);

  gained := case when first then ceil(reward * score) else ceil(reward * score / 3) end;
  perform public._give_xp(uid, gained, 'lesson_complete');

  if passed then
    gems := gems + public._give_gems(uid, 1, 'lesson', p_lesson_id::text);
    if score = 1 then gems := gems + public._give_gems(uid, 1, 'lesson_perfect', p_lesson_id::text); end if;
    if not exists (select 1 from public.lessons l where l.unit_id = v_unit and l.is_published
                   and not exists (select 1 from public.lesson_progress p where p.user_id = uid and p.lesson_id = l.id and p.completed_at is not null)) then
      gems := gems + public._give_gems(uid, 5, 'unit', v_unit::text);
    end if;
    if not exists (select 1 from public.lessons l join public.units u on u.id = l.unit_id where u.level_id = v_level and l.is_published
                   and not exists (select 1 from public.lesson_progress p where p.user_id = uid and p.lesson_id = l.id and p.completed_at is not null)) then
      gems := gems + public._give_gems(uid, 20, 'level', v_level::text);
    end if;
  end if;

  select * into prof from public.profiles where id = uid;
  return jsonb_build_object('score', score, 'xp_gained', gained, 'gems_gained', gems, 'xp_total', prof.xp, 'gems_total', prof.gems, 'streak', prof.streak_days);
end $$;

-- Section Practice uchun umumiy mukofot: birinchi urinishda to'liq, keyingilarida 1/4.
-- p_ratio: 0..1 natija. Olmos: test birinchi marta topshirilganda 2, yuqori natija (≥ 0.75) uchun yana 2 (bir marta).
create or replace function public._practice_reward(p_user uuid, p_exam uuid, p_att uuid, p_ratio numeric, p_base int, p_reason text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare first boolean; xp int; gems int := 0;
begin
  select not exists (select 1 from public.attempts a where a.user_id = p_user and a.exam_id = p_exam and a.id <> p_att
                     and a.status in ('graded', 'submitted')) into first;
  xp := round(p_base * (0.35 + 0.65 * greatest(least(p_ratio, 1), 0)));
  if not first then xp := ceil(xp / 4.0); end if;
  perform public._give_xp(p_user, xp, p_reason);
  if p_ratio > 0 then gems := gems + public._give_gems(p_user, 2, 'practice', p_exam::text); end if;
  if p_ratio >= 0.75 then gems := gems + public._give_gems(p_user, 2, 'practice_high', p_exam::text); end if;
  return jsonb_build_object('xp', xp, 'gems', gems, 'first', first);
end $$;
revoke execute on function public._practice_reward(uuid, uuid, uuid, numeric, int, text) from public, anon, authenticated;

-- Reading / Listening: asos 30 XP
create or replace function public.submit_practice(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid(); ex public.exams; att uuid; it record; resp jsonb; ok boolean;
  raw numeric := 0; maxp numeric := 0; band numeric; results jsonb := '[]'::jsonb; rw jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select * into ex from public.exams where id = p_exam_id and is_published;
  if not found then raise exception 'exam not available'; end if;

  insert into public.attempts (user_id, exam_id, status) values (uid, p_exam_id, 'in_progress') returning id into att;
  for it in
    select i.exercise_id, i.points, e.type, a.answer, a.explanation
    from public.exam_sections s join public.exam_items i on i.section_id = s.id
    join public.exercises e on e.id = i.exercise_id left join public.exercise_answers a on a.exercise_id = e.id
    where s.exam_id = p_exam_id order by s.sort_order, i.sort_order
  loop
    resp := p_answers -> it.exercise_id::text;
    maxp := maxp + it.points;
    if resp is null or resp = 'null'::jsonb or resp = '""'::jsonb then ok := false;
    elsif it.answer ? 'accepted' then
      ok := exists (select 1 from jsonb_array_elements(it.answer -> 'accepted') x where public.normalize_answer(x) = public.normalize_answer(resp));
    else ok := public.normalize_answer(it.answer -> 'value') = public.normalize_answer(resp);
    end if;
    if ok then raw := raw + it.points; end if;
    insert into public.attempt_answers (attempt_id, exercise_id, response, is_correct, points)
    values (att, it.exercise_id, coalesce(resp, 'null'::jsonb), ok, case when ok then it.points else 0 end);
    results := results || jsonb_build_object('exercise_id', it.exercise_id, 'correct', ok, 'response', resp,
                 'correct_answer', it.answer -> 'value', 'explanation', it.explanation);
  end loop;

  if maxp = 0 then raise exception 'exam has no questions'; end if;
  band := public.ielts_band_40(round(raw / maxp * 40));
  update public.attempts set status = 'graded', submitted_at = now(), raw_score = raw, max_score = maxp,
         scaled_score = to_char(band, 'FM9.0') where id = att;

  rw := public._practice_reward(uid, p_exam_id, att, raw / maxp, 30, 'practice_submit');
  return jsonb_build_object('attempt_id', att, 'raw', raw, 'max', maxp, 'band', band, 'xp', rw -> 'xp', 'gems', rw -> 'gems', 'results', results);
end $$;

-- Writing: asos 30 XP (ikkala vazifa yozilsa to'liq)
create or replace function public.submit_writing(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); att uuid; it record; txt text; done int := 0; total int := 0; rw jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.exams where id = p_exam_id and is_published and section = 'writing') then raise exception 'exam not available'; end if;
  insert into public.attempts (user_id, exam_id, status, submitted_at) values (uid, p_exam_id, 'submitted', now()) returning id into att;
  for it in
    select i.exercise_id from public.exam_sections s join public.exam_items i on i.section_id = s.id
    where s.exam_id = p_exam_id order by s.sort_order
  loop
    total := total + 1;
    txt := left(coalesce(p_answers ->> it.exercise_id::text, ''), 20000);
    insert into public.attempt_answers (attempt_id, exercise_id, response) values (att, it.exercise_id, to_jsonb(txt));
    -- kamida 40 so'z yozilgan vazifa hisoblanadi
    if coalesce(array_length(regexp_split_to_array(nullif(trim(txt), ''), '\s+'), 1), 0) >= 40 then done := done + 1; end if;
  end loop;
  rw := public._practice_reward(uid, p_exam_id, att, case when total = 0 then 0 else done::numeric / total end, 30, 'writing_submit');
  return jsonb_build_object('attempt_id', att, 'tasks_done', done, 'xp', rw -> 'xp', 'gems', rw -> 'gems');
end $$;

-- Speaking: asos 30 XP (javob berilgan savollar ulushiga qarab)
create or replace function public.submit_speaking_live(p_exam_id uuid, p_answers jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); att uuid; it record; a jsonb; sec int; txt text; done int := 0; total int := 0; rw jsonb;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if not exists (select 1 from public.exams where id = p_exam_id and is_published and section = 'speaking') then raise exception 'exam not available'; end if;
  insert into public.attempts (user_id, exam_id, status, submitted_at) values (uid, p_exam_id, 'submitted', now()) returning id into att;
  for it in
    select i.exercise_id from public.exam_sections s join public.exam_items i on i.section_id = s.id
    where s.exam_id = p_exam_id order by i.sort_order
  loop
    total := total + 1;
    a := p_answers -> it.exercise_id::text;
    sec := least(greatest(coalesce((a ->> 'sec')::int, 0), 0), 300);
    txt := left(coalesce(a ->> 'transcript', ''), 5000);
    insert into public.attempt_answers (attempt_id, exercise_id, response) values (att, it.exercise_id, jsonb_build_object('sec', sec, 'transcript', txt));
    if sec >= 2 then done := done + 1; end if;
  end loop;
  rw := public._practice_reward(uid, p_exam_id, att, case when total = 0 then 0 else done::numeric / total end, 30, 'speaking_submit');
  return jsonb_build_object('attempt_id', att, 'answered', done, 'xp', rw -> 'xp', 'gems', rw -> 'gems');
end $$;

-- Full Mock (keyin ulanadi): 4 bo'lim birga — asos 120 XP, olmos 10 (birinchi marta) va yuqori natija uchun yana 10.
create or replace function public._mock_reward(p_user uuid, p_mock text, p_ratio numeric, p_first boolean) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare xp int; gems int := 0;
begin
  xp := round(120 * (0.35 + 0.65 * greatest(least(p_ratio, 1), 0)));
  if not p_first then xp := ceil(xp / 4.0); end if;
  perform public._give_xp(p_user, xp, 'mock_submit');
  gems := gems + public._give_gems(p_user, 10, 'mock', p_mock);
  if p_ratio >= 0.75 then gems := gems + public._give_gems(p_user, 10, 'mock_high', p_mock); end if;
  return jsonb_build_object('xp', xp, 'gems', gems);
end $$;
revoke execute on function public._mock_reward(uuid, text, numeric, boolean) from public, anon, authenticated;
