// Wysyła odpowiedź na propozycję ceny z Gmaila właściciela. Dostęp sprawdza po_ja() (tylko właściciel panelu).
// Adres odbiorcy bierzemy z bazy, nie z przeglądarki. Hasło aplikacji Gmail: sekret GMAIL_HASLO.
import nodemailer from 'npm:nodemailer@6.9.16';
const NADAWCA = 'protokolocaleni@gmail.com';
const CORS = { 'Access-Control-Allow-Origin': 'https://protokolocaleni.online', 'Access-Control-Allow-Headers': 'authorization, apikey, content-type', 'Access-Control-Allow-Methods': 'POST', Vary: 'Origin' };
const odp = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
const U = Deno.env.get('SUPABASE_URL')!, KL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const baza = (sc: string, o: RequestInit = {}) => fetch(U + '/rest/v1/' + sc, { ...o, headers: { apikey: KL, Authorization: 'Bearer ' + KL, 'Content-Type': 'application/json', Prefer: 'return=representation' } });
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return odp({ message: 'nie' }, 405);
  const kto = await fetch(U + '/rest/v1/rpc/po_ja', { method: 'POST', headers: { apikey: req.headers.get('apikey') ?? '', Authorization: req.headers.get('authorization') ?? '', 'Content-Type': 'application/json' }, body: '{}' });
  if (!kto.ok || (await kto.json()) !== true) return odp({ message: 'brak dostepu' }, 401);
  let d; try { d = await req.json(); } catch { return odp({ message: 'zly format' }, 400); }
  const id = Number(d.id); if (!Number.isInteger(id) || !d.temat || !d.tekst || !d.html || !['zgoda', 'odmowa'].includes(d.obraz)) return odp({ message: 'brak danych' }, 400);
  const haslo = (Deno.env.get('GMAIL_HASLO') ?? '').replace(/\s/g, ''); if (!haslo) return odp({ message: 'brak_hasla' }, 503);
  // hasło aplikacji Google to zawsze 16 małych liter; inne nie ma szans, więc nie próbujemy się nim logować
  if (!/^[a-z]{16}$/.test(haslo)) return odp({ message: 'zly_ksztalt' }, 503);
  const [o] = await (await baza(`po_oferty?id=eq.${id}&select=mail,st,wyslane`)).json();
  if (!o || o.st === 'nowa') return odp({ message: 'ta propozycja nie ma jeszcze odpowiedzi' }, 409);
  if (o.wyslane && !d.ponow) return odp({ wyslane: o.wyslane, juz: true });
  // rezerwacja: dwa urządzenia naraz nie wyślą tego samego e-maila
  const teraz = new Date().toISOString(), war = o.wyslane ? 'eq.' + encodeURIComponent(o.wyslane) : 'is.null';
  const rez = await (await baza(`po_oferty?id=eq.${id}&wyslane=${war}`, { method: 'PATCH', body: JSON.stringify({ wyslane: teraz }) })).json();
  if (!Array.isArray(rez) || !rez.length) return odp({ wyslane: teraz, juz: true });
  try {
    const ob = await fetch(`${U}/storage/v1/object/public/panel/mail-${d.obraz}.jpg`); if (!ob.ok) throw new Error('brak obrazka');
    const poczta = nodemailer.createTransport({ host: 'smtp.gmail.com', port: 465, secure: true, auth: { user: NADAWCA, pass: haslo } });
    await poczta.sendMail({ from: { name: 'Protokół Ocaleni', address: NADAWCA }, to: o.mail, subject: String(d.temat).slice(0, 150), text: String(d.tekst), html: String(d.html), attachments: [{ filename: 'protokol-ocaleni.jpg', content: new Uint8Array(await ob.arrayBuffer()), cid: 'baner', contentType: 'image/jpeg', contentDisposition: 'inline' }] });
    return odp({ wyslane: teraz });
  } catch (e) {
    console.error('mail', e?.code, e?.responseCode);
    await baza(`po_oferty?id=eq.${id}`, { method: 'PATCH', body: JSON.stringify({ wyslane: o.wyslane }) });
    return odp({ message: e?.code === 'EAUTH' ? 'zle_haslo' : 'blad wysylki ' + (e?.code ?? '') }, 502);
  }
});
