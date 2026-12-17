-- Milliy sertifikat · Matematika workspace va "Mavzular" bo'limi uchun progress.
-- Mavzu matnlari va misollar saytning o'zida (statik JSON) turadi; bazada faqat foydalanuvchi natijalari.

alter table public.profiles drop constraint if exists profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check check (workspace in ('ielts', 'cefr', 'sat', 'msmath'));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

-- Onboardingda Milliy sertifikat · Matematika tanlansa, shu workspace ochiladi
create or replace function public.finish_onboarding(p_goal text, p_items text[], p_answers jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a jsonb := coalesce(p_answers, '{}'::jsonb); mins int; tb numeric; ws text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if pg_column_size(a) > 8000 then raise exception 'answers_too_big'; end if;
  perform public.finish_onboarding(p_goal, p_items);
  mins := case when (a->>'time') ~ '^\d{1,3}$' then (a->>'time')::int end;
  tb := case when a->>'cert' = 'ielts' and (a->>'target') ~ '^\d(\.\d)?$' then (a->>'target')::numeric end;
  ws := case when a->>'cert' in ('ielts', 'cefr', 'sat') then a->>'cert'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-math'] then 'msmath' end;
  if ws is null then
    select case when x = 'ms-math' then 'msmath' else x end into ws
      from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat', 'ms-math') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;

-- Avval Milliy sertifikat · Matematikani tanlab ro'yxatdan o'tganlar
update public.profiles set workspace = 'msmath'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-math';

-- Mavzu bo'yicha natijalar
create table if not exists public.msm_progress (
  user_id uuid not null references auth.users on delete cascade,
  topic text not null check (topic ~ '^[0-9]{1,2}(\.[0-9]{1,2}){1,2}$'),
  best int not null default 0,
  total int not null,
  attempts int not null default 1,
  rewarded boolean not null default false,
  updated_at timestamptz not null default now(),
  primary key (user_id, topic)
);
alter table public.msm_progress enable row level security;
drop policy if exists msm_progress_own on public.msm_progress;
create policy msm_progress_own on public.msm_progress for select to authenticated using (user_id = auth.uid());

create or replace function public.msm_progress() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(topic, jsonb_build_object('best', best, 'total', total)), '{}'::jsonb)
    from public.msm_progress where user_id = auth.uid();
$$;

-- Mavzu mashqi tugadi: natijani saqlaydi; mukofot har mavzu uchun bir marta (60% va undan yuqori bo'lsa)
create or replace function public.msm_topic_finish(p_topic text, p_correct int, p_total int) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); r public.msm_progress; xp int := 0; gems int := 0;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_topic !~ '^[0-9]{1,2}(\.[0-9]{1,2}){1,2}$' then raise exception 'bad_topic'; end if;
  if p_total not between 1 and 30 or p_correct not between 0 and p_total then raise exception 'bad_score'; end if;
  insert into public.msm_progress (user_id, topic, best, total) values (uid, p_topic, p_correct, p_total)
  on conflict (user_id, topic) do update set best = greatest(public.msm_progress.best, excluded.best),
    total = excluded.total, attempts = public.msm_progress.attempts + 1, updated_at = now()
  returning * into r;
  if not r.rewarded and p_correct >= ceil(p_total * 0.6) then
    xp := 10 + p_correct;
    perform public._give_xp(uid, xp, 'msm_topic');
    gems := public._give_gems(uid, 1, 'msm_topic', p_topic);
    update public.msm_progress set rewarded = true where user_id = uid and topic = p_topic;
  end if;
  return jsonb_build_object('best', r.best, 'total', r.total, 'xp', xp, 'gems', gems);
end $$;

revoke execute on function public.msm_progress(), public.msm_topic_finish(text, int, int) from public, anon;
grant execute on function public.msm_progress(), public.msm_topic_finish(text, int, int) to authenticated;
