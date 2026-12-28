-- Daily English qayerdan boshlanadi: 1) kirish testi natijasi (placement_band),
-- 2) foydalanuvchi o'zi aytgan daraja (onboarding_answers.current: IELTS band "5.5" yoki CEFR "B1"), 3) A1.
CREATE OR REPLACE FUNCTION public._band_to_level(b numeric) RETURNS text LANGUAGE sql IMMUTABLE SET search_path TO ''
AS $$ select case when b is null then null when b < 4 then 'A1' when b < 5 then 'A2' when b < 6 then 'B1' when b < 7 then 'B2' else 'C1' end $$;

CREATE OR REPLACE FUNCTION public.daily_start_level(p_user uuid DEFAULT auth.uid())
 RETURNS text LANGUAGE sql STABLE SECURITY DEFINER SET search_path TO ''
AS $function$
  select coalesce(
    public._band_to_level(p.placement_band),
    case when upper(coalesce(p.onboarding_answers ->> 'current', p.onboarding_answers ->> 'level')) in ('A1','A2','B1','B2','C1')
           then upper(coalesce(p.onboarding_answers ->> 'current', p.onboarding_answers ->> 'level'))
         when upper(coalesce(p.onboarding_answers ->> 'current', p.onboarding_answers ->> 'level')) = 'C2' then 'C1'
         when (p.onboarding_answers ->> 'current') ~ '^[0-9](\.[05])?$'
           then public._band_to_level((p.onboarding_answers ->> 'current')::numeric)
    end,
    'A1')
  from public.profiles p where p.id = p_user;
$function$;
