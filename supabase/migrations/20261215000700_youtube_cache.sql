-- YouTube qidiruv/lenta natijalarini 24 soat saqlab turamiz (kunlik bepul limitni tejash uchun)
create table if not exists public.yt_cache (
  key        text primary key,
  data       jsonb not null,
  created_at timestamptz not null default now()
);
alter table public.yt_cache enable row level security;  -- faqat server (service_role) o'qiydi
grant select, insert, update, delete on public.yt_cache to service_role;

-- Videoni istalgan foydalanuvchi ochishi mumkin (tayyorlanayotganini ham), shuning uchun hammasi ko'rinadi
drop policy if exists "shadow: tayyorlarini hamma ko'radi, o'zinikini ham" on public.shadow_videos;
create policy "shadow: hamma ko'radi" on public.shadow_videos for select to authenticated using (true);
