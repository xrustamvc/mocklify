-- Speaking AI: baholash natijasi va kunlik AI limiti (bepul Gemini kvotasini himoya qilish uchun).
alter table public.attempts add column if not exists ai_feedback jsonb;

create table if not exists public.ai_usage (
  user_id uuid not null references public.profiles (id) on delete cascade,
  day     date not null default ((now() at time zone 'Asia/Tashkent')::date),
  kind    text not null,
  n       int  not null default 0,
  primary key (user_id, day, kind)
);
alter table public.ai_usage enable row level security;
-- Faqat server (service role) yozadi/o'qiydi; foydalanuvchilarga siyosat yo'q.

-- Limitni bitta qadamda tekshirib oshiradi. true = ruxsat.
create or replace function public.ai_take(p_user uuid, p_kind text, p_limit int) returns boolean
language plpgsql security definer set search_path = '' as $$
declare cur int;
begin
  insert into public.ai_usage (user_id, kind, n) values (p_user, p_kind, 1)
  on conflict (user_id, day, kind) do update set n = public.ai_usage.n + 1
  returning n into cur;
  return cur <= p_limit;
end $$;
revoke execute on function public.ai_take(uuid, text, int) from public, anon, authenticated;

-- Server ichki sozlamalari (masalan, AI selftest tokeni). Faqat service role o'qiydi.
create table if not exists public.app_secrets (key text primary key, value text not null);
alter table public.app_secrets enable row level security;
revoke all on public.app_secrets from anon, authenticated;
