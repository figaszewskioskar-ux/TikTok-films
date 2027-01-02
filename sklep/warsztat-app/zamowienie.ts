// Shopify zgłasza tu opłacone zamówienia. Zapisujemy tylko numer, datę i kwotę. Adres zawiera tajny klucz; tu jest jego skrót.
// Zakup z linku partnera ma w atrybutach koszyka „polecenie”: dopisujemy wtedy prowizję (po_polecenie). Błąd prowizji = 500, więc Shopify ponowi.
const SKROT = '145dbf7d8754b168d6a37c34d1b11ee6a7fbb0ab896945f2b65d855e16f09bda';
const skrot = async (t: string) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, '0')).join('');
Deno.serve(async (req) => {
  if (req.method !== 'POST' || (await skrot(new URL(req.url).searchParams.get('k') ?? '')) !== SKROT) return new Response('nie', { status: 403 });
  let z; try { z = await req.json(); } catch { return new Response('zly format', { status: 400 }); }
  const id = String(z?.id ?? ''); if (!/^\d+$/.test(id)) return new Response('brak id', { status: 200 });
  const kwota = Number(z.current_total_price ?? 0), dobre = !z.test && !z.cancelled_at && ['paid', 'partially_refunded'].includes(z.financial_status) && kwota > 0;
  const klucz = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, baza = Deno.env.get('SUPABASE_URL') + '/rest/v1/', adres = baza + 'po_zamowienia';
  const h = { apikey: klucz, Authorization: 'Bearer ' + klucz, 'Content-Type': 'application/json' };
  let r = dobre
    ? await fetch(adres + '?on_conflict=id', { method: 'POST', headers: { ...h, Prefer: 'resolution=merge-duplicates' }, body: JSON.stringify({ id, kiedy: z.created_at, kwota }) })
    : await fetch(adres + '?id=eq.' + id, { method: 'DELETE', headers: h });
  const kod = Array.isArray(z.note_attributes) ? z.note_attributes.find((a: { name?: string }) => a?.name === 'polecenie')?.value : null;
  if (r.ok && dobre && typeof kod === 'string' && /^[a-z0-9-]{2,30}$/i.test(kod)) r = await fetch(baza + 'rpc/po_polecenie', { method: 'POST', headers: h, body: JSON.stringify({ z: id, k: kod }) });
  // klucz do aplikacji „Warsztat”: także przy zamówieniu za 0 zł (kod testowy); zwrot całości albo anulowanie go wyłącza
  if (r.ok && !z.test && Array.isArray(z.line_items) && z.line_items.some((p: { product_id?: number }) => String(p?.product_id) === '16729788645767')) {
    const mail = String(z.email || z.contact_email || ''), wazne = !z.cancelled_at && ['paid', 'partially_refunded'].includes(z.financial_status);
    if (wazne && mail) r = await fetch(baza + 'rpc/ma_wydaj', { method: 'POST', headers: h, body: JSON.stringify({ z: id, m: mail }) });
    else if (z.cancelled_at || ['refunded', 'voided'].includes(z.financial_status)) r = await fetch(baza + 'rpc/ma_zabierz', { method: 'POST', headers: h, body: JSON.stringify({ z: id }) });
  }
  if (!r.ok) console.error('zapis', r.status, await r.text());
  return new Response(r.ok ? 'ok' : 'blad', { status: r.ok ? 200 : 500 });
});
