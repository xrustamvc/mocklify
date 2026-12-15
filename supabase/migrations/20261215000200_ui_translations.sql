-- Interfeys tarjimalari (ingliz va o'zbekchadan boshqa tillar). Hamma o'qiy oladi, yozish faqat ui-translate funksiyasi orqali (service role).
create table if not exists public.ui_translations (
  lang       text primary key check (lang ~ '^[a-z]{2,3}(-[A-Za-z]{2,4})?$'),
  name       text not null,
  dict       jsonb not null default '{}'::jsonb,
  source     jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.ui_translations enable row level security;
create policy "tarjimalar: hamma o'qiydi" on public.ui_translations for select to anon, authenticated using (true);
revoke insert, update, delete on public.ui_translations from anon, authenticated;
grant select on public.ui_translations to anon, authenticated;
grant all on public.ui_translations to service_role;

-- Tarjimani ishga tushirish (faqat postgres/admin): har chaqiriqda eng kam tarjima qilingan N ta til yuboriladi
-- select * from public._ui_translate_round(10, 2);

-- Yordamchi: bitta tilni tarjimaga yuborish (pg_net orqali ui-translate funksiyasiga)
create or replace function public._ui_translate(p_lang text, p_name text, p_chunks int default 1, p_size int default 150) returns bigint
language sql security definer set search_path = '' as $$
  select net.http_post(
    url := 'https://ghmwswprxetsivjnbkjb.supabase.co/functions/v1/ui-translate',
    headers := jsonb_build_object('Content-Type','application/json','x-admin',(select value from public.app_secrets where key='selftest_token')),
    body := jsonb_build_object('lang',p_lang,'name',p_name,'chunk',p_size,'max_chunks',p_chunks,
      'source_url','https://raw.githubusercontent.com/xrustamvc/mocklify/' || (select value from public.app_secrets where key = 'ui_source_sha') || '/supabase/content/ui_en.json'),
    timeout_milliseconds := 150000);
$$;
revoke execute on function public._ui_translate(text, text, int, int) from public, anon, authenticated;

create or replace function public._ui_translate_round(p_n int default 8, p_chunks int default 1) returns setof text
language plpgsql security definer set search_path = '' as $$
declare r record;
begin
  for r in select lang, name from public.ui_translations
           where (select count(*) from jsonb_object_keys(dict)) < 454
           order by (select count(*) from jsonb_object_keys(dict)), updated_at limit p_n loop
    perform public._ui_translate(r.lang, r.name, p_chunks, 150);
    update public.ui_translations set updated_at = now() where lang = r.lang;
    return next r.lang;
  end loop;
end $$;
revoke execute on function public._ui_translate_round(int, int) from public, anon, authenticated;
