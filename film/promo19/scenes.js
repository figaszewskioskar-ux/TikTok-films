// Story: sklep protokolocaleni.online – Warsztat Grozy (jak robimy legendy grozy), link w bio.
window.EP = {
  badge: 'SKLEP',
  loop: false,
  vignette: .5,
  hideHud: () => true,
  images: { shop: 'promo19/sklep.jpg', prof: 'promo19/profil.jpg', g1: 'promo19/grid_blok.jpg', g2: 'promo19/grid_legendy.jpg', m1: 'promo19/m_MOMO.jpg', m2: 'promo19/m_KLAUN_Z_KOSZALINA.jpg', m3: 'promo19/m_ZIELONA_NOC.jpg', m4: 'promo19/m_PAN_BEZ_TWARZY.jpg', p1: 'promo19/wg-01.png', p2: 'promo19/wg-02.png', p3: 'promo19/wg-03.png', p4: 'promo19/wg-04.png' },
  cues(add) { add(0.1, 'stab'); add(3.6, 'whoosh'); add(5.4, 'notif'); add(9.0, 'whoosh'); add(10.6, 'tap'); add(14.6, 'whoosh'); add(19.0, 'notif'); },
};
const S = [];
function scene(o) { S.push(o); return o; }
function sign(c, lt, l1, l2, y, col = '#D7263D') {
  const sp = prog(lt, 0.1, 0.35); if (sp <= 0) return;
  c.save(); c.translate(540, y); const s = back(sp); c.scale(s, s); c.rotate(-0.02);
  c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; fillRR(c, -440, l2 ? -110 : -70, 880, l2 ? 220 : 140, 24, col); c.shadowColor = 'transparent';
  if (l2) { txt(c, l1, 0, -40, 78, '#FFFFFF', 900); txt(c, l2, 0, 50, 78, '#FFFFFF', 900); } else txt(c, l1, 0, 4, 84, '#FFFFFF', 900); c.restore();
}
function pill(c, lt, t, y, t0, bg = '#FFD23F', fg = '#14161B', sz = 44) { const a = back(clamp((lt - t0) / .35)); if (a <= 0) return; c.save(); c.translate(540, y); c.scale(a, a); c.font = `900 ${sz}px ${FONT}`; const w = c.measureText(t).width + 80; fillRR(c, -w / 2, -sz * .85, w, sz * 1.7, sz * .85, bg); txt(c, t, 0, 2, sz, fg, 900); c.restore(); }
function page(c, k, x, y, w, rot, a = 1) { const im = (window.IMGS || {})[k]; if (!im || !im.naturalWidth) return; const h = w * im.naturalHeight / im.naturalWidth; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(rot); c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 40; c.fillStyle = '#fff'; c.fillRect(-w / 2, -h / 2, w, h); c.shadowColor = 'transparent'; c.drawImage(im, -w / 2, -h / 2, w, h); c.restore(); }
function dark(c) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const g = c.createRadialGradient(540, 820, 60, 540, 820, 900); g.addColorStop(0, 'rgba(215,38,61,.18)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
function chips(c, lt, items, y0, t0) { items.forEach(([t, st], i) => { if (lt > t0 + i * .3) label(c, t, 540, y0 + i * 112, st, 48, lt - t0 - i * .3, 9); }); }

// 1. HAK
scene({
  name: 'hak', start: 0, end: 3.6,
  draw(c, lt) {
    c.fillStyle = '#07080C'; c.fillRect(0, 0, W, H);
    [['m1', 250, 1080, -.08], ['m2', 830, 1060, .07], ['m3', 300, 1560, .05], ['m4', 790, 1540, -.06]].forEach(([k, x, y, r], i) => { const a = eout(clamp((lt - .15 - i * .18) / .4)); page(c, k, x, y + (1 - a) * 90, 400, r + Math.sin(lt * 1.3 + i) * .01, a); });
    c.fillStyle = 'rgba(7,8,12,.25)'; c.fillRect(0, 0, W, H);
    sign(c, lt, 'CHCESZ ROBIĆ', 'LEGENDY GROZY?', 380);
    pill(c, lt, 'SKLEP PROTOKÓŁ OCALENI', 600, .7);
  },
});

function shotR(c, k, x, y, w, h, fromY, rot = 0, a = 1) { const im = (window.IMGS || {})[k]; if (!im || !im.naturalWidth) return; const s = w / im.naturalWidth; c.save(); c.globalAlpha = a; c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 40; fillRR(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 34, '#111'); c.shadowColor = 'transparent'; c.beginPath(); rr(c, -w / 2, -h / 2, w, h, 24); c.clip(); c.drawImage(im, 0, fromY / s, im.naturalWidth, h / s, -w / 2, -h / 2, w, h); c.restore(); }
function stat(c, lt, t0, x, y, big, small, col = '#FFFFFF') { const a = back(clamp((lt - t0) / .35)); if (a <= 0) return; c.save(); c.translate(x, y); c.scale(a, a); fillRR(c, -230, -95, 460, 190, 26, 'rgba(20,22,30,.92)'); c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 3; rr(c, -230, -95, 460, 190, 26); c.stroke(); txt(c, big, 0, -18, 78, col, 900); txt(c, small, 0, 52, 32, '#C9CDD2', 800); c.restore(); }
// 2. WYNIKI KANAŁU (prawdziwe liczby z profilu, 29.11.2026)
scene({
  name: 'wyniki', start: 3.6, end: 9.0,
  draw(c, lt) {
    dark(c);
    const k = lt < 2.6 ? 'g1' : 'g2'; shotR(c, k, 150, 330, 780, 940, Math.min(lt, 2.6) * 60 % 400, -.02, eout(clamp(lt / .4)));
    c.fillStyle = 'rgba(7,8,12,.35)'; c.fillRect(0, 0, W, H);
    sign(c, lt, 'MNIEJ NIŻ', 'MIESIĄC TEMU', 230, '#D7263D');
    pill(c, lt, 'ZACZĘLIŚMY 6 LISTOPADA', 440, .5);
    stat(c, lt, 1.0, 300, 1340, '940 TYS.', 'wyświetleń 1 filmu', '#FFD23F');
    stat(c, lt, 1.5, 780, 1340, '7 000+', 'obserwujących');
    stat(c, lt, 2.0, 300, 1560, '102 TYS.', 'polubień');
    stat(c, lt, 2.5, 780, 1560, '2,5 MLN', 'wyświetleń razem');
  },
});
// 4. WSPÓŁPRACE
scene({
  name: 'wspolprace', start: 14.6, end: 19.0,
  draw(c, lt) {
    dark(c);
    sign(c, lt, 'ZASIĘGI', '= WSPÓŁPRACE', 260, '#1E8E5A');
    shotR(c, 'prof', 160, 470, 760, 600, 0, .015, eout(clamp((lt - .3) / .4)));
    chips(c, lt, [['💸 REKLAMY I LOKOWANIA', 'dark'], ['🤝 WSPÓŁPRACE Z MARKAMI', 'dark'], ['🛍️ WŁASNY SKLEP', 'dark']], 1200, .9);
    if (lt > 2.2) txt(c, 'Wyniki zależą od Ciebie – nie gwarantujemy wyświetleń ani zarobków.', 540, 1560, 26, 'rgba(220,220,230,.75)', 700);
  },
});
// 2. WARSZTAT GROZY
scene({
  name: 'warsztat', start: 9.0, end: 14.6,
  draw(c, lt) {
    dark(c);
    sign(c, lt, 'WARSZTAT GROZY', null, 250);
    const p = (k, i, x, y, r) => { const a = eout(clamp((lt - .3 - i * .25) / .45)); page(c, k, x, y + (1 - a) * 120, 430, r, a); };
    p('p2', 1, 330, 780, -.09); p('p3', 2, 760, 800, .08); p('p1', 0, 540, 760, -.01);
    chips(c, lt, [['📕 PORADNIK PDF · 17 STRON', 'dark'], ['🎬 ROZBIÓRKA „BABA JAGA”', 'dark'], ['🔊 5 DŹWIĘKÓW + SILNIK ANIMACJI', 'dark']], 1180, 1.2);
    if (lt > 2.6) label(c, '99,99 ZŁ', 540, 1500, 'red', 70, lt - 2.6, 9);
  },
});
// 5. LINK W BIO – telefon ze sklepem, kliknięcie „Dodaj do koszyka”, powiadomienie, konfetti
function hand(c, x, y, s = 1, press = 0) { c.save(); c.translate(x, y); c.scale(s * (1 - press * .08), s * (1 - press * .08)); c.fillStyle = '#F2C7A8'; c.strokeStyle = '#3A2418'; c.lineWidth = 5; c.beginPath(); c.moveTo(-14, 0); c.quadraticCurveTo(-16, -60, 0, -64); c.quadraticCurveTo(16, -60, 14, 0); c.lineTo(14, 40); c.quadraticCurveTo(50, 30, 56, 70); c.quadraticCurveTo(60, 150, 10, 170); c.lineTo(-40, 170); c.quadraticCurveTo(-70, 120, -54, 60); c.quadraticCurveTo(-40, 30, -14, 40); c.closePath(); c.fill(); c.stroke(); c.restore(); }
scene({
  name: 'cta', start: 19.0, end: 23.4,
  draw(c, lt) {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#120A14'); g.addColorStop(1, '#05060A'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    c.save(); c.globalCompositeOperation = 'lighter'; const sw = ((lt * .5) % 1) * 2200 - 600; const lg = c.createLinearGradient(sw - 200, 0, sw + 200, 400); lg.addColorStop(0, 'rgba(255,60,80,0)'); lg.addColorStop(.5, 'rgba(255,60,80,.14)'); lg.addColorStop(1, 'rgba(255,60,80,0)'); c.fillStyle = lg; c.fillRect(0, 0, W, H);
    for (let k = 0; k < 36; k++) { const x = hash(k) * W + Math.sin(lt + k) * 20, y = H - ((hash(k + 3) * H + lt * (60 + hash(k + 5) * 120)) % H); circ(c, x, y, 2 + hash(k + 7) * 3, `rgba(255,${120 + hash(k) * 80 | 0},90,.5)`); } c.restore();
    // tytuł
    const t1 = back(clamp(lt / .35)), t2 = back(clamp((lt - .2) / .35)); c.save(); c.translate(540, 220); c.scale(t1, t1); txt(c, 'PLIK OD RAZU', 0, 0, 92, '#FFFFFF', 900); c.restore(); c.save(); c.translate(540, 320); c.scale(t2, t2); txt(c, 'PO PŁATNOŚCI', 0, 0, 92, '#FFD23F', 900); c.restore();
    // telefon ze stroną sklepu
    const im = (window.IMGS || {}).shop, pg = (window.IMGS || {}).p1; const px = 250, py = 420, pw = 580, ph = 1080, sc = pw / 780; const scroll = 120 + eout(clamp((lt - .2) / 1.0)) * 280;
    const ph0 = eout(clamp(lt / .5)); c.save(); c.translate(540, 960 + (1 - ph0) * 200); c.rotate(-.04 + Math.sin(lt * 1.3) * .006); c.translate(-540, -960);
    c.shadowColor = 'rgba(0,0,0,.8)'; c.shadowBlur = 60; fillRR(c, px - 22, py - 22, pw + 44, ph + 44, 70, '#16181E'); c.shadowColor = 'transparent'; fillRR(c, px - 14, py - 14, pw + 28, ph + 28, 62, '#2A2D36');
    c.save(); c.beginPath(); rr(c, px, py, pw, ph, 50); c.clip(); c.fillStyle = '#000'; c.fillRect(px, py, pw, ph);
    if (im && im.naturalWidth) { c.drawImage(im, 0, scroll, 780, ph / sc, px, py, pw, ph); }
    if (pg && pg.naturalWidth) { const iy = py + (350 - scroll) * sc; fillRR(c, px + 40 * sc, iy, 700 * sc, 740 * sc, 26, '#0A0A0C'); const w2 = 380 * sc, h2 = w2 * pg.naturalHeight / pg.naturalWidth; c.drawImage(pg, px + pw / 2 - w2 / 2, iy + 370 * sc - h2 / 2, w2, h2); }
    const by = py + (1440 - scroll) * sc, press = lt > 1.55 && lt < 1.8 ? 1 : 0; if (press) { c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(px + 40 * sc, by, 700 * sc, 100 * sc); }
    if (lt > 1.55) { const rp = clamp((lt - 1.55) / .5); c.strokeStyle = `rgba(255,255,255,${.8 * (1 - rp)})`; c.lineWidth = 6; c.beginPath(); c.arc(540, by + 50 * sc, 20 + rp * 160, 0, 7); c.stroke(); }
    // powiadomienie
    if (lt > 1.9) { const tp = eout(clamp((lt - 1.9) / .35)); c.save(); c.translate(0, (1 - tp) * -140); fillRR(c, px + 24, py + 30, pw - 48, 130, 30, 'rgba(240,250,244,.97)'); circ(c, px + 90, py + 95, 34, '#2EBD6B'); txt(c, '✓', px + 90, py + 97, 40, '#FFFFFF', 900); c.textAlign = 'left'; c.font = `900 30px ${FONT}`; c.fillStyle = '#14161B'; c.fillText('Zamówienie opłacone', px + 140, py + 82); c.font = `700 24px ${FONT}`; c.fillStyle = '#5A6070'; c.fillText('Warsztat Grozy · link ZIP w mailu', px + 140, py + 122); c.textAlign = 'center'; c.restore(); }
    c.restore();
    c.restore();
    // ręka z palcem
    if (lt > .9 && lt < 2.3) { const hp = eout(clamp((lt - .9) / .6)); const hx = lerp(980, 560, hp), hy = lerp(1500, by + 70 * sc + 64, hp); hand(c, hx, hy, 1.1, press); }
    // konfetti
    if (lt > 1.9) { const cp = lt - 1.9; for (let k = 0; k < 70; k++) { const a = hash(k) * Math.PI * 2, v = 380 + hash(k + 1) * 520, x = 540 + Math.cos(a) * v * cp, y = 900 + Math.sin(a) * v * cp + 600 * cp * cp; c.save(); c.translate(x, y); c.rotate(cp * 8 + k); c.fillStyle = ['#FFD23F', '#D7263D', '#2EBD6B', '#4A8AF0', '#FFFFFF'][k % 5]; c.globalAlpha = clamp(1.6 - cp); c.fillRect(-9, -5, 18, 10); c.restore(); } }
    // adres i LINK W BIO ze skaczącą strzałką
    if (lt > 2.3) { const a = back(clamp((lt - 2.3) / .35)), pul = 1 + Math.sin(lt * 7) * .03; c.save(); c.translate(540, 1610); c.scale(a * pul, a * pul); c.shadowColor = 'rgba(255,255,255,.35)'; c.shadowBlur = 30; fillRR(c, -400, -60, 800, 120, 60, '#FFFFFF'); c.shadowColor = 'transparent'; txt(c, 'protokolocaleni.online', 0, 2, 52, '#14161B', 900); c.restore(); }
    if (lt > 2.6) { const a = back(clamp((lt - 2.6) / .35)), bob = Math.sin(lt * 9) * 12; c.save(); c.translate(540, 1745); c.scale(a, a); fillRR(c, -230, -50, 460, 100, 50, '#D7263D'); txt(c, 'LINK W BIO', -20, 4, 50, '#FFFFFF', 900); c.fillStyle = '#FFFFFF'; c.beginPath(); c.moveTo(170, -24 + bob); c.lineTo(198, 8 + bob); c.lineTo(182, 8 + bob); c.lineTo(182, 30 + bob); c.lineTo(158, 30 + bob); c.lineTo(158, 8 + bob); c.lineTo(142, 8 + bob); c.closePath(); c.fill(); c.restore(); }
  },
});
