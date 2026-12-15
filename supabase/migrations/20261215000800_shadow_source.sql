-- Gaplar qayerdan olingani: YouTube subtitri (Supadata), Gemini yoki Supadata AI
alter table public.shadow_videos add column if not exists source text;
