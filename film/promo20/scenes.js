// Story: przecena przed świętami – Warsztat Grozy 69,99 zł zamiast 99,99 zł, tylko do wtorku 23:59.
window.EP = {
  badge: 'SKLEP', loop: false, vignette: .45, hideHud: () => true,
  images: { ok: 'promo20/okladka.jpg', m1: 'promo20/m_MOMO.jpg', m2: 'promo20/m_KLAUN_Z_KOSZALINA.jpg', m3: 'promo20/m_PAN_BEZ_TWARZY.jpg', m4: 'promo20/m_ZIELONA_NOC.jpg' },
  cues(add) { add(0.1, 'stab'); add(2.9, 'whoosh'); add(3.6, 'notif'); add(7.6, 'whoosh'); add(12.4, 'whoosh'); add(16.2, 'notif'); },
};
const S = []; function scene(o) { S.push(o); return o; }
function snow(c, lt, n = 90) { for (let k = 0; k < n; k++) { const x = (hash(k) * W + Math.sin(lt * .8 + k) * 26) % W, y = (hash(k + 50) * H + lt * (70 + hash(k + 9) * 90)) % H; circ(c, x, y, 2 + hash(k + 3) * 4, `rgba(255,255,255,${.35 + hash(k + 4) * .5})`); } }
function night(c, lt) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0B1530'); g.addColorStop(.6, '#140A18'); g.addColorStop(1, '#07060A'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; const rg = c.createRadialGradient(540, 980, 40, 540, 980, 820); rg.addColorStop(0, 'rgba(229,40,60,.28)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(0, 0, W, H); c.restore();
  // girlanda lampek u góry
  c.strokeStyle = '#1A2A1A'; c.lineWidth = 4; c.beginPath(); c.moveTo(-20, 90); c.quadraticCurveTo(540, 210, 1100, 90); c.stroke();
  for (let k = 0; k < 14; k++) { const t = k / 13, x = lerp(-20, 1100, t), y = 90 + Math.sin(t * Math.PI) * 60; const on = (Math.floor(lt * 3) + k) % 3 !== 0; const col = ['#FF4A4A', '#FFD23F', '#4AE08A', '#5AA8FF'][k % 4]; circ(c, x, y + 14, 11, on ? col : '#2A2A30'); if (on) { c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .35; circ(c, x, y + 14, 30, col); c.restore(); } }
  // zaspy śniegu na dole
  c.fillStyle = '#E8EEF6'; c.beginPath(); c.moveTo(0, H); c.lineTo(0, 1790); for (let x = 0; x <= W; x += 60) c.quadraticCurveTo(x + 30, 1760 + Math.sin(x) * 18, x + 60, 1790 + Math.cos(x) * 10); c.lineTo(W, H); c.fill(); }
function sign(c, lt, l1, l2, y, col = '#D7263D', t0 = .1) { const sp = prog(lt, t0, t0 + .3); if (sp <= 0) return; c.save(); c.translate(540, y); const s = back(sp); c.scale(s, s); c.rotate(-0.02); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; fillRR(c, -450, l2 ? -110 : -72, 900, l2 ? 220 : 144, 26, col); c.shadowColor = 'transparent';
  if (l2) { txt(c, l1, 0, -40, 78, '#FFFFFF', 900); txt(c, l2, 0, 50, 78, '#FFFFFF', 900); } else txt(c, l1, 0, 4, 80, '#FFFFFF', 900); c.restore(); }
function img(c, k, x, y, w, rot = 0, a = 1) { const im = (window.IMGS || {})[k]; if (!im || !im.naturalWidth) return; const h = w * im.naturalHeight / im.naturalWidth; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(rot); c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 40; c.beginPath(); rr(c, -w / 2, -h / 2, w, h, 26); c.fillStyle = '#000'; c.fill(); c.shadowColor = 'transparent'; c.clip(); c.drawImage(im, -w / 2, -h / 2, w, h); c.restore(); }
function gift(c, lt, x, y, s, open) { c.save(); c.translate(x, y); c.scale(s, s); const shake = open < 1 && lt > 1.6 ? Math.sin(lt * 50) * 6 * clamp((lt - 1.6) / 1) : 0; c.rotate(shake * .01);
  fillRR(c, -230, -160, 460, 330, 24, '#C8162E'); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(-230, 60, 460, 110); fillRR(c, -36, -160, 72, 330, 6, '#FFD23F');
  c.save(); c.translate(0, -160 - open * 260); c.rotate(-open * .5); fillRR(c, -250, -70, 500, 90, 20, '#E0263D'); fillRR(c, -36, -70, 72, 90, 6, '#FFD23F'); for (const sx of [-1, 1]) { c.save(); c.scale(sx, 1); c.fillStyle = '#FFD23F'; c.beginPath(); c.ellipse(70, -96, 80, 40, -.4, 0, 7); c.fill(); c.fillStyle = '#E8B020'; c.beginPath(); c.ellipse(70, -96, 40, 18, -.4, 0, 7); c.fill(); c.restore(); } circ(c, 0, -86, 30, '#FFD23F'); c.restore(); c.restore(); }
function confetti(c, t, x0, y0) { for (let k = 0; k < 80; k++) { const a = hash(k) * Math.PI * 2, v = 300 + hash(k + 1) * 600, x = x0 + Math.cos(a) * v * t, y = y0 + Math.sin(a) * v * t + 700 * t * t; c.save(); c.translate(x, y); c.rotate(t * 9 + k); c.fillStyle = ['#FFD23F', '#E0263D', '#2EBD6B', '#FFFFFF', '#5AA8FF'][k % 5]; c.globalAlpha = clamp(1.7 - t); c.fillRect(-10, -5, 20, 10); c.restore(); } }

// 1. PREZENT
scene({ name: 'prezent', start: 0, end: 4.2, draw(c, lt) { night(c, lt); snow(c, lt);
  sign(c, lt, 'PRZECENA', 'PRZED ŚWIĘTAMI', 380, '#D7263D');
  const open = eout(clamp((lt - 2.9) / .5)); if (open > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 1180, 20, 540, 1180, 700 * open); g.addColorStop(0, `rgba(255,220,140,${.7 * open})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); img(c, 'ok', 540, 1180 - open * 200, 620 * open, -.03, open); }
  gift(c, lt, 540, 1330, 1.05, open); if (lt > 2.9) confetti(c, lt - 2.9, 540, 1150); } });
// 2. CENA
scene({ name: 'cena', start: 4.2, end: 8.6, draw(c, lt) { night(c, lt); snow(c, lt, 60);
  img(c, 'ok', 540, 760, 640, -.02 + Math.sin(lt) * .01, eout(clamp(lt / .4)));
  const a = back(clamp((lt - .6) / .35)); if (a > 0) { c.save(); c.translate(540, 1240); c.scale(a, a); txt(c, '99,99 zł', 0, 0, 80, 'rgba(255,255,255,.55)', 900); const cut = clamp((lt - 1.1) / .3); c.strokeStyle = '#E0263D'; c.lineWidth = 12; c.beginPath(); c.moveTo(-200, 4); c.lineTo(-200 + 400 * cut, 4); c.stroke(); c.restore(); }
  const b = back(clamp((lt - 1.6) / .35)); if (b > 0) { c.save(); c.translate(540, 1420); c.scale(b * (1 + Math.sin(lt * 6) * .02), b * (1 + Math.sin(lt * 6) * .02)); c.shadowColor = 'rgba(255,210,63,.6)'; c.shadowBlur = 40; txt(c, '69,99 zł', 0, 0, 170, '#FFD23F', 900); c.restore(); }
  if (lt > 2.2) label(c, '−30 ZŁ 🎁', 860, 1560, 'red', 50, lt - 2.2, 9); } });
// 3. CO W ŚRODKU + WYNIKI
scene({ name: 'srodek', start: 8.6, end: 13.0, draw(c, lt) { night(c, lt); snow(c, lt, 50);
  sign(c, lt, 'WARSZTAT GROZY', null, 280, '#1E7A44');
  [['m1', 230, 720, -.07], ['m2', 850, 720, .07]].forEach(([k, x, y, r], i) => img(c, k, x, y + (1 - eout(clamp((lt - .2 - i * .15) / .4))) * 80, 300, r, eout(clamp((lt - .2 - i * .15) / .4))));
  [['📕 PORADNIK KROK PO KROKU', 'dark'], ['⚙️ NASZ SILNIK ANIMACJI', 'dark'], ['🔊 DŹWIĘKI GROZY', 'dark'], ['🤖 GOTOWE PROMPTY', 'dark']].forEach(([t, st], i) => { if (lt > .7 + i * .3) label(c, t, 540, 1060 + i * 105, st, 46, lt - .7 - i * .3, 9); });
  if (lt > 2.2) label(c, '940 TYS. WYŚWIETLEŃ W NIECAŁY MIESIĄC', 540, 1530, 'orange', 40, lt - 2.2, 9); } });
// 4. LICZNIK
scene({ name: 'licznik', start: 13.0, end: 16.4, draw(c, lt) { night(c, lt); snow(c, lt, 70);
  txt(c, 'TYLKO DO', 540, 420, 110, '#FFFFFF', 900); const a = back(clamp((lt - .2) / .35)); c.save(); c.translate(540, 560); c.scale(a, a); txt(c, 'WTORKU 23:59', 0, 0, 110, '#FFD23F', 900); c.restore();
  // zegar
  c.save(); c.translate(540, 1050); circ(c, 0, 0, 250, '#F2EEE6'); circ(c, 0, 0, 230, '#14161B'); for (let k = 0; k < 12; k++) { c.save(); c.rotate(k / 12 * Math.PI * 2); fillRR(c, -5, -215, 10, k % 3 ? 22 : 40, 4, '#F2EEE6'); c.restore(); }
  c.save(); c.rotate(-.05 + lt * .3); fillRR(c, -8, -140, 16, 150, 8, '#F2EEE6'); c.restore(); c.save(); c.rotate(lt * 4); fillRR(c, -4, -200, 8, 210, 4, '#E0263D'); c.restore(); circ(c, 0, 0, 16, '#E0263D'); c.restore();
  if (lt > 1.0) label(c, 'POTEM WRACA 99,99 ZŁ', 540, 1440, 'dark', 48, lt - 1.0, 9); } });
// 5. LINK W BIO
scene({ name: 'cta', start: 16.4, end: 20.6, draw(c, lt) { night(c, lt); snow(c, lt);
  img(c, 'ok', 540, 720, 520, -.03, eout(clamp(lt / .4))); gift(c, lt, 230, 1500, .45, 0); gift(c, lt, 860, 1520, .38, 0);
  const a = back(clamp((lt - .4) / .35)), pul = 1 + Math.sin(lt * 7) * .03; if (a > 0) { c.save(); c.translate(540, 1170); c.scale(a * pul, a * pul); c.shadowColor = 'rgba(255,255,255,.35)'; c.shadowBlur = 30; fillRR(c, -400, -60, 800, 120, 60, '#FFFFFF'); c.shadowColor = 'transparent'; txt(c, 'protokolocaleni.online', 0, 2, 52, '#14161B', 900); c.restore(); }
  if (lt > .8) { const b = back(clamp((lt - .8) / .35)), bob = Math.sin(lt * 9) * 12; c.save(); c.translate(540, 1310); c.scale(b, b); fillRR(c, -240, -52, 480, 104, 52, '#D7263D'); txt(c, 'LINK W BIO', -22, 4, 52, '#FFFFFF', 900); c.fillStyle = '#FFFFFF'; c.beginPath(); c.moveTo(180, -26 + bob); c.lineTo(210, 8 + bob); c.lineTo(192, 8 + bob); c.lineTo(192, 32 + bob); c.lineTo(168, 32 + bob); c.lineTo(168, 8 + bob); c.lineTo(150, 8 + bob); c.closePath(); c.fill(); c.restore(); }
  if (lt > 1.3) label(c, 'plik od razu po płatności', 540, 1430, 'dark', 40, lt - 1.3, 9); } });
