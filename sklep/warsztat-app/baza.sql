-- Aplikacja „Warsztat” (konta, klucze, postęp, treść) i kolejka maili (klucz, przypomnienie o koszyku, cena z czatu, nowe hasło)
-- STAN 2.01.2027: tabele, funkcje i zadania cron są wgrane. Zmienia i kasuje tylko wiersze nowych tabel (ma_*, po_koszyki, po_maile).
create extension if not exists pg_cron;
create table if not exists public.ma_klucze (id bigint generated always as identity primary key, klucz text not null unique, zam text unique, mail text not null default '', uid uuid unique references auth.users(id) on delete set null, aktywny boolean not null default true, utworzony timestamptz not null default now(), przypisany timestamptz);
create table if not exists public.ma_postep (uid uuid primary key references auth.users(id) on delete cascade, dane jsonb not null default '{}', zm timestamptz not null default now());
create table if not exists public.ma_proby (uid uuid not null references auth.users(id) on delete cascade, kiedy timestamptz not null default now());
create table if not exists public.ma_tresc (id int primary key default 1 check (id = 1), dane jsonb not null, zm timestamptz not null default now());
create table if not exists public.ma_reset (mail text primary key, skrot text not null, wygasa timestamptz not null, proby int not null default 0, kiedy timestamptz not null default now());
create table if not exists public.ma_wgranie (skrot text primary key, wygasa timestamptz not null);
create table if not exists public.po_koszyki (id bigint generated always as identity primary key, mail text not null unique check (length(mail) <= 200), zgoda text not null, wypis uuid not null unique default gen_random_uuid(), kod text, kod_do timestamptz, kupil timestamptz, wypisany timestamptz, utworzony timestamptz not null default now());
create table if not exists public.po_kody20 (od date primary key, kod text not null, kod_do timestamptz not null);
create table if not exists public.po_maile (id bigint generated always as identity primary key, typ text not null check (typ in ('klucz','koszyk1','koszyk2','oferta','reset')), mail text not null, dane jsonb not null default '{}', kiedy timestamptz not null default now(), wyslany timestamptz, wziety timestamptz, proby int not null default 0, stan text not null default 'czeka' check (stan in ('czeka','wyslany','pominiety','blad')));
create index if not exists po_maile_czeka on public.po_maile (kiedy) where stan = 'czeka';
create index if not exists ma_proby_uid on public.ma_proby (uid, kiedy);
do $$ declare t text; begin foreach t in array array['ma_klucze','ma_postep','ma_proby','ma_tresc','ma_reset','ma_wgranie','po_koszyki','po_kody20','po_maile'] loop execute format('alter table public.%I enable row level security', t); execute format('revoke all on public.%I from public, anon, authenticated', t); end loop; end $$;

-- ==== wysyłka: budzi funkcję „poczta”
create or replace function public.po_budz() returns void language plpgsql security definer set search_path = '' as $$
begin
  if exists (select 1 from public.po_maile where stan = 'czeka' and kiedy <= now()) then
    perform net.http_post(url := 'https://lddcvprrytswwsboxtam.supabase.co/functions/v1/poczta', body := '{}'::jsonb,
      headers := jsonb_build_object('Content-Type', 'application/json', 'x-klucz', (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz')), timeout_milliseconds := 30000);
  end if;
exception when others then null;
end $$;
-- paczka do wysłania; rezerwacja (wziety) sprawia, że dwa wywołania nie wyślą tego samego
create or replace function public.po_maile_wez(k text) returns json language plpgsql security definer set search_path = '' as $$
declare m public.po_maile; s public.po_koszyki; o jsonb := '[]'; c public.po_kody20;
begin
  if length(k) <> 64 or k is distinct from (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz') or public.po_poczta() is null then return null; end if;
  for m in select * from public.po_maile where stan = 'czeka' and kiedy <= now() and proby < 4 and (wziety is null or wziety < now() - interval '10 minutes') order by (typ in ('klucz','reset')) desc, kiedy limit 15 for update skip locked loop
    if m.typ in ('koszyk1','koszyk2') then
      select * into s from public.po_koszyki where mail = m.mail;
      if not found or s.kupil is not null or s.wypisany is not null or (m.typ = 'koszyk2' and s.kod is null) or exists (select 1 from public.ma_klucze where mail = m.mail and aktywny) then update public.po_maile set stan = 'pominiety' where id = m.id; continue; end if;
      if m.typ = 'koszyk1' and s.kod is null then
        select * into c from public.po_kody20 where od = (now() at time zone 'Europe/Warsaw')::date;
        update public.po_koszyki set kod = c.kod, kod_do = c.kod_do where id = s.id returning * into s;
      end if;
      if m.typ = 'koszyk2' and s.kod_do < now() + interval '2 hours' then update public.po_maile set stan = 'pominiety' where id = m.id; continue; end if;
      m.dane := jsonb_build_object('kod', s.kod, 'do', s.kod_do, 'wypis', s.wypis);
    end if;
    update public.po_maile set wziety = now(), proby = proby + 1 where id = m.id;
    o := o || jsonb_build_object('id', m.id, 'typ', m.typ, 'mail', m.mail, 'dane', m.dane);
  end loop;
  return json_build_object('haslo', public.po_poczta(), 'maile', o);
end $$;
create or replace function public.po_maile_wynik(k text, i bigint, ok boolean) returns void language sql security definer set search_path = '' as $$
  update public.po_maile set stan = case when ok then 'wyslany' when proby >= 4 then 'blad' else 'czeka' end, wyslany = case when ok then now() end, kiedy = case when ok then kiedy else now() + interval '15 minutes' end, dane = case when ok then '{}'::jsonb else dane end
  where id = i and length(k) = 64 and k = (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz') $$;

-- ==== pole „przypomnij mi” przy cenie i w koszyku
create or replace function public.po_przypomnij(m text, z boolean) returns text language plpgsql security definer set search_path = '' as $$
begin
  m := lower(trim(coalesce(m, '')));
  if z is not true then return 'zgoda'; end if;
  if length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return 'mail'; end if;
  if (select count(*) from public.po_koszyki where utworzony > now() - interval '1 hour') >= 60 then return 'stop'; end if;
  insert into public.po_koszyki (mail, zgoda) values (m, 'Zgadzam się, żeby Protokół Ocaleni wysłał mi na ten adres najwyżej dwie wiadomości o Warsztacie Filmów ze zniżką. Mogę zrezygnować w każdej chwili. (pole przy cenie)') on conflict (mail) do nothing;
  if found then insert into public.po_maile (typ, mail, kiedy) values ('koszyk1', m, now() + interval '1 hour'), ('koszyk2', m, now() + interval '25 hours'); end if;
  return 'ok';
end $$;
create or replace function public.po_wypisz(t uuid) returns boolean language plpgsql security definer set search_path = '' as $$
begin update public.po_koszyki set wypisany = coalesce(wypisany, now()) where wypis = t; return found; end $$;

-- ==== klucze
create or replace function public.ma_losuj() returns text language plpgsql volatile set search_path = '' as $$
declare a text := 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; b bytea; o text := 'WF'; i int := 0;
begin
  while i < 12 loop b := extensions.gen_random_bytes(1); if get_byte(b, 0) < 248 then if i % 4 = 0 then o := o || '-'; end if; o := o || substr(a, 1 + get_byte(b, 0) % 31, 1); i := i + 1; end if; end loop; return o;
end $$;
-- jeden klucz na zamówienie; ponowne zgłoszenie tego samego zamówienia nic nie robi
create or replace function public.ma_wydaj(z text, m text) returns boolean language plpgsql security definer set search_path = '' as $$
declare n text := public.ma_losuj();
begin
  m := lower(trim(coalesce(m, ''))); if z is null or m = '' then return false; end if;
  update public.po_koszyki set kupil = coalesce(kupil, now()) where mail = m;
  insert into public.ma_klucze (klucz, zam, mail) values (n, z, m) on conflict (zam) do nothing;
  if not found then update public.ma_klucze set aktywny = true where zam = z and not aktywny; return false; end if;
  insert into public.po_maile (typ, mail, dane) values ('klucz', m, jsonb_build_object('klucz', n)); perform public.po_budz(); return true;
end $$;
create or replace function public.ma_zabierz(z text) returns void language sql security definer set search_path = '' as $$ update public.ma_klucze set aktywny = false where zam = z $$;

create or replace function public.ma_ma() returns boolean language sql stable security definer set search_path = '' as $$ select exists (select 1 from public.ma_klucze where uid = auth.uid() and aktywny) $$;
create or replace function public.ma_stan() returns json language sql stable security definer set search_path = '' as $$
  select json_build_object('mail', (select email from auth.users where id = auth.uid()), 'licencja', public.ma_ma(), 'dane', case when public.ma_ma() then (select dane from public.ma_postep where uid = auth.uid()) end) where auth.uid() is not null $$;
create or replace function public.ma_klucz(k text) returns text language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); r public.ma_klucze;
begin
  if u is null then return 'dostep'; end if; if public.ma_ma() then return 'ok'; end if;
  perform pg_advisory_xact_lock(hashtext(u::text));
  if (select count(*) from public.ma_proby where uid = u and kiedy > now() - interval '1 hour') >= 10 then return 'stop'; end if;
  insert into public.ma_proby (uid) values (u);
  k := regexp_replace(upper(coalesce(k, '')), '[^A-Z0-9]', '', 'g'); if length(k) = 12 then k := 'WF' || k; end if;
  select * into r from public.ma_klucze where replace(klucz, '-', '') = k for update;
  if not found or not r.aktywny then return 'zly'; end if; if r.uid is not null then return 'zajety'; end if;
  update public.ma_klucze set uid = null where uid = u; update public.ma_klucze set uid = u, przypisany = now() where id = r.id;
  return 'ok';
end $$;
create or replace function public.ma_tresc_daj() returns jsonb language sql stable security definer set search_path = '' as $$ select dane from public.ma_tresc where public.ma_ma() $$;
create or replace function public.ma_zapisz(d jsonb) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if not public.ma_ma() or d is null or jsonb_typeof(d) <> 'object' or length(d::text) > 60000 then return false; end if;
  insert into public.ma_postep (uid, dane) values (auth.uid(), d) on conflict (uid) do update set dane = excluded.dane, zm = now(); return true;
end $$;

-- ==== konto (woła tylko funkcja „konto”)
create or replace function public.ma_limit() returns boolean language sql stable security definer set search_path = '' as $$ select (select count(*) from auth.users where created_at > now() - interval '1 hour') < 100 $$;
create or replace function public.ma_reset_nowy(m text) returns void language plpgsql security definer set search_path = '' as $$
declare c text := substr(public.ma_losuj(), 4, 9);
begin
  m := lower(trim(m));
  if not exists (select 1 from auth.users u where u.email = m and not exists (select 1 from public.po_wlasciciel w where w.uid = u.id)) then return; end if;
  if exists (select 1 from public.ma_reset where mail = m and kiedy > now() - interval '2 minutes') then return; end if;
  insert into public.ma_reset (mail, skrot, wygasa) values (m, encode(extensions.digest(c, 'sha256'), 'hex'), now() + interval '20 minutes') on conflict (mail) do update set skrot = excluded.skrot, wygasa = excluded.wygasa, proby = 0, kiedy = now();
  insert into public.po_maile (typ, mail, dane) values ('reset', m, jsonb_build_object('kod', c)); perform public.po_budz();
end $$;
create or replace function public.ma_reset_sprawdz(m text, c text) returns uuid language plpgsql security definer set search_path = '' as $$
declare r public.ma_reset; u uuid;
begin
  m := lower(trim(m)); c := regexp_replace(upper(coalesce(c, '')), '[^A-Z0-9]', '', 'g'); if length(c) <> 8 then return null; end if; c := substr(c, 1, 4) || '-' || substr(c, 5);
  select * into r from public.ma_reset where mail = m for update; if not found or r.wygasa < now() or r.proby >= 6 then return null; end if;
  if r.skrot <> encode(extensions.digest(c, 'sha256'), 'hex') then update public.ma_reset set proby = proby + 1 where mail = m; return null; end if;
  delete from public.ma_reset where mail = m; select id into u from auth.users where email = m; return u;
end $$;
-- wgranie treści: jednorazowy klucz, w bazie tylko jego skrót
create or replace function public.ma_wgraj(k text, d jsonb) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if length(coalesce(k, '')) < 40 or not exists (select 1 from public.ma_wgranie where skrot = encode(extensions.digest(k, 'sha256'), 'hex') and wygasa > now()) then return false; end if;
  insert into public.ma_tresc (id, dane) values (1, d) on conflict (id) do update set dane = excluded.dane, zm = now(); return true;
end $$;

do $$ declare f text; begin
  for f in select p.oid::regprocedure::text from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'public' and p.proname in ('po_budz','po_maile_wez','po_maile_wynik','po_przypomnij','po_wypisz','ma_losuj','ma_wydaj','ma_zabierz','ma_ma','ma_stan','ma_klucz','ma_tresc_daj','ma_zapisz','ma_limit','ma_reset_nowy','ma_reset_sprawdz','ma_wgraj') loop execute 'revoke all on function ' || f || ' from public, anon, authenticated'; end loop; end $$;
grant execute on function public.po_maile_wez(text), public.po_maile_wynik(text, bigint, boolean), public.ma_wydaj(text, text), public.ma_zabierz(text), public.ma_limit(), public.ma_reset_nowy(text), public.ma_reset_sprawdz(text, text) to service_role;
grant execute on function public.po_przypomnij(text, boolean), public.po_wypisz(uuid), public.ma_wgraj(text, jsonb) to anon, authenticated;
grant execute on function public.ma_stan(), public.ma_klucz(text), public.ma_tresc_daj(), public.ma_zapisz(jsonb) to authenticated;
select cron.schedule('po-maile', '*/5 * * * *', 'select public.po_budz()');
select cron.schedule('ma-sprzatanie', '17 3 * * *', $$delete from public.ma_proby where kiedy < now() - interval '2 days'; delete from public.ma_reset where wygasa < now(); delete from public.ma_wgranie where wygasa < now()$$);
-- pliki paczki: prywatny magazyn „warsztat”, czyta tylko konto z aktywnym kluczem (i właściciel)
-- insert into storage.buckets (id, name, public) values ('warsztat', 'warsztat', false) on conflict do nothing;
-- create policy warsztat_czyta on storage.objects for select to authenticated using (bucket_id = 'warsztat' and (public.ma_ma() or public.po_ja()));
