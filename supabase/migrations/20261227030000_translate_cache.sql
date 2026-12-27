create table if not exists public.tr_cache (
  k text primary key, src_lang text not null, dst_lang text not null, src text not null,
  result jsonb not null, hits int not null default 0, created_at timestamptz not null default now()
);
alter table public.tr_cache enable row level security;
revoke all on public.tr_cache from anon, authenticated;

create or replace function public.vocab_tr_get(p_ids int[], p_lang text)
returns table(word_id int, tr text, ex_tr text) language sql stable security definer set search_path to ''
as $$ select t.word_id, t.tr, t.ex_tr from public.vocab_tr t where t.lang = p_lang and t.word_id = any(p_ids[1:200]) $$;
revoke all on function public.vocab_tr_get(int[], text) from public, anon;
grant execute on function public.vocab_tr_get(int[], text) to authenticated;
