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
