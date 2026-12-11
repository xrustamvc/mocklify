-- Boshlang'ich ma'lumotlar: yo'nalishlar, darajalar, tariflar va bitta namuna dars.
-- Qayta ishga tushirsa ham xavfsiz (on conflict).

with t(slug, title, type, ord, premium) as (values
  ('english',           'Ingliz tili',           'language', 1,  false),
  ('russian',           'Rus tili',              'language', 2,  false),
  ('korean',            'Koreys tili',           'language', 3,  false),
  ('math',              'Matematika',            'subject',  10, false),
  ('physics',           'Fizika',                'subject',  11, false),
  ('chemistry',         'Kimyo',                 'subject',  12, false),
  ('biology',           'Biologiya',             'subject',  13, false),
  ('history',           'Tarix',                 'subject',  14, false),
  ('mother-tongue',     'Ona tili va adabiyot',  'subject',  15, false),
  ('ielts',             'IELTS',                 'exam',     20, true),
  ('cefr',              'CEFR (multilevel)',     'exam',     21, true),
  ('milliy-sertifikat', 'Milliy sertifikat',     'exam',     22, true),
  ('sat',               'SAT',                   'exam',     23, true),
  ('dtm',               'DTM testlari',          'exam',     24, true)
)
insert into public.tracks (slug, title, type, sort_order, is_published, is_premium)
select slug, title, type::public.track_type, ord, true, premium from t
on conflict (slug) do update set title = excluded.title, sort_order = excluded.sort_order;

-- Darajalar
insert into public.levels (track_id, code, title, sort_order)
select tr.id, l.code, l.title, l.ord
from public.tracks tr
join (values
  -- tillar va CEFR
  ('english','A1','A1 — Boshlang''ich',1), ('english','A2','A2 — Elementar',2), ('english','B1','B1 — O''rta',3),
  ('english','B2','B2 — O''rtadan yuqori',4), ('english','C1','C1 — Yuqori',5),
  ('russian','A1','A1',1), ('russian','A2','A2',2), ('russian','B1','B1',3), ('russian','B2','B2',4),
  ('korean','A1','1-daraja',1), ('korean','A2','2-daraja',2), ('korean','B1','3-daraja',3),
  ('cefr','A2','A2',1), ('cefr','B1','B1',2), ('cefr','B2','B2',3), ('cefr','C1','C1',4),
  -- imtihonlar
  ('ielts','band-5','Band 5.0 gacha',1), ('ielts','band-6','Band 5.5–6.5',2), ('ielts','band-7','Band 7.0+',3),
  ('milliy-sertifikat','C','C daraja',1), ('milliy-sertifikat','B','B daraja',2), ('milliy-sertifikat','A','A daraja',3),
  ('sat','math','Math',1), ('sat','rw','Reading & Writing',2),
  ('dtm','majburiy','Majburiy fanlar',1), ('dtm','asosiy','Asosiy fanlar',2)
) as l(slug, code, title, ord) on l.slug = tr.slug
on conflict (track_id, code) do update set title = excluded.title, sort_order = excluded.sort_order;

-- Fanlar uchun 5–11-sinflar
insert into public.levels (track_id, code, title, sort_order)
select tr.id, g || '-sinf', g || '-sinf', g
from public.tracks tr cross join generate_series(5, 11) g
where tr.type = 'subject'
on conflict (track_id, code) do nothing;

-- Tariflar (narxlar vaqtinchalik)
insert into public.plans (code, title, for_role, price_uzs, max_students) values
  ('student_monthly', 'Premium (oylik)',            'student', 49000,  null),
  ('teacher_30',      'O''qituvchi — 30 o''quvchi', 'teacher', 199000, 30),
  ('teacher_100',     'O''qituvchi — 100 o''quvchi','teacher', 499000, 100)
on conflict (code) do update set title = excluded.title, price_uzs = excluded.price_uzs;

-- Namuna: Ingliz tili → A1 → "Salomlashish" darsi va 4 ta mashq
do $$
declare lv uuid; un uuid; ls uuid; ex uuid;
begin
  select l.id into lv from public.levels l join public.tracks t on t.id = l.track_id
   where t.slug = 'english' and l.code = 'A1';
  if exists (select 1 from public.units where level_id = lv) then return; end if;

  insert into public.units (level_id, title, sort_order) values (lv, 'Tanishuv', 1) returning id into un;
  insert into public.lessons (unit_id, title, topic, sort_order, is_published)
    values (un, 'Salomlashish', 'Greetings: hello, goodbye, how are you', 1, true) returning id into ls;

  insert into public.exercises (lesson_id, type, prompt, content, status, source, sort_order)
    values (ls, 'multiple_choice', '"Salom" ingliz tilida qanday bo''ladi?',
            '{"options": ["Goodbye", "Hello", "Thanks", "Sorry"]}', 'approved', 'manual', 1) returning id into ex;
  insert into public.exercise_answers values (ex, '{"value": "Hello"}', '"Hello" — salomlashish so''zi.');

  insert into public.exercises (lesson_id, type, prompt, content, status, source, sort_order)
    values (ls, 'word_order', 'Gapni tuzing: "Ismim Ali"',
            '{"words": ["Ali", "name", "My", "is"]}', 'approved', 'manual', 2) returning id into ex;
  insert into public.exercise_answers values (ex, '{"value": ["My", "name", "is", "Ali"]}', null);

  insert into public.exercises (lesson_id, type, prompt, content, status, source, sort_order)
    values (ls, 'fill_blank', 'Bo''sh joyni to''ldiring: "How ___ you?"',
            '{"text": "How ___ you?"}', 'approved', 'manual', 3) returning id into ex;
  insert into public.exercise_answers values (ex, '{"value": "are"}', '"How are you?" — "Qalaysiz?"');

  insert into public.exercises (lesson_id, type, prompt, content, status, source, sort_order)
    values (ls, 'matching', 'Juftlang',
            '{"left": ["Hello", "Goodbye", "Thank you"], "right": ["Rahmat", "Salom", "Xayr"]}',
            'approved', 'manual', 4) returning id into ex;
  insert into public.exercise_answers values (ex, '{"value": [["Hello","Salom"],["Goodbye","Xayr"],["Thank you","Rahmat"]]}', null);
end $$;
