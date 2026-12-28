-- Milliy sertifikat · Huquqshunoslik: 45 topshiriq, 90 daqiqa (32 yopiq test, 3 vaziyatli yopiq topshiriq, 10 ochiq topshiriq).
-- Umumiy MS mock dvigateli (mso_*) ishlatiladi: subject 'huquq', track va workspace 'mshuquq'.
alter table public.mso_mocks drop constraint if exists mso_mocks_subject_check;
alter table public.mso_mocks add constraint mso_mocks_subject_check check (subject in ('ona', 'tarix', 'bio', 'huquq'));

create or replace function public._mso_track(p_subject text) returns text
language sql immutable set search_path = '' as $$
  select case p_subject when 'tarix' then 'mstarix' when 'bio' then 'msbio' when 'huquq' then 'mshuquq' else 'msona' end $$;

alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'mshuquq', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es']));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'mshuquq', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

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
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-math'] then 'msmath'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-mother-tongue'] then 'msona'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-history'] then 'mstarix'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-biology'] then 'msbio'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-law'] then 'mshuquq' end;
  if ws is null and p_goal = 'language' then
    select 'lang-' || x into ws from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('en', 'ru', 'ko', 'zh', 'tr', 'de', 'ar', 'ja', 'fr', 'es') order by i limit 1;
  end if;
  if ws is null then
    select case x when 'ms-math' then 'msmath' when 'ms-mother-tongue' then 'msona' when 'ms-history' then 'mstarix'
                  when 'ms-biology' then 'msbio' when 'ms-law' then 'mshuquq' else x end into ws
      from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat', 'ms-math', 'ms-mother-tongue', 'ms-history', 'ms-biology', 'ms-law') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;

update public.profiles set workspace = 'mshuquq'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-law'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ?| array['ms-math', 'ms-mother-tongue', 'ms-history', 'ms-biology'];

-- AI natijasini mock_results ga yozishda yangi track ham hisobga olinadi
do $$
declare src text;
begin
  select pg_get_functiondef('public.mso_ai_apply(uuid, jsonb)'::regprocedure) into src;
  src := replace(src, $q$track in ('msona', 'mstarix', 'msbio')$q$, $q$track in ('msona', 'mstarix', 'msbio', 'mshuquq')$q$);
  execute src;
end $$;
revoke execute on function public.mso_ai_apply(uuid, jsonb) from public, anon, authenticated;
