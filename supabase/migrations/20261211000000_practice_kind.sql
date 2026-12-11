alter type public.exam_kind add value if not exists 'practice';
create type public.ielts_section as enum ('listening', 'reading', 'writing', 'speaking');
