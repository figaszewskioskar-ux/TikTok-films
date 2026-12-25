{
const $ = i => document.getElementById(i), Q = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const lz = (n, d = 0) => (+n || 0).toLocaleString('pl-PL', { maximumFractionDigits: d, minimumFractionDigits: d });
const zl = n => lz(n, n % 1 ? 2 : 0) + '\u00a0zł';
const pam = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };
const WARIANT = 'gid://shopify/ProductVariant/68293664309639', SKLEP = 'Shopify';
const S = { dni: +(pam('dni') || 30), widok: 'start', st: 'nowa', q: '', dane: null, oferta: null, cena: 0, trwa: false };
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
  draftOrders(first:100,query:"tag:oferta",sortKey:UPDATED_AT,reverse:true){nodes{id status email invoiceSentAt invoiceUrl totalPriceSet{shopMoney{amount}}}}}`;
}
const pay = r => { let p = r?.payload ?? r; if (typeof p === 'string') p = JSON.parse(p); if (p?.error) throw new Error(p.error_description || p.error); return p?.data ?? p; };
const wiersze = x => x?.tableData?.rows ?? [];
function uloz(d, n) {
  const dni = wiersze(d.dni), spr = Object.fromEntries(wiersze(d.spr).map(r => [r.day, r]));
  const all = dni.map(r => ({ dz: r.day, w: +r.sessions || 0, o: +r.online_store_visitors || 0, k: +r.sessions_that_reached_checkout || 0, z: +(spr[r.day]?.orders) || 0, p: +(spr[r.day]?.total_sales) || 0 }));
  const teraz = all.slice(-n), przed = all.slice(0, -n), sz = {};
  for (const x of d.draftOrders?.nodes ?? []) { const e = (x.email || '').toLowerCase(); (sz[e] ??= []).push(x); }
  const oferty = (d.customers?.nodes ?? []).map(c => {
    const mail = c.defaultEmailAddress?.emailAddress || '', t = c.tags || [], m = /^Oferta (\d+)/.exec(c.firstName || '');
    const cena = m ? +m[1] : Math.max(0, ...t.map(x => +(/^oferta-(\d+)$/.exec(x)?.[1] || 0)));
    const dr = (sz[mail.toLowerCase()] || [])[0], kupil = dr?.status === 'COMPLETED';
    return { id: c.id, mail, cena, czemu: c.lastName || '', data: c.createdAt, szkic: dr, st: kupil || t.includes('oferta-przyjeta') || dr?.invoiceSentAt ? 'ok' : t.includes('oferta-odrzucona') ? 'zl' : 'nowa', kupil };
  });
  const kl = {}; for (const r of wiersze(d.kl)) kl[String(r.search_query).slice(3)] = +r.searches || 0;
  const auto = (d.kody?.nodes ?? []).map(x => ({ c: parseInt((x.discount?.title || '').slice(5)) || 0, n: x.discount?.asyncUsageCount || 0 })).filter(x => x.n && /^\d/.test(String(x.c)));
  return { kl, auto, teraz, przed, godz: wiersze(d.godz), zr: wiersze(d.zr), oferty };
}
const suma = (a, k) => a.reduce((s, x) => s + x[k], 0);

// ---- rysowanie ----
const dzien = s => new Date(s.slice(0, 10) + 'T12:00').toLocaleDateString('pl-PL', { day: 'numeric', month: 'short' });
function mini(a, typ) {
  const m = Math.max(1, ...a), n = a.length, W = 200, H = 44;
  if (typ === 's') { const b = W / n; return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true">${a.map((v, i) => `<rect x="${i * b + b * .15}" y="${H - Math.max(2, v / m * H)}" width="${b * .7}" height="${Math.max(2, v / m * H)}" fill="currentColor" opacity="${v === m ? 1 : .38}"/>`).join('')}</svg>`; }
  const p = a.map((v, i) => `${(i / Math.max(1, n - 1) * W).toFixed(1)},${(H - 3 - v / m * (H - 8)).toFixed(1)}`);
  return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,${H} ${p.join(' ')} ${W},${H}" fill="currentColor" opacity=".13"/><polyline points="${p.join(' ')}" fill="none" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>`;
}
function delta(a, b) { if (!b) return ''; const p = Math.round((a - b) / b * 100); return `<span class="de${p < 0 ? ' m' : ''}">${p > 0 ? '+' : ''}${p}%</span>`; }
function rysuj() {
  const D = S.dane; if (!D) return; const t = D.teraz, p = D.przed;
  const o = suma(t, 'w'), kupno = suma(t, 'z'), kasa = suma(t, 'k');
  const kup = D.kl.kup || 0, czat = D.kl.czat || 0, proc = n => o ? Math.min(100, n / o * 100) : 0, pas = n => `<div class="pr"><u style="width:${proc(n)}%"></u></div>`;
  $('kpi').innerHTML = [['Wejścia na stronę', lz(o), delta(o, suma(p, 'w')), mini(t.map(x => x.w), 's')], ['Kliknęli Kup', lz(kup), `<span>${lz(proc(kup))}% wejść</span>`, pas(kup)], ['Otworzyli czat z ceną', lz(czat), `<span>${lz(proc(czat))}% wejść</span>`, pas(czat)], ['Sprzedaż', zl(suma(t, 'p')), `<span>zamówienia: ${lz(kupno)}</span>`, mini(t.map(x => x.p), 'l')]].map(([a, b, c, d]) => `<article class="k kp"><h2>${a}</h2><b>${b}</b><p>${c}</p>${d}</article>`).join('');
  // skupienie na celu
  const cp = proc(kup), SE = 30; $('cel').setAttribute('aria-label', `${lz(cp)}% wejść kończy się kliknięciem Kup`);
  $('cel').innerHTML = Array.from({ length: SE }, (_, i) => { const a = Math.PI * (1 - (i + .5) / SE), c = Math.cos(a), s = Math.sin(a); return `<line x1="${110 + c * 72}" y1="${116 - s * 72}" x2="${110 + c * 102}" y2="${116 - s * 102}" stroke="${(i + .5) / SE * 100 <= cp ? 'var(--c)' : 'var(--h1)'}" stroke-width="6" stroke-linecap="round"/>`; }).join('') + `<text x="110" y="112" text-anchor="middle" font-size="46" font-weight="800" fill="var(--ink)">${lz(cp)}%</text>`;
  $('celo').textContent = Object.keys(D.kl).length ? 'tylu wchodzących klika Kup' : 'Liczniki ruszają razem z nową stroną.';
  const KL = [['Doszli do ceny', 'widzi-cene'], ['Kliknęli Kup', 'kup'], ['Otworzyli czat z ceną', 'czat'], ['Podali swoją cenę', null], ['Obejrzeli film', 'film'], ['Otworzyli teczkę', 'teczka'], ['Odwrócili obraz w galerii', 'galeria']];
  const ceny = Object.entries(D.kl).filter(([a]) => /^cena-\d+$/.test(a)).map(([a, v]) => [+a.slice(5), v]);
  $('kli').innerHTML = KL.map(([n, x]) => { const v = x ? D.kl[x] || 0 : ceny.reduce((s, c) => s + c[1], 0); return `<div><span>${n}</span><b>${lz(v)} <small>${lz(proc(v))}%</small></b><i><u style="width:${proc(v)}%;${v ? '' : 'min-width:0'}"></u></i></div>`; }).join('');
  const m = Math.max(1, ...t.map(x => x.w)), im = t.findIndex(x => x.w === m);
  $('slo').textContent = im >= 0 ? `najwięcej: ${lz(m)}, ${dzien(t[im].dz)}` : '';
  $('sl').innerHTML = t.map((x, i) => `<button type="button" class="${i === im ? 'mx' : ''}" data-i="${i}" aria-label="${esc(dzien(x.dz))}: ${x.w} wejść, ${x.z} zamówień"><i style="height:${(x.w / m * 84).toFixed(1)}%"></i></button>`).join('');
  $('slos').innerHTML = [0, Math.floor(t.length / 2), t.length - 1].filter(i => t[i]).map(i => `<span>${esc(dzien(t[i].dz))}</span>`).join('');
  $('lej').innerHTML = [['Weszli na stronę', o], ['Doszli do kasy', kasa], ['Kupili', kupno]].map(([a, v]) => `<div><span>${a}</span><b>${lz(v)}</b><i><u style="width:${o ? v / o * 100 : 0}%"></u></i></div>`).join('') + `<p style="color:var(--mut)">${kasa ? `Z kasy do zakupu: ${lz(kupno / kasa * 100)}%.` : 'W tym czasie nikt nie doszedł do kasy.'}</p>`;
  // godziny: 0 = poniedziałek
  const h = Array.from({ length: 7 }, () => Array(8).fill(0)); for (const r of D.godz) { const a = NUM_DNIA(+r.day_of_week), b = Math.floor(+r.hour_of_day / 3); if (h[a] && b >= 0 && b < 8) h[a][b] += +r.sessions; }
  const hm = Math.max(1, ...h.flat()), DN = ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'So', 'Nd']; let naj = [0, 0]; h.forEach((r, a) => r.forEach((v, b) => { if (v > h[naj[0]][naj[1]]) naj = [a, b]; }));
  $('heo').textContent = D.godz.length ? `najczęściej ${DN[naj[0]]} ${naj[1] * 3}–${naj[1] * 3 + 3}` : '';
  $('he').innerHTML = '<span></span>' + Array.from({ length: 8 }, (_, b) => `<span>${b * 3}</span>`).join('') + h.map((r, a) => `<span>${DN[a]}</span>` + r.map((v, b) => `<button type="button" data-h="${DN[a]} ${b * 3}–${b * 3 + 3}" data-v="${v}" aria-label="${DN[a]} ${b * 3}–${b * 3 + 3}: ${v} wejść" style="background:var(--h${v ? Math.max(1, Math.ceil(v / hm * 4)) : 0})"></button>`).join('')).join('');
  // źródła
  const ZN = [[/tiktok|^tt$/, 'TikTok'], [/instagram|^ig$/, 'Instagram'], [/youtube|^yt$/, 'YouTube'], [/google/, 'Google'], [/facebook|^fb$/, 'Facebook'], [/bing|duckduck|yahoo/, 'Inne wyszukiwarki']];
  const z = {}; for (const r of D.zr) { const n = [r.utm_source, r.referrer_name].map(x => String(x || '').trim().toLowerCase()).find(Boolean) || '', k = ZN.find(([w]) => w.test(n))?.[1] || (n ? 'Inne' : 'Bez podanego źródła'); z[k] = (z[k] || 0) + (+r.sessions || 0); }
  $('wsk').textContent = z['Bez podanego źródła'] ? 'TikTok nie podaje, skąd ktoś przyszedł. Wpisz w bio link protokolocaleni.online/?utm_source=tiktok, a panel rozpozna te wejścia.' : '';
  let L = Object.entries(z).sort((a, b) => b[1] - a[1]); if (L.length > 6) L = [...L.slice(0, 5), ['Pozostałe', L.slice(5).reduce((s, x) => s + x[1], 0)]];
  const zs = L.reduce((s, x) => s + x[1], 0) || 1, C = ['var(--h4)', 'var(--c)', 'var(--h3)', 'var(--h2)', 'var(--h1)', 'var(--s3)'], O = 2 * Math.PI * 46; let kat = 0;
  $('dn').innerHTML = L.map(([, v], i) => { const d = v / zs * O, s = `<circle cx="60" cy="60" r="46" fill="none" stroke="${C[i]}" stroke-width="18" stroke-dasharray="${Math.max(1, d - 2)} ${O}" stroke-dashoffset="${-kat}" transform="rotate(-90 60 60)"/>`; kat += d; return s; }).join('') + `<text x="60" y="64" text-anchor="middle" font-size="23" font-weight="800" fill="var(--ink)">${lz(zs === 1 && !L.length ? 0 : zs)}</text><text x="60" y="78" text-anchor="middle" font-size="10" fill="var(--mut)">wejść</text>`;
  $('dl').innerHTML = L.map(([n, v], i) => `<li><i style="background:${C[i]}"></i>${esc(n)}<b>${lz(v / zs * 100)}%</b></li>`).join('');
  lista();
}
const NUM_DNIA = d => d;
function lista() {
  const D = S.dane; if (!D) return; const all = D.oferty, nowe = all.filter(x => x.st === 'nowa').length;
  $('lnowe').hidden = !nowe; $('lnowe').textContent = nowe; $('osum').textContent = `${nowe} do odpowiedzi`;
  Q('#ot button').forEach(b => b.setAttribute('aria-pressed', b.dataset.s === S.st));
  const L = all.filter(x => (!S.st || x.st === S.st) && x.mail.toLowerCase().includes(S.q.toLowerCase()));
  $('ol').innerHTML = L.length ? L.map(x => `<div class="wi"><span class="aw" aria-hidden="true">${esc(x.mail[0] || '?').toUpperCase()}</span><p>${esc(x.mail || 'brak adresu')}<small>${esc(new Date(x.data).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }))}${x.czemu ? ' · ' + esc(x.czemu) : ''}</small></p><b>${zl(x.cena)}</b><span class="st ${x.kupil ? 'no' : x.st === 'nowa' ? '' : x.st}">${x.kupil ? 'Kupione' : { nowa: 'Czeka', ok: 'E-mail wysłany', zl: 'Odrzucona' }[x.st]}</span>${x.kupil ? '<span></span>' : `<button class="p${x.st === 'nowa' ? '' : ' g2'}" type="button" data-o="${esc(x.id)}">${x.st === 'nowa' ? 'Odpowiedz' : 'Zmień'}</button>`}</div>`).join('') : `<p class="pu"><b>${all.length ? 'Nic tu nie ma' : 'Jeszcze bez propozycji'}</b>${all.length ? 'Zmień zakładkę albo wyszukiwanie.' : 'Gdy ktoś napisze cenę na czacie strony, pojawi się tutaj.'}</p>`;
  const pc = []; for (const [a, v] of Object.entries(D.kl)) { const m = /^cena-(\d+)$/.exec(a); if (m) for (let i = 0; i < v; i++) pc.push(+m[1]); } const c = (pc.length ? pc : all.map(x => x.cena)).filter(Boolean).sort((a, b) => a - b), K = [[1, 9], [10, 19], [20, 29], [30, 39], [40, 49]], n = K.map(([a, b]) => c.filter(x => x >= a && x <= b).length), mx = Math.max(1, ...n);
  $('med').textContent = c.length ? `środkowa cena: ${zl(c[Math.floor((c.length - 1) / 2)])}` : '';
  $('ile').innerHTML = K.map(([a, b], i) => `<div><span>${a}–${b} zł</span><b>${n[i]}</b><i><u style="width:${n[i] / mx * 100}%;${n[i] ? '' : 'min-width:0'}"></u></i></div>`).join('') + `<p class="wsk">Kupione od ręki przez czat: <b>${lz(D.auto.reduce((s, x) => s + x.n, 0))}</b>. Ceny od 20 zł przyjmuje strona, niższe trafiają na listę obok.</p>`;
}
// ---- podpowiedzi na wykresach ----
function dymek(e, tekst, kont) { Q('.dy').forEach(x => x.remove()); if (!tekst) return; const r = e.getBoundingClientRect(), k = kont.getBoundingClientRect(), d = document.createElement('div'); d.className = 'dy'; const b = document.createElement('b'); b.textContent = tekst[0]; d.append(b, tekst[1]); kont.style.position = 'relative'; kont.append(d); const s = d.offsetWidth / 2, i = e.querySelector('i')?.getBoundingClientRect() || r; d.style.left = Math.min(k.width - s, Math.max(s, r.left - k.left + r.width / 2)) + 'px'; d.style.top = i.top - k.top - 8 + 'px'; }
for (const z of ['pointerover', 'focusin']) { $('sl').addEventListener(z, e => { const b = e.target.closest('[data-i]'); if (!b) return; const x = S.dane.teraz[b.dataset.i]; dymek(b, [`${lz(x.w)} wejść`, `${dzien(x.dz)}, zamówienia: ${x.z}`], $('sl')); }); $('he').addEventListener(z, e => { const b = e.target.closest('[data-h]'); if (b) dymek(b, [`${b.dataset.v} wejść`, b.dataset.h], $('he')); }); }
for (const i of ['sl', 'he']) $(i).addEventListener('pointerleave', () => dymek());

// ---- odpowiedź na propozycję ----
const tresc = c => `Cześć!\n\nPrzyjmujemy Twoją propozycję: Warsztat Grozy za ${zl(c)}. Kliknij przycisk w tym e-mailu, zapłać i od razu pobierz paczkę.\n\nPłacąc, prosisz o natychmiastowe udostępnienie treści cyfrowej i przyjmujesz do wiadomości, że po jej udostępnieniu tracisz prawo odstąpienia od umowy.\n\nDo pracy potrzebujesz telefonu lub komputera i płatnego planu narzędzia AI (osobno).\n\nProtokół Ocaleni`;
function arkusz() { const x = S.oferta; $('akto').textContent = `${x.mail} proponuje ${zl(x.cena)}`; $('acyt').hidden = !x.czemu; $('acyt').textContent = x.czemu ? '„' + x.czemu + '”' : ''; $('ace').textContent = zl(S.cena); $('amsg').textContent = S.cena === x.cena ? tresc(S.cena) : tresc(S.cena).replace('Przyjmujemy Twoją propozycję: Warsztat Grozy za', 'Dziękujemy za propozycję. Możemy sprzedać Ci Warsztat Grozy za'); $('atak').textContent = S.trwa ? 'Wysyłam…' : `Wyślij link za ${zl(S.cena)}`; $('anie').hidden = x.st === 'zl'; for (const i of ['atak', 'anie', 'am', 'ap']) $(i).disabled = S.trwa; }
const blad = t => { $('abl').hidden = !t; $('abl').textContent = t || ''; };
$('ol').addEventListener('click', e => { const b = e.target.closest('[data-o]'); if (!b) return; S.oferta = S.dane.oferty.find(x => x.id === b.dataset.o); S.cena = S.oferta.cena || 15; blad(); arkusz(); $('ark').showModal(); });
$('am').onclick = () => { S.cena = Math.max(5, S.cena - 1); arkusz(); }; $('ap').onclick = () => { S.cena = Math.min(200, S.cena + 1); arkusz(); };
$('arkx').onclick = () => $('ark').close(); $('ark').addEventListener('click', e => { if (e.target === $('ark')) $('ark').close(); });
async function zapisz(query, variables, pole) { const r = pay(await mcp.callTool(SKLEP, 'graphql_mutation', { query, variables })); const w = r?.[pole]; if (!w) throw new Error('Sklep nie potwierdził zapisu.'); if (w.userErrors?.length) throw new Error(w.userErrors.map(u => u.message).join(' ')); return w; }
const taguj = (id, tags) => zapisz('mutation($id:ID!,$tags:[String!]!){tagsAdd(id:$id,tags:$tags){userErrors{message}}}', { id, tags }, 'tagsAdd');
const odtaguj = (id, tags) => zapisz('mutation($id:ID!,$tags:[String!]!){tagsRemove(id:$id,tags:$tags){userErrors{message}}}', { id, tags }, 'tagsRemove');
const znak = t => { $('to').textContent = t; $('to').hidden = false; clearTimeout(znak.t); znak.t = setTimeout(() => $('to').hidden = true, 5000); };
async function wykonaj(f) { if (S.trwa) return; if (!mcp) return blad('Panel nie ma teraz połączenia ze sklepem.'); S.trwa = true; blad(); arkusz(); try { await f(); $('ark').close(); lista(); } catch (e) { blad(komunikat(e)); } finally { S.trwa = false; arkusz(); } }
$('atak').onclick = () => wykonaj(async () => {
  const x = S.oferta, c = S.cena; let id = x.gotowy?.cena === c ? x.gotowy.id : null;
  if (!id) { const r = await zapisz('mutation($i:DraftOrderInput!){draftOrderCreate(input:$i){draftOrder{id invoiceUrl} userErrors{message}}}', { i: { email: x.mail, purchasingEntity: { customerId: x.id }, tags: ['oferta'], note: 'Propozycja ceny z czatu na stronie', lineItems: [{ variantId: WARIANT, quantity: 1, priceOverride: { amount: String(c), currencyCode: 'PLN' } }] } }, 'draftOrderCreate'); id = r.draftOrder.id; x.gotowy = { id, cena: c }; }
  await zapisz('mutation($id:ID!,$e:EmailInput){draftOrderInvoiceSend(id:$id,email:$e){draftOrder{id} userErrors{message}}}', { id, e: { to: x.mail, subject: `Warsztat Grozy za ${zl(c)}. Twój link do zakupu`, customMessage: $('amsg').textContent } }, 'draftOrderInvoiceSend');
  x.st = 'ok'; znak('Wysłane. Link do zakupu poszedł na e-mail.');
  try { await taguj(x.id, ['oferta-przyjeta']); await odtaguj(x.id, ['oferta-odrzucona']); } catch { /* e-mail już wysłany, status i tak wynika z zamówienia */ }
});
$('anie').onclick = () => wykonaj(async () => { await taguj(S.oferta.id, ['oferta-odrzucona']); S.oferta.st = 'zl'; znak('Propozycja odrzucona.'); });

// ---- połączenie ----
function komunikat(e) { const k = e?.code || ''; return { server_not_connected: 'Połącz Shopify w ustawieniach Claude (Konektory), a potem odśwież panel.', permission_denied: 'Panel nie dostał zgody na dostęp do sklepu.', rate_limited: 'Za dużo zapytań naraz. Spróbuj za minutę.' }[k] || 'Sklep odpowiedział błędem: ' + (e?.message || k || 'nieznany'); }
const info = t => { $('inf').hidden = !t; $('inf').textContent = t || ''; };
function wczytaj() {
  if (!mcp) return; try { stop?.(); } catch { } const n = S.dni; $('odsw').classList.add('kr'); $('w').classList.toggle('lad', !S.dane);
  const u = mcp.watchTool(SKLEP, 'graphql_query', { query: zapytanie(n) }, ev => {
    $('odsw').classList.remove('kr'); if (n !== S.dni) return;
    if (ev.type === 'data') { try { S.dane = uloz(pay(ev.result), n); info(); $('w').classList.remove('lad'); const k = ev.result?.cache?.storedAt; $('sw').textContent = 'Dane ze sklepu, ' + new Date(k || Date.now()).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }); if (!S.trwa) rysuj(); } catch (e) { info(komunikat(e)); } }
    else if (ev.type === 'error') { info(komunikat(ev.error)); if (/denied|not_connected/.test(ev.error?.code || '')) { S.dane = null; $('kpi').textContent = ''; $('ol').textContent = ''; } $('sw').textContent = 'Brak danych ze sklepu'; }
  }, { refetchInterval: 300000 });
  stop = typeof u === 'function' ? u : () => (u?.stop || u?.unsubscribe || u?.close)?.call(u);
}
// ---- widoki, zakres, motyw ----
function widok(v) { S.widok = v; $('tyt').textContent = { start: 'Pulpit', oferty: 'Propozycje cenowe', ruch: 'Ruch na stronie' }[v]; Q('[data-w]').forEach(b => b.setAttribute('aria-current', b.dataset.w === v)); Q('[data-v]').forEach(x => x.hidden = !x.dataset.v.split(' ').includes(v)); $('zak').hidden = v === 'oferty'; }
Q('[data-w]').forEach(b => b.onclick = () => { location.hash = b.dataset.w; widok(b.dataset.w); scrollTo(0, 0); });
const zh = () => { const h = location.hash.slice(1); if (['start', 'oferty', 'ruch'].includes(h)) widok(h); }; addEventListener('hashchange', zh);
const zakres = () => Q('#zak button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.d === S.dni));
Q('#zak button').forEach(b => b.onclick = () => { S.dni = +b.dataset.d; pam('dni', S.dni); zakres(); wczytaj(); });
Q('#ot button').forEach(b => b.onclick = () => { S.st = b.dataset.s; lista(); }); $('szukaj').oninput = e => { S.q = e.target.value; lista(); }; $('odsw').onclick = wczytaj;
const ikona = () => $('moti').setAttribute('d', document.documentElement.dataset.theme === 'dark' ? 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500L19 19M19 5l-1.500 1.500M6.500 17.500L5 19' : 'M20 14A8 8 0 1 1 10 4a6.500 6.500 0 0 0 10 10z');
if (pam('motyw')) document.documentElement.dataset.theme = pam('motyw'); $('mot').onclick = () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; pam('motyw', t); ikona(); }; new MutationObserver(ikona).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
ikona(); zakres(); widok('start'); zh();
(async () => { try { mcp = await window.claude?.use('mcp'); } catch { mcp = null; } if (!mcp) { $('sw').textContent = 'Brak połączenia ze sklepem'; info('Otwórz panel na claude.ai na swoim koncie i zezwól mu na dostęp do Shopify.'); return; } wczytaj(); })();
}
