// Wysyła maile z kolejki po_maile. Woła to tylko baza (cron co 5 minut albo od razu po zapłacie), z kluczem z sejfu.
import nodemailer from 'npm:nodemailer@6.9.16';
const SKLEP = 'protokolocaleni@gmail.com', WWW = 'https://protokolocaleni.online', WAR = '68293664309639';
const U = Deno.env.get('SUPABASE_URL')!, KL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const rpc = (n: string, d: unknown) => fetch(`${U}/rest/v1/rpc/${n}`, { method: 'POST', headers: { apikey: KL, Authorization: 'Bearer ' + KL, 'Content-Type': 'application/json' }, body: JSON.stringify(d) });
const esc = (s: string) => s.replace(/[&<>"']/g, (z) => `&#${z.charCodeAt(0)};`);
// do koszyka (tam jest zgoda na treść cyfrową), zawsze 1 sztuka, z kodem już wpisanym
const kosz = `/cart/update?updates[${WAR}]=1`;
const kup = (kod?: string) => kod ? `${WWW}/discount/${encodeURIComponent(kod)}?redirect=${encodeURIComponent(kosz)}` : WWW + kosz.replace('[', '%5B').replace(']', '%5D');
const kiedy = (d: string) => new Date(d).toLocaleString('pl-PL', { timeZone: 'Europe/Warsaw', weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' });
type L = { temat: string; tyt: string; ak: string[]; duze?: string; guz: string; url: string; stopka: string; wypis?: string };
function list(typ: string, d: Record<string, any>): L | null {
  const wyp = d.wypis ? `${WWW}/pages/warsztat#wypisz=${d.wypis}` : undefined;
  if (typ === 'klucz') return { temat: 'Twój klucz do Warsztatu', tyt: 'Masz dostęp do Warsztatu', ak: ['Dziękujemy za zakup. Warsztat działa teraz w przeglądarce, na telefonie i na komputerze.', 'Załóż konto i wpisz ten klucz. Działa na jednym koncie, więc nie pokazuj go innym.'], duze: d.klucz, guz: 'Otwórz Warsztat', url: `${WWW}/pages/warsztat#klucz=${d.klucz}`, stopka: 'Masz też paczkę z plikami? Nic się z nią nie dzieje, nadal jest Twoja. Coś nie działa? Odpisz na tę wiadomość.' };
  if (typ === 'reset') return { temat: 'Kod do nowego hasła', tyt: 'Nowe hasło do Warsztatu', ak: ['Wpisz ten kod na stronie logowania. Działa 20 minut.'], duze: d.kod, guz: 'Otwórz Warsztat', url: `${WWW}/pages/warsztat#nowe`, stopka: 'To nie Ty? Nic nie rób, hasło się nie zmieni.' };
  if (typ === 'koszyk1') return d.kod ? { temat: 'Twoje 20% zniżki na Warsztat Filmów', tyt: 'Obiecaliśmy zniżkę. Oto ona.', ak: ['Hej! Zgodnie z prośbą ze strony przypominamy o Warsztacie Filmów.', `Ten kod obniża cenę o 20%. Działa raz na osobę, do: ${kiedy(d.do)}. Zniżka wpisze się sama po kliknięciu.`], duze: d.kod, guz: 'Dokończ zakup z −20%', url: kup(d.kod), stopka: 'Masz pytanie przed zakupem? Odpisz, czytamy każdą wiadomość.', wypis: wyp }
    : { temat: 'Warsztat Filmów czeka', tyt: 'Chcesz dokończyć zakup?', ak: ['Hej! Zgodnie z prośbą ze strony przypominamy o Warsztacie Filmów. Link poniżej prowadzi prosto do kasy.'], guz: 'Dokończ zakup', url: kup(), stopka: 'Masz pytanie przed zakupem? Odpisz, czytamy każdą wiadomość.', wypis: wyp };
  if (typ === 'koszyk2') return { temat: 'Twój kod −20% jeszcze działa', tyt: 'Przypominamy tylko raz', ak: [`Twój kod na Warsztat Filmów działa do: ${kiedy(d.do)}. Potem wygaśnie.`, 'Jeśli to nie dla Ciebie, nic nie rób. Więcej wiadomości o tym koszyku nie wyślemy.'], duze: d.kod, guz: 'Dokończ zakup z −20%', url: kup(d.kod), stopka: 'Coś Cię zatrzymało? Odpisz, pomożemy.', wypis: wyp };
  if (typ === 'oferta') return { temat: `Twoja cena ${d.cena} zł nadal działa`, tyt: `Zgodziliśmy się na ${d.cena} zł`, ak: [`Hej! W czacie na naszej stronie padła Twoja cena za Warsztat Filmów: ${d.cena} zł. Zgodziliśmy się i ta zgoda nadal jest ważna.`, 'Link poniżej ma już Twoją cenę. Kod zadziała raz.'], duze: `${d.cena} zł`, guz: `Kup za ${d.cena} zł`, url: kup(d.kod), stopka: 'To jedyne przypomnienie w tej sprawie. Nie chcesz od nas więcej wiadomości? Odpisz „rezygnuję”.' };
  return null;
}
const html = (l: L) => `<!doctype html><html lang="pl"><body style="margin:0;background:#efefed"><div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;padding:24px 14px;color:#121212"><div style="background:#121212;border-radius:22px 22px 0 0;padding:20px 24px;color:#f6f6f4;font-weight:800;font-size:16px">Protokół Ocaleni</div><div style="background:#fff;border-radius:0 0 22px 22px;padding:26px 24px 28px"><h1 style="font-size:26px;line-height:1.2;margin:0 0 14px">${esc(l.tyt)}</h1>${l.ak.map((a) => `<p style="font-size:16px;line-height:1.55;margin:0 0 14px">${esc(a)}</p>`).join('')}${l.duze ? `<div style="background:#efefed;border-radius:14px;padding:16px;text-align:center;font-size:24px;font-weight:800;letter-spacing:1px;margin:4px 0 18px">${esc(l.duze)}</div>` : ''}<a href="${esc(l.url)}" style="display:block;background:#c81c26;color:#fff;text-decoration:none;text-align:center;font-weight:800;font-size:17px;padding:16px;border-radius:99px">${esc(l.guz)}</a><p style="font-size:14px;line-height:1.5;color:#4f4f4c;margin:20px 0 0">${esc(l.stopka)}</p></div><p style="font-size:12.5px;line-height:1.5;color:#4f4f4c;text-align:center;margin:16px 0 0">Protokół Ocaleni · protokolocaleni.online${l.wypis ? `<br>Nie chcesz takich wiadomości? <a href="${esc(l.wypis)}" style="color:#4f4f4c">Wypisz się</a>` : ''}</p></div></body></html>`;
Deno.serve(async (req) => {
  if (req.method !== 'POST') return new Response('nie', { status: 405 });
  const k = req.headers.get('x-klucz') ?? '', r = await rpc('po_maile_wez', { k }), s = r.ok ? await r.json() : null;
  if (!s) return new Response('brak dostepu', { status: 401 });
  if (!s.maile.length) return new Response('0');
  const t = nodemailer.createTransport({ host: 'smtp.gmail.com', port: 465, secure: true, pool: true, maxConnections: 1, auth: { user: SKLEP, pass: s.haslo } }); let n = 0;
  for (const m of s.maile) {
    const l = list(m.typ, m.dane); let ok = false;
    try { if (!l) throw new Error('typ'); await t.sendMail({ from: { name: 'Protokół Ocaleni', address: SKLEP }, to: m.mail, subject: l.temat, text: [l.tyt, ...l.ak, l.duze ?? '', `${l.guz}: ${l.url}`, l.stopka, l.wypis ? 'Wypisz się: ' + l.wypis : ''].filter(Boolean).join('\n\n'), html: html(l), headers: l.wypis ? { 'List-Unsubscribe': `<mailto:${SKLEP}?subject=rezygnuje>, <${l.wypis}>` } : {} }); ok = true; n++; }
    catch (e: any) { console.error('poczta', m.typ, e?.code, e?.responseCode); }
    await rpc('po_maile_wynik', { k, i: m.id, ok });
  }
  t.close(); return new Response(String(n));
});
