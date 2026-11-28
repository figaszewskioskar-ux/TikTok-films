-- Hustler Couple – wspólna baza panelu torebek
-- Wklej całość w Supabase: SQL Editor → New query → Run

create table if not exists public.bags (
  id bigint generated always as identity primary key,
  nr int,
  color text not null,
  date date not null default current_date,
  cost numeric not null default 240,
  status text not null default 'stan' check (status in ('stan', 'sprzedana')),
  sold numeric,
  sold_date date,
  created_by text,
  created_at timestamptz not null default now()
);

create table if not exists public.notes (
  id bigint generated always as identity primary key,
  cat text not null check (cat in ('tytuly', 'opisy', 'notatki')),
  title text,
  text text not null,
  created_by text,
  created_at timestamptz not null default now()
);

-- Dostęp tylko dla zalogowanych kont (figaa, nicole)
alter table public.bags enable row level security;
alter table public.notes enable row level security;

drop policy if exists "zalogowani - torebki" on public.bags;
create policy "zalogowani - torebki" on public.bags
  for all to authenticated using (true) with check (true);

drop policy if exists "zalogowani - notatki" on public.notes;
create policy "zalogowani - notatki" on public.notes
  for all to authenticated using (true) with check (true);

-- Zmiany widoczne na żywo u obu osób
alter publication supabase_realtime add table public.bags;
alter publication supabase_realtime add table public.notes;

-- Uprawnienia dla zalogowanych (nowe projekty Supabase nie nadają ich automatycznie)
grant usage on schema public to authenticated;
grant select, insert, update, delete on public.bags, public.notes to authenticated;
