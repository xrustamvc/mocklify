-- Boshqa foydalanuvchining obunasini tekshirib bo'lmasin (faqat o'zi yoki admin)
create or replace function public.has_active_subscription(uid uuid default auth.uid()) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.subscriptions
                 where user_id = uid and status = 'active' and now() between starts_at and ends_at)
     and (uid = auth.uid() or public.is_admin());
$$;
