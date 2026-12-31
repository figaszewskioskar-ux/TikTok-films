-- Program partnerski: trzy migracje w kolejności wdrożenia. Konta zakłada wyłącznie właściciel.
-- ==== program_partnerski ====
create table if not exists public.po_partnerzy (
  id bigint generated always as identity primary key,
  nazwa text not null check (length(nazwa) between 1 and 60),
  kod text not null unique check (kod ~ '^[a-z0-9-]{2,30}$'),
  procent int not null default 50 check (procent between 1 and 90),
  skrot text not null, aktywny boolean not null default true,
  utworzony timestamptz not null default now(), byl timestamptz);
create table if not exists public.po_partner_wej (partner bigint references public.po_partnerzy(id) on delete cascade, dz date, n int not null default 0, primary key (partner, dz));
create table if not exists public.po_polecenia (
  zam text primary key references public.po_zamowienia(id) on delete cascade,
  partner bigint not null references public.po_partnerzy(id), kiedy timestamptz not null,
  kwota numeric not null, prowizja numeric not null, zwrot boolean not null default false);
create table if not exists public.po_wyplaty (id bigint generated always as identity primary key, partner bigint not null references public.po_partnerzy(id), kwota numeric not null check (kwota > 0), kiedy timestamptz not null default now());
create index if not exists po_polecenia_partner on public.po_polecenia(partner);
create index if not exists po_wyplaty_partner on public.po_wyplaty(partner);
alter table public.po_partnerzy enable row level security;
alter table public.po_partner_wej enable row level security;
alter table public.po_polecenia enable row level security;
alter table public.po_wyplaty enable row level security;
revoke all on public.po_partnerzy, public.po_partner_wej, public.po_polecenia, public.po_wyplaty from public, anon, authenticated;

create or replace function public.po_p_skrot(h text) returns text language sql immutable set search_path = '' as $$
  select encode(extensions.digest(regexp_replace(lower(coalesce(h, '')), '[^a-z0-9]', '', 'g'), 'sha256'), 'hex') $$;
create or replace function public.po_p_haslo() returns text language sql volatile set search_path = '' as $$
  select regexp_replace(encode(extensions.gen_random_bytes(10), 'hex'), '(.{5})(?=.)', '\1-', 'g') $$;

create or replace function public.po_p_liczby(p bigint) returns json language sql stable security definer set search_path = '' as $$
  select json_build_object(
    'wejscia', coalesce((select sum(n) from public.po_partner_wej where partner = p), 0),
    'zakupy', (select count(*) from public.po_polecenia where partner = p and not zwrot),
    'zarobione', coalesce((select sum(prowizja) from public.po_polecenia where partner = p and not zwrot), 0),
    'wyplacone', coalesce((select sum(kwota) from public.po_wyplaty where partner = p), 0)) $$;

create or replace function public.po_polec(k text) returns boolean language plpgsql security definer set search_path = '' as $$
declare i bigint; d date := (now() at time zone 'Europe/Warsaw')::date;
begin
  select id into i from public.po_partnerzy where kod = lower(k) and aktywny; if i is null then return false; end if;
  insert into public.po_partner_wej values (i, d, 1) on conflict (partner, dz) do update set n = public.po_partner_wej.n + 1;
  return true;
end $$;

create or replace function public.po_partner(k text, h text) returns json language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy;
begin
  select * into p from public.po_partnerzy where kod = lower(trim(k)) and aktywny and skrot = public.po_p_skrot(h);
  if not found then return null; end if;
  update public.po_partnerzy set byl = now() where id = p.id;
  return json_build_object('nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'liczby', public.po_p_liczby(p.id),
    'dni', (select json_agg(json_build_object('dz', g::date, 'n', coalesce((select n from public.po_partner_wej w where w.partner = p.id and w.dz = g::date), 0)) order by g) from generate_series((now() at time zone 'Europe/Warsaw')::date - 13, (now() at time zone 'Europe/Warsaw')::date, interval '1 day') g),
    'zakupy', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 100) x),
    'wyplaty', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota from public.po_wyplaty where partner = p.id order by kiedy desc limit 50) x));
end $$;

create or replace function public.po_polecenie(z text, k text) returns boolean language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy; o public.po_zamowienia;
begin
  select * into p from public.po_partnerzy where kod = lower(k) and aktywny; if not found then return false; end if;
  select * into o from public.po_zamowienia where id = z; if not found then return false; end if;
  insert into public.po_polecenia (zam, partner, kiedy, kwota, prowizja) values (o.id, p.id, o.kiedy, o.kwota, round(o.kwota * p.procent / 100, 2))
  on conflict (zam) do update set kwota = excluded.kwota, prowizja = round(excluded.kwota * (select procent from public.po_partnerzy where id = public.po_polecenia.partner) / 100, 2);
  return true;
end $$;

create or replace function public.po_pw_lista() returns json language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  return (select coalesce(json_agg(json_build_object('id', p.id, 'nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'aktywny', p.aktywny, 'byl', p.byl, 'liczby', public.po_p_liczby(p.id),
    'zakupy', (select coalesce(json_agg(x), '[]') from (select zam, kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 20) x)) order by p.id desc), '[]') from public.po_partnerzy p);
end $$;
create or replace function public.po_pw_nowy(n text, k text) returns json language plpgsql security definer set search_path = '' as $$
declare h text := public.po_p_haslo(); i bigint;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  k := lower(trim(k)); n := trim(n);
  if k is null or n is null or k !~ '^[a-z0-9-]{2,30}$' or length(n) not between 1 and 60 then raise exception 'zla nazwa'; end if;
  if exists (select 1 from public.po_partnerzy where kod = k) then raise exception 'zajete'; end if;
  insert into public.po_partnerzy (nazwa, kod, skrot) values (n, k, public.po_p_skrot(h)) returning id into i;
  return json_build_object('id', i, 'kod', k, 'haslo', h);
end $$;
create or replace function public.po_pw_haslo(i bigint) returns json language plpgsql security definer set search_path = '' as $$
declare h text := public.po_p_haslo(); k text;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_partnerzy set skrot = public.po_p_skrot(h) where id = i returning kod into k;
  if k is null then raise exception 'nie ma'; end if; return json_build_object('id', i, 'kod', k, 'haslo', h);
end $$;
create or replace function public.po_pw_stan(i bigint, a boolean) returns void language plpgsql security definer set search_path = '' as $$
begin if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if; update public.po_partnerzy set aktywny = a where id = i; end $$;
create or replace function public.po_pw_wyplata(i bigint, ile numeric) returns void language plpgsql security definer set search_path = '' as $$
declare s numeric;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  perform 1 from public.po_partnerzy where id = i for update;
  s := ((public.po_p_liczby(i))->>'zarobione')::numeric - ((public.po_p_liczby(i))->>'wyplacone')::numeric;
  if s <= 0 or s is distinct from ile then raise exception 'saldo sie zmienilo'; end if;
  insert into public.po_wyplaty (partner, kwota) values (i, s);
end $$;
create or replace function public.po_pw_zwrot(z text, t boolean) returns void language plpgsql security definer set search_path = '' as $$
begin if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if; update public.po_polecenia set zwrot = t where zam = z; end $$;

revoke all on function public.po_p_skrot(text), public.po_p_haslo(), public.po_p_liczby(bigint), public.po_polec(text), public.po_partner(text, text), public.po_polecenie(text, text), public.po_pw_lista(), public.po_pw_nowy(text, text), public.po_pw_haslo(bigint), public.po_pw_stan(bigint, boolean), public.po_pw_wyplata(bigint, numeric), public.po_pw_zwrot(text, boolean) from public, anon, authenticated;
grant execute on function public.po_polec(text), public.po_partner(text, text) to anon, authenticated;
grant execute on function public.po_pw_lista(), public.po_pw_nowy(text, text), public.po_pw_haslo(bigint), public.po_pw_stan(bigint, boolean), public.po_pw_wyplata(bigint, numeric), public.po_pw_zwrot(text, boolean) to authenticated;
grant execute on function public.po_polecenie(text, text) to service_role;

-- ==== program_partnerski_wnioski ====
-- Wypłaty tylko na wniosek partnera (od 50 zł, BLIK na telefon). Kwota wniosku od razu schodzi z salda; odrzucony wniosek ją zwraca.
drop function if exists public.po_pw_wyplata(bigint, numeric);
drop table if exists public.po_wyplaty; -- pusta, założona dziś
create table public.po_wnioski (id bigint generated always as identity primary key, partner bigint not null references public.po_partnerzy(id), kwota numeric not null check (kwota >= 50),
  telefon text, stan text not null default 'czeka' check (stan in ('czeka', 'wyplacony', 'odrzucony')), kiedy timestamptz not null default now(), zalatwiony timestamptz);
create unique index po_wnioski_jeden on public.po_wnioski(partner) where stan = 'czeka'; -- naraz najwyżej jeden otwarty wniosek
create index po_wnioski_partner on public.po_wnioski(partner);
alter table public.po_wnioski enable row level security;
revoke all on public.po_wnioski from public, anon, authenticated;

create or replace function public.po_p_liczby(p bigint) returns json language sql stable security definer set search_path = '' as $$
  with z as (select coalesce(sum(prowizja), 0) s, count(*) n from public.po_polecenia where partner = p and not zwrot),
       w as (select coalesce(sum(kwota) filter (where stan = 'czeka'), 0) c, coalesce(sum(kwota) filter (where stan = 'wyplacony'), 0) o from public.po_wnioski where partner = p)
  select json_build_object('wejscia', coalesce((select sum(n) from public.po_partner_wej where partner = p), 0), 'zakupy', z.n, 'zarobione', z.s, 'wyplacone', w.o, 'czeka', w.c, 'saldo', z.s - w.o - w.c) from z, w $$;

create or replace function public.po_partner(k text, h text) returns json language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy;
begin
  select * into p from public.po_partnerzy where kod = lower(trim(k)) and aktywny and skrot = public.po_p_skrot(h);
  if not found then return null; end if;
  update public.po_partnerzy set byl = now() where id = p.id;
  return json_build_object('nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'liczby', public.po_p_liczby(p.id),
    'dni', (select json_agg(json_build_object('dz', g::date, 'n', coalesce((select n from public.po_partner_wej w where w.partner = p.id and w.dz = g::date), 0)) order by g) from generate_series((now() at time zone 'Europe/Warsaw')::date - 13, (now() at time zone 'Europe/Warsaw')::date, interval '1 day') g),
    'zakupy', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 100) x),
    'wnioski', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, stan, zalatwiony from public.po_wnioski where partner = p.id order by kiedy desc limit 50) x));
end $$;

create or replace function public.po_wniosek(k text, h text, ile numeric, tel text) returns text language plpgsql security definer set search_path = '' as $$
declare i bigint; s numeric;
begin
  -- blokada wiersza: dwa kliknięcia naraz ustawiają się w kolejce, a drugie widzi już pomniejszone saldo
  select id into i from public.po_partnerzy where kod = lower(trim(k)) and aktywny and skrot = public.po_p_skrot(h) for update;
  if i is null then return 'dostep'; end if;
  tel := regexp_replace(regexp_replace(coalesce(tel, ''), '[^0-9]', '', 'g'), '^48(?=\d{9}$)', '');
  if tel !~ '^[4-8]\d{8}$' then return 'telefon'; end if;
  if exists (select 1 from public.po_wnioski where partner = i and stan = 'czeka') then return 'juz'; end if;
  s := ((public.po_p_liczby(i))->>'saldo')::numeric;
  if ile is null or ile < 50 or ile <> round(ile, 2) or ile > s then return 'kwota'; end if;
  insert into public.po_wnioski (partner, kwota, telefon) values (i, ile, tel);
  return 'ok';
end $$;

create or replace function public.po_pw_lista() returns json language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  return json_build_object(
    'wnioski', (select coalesce(json_agg(x), '[]') from (select w.id, p.nazwa, w.kwota, w.telefon, w.kiedy, ((public.po_p_liczby(p.id))->>'saldo')::numeric saldo from public.po_wnioski w join public.po_partnerzy p on p.id = w.partner where w.stan = 'czeka' order by w.kiedy) x),
    'partnerzy', (select coalesce(json_agg(json_build_object('id', p.id, 'nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'aktywny', p.aktywny, 'byl', p.byl, 'liczby', public.po_p_liczby(p.id),
      'zakupy', (select coalesce(json_agg(x), '[]') from (select zam, kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 20) x),
      'wyplaty', (select coalesce(json_agg(x), '[]') from (select kwota, stan, zalatwiony from public.po_wnioski where partner = p.id and stan <> 'czeka' order by zalatwiony desc limit 10) x)) order by p.id desc), '[]') from public.po_partnerzy p));
end $$;

-- numer telefonu znika od razu po załatwieniu wniosku
create or replace function public.po_pw_wniosek(i bigint, zap boolean) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_wnioski set stan = case when zap then 'wyplacony' else 'odrzucony' end, zalatwiony = now(), telefon = null where id = i and stan = 'czeka';
  return found;
end $$;

create or replace function public.po_powiadom_wniosek() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  perform net.http_post(url := 'https://lddcvprrytswwsboxtam.supabase.co/functions/v1/powiadom', body := jsonb_build_object('wniosek', new.id),
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-klucz', (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz')), timeout_milliseconds := 20000);
  return null;
exception when others then return null;
end $$;
create trigger po_powiadom_wniosek after insert on public.po_wnioski for each row execute function public.po_powiadom_wniosek();

revoke all on function public.po_p_liczby(bigint), public.po_wniosek(text, text, numeric, text), public.po_pw_wniosek(bigint, boolean), public.po_powiadom_wniosek() from public, anon, authenticated;
grant execute on function public.po_wniosek(text, text, numeric, text) to anon, authenticated;
grant execute on function public.po_pw_wniosek(bigint, boolean) to authenticated;

-- ==== program_partnerski_wiadomosc ====
alter table public.po_wnioski add column if not exists uwagi text not null default '' check (length(uwagi) <= 300);
drop function if exists public.po_wniosek(text, text, numeric, text);
create or replace function public.po_wniosek(k text, h text, ile numeric, tel text, uw text default '') returns text language plpgsql security definer set search_path = '' as $$
declare i bigint; s numeric;
begin
  select id into i from public.po_partnerzy where kod = lower(trim(k)) and aktywny and skrot = public.po_p_skrot(h) for update;
  if i is null then return 'dostep'; end if;
  tel := regexp_replace(regexp_replace(coalesce(tel, ''), '[^0-9]', '', 'g'), '^48(?=\d{9}$)', '');
  if tel !~ '^[4-8]\d{8}$' then return 'telefon'; end if;
  if exists (select 1 from public.po_wnioski where partner = i and stan = 'czeka') then return 'juz'; end if;
  s := ((public.po_p_liczby(i))->>'saldo')::numeric;
  if ile is null or ile < 50 or ile <> round(ile, 2) or ile > s then return 'kwota'; end if;
  insert into public.po_wnioski (partner, kwota, telefon, uwagi) values (i, ile, tel, left(trim(coalesce(uw, '')), 300));
  return 'ok';
end $$;
create or replace function public.po_pw_lista() returns json language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  return json_build_object(
    'wnioski', (select coalesce(json_agg(x), '[]') from (select w.id, p.nazwa, w.kwota, w.telefon, w.uwagi, w.kiedy, ((public.po_p_liczby(p.id))->>'saldo')::numeric saldo from public.po_wnioski w join public.po_partnerzy p on p.id = w.partner where w.stan = 'czeka' order by w.kiedy) x),
    'partnerzy', (select coalesce(json_agg(json_build_object('id', p.id, 'nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'aktywny', p.aktywny, 'byl', p.byl, 'liczby', public.po_p_liczby(p.id),
      'zakupy', (select coalesce(json_agg(x), '[]') from (select zam, kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 20) x),
      'wyplaty', (select coalesce(json_agg(x), '[]') from (select kwota, stan, zalatwiony from public.po_wnioski where partner = p.id and stan <> 'czeka' order by zalatwiony desc limit 10) x)) order by p.id desc), '[]') from public.po_partnerzy p));
end $$;
revoke all on function public.po_wniosek(text, text, numeric, text, text) from public, anon, authenticated;
grant execute on function public.po_wniosek(text, text, numeric, text, text) to anon, authenticated;
