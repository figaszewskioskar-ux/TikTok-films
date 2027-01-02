-- każda cena wpisana w czacie trafia do panelu i na e-mail właściciela, także ta przyjęta od razu i ta bez podanego adresu
-- st: nowa/ok/zl = propozycja z formularza, auto = czat zgodził się sam, bez = ktoś wpisał cenę, ale nie zostawił e-maila
alter table public.po_oferty add column if not exists znak uuid unique;
alter table public.po_oferty drop constraint if exists po_oferty_st_check;
alter table public.po_oferty add constraint po_oferty_st_check check (st in ('nowa','ok','zl','auto','bez'));
-- tylko cena przyjęta od razu; przy niższej cenie e-mail jest wymagany, więc propozycję zapisuje wyłącznie formularz (po_oferta)
create or replace function public.po_cena(c int, s uuid, a boolean) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if a is not true or c is null or s is null or c > 49 or c < (select prog from public.po_prog) then return false; end if;
  if (select count(*) from public.po_oferty where st = 'auto' and utworzona > now() - interval '1 hour') >= 100 then return false; end if;
  insert into public.po_oferty (cena, mail, st, znak) values (c, '', 'auto', s) on conflict (znak) do nothing;
  return true;
end $$;
drop function if exists public.po_oferta(int, text, text);
create or replace function public.po_oferta(c int, m text, d text, s uuid default null) returns boolean language plpgsql security definer set search_path = '' as $$
begin
  m := lower(trim(coalesce(m, ''))); d := left(trim(coalesce(d, '')), 300);
  if c is null or c not between 1 and 49 or length(m) > 200 or m !~ '^[^\s@<>"'',;?&]+@[^\s@<>"'',;?&]+\.[a-z]{2,}$' then return false; end if;
  if (select count(*) from public.po_oferty where st in ('nowa','ok','zl') and utworzona > now() - interval '1 hour') >= 150 then return false; end if;
  -- pełna propozycja zastępuje wpis „bez e-maila” tej samej osoby
  if s is not null then delete from public.po_oferty where znak = s and st = 'bez'; end if;
  -- adres sklepu może próbować dowolnie często (testy właściciela)
  if m <> 'protokolocaleni@gmail.com' and exists (select 1 from public.po_oferty where mail = m and (st = 'nowa' or utworzona > now() - interval '1 day')) then return true; end if;
  insert into public.po_oferty (cena, mail, czemu) values (c, m, d); return true;
end $$;
create or replace function public.po_powiadom() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  -- osobne limity, żeby zalew samych cen nie zablokował powiadomień o pełnych propozycjach
  if (select count(*) from public.po_oferty where powiadomiona > now() - interval '1 hour' and (st in ('auto','bez')) = (new.st in ('auto','bez'))) < 30 then
    perform net.http_post(url := 'https://lddcvprrytswwsboxtam.supabase.co/functions/v1/powiadom', body := jsonb_build_object('id', new.id),
      headers := jsonb_build_object('Content-Type', 'application/json', 'x-klucz', (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz')), timeout_milliseconds := 20000);
  end if;
  return null;
exception when others then return null; -- powiadomienie nigdy nie blokuje klienta
end $$;
-- zgoda i odmowa dotyczą tylko propozycji z adresem
create or replace function public.po_tylko_z_adresem() returns trigger language plpgsql set search_path = '' as $$ begin if old.st in ('auto','bez') and new.st <> old.st then raise exception 'ta cena nie ma adresu'; end if; return new; end $$;
drop trigger if exists po_tylko_z_adresem on public.po_oferty;
create trigger po_tylko_z_adresem before update on public.po_oferty for each row execute function public.po_tylko_z_adresem();
revoke all on function public.po_cena(int, uuid, boolean), public.po_oferta(int, text, text, uuid), public.po_powiadom(), public.po_tylko_z_adresem() from public, anon, authenticated;
grant execute on function public.po_cena(int, uuid, boolean), public.po_oferta(int, text, text, uuid) to anon, authenticated;
