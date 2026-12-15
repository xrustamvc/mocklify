-- Onboarding savollariga javoblar (maqsad, daraja, muddat, kunlik vaqt va h.k.) profilda saqlanadi
alter table public.profiles add column if not exists onboarding_answers jsonb;
alter table public.profiles add column if not exists daily_minutes smallint check (daily_minutes is null or daily_minutes between 1 and 240);

create or replace function public.finish_onboarding(p_goal text, p_items text[], p_answers jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a jsonb := coalesce(p_answers, '{}'::jsonb); mins int; tb numeric;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if pg_column_size(a) > 8000 then raise exception 'answers_too_big'; end if;
  perform public.finish_onboarding(p_goal, p_items);   -- avvalgi tekshiruvlar va yozuvlar
  mins := case when (a->>'time') ~ '^\d{1,3}$' then (a->>'time')::int end;
  -- IELTS maqsadi bo'lsa, dashboarddagi maqsad bandi shu bo'ladi
  tb := case when a->>'cert' = 'ielts' and (a->>'target') ~ '^\d(\.\d)?$' then (a->>'target')::numeric end;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;
