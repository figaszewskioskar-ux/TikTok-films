// Powiadomienie właściciela o nowej propozycji ceny. Woła to tylko baza (wyzwalacz po dodaniu wiersza) z kluczem z sejfu.
// Wysyła wyłącznie na skrzynkę sklepu; adresu klienta w treści nie ma – jest w panelu.
import nodemailer from 'npm:nodemailer@6.9.16';
const SKLEP = 'protokolocaleni@gmail.com', PANEL = 'https://protokolocaleni.online/panel';
const U = Deno.env.get('SUPABASE_URL')!, KL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const baza = (sc: string, o: RequestInit = {}) => fetch(U + '/rest/v1/' + sc, { ...o, headers: { apikey: KL, Authorization: 'Bearer ' + KL, 'Content-Type': 'application/json', Prefer: 'return=representation' } });
const odp = (s: string, status = 200) => new Response(s, { status });
const esc = (s: string) => s.replace(/[&<>"']/g, (z) => `&#${z.charCodeAt(0)};`);
Deno.serve(async (req) => {
  if (req.method !== 'POST') return odp('nie', 405);
  const r = await baza('rpc/po_powiadom_dane', { method: 'POST', body: JSON.stringify({ k: req.headers.get('x-klucz') ?? '' }) });
  const s = r.ok ? await r.json() : null; if (!s) return odp('brak dostepu', 401);
  let id = 0; try { id = Number((await req.json()).id); } catch { /* */ } if (!Number.isInteger(id) || id < 1) return odp('zly format', 400);
  // rezerwacja: jedna propozycja = jedno powiadomienie
  const w = await (await baza(`po_oferty?id=eq.${id}&powiadomiona=is.null`, { method: 'PATCH', body: JSON.stringify({ powiadomiona: new Date().toISOString() }) })).json();
  if (!Array.isArray(w) || !w.length) return odp('juz');
  const o = w[0], czemu = String(o.czemu || '').replace(/\s+/g, ' ').trim();
  try {
    await nodemailer.createTransport({ host: 'smtp.gmail.com', port: 465, secure: true, auth: { user: SKLEP, pass: s.haslo } }).sendMail({
      from: { name: 'Panel: nowa propozycja', address: SKLEP }, to: SKLEP, subject: `💰 ${o.cena} zł – nowa propozycja ceny`,
      headers: { 'X-Priority': '1', Importance: 'high' },
      text: `${czemu ? '„' + czemu + '”' : 'Bez uzasadnienia.'}\n\nOdpowiedz w panelu: ${PANEL}`,
      html: `<div style="font-family:Arial,sans-serif;max-width:460px;margin:0 auto;padding:24px;background:#15121f;color:#fff;border-radius:16px"><div style="font-size:14px;color:#b9b4c8">Nowa propozycja za Warsztat Grozy</div><div style="font-size:46px;font-weight:800;color:#FFC53A;margin:6px 0 14px">${Number(o.cena)} zł</div><div style="font-size:17px;line-height:1.5;margin-bottom:22px">${czemu ? '„' + esc(czemu) + '”' : 'Bez uzasadnienia.'}</div><a href="${PANEL}" style="display:block;text-align:center;background:#FFC53A;color:#17131f;font-weight:800;font-size:18px;text-decoration:none;padding:15px;border-radius:999px">Zgódź się albo odmów</a></div>`,
    }); return odp('wyslane');
  } catch (e: any) { console.error('powiadom', e?.code, e?.responseCode); await baza(`po_oferty?id=eq.${id}`, { method: 'PATCH', body: JSON.stringify({ powiadomiona: null }) }); return odp('blad', 502); }
});
