// Powiadomienie właściciela o nowej propozycji ceny. Woła to tylko baza (wyzwalacz po dodaniu wiersza) z kluczem z sejfu.
// Wysyła na skrzynkę sklepu; adresu klienta w treści nie ma – jest w panelu. Jedyny wyjątek: kod do nowego hasła idzie na e-mail partnera zapisany przy koncie.
import nodemailer from 'npm:nodemailer@6.9.16';
const SKLEP = 'protokolocaleni@gmail.com', PANEL = 'https://protokolocaleni.online/panel';
const U = Deno.env.get('SUPABASE_URL')!, KL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const baza = (sc: string, o: RequestInit = {}) => fetch(U + '/rest/v1/' + sc, { ...o, headers: { apikey: KL, Authorization: 'Bearer ' + KL, 'Content-Type': 'application/json', Prefer: 'return=representation' } });
const odp = (s: string, status = 200) => new Response(s, { status });
const esc = (s: string) => s.replace(/[&<>"']/g, (z) => `&#${z.charCodeAt(0)};`);
const wyslij = (haslo: string, od: string, temat: string, gora: string, duze: string, opis: string, guzik: string, adres: string, do_ = SKLEP) => nodemailer.createTransport({ host: 'smtp.gmail.com', port: 465, secure: true, auth: { user: SKLEP, pass: haslo } }).sendMail({
  from: { name: od, address: SKLEP }, to: do_, subject: temat, headers: do_ === SKLEP ? { 'X-Priority': '1', Importance: 'high' } : {}, text: `${duze}\n\n${opis}\n\n${guzik}: ${adres}`,
  html: `<div style="font-family:Arial,sans-serif;max-width:460px;margin:0 auto;padding:24px;background:#15121f;color:#fff;border-radius:16px"><div style="font-size:14px;color:#b9b4c8">${gora}</div><div style="font-size:${duze.length > 9 ? 34 : 46}px;font-weight:800;color:#FFC53A;margin:6px 0 14px">${duze}</div><div style="font-size:17px;line-height:1.5;margin-bottom:22px">${esc(opis)}</div><a href="${adres}" style="display:block;text-align:center;background:#FFC53A;color:#17131f;font-weight:800;font-size:18px;text-decoration:none;padding:15px;border-radius:999px">${guzik}</a></div>` });
Deno.serve(async (req) => {
  if (req.method !== 'POST') return odp('nie', 405);
  const r = await baza('rpc/po_powiadom_dane', { method: 'POST', body: JSON.stringify({ k: req.headers.get('x-klucz') ?? '' }) });
  const s = r.ok ? await r.json() : null; if (!s) return odp('brak dostepu', 401);
  let id = 0, wn = false, kod = ''; try { const j = await req.json(); if (j.partner) { kod = String(j.kod ?? ''); j.id = j.partner; } wn = !!j.wniosek; id = Number(j.wniosek ?? j.id); } catch { /* */ } if (!Number.isInteger(id) || id < 1) return odp('zly format', 400);
  if (kod) { // kod do nowego hasła, tylko na adres zapisany przy koncie
    if (!/^[A-Z2-9]{5}-[A-Z2-9]{5}$/.test(kod)) return odp('zly format', 400);
    const x = (await (await baza(`po_partnerzy?id=eq.${id}&aktywny=is.true&select=mail,kod`)).json())?.[0]; if (!x?.mail) return odp('juz');
    try { await wyslij(s.haslo, 'Protokół Ocaleni', 'Kod do nowego hasła', 'Panel partnera', kod, `Wpisz ten kod w panelu, żeby ustawić nowe hasło. Działa 15 minut. Twój login: ${x.kod}. Jeśli to nie Ty, nic nie rób, hasło się nie zmieni.`, 'Otwórz panel', 'https://protokolocaleni.online/pages/partner', x.mail); return odp('wyslane'); }
    catch (e: any) { console.error('kod', e?.code, e?.responseCode); return odp('blad', 502); }
  }
  if (wn) { // wniosek partnera o wypłatę
    const x = (await (await baza(`po_wnioski?id=eq.${id}&stan=eq.czeka&select=kwota,po_partnerzy(nazwa)`)).json())?.[0]; if (!x) return odp('juz');
    const K = Number(x.kwota).toFixed(2).replace('.', ',') + ' zł', kto = String(x.po_partnerzy?.nazwa ?? 'Partner');
    try { await wyslij(s.haslo, 'Panel: wypłata dla partnera', `💸 ${K} – wniosek o wypłatę`, 'Wniosek o wypłatę', K, `${kto} prosi o BLIKA na telefon. Numer znajdziesz w panelu.`, 'Otwórz wnioski', PANEL + '#partnerzy'); return odp('wyslane'); }
    catch (e: any) { console.error('wniosek', e?.code, e?.responseCode); return odp('blad', 502); }
  }
  // rezerwacja: jedna propozycja = jedno powiadomienie
  const w = await (await baza(`po_oferty?id=eq.${id}&powiadomiona=is.null`, { method: 'PATCH', body: JSON.stringify({ powiadomiona: new Date().toISOString() }) })).json();
  if (!Array.isArray(w) || !w.length) return odp('juz');
  const o = w[0], czemu = String(o.czemu || '').replace(/\s+/g, ' ').trim(), C = Number(o.cena);
  const [temat, gora, opis, guzik] = o.st === 'auto' ? [`✅ ${C} zł – cena przyjęta od razu`, 'Ktoś dostał zgodę na cenę', 'Czat zgodził się sam i pokazał link do zapłaty. Nie musisz odpowiadać.', 'Zobacz w panelu']
    : o.st === 'bez' ? [`👀 ${C} zł – ktoś wpisał cenę`, 'Ktoś wpisał cenę w czacie', 'Nie zostawił jeszcze e-maila. Jeśli wyśle formularz, dostaniesz drugą wiadomość.', 'Zobacz w panelu']
    : [`💰 ${C} zł – nowa propozycja ceny`, 'Nowa propozycja za Warsztat Grozy', czemu ? '„' + czemu + '”' : 'Bez uzasadnienia.', 'Zgódź się albo odmów'];
  try {
    await wyslij(s.haslo, 'Panel: nowa propozycja', temat, gora, C + ' zł', opis, guzik, PANEL); return odp('wyslane');
  } catch (e: any) { console.error('powiadom', e?.code, e?.responseCode); await baza(`po_oferty?id=eq.${id}`, { method: 'PATCH', body: JSON.stringify({ powiadomiona: null }) }); return odp('blad', 502); }
});
