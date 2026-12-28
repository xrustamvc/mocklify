-- Daily English Duolingo tuzilishida: bo'lim → tugun (node) → 3 ta dars (part); bo'lim o'rtasida kichik sandiq.
-- To'liq matn Supabase'da "daily_nodes_parts_mid_chest" migratsiyasi sifatida qo'llangan.
alter table public.lessons add column if not exists node smallint, add column if not exists part smallint;
update public.lessons set node = sort_order, part = 1 where node is null;
alter table public.unit_progress add column if not exists mid_opened_at timestamptz, add column if not exists mid_reward jsonb;
-- open_unit_chest(p_unit, p_kind 'mid'|'end') va import_daily_english(p jsonb) — qarang: Supabase migratsiyasi.
