-- Tayyorlash boshlangan vaqt: uzoq "processing" holatda qolgan videoni qayta boshlash uchun
alter table public.shadow_videos add column if not exists processing_at timestamptz not null default now();
