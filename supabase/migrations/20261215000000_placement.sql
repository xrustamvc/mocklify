-- Daraja aniqlash testi (18 savol) va maqsad band
alter table public.profiles
  add column if not exists placement_band numeric(2,1),
  add column if not exists target_band numeric(2,1),
  add column if not exists placement_done_at timestamptz;

-- Javoblar serverda tekshiriladi: kalit faqat shu funksiyada
create or replace function public.submit_placement(p_answers int[])
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  keys int[] := array[1,1,1,2,0,1, 2,0,1,2,1,2, 1,2,0,1,1,1];
  correct int := 0; score numeric := 0; band numeric; w numeric;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  if p_answers is null or cardinality(p_answers) = 0 then
    update public.profiles set placement_done_at = now(), updated_at = now() where id = uid;
    return jsonb_build_object('band', null, 'correct', 0, 'total', 18);
  end if;
  if cardinality(p_answers) <> 18 then raise exception 'need_18_answers'; end if;
  for i in 1..18 loop
    if p_answers[i] = keys[i] then
      correct := correct + 1;
      w := case when i <= 6 then 1 when i <= 12 then 1.5 else 2 end;
      score := score + w;
    end if;
  end loop;
  band := round((3 + score / 27 * 5.5) * 2) / 2;
  update public.profiles set placement_band = band, placement_done_at = now(), updated_at = now() where id = uid;
  return jsonb_build_object('band', band, 'correct', correct, 'total', 18);
end $$;

create or replace function public.set_target_band(p_target numeric)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  if p_target is null or p_target < 1 or p_target > 9 or (p_target * 2) <> floor(p_target * 2) then raise exception 'invalid_target'; end if;
  update public.profiles set target_band = p_target, updated_at = now() where id = auth.uid();
end $$;

revoke execute on function public.submit_placement(int[]) from public, anon;
revoke execute on function public.set_target_band(numeric) from public, anon;
grant execute on function public.submit_placement(int[]) to authenticated;
grant execute on function public.set_target_band(numeric) to authenticated;
