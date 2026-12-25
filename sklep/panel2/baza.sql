-- Protokół Ocaleni: baza panelu sklepu. Można uruchomić wielokrotnie.
-- Tabele są zamknięte (RLS bez polityk): wszystko idzie przez funkcje, a dane widzi tylko właściciel.
create table if not exists public.po_wlasciciel (uid uuid primary key);
create table if not exists public.po_oferty (
  id bigint generated always as identity primary key,
  cena int not null check (cena between 1 and 49),
  mail text not null check (length(mail) <= 200),
  czemu text not null default '' check (length(czemu) <= 300),
  st text not null default 'nowa' check (st in ('nowa','ok','zl')),
  kod text, wyslane timestamptz, odp timestamptz,
  utworzona timestamptz not null default now());
create table if not exists public.po_kody (kod text primary key, cena int not null, oferta bigint unique references public.po_oferty(id));
create table if not exists public.po_licznik (dz date, godz int, typ text, zr text, n int not null default 0, primary key (dz, godz, typ, zr));
alter table public.po_wlasciciel enable row level security;
alter table public.po_oferty enable row level security;
alter table public.po_kody enable row level security;
alter table public.po_licznik enable row level security;
revoke all on public.po_wlasciciel, public.po_oferty, public.po_kody, public.po_licznik from public, anon, authenticated;

create or replace function public.po_ja() returns boolean language sql stable security definer set search_path = '' as
$$ select exists (select 1 from public.po_wlasciciel where uid = auth.uid()) $$;

-- licznik bez danych osobowych: tylko dzień, godzina, co i skąd
create or replace function public.po_licz(t text, z text) returns void language plpgsql security definer set search_path = '' as $$
declare k timestamp := now() at time zone 'Europe/Warsaw';
begin
  if t !~ '^(wejscie|kup|czat|film|teczka|galeria|widzi-cene|cena-([1-9]|[1-4][0-9]))$' then return; end if;
  if z is null or z not in ('TikTok','Instagram','YouTube','Google','Facebook','Inne wyszukiwarki','Inne') then z := 'Bez źródła'; end if;
  insert into public.po_licznik values (k::date, extract(hour from k)::int, t, z, 1)
  on conflict (dz, godz, typ, zr) do update set n = public.po_licznik.n + 1;
end $$;

create or replace function public.po_oferta(c int, m text, d text) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  m := lower(trim(coalesce(m, ''))); d := left(trim(coalesce(d, '')), 300);
  if c is null or c not between 1 and 49 or length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return false; end if;
  if (select count(*) from public.po_oferty where utworzona > now() - interval '1 hour') >= 150 then return false; end if;
  if m <> 'protokolocaleni@gmail.com' and exists (select 1 from public.po_oferty where mail = m and (st = 'nowa' or utworzona > now() - interval '1 day')) then return true; end if;
  insert into public.po_oferty (cena, mail, czemu) values (c, m, d); return true;
end $$;

create or replace function public.po_panel(ile int) returns json language plpgsql stable security definer set search_path = '' as $$
declare dzis date := (now() at time zone 'Europe/Warsaw')::date; od date;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  ile := least(greatest(coalesce(ile, 30), 1), 365); od := dzis - ile + 1;
  return json_build_object(
    'dni', (select json_agg(json_build_object('dz', g::date, 'w', coalesce((select sum(n) from public.po_licznik l where l.dz = g::date and typ = 'wejscie'), 0)) order by g) from generate_series(dzis - 2 * ile + 1, dzis, interval '1 day') g),
    'godz', (select coalesce(json_agg(x), '[]') from (select godz h, extract(isodow from dz)::int - 1 d, sum(n) n from public.po_licznik where dz >= od and typ = 'wejscie' group by 1, 2) x),
    'zr', (select coalesce(json_agg(x), '[]') from (select zr, sum(n) n from public.po_licznik where dz >= od and typ = 'wejscie' group by 1) x),
    'kl', (select coalesce(json_object_agg(typ, n), '{}') from (select typ, sum(n) n from public.po_licznik where dz >= od and typ <> 'wejscie' group by 1) x),
    'oferty', (select coalesce(json_agg(x), '[]') from (select id, cena, mail, czemu, st, kod, wyslane, utworzona from public.po_oferty order by utworzona desc limit 300) x));
end $$;

-- zgoda rezerwuje jednorazowy kod; ponowne kliknięcie oddaje ten sam kod
create or replace function public.po_odpowiedz(i bigint, tak boolean) returns json language plpgsql security definer set search_path = '' as $$
declare o public.po_oferty; k text;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  select * into o from public.po_oferty where id = i for update;
  if not found then raise exception 'nie ma tej propozycji'; end if;
  if tak and o.kod is null then
    select kod into k from public.po_kody where cena = o.cena and oferta is null limit 1 for update skip locked;
    if k is null then raise exception 'skonczyly sie kody na % zl', o.cena; end if;
    update public.po_kody set oferta = i where kod = k;
  else k := o.kod; end if;
  if not tak and o.kod is not null then raise exception 'zgoda juz zapadla'; end if;
  update public.po_oferty set kod = k, st = case when tak then 'ok' else 'zl' end, odp = now(), wyslane = case when st = (case when tak then 'ok' else 'zl' end) then wyslane end where id = i returning * into o;
  return json_build_object('id', o.id, 'st', o.st, 'kod', o.kod, 'wyslane', o.wyslane);
end $$;

create or replace function public.po_wyslane(i bigint) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_oferty set wyslane = now() where id = i and st <> 'nowa';
end $$;

revoke all on function public.po_ja(), public.po_licz(text, text), public.po_oferta(int, text, text), public.po_panel(int), public.po_odpowiedz(bigint, boolean), public.po_wyslane(bigint) from public, anon, authenticated;
grant usage on schema public to anon, authenticated;
grant execute on function public.po_licz(text, text), public.po_oferta(int, text, text) to anon, authenticated;
grant execute on function public.po_panel(int), public.po_odpowiedz(bigint, boolean), public.po_wyslane(bigint) to authenticated;

-- Druga migracja (w bazie jako „historia_i_zamowienia”): tabele po_historia i po_zamowienia, funkcja po_wgraj_historie,
-- nowa wersja po_panel (wejścia = licznik + historia, sprzedaż z po_zamowienia, „licz” = wejścia od startu licznika)
-- oraz funkcja brzegowa „zamowienie”, która przyjmuje opłacone zamówienia ze sklepu. Pełny kod: Supabase → Database → Migrations / Edge Functions.

-- hasło aplikacji Gmail leży zaszyfrowane w sejfie bazy; czyta je tylko funkcja „mail”
create or replace function public.po_poczta() returns text language sql security definer set search_path to '' as $f$ select decrypted_secret from vault.decrypted_secrets where name = 'gmail_haslo' limit 1 $f$;
create or replace function public.po_poczta_zapisz(h text) returns void language plpgsql security definer set search_path to '' as $f$
declare i uuid;
begin
  if h !~ '^[a-z]{16}$' then raise exception 'zly ksztalt'; end if;
  select id into i from vault.secrets where name = 'gmail_haslo';
  if i is null then perform vault.create_secret(h, 'gmail_haslo'); else perform vault.update_secret(i, h); end if;
end $f$;
revoke all on function public.po_poczta(), public.po_poczta_zapisz(text) from public, anon, authenticated;
grant execute on function public.po_poczta(), public.po_poczta_zapisz(text) to service_role;
-- Późniejsza zmiana: kazda_cena.sql (każda cena w panelu i na e-mailu, nowa wersja po_oferta i po_powiadom).
