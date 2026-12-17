-- SAT bo'limlari: Reading and Writing ('rw') va Math ('math')
alter type public.ielts_section add value if not exists 'rw';
alter type public.ielts_section add value if not exists 'math';
