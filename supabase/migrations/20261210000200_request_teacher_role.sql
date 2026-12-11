-- Google orqali kirganlar rolni ro'yxatdan o'tishda tanlay olmaydi, shuning uchun
-- onboarding'da "O'qituvchiman" deyishi mumkin. Faqat student → teacher (pending), admin emas.
create or replace function public.request_teacher_role() returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  update public.profiles
     set role = 'teacher', teacher_status = 'pending'
   where id = auth.uid() and role = 'student' and not onboarded;
end $$;

revoke execute on function public.request_teacher_role() from public, anon;
grant execute on function public.request_teacher_role() to authenticated;
