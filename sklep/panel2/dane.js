const S = { dni: +(pam('dni') || 30), widok: 'start', st: '', dane: null, leci: new Set() };
// ---- baza: własna, na Supabase. Klucz poniżej jest publiczny; dane otwiera dopiero logowanie właściciela ----
const KONF = 0;
const KONTO = 'protokolocaleni@gmail.com', LUZ = 'po_ses';
let ses = null; for (const m of ['localStorage', 'sessionStorage']) try { ses ??= JSON.parse(window[m].getItem(LUZ)); } catch { }
const trzymaj = (s, na) => { ses = s; try { const L = localStorage, T = sessionStorage, stale = na ?? !!L.getItem(LUZ); L.removeItem(LUZ); T.removeItem(LUZ); if (s) (stale ? L : T).setItem(LUZ, JSON.stringify(s)); } catch { } };
class Blad extends Error { constructor(t, kod) { super(t); this.kod = kod; } }
async function siec(sc, tresc, tok) {
  let r; try { r = await fetch(SB + sc, { method: 'POST', headers: { apikey: KEYA, 'Content-Type': 'application/json', ...(tok ? { Authorization: 'Bearer ' + tok } : {}) }, body: JSON.stringify(tresc) }); } catch { throw new Blad('Brak internetu albo baza nie odpowiada. Spróbuj za chwilę.', 0); }
  const d = await r.json().catch(() => null); if (!r.ok) throw new Blad(d?.message || d?.msg || d?.error_description || 'Baza odpowiedziała błędem ' + r.status + '.', r.status); return d;
}
const bilet = (d) => ({ a: d.access_token, r: d.refresh_token, k: Date.now() + ((d.expires_in || 3600) - 60) * 1000 });
let odn = null;
// druga karta mogła już odświeżyć logowanie: wtedy bierzemy jej nowszy bilet, zamiast wylogowywać
const zapisana = () => { for (const m of ['localStorage', 'sessionStorage']) try { const s = JSON.parse(window[m].getItem(LUZ)); if (s) return s; } catch { } };
const odnow = () => { const z = zapisana(); if (z && z.r !== ses.r && z.k > Date.now()) { ses = z; return Promise.resolve(); } return odnow2(); };
const odnow2 = () => odn ??= siec('/auth/v1/token?grant_type=refresh_token', { refresh_token: ses.r }).then(d => trzymaj(bilet(d))).catch(e => { const z = zapisana(); if (z && z.r !== ses.r) { ses = z; return; } if (e.kod === 400 || e.kod === 401 || e.kod === 403) { wyloguj(); mow('Sesja wygasła. Wpisz hasło jeszcze raz.'); } throw e; }).finally(() => odn = null);
async function zlecenie(sc, dane) {
  if (!ses) throw new Blad('Zaloguj się jeszcze raz.', 401); if (Date.now() > ses.k) await odnow();
  try { return await siec(sc, dane, ses.a); } catch (e) { if (e.kod !== 401) throw e; await odnow(); return siec(sc, dane, ses.a); }
}
const funkcja = (n, dane) => zlecenie('/rest/v1/rpc/' + n, dane);
function uloz(d, n) {
  if (!Array.isArray(d?.dni) || !Array.isArray(d.oferty)) throw new Blad('Baza zwróciła niepełne dane.');
  const all = d.dni.map(r => ({ dz: r.dz, w: +r.w, z: +r.z, p: +r.p }));
  return { cena: window.PO_CENA || 49.5, kl: d.kl, licz: +d.licz, teraz: all.slice(-n), przed: all.slice(0, -n), godz: d.godz, zr: d.zr, oferty: d.oferty.map(x => ({ ...x, data: x.utworzona })) };
}
const suma = (a, k) => a.reduce((s, x) => s + (x[k] || 0), 0);
