-- „Odpowiedz ceną”: właściciel wpisuje w panelu własną kwotę i krótką wiadomość, klient widzi ją na stronie i w e-mailu.
-- Wgrane 1.01.2027 (migracja odpowiedz_cena). Kwota zawsze pochodzi od właściciela; w kodzie nie ma żadnej domyślnej ani minimalnej.
alter table public.po_oferty add column if not exists kontra int;
alter table public.po_oferty add column if not exists wiad text not null default '';
alter table public.po_oferty drop constraint if exists po_oferty_wiad_check;
alter table public.po_oferty add constraint po_oferty_wiad_check check (length(wiad) <= 300);
alter table public.po_oferty drop constraint if exists po_oferty_st_check;
alter table public.po_oferty add constraint po_oferty_st_check check (st in ('nowa','ok','zl','auto','bez','kontra'));
-- kody wielorazowe, które już są w sklepie (kody jednorazowe leżą w po_kody)
create table if not exists public.po_kody_stale (cena int primary key, kod text not null);
alter table public.po_kody_stale enable row level security;
revoke all on public.po_kody_stale from public, anon, authenticated;
insert into public.po_kody_stale (cena, kod) select 20 + n - 1, k from unnest(array['POLKUP','POKJDG','POJHMY','POHGXN','POGFFF','POFEPX','POUTCC','POTSLT','POSRWJ','PORPEB','POPNNS','PONMYH','POMLGA','POLKRR','POKJAH','POJHJZ','POHGTP','POGFCG','POFELY','POEDWN','POTSHU','POSRSK','PORPBC','POPNKT','PONMUJ','POMLDB','POLKMS','POKJXH','POJHFA','POHGPR']) with ordinality u(k, n) on conflict (cena) do nothing;

-- odpowiedź z ceną: tylko właściciel, tylko na propozycję z adresem, która nie ma jeszcze ceny
create or replace function public.po_kontra(i bigint, c int, w text default '') returns json language plpgsql security definer set search_path = '' as $$
declare o public.po_oferty; k text;
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  w := trim(coalesce(w, '')); if length(w) > 300 then raise exception 'za dluga wiadomosc'; end if;
  select * into o from public.po_oferty where id = i for update;
  if not found then raise exception 'nie ma tej propozycji'; end if;
  if o.st not in ('nowa', 'zl') then raise exception 'ta propozycja ma juz cene'; end if;
  if c is null or c <= o.cena then raise exception 'kwota musi byc wyzsza niz propozycja'; end if;
  select kod into k from public.po_kody where cena = c and oferta is null limit 1 for update skip locked;
  if k is not null then update public.po_kody set oferta = i where kod = k;
  else select kod into k from public.po_kody_stale where cena = c; end if;
  if k is null then raise exception 'brak kodu na % zl', c; end if;
  update public.po_oferty set st = 'kontra', kontra = c, wiad = w, kod = k, odp = now(), wyslane = null where id = i returning * into o;
  return json_build_object('id', o.id, 'st', o.st, 'kod', o.kod, 'kontra', o.kontra, 'wiad', o.wiad, 'wyslane', o.wyslane);
end $$;

-- po odpowiedzi z ceną zwykłe „Akceptuję / Nie akceptuję” już nie działa, żeby klient nie dostał dwóch sprzecznych odpowiedzi
create or replace function public.po_po_kontrze() returns trigger language plpgsql set search_path = '' as $$ begin if old.st = 'kontra' and new.st <> old.st then raise exception 'cena juz wyslana'; end if; return new; end $$;
drop trigger if exists po_po_kontrze on public.po_oferty;
create trigger po_po_kontrze before update on public.po_oferty for each row execute function public.po_po_kontrze();

-- klient pyta o swoją odpowiedź losowym znakiem, który ma tylko jego przeglądarka; adresu ani powodu nie oddajemy
create or replace function public.po_moja(s uuid) returns json language sql stable security definer set search_path = '' as $$
  select json_build_object('st', st, 'cena', case st when 'kontra' then kontra when 'ok' then cena end, 'wiad', case when st = 'kontra' then wiad else '' end, 'kod', case when st in ('ok', 'kontra') then kod end)
  from public.po_oferty where znak = s and st in ('nowa', 'ok', 'zl', 'kontra') $$;

-- formularz zapamiętuje znak klienta; reszta jak w kazda_cena.sql
create or replace function public.po_oferta(c int, m text, d text, s uuid default null) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  m := lower(trim(coalesce(m, ''))); d := left(trim(coalesce(d, '')), 300);
  if c is null or c not between 1 and 49 or length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return false; end if;
  if (select count(*) from public.po_oferty where st in ('nowa','ok','zl','kontra') and utworzona > now() - interval '1 hour') >= 150 then return false; end if;
  if s is not null then delete from public.po_oferty where znak = s and st = 'bez'; end if;
  if m <> 'protokolocaleni@gmail.com' and exists (select 1 from public.po_oferty where mail = m and (st = 'nowa' or utworzona > now() - interval '1 day')) then return true; end if;
  insert into public.po_oferty (cena, mail, czemu, znak) values (c, m, d, s) on conflict (znak) do nothing; return true;
end $$;

-- panel potrzebuje dwóch nowych pól; resztę po_panel zostawiamy bez zmian
create or replace function public.po_kontry() returns json language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.po_ja() then raise exception 'brak dostepu' using errcode = '42501'; end if;
  return (select coalesce(json_agg(json_build_object('id', id, 'kontra', kontra, 'wiad', wiad)), '[]') from public.po_oferty where st = 'kontra');
end $$;
revoke all on function public.po_kontra(bigint, int, text), public.po_moja(uuid), public.po_kontry(), public.po_po_kontrze(), public.po_oferta(int, text, text, uuid) from public, anon, authenticated;
grant execute on function public.po_moja(uuid), public.po_oferta(int, text, text, uuid) to anon, authenticated;
grant execute on function public.po_kontra(bigint, int, text), public.po_kontry() to authenticated;
