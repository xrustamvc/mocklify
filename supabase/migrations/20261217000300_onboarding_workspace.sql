-- Onboardingda tanlangan sertifikat (IELTS / CEFR / SAT) workspace'ni ham belgilaydi.
create or replace function public.finish_onboarding(p_goal text, p_items text[], p_answers jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); a jsonb := coalesce(p_answers, '{}'::jsonb); mins int; tb numeric; ws text;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if pg_column_size(a) > 8000 then raise exception 'answers_too_big'; end if;
  perform public.finish_onboarding(p_goal, p_items);
  mins := case when (a->>'time') ~ '^\d{1,3}$' then (a->>'time')::int end;
  tb := case when a->>'cert' = 'ielts' and (a->>'target') ~ '^\d(\.\d)?$' then (a->>'target')::numeric end;
  -- Workspace: avval tanlangan sertifikat, bo'lmasa tanlovlar ichidagi birinchi imtihon
  ws := case when a->>'cert' in ('ielts', 'cefr', 'sat') then a->>'cert' end;
  if ws is null then
    select x into ws from unnest(coalesce(p_items, '{}')) with ordinality u(x, i)
     where x in ('ielts', 'cefr', 'sat') order by i limit 1;
  end if;
  update public.profiles set onboarding_answers = a,
    daily_minutes = case when mins between 1 and 240 then mins else daily_minutes end,
    target_band = case when tb between 1 and 9 then tb else target_band end,
    workspace = coalesce(ws, workspace)
  where id = uid;
end $$;
revoke execute on function public.finish_onboarding(text, text[], jsonb) from public, anon;
grant execute on function public.finish_onboarding(text, text[], jsonb) to authenticated;

-- Avval ro'yxatdan o'tib, noto'g'ri workspace'da qolganlar
update public.profiles set workspace = onboarding_answers->>'cert'
 where workspace = 'ielts' and onboarding_answers->>'cert' in ('cefr', 'sat');
