// Story: sklep protokolocaleni.online – Warsztat Grozy i Protokół 72h, link w bio.
window.EP = {
  badge: 'SKLEP',
  loop: false,
  vignette: .5,
  hideHud: () => true,
  images: { m1: 'promo19/m_MOMO.jpg', m2: 'promo19/m_KLAUN_Z_KOSZALINA.jpg', m3: 'promo19/m_ZIELONA_NOC.jpg', m4: 'promo19/m_PAN_BEZ_TWARZY.jpg', p1: 'promo19/wg-01.png', p2: 'promo19/wg-02.png', p3: 'promo19/wg-03.png', p4: 'promo19/wg-04.png' },
  cues(add) { add(0.1, 'stab'); add(3.6, 'whoosh'); add(5.2, 'tap'); add(9.2, 'whoosh'); add(13.6, 'notif'); },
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
    sign(c, lt, 'CHCESZ ROBIĆ', 'TAKIE FILMY?', 380);
    pill(c, lt, 'SKLEP PROTOKÓŁ OCALENI', 600, .7);
  },
});
// 2. WARSZTAT GROZY
scene({
  name: 'warsztat', start: 3.6, end: 9.2,
  draw(c, lt) {
    dark(c);
    sign(c, lt, 'WARSZTAT GROZY', null, 250);
    const p = (k, i, x, y, r) => { const a = eout(clamp((lt - .3 - i * .25) / .45)); page(c, k, x, y + (1 - a) * 120, 430, r, a); };
    p('p2', 1, 330, 780, -.09); p('p3', 2, 760, 800, .08); p('p1', 0, 540, 760, -.01);
    chips(c, lt, [['📕 PORADNIK PDF · 17 STRON', 'dark'], ['🎬 ROZBIÓRKA „BABA JAGA”', 'dark'], ['🔊 5 DŹWIĘKÓW + SILNIK ANIMACJI', 'dark']], 1180, 1.2);
    if (lt > 2.6) label(c, '99,99 ZŁ', 540, 1500, 'red', 70, lt - 2.6, 9);
  },
});
// 3. PROTOKÓŁ 72H
scene({
  name: 'protokol', start: 9.2, end: 13.6,
  draw(c, lt) {
    dark(c);
    sign(c, lt, 'PROTOKÓŁ 72H', null, 250, '#1F6FB2');
    const a = eout(clamp((lt - .3) / .45)); c.save(); c.globalAlpha = a; c.translate(540, 760 + (1 - a) * 100); c.rotate(-.03);
    c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 40; fillRR(c, -260, -330, 520, 660, 14, '#14213A'); c.shadowColor = 'transparent';
    fillRR(c, -260, -330, 520, 110, 14, '#D7263D'); txt(c, 'PORADNIK PDF', 0, -272, 40, '#FFFFFF', 900);
    txt(c, '72H', 0, -110, 150, '#FFD23F', 900); txt(c, 'bez prądu, wody', 0, 20, 40, '#FFFFFF', 800); txt(c, 'i łączności', 0, 70, 40, '#FFFFFF', 800);
    ['✓ plecak ewakuacyjny', '✓ lista zakupów', '✓ plan rodzinny'].forEach((t, i) => txt(c, t, 0, 160 + i * 52, 34, '#9FD8A8', 800)); c.restore();
    chips(c, lt, [['24 STRONY · 6 ROZDZIAŁÓW', 'dark'], ['KARTA DO PORTFELA', 'dark']], 1220, 1.0);
    if (lt > 2.0) label(c, '9,99 ZŁ', 540, 1460, 'red', 70, lt - 2.0, 9);
  },
});
// 4. LINK W BIO
scene({
  name: 'cta', start: 13.6, end: 18.0,
  draw(c, lt) {
    blockBg(c, lt, { night: true }); c.fillStyle = 'rgba(7,9,16,.5)'; c.fillRect(0, 0, W, H);
    txt(c, 'PLIK OD RAZU', 540, 330, 92, '#FFFFFF', 900); txt(c, 'PO PŁATNOŚCI', 540, 430, 92, '#FFD23F', 900);
    const a = back(clamp((lt - .3) / .35)); c.save(); c.translate(540, 600); c.scale(a, a); fillRR(c, -420, -64, 840, 128, 64, '#FFFFFF'); txt(c, 'protokolocaleni.online', 0, 2, 54, '#14161B', 900); c.restore();
    if (lt > 1.2) label(c, 'LINK W BIO 👆', 540, 780, 'red', 64, lt - 1.2, 9);
    person(c, 'ola', 820, 1720, 1.6, { t: lt, phone: 2, aR: 2.2, mouth: 'smile' });
    person(c, 'kuba', 260, 1720, 1.6, { t: lt, aR: 2.5 + Math.sin(lt * 9) * .2, mouth: 'smile' });
  },
});
