{
const $ = i => document.getElementById(i), Q = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const lz = (n, d = 0) => (+n || 0).toLocaleString('pl-PL', { maximumFractionDigits: d, minimumFractionDigits: d });
const zl = n => lz(n, n % 1 ? 2 : 0) + '\u00a0zł';
const pam = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };
const IK = { klodka: '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>', pulpit: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>', czat: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 8h8M8 12h5"/>', wykres: '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M8 17v-4M13 17V6M18 17v-7"/>', mail: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6.500L2 7"/>', odswiez: '<path d="M20 11a8 8 0 1 0-2 6"/><path d="M20 5v6h-6"/>', ksiezyc: '<path d="M20 14A8 8 0 1 1 10 4a6.500 6.500 0 0 0 10 10z"/>', slonce: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500L19 19M19 5l-1.500 1.500M6.500 17.500L5 19"/>', zegar: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', klik: '<path d="m9 9 5 12 1.800-5.200L21 14z"/><path d="M7.200 2.200 8 5.100M5.100 8l-2.900-.8M14 4.100 12 6M6 12l-1.900 2"/>', swiat: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/>', moneta: '<circle cx="8" cy="8" r="6"/><path d="M18.100 10.400A6 6 0 1 1 10.300 18M7 6h1v4"/>', koszyk: '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2 2h2l2.700 12.400a2 2 0 0 0 2 1.600h9.700a2 2 0 0 0 2-1.600L22 7H5.100"/>', ludzie: '<circle cx="9" cy="7" r="4"/><path d="M2 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2M16 3.100a4 4 0 0 1 0 7.800M22 21v-2a4 4 0 0 0-3-3.900"/>', portfel: '<path d="M19 7V5a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v3"/><path d="M3 6v12a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-3"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>', film: '<circle cx="12" cy="12" r="9"/><path d="m10 8 6 4-6 4z"/>', teczka: '<path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2z"/>', obraz: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.100-3.100a2 2 0 0 0-2.800 0L6 21"/>', oko: '<path d="M2 12s3.600-7 10-7 10 7 10 7-3.600 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', tak: '<path d="M20 6 9 17l-5-5"/>', nie: '<path d="M18 6 6 18M6 6l12 12"/>', gora: '<path d="m5 12 7-7 7 7M12 19V5"/>', dalej: '<path d="M5 12h14M12 5l7 7-7 7"/>' };
const ik = n => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${IK[n]}</svg>`;
document.querySelectorAll('[data-i]').forEach(e => { e.setAttribute('viewBox', '0 0 24 24'); e.classList.add('i'); e.setAttribute('aria-hidden', 'true'); e.innerHTML = IK[e.dataset.i]; });
const S = { dni: +(pam('dni') || 30), widok: 'start', st: 'nowa', dane: null, leci: new Set() };
// ---- baza: własna, na Supabase. Klucz poniżej jest publiczny; dane otwiera dopiero logowanie właściciela ----
const SB = 'https://achwivjhnnisybvcoplj.supabase.co', KEYA = 'sb_publishable_xpegsASn8jlPIHj5uPR22A_1-e2ABzf';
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
const odnow = () => odn ??= siec('/auth/v1/token?grant_type=refresh_token', { refresh_token: ses.r }).then(d => trzymaj(bilet(d))).catch(e => { if (e.kod === 400 || e.kod === 401 || e.kod === 403) { wyloguj(); mow('Sesja wygasła. Wpisz hasło jeszcze raz.'); } throw e; }).finally(() => odn = null);
async function funkcja(n, dane) {
  if (!ses) throw new Blad('Zaloguj się jeszcze raz.', 401); if (Date.now() > ses.k) await odnow();
  try { return await siec('/rest/v1/rpc/' + n, dane, ses.a); } catch (e) { if (e.kod !== 401) throw e; await odnow(); return siec('/rest/v1/rpc/' + n, dane, ses.a); }
}
function uloz(d, n) {
  if (!Array.isArray(d?.dni) || !Array.isArray(d.oferty)) throw new Blad('Baza zwróciła niepełne dane.');
  const all = d.dni.map(r => ({ dz: r.dz, w: +r.w }));
  return { cena: window.PO_CENA || 49.5, kl: d.kl, teraz: all.slice(-n), przed: all.slice(0, -n), godz: d.godz, zr: d.zr, oferty: d.oferty.map(x => ({ ...x, data: x.utworzona })) };
}
const suma = (a, k) => a.reduce((s, x) => s + (x[k] || 0), 0);

// ---- rysowanie ----
const dzien = s => new Date(s.slice(0, 10) + 'T12:00').toLocaleDateString('pl-PL', { day: 'numeric', month: 'short' });
const slupki = a => { const n = Math.min(7, a.length), kr = a.length / n, g = Array.from({ length: n }, (_, i) => suma2(a.slice(Math.floor(i * kr), Math.floor((i + 1) * kr)))), m = Math.max(1, ...g); return `<div class="mi" aria-hidden="true">${g.map(v => `<i style="--v:${Math.max(6, v / m * 100)}%"></i>`).join('')}</div>`; };
const suma2 = a => a.reduce((s, x) => s + x, 0);
const kolko = p => `<div class="mi kr2" aria-hidden="true"><svg class="ri" viewBox="0 0 44 44"><circle cx="22" cy="22" r="17" fill="none" stroke="var(--tw)" stroke-width="5"/><circle cx="22" cy="22" r="17" fill="none" stroke="var(--ti)" stroke-width="5" stroke-linecap="round" pathLength="100" stroke-dasharray="${p ? Math.max(1, p) : 0} 100" transform="rotate(-90 22 22)"${p ? '' : ' opacity="0"'}/><text x="22" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ti)">${lz(p)}%</text></svg></div>`;
const linia = a => { const n = Math.min(12, a.length), kr = a.length / n, g = Array.from({ length: n }, (_, i) => suma2(a.slice(Math.floor(i * kr), Math.floor((i + 1) * kr)))), m = Math.max(1, ...g), P = g.map((v, i) => [3 + i * 80 / Math.max(1, n - 1), 40 - v / m * 32]), d = P.map(([x, y], i) => (i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1)).join(''), [x, y] = P[P.length - 1] || [3, 40]; return `<div class="mi" aria-hidden="true"><svg viewBox="0 0 88 46"><path d="${d}L83 46L3 46Z" fill="var(--tw)"/><path d="${d}" fill="none" stroke="var(--ti)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="3.400" fill="var(--ti)"/></svg></div>`; };
function delta(a, b) { if (!b) return ''; const p = Math.round((a - b) / b * 100); return `<span class="de${p < 0 ? ' m' : ''}">${ik('gora')}${Math.abs(p)}%</span>`; }
function rysuj() {
  const D = S.dane; if (!D) return; const t = D.teraz, p = D.przed;
  const o = suma(t, 'w'), kupno = suma(t, 'z'), kasa = suma(t, 'k'), kup = D.kl.kup || 0, czat = D.kl.czat || 0, proc = n => o ? Math.min(100, n / o * 100) : 0;
  const ceny = Object.entries(D.kl).filter(([a]) => /^cena-\d+$/.test(a)), podane = ceny.reduce((s, c) => s + c[1], 0), licz = Object.keys(D.kl).length;
  $('dzis').textContent = lz(t[t.length - 1]?.w || 0) + ' dziś';
  $('kpi').innerHTML = [['ludzie', 'Wejścia', lz(o), delta(o, suma(p, 'w')) || 'na stronę', slupki(t.map(x => x.w)), 'ruch', 'Zobacz ruch'], ['koszyk', 'Kliknęli Kup', lz(kup), 'osób', kolko(proc(kup)), 'ruch', 'Co klikają'], ['czat', 'Otworzyli czat', lz(czat), 'osób', kolko(proc(czat)), 'oferty', 'Propozycje cen'], ['moneta', 'Podali cenę', lz(podane), 'osób', kolko(proc(podane)), 'oferty', 'Zobacz ceny']].map(([i, a, b, c, d, w, l]) => `<article class="t"><h2>${ik(i)}${a}</h2><div class="sr"><div><b>${b}</b><p>${c}</p></div>${d}</div>${w ? `<button type="button" data-w="${w}">${l}${ik('dalej')}</button>` : `<a href="https://admin.shopify.com/store/10bmih-m0/orders" target="_blank" rel="noopener">${l}${ik('dalej')}</a>`}</article>`).join('');
  // zegar: ile osób idzie do głównego celu
  const cp = proc(kup), kat = x => Math.PI * (1 - x / 100), pt = (x, r) => [120 + r * Math.cos(kat(x)), 125 - r * Math.sin(kat(x))], [kx, ky] = pt(cp, 90); $('cel').setAttribute('aria-label', `${lz(cp)}% wejść kończy się kliknięciem Kup`);
  $('cel').innerHTML = Array.from({ length: 31 }, (_, i) => { const x = i / 30 * 100, [a, b] = pt(x, 104), [c, d] = pt(x, i % 5 ? 109 : 113); return `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity="${x <= cp ? .9 : .2}"/>`; }).join('') + `<path d="M30 125A90 90 0 0 1 210 125" fill="none" stroke="var(--well)" stroke-width="16" stroke-linecap="round"/><path d="M30 125A90 90 0 0 1 210 125" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" pathLength="100" stroke-dasharray="${cp} 200"${cp ? '' : ' opacity="0"'}/><circle cx="${kx}" cy="${ky}" r="10" fill="var(--oc)" stroke="#fff" stroke-width="3"/><circle cx="${kx}" cy="${ky}" r="4" fill="#fff"/>`;
  $('celp').textContent = lz(cp) + '%'; $('celn').textContent = !licz ? 'Czekamy na pierwsze kliknięcia' : cp >= 10 ? 'Dobry wynik' : cp >= 4 ? 'Jest nieźle, można więcej' : 'Mało osób klika Kup';
  $('celo').textContent = !licz ? 'Liczniki ruszają razem z nową stroną.' : `Na 100 wchodzących ${lz(cp)} klika „Kup”, a ${lz(proc(czat))} otwiera czat z ceną.`;
  $('cele').innerHTML = [['Wejścia', o], ['Widzieli cenę', D.kl['widzi-cene'] || 0], ['Kup', kup]].map(([a, v]) => `<div><b>${lz(v)}</b>${a}</div>`).join('');
  $('kli').innerHTML = [['oko', 'Doszli do ceny', D.kl['widzi-cene']], ['koszyk', 'Kliknęli Kup', kup], ['czat', 'Otworzyli czat z ceną', czat], ['moneta', 'Podali swoją cenę', podane], ['film', 'Obejrzeli film', D.kl.film], ['teczka', 'Otworzyli teczkę', D.kl.teczka], ['obraz', 'Odwrócili obraz w galerii', D.kl.galeria]].map(([i, n, v = 0]) => `<li><i class="wel">${ik(i)}</i>${n}<b>${lz(v)}<small>${lz(proc(v))}%</small></b><span class="pa"><u style="--v:${proc(v)}%"${v ? '' : ' hidden'}></u></span></li>`).join('');
  const m = Math.max(1, ...t.map(x => x.w)), im = t.findIndex(x => x.w === m);
  $('slo').textContent = im >= 0 ? `najwięcej: ${lz(m)}, ${dzien(t[im].dz)}` : '';
  $('sl').innerHTML = t.map((x, i) => `<button type="button" class="${i === im ? 'mx' : ''}" data-i="${i}" aria-label="${esc(dzien(x.dz))}: ${x.w} wejść"><i style="height:${(x.w / m * 82).toFixed(1)}%"></i></button>`).join('');
  if (!o) $('sl').innerHTML = '<p class="brak">Brak wejść w tym okresie.</p>';
  $('slos').innerHTML = [0, Math.floor(t.length / 2), t.length - 1].filter(i => t[i]).map(i => `<span>${esc(dzien(t[i].dz))}</span>`).join('');
  // pory dnia; dni: 0 = poniedziałek
  const PO = [[0, 6], [6, 9], [9, 12], [12, 15], [15, 18], [18, 21], [21, 24]], DN = ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'So', 'Nd'], h = PO.map(() => Array(7).fill(0)); for (const r of D.godz) { const a = PO.findIndex(([x, y]) => r.h >= x && r.h < y); if (h[a]) h[a][r.d] += +r.n; }
  const hm = Math.max(1, ...h.flat()); let naj = [0, 0]; h.forEach((r, a) => r.forEach((v, b) => { if (v > h[naj[0]][naj[1]]) naj = [a, b]; })); const go = a => PO[a].join('–');
  $('heo').textContent = D.godz.length ? `najczęściej ${DN[naj[1]]} ${go(naj[0])}` : '';
  $('he').innerHTML = '<span></span>' + DN.map(d => `<span>${d}</span>`).join('') + h.map((r, a) => `<span>${go(a)}</span>` + r.map((v, b) => `<button type="button" data-h="${DN[b]} ${go(a)}" data-n="${v}" aria-label="${DN[b]} ${go(a)}: ${v} wejść" style="background:var(--h${v ? Math.max(1, Math.ceil(v / hm * 4)) : 0})"></button>`).join('')).join('');
  // źródła
  const z = Object.fromEntries(D.zr.map(r => [r.zr, +r.n]));
  $('wsk').hidden = !z['Bez źródła']; $('wsk').innerHTML = '„Bez źródła” to na przykład adres wpisany ręcznie. W bio TikToka najlepiej wklej ten link: <b>protokolocaleni.online/?utm_source=tiktok</b>';
  let L = Object.entries(z).sort((a, b) => b[1] - a[1]); if (L.length > 6) L = [...L.slice(0, 5), ['Pozostałe', L.slice(5).reduce((s, x) => s + x[1], 0)]];
  const zs = L.reduce((s, x) => s + x[1], 0) || 1, C = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)', 'var(--red)'], O = 2 * Math.PI * 46; let obr = 0;
  $('dn').innerHTML = L.map(([, v], i) => { const d = v / zs * O, s = `<circle cx="60" cy="60" r="46" fill="none" stroke="${C[i]}" stroke-width="18" stroke-dasharray="${Math.max(1, d - 2)} ${O}" stroke-dashoffset="${-obr}" transform="rotate(-90 60 60)"/>`; obr += d; return s; }).join('') + `<text x="60" y="64" text-anchor="middle" font-size="23" font-weight="800" fill="var(--ink)">${lz(zs === 1 && !L.length ? 0 : zs)}</text><text x="60" y="78" text-anchor="middle" font-size="10" fill="var(--mut)">wejść</text>`;
  $('dl').innerHTML = L.map(([n, v], i) => `<li><i style="background:${C[i]}"></i>${esc(n)}<b>${lz(v / zs * 100)}%</b></li>`).join('');
  if (!L.length) $('dl').innerHTML = '<li class="brak">Brak wejść w tym okresie.</li>';
  lista();
}
const kiedy = d => { const m = (Date.now() - new Date(d)) / 6e4; return m < 60 ? `${Math.max(1, Math.round(m))} min temu` : m < 1440 ? `${Math.round(m / 60)} godz. temu` : new Date(d).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }); };
function lista() {
  const D = S.dane; if (!D) return; const all = D.oferty, czeka = x => x.st === 'nowa' || !x.wyslane, nowe = all.filter(czeka).length, st = S.widok === 'start' ? 'nowa' : S.st;
  $('lnowe').hidden = !nowe; $('lnowe').textContent = nowe; $('osum').textContent = nowe ? `${nowe} do odpowiedzi` : 'wszystko odpisane'; $('fil').hidden = S.widok === 'start'; $('kof').hidden = S.widok === 'start' ? !nowe : S.widok !== 'oferty';
  Q('#ot button').forEach(b => b.setAttribute('aria-pressed', b.dataset.s === S.st));
  const L = all.filter(x => !st || (st === 'nowa' ? czeka(x) : x.st === st));
  $('ol').innerHTML = L.length ? L.map(x => `<article class="pr"><header><span class="aw" aria-hidden="true">${esc(x.mail[0] || '?').toUpperCase()}</span><p>${esc(x.mail || 'brak adresu')}<small>${esc(kiedy(x.data))}</small></p><b>${zl(x.cena)}</b></header>${x.czemu ? `<q>${esc(x.czemu)}</q>` : ''}${stopka(x)}</article>`).join('') : `<div class="pus" style="grid-column:1/-1"><i class="wel">${ik('czat')}</i><b>${all.length ? 'Nic tu nie ma' : 'Jeszcze bez propozycji'}</b>${all.length ? 'Zmień zakładkę powyżej.' : 'Gdy ktoś wyśle cenę do sprawdzenia, zobaczysz ją tutaj.'}</div>`;
  const pc = []; for (const [a, v] of Object.entries(D.kl)) { const m = /^cena-(\d+)$/.exec(a); if (m) for (let i = 0; i < v; i++) pc.push(+m[1]); } const c = (pc.length ? pc : all.map(x => x.cena)).filter(Boolean).sort((a, b) => a - b), K = [[5, 9], [10, 19], [20, 29], [30, 39], [40, 49]], n = K.map(([a, b]) => c.filter(x => x >= a && x <= b).length), mx = Math.max(1, ...n);
  $('med').textContent = c.length ? `połowa daje co najmniej ${zl(c[Math.floor(c.length / 2)])}` : '';
  $('ile').innerHTML = K.map(([a, b], i) => `<div><b>${n[i]}</b><i style="--v:${n[i] / mx * 100}%"></i>${a}–${b} zł</div>`).join('');
  $('auto').innerHTML = 'Od 20 zł czat zgadza się sam. Zamówienia i wpłaty zobaczysz w <a href="https://admin.shopify.com/store/10bmih-m0/orders" target="_blank" rel="noopener">Shopify</a>.';
}
// ---- podpowiedzi na wykresach ----
function dymek(e, tekst, kont) { Q('.dy').forEach(x => x.remove()); if (!tekst) return; const r = e.getBoundingClientRect(), k = kont.getBoundingClientRect(), d = document.createElement('div'); d.className = 'dy'; const b = document.createElement('b'); b.textContent = tekst[0]; d.append(b, tekst[1]); kont.style.position = 'relative'; kont.append(d); const s = d.offsetWidth / 2, i = e.querySelector('i')?.getBoundingClientRect() || r; d.style.left = Math.min(k.width - s, Math.max(s, r.left - k.left + r.width / 2)) + 'px'; d.style.top = i.top - k.top - 8 + 'px'; }
for (const z of ['pointerover', 'focusin']) { $('sl').addEventListener(z, e => { const b = e.target.closest('[data-i]'); if (!b) return; const x = S.dane.teraz[b.dataset.i]; dymek(b, [`${lz(x.w)} wejść`, dzien(x.dz)], $('sl')); }); $('he').addEventListener(z, e => { const b = e.target.closest('[data-h]'); if (b) dymek(b, [`${b.dataset.n} wejść`, b.dataset.h], $('he')); }); }
for (const i of ['sl', 'he']) $(i).addEventListener('pointerleave', () => dymek());

// ---- odpowiedź na propozycję: jedno kliknięcie, 5 s na cofnięcie ----
const SKLEPU = 'https://protokolocaleni.online/#kup';
const tresc = (tak, c, cs) => tak ? { temat: `Zgoda! Warsztat Grozy za ${zl(c)}`, tyt: 'Umowa stoi!', cena: zl(c), pod: 'Twoja cena za Warsztat Grozy', a: ['Przeczytaliśmy Twoją propozycję i zgadzamy się. Kliknij przycisk, zapłać i od razu pobierz paczkę.', 'Ten link przygotowaliśmy dla Ciebie.'], g: `Kupuję za ${zl(c)}`, m: ['Płacąc, prosisz o natychmiastowe udostępnienie treści cyfrowej i przyjmujesz do wiadomości, że po jej udostępnieniu tracisz prawo odstąpienia od umowy.', 'Do pracy potrzebujesz telefonu lub komputera i płatnego planu narzędzia AI (osobno).'] } : { temat: `Twoja propozycja ${c} zł za Warsztat Grozy`, tyt: 'Tym razem nie', cena: zl(cs), pod: 'cena Warsztatu Grozy w sklepie', a: [`Dziękujemy za propozycję ${zl(c)}. Nie możemy sprzedać Warsztatu Grozy w tej cenie.`, 'Jeśli nadal chcesz robić własne horrory, paczka czeka w sklepie: poradnik, Kreator, silniki 2D i 3D, dźwięki i polecenia dla AI.'], g: `Kupuję za ${zl(cs)}`, m: ['Płacąc, prosisz o natychmiastowe udostępnienie treści cyfrowej i przyjmujesz do wiadomości, że po jej udostępnieniu tracisz prawo odstąpienia od umowy.', 'Do pracy potrzebujesz telefonu lub komputera i płatnego planu narzędzia AI (osobno).'] };
const tekst = (T, url) => `${T.tyt}\n\n${T.a.join('\n\n')}\n\n${T.g}: ${url}\n\n${T.m.join('\n\n')}\n\nProtokół Ocaleni`;
const OCZY = '<table role="presentation" align="center" cellpadding="0" cellspacing="0"><tr>' + '<td style="padding:0 4px"><div style="width:34px;height:34px;border-radius:50%;background-color:#ffffff;text-align:center"><div style="display:inline-block;width:12px;height:12px;margin-top:7px;border-radius:50%;background-color:#000000;border:4px solid #d3202a"></div></div></td>'.repeat(2) + '</tr></table>';
const listHtml = (T, url) => `<!doctype html><html lang="pl"><body bgcolor="#efefed" style="margin:0;background-color:#efefed;font-family:Helvetica,Arial,sans-serif;color:#17161c"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#efefed" style="background-color:#efefed"><tr><td align="center" style="padding:20px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="max-width:520px;background-color:#ffffff;border-radius:22px;overflow:hidden"><tr><td align="center" bgcolor="#0c0b12" style="background-color:#0c0b12;padding:26px 20px 22px">${OCZY}<div style="color:#ffffff;font-size:15px;font-weight:bold;padding-top:12px">Protokół Ocaleni</div></td></tr><tr><td align="center" style="padding:30px 24px 6px"><div style="font-size:32px;font-weight:900;line-height:1.1">${esc(T.tyt)}</div></td></tr><tr><td style="padding:16px 24px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffc53d" style="background-color:#ffc53d;border-radius:18px"><tr><td align="center" style="padding:18px"><div style="font-size:50px;font-weight:900;line-height:1">${esc(T.cena)}</div><div style="font-size:15px;font-weight:bold;padding-top:7px">${esc(T.pod)}</div></td></tr></table></td></tr><tr><td style="padding:20px 24px 0;font-size:16px;line-height:1.55">${T.a.map(x => `<p style="margin:0 0 12px">${esc(x)}</p>`).join('')}</td></tr><tr><td align="center" style="padding:10px 24px 24px"><a href="${esc(url)}" style="display:block;background-color:#c01722;color:#ffffff;text-decoration:none;font-size:18px;font-weight:bold;padding:17px 20px;border-radius:99px">${esc(T.g)}</a></td></tr><tr><td style="border-top:1px solid #e6e5e0;padding:18px 24px 24px;font-size:13px;line-height:1.5;color:#5d5b57">${T.m.map(x => `<p style="margin:0 0 8px">${esc(x)}</p>`).join('')}<p style="margin:0">Masz pytanie? Odpowiedz na tego e-maila.</p></td></tr></table></td></tr></table></body></html>`;
// zgoda albo odmowa zapisuje się od razu; e-mail wychodzi z Twojego Gmaila po stuknięciu w gotową wiadomość
const WAR = '68293664309639', linkKupna = kod => `https://protokolocaleni.online/cart/${WAR}:1?discount=${encodeURIComponent(kod)}`;
const wiadomosc = x => { const tak = x.st === 'ok', T = tresc(tak, x.cena, S.dane.cena); return `mailto:${encodeURIComponent(x.mail)}?subject=${encodeURIComponent(T.temat)}&body=${encodeURIComponent(tekst(T, tak ? linkKupna(x.kod) : SKLEPU).replace(/\n/g, '\r\n'))}`; };
function stopka(x) {
  if (S.leci.has(x.id)) return `<div class="sta"><span>${ik('zegar')}Zapisuję…</span></div>`;
  if (x.st === 'nowa') return `<div class="dwa"><button class="p" type="button" data-tak="${x.id}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${x.id}">${ik('nie')}Nie akceptuję</button></div>`;
  const st = `<span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.st === 'ok' ? 'Zgoda' : 'Odmowa'}${x.wyslane ? ', e-mail otwarty' : ''}</span>`, m = esc(wiadomosc(x));
  if (!x.wyslane) return `<div class="kro"><div class="sta">${st}</div><a class="p" data-mail="${x.id}" href="${m}">${ik('mail')}Otwórz gotowy e-mail</a><p>Sprawdź i kliknij „Wyślij” w Gmailu.</p></div>`;
  return `<div class="sta">${st}<a data-mail="${x.id}" href="${m}">Otwórz e-mail ponownie</a>${x.st === 'zl' ? `<button type="button" data-tak="${x.id}">Jednak akceptuję</button>` : ''}</div>`;
}
const znajdz = id => S.dane?.oferty.find(x => String(x.id) === String(id));
async function odpowiedz(x, tak) {
  if (!x || S.leci.has(x.id)) return; S.leci.add(x.id); info(''); lista();
  try { const r = await funkcja('po_odpowiedz', { i: x.id, tak }), y = znajdz(x.id) || x; y.st = r.st; y.kod = r.kod; y.wyslane = r.wyslane; S.swieze = x.id; }
  catch (e) { info(/skonczyly sie kody/.test(e.message) ? `Skończyły się kody na ${zl(x.cena)}. Napisz do mnie w rozmowie, dorobię nowe.` : `${x.mail}: nie zapisano. ${e.message}`); }
  S.leci.delete(x.id); lista();
}
$('ol').addEventListener('click', e => {
  const m = e.target.closest('[data-mail]'), b = e.target.closest('[data-tak],[data-nie]');
  if (m) { const x = znajdz(m.dataset.mail); if (x && !x.wyslane) funkcja('po_wyslane', { i: x.id }).then(() => { x.wyslane = new Date().toISOString(); setTimeout(lista, 1200); }).catch(() => info('Nie zapisano, że e-mail został otwarty. Odśwież panel.')); }
  else if (b) odpowiedz(znajdz(b.dataset.tak || b.dataset.nie), !!b.dataset.tak);
});

for (const i of ['ma', 'mo']) $(i).setAttribute('scrolling', 'no');
$('ma').srcdoc = listHtml(tresc(true, 15, 49.5), SKLEPU); $('mo').srcdoc = listHtml(tresc(false, 8, 49.5), SKLEPU);

// ---- wczytywanie i logowanie ----
const info = (t, znow) => { const i = $('inf'); i.hidden = !t; i.textContent = t || ''; if (t && znow) { const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Spróbuj ponownie'; b.onclick = wczytaj; i.append(b); } };
const mow = t => { $('lob').textContent = t; $('lob').hidden = !t; };
let nr = 0;
async function wczytaj() {
  if (!ses) return; const n = S.dni, ja = ++nr; $('odsw').classList.add('kr'); if (!S.dane) $('w').classList.add('lad');
  try { const d = uloz(await funkcja('po_panel', { ile: n }), n); if (ja !== nr || !ses) return; S.dane = d; info(''); $('w').classList.remove('lad'); $('sw').textContent = 'Dane z ' + new Date().toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }); rysuj(); }
  catch (e) { if (ja !== nr || !ses) return; info(e.kod === 403 || /brak dostepu/.test(e.message) ? 'To konto nie ma dostępu do panelu.' : e.message, true); $('sw').textContent = S.dane ? 'Dane mogą być nieaktualne' : 'Brak danych'; }
  finally { if (ja === nr) $('odsw').classList.remove('kr'); }
}
setInterval(() => { if (!document.hidden && ses && !S.leci.size) wczytaj(); }, 120000);
document.addEventListener('visibilitychange', () => { if (!document.hidden && ses) wczytaj(); });
const dok = () => document.querySelector('.dok');
function wejdz() { $('log').hidden = true; $('w').hidden = false; dok().hidden = false; wczytaj(); }
function wyloguj() { const a = ses?.a; trzymaj(null); nr++; S.dane = null; $('ol').textContent = ''; $('kpi').textContent = ''; $('w').hidden = true; dok().hidden = true; $('log').hidden = false; if (a) fetch(SB + '/auth/v1/logout?scope=local', { method: 'POST', headers: { apikey: KEYA, Authorization: 'Bearer ' + a } }).catch(() => { }); }
// wielkość liter, polskie znaki, spacje i myślniki nie mają znaczenia, bo klawiatura telefonu lubi je zmieniać
const czyste = t => t.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[^a-z0-9]/g, '');
async function loguj() {
  const b = $('lok'), pole = $('loh'); if (b.disabled) return; if (!czyste(pole.value)) return mow('Wpisz hasło.'); b.disabled = true; b.textContent = 'Sprawdzam…'; mow('');
  try { trzymaj(bilet(await siec('/auth/v1/token?grant_type=password', { email: KONTO, password: czyste(pole.value) })), $('zap').checked); pole.value = ''; wejdz(); }
  catch (e) { mow(e.kod === 400 ? 'To nie to hasło. Spróbuj jeszcze raz.' : e.kod === 429 ? 'Za dużo prób. Odczekaj chwilę.' : e.message); pole.select(); }
  b.disabled = false; b.textContent = 'Zaloguj się';
}
// ---- ikona na pulpicie ----
const samo = matchMedia('(display-mode:standalone)').matches || navigator.standalone; let zach = null;
if (!samo && !pam('bezpul')) { const ios = /iPhone|iPad/.test(navigator.userAgent); $('pul').hidden = false; $('pul').dataset.v = 'start'; $('pulo').textContent = ios ? 'W Safari stuknij „Udostępnij”, a potem „Do ekranu początkowego”. Panel otworzy się jak aplikacja. Przy pierwszym otwarciu wpisz hasło jeszcze raz.' : 'W menu przeglądarki wybierz „Dodaj do ekranu głównego”. Panel otworzy się jak aplikacja.'; } else $('pul').remove();
addEventListener('beforeinstallprompt', e => { if (!$('pul')) return; e.preventDefault(); zach = e; $('pulb').hidden = false; });
if ($('pul')) { $('pulb').onclick = async () => { try { await zach?.prompt(); } catch { } $('pulb').hidden = true; }; $('puln').onclick = () => { pam('bezpul', 1); $('pul').remove(); }; }

// ---- widoki, zakres, motyw ----
function widok(v) { S.widok = v; $('tyt').textContent = { start: 'Pulpit', oferty: 'Propozycje cen', ruch: 'Ruch na stronie', maile: 'E-maile' }[v]; Q('[data-w]').forEach(b => b.setAttribute('aria-current', b.dataset.w === v)); Q('[data-v]').forEach(x => x.hidden = !x.dataset.v.split(' ').includes(v)); $('zak').hidden = v === 'maile' || v === 'oferty'; lista(); }
document.addEventListener('click', e => { const b = e.target.closest('[data-w]'); if (b) { location.hash = b.dataset.w; widok(b.dataset.w); scrollTo(0, 0); } });
const zh = () => { const h = location.hash.slice(1); if (['start', 'oferty', 'ruch', 'maile'].includes(h)) widok(h); }; addEventListener('hashchange', zh);
const zakres = () => Q('#zak button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.d === S.dni));
Q('#zak button').forEach(b => b.onclick = () => { S.dni = +b.dataset.d; pam('dni', S.dni); zakres(); wczytaj(); });
Q('#ot button').forEach(b => b.onclick = () => { S.st = b.dataset.s; lista(); }); $('odsw').onclick = wczytaj;
const ikona = () => $('moti').innerHTML = IK[document.documentElement.dataset.theme === 'dark' ? 'slonce' : 'ksiezyc'];
if (pam('motyw')) document.documentElement.dataset.theme = pam('motyw'); $('mot').onclick = () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; pam('motyw', t); ikona(); }; new MutationObserver(ikona).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
ikona(); zakres(); widok('start'); zh();
$('lok').onclick = loguj; $('loh').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); loguj(); } });
$('oko').onclick = () => { const p = $('loh'), s = p.type === 'password'; p.type = s ? 'text' : 'password'; $('oko').setAttribute('aria-label', s ? 'Ukryj hasło' : 'Pokaż hasło'); p.focus(); };
$('wyl').onclick = wyloguj;
if (ses) wejdz(); else { $('log').hidden = false; if (matchMedia('(hover:hover)').matches) $('loh').focus(); }
}
