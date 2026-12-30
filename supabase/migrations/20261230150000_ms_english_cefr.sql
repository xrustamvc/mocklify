-- Milliy sertifikat · Ingliz tili CEFR (Multilevel) formatida o'tkaziladi:
-- ro'yxatdan o'tishda "ms-english" tanlaganlar alohida bo'limga emas, CEFR yo'nalishiga tushadi.
do $$
declare d text;
begin
  select pg_get_functiondef('public.finish_onboarding(text, text[], jsonb)'::regprocedure) into d;
  if position('ms-english' in d) > 0 then return; end if;
  d := replace(d,
    $a$when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-law'] then 'mshuquq' end;$a$,
    $a$when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-law'] then 'mshuquq'
             when a->>'cert' = 'ms' and coalesce(p_items, '{}') && array['ms-english'] then 'cefr' end;$a$);
  d := replace(d, $a$when 'ms-law' then 'mshuquq' else x end$a$, $a$when 'ms-law' then 'mshuquq' when 'ms-english' then 'cefr' else x end$a$);
  d := replace(d, $a$'ms-biology', 'ms-law') order by i$a$, $a$'ms-biology', 'ms-law', 'ms-english') order by i$a$);
  if (length(d) - length(replace(d, 'ms-english', ''))) / length('ms-english') <> 3 then
    raise exception 'finish_onboarding: kutilgan matn topilmadi';
  end if;
  execute d;
end $$;

-- Avval ms-english tanlab IELTS ga tushib qolganlar CEFR ga o'tkaziladi
update public.profiles set workspace = 'cefr'
 where workspace = 'ielts' and onboarding_answers->>'cert' = 'ms'
   and coalesce(onboarding_answers->'picks', '[]'::jsonb) ? 'ms-english'
   and not coalesce(onboarding_answers->'picks', '[]'::jsonb) ?| array['ms-math', 'ms-mother-tongue', 'ms-history', 'ms-biology', 'ms-law'];
