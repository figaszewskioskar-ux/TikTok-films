-- decyzja o propozycji ceny zapada w bazie. Sam próg jest tylko w prywatnej tabeli po_prog (nie wpisywać go do plików ani do skryptu strony).
create table if not exists public.po_prog (id boolean primary key default true check (id), prog integer not null);
alter table public.po_prog enable row level security;
revoke all on public.po_prog from public, anon, authenticated;

create or replace function public.po_sprawdz(c integer, s uuid default null) returns json language plpgsql security definer set search_path = '' as $$
declare k text;
begin
  if c is null or c > 49 or c < coalesce((select prog from public.po_prog), 50) then return json_build_object('t', false); end if;
  select kod into k from public.po_kody_stale where cena = c;
  if k is null then return json_build_object('t', false); end if;
  if s is not null and (select count(*) from public.po_oferty where st = 'auto' and utworzona > now() - interval '1 hour') < 100 then
    insert into public.po_oferty (cena, mail, st, znak) values (c, '', 'auto', s) on conflict (znak) do nothing;
  end if;
  return json_build_object('t', true, 'k', k);
end $$;
revoke all on function public.po_sprawdz(integer, uuid) from public;
grant execute on function public.po_sprawdz(integer, uuid) to anon, authenticated;
