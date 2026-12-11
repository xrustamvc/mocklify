-- Section Practice: bitta bo'lim bo'yicha testlar (Listening / Reading / Writing / Speaking)
alter table public.exams
  add column section     public.ielts_section,
  add column level       text check (level in ('intermediate', 'upper', 'advanced')),
  add column target_band numeric(2,1),
  add column number      int;
create unique index exams_track_kind_section_number on public.exams (track_id, kind, section, number) where number is not null;

-- Sevimli testlar (yulduzcha)
create table public.exam_favorites (
  user_id    uuid references public.profiles (id) on delete cascade,
  exam_id    uuid references public.exams (id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, exam_id)
);
alter table public.exam_favorites enable row level security;
grant select, insert, delete on public.exam_favorites to authenticated;
create policy "sevimlilar: o'ziniki" on public.exam_favorites for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Ro'yxat uchun: testlar + foydalanuvchining eng yaxshi natijasi, yechilganmi, sevimlimi, mazmuni bormi
create or replace function public.practice_tests(p_track text)
returns table (id uuid, number int, title text, section public.ielts_section, duration_min int, level text,
               target_band numeric, best_score numeric, solved boolean, favorite boolean, has_content boolean)
language sql stable security invoker set search_path = '' as $$
  select e.id, e.number, e.title, e.section, e.duration_min, e.level, e.target_band,
         (select max(nullif(a.scaled_score, '')::numeric) from public.attempts a
           where a.exam_id = e.id and a.user_id = auth.uid() and a.status = 'graded'),
         exists (select 1 from public.attempts a
           where a.exam_id = e.id and a.user_id = auth.uid() and a.status in ('submitted', 'graded')),
         exists (select 1 from public.exam_favorites f where f.exam_id = e.id and f.user_id = auth.uid()),
         exists (select 1 from public.exam_sections s join public.exam_items i on i.section_id = s.id where s.exam_id = e.id)
  from public.exams e join public.tracks t on t.id = e.track_id
  where t.slug = p_track and e.kind = 'practice' and e.is_published
  order by e.number, e.section;
$$;
revoke execute on function public.practice_tests(text) from public, anon;
grant execute on function public.practice_tests(text) to authenticated;
