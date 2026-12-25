{
const $ = i => document.getElementById(i), Q = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const lz = (n, d = 0) => (+n || 0).toLocaleString('pl-PL', { maximumFractionDigits: d, minimumFractionDigits: d });
const zl = n => lz(n, n % 1 ? 2 : 0) + '\u00a0zł';
const pam = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };
const IK = { klodka: '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>', pulpit: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>', czat: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 8h8M8 12h5"/>', wykres: '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M8 17v-4M13 17V6M18 17v-7"/>', mail: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6.500L2 7"/>', odswiez: '<path d="M20 11a8 8 0 1 0-2 6"/><path d="M20 5v6h-6"/>', ksiezyc: '<path d="M20 14A8 8 0 1 1 10 4a6.500 6.500 0 0 0 10 10z"/>', slonce: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500L19 19M19 5l-1.500 1.500M6.500 17.500L5 19"/>', zegar: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', klik: '<path d="m9 9 5 12 1.800-5.200L21 14z"/><path d="M7.200 2.200 8 5.100M5.100 8l-2.900-.8M14 4.100 12 6M6 12l-1.900 2"/>', swiat: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/>', moneta: '<circle cx="8" cy="8" r="6"/><path d="M18.100 10.400A6 6 0 1 1 10.300 18M7 6h1v4"/>', koszyk: '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2 2h2l2.700 12.400a2 2 0 0 0 2 1.600h9.700a2 2 0 0 0 2-1.600L22 7H5.100"/>', ludzie: '<circle cx="9" cy="7" r="4"/><path d="M2 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2M16 3.100a4 4 0 0 1 0 7.800M22 21v-2a4 4 0 0 0-3-3.900"/>', portfel: '<path d="M19 7V5a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v3"/><path d="M3 6v12a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-3"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>', film: '<circle cx="12" cy="12" r="9"/><path d="m10 8 6 4-6 4z"/>', teczka: '<path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2z"/>', obraz: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.100-3.100a2 2 0 0 0-2.800 0L6 21"/>', oko: '<path d="M2 12s3.600-7 10-7 10 7 10 7-3.600 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', tak: '<path d="M20 6 9 17l-5-5"/>', nie: '<path d="M18 6 6 18M6 6l12 12"/>', gora: '<path d="m5 12 7-7 7 7M12 19V5"/>', dalej: '<path d="M5 12h14M12 5l7 7-7 7"/>' };
const ik = n => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${IK[n]}</svg>`;
document.querySelectorAll('[data-i]').forEach(e => { e.setAttribute('viewBox', '0 0 24 24'); e.classList.add('i'); e.setAttribute('aria-hidden', 'true'); e.innerHTML = IK[e.dataset.i]; });
const WARIANT = 'gid://shopify/ProductVariant/68293664309639', SKLEP = 'Shopify';
const S = { dni: +(pam('dni') || 30), widok: 'start', st: 'nowa', q: '', dane: null, odp: JSON.parse(pam('odp') || '{}'), kol: new Map(), sle: new Set() };
const klucz = x => x.id + ':' + x.cena, SZK = JSON.parse(pam('szkice') || '{}');
let mcp = null, stop = null;

// ---- dane ----
const BEZ = `WHERE landing_page_path NOT IN ('/pages/torebki','/pages/juicy')`; // inne projekty w tym samym sklepie
const ql = q => `shopifyqlQuery(query:${JSON.stringify(q)}){parseErrors tableData{rows}}`;
function zapytanie(n) {
  const o = `SINCE -${n - 1}d UNTIL today`, p = `SINCE -${2 * n - 1}d UNTIL today`;
  return `{
  dni:${ql(`FROM sessions SHOW sessions, online_store_visitors, sessions_that_reached_checkout, sessions_that_completed_checkout ${BEZ} TIMESERIES day ${p} ORDER BY day`)}
  spr:${ql(`FROM sales SHOW orders, total_sales TIMESERIES day ${p} ORDER BY day`)}
  godz:${ql(`FROM sessions SHOW sessions ${BEZ} GROUP BY day_of_week, hour_of_day ${o} ORDER BY sessions DESC LIMIT 200`)}
  zr:${ql(`FROM sessions SHOW sessions ${BEZ} GROUP BY utm_source, referrer_source, referrer_name ${o} ORDER BY sessions DESC LIMIT 60`)}
  kl:${ql(`FROM searches SHOW searches WHERE search_query STARTS WITH 'zd-' GROUP BY search_query ${o} ORDER BY searches DESC LIMIT 100`)}
  kody:discountNodes(first:60,query:"title:Czat*"){nodes{discount{... on DiscountCodeBasic{title asyncUsageCount}}}}
  customers(first:100,query:"tag:oferta",sortKey:CREATED_AT,reverse:true){nodes{id tags createdAt firstName lastName defaultEmailAddress{emailAddress}}}
  draftOrders(first:100,query:"tag:oferta",sortKey:UPDATED_AT,reverse:true){nodes{id status email tags invoiceSentAt invoiceUrl totalPriceSet{shopMoney{amount}}}}
  cena:productVariant(id:"${WARIANT}"){price}}`;
}
const pay = r => { let p = r?.payload ?? r; if (typeof p === 'string') p = JSON.parse(p); if (r?.isError || p?.error) throw new Error(p?.error_description || p?.error || 'brak odpowiedzi'); if (p?.errors?.length) throw new Error(p.errors.map(e => e.message).join(' ')); const d = p?.data ?? p; if (!d || typeof d !== 'object') throw new Error('pusta odpowiedź'); return d; };
const wiersze = x => x?.tableData?.rows ?? [];
const x0 = new Set();
function uloz(d, n) {
  if (!d.customers || !d.dni) throw new Error('niepełne dane');
  const zle = ['dni', 'spr', 'godz', 'zr', 'kl'].filter(q => !d[q] || d[q].parseErrors?.length || !d[q].tableData);
  const dni = wiersze(d.dni), spr = Object.fromEntries(wiersze(d.spr).map(r => [r.day, r]));
  const all = dni.map(r => ({ dz: r.day, w: +r.sessions || 0, o: +r.online_store_visitors || 0, k: +r.sessions_that_reached_checkout || 0, z: +(spr[r.day]?.orders) || 0, p: +(spr[r.day]?.total_sales) || 0 }));
  const teraz = all.slice(-n), przed = all.slice(0, -n), sz = {};
  for (const x of d.draftOrders?.nodes ?? []) { const e = (x.email || '').toLowerCase(); (sz[e] ??= []).push(x); }
  const oferty = (d.customers?.nodes ?? []).map(c => {
    const mail = c.defaultEmailAddress?.emailAddress || '', t = c.tags || [], m = /^Oferta (\d+)/.exec(c.firstName || '');
    const dr = (sz[mail.toLowerCase()] || []).filter(d => d.invoiceSentAt || d.status === 'COMPLETED').sort((a, b) => (b.invoiceSentAt || '').localeCompare(a.invoiceSentAt || ''));
    const stan = n => { const d = dr.find(d => d.tags?.includes('cena-' + n)); if (d) return d.tags.includes('odmowa') ? 'zl' : 'ok'; return t.includes(`odp-${n}-tak`) ? 'ok' : t.includes(`odp-${n}-nie`) ? 'zl' : 'nowa'; };
    const ceny = [...new Set([m ? +m[1] : 0, ...t.map(x => +(/^oferta-(\d+)$/.exec(x)?.[1] || 0))])].filter(Boolean), cena = ceny.find(n => stan(n) === 'nowa') || ceny[0] || 0, kupil = dr.some(d => d.status === 'COMPLETED');
    const x = { id: c.id, mail, cena, czemu: c.lastName || '', data: c.createdAt, kupil }; const wS = stan(cena), wP = S.odp[klucz(x)]; if (wP && wS === 'nowa' && !S.sle.has(klucz(x)) && !x0.has(klucz(x))) { x0.add(klucz(x)); setTimeout(() => zapiszStatus(x, wP === 'ok'), 3000); } x.st = kupil ? 'ok' : wP || wS; return x;
  });
  const kl = {}; for (const r of wiersze(d.kl)) kl[String(r.search_query).slice(3)] = +r.searches || 0;
  const auto = (d.kody?.nodes ?? []).map(x => ({ c: parseInt((x.discount?.title || '').slice(5)) || 0, n: x.discount?.asyncUsageCount || 0 })).filter(x => x.n && /^\d/.test(String(x.c)));
  return { zle: zle.length, cena: +d.cena?.price || 49.5, kl, auto, teraz, przed, godz: wiersze(d.godz), zr: wiersze(d.zr), oferty };
}
const suma = (a, k) => a.reduce((s, x) => s + x[k], 0);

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
  $('kpi').innerHTML = [['ludzie', 'Wejścia', lz(o), delta(o, suma(p, 'w')) || 'na stronę', slupki(t.map(x => x.w)), 'ruch', 'Zobacz ruch'], ['koszyk', 'Kliknęli Kup', lz(kup), 'osób', kolko(proc(kup)), 'ruch', 'Co klikają'], ['czat', 'Otworzyli czat', lz(czat), 'osób', kolko(proc(czat)), 'oferty', 'Propozycje cen'], ['portfel', 'Sprzedaż', zl(suma(t, 'p')), `zamówienia: ${lz(kupno)}`, linia(t.map(x => x.p)), '', 'Zamówienia']].map(([i, a, b, c, d, w, l]) => `<article class="t"><h2>${ik(i)}${a}</h2><div class="sr"><div><b>${b}</b><p>${c}</p></div>${d}</div>${w ? `<button type="button" data-w="${w}">${l}${ik('dalej')}</button>` : `<a href="https://admin.shopify.com/store/10bmih-m0/orders" target="_blank" rel="noopener">${l}${ik('dalej')}</a>`}</article>`).join('');
  // zegar: ile osób idzie do głównego celu
  const cp = proc(kup), kat = x => Math.PI * (1 - x / 100), pt = (x, r) => [120 + r * Math.cos(kat(x)), 125 - r * Math.sin(kat(x))], [kx, ky] = pt(cp, 90); $('cel').setAttribute('aria-label', `${lz(cp)}% wejść kończy się kliknięciem Kup`);
  $('cel').innerHTML = Array.from({ length: 31 }, (_, i) => { const x = i / 30 * 100, [a, b] = pt(x, 104), [c, d] = pt(x, i % 5 ? 109 : 113); return `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity="${x <= cp ? .9 : .2}"/>`; }).join('') + `<path d="M30 125A90 90 0 0 1 210 125" fill="none" stroke="var(--well)" stroke-width="16" stroke-linecap="round"/><path d="M30 125A90 90 0 0 1 210 125" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" pathLength="100" stroke-dasharray="${cp} 200"${cp ? '' : ' opacity="0"'}/><circle cx="${kx}" cy="${ky}" r="10" fill="var(--oc)" stroke="#fff" stroke-width="3"/><circle cx="${kx}" cy="${ky}" r="4" fill="#fff"/>`;
  $('celp').textContent = lz(cp) + '%'; $('celn').textContent = !licz ? 'Czekamy na pierwsze kliknięcia' : cp >= 10 ? 'Dobry wynik' : cp >= 4 ? 'Jest nieźle, można więcej' : 'Mało osób klika Kup';
  $('celo').textContent = !licz ? 'Liczniki ruszają razem z nową stroną.' : `Na 100 wchodzących ${lz(cp)} klika „Kup”, a ${lz(proc(czat))} otwiera czat z ceną.`;
  $('cele').innerHTML = [['Kup', kup], ['Płatność', kasa], ['Zakup', kupno]].map(([a, v]) => `<div><b>${lz(v)}</b>${a}</div>`).join('');
  $('kli').innerHTML = [['oko', 'Doszli do ceny', D.kl['widzi-cene']], ['koszyk', 'Kliknęli Kup', kup], ['czat', 'Otworzyli czat z ceną', czat], ['moneta', 'Podali swoją cenę', podane], ['film', 'Obejrzeli film', D.kl.film], ['teczka', 'Otworzyli teczkę', D.kl.teczka], ['obraz', 'Odwrócili obraz w galerii', D.kl.galeria]].map(([i, n, v = 0]) => `<li><i class="wel">${ik(i)}</i>${n}<b>${lz(v)}<small>${lz(proc(v))}%</small></b><span class="pa"><u style="--v:${proc(v)}%"${v ? '' : ' hidden'}></u></span></li>`).join('');
  const m = Math.max(1, ...t.map(x => x.w)), im = t.findIndex(x => x.w === m);
  $('slo').textContent = im >= 0 ? `najwięcej: ${lz(m)}, ${dzien(t[im].dz)}` : '';
  $('sl').innerHTML = t.map((x, i) => `<button type="button" class="${i === im ? 'mx' : ''}" data-i="${i}" aria-label="${esc(dzien(x.dz))}: ${x.w} wejść, ${x.z} zamówień"><i style="height:${(x.w / m * 82).toFixed(1)}%"></i></button>`).join('');
  if (!o) $('sl').innerHTML = '<p class="brak">Brak wejść w tym okresie.</p>';
  $('slos').innerHTML = [0, Math.floor(t.length / 2), t.length - 1].filter(i => t[i]).map(i => `<span>${esc(dzien(t[i].dz))}</span>`).join('');
  // pory dnia; dni: 0 = poniedziałek
  const PO = [[0, 6], [6, 9], [9, 12], [12, 15], [15, 18], [18, 21], [21, 24]], DN = ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'So', 'Nd'], h = PO.map(() => Array(7).fill(0)); for (const r of D.godz) { const a = PO.findIndex(([x, y]) => +r.hour_of_day >= x && +r.hour_of_day < y), b = +r.day_of_week; if (h[a] && b >= 0 && b < 7) h[a][b] += +r.sessions; }
  const hm = Math.max(1, ...h.flat()); let naj = [0, 0]; h.forEach((r, a) => r.forEach((v, b) => { if (v > h[naj[0]][naj[1]]) naj = [a, b]; })); const go = a => PO[a].join('–');
  $('heo').textContent = D.godz.length ? `najczęściej ${DN[naj[1]]} ${go(naj[0])}` : '';
  $('he').innerHTML = '<span></span>' + DN.map(d => `<span>${d}</span>`).join('') + h.map((r, a) => `<span>${go(a)}</span>` + r.map((v, b) => `<button type="button" data-h="${DN[b]} ${go(a)}" data-n="${v}" aria-label="${DN[b]} ${go(a)}: ${v} wejść" style="background:var(--h${v ? Math.max(1, Math.ceil(v / hm * 4)) : 0})"></button>`).join('')).join('');
  // źródła
  const ZN = [[/tiktok|^tt$/, 'TikTok'], [/instagram|^ig$/, 'Instagram'], [/youtube|^yt$/, 'YouTube'], [/google/, 'Google'], [/facebook|^fb$/, 'Facebook'], [/bing|duckduck|yahoo/, 'Inne wyszukiwarki']];
  const z = {}; for (const r of D.zr) { const n = [r.utm_source, r.referrer_name].map(x => String(x || '').trim().toLowerCase()).find(Boolean) || '', k = ZN.find(([w]) => w.test(n))?.[1] || (n ? 'Inne' : 'Bez źródła'); z[k] = (z[k] || 0) + (+r.sessions || 0); }
  $('wsk').hidden = !z['Bez źródła']; $('wsk').innerHTML = 'TikTok nie zdradza, skąd ktoś przyszedł. Wklej w bio ten link, a panel go rozpozna: <b>protokolocaleni.online/?utm_source=tiktok</b>';
  let L = Object.entries(z).sort((a, b) => b[1] - a[1]); if (L.length > 6) L = [...L.slice(0, 5), ['Pozostałe', L.slice(5).reduce((s, x) => s + x[1], 0)]];
  const zs = L.reduce((s, x) => s + x[1], 0) || 1, C = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)', 'var(--red)'], O = 2 * Math.PI * 46; let obr = 0;
  $('dn').innerHTML = L.map(([, v], i) => { const d = v / zs * O, s = `<circle cx="60" cy="60" r="46" fill="none" stroke="${C[i]}" stroke-width="18" stroke-dasharray="${Math.max(1, d - 2)} ${O}" stroke-dashoffset="${-obr}" transform="rotate(-90 60 60)"/>`; obr += d; return s; }).join('') + `<text x="60" y="64" text-anchor="middle" font-size="23" font-weight="800" fill="var(--ink)">${lz(zs === 1 && !L.length ? 0 : zs)}</text><text x="60" y="78" text-anchor="middle" font-size="10" fill="var(--mut)">wejść</text>`;
  $('dl').innerHTML = L.map(([n, v], i) => `<li><i style="background:${C[i]}"></i>${esc(n)}<b>${lz(v / zs * 100)}%</b></li>`).join('');
  if (!L.length) $('dl').innerHTML = '<li class="brak">Brak wejść w tym okresie.</li>';
  lista();
}
const kiedy = d => { const m = (Date.now() - new Date(d)) / 6e4; return m < 60 ? `${Math.max(1, Math.round(m))} min temu` : m < 1440 ? `${Math.round(m / 60)} godz. temu` : new Date(d).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }); };
function lista() {
  const D = S.dane; if (!D) return; const all = D.oferty, ile = s => all.filter(x => x.st === s).length, nowe = ile('nowa'), st = S.widok === 'start' ? 'nowa' : S.st;
  $('lnowe').hidden = !nowe; $('lnowe').textContent = nowe; $('osum').textContent = nowe ? `${nowe} do odpowiedzi` : 'wszystko odpisane'; $('fil').hidden = S.widok === 'start'; $('kof').hidden = S.widok === 'start' ? !nowe : S.widok !== 'oferty';
  Q('#ot button').forEach(b => b.setAttribute('aria-pressed', b.dataset.s === S.st));
  const L = all.filter(x => !st || x.st === st);
  $('ol').innerHTML = L.length ? L.map(x => `<article class="pr"><header><span class="aw" aria-hidden="true">${esc(x.mail[0] || '?').toUpperCase()}</span><p>${esc(x.mail || 'brak adresu')}<small>${esc(kiedy(x.data))}</small></p><b>${zl(x.cena)}</b></header>${x.czemu ? `<q>${esc(x.czemu)}</q>` : ''}${S.sle.has(klucz(x)) ? `<div class="sta"><span>${ik('mail')}Wysyłam…</span></div>` : S.kol.has(klucz(x)) ? `<div class="sta"><span>${ik('zegar')}${S.kol.get(klucz(x)).tak ? 'Zgoda' : 'Odmowa'} zaraz wyjdzie</span><button type="button" data-cof="${esc(klucz(x))}">Cofnij</button></div>` : x.st === 'nowa' ? `<div class="dwa"><button class="p" type="button" data-tak="${esc(x.id)}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${esc(x.id)}">${ik('nie')}Nie akceptuję</button></div>` : `<div class="sta"><span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.kupil ? 'Kupione' : x.st === 'ok' ? 'Zaakceptowana, e-mail wysłany' : 'Odmowa, e-mail wysłany'}</span>${x.st === 'zl' ? `<button type="button" data-tak="${esc(x.id)}">Jednak akceptuję</button>` : ''}</div>`}</article>`).join('') : `<div class="pus" style="grid-column:1/-1"><i class="wel">${ik('czat')}</i><b>${all.length ? 'Nic tu nie ma' : 'Jeszcze bez propozycji'}</b>${all.length ? 'Zmień zakładkę powyżej.' : 'Gdy ktoś wyśle cenę do sprawdzenia, zobaczysz ją tutaj.'}</div>`;
  const pc = []; for (const [a, v] of Object.entries(D.kl)) { const m = /^cena-(\d+)$/.exec(a); if (m) for (let i = 0; i < v; i++) pc.push(+m[1]); } const c = (pc.length ? pc : all.map(x => x.cena)).filter(Boolean).sort((a, b) => a - b), K = [[5, 9], [10, 19], [20, 29], [30, 39], [40, 49]], n = K.map(([a, b]) => c.filter(x => x >= a && x <= b).length), mx = Math.max(1, ...n);
  $('med').textContent = c.length ? `połowa daje co najmniej ${zl(c[Math.floor(c.length / 2)])}` : '';
  $('ile').innerHTML = K.map(([a, b], i) => `<div><b>${n[i]}</b><i style="--v:${n[i] / mx * 100}%"></i>${a}–${b} zł</div>`).join('');
  $('auto').innerHTML = `Kupione od ręki przez czat, od początku: <b>${lz(D.auto.reduce((s, x) => s + x.n, 0))}</b>`;
}
// ---- podpowiedzi na wykresach ----
function dymek(e, tekst, kont) { Q('.dy').forEach(x => x.remove()); if (!tekst) return; const r = e.getBoundingClientRect(), k = kont.getBoundingClientRect(), d = document.createElement('div'); d.className = 'dy'; const b = document.createElement('b'); b.textContent = tekst[0]; d.append(b, tekst[1]); kont.style.position = 'relative'; kont.append(d); const s = d.offsetWidth / 2, i = e.querySelector('i')?.getBoundingClientRect() || r; d.style.left = Math.min(k.width - s, Math.max(s, r.left - k.left + r.width / 2)) + 'px'; d.style.top = i.top - k.top - 8 + 'px'; }
for (const z of ['pointerover', 'focusin']) { $('sl').addEventListener(z, e => { const b = e.target.closest('[data-i]'); if (!b) return; const x = S.dane.teraz[b.dataset.i]; dymek(b, [`${lz(x.w)} wejść`, `${dzien(x.dz)}, zamówienia: ${x.z}`], $('sl')); }); $('he').addEventListener(z, e => { const b = e.target.closest('[data-h]'); if (b) dymek(b, [`${b.dataset.n} wejść`, b.dataset.h], $('he')); }); }
for (const i of ['sl', 'he']) $(i).addEventListener('pointerleave', () => dymek());

// ---- odpowiedź na propozycję: jedno kliknięcie, 5 s na cofnięcie ----
const SKLEPU = 'https://protokolocaleni.online/#kup';
const tresc = (tak, c, cs) => tak ? { temat: `Zgoda! Warsztat Grozy za ${zl(c)}`, tyt: 'Umowa stoi!', cena: zl(c), pod: 'Twoja cena za Warsztat Grozy', a: ['Przeczytaliśmy Twoją propozycję i zgadzamy się. Kliknij przycisk, zapłać i od razu pobierz paczkę.', 'Ten link jest tylko dla Ciebie i działa raz, do 31 grudnia.'], g: `Kupuję za ${zl(c)}`, m: ['Płacąc, prosisz o natychmiastowe udostępnienie treści cyfrowej i przyjmujesz do wiadomości, że po jej udostępnieniu tracisz prawo odstąpienia od umowy.', 'Do pracy potrzebujesz telefonu lub komputera i płatnego planu narzędzia AI (osobno).'] } : { temat: `Twoja propozycja ${c} zł za Warsztat Grozy`, tyt: 'Tym razem nie', cena: zl(cs), pod: 'cena Warsztatu Grozy w sklepie', a: [`Dziękujemy za propozycję ${zl(c)}. Nie możemy sprzedać Warsztatu Grozy w tej cenie.`, 'Jeśli nadal chcesz robić własne horrory, paczka czeka w sklepie: poradnik, Kreator, silniki 2D i 3D, dźwięki i polecenia dla AI.'], g: `Kupuję za ${zl(cs)}`, m: ['Płacąc, prosisz o natychmiastowe udostępnienie treści cyfrowej i przyjmujesz do wiadomości, że po jej udostępnieniu tracisz prawo odstąpienia od umowy.', 'Do pracy potrzebujesz telefonu lub komputera i płatnego planu narzędzia AI (osobno).'] };
const tekst = (T, url) => `${T.tyt}\n\n${T.a.join('\n\n')}\n\n${T.g}: ${url}\n\n${T.m.join('\n\n')}\n\nProtokół Ocaleni`;
const OCZY = '<table role="presentation" align="center" cellpadding="0" cellspacing="0"><tr>' + '<td style="padding:0 4px"><div style="width:34px;height:34px;border-radius:50%;background-color:#ffffff;text-align:center"><div style="display:inline-block;width:12px;height:12px;margin-top:7px;border-radius:50%;background-color:#000000;border:4px solid #d3202a"></div></div></td>'.repeat(2) + '</tr></table>';
const listHtml = (T, url) => `<!doctype html><html lang="pl"><body bgcolor="#efefed" style="margin:0;background-color:#efefed;font-family:Helvetica,Arial,sans-serif;color:#17161c"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#efefed" style="background-color:#efefed"><tr><td align="center" style="padding:20px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="max-width:520px;background-color:#ffffff;border-radius:22px;overflow:hidden"><tr><td align="center" bgcolor="#0c0b12" style="background-color:#0c0b12;padding:26px 20px 22px">${OCZY}<div style="color:#ffffff;font-size:15px;font-weight:bold;padding-top:12px">Protokół Ocaleni</div></td></tr><tr><td align="center" style="padding:30px 24px 6px"><div style="font-size:32px;font-weight:900;line-height:1.1">${esc(T.tyt)}</div></td></tr><tr><td style="padding:16px 24px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffc53d" style="background-color:#ffc53d;border-radius:18px"><tr><td align="center" style="padding:18px"><div style="font-size:50px;font-weight:900;line-height:1">${esc(T.cena)}</div><div style="font-size:15px;font-weight:bold;padding-top:7px">${esc(T.pod)}</div></td></tr></table></td></tr><tr><td style="padding:20px 24px 0;font-size:16px;line-height:1.55">${T.a.map(x => `<p style="margin:0 0 12px">${esc(x)}</p>`).join('')}</td></tr><tr><td align="center" style="padding:10px 24px 24px"><a href="${esc(url)}" style="display:block;background-color:#c01722;color:#ffffff;text-decoration:none;font-size:18px;font-weight:bold;padding:17px 20px;border-radius:99px">${esc(T.g)}</a></td></tr><tr><td style="border-top:1px solid #e6e5e0;padding:18px 24px 24px;font-size:13px;line-height:1.5;color:#5d5b57">${T.m.map(x => `<p style="margin:0 0 8px">${esc(x)}</p>`).join('')}<p style="margin:0">Masz pytanie? Odpowiedz na tego e-maila.</p></td></tr></table></td></tr></table></body></html>`;
async function zapisz(query, variables, pole) { const r = pay(await mcp.callTool(SKLEP, 'graphql_mutation', { query, variables })); const w = r?.[pole]; if (!w) throw new Error('Sklep nie potwierdził zapisu.'); if (w.userErrors?.length) throw new Error(w.userErrors.map(u => u.message).join(' ')); return w; }
const taguj = (id, tags) => zapisz('mutation($id:ID!,$tags:[String!]!){tagsAdd(id:$id,tags:$tags){userErrors{message}}}', { id, tags }, 'tagsAdd');
const odtaguj = (id, tags) => zapisz('mutation($id:ID!,$tags:[String!]!){tagsRemove(id:$id,tags:$tags){userErrors{message}}}', { id, tags }, 'tagsRemove');
async function pytaj(query, variables) { return pay(await mcp.callTool(SKLEP, 'graphql_query', { query, variables })); }
function znak(t, cofnij) { $('tot').textContent = t; $('cof').hidden = !cofnij; $('to').hidden = false; clearTimeout(znak.t); if (!cofnij) znak.t = setTimeout(() => $('to').hidden = true, 5000); }
// Każda propozycja ma własne odliczanie; w jednej chwili wychodzi jeden e-mail.
const CZAS = 5000; let ost = null, ruch = Promise.resolve();
const zapamietaj = () => pam('czeka', JSON.stringify([...S.kol].map(([q, v]) => [q, v.x.mail, v.x.cena])));
function odpowiedz(x, tak) {
  if (!x) return; const q = klucz(x); if (S.kol.has(q) || S.sle.has(q)) return; if (!mcp) return info('Panel nie ma teraz połączenia ze sklepem.');
  S.kol.set(q, { x, tak, kon: Date.now() + CZAS }); ost = q; zapamietaj(); lista(); tik();
}
function tik() {
  for (const [q, v] of S.kol) if (Date.now() >= v.kon) { S.kol.delete(q); S.sle.add(q); zapamietaj(); ruch = ruch.then(() => wyslij(v.x, v.tak, q)); lista(); }
  const v = S.kol.get(ost) || [...S.kol.values()].pop(); if (v) { ost = klucz(v.x); znak(`${v.tak ? 'Zgoda' : 'Odmowa'} na ${zl(v.x.cena)} za ${Math.max(1, Math.ceil((v.kon - Date.now()) / 1000))} s`, true); }
}
setInterval(() => { if (S.kol.size) tik(); }, 250);
function cofnij(q) { if (!S.kol.delete(q)) return; zapamietaj(); znak('Cofnięte. Nic nie wysłano.'); lista(); if (S.kol.size) tik(); }
$('cof').onclick = () => cofnij(ost);
const POCZTA = 'Gmail', czekaj = ms => new Promise(r => setTimeout(r, ms));
// czy taki e-mail jest już w Wysłanych (sprawdzane po zerwanym połączeniu)
const wyslany = async (x, tak) => { const r = pay(await mcp.callTool(POCZTA, 'search_threads', { query: `in:sent to:${x.mail} newer_than:7d ` + (tak ? `subject:"Warsztat Grozy za ${x.cena}"` : `subject:"propozycja ${x.cena}"`), pageSize: 1 })); return !!r.threads?.length; };
async function linkZaplaty(x, gk) {
  let id = SZK[gk], url = null;
  if (!id) { const r = await zapisz('mutation($i:DraftOrderInput!){draftOrderCreate(input:$i){draftOrder{id invoiceUrl} userErrors{message}}}', { i: { email: x.mail, purchasingEntity: { customerId: x.id }, tags: ['oferta', 'cena-' + x.cena], note: `Propozycja ${x.cena} zł z czatu: zgoda`, lineItems: [{ variantId: WARIANT, quantity: 1, priceOverride: { amount: String(x.cena), currencyCode: 'PLN' } }] } }, 'draftOrderCreate'); id = SZK[gk] = r.draftOrder.id; url = r.draftOrder.invoiceUrl; pam('szkice', JSON.stringify(SZK)); }
  for (let i = 0; !url && i < 6; i++) { if (i) await czekaj(1000); url = (await pytaj('query($id:ID!){draftOrder(id:$id){invoiceUrl}}', { id })).draftOrder?.invoiceUrl; }
  if (!/^https:\/\//.test(url || '')) throw new Error('sklep nie podał linku do zapłaty. Spróbuj za chwilę.'); return url;
}
async function zapiszStatus(x, tak) { const o = n => `odp-${x.cena}-${n}`; for (let i = 0; i < 3; i++) try { await taguj(x.id, [o(tak ? 'tak' : 'nie')]); await odtaguj(x.id, [o(tak ? 'nie' : 'tak')]); return; } catch { await czekaj(1500); } }
async function wyslij(x, tak, q) {
  if (!S.kol.size) znak('Wysyłam…'); const gk = q + (tak ? ':tak' : ':nie'), T = tresc(tak, x.cena, S.dane.cena); let blad = null, jest = false;
  try {
    // ten sam e-mail nie może wyjść drugi raz, także po błędzie albo z drugiego urządzenia
    const tagi = (await pytaj('query($id:ID!){customer(id:$id){tags}}', { id: x.id })).customer?.tags || [];
    jest = tagi.includes(`odp-${x.cena}-${tak ? 'tak' : 'nie'}`) || (SZK[gk + ':p'] ? await wyslany(x, tak) : false);
    if (!jest) {
      const url = tak ? await linkZaplaty(x, gk) : SKLEPU; SZK[gk + ':p'] = 1; pam('szkice', JSON.stringify(SZK));
      try { await mcp.callTool(POCZTA, 'send_message', { to: [x.mail], subject: T.temat, htmlBody: listHtml(T, url), body: tekst(T, url) }); }
      catch (e) { if (/not_connected|denied/.test(e?.code || '')) { e.poczta = true; throw e; } let po = null; try { await czekaj(2500); po = await wyslany(x, tak); } catch { } if (!po) throw po === null ? new Error('nie wiadomo, czy e-mail wyszedł. Zajrzyj do Wysłanych w Gmailu, zanim klikniesz jeszcze raz.') : e; }
    }
  } catch (e) { blad = e; }
  S.sle.delete(q);
  if (blad) { if (!S.kol.size) znak('Nie potwierdzono wysłania.'); info(`${x.mail}: ${blad.poczta ? 'nie wysłano, bo panel nie ma dostępu do Gmaila. Zezwól mu na wysyłanie, gdy zapyta, albo sprawdź Konektory w ustawieniach Claude.' : komunikat(blad)}`); }
  else {
    S.odp[q] = tak ? 'ok' : 'zl'; if (!S.kol.size) znak(jest ? 'Ta odpowiedź była już wysłana.' : tak ? 'Wysłane: zgoda i link do zakupu.' : 'Wysłane: uprzejma odmowa.');
pam('odp', JSON.stringify(S.odp)); await zapiszStatus(x, tak);
  }
  for (const y of S.dane?.oferty || []) if (klucz(y) === q && S.odp[q]) y.st = S.odp[q];
  lista();
}
$('ol').addEventListener('click', e => { const c = e.target.closest('[data-cof]'); if (c) return cofnij(c.dataset.cof); const b = e.target.closest('[data-tak],[data-nie]'); if (b) odpowiedz(S.dane.oferty.find(x => x.id === (b.dataset.tak || b.dataset.nie)), !!b.dataset.tak); });
const NIED = JSON.parse(pam('czeka') || '[]'); pam('czeka', '[]');
for (const i of ['ma', 'mo']) $(i).setAttribute('scrolling', 'no');
$('ma').srcdoc = listHtml(tresc(true, 15, 49.5), SKLEPU); $('mo').srcdoc = listHtml(tresc(false, 8, 49.5), SKLEPU);

// ---- połączenie ----
function komunikat(e) { const k = e?.code || ''; return { server_not_connected: 'Połącz Shopify w ustawieniach Claude (Konektory), a potem odśwież panel.', permission_denied: 'Panel nie dostał zgody na dostęp do sklepu.', rate_limited: 'Za dużo zapytań naraz. Spróbuj za minutę.' }[k] || 'Sklep odpowiedział błędem: ' + (e?.message || k || 'nieznany'); }
const info = (t, znow) => { const i = $('inf'); i.hidden = !t; i.textContent = t || ''; if (t && znow) { const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Połącz ponownie'; b.onclick = () => mcp ? wczytaj() : ruszaj(); i.append(b); } };
function wczytaj() {
  if (!mcp) return; try { stop?.(); } catch { } const n = S.dni; $('odsw').classList.add('kr'); $('w').classList.add('lad');
  const u = mcp.watchTool(SKLEP, 'graphql_query', { query: zapytanie(n) }, ev => {
    $('odsw').classList.remove('kr'); if (n !== S.dni) return;
    if (ev.type === 'data') { try { S.dane = uloz(pay(ev.result), n); info(NIED.length ? `Panel został zamknięty przed wysłaniem odpowiedzi: ${NIED.map(v => `${v[1]} (${zl(v[2])})`).join(', ')}. Odpowiedz jeszcze raz.` : S.dane.zle ? 'Części statystyk nie udało się wczytać. Propozycje są aktualne.' : ''); NIED.length = 0; $('w').classList.remove('lad'); const k = ev.result?.cache?.storedAt; $('sw').textContent = 'Dane ze sklepu, ' + new Date(k || Date.now()).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }); rysuj(); } catch (e) { info(komunikat(e), true); } }
    else if (ev.type === 'error') { $('w').classList.toggle('lad', !S.dane); info(komunikat(ev.error), true); if (/denied|not_connected/.test(ev.error?.code || '')) { S.dane = null; $('kpi').textContent = ''; $('ol').textContent = ''; } $('sw').textContent = 'Brak danych ze sklepu'; }
  }, { refetchInterval: 300000 });
  stop = typeof u === 'function' ? u : () => (u?.stop || u?.unsubscribe || u?.close)?.call(u);
}
// ---- widoki, zakres, motyw ----
function widok(v) { S.widok = v; $('tyt').textContent = { start: 'Pulpit', oferty: 'Propozycje cen', ruch: 'Ruch na stronie', maile: 'E-maile' }[v]; Q('[data-w]').forEach(b => b.setAttribute('aria-current', b.dataset.w === v)); Q('[data-v]').forEach(x => x.hidden = !x.dataset.v.split(' ').includes(v) || (x.id === 'gma' && S.gmail !== false)); $('zak').hidden = v === 'maile' || v === 'oferty'; lista(); }
document.addEventListener('click', e => { const b = e.target.closest('[data-w]'); if (b) { location.hash = b.dataset.w; widok(b.dataset.w); scrollTo(0, 0); } });
const zh = () => { const h = location.hash.slice(1); if (['start', 'oferty', 'ruch', 'maile'].includes(h)) widok(h); }; addEventListener('hashchange', zh);
const zakres = () => Q('#zak button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.d === S.dni));
Q('#zak button').forEach(b => b.onclick = () => { S.dni = +b.dataset.d; pam('dni', S.dni); zakres(); wczytaj(); });
Q('#ot button').forEach(b => b.onclick = () => { S.st = b.dataset.s; lista(); }); $('odsw').onclick = () => mcp ? wczytaj() : ruszaj();
const ikona = () => $('moti').innerHTML = IK[document.documentElement.dataset.theme === 'dark' ? 'slonce' : 'ksiezyc'];
if (pam('motyw')) document.documentElement.dataset.theme = pam('motyw'); $('mot').onclick = () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; pam('motyw', t); ikona(); }; new MutationObserver(ikona).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
ikona(); zakres(); widok('start'); zh();
const ruszaj = async () => {
  if (ruszaj.t) return; ruszaj.t = true; info(''); $('sw').textContent = 'Łączę ze sklepem…'; $('odsw').classList.add('kr');
  const dlugo = setTimeout(() => info('Łączenie trwa dłużej niż zwykle. Jeśli Claude pyta o zgodę na Shopify i Gmail, zezwól.'), 6000);
  try { mcp = await window.claude?.use('mcp'); } catch { mcp = null; } clearTimeout(dlugo); ruszaj.t = false;
  if (!mcp) { $('odsw').classList.remove('kr'); $('sw').textContent = 'Brak połączenia ze sklepem'; info('Panel nie połączył się ze sklepem. Otwórz go w przeglądarce, w której masz zalogowane swoje konto Claude, i zezwól na Shopify oraz Gmail.', true); return; }
  info(''); wczytaj();
};
// ---- logowanie: dodatkowa blokada na tym urządzeniu (dane chroni konto Claude właściciela) ----
const SOL = '4e2b27b85635f8787ffea6be51aee537', SKROT = '21293963cec18156dafad86b9356f901174c1746073ac6a68e19d3b8915f5890', PAMIEC = 180 * 864e5, bajty = s => Uint8Array.from(s.match(/../g), x => parseInt(x, 16));
// wielkość liter, polskie znaki, spacje i myślniki nie mają znaczenia, bo klawiatura telefonu lubi je zmieniać
const czyste = t => t.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[^a-z0-9]/g, '');
async function skrot(t) { const q = await crypto.subtle.importKey('raw', new TextEncoder().encode(t), 'PBKDF2', false, ['deriveBits']); return [...new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: bajty(SOL), iterations: 400000 }, q, 256))].map(x => x.toString(16).padStart(2, '0')).join(''); }
const wejdz = () => { $('log').hidden = true; $('w').hidden = false; document.querySelector('.dok').hidden = false; ruszaj(); };
const mow = t => { $('lob').textContent = t; $('lob').hidden = !t; };
async function loguj() {
  const b = $('lok'), pole = $('loh'), stop = +(pam('blok') || 0) - Date.now(); if (b.disabled) return;
  if (stop > 0) return mow(`Za dużo prób. Spróbuj za ${Math.ceil(stop / 1000)} s.`);
  if (!pole.value.trim()) return mow('Wpisz hasło.'); b.disabled = true; b.textContent = 'Sprawdzam…'; mow('');
  try {
    if (await skrot(czyste(pole.value)) === SKROT) { if ($('zap').checked) pam('wej', Date.now() + PAMIEC); else pam('wej', 0); pam('proby', 0); pole.value = ''; wejdz(); }
    else { const n = +(pam('proby') || 0) + 1; pam('proby', n % 5); if (n >= 5) pam('blok', Date.now() + 60000); mow(n >= 5 ? 'Za dużo prób. Spróbuj za minutę.' : 'To nie to hasło. Spróbuj jeszcze raz.'); pole.select(); }
  } catch { mow('Ta przeglądarka nie obsługuje logowania. Otwórz panel w Safari albo Chrome.'); }
  b.disabled = false; b.textContent = 'Zaloguj się';
}
$('lok').onclick = loguj; $('loh').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); loguj(); } });
$('oko').onclick = () => { const p = $('loh'), s = p.type === 'password'; p.type = s ? 'text' : 'password'; $('oko').setAttribute('aria-label', s ? 'Ukryj hasło' : 'Pokaż hasło'); p.focus(); };
$('wyl').onclick = () => { pam('wej', 0); try { stop?.(); } catch { } stop = null; S.dane = null; $('ol').textContent = ''; $('w').hidden = true; document.querySelector('.dok').hidden = true; $('log').hidden = false; };
if (+(pam('wej') || 0) > Date.now()) { pam('wej', Date.now() + PAMIEC); wejdz(); } else { $('log').hidden = false; if (matchMedia('(hover:hover)').matches) $('loh').focus(); }
}
