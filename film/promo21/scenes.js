// Story/reklama: Warsztat Grozy – otwarcie jak zwiastun (ujęcia z naszych filmów nakładane w montażu), potem kanał, metoda, zawartość, cena 99 zł do 24.12 (od 25.12: 200 zł), CTA.
window.EP = {
  badge: '', loop: false, vignette: .35, hideHud: () => true, captions: true, capY: 1660,
  hl: ['milion', 'claude', 'warsztacie', 'grozy', 'dziewięćdziesiąt', 'dziewięć', 'dwieście', 'bio'],
  images: { av: 'promo21/awatar.png', shop: 'promo21/sklep.jpg', m1: 'promo21/m_GRYGLICKI.jpg', m2: 'promo21/m_JEFF_THE_KILLER.jpg', m3: 'promo21/m_BIALY_BUS.jpg', m4: 'promo21/m_LIST_DO_MIKOLAJA.jpg' },
  cues(add) { [[0.05, 'stab'], [7.0, 'whoosh'], [11.6, 'whoosh'], [16.6, 'whoosh'], [21.8, 'whoosh'], [22.1, 'notif'], [27.4, 'whoosh'], [29.4, 'tap']].forEach(([t, k]) => add(t, k)); },
};
const S = []; function scene(o) { S.push(o); return o; }
const ACC = '#D4FF3A', YEL = '#FFE600', BG = '#0C0C0E', CARD = '#16161A', CARD2 = '#1E1E24', MUT = '#9C9CA6';
function bg(c, lt, glow = 'rgba(212,255,58,.10)') { c.fillStyle = BG; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 360, 40, 540, 360, 900); g.addColorStop(0, glow); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  const r = c.createRadialGradient(540, 1700, 20, 540, 1700, 800); r.addColorStop(0, 'rgba(255,40,60,.10)'); r.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = r; c.fillRect(0, 0, W, H); c.restore();
  c.strokeStyle = 'rgba(255,255,255,.035)'; c.lineWidth = 2; for (let x = 0; x <= W; x += 90) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } for (let y = (lt * 40) % 90; y <= H; y += 90) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  for (let k = 0; k < 40; k++) { const x = hash(k + 3) * W, y = ((hash(k + 4) * H) - lt * (20 + hash(k) * 40) + H) % H; circ(c, x, y, 1.5 + hash(k + 5) * 2, `rgba(212,255,58,${.12 + hash(k + 6) * .2})`); } }
function kick(c, lt, t0, s, y = 300, col = ACC) { const p = clamp((lt - t0) / .35); if (p <= 0) return; c.save(); c.globalAlpha = p; c.font = '700 34px "JetBrains Mono", monospace'; c.textAlign = 'center'; c.fillStyle = col; const sp = 6; let w = c.measureText(s).width + sp * s.length; let x = 540 - w / 2; for (const ch of s) { c.textAlign = 'left'; c.fillText(ch, x, y); x += c.measureText(ch).width + sp; } c.restore(); }
function head(c, lt, t0, lines, y, size = 112) { lines.forEach((l, i) => { const p = eout(clamp((lt - t0 - i * .12) / .45)); if (p <= 0) return; c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40); txt(c, l[0], 540, y + i * size * 1.02, size, l[1] || '#F5F5F7', 900); c.restore(); }); }
function card(c, x, y, w, h, r = 34, col = CARD) { c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 40; fillRR(c, x, y, w, h, r, col); c.restore(); c.strokeStyle = 'rgba(255,255,255,.08)'; c.lineWidth = 2; rr(c, x, y, w, h, r); c.stroke(); }
function pic(c, k, x, y, w, rot = 0, a = 1, rad = 26) { const im = (window.IMGS || {})[k]; if (!im || !im.naturalWidth) return; const h = w * im.naturalHeight / im.naturalWidth; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(rot); c.shadowColor = 'rgba(0,0,0,.75)'; c.shadowBlur = 50; c.beginPath(); rr(c, -w / 2, -h / 2, w, h, rad); c.fillStyle = '#000'; c.fill(); c.shadowColor = 'transparent'; c.clip(); c.drawImage(im, -w / 2, -h / 2, w, h); c.restore(); }
function btn(c, lt, t0, x, y, w, h, label, col = YEL, tc = '#0C0C0E', size = 54) { const p = back(clamp((lt - t0) / .4)); if (p <= 0) return; const pul = 1 + Math.sin(lt * 6) * .025; c.save(); c.translate(x, y); c.scale(p * pul, p * pul); c.save(); c.shadowColor = col; c.shadowBlur = 50; fillRR(c, -w / 2, -h / 2, w, h, h / 2, col); c.restore(); txt(c, label, 0, 4, size, tc, 900); c.restore(); }
function chips(c, lt, x, y, parts, size = 64) { const w = size * 1.5; let total = parts.length * (w + size * .7); let cx = x - total / 2; parts.forEach(([v, u]) => { fillRR(c, cx, y - size * .75, w, size * 1.5, 18, '#0C0C0E'); c.strokeStyle = 'rgba(212,255,58,.35)'; c.lineWidth = 3; rr(c, cx, y - size * .75, w, size * 1.5, 18); c.stroke(); txt(c, v, cx + w / 2, y + 4, size, ACC, 800); txt(c, u, cx + w + size * .32, y + 8, size * .5, MUT, 800); cx += w + size * .7; }); }
function finger(c, x, y, press) { c.save(); c.translate(x, y); c.scale(1 - press * .08, 1 - press * .08); c.fillStyle = '#F2D0B6'; c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-26, 0); c.lineTo(-26, -120); c.quadraticCurveTo(0, -160, 26, -120); c.lineTo(26, 0); c.quadraticCurveTo(70, 10, 80, 90); c.lineTo(80, 200); c.lineTo(-90, 200); c.lineTo(-90, 60); c.quadraticCurveTo(-80, 10, -26, 0); c.fill(); c.stroke(); c.restore(); if (press > .5) { c.save(); c.strokeStyle = `rgba(255,230,0,${1.4 - press})`; c.lineWidth = 6; c.beginPath(); c.arc(x, y - 150, 60 + press * 60, 0, 7); c.stroke(); c.restore(); } }
// 0. ZWIASTUN – tło czarne, w montażu nakładamy ujęcia z filmów
scene({ name: 'intro', start: 0, end: 7.0, draw(c, lt) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); } });
// 1. KANAŁ
scene({ name: 'kanal', start: 7.0, end: 11.6, draw(c, lt) { bg(c, lt);
  kick(c, lt, .1, 'NASZ KANAŁ', 330);
  const a = back(clamp((lt - .2) / .5)); if (a > 0) { c.save(); c.translate(540, 580); c.scale(a, a); c.save(); c.shadowColor = ACC; c.shadowBlur = 60; circ(c, 0, 0, 170, ACC); c.restore(); c.save(); c.beginPath(); c.arc(0, 0, 160, 0, 7); c.clip(); const im = (window.IMGS || {}).av; if (im && im.naturalWidth) c.drawImage(im, -160, -160, 320, 320); c.restore(); c.restore(); }
  head(c, lt, .5, [['@protokolocaleni']], 840, 76);
  [['8 000+', 'obserwujących'], ['1 mln+', 'wyświetleń rekordu'], ['102 tys.', 'polubień']].forEach(([v, u], i) => { const p = eout(clamp((lt - 1.0 - i * .25) / .4)); if (p <= 0) return; const x = 90 + i * 310; c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 50); card(c, x, 930, 280, 200, 30); txt(c, v, x + 140, 1010, v.length > 6 ? 62 : 72, ACC, 900); txt(c, u, x + 140, 1085, 28, MUT, 700); c.restore(); });
  [['m1', 270, 1400, -.08], ['m2', 540, 1380, 0], ['m3', 810, 1400, .08]].forEach(([k, x, y, r], i) => { const p = eout(clamp((lt - 1.8 - i * .15) / .5)); pic(c, k, x, y + (1 - p) * 120, 210, r, p, 20); }); } });
// 2. JAK TO DZIAŁA
scene({ name: 'jak', start: 11.6, end: 16.6, draw(c, lt) { bg(c, lt);
  kick(c, lt, .1, 'JAK TO DZIAŁA', 300);
  head(c, lt, .25, [['Ty reżyserujesz.'], ['Claude buduje film.', MUT]], 430, 86);
  [['1', 'TY', 'Wymyślasz historię', 'jedno zdanie wystarczy'], ['2', 'CLAUDE', 'Buduje cały film', 'postacie · tła · lektor · groza'], ['3', 'TY', 'Publikujesz', 'TikTok · Shorts · Reels']].forEach(([n, who, t, s], i) => { const p = eout(clamp((lt - .9 - i * .45) / .45)); if (p <= 0) return; const y = 700 + i * 300; c.save(); c.globalAlpha = p; c.translate((1 - p) * (i % 2 ? 160 : -160), 0); card(c, 90, y, 900, 250, 36, i === 1 ? '#1A1F10' : CARD); fillRR(c, 130, y + 50, 100, 100, 26, ACC); txt(c, n, 180, y + 102, 60, '#0C0C0E', 900); c.textAlign = 'left'; c.font = '700 26px "JetBrains Mono", monospace'; c.fillStyle = MUT; c.fillText(who, 270, y + 72); c.textAlign = 'center'; txt(c, t, 270, y + 128, 52, '#F5F5F7', 900, 'left'); txt(c, s, 270, y + 186, 32, MUT, 700, 'left'); c.restore(); });
  if (lt > 2.6) { const p = clamp((lt - 2.6) / .3); c.save(); c.globalAlpha = p; c.strokeStyle = ACC; c.lineWidth = 6; c.setLineDash([16, 14]); c.lineDashOffset = -lt * 60; c.beginPath(); c.moveTo(180, 950); c.lineTo(180, 1000); c.moveTo(180, 1250); c.lineTo(180, 1300); c.stroke(); c.restore(); } } });
// 3. CO DOSTAJESZ
scene({ name: 'srodek', start: 16.6, end: 21.8, draw(c, lt) { bg(c, lt);
  kick(c, lt, .1, 'WARSZTAT GROZY', 260);
  // telefon z naszą stroną, przewijany
  const pp = eout(clamp(lt / .6)); c.save(); c.translate(0, (1 - pp) * 200); c.globalAlpha = pp; c.save(); c.shadowColor = 'rgba(212,255,58,.25)'; c.shadowBlur = 80; fillRR(c, 330, 320, 420, 800, 60, '#050506'); c.restore(); fillRR(c, 344, 334, 392, 772, 48, '#0C0C0E');
  const im = (window.IMGS || {}).shop; if (im && im.naturalWidth) { c.save(); c.beginPath(); rr(c, 344, 334, 392, 772, 48); c.clip(); const sc = 392 / im.naturalWidth, scroll = eout(clamp((lt - .6) / 3.8)) * 2600; c.drawImage(im, 0, scroll, im.naturalWidth, 772 / sc, 344, 334, 392, 772); c.restore(); } fillRR(c, 490, 352, 100, 22, 11, '#050506'); c.restore();
  [['12', 'rozdziałów', 90, 1170], ['5', 'dźwięków grozy', 560, 1170], ['4', 'gotowe prompty', 90, 1350], ['1', 'silnik animacji', 560, 1350]].forEach(([v, u, x, y], i) => { const p = back(clamp((lt - 1.2 - i * .3) / .4)); if (p <= 0) return; c.save(); c.translate(x + 215, y + 75); c.scale(p, p); card(c, -215, -75, 430, 150, 28); txt(c, v, -130, 4, 84, ACC, 900); txt(c, u, -60, 6, 32, '#F5F5F7', 800, 'left'); c.restore(); }); } });
// 4. CENA
scene({ name: 'cena', start: 21.8, end: 27.4, draw(c, lt) { bg(c, lt, 'rgba(255,230,0,.14)');
  kick(c, lt, .1, '🎄 CENA ŚWIĄTECZNA', 330, YEL);
  const a = back(clamp((lt - .3) / .5)); if (a > 0) { c.save(); c.translate(540, 640); c.scale(a * (1 + Math.sin(lt * 5) * .015), a * (1 + Math.sin(lt * 5) * .015)); c.shadowColor = 'rgba(255,230,0,.55)'; c.shadowBlur = 70; txt(c, '99 zł', 0, 0, 290, YEL, 900); c.restore(); }
  head(c, lt, .9, [['tylko do 24 grudnia']], 880, 64);
  if (lt > 1.4) { const p = eout(clamp((lt - 1.4) / .4)); c.save(); c.globalAlpha = p; const rem = Math.max(0, Date.parse('2026-12-24T23:59:59+01:00') - Date.parse('2026-12-04T00:00:00+01:00') - lt * 1000); const s = Math.floor(rem / 1000), d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), x = s % 60, P = (n) => String(n).padStart(2, '0'); chips(c, lt, 540, 1080, [[String(d), 'd'], [P(h), 'h'], [P(m), 'm'], [P(x), 's']], 70); c.restore(); }
  if (lt > 2.4) { const p = eout(clamp((lt - 2.4) / .4)); c.save(); c.globalAlpha = p; card(c, 140, 1260, 800, 170, 34, '#1A0E10'); txt(c, 'Od 25 grudnia:', 540, 1318, 40, MUT, 800); txt(c, '200 zł', 540, 1390, 72, '#FF5A66', 900); c.restore(); }
  if (lt > 3.2) label(c, 'jednorazowo · plik od razu', 540, 1560, 'dark', 42, lt - 3.2, 9); } });
// 5. KUP
scene({ name: 'cta', start: 27.4, end: 32.4, draw(c, lt) { bg(c, lt, 'rgba(255,230,0,.12)');
  kick(c, lt, .1, 'LINK W BIO', 330, YEL);
  head(c, lt, .2, [['Twoja pierwsza'], ['legenda', ACC], ['może powstać dziś.', MUT]], 500, 96);
  const press = clamp((lt - 2.0) / .25) * (lt < 2.6 ? 1 : clamp((2.9 - lt) / .3));
  btn(c, lt, .9, 540, 1060, 720, 150, 'KUP · 99 zł', YEL, '#0C0C0E', 66);
  if (lt > 1.2) finger(c, 700 + Math.max(0, 1.9 - lt) * 300, 1210 + Math.max(0, 1.9 - lt) * 300, press);
  if (lt > 2.2) { const p = eout(clamp((lt - 2.2) / .4)); c.save(); c.globalAlpha = p; card(c, 190, 1340, 700, 110, 55, CARD2); txt(c, '🔒 protokolocaleni.online', 540, 1398, 44, '#F5F5F7', 800); c.restore(); } } });
