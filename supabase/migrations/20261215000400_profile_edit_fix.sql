-- Hozirgi (masalan Google'dan kelgan) rasm o'zgarmasa saqlashga ruxsat
create or replace function public.update_profile(p_full_name text, p_username text, p_bio text, p_avatar_url text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); u text := lower(trim(p_username)); base text; cur text;
begin
  if me is null then raise exception 'not authenticated'; end if;
  if char_length(trim(coalesce(p_full_name, ''))) not between 1 and 60 then raise exception 'bad_name'; end if;
  if u !~ '^[a-z0-9_.]{3,20}$' then raise exception 'bad_username'; end if;
  if exists (select 1 from public.profiles where username = u and id <> me) then raise exception 'username_taken'; end if;
  if char_length(coalesce(p_bio, '')) > 150 then raise exception 'bad_bio'; end if;
  select avatar_url into cur from public.profiles where id = me;
  base := '/storage/v1/object/public/avatars/' || me::text || '/';
  if p_avatar_url is not null and p_avatar_url <> '' and p_avatar_url is distinct from cur
     and position(base in p_avatar_url) = 0 then raise exception 'bad_avatar'; end if;
  update public.profiles set full_name = trim(p_full_name), username = u, bio = nullif(trim(p_bio), ''),
    avatar_url = nullif(p_avatar_url, ''), updated_at = now() where id = me;
  return public.public_profile(u);
end $$;

-- Storage yuklagandan keyin qatorni qaytarib o'qiydi, shuning uchun o'z papkasini ko'rish kerak
create policy "avatar: o'zinikini ko'rish" on storage.objects for select to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
