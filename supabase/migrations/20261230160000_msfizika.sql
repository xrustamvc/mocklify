-- Milliy sertifikat · Fizika: 45 topshiriq, 150 daqiqa (32 yopiq test, 3 moslashtirish, 10 ochiq a/b topshiriq).
-- Umumiy MS mock dvigateli (mso_*) ishlatiladi: subject 'fizika', track va workspace 'msfizika'.
alter table public.mso_mocks drop constraint if exists mso_mocks_subject_check;
alter table public.mso_mocks add constraint mso_mocks_subject_check check (subject in ('ona', 'tarix', 'bio', 'huquq', 'fizika'));

create or replace function public._mso_track(p_subject text) returns text
language sql immutable set search_path = '' as $$
  select case p_subject when 'tarix' then 'mstarix' when 'bio' then 'msbio' when 'huquq' then 'mshuquq' when 'fizika' then 'msfizika' else 'msona' end $$;

alter table public.profiles drop constraint profiles_workspace_check;
alter table public.profiles add constraint profiles_workspace_check
  check (workspace = any (array['ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'mshuquq', 'msfizika', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es']));

create or replace function public.set_workspace(p_ws text) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_ws not in ('ielts', 'cefr', 'sat', 'msmath', 'msona', 'mstarix', 'msbio', 'mshuquq', 'msfizika', 'lang-en', 'lang-ru', 'lang-ko', 'lang-zh', 'lang-tr', 'lang-de', 'lang-ar', 'lang-ja', 'lang-fr', 'lang-es') then raise exception 'bad_workspace'; end if;
  update public.profiles set workspace = p_ws, updated_at = now() where id = auth.uid();
end $$;

-- Ro'yxatdan o'tishda "ms-physics" tanlanganlar Fizika yo'nalishiga tushadi
do $$
declare d text;
begin
  select pg_get_functiondef('public.finish_onboarding(text, text[], jsonb)'::regprocedure) into d;
  if position('ms-physics' in d) > 0 then return; end if;
  d := replace(d,
    $a$when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-law'] then 'mshuquq'$a$,
    $a$when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-law'] then 'mshuquq'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-physics'] then 'msfizika'$a$);
  d := replace(d, $a$when 'ms-english' then 'cefr' else x end$a$, $a$when 'ms-english' then 'cefr' when 'ms-physics' then 'msfizika' else x end$a$);
  d := replace(d, $a$'ms-law', 'ms-english') order by i$a$, $a$'ms-law', 'ms-english', 'ms-physics') order by i$a$);
  if (length(d) - length(replace(d, 'ms-physics', ''))) / length('ms-physics') <> 3 then
    raise exception 'finish_onboarding: kutilgan matn topilmadi';
  end if;
  execute d;
end $$;

-- AI natijasini mock_results ga yozishda yangi track ham hisobga olinadi
do $$
declare src text;
begin
  select pg_get_functiondef('public.mso_ai_apply(uuid, jsonb)'::regprocedure) into src;
  if position('msfizika' in src) > 0 then return; end if;
  src := replace(src, $q$track in ('msona', 'mstarix', 'msbio', 'mshuquq')$q$, $q$track in ('msona', 'mstarix', 'msbio', 'mshuquq', 'msfizika')$q$);
  if position('msfizika' in src) = 0 then raise exception 'mso_ai_apply: kutilgan matn topilmadi'; end if;
  execute src;
end $$;
revoke execute on function public.mso_ai_apply(uuid, jsonb) from public, anon, authenticated;

-- Avval Fizikani tanlab IELTS ga tushib qolganlar Fizika yo'nalishiga o'tkaziladi
update public.profiles set workspace = 'msfizika'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-physics'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ?| array['ms-math', 'ms-mother-tongue', 'ms-history', 'ms-biology', 'ms-law', 'ms-english'];
