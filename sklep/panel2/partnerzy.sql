-- ==== program_partnerski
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

-- ==== program_partnerski_wnioski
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

-- ==== program_partnerski_wiadomosc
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

-- ==== program_partnerski_oplata
-- opłata za płatność w Shopify (BLIK: 1,3% + 1,20 zł, stan na 31.12.2026) schodzi z prowizji partnera
alter table public.po_polecenia add column if not exists oplata numeric not null default 0;
create or replace function public.po_polecenie(z text, k text) returns boolean language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy; o public.po_zamowienia; f numeric;
begin
  select * into p from public.po_partnerzy where kod = lower(k) and aktywny; if not found then return false; end if;
  select * into o from public.po_zamowienia where id = z; if not found then return false; end if;
  f := round(o.kwota * 0.013 + 1.20, 2);
  insert into public.po_polecenia (zam, partner, kiedy, kwota, oplata, prowizja) values (o.id, p.id, o.kiedy, o.kwota, f, greatest(0, round(o.kwota * p.procent / 100 - f, 2)))
  on conflict (zam) do update set kwota = excluded.kwota, oplata = excluded.oplata, prowizja = greatest(0, round(excluded.kwota * (select procent from public.po_partnerzy where id = public.po_polecenia.partner) / 100 - excluded.oplata, 2));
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
    'zakupy', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, oplata, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 100) x),
    'wnioski', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, stan, zalatwiony from public.po_wnioski where partner = p.id order by kiedy desc limit 50) x));
end $$;

-- ==== program_partnerski_procent
-- właściciel zmienia procent w dowolnej chwili; zakup pamięta procent z dnia sprzedaży
alter table public.po_polecenia add column if not exists procent int not null default 50;
create or replace function public.po_polecenie(z text, k text) returns boolean language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy; o public.po_zamowienia; f numeric;
begin
  select * into p from public.po_partnerzy where kod = lower(k) and aktywny; if not found then return false; end if;
  select * into o from public.po_zamowienia where id = z; if not found then return false; end if;
  f := round(o.kwota * 0.013 + 1.20, 2);
  insert into public.po_polecenia (zam, partner, kiedy, kwota, oplata, procent, prowizja) values (o.id, p.id, o.kiedy, o.kwota, f, p.procent, greatest(0, round(o.kwota * p.procent / 100 - f, 2)))
  on conflict (zam) do update set kwota = excluded.kwota, oplata = excluded.oplata, prowizja = greatest(0, round(excluded.kwota * public.po_polecenia.procent / 100 - excluded.oplata, 2));
  return true;
end $$;
create or replace function public.po_pw_procent(i bigint, n int) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  if n is null or n not between 1 and 90 then raise exception 'Procent musi być od 1 do 90.'; end if;
  update public.po_partnerzy set procent = n where id = i;
end $$;
revoke all on function public.po_pw_procent(bigint, int) from public, anon, authenticated;
grant execute on function public.po_pw_procent(bigint, int) to authenticated;

-- ==== program_partnerski_zaproszenia
-- Konto zakłada się tylko jednorazowym kodem od właściciela (ważny 10 minut). Logowanie: login albo e-mail + hasło (bcrypt), potem losowy bilet sesji.
drop function if exists public.po_pw_nowy(text, text);
drop function if exists public.po_partner(text, text);
drop function if exists public.po_wniosek(text, text, numeric, text, text);
drop function if exists public.po_p_haslo();
alter table public.po_partnerzy rename column skrot to haslo;
alter table public.po_partnerzy add column mail text not null default '', add column proby int not null default 0, add column blok timestamptz;
create unique index po_partnerzy_mail on public.po_partnerzy(mail) where mail <> '';
create table public.po_zaproszenia (id bigint generated always as identity primary key, skrot text not null unique, wygasa timestamptz not null, uzyte timestamptz);
create table public.po_p_sesje (skrot text primary key, partner bigint not null references public.po_partnerzy(id) on delete cascade, wygasa timestamptz not null);
create table public.po_p_reset (skrot text primary key, partner bigint not null references public.po_partnerzy(id) on delete cascade, wygasa timestamptz not null, kiedy timestamptz not null default now());
create index po_p_sesje_partner on public.po_p_sesje(partner);
create index po_p_reset_partner on public.po_p_reset(partner);
alter table public.po_zaproszenia enable row level security;
alter table public.po_p_sesje enable row level security;
alter table public.po_p_reset enable row level security;
revoke all on public.po_zaproszenia, public.po_p_sesje, public.po_p_reset from public, anon, authenticated;

-- 10 znaków z 32 = 50 bitów, bez mylących 0/O i 1/I
create or replace function public.po_p_kod() returns text language sql volatile set search_path = '' as $$
  with b as (select extensions.gen_random_bytes(10) x), s as (select string_agg(substr('ABCDEFGHJKLMNPQRSTUVWXYZ23456789', (get_byte(x, i) & 31) + 1, 1), '' order by i) k from b, generate_series(0, 9) i)
  select substr(k, 1, 5) || '-' || substr(k, 6) from s $$;
create or replace function public.po_p_sesja(p bigint) returns text language plpgsql volatile security definer set search_path = '' as $$
declare t text := encode(extensions.gen_random_bytes(32), 'hex');
begin
  delete from public.po_p_sesje where wygasa < now();
  insert into public.po_p_sesje values (public.po_p_skrot(t), p, now() + interval '90 days');
  update public.po_partnerzy set byl = now(), proby = 0, blok = null where id = p;
  return t;
end $$;
create or replace function public.po_p_kto(t text) returns bigint language sql stable security definer set search_path = '' as $$
  select p.id from public.po_p_sesje s join public.po_partnerzy p on p.id = s.partner where s.skrot = public.po_p_skrot(t) and s.wygasa > now() and p.aktywny $$;

create or replace function public.po_pw_zapros() returns json language plpgsql security definer set search_path = '' as $$
declare k text := public.po_p_kod(); w timestamptz := now() + interval '10 minutes';
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  delete from public.po_zaproszenia where wygasa < now() - interval '1 day';
  insert into public.po_zaproszenia (skrot, wygasa) values (public.po_p_skrot(k), w);
  return json_build_object('kod', k, 'wygasa', w);
end $$;

create or replace function public.po_rejestracja(z text, l text, h text, m text) returns json language plpgsql security definer set search_path = '' as $$
declare i bigint; zi bigint; c text;
begin
  l := lower(trim(coalesce(l, ''))); m := lower(trim(coalesce(m, ''))); h := coalesce(h, '');
  if not exists (select 1 from public.po_zaproszenia where skrot = public.po_p_skrot(z) and uzyte is null and wygasa > now()) then return json_build_object('blad', 'kod'); end if;
  if l !~ '^[a-z0-9-]{3,30}$' then return json_build_object('blad', 'login'); end if;
  if length(h) < 8 or octet_length(h) > 72 then return json_build_object('blad', 'haslo'); end if;
  if length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return json_build_object('blad', 'mail'); end if;
  begin
    update public.po_zaproszenia set uzyte = now() where skrot = public.po_p_skrot(z) and uzyte is null and wygasa > now() returning id into zi;
    if zi is null then return json_build_object('blad', 'kod'); end if;
    insert into public.po_partnerzy (nazwa, kod, haslo, mail) values (l, l, extensions.crypt(h, extensions.gen_salt('bf', 10)), m) returning id into i;
  exception when unique_violation then -- cofa też zużycie kodu
    get stacked diagnostics c = constraint_name;
    return json_build_object('blad', case when c = 'po_partnerzy_mail' then 'mailzajety' else 'zajety' end);
  end;
  return json_build_object('bilet', public.po_p_sesja(i));
end $$;

create or replace function public.po_logowanie(l text, h text) returns json language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy;
begin
  l := lower(trim(coalesce(l, '')));
  select * into p from public.po_partnerzy where aktywny and (kod = l or (mail = l and l <> '')) for update;
  if not found then perform extensions.crypt(left(coalesce(h, ''), 72), extensions.gen_salt('bf', 10)); return json_build_object('blad', 'zle'); end if;
  if p.blok > now() then return json_build_object('blad', 'stop'); end if;
  if octet_length(coalesce(h, '')) <= 72 and p.haslo = extensions.crypt(coalesce(h, ''), p.haslo) then return json_build_object('bilet', public.po_p_sesja(p.id)); end if;
  update public.po_partnerzy set proby = case when p.proby >= 9 then 0 else p.proby + 1 end, blok = case when p.proby >= 9 then now() + interval '10 minutes' end where id = p.id;
  return json_build_object('blad', 'zle');
end $$;
create or replace function public.po_p_wyloguj(t text) returns void language sql security definer set search_path = '' as $$ delete from public.po_p_sesje where skrot = public.po_p_skrot(t) $$;

create or replace function public.po_zapomnialem(l text) returns void language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy; k text;
begin
  l := lower(trim(coalesce(l, '')));
  select * into p from public.po_partnerzy where aktywny and mail <> '' and (kod = l or mail = l) for update; if not found then return; end if;
  delete from public.po_p_reset where kiedy < now() - interval '1 day';
  if (select count(*) from public.po_p_reset where partner = p.id and kiedy > now() - interval '1 hour') >= 3 then return; end if;
  k := public.po_p_kod(); insert into public.po_p_reset (skrot, partner, wygasa) values (public.po_p_skrot(k), p.id, now() + interval '15 minutes');
  perform net.http_post(url := 'https://lddcvprrytswwsboxtam.supabase.co/functions/v1/powiadom', body := jsonb_build_object('partner', p.id, 'kod', k),
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-klucz', (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz')), timeout_milliseconds := 20000);
end $$;
create or replace function public.po_nowe_haslo(z text, h text) returns json language plpgsql security definer set search_path = '' as $$
declare i bigint;
begin
  if length(coalesce(h, '')) < 8 or octet_length(h) > 72 then return json_build_object('blad', 'haslo'); end if;
  update public.po_p_reset set wygasa = now() where skrot = public.po_p_skrot(z) and wygasa > now() returning partner into i;
  if i is null then return json_build_object('blad', 'kod'); end if;
  update public.po_partnerzy set haslo = extensions.crypt(h, extensions.gen_salt('bf', 10)) where id = i and aktywny; if not found then return json_build_object('blad', 'kod'); end if;
  delete from public.po_p_sesje where partner = i; update public.po_p_reset set wygasa = now() where partner = i;
  return json_build_object('bilet', public.po_p_sesja(i));
end $$;
create or replace function public.po_pw_haslo(i bigint) returns json language plpgsql security definer set search_path = '' as $$
declare h text := public.po_p_kod(); k text;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_partnerzy set haslo = extensions.crypt(h, extensions.gen_salt('bf', 10)), proby = 0, blok = null where id = i returning kod into k;
  if k is null then raise exception 'nie ma'; end if; delete from public.po_p_sesje where partner = i; return json_build_object('id', i, 'kod', k, 'haslo', h);
end $$;

create or replace function public.po_partner(t text) returns json language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy;
begin
  select * into p from public.po_partnerzy where id = public.po_p_kto(t); if not found then return null; end if;
  update public.po_partnerzy set byl = now() where id = p.id;
  return json_build_object('nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'liczby', public.po_p_liczby(p.id),
    'dni', (select json_agg(json_build_object('dz', g::date, 'n', coalesce((select n from public.po_partner_wej w where w.partner = p.id and w.dz = g::date), 0)) order by g) from generate_series((now() at time zone 'Europe/Warsaw')::date - 13, (now() at time zone 'Europe/Warsaw')::date, interval '1 day') g),
    'zakupy', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, oplata, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 100) x),
    'wnioski', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, stan, zalatwiony from public.po_wnioski where partner = p.id order by kiedy desc limit 50) x));
end $$;
create or replace function public.po_wniosek(t text, ile numeric, tel text, uw text default '') returns text language plpgsql security definer set search_path = '' as $$
declare i bigint; s numeric;
begin
  select id into i from public.po_partnerzy where id = public.po_p_kto(t) for update; if i is null then return 'dostep'; end if;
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
    'partnerzy', (select coalesce(json_agg(json_build_object('id', p.id, 'nazwa', p.nazwa, 'kod', p.kod, 'mail', p.mail, 'procent', p.procent, 'aktywny', p.aktywny, 'byl', p.byl, 'liczby', public.po_p_liczby(p.id),
      'zakupy', (select coalesce(json_agg(x), '[]') from (select zam, kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 20) x),
      'wyplaty', (select coalesce(json_agg(x), '[]') from (select kwota, stan, zalatwiony from public.po_wnioski where partner = p.id and stan <> 'czeka' order by zalatwiony desc limit 10) x)) order by p.id desc), '[]') from public.po_partnerzy p));
end $$;

revoke all on function public.po_p_kod(), public.po_p_sesja(bigint), public.po_p_kto(text), public.po_pw_zapros(), public.po_rejestracja(text, text, text, text), public.po_logowanie(text, text), public.po_p_wyloguj(text), public.po_zapomnialem(text), public.po_nowe_haslo(text, text), public.po_partner(text), public.po_wniosek(text, numeric, text, text) from public, anon, authenticated;
grant execute on function public.po_rejestracja(text, text, text, text), public.po_logowanie(text, text), public.po_p_wyloguj(text), public.po_zapomnialem(text), public.po_nowe_haslo(text, text), public.po_partner(text), public.po_wniosek(text, numeric, text, text) to anon, authenticated;
grant execute on function public.po_pw_zapros() to authenticated;

-- ==== sprzedaz_lista_i_oczekujace
-- zamówienia czekające na pieniądze (np. PayPal) widać na liście, ale nie wchodzą do sumy sprzedaży
alter table public.po_zamowienia add column if not exists stan text not null default 'oplacone' check (stan in ('oplacone', 'czeka'));
create or replace function public.po_sprzedaz() returns json language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  return (select coalesce(json_agg(x), '[]') from (select z.id, z.kiedy, z.kwota, z.stan, p.nazwa partner, q.prowizja from public.po_zamowienia z left join public.po_polecenia q on q.zam = z.id and not q.zwrot left join public.po_partnerzy p on p.id = q.partner order by z.kiedy desc limit 100) x);
end $$;
revoke all on function public.po_sprzedaz() from public, anon, authenticated;
grant execute on function public.po_sprzedaz() to authenticated;
do $$ declare f text := pg_get_functiondef('public.po_panel(int)'::regprocedure); g text; begin
  g := replace(f, 'dz, kwota from public.po_zamowienia)', 'dz, kwota from public.po_zamowienia where stan = ''oplacone'')');
  if g = f then raise exception 'nie znaleziono miejsca'; end if; execute g; end $$;

-- ==== program_partnerski_regulamin_blokady
-- akceptacja regulaminu, blokada wypłat i zerowanie salda z powodem widocznym dla partnera
alter table public.po_partnerzy add column regulamin timestamptz, add column blokada text;
create table public.po_korekty (id bigint generated always as identity primary key, partner bigint not null references public.po_partnerzy(id) on delete cascade, kwota numeric(10,2) not null check (kwota > 0), powod text not null, kiedy timestamptz not null default now(), cofnieta timestamptz);
create index po_korekty_partner on public.po_korekty(partner);
alter table public.po_korekty enable row level security;
revoke all on public.po_korekty from public, anon, authenticated;

create or replace function public.po_p_liczby(p bigint) returns json language sql stable security definer set search_path = '' as $$
  with z as (select coalesce(sum(prowizja), 0) s, count(*) n from public.po_polecenia where partner = p and not zwrot),
       w as (select coalesce(sum(kwota) filter (where stan = 'czeka'), 0) c, coalesce(sum(kwota) filter (where stan = 'wyplacony'), 0) o from public.po_wnioski where partner = p),
       k as (select coalesce(sum(kwota), 0) k from public.po_korekty where partner = p and cofnieta is null)
  select json_build_object('wejscia', coalesce((select sum(n) from public.po_partner_wej where partner = p), 0), 'zakupy', z.n, 'zarobione', z.s, 'wyplacone', w.o, 'czeka', w.c, 'zdjete', k.k, 'saldo', z.s - w.o - w.c - k.k) from z, w, k $$;

create or replace function public.po_pw_blokada(i bigint, powod text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_partnerzy set blokada = nullif(left(trim(coalesce(powod, '')), 300), '') where id = i;
end $$;
-- zeruje saldo i odrzuca czekający wniosek; zwraca zdjętą kwotę
create or replace function public.po_pw_zeruj(i bigint, powod text) returns numeric language plpgsql security definer set search_path = '' as $$
declare s numeric; t text := left(trim(coalesce(powod, '')), 300);
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  if t = '' then raise exception 'Wpisz powód. Partner go zobaczy.'; end if;
  perform 1 from public.po_partnerzy where id = i for update; if not found then raise exception 'Nie ma takiego partnera.'; end if;
  update public.po_wnioski set stan = 'odrzucony', zalatwiony = now(), telefon = null where partner = i and stan = 'czeka';
  s := ((public.po_p_liczby(i))->>'saldo')::numeric; if s <= 0 then raise exception 'Saldo jest już puste.'; end if;
  insert into public.po_korekty (partner, kwota, powod) values (i, s, t); return s;
end $$;
create or replace function public.po_pw_cofnij(k bigint) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  update public.po_korekty set cofnieta = now() where id = k and cofnieta is null;
end $$;

drop function public.po_rejestracja(text, text, text, text);
create function public.po_rejestracja(z text, l text, h text, m text, r boolean) returns json language plpgsql security definer set search_path = '' as $$
declare i bigint; zi bigint; c text;
begin
  l := lower(trim(coalesce(l, ''))); m := lower(trim(coalesce(m, ''))); h := coalesce(h, '');
  if not exists (select 1 from public.po_zaproszenia where skrot = public.po_p_skrot(z) and uzyte is null and wygasa > now()) then return json_build_object('blad', 'kod'); end if;
  if l !~ '^[a-z0-9-]{3,30}$' then return json_build_object('blad', 'login'); end if;
  if length(h) < 8 or octet_length(h) > 72 then return json_build_object('blad', 'haslo'); end if;
  if length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return json_build_object('blad', 'mail'); end if;
  if r is not true then return json_build_object('blad', 'regulamin'); end if;
  begin
    update public.po_zaproszenia set uzyte = now() where skrot = public.po_p_skrot(z) and uzyte is null and wygasa > now() returning id into zi;
    if zi is null then return json_build_object('blad', 'kod'); end if;
    insert into public.po_partnerzy (nazwa, kod, haslo, mail, regulamin) values (l, l, extensions.crypt(h, extensions.gen_salt('bf', 10)), m, now()) returning id into i;
  exception when unique_violation then
    get stacked diagnostics c = constraint_name;
    return json_build_object('blad', case when c = 'po_partnerzy_mail' then 'mailzajety' else 'zajety' end);
  end;
  return json_build_object('bilet', public.po_p_sesja(i));
end $$;

create or replace function public.po_partner(t text) returns json language plpgsql security definer set search_path = '' as $$
declare p public.po_partnerzy;
begin
  select * into p from public.po_partnerzy where id = public.po_p_kto(t); if not found then return null; end if;
  update public.po_partnerzy set byl = now() where id = p.id;
  return json_build_object('nazwa', p.nazwa, 'kod', p.kod, 'procent', p.procent, 'blokada', p.blokada, 'regulamin', p.regulamin, 'liczby', public.po_p_liczby(p.id),
    'korekty', (select coalesce(json_agg(x), '[]') from (select kwota, powod, kiedy from public.po_korekty where partner = p.id and cofnieta is null order by kiedy desc limit 20) x),
    'dni', (select json_agg(json_build_object('dz', g::date, 'n', coalesce((select n from public.po_partner_wej w where w.partner = p.id and w.dz = g::date), 0)) order by g) from generate_series((now() at time zone 'Europe/Warsaw')::date - 13, (now() at time zone 'Europe/Warsaw')::date, interval '1 day') g),
    'zakupy', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, oplata, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 100) x),
    'wnioski', (select coalesce(json_agg(x), '[]') from (select kiedy, kwota, stan, zalatwiony from public.po_wnioski where partner = p.id order by kiedy desc limit 50) x));
end $$;
create or replace function public.po_wniosek(t text, ile numeric, tel text, uw text default '') returns text language plpgsql security definer set search_path = '' as $$
declare i bigint; s numeric; b text;
begin
  select id, blokada into i, b from public.po_partnerzy where id = public.po_p_kto(t) for update; if i is null then return 'dostep'; end if;
  if b is not null then return 'blokada'; end if;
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
    'wnioski', (select coalesce(json_agg(x), '[]') from (select w.id, p.nazwa, p.blokada, w.kwota, w.telefon, w.uwagi, w.kiedy, ((public.po_p_liczby(p.id))->>'saldo')::numeric saldo from public.po_wnioski w join public.po_partnerzy p on p.id = w.partner where w.stan = 'czeka' order by w.kiedy) x),
    'partnerzy', (select coalesce(json_agg(json_build_object('id', p.id, 'nazwa', p.nazwa, 'kod', p.kod, 'mail', p.mail, 'procent', p.procent, 'aktywny', p.aktywny, 'byl', p.byl, 'blokada', p.blokada, 'regulamin', p.regulamin, 'liczby', public.po_p_liczby(p.id),
      'korekty', (select coalesce(json_agg(x), '[]') from (select id, kwota, powod, kiedy from public.po_korekty where partner = p.id and cofnieta is null order by kiedy desc limit 20) x),
      'zakupy', (select coalesce(json_agg(x), '[]') from (select zam, kiedy, kwota, prowizja, zwrot from public.po_polecenia where partner = p.id order by kiedy desc limit 20) x),
      'wyplaty', (select coalesce(json_agg(x), '[]') from (select kwota, stan, zalatwiony from public.po_wnioski where partner = p.id and stan <> 'czeka' order by zalatwiony desc limit 10) x)) order by p.id desc), '[]') from public.po_partnerzy p));
end $$;
revoke all on function public.po_pw_blokada(bigint, text), public.po_pw_zeruj(bigint, text), public.po_pw_cofnij(bigint), public.po_rejestracja(text, text, text, text, boolean) from public, anon, authenticated;
grant execute on function public.po_pw_blokada(bigint, text), public.po_pw_zeruj(bigint, text), public.po_pw_cofnij(bigint) to authenticated;
grant execute on function public.po_rejestracja(text, text, text, text, boolean) to anon, authenticated;

-- ==== program_partnerski_statystyki
do $$ declare f text := pg_get_functiondef('public.po_partner(text)'::regprocedure); g text; begin
  g := replace(replace(replace(f, '- 13,', '- 29,'), 'limit 100', 'limit 1000'), '''blokada'', p.blokada,', '''mail'', p.mail, ''blokada'', p.blokada,');
  if position('- 29,' in g) = 0 or position('limit 1000' in g) = 0 or position('p.mail' in g) = 0 then raise exception 'nie znaleziono'; end if; execute g; end $$;

-- ==== program_partnerski_dluga_sesja
-- każde wejście do panelu przedłuża logowanie partnera o kolejny rok
do $$ declare f text := pg_get_functiondef('public.po_partner(text)'::regprocedure); g text; s text := pg_get_functiondef('public.po_p_sesja(bigint)'::regprocedure); begin
  g := replace(f, 'update public.po_partnerzy set byl = now() where id = p.id;', 'update public.po_partnerzy set byl = now() where id = p.id; update public.po_p_sesje set wygasa = now() + interval ''365 days'' where skrot = public.po_p_skrot(t);');
  if g = f or position('90 days' in s) = 0 then raise exception 'nie znaleziono'; end if; execute g; execute replace(s, '90 days', '365 days'); end $$;
