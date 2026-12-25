-- powiadomienia o nowych propozycjach (e-mail na skrzynkę sklepu)
create extension if not exists pg_net with schema extensions;
alter table public.po_oferty add column if not exists powiadomiona timestamptz;
update public.po_oferty set powiadomiona = utworzona where powiadomiona is null;
do $$ begin if not exists (select 1 from vault.secrets where name = 'powiadom_klucz') then perform vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'powiadom_klucz'); end if; end $$;
create or replace function public.po_powiadom_dane(k text) returns json language sql security definer set search_path = '' as
$$ select json_build_object('haslo', public.po_poczta()) where length(k) = 64 and k = (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz') and public.po_poczta() is not null $$;
create or replace function public.po_powiadom() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.po_oferty where powiadomiona > now() - interval '1 hour') < 30 then
    perform net.http_post(url := 'https://lddcvprrytswwsboxtam.supabase.co/functions/v1/powiadom', body := jsonb_build_object('id', new.id),
      headers := jsonb_build_object('Content-Type', 'application/json', 'x-klucz', (select decrypted_secret from vault.decrypted_secrets where name = 'powiadom_klucz')), timeout_milliseconds := 20000);
  end if;
  return null;
exception when others then return null; -- powiadomienie nigdy nie blokuje klienta
end $$;
revoke all on function public.po_powiadom_dane(text), public.po_powiadom() from public, anon, authenticated;
grant execute on function public.po_powiadom_dane(text) to service_role;
drop trigger if exists po_powiadom on public.po_oferty;
create trigger po_powiadom after insert on public.po_oferty for each row execute function public.po_powiadom();
