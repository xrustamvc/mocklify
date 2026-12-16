-- Daily English lug'atini tarjimaga yuborish (faqat admin): select public._daily_translate('ru', 'Russian', 4);
-- Manba commit'i app_secrets.daily_source_sha da saqlanadi.
create or replace function public._daily_translate(p_lang text, p_name text, p_chunks int default 4, p_size int default 110) returns bigint
language sql security definer set search_path = '' as $$
  select net.http_post(
    url := 'https://ghmwswprxetsivjnbkjb.supabase.co/functions/v1/daily-translate',
    headers := jsonb_build_object('Content-Type','application/json','x-admin',(select value from public.app_secrets where key='selftest_token')),
    body := jsonb_build_object('lang',p_lang,'name',p_name,'chunk',p_size,'max_chunks',p_chunks,
      'source_url','https://raw.githubusercontent.com/xrustamvc/mocklify/' || (select value from public.app_secrets where key = 'daily_source_sha') || '/supabase/content/daily_src.json'),
    timeout_milliseconds := 180000);
$$;
revoke execute on function public._daily_translate(text, text, int, int) from public, anon, authenticated;

-- Eng kam tarjima qilingan N ta tilni navbat bilan yuborish (ui_translations'dagi tillar ro'yxati asosida)
create or replace function public._daily_translate_round(p_n int default 4, p_chunks int default 4) returns setof text
language plpgsql security definer set search_path = '' as $$
declare r record; total int := (select count(*) from jsonb_object_keys((select source from public.daily_glossary where lang = 'uz')));
begin
  for r in select u.lang, u.name, coalesce((select count(*) from jsonb_object_keys(g.dict)), 0) n
           from public.ui_translations u left join public.daily_glossary g on g.lang = u.lang
           where u.lang not in ('en', 'uz') and coalesce((select count(*) from jsonb_object_keys(g.dict)), 0) < total
           order by n, u.lang limit p_n loop
    perform public._daily_translate(r.lang, r.name, p_chunks, 110);
    return next r.lang;
  end loop;
end $$;
revoke execute on function public._daily_translate_round(int, int) from public, anon, authenticated;
