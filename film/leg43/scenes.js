// LEGENDY GROZY · GŁOSÓWKA OD MAMY — blok, przedpokój, klatka schodowa, szpital. Podrobiony głos z telefonu. Własne postacie i sceneria.
window.EP = {
  badge: '', loop: false, vignette: 1.0,
  hud: 'none', captions: true, cut: 'flash', capY: 1600,
  hl: ['mama', 'mamy', 'głosówka', 'głosówkę', 'klucze', 'kluczy', 'hasło', 'burek', 'drzwi', 'wizjer', 'klamka', 'telefon', 'głos', 'głosem', 'kuba', 'policja', 'szpital'],
  hideHud: () => true,
  cues(add) { },
};
const S = [];
function scene(o) { S.push(o); return o; }
function bigSign(c, lt, l1, l2, y = 390) {
  const sp = prog(lt, 0.15, 0.4), shake = lt < 1 ? (1 - lt) * 9 : 0; if (sp <= 0) return;
  c.save(); c.translate(540 + Math.sin(lt * 70) * shake, y); const s = back(sp); c.scale(s, s); c.rotate(-0.02);
  c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10;
  fillRR(c, -470, -120, 940, 240, 24, '#D7263D'); c.shadowColor = 'transparent';
  c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 4; rr(c, -456, -106, 912, 212, 16); c.stroke();
  txt(c, l1, 0, -44, 86, '#FFFFFF', 900); txt(c, l2, 0, 54, 86, '#FFFFFF', 900);
  c.restore();
}
function say(a, b, text, who, px, py, s, dx = 0, lift = 0) { const top = py - 312 * s; return [a, b, text, clamp(px + dx, 200, 880), top - 18 - lift, px, top + 12, who]; }
function sayAt(a, b, text, who, px, py, dx = 0, up = 60) { return [a, b, text, clamp(px + dx, 200, 880), py - up, px, py, who]; }
function talking(sc, who, lt) { return (sc.bubbles || []).some(b => b[7] === who && lt >= b[0] && lt < b[0] + Math.min(b[1] - b[0] - .2, .055 * b[2].length + .3)); }
function snowfall(c, lt, n = 70, a = .75) { for (let k = 0; k < n; k++) { const x = (hash(k) * W + Math.sin(lt * .8 + k) * 20) % W, y = (hash(k + 50) * H + lt * (60 + hash(k + 9) * 80)) % H; circ(c, x, y, 1.6 + hash(k + 3) * 2.4, `rgba(235,240,255,${a})`); } }
// ujęcie jak z kamery monitoringu
function cctv(c, lt, label) {
  c.save(); c.globalCompositeOperation = 'saturation'; c.fillStyle = '#808080'; c.fillRect(0, 0, W, H); c.restore();
  c.fillStyle = 'rgba(70,110,90,.16)'; c.fillRect(0, 0, W, H);
  c.fillStyle = 'rgba(255,255,255,.04)'; for (let y = 0; y < H; y += 6) c.fillRect(0, y, W, 2);
  const g = c.createRadialGradient(540, 960, 500, 540, 960, 1150); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.7)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  txt(c, label, 60, 250, 30, '#E8F0E8', 800, 'left');
  const sec = Math.floor(lt) % 60; txt(c, '00:' + (52 + Math.floor(lt / 60)) + ':' + String(sec).padStart(2, '0'), 60, 292, 28, '#E8F0E8', 700, 'left');
  if (Math.floor(lt * 2) % 2) { circ(c, 1000, 250, 10, '#FF3B30'); } txt(c, 'REC', 980, 252, 26, '#FF3B30', 900, 'right');
}
// przystanek nocą: wiata, rozkład, reklama, latarnia, bloki w tle, śnieg
function stopBg(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 1200); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#141A2E'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let b = 0; b < 4; b++) { const bx = -40 + b * 290, bh = 520 + hash(b) * 220; fillRR(c, bx, 1150 - bh, 250, bh, 0, '#0E1220');
    for (let r = 0; r < 8; r++) for (let q = 0; q < 4; q++) { if (hash(b * 40 + r * 4 + q) > .72) { fillRR(c, bx + 20 + q * 56, 1150 - bh + 30 + r * 62, 32, 36, 2, hash(b + r) > .5 ? '#E8B860' : '#7A9AD0'); } } }
  c.fillStyle = '#1E2230'; c.fillRect(0, 1150, W, 250); // chodnik
  c.fillStyle = '#0D0F16'; c.fillRect(0, 1400, W, 520); // jezdnia
  for (let i = 0; i < 6; i++) fillRR(c, ((i * 260 - (o.road || 0)) % 1300 + 1300) % 1300 - 100, 1640, 140, 14, 4, 'rgba(230,230,210,.5)');
  // latarnia z plamą światła
  c.fillStyle = '#2A2D36'; c.fillRect(940, 360, 14, 800); fillRR(c, 880, 350, 100, 18, 8, '#2A2D36');
  { const lg = c.createRadialGradient(920, 420, 10, 920, 900, 700); lg.addColorStop(0, 'rgba(255,190,110,.35)'); lg.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = lg; c.fillRect(300, 360, 780, 1100); }
  // wiata przystankowa
  c.fillStyle = '#9AA3AE'; c.fillRect(120, 620, 14, 560); c.fillRect(760, 620, 14, 560); fillRR(c, 100, 600, 700, 30, 6, '#5E6670');
  c.fillStyle = 'rgba(170,200,230,.12)'; c.fillRect(134, 640, 626, 520); c.strokeStyle = 'rgba(200,220,240,.35)'; c.lineWidth = 3; c.strokeRect(134, 640, 626, 520);
  fillRR(c, 200, 1010, 460, 26, 6, '#4A4F58'); c.fillStyle = '#3A3F48'; c.fillRect(230, 1036, 12, 120); c.fillRect(620, 1036, 12, 120);
  // podświetlana reklama i rozkład jazdy
  { const ag = c.createLinearGradient(0, 680, 0, 960); ag.addColorStop(0, '#F2E8D0'); ag.addColorStop(1, '#D9C9A6'); fillRR(c, 560, 680, 180, 280, 6, ag); txt(c, 'MLEKO', 650, 760, 30, '#1E5AA8', 900); circ(c, 650, 860, 46, '#FFFFFF'); }
  fillRR(c, 160, 680, 170, 240, 4, '#E8E4DA'); txt(c, 'N94', 245, 714, 34, '#D7263D', 900); for (let i = 0; i < 6; i++) { txt(c, ['00:17', '00:47', '01:17', '01:47', '02:17', '02:47'][i], 200, 760 + i * 26, 20, i === 1 ? '#D7263D' : '#2A2D36', 800, 'left'); }
  fillRR(c, 40, 470, 80, 80, 40, '#F5C542'); txt(c, 'A', 80, 512, 44, '#14161B', 900); c.fillStyle = '#9AA3AE'; c.fillRect(76, 550, 8, 610);
  txt(c, 'PARK LEŚNY', 80, 590, 22, '#E8E4DA', 900);
  // tablica elektroniczna
  fillRR(c, 300, 520, 360, 64, 8, '#0B0C10'); txt(c, o.led || 'N94  KASZTANOWA  2 min', 480, 553, 26, '#FFB020', 900);
}
// autobus z zewnątrz: o.x — przód autobusu, o.open — drzwi otwarte
function busOutside(c, lt, o = {}) {
  const x = o.x ?? 200, y = 880, L = 1500;
  c.save(); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; fillRR(c, x - L, y, L, 520, 36, '#C8202F'); c.restore();
  fillRR(c, x - L, y + 380, L, 24, 0, '#9E1824');
  for (let i = 0; i < 6; i++) { const wx = x - L + 60 + i * 240; fillRR(c, wx, y + 80, 200, 220, 10, '#F3D99A'); c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(wx, y + 80, 200, 30); }
  fillRR(c, x - 180, y + 70, 160, 300, 16, '#AFC6E0'); // przednia szyba
  fillRR(c, x - 420, y + 60, 200, 440, 6, o.open ? '#F6E2A8' : '#2A2D36'); if (!o.open) { c.fillStyle = '#4A4F58'; c.fillRect(x - 322, y + 60, 4, 440); }
  fillRR(c, x - 560, y + 20, 380, 46, 6, '#0B0C10'); txt(c, 'N94  KASZTANOWA', x - 370, y + 43, 26, '#FFB020', 900);
  for (const wx of [x - 1300, x - 300]) { circ(c, wx, y + 520, 70, '#141518'); circ(c, wx, y + 520, 34, '#5E6670'); }
  circ(c, x - 30, y + 440, 18, '#FFF3C4');
  const hg = c.createRadialGradient(x + 40, y + 440, 10, x + 300, y + 460, 520); hg.addColorStop(0, 'rgba(255,240,190,.35)'); hg.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = hg; c.fillRect(x, y + 200, 700, 600);
}
// wnętrze autobusu z boku: siedzenia przodem w prawo, okna z przesuwającymi się światłami miasta
const SEATS = [150, 410, 670, 930];
function busInside(c, lt, o = {}) {
  c.fillStyle = '#2A2E3A'; c.fillRect(0, 0, W, H);
  // okna
  fillRR(c, 0, 470, W, 470, 0, '#05070D');
  const sp = o.speed ?? 1;
  for (let k = 0; k < 14; k++) { const xx = ((k * 170 - lt * 520 * sp) % 2380 + 2380) % 2380 - 300, yy = 560 + hash(k) * 300;
    if (hash(k + 4) > .5) { const g = c.createRadialGradient(xx, yy, 2, xx, yy, 90); g.addColorStop(0, 'rgba(255,190,110,.75)'); g.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = g; c.fillRect(xx - 90, yy - 90, 180, 180); }
    else { fillRR(c, xx, yy, 120, 240, 4, '#0F1424'); for (let r = 0; r < 5; r++) if (hash(k * 9 + r) > .5) fillRR(c, xx + 20, yy + 20 + r * 44, 26, 26, 2, '#E8B860'); } }
  if (o.reflect) { c.save(); c.globalAlpha = o.reflect; person(c, 'pasazer', o.reflectX || 700, 1180, 1.25, { t: lt, look: -1, mouth: 'grin', still: true }); c.restore(); }
  c.fillStyle = 'rgba(160,190,230,.08)'; c.fillRect(0, 470, W, 470);
  c.fillStyle = '#3A3F4C'; for (let i = 0; i < 6; i++) c.fillRect(i * 260 - 20, 470, 26, 470);
  c.fillStyle = '#3A3F4C'; c.fillRect(0, 440, W, 34); c.fillRect(0, 936, W, 30);
  // sufit: poręcz, uchwyty, wyświetlacz
  c.fillStyle = '#C9CDD2'; c.fillRect(0, 330, W, 10); for (let i = 0; i < 8; i++) { c.fillStyle = '#C9CDD2'; c.fillRect(70 + i * 140, 330, 6, 50); c.strokeStyle = '#C9CDD2'; c.lineWidth = 6; c.beginPath(); c.arc(73 + i * 140, 400, 20, 0, 7); c.stroke(); }
  fillRR(c, 260, 236, 560, 80, 10, '#0B0C10'); txt(c, o.led || 'NASTĘPNY: ŁĄKOWA', 540, 277, 32, '#FFB020', 900);
  // podłoga
  c.fillStyle = '#1E2028'; c.fillRect(0, 1400, W, 520); for (let i = 0; i < 12; i++) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(0, 1420 + i * 40, W, 3); }
  // pionowe poręcze z czerwonym przyciskiem STOP
  for (const px of [540]) { c.fillStyle = '#E2C14A'; c.fillRect(px, 300, 14, 1100); fillRR(c, px - 14, 900, 42, 54, 10, '#D7263D'); txt(c, 'STOP', px + 7, 927, 14, '#fff', 900); }
}
function seatBack(c, x) { fillRR(c, x - 34, 1010, 46, 300, 16, '#2E4A8A'); fillRR(c, x - 34, 1010, 46, 30, 12, '#3A5AA8'); for (let i = 0; i < 4; i++) circ(c, x - 11, 1070 + i * 60, 5, 'rgba(255,255,255,.12)'); }
function seatBase(c, x) { fillRR(c, x - 34, 1280, 230, 40, 12, '#2E4A8A'); c.fillStyle = '#5E6670'; c.fillRect(x + 60, 1320, 14, 80); }
// siedzący pasażer (bez nóg — zasłania je siedzenie)
function seated(c, kind, x, lt, o = {}) { person(c, kind, x + 60, 1330, 1.6, Object.assign({ t: lt, sit: true }, o)); }
// ulica nocą: śnieg, latarnie, bloki, w oddali blok 94, po prawej sklep 24h
function streetBg(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, '#04060D'); sky.addColorStop(1, '#121829'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  // blok 94 w oddali
  fillRR(c, 380, 300, 300, 820, 0, '#0C1020'); for (let r = 0; r < 12; r++) for (let q = 0; q < 5; q++) if (hash(r * 5 + q + 7) > .78 || (r === 2 && q === 3)) fillRR(c, 400 + q * 56, 330 + r * 64, 30, 34, 2, r === 2 && q === 3 ? '#7AA2FF' : '#E8B860');
  txt(c, '94', 530, 1080, 30, 'rgba(255,255,255,.25)', 900);
  c.fillStyle = '#E6EAF2'; c.fillRect(0, 1150, W, 770); // śnieg
  c.fillStyle = 'rgba(120,130,160,.25)'; c.fillRect(0, 1150, W, 12);
  for (const lx of [120, 780]) { c.fillStyle = '#2A2D36'; c.fillRect(lx, 520, 12, 640); fillRR(c, lx - 30, 510, 80, 16, 8, '#2A2D36');
    const lg = c.createRadialGradient(lx + 6, 560, 10, lx + 6, 1250, 520); lg.addColorStop(0, 'rgba(255,190,110,.35)'); lg.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = lg; c.fillRect(lx - 500, 520, 1000, 1100); }
  if (o.shop) { // sklep 24h po prawej
    fillRR(c, 860, 760, 260, 400, 4, '#2A2E38'); fillRR(c, 880, 900, 200, 240, 4, '#F2F6E8'); for (let i = 0; i < 3; i++) fillRR(c, 890 + i * 64, 930, 50, 180, 3, ['#E85A4F', '#4FA8E8', '#F5C542'][i]);
    const on = .8 + .2 * Math.sin(lt * 10); fillRR(c, 870, 780, 240, 90, 10, `rgba(40,200,120,${on})`); txt(c, 'SKLEP 24h', 990, 826, 36, '#FFFFFF', 900);
    const sg = c.createRadialGradient(990, 950, 20, 990, 1050, 500); sg.addColorStop(0, 'rgba(220,255,230,.3)'); sg.addColorStop(1, 'rgba(220,255,230,0)'); c.fillStyle = sg; c.fillRect(500, 600, 600, 1100);
  }
}
// sklep całodobowy od środka: półki, lodówka, lada, monitor kamer, witryna z ulicą
function shopBg(c, lt, o = {}) {
  c.fillStyle = '#E8ECE4'; c.fillRect(0, 0, W, 1420); c.fillStyle = '#C9CFC4'; c.fillRect(0, 1420, W, 500);
  for (let r = 0; r < 10; r++) for (let q = 0; q < 14; q++) { c.fillStyle = (r + q) % 2 ? 'rgba(0,0,0,.04)' : 'rgba(255,255,255,.05)'; c.fillRect(q * 80, 1420 + r * 50, 80, 50); }
  // świetlówki
  for (let i = 0; i < 3; i++) { const fl = o.flicker && hash(Math.floor(lt * 14) + i) > .6 ? .25 : 1; fillRR(c, 100 + i * 330, 120, 220, 18, 9, `rgba(255,255,245,${fl})`); }
  // witryna po lewej: ulica w nocy
  fillRR(c, 0, 360, 420, 760, 0, '#0B0F1C'); c.fillStyle = '#E6EAF2'; c.fillRect(0, 1000, 420, 120); c.fillStyle = '#2A2D36'; c.fillRect(300, 560, 10, 460);
  { const lg = c.createRadialGradient(305, 600, 10, 305, 900, 300); lg.addColorStop(0, 'rgba(255,190,110,.4)'); lg.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = lg; c.fillRect(0, 560, 420, 560); }
  if (o.outside) { c.save(); c.globalAlpha = o.outside; person(c, 'pasazer', 250, 1100, 1.2, { t: lt, look: 1, mouth: 'grin' }); c.restore(); }
  for (let k = 0; k < 16; k++) circ(c, hash(k) * 420, 380 + (hash(k + 5) * 700 + lt * 70) % 700, 2.4, 'rgba(235,240,255,.7)');
  c.fillStyle = 'rgba(200,220,240,.12)'; c.fillRect(0, 360, 420, 760); c.fillStyle = '#9AA3AE'; c.fillRect(410, 360, 14, 760); c.fillRect(0, 350, 424, 14);
  // regały z towarem
  for (let sh = 0; sh < 4; sh++) { const y = 420 + sh * 170; fillRR(c, 460, y + 130, 360, 14, 3, '#9AA3AE'); for (let i = 0; i < 9; i++) fillRR(c, 470 + i * 38, y + 40 + hash(sh * 9 + i) * 30, 30, 90 - hash(sh * 9 + i) * 30, 4, ['#E85A4F', '#4FA8E8', '#F5C542', '#30A46C', '#7B4FC9', '#F28CB1', '#E8E4DA', '#D96A1E', '#1BB0A3'][i]); }
  // lodówka z napojami
  fillRR(c, 860, 360, 220, 760, 8, '#BFC6CC'); fillRR(c, 876, 380, 188, 720, 6, '#DDF2FF'); for (let r = 0; r < 5; r++) for (let i = 0; i < 4; i++) fillRR(c, 890 + i * 44, 410 + r * 140, 30, 100, 8, ['#E85A4F', '#30A46C', '#F5C542', '#4FA8E8'][(r + i) % 4]);
  // lada z kasą i monitorem kamer
  fillRR(c, 380, 1180, 700, 240, 8, '#6B5440'); fillRR(c, 380, 1170, 700, 24, 6, '#8C7B6B');
  fillRR(c, 860, 1060, 160, 110, 8, '#1B1D22'); fillRR(c, 870, 1070, 140, 86, 4, '#2F3A3A'); for (let i = 0; i < 4; i++) fillRR(c, 872 + (i % 2) * 70, 1072 + Math.floor(i / 2) * 43, 66, 40, 2, '#4A5A55');
  fillRR(c, 560, 1100, 120, 70, 8, '#2A2D36'); txt(c, '24h', 620, 1136, 24, '#30A46C', 900);
}

function breathPuff(c, x, y, lt) { for (let i = 0; i < 3; i++) { const p = ((lt * .7 + i / 3) % 1); c.fillStyle = `rgba(230,235,245,${.2 * (1 - p)})`; c.beginPath(); c.arc(x + p * 60, y - p * 50, 10 + p * 26, 0, 7); c.fill(); } }
// drzwi zaplecza w sklepie (prawa strona, obok lodówki), o.swing 0..1 — uchylone, wpada śnieg
function backDoor(c, lt, swing = 0) {
  fillRR(c, 690, 560, 160, 600, 4, '#9AA3AE'); txt(c, 'ZAPLECZE', 770, 600, 20, '#14161B', 900);
  if (swing > 0) { c.fillStyle = '#05070D'; c.fillRect(700, 620, 140, 530); for (let k = 0; k < 10; k++) { const p = (lt * .6 + hash(k)) % 1; circ(c, 700 + hash(k + 3) * 140 - p * 120, 640 + p * 480, 3, `rgba(235,240,255,${1 - p})`); }
    const g = swing * (.7 + .3 * Math.sin(lt * 3)); c.fillStyle = '#C3C9CF'; c.beginPath(); c.moveTo(700, 620); c.lineTo(700 + 140 * (1 - g), 610); c.lineTo(700 + 140 * (1 - g), 1160); c.lineTo(700, 1150); c.fill(); }
  else { fillRR(c, 700, 620, 140, 530, 3, '#C3C9CF'); fillRR(c, 810, 880, 20, 10, 4, '#5E6670'); }
}
function policeLights(c, lt, x0 = 0, w = 420) { const on = Math.floor(lt * 5) % 2; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x0 + w / 2, 900, 20, x0 + w / 2, 900, 600); g.addColorStop(0, on ? 'rgba(60,120,255,.45)' : 'rgba(255,50,50,.4)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x0, 360, w + 300, 900); c.restore(); }
// plecak z dużym napisem OLA
function backpack(c, x, y, s = 1, glow = 0) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -70, -90, 140, 180, 30, '#5C7DB5'); fillRR(c, -50, 0, 100, 70, 14, '#4A68A0');
  if (glow) { c.shadowColor = '#FFE36A'; c.shadowBlur = 30 * glow; } fillRR(c, -54, -70, 108, 54, 10, '#F5C542'); txt(c, 'OLA', 0, -42, 40, '#14161B', 900); c.restore(); }
// wnętrze samochodu od przodu: przednia szyba, lusterko, deska rozdzielcza, kierownica
function carInside(c, lt) {
  c.fillStyle = '#0B0D14'; c.fillRect(0, 0, W, H);
  // widok za tylną szybą: przesuwające się latarnie
  for (let k = 0; k < 8; k++) { const xx = ((k * 220 + lt * 380) % 1500) - 200; const g = c.createRadialGradient(xx, 640, 2, xx, 640, 120); g.addColorStop(0, 'rgba(255,190,110,.5)'); g.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = g; c.fillRect(xx - 120, 520, 240, 240); }
  fillRR(c, 0, 760, W, 600, 0, '#1C1F28'); // wnętrze
  fillRR(c, 120, 820, 360, 560, 40, '#2A2E3A'); fillRR(c, 600, 820, 360, 560, 40, '#2A2E3A'); // fotele
  c.fillStyle = '#3A3F4C'; c.fillRect(0, 300, W, 30); fillRR(c, 470, 330, 140, 50, 10, '#14161B'); // lusterko
  c.strokeStyle = '#5E6670'; c.lineWidth = 3; c.beginPath(); c.moveTo(540, 380); c.lineTo(540, 450); c.stroke(); c.save(); c.translate(540, 470); c.rotate(Math.sin(lt * 2) * .2); fillRR(c, -18, -10, 36, 50, 8, '#30A46C'); c.restore();
}
function dashboard(c, lt) { fillRR(c, -40, 1380, W + 80, 600, 30, '#14161B'); c.strokeStyle = '#2A2D36'; c.lineWidth = 28; c.beginPath(); c.arc(300, 1560, 170, Math.PI * 1.05, Math.PI * 1.95); c.stroke();
  fillRR(c, 460, 1440, 160, 60, 8, '#0B2030'); txt(c, '01:31', 540, 1470, 32, '#5FD0FF', 800); fillRR(c, 700, 1430, 200, 80, 10, '#1E2230'); }
// widok z okna pokoju Oli na 9. piętrze: ulica, przystanek Kasztanowa, autobus
function windowView(c, lt, o = {}) {
  c.fillStyle = '#05060B'; c.fillRect(0, 0, W, H);
  c.save(); c.beginPath(); c.rect(140, 300, 800, 1060); c.clip();
  const sky = c.createLinearGradient(0, 300, 0, 1360); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#141A2E'); c.fillStyle = sky; c.fillRect(140, 300, 800, 1060);
  for (let b = 0; b < 3; b++) { fillRR(c, 150 + b * 280, 420 + hash(b) * 100, 240, 500, 0, '#0E1220'); for (let r = 0; r < 7; r++) for (let q = 0; q < 4; q++) if (hash(b * 30 + r * 4 + q) > .75) fillRR(c, 170 + b * 280 + q * 54, 450 + hash(b) * 100 + r * 64, 30, 34, 2, '#E8B860'); }
  c.fillStyle = '#E6EAF2'; c.fillRect(140, 1040, 800, 320); c.fillStyle = '#1A1E2A'; c.fillRect(140, 1150, 800, 110);
  c.fillStyle = '#2A2D36'; c.fillRect(300, 900, 8, 150); { const lg = c.createRadialGradient(304, 920, 5, 304, 1080, 260); lg.addColorStop(0, 'rgba(255,190,110,.4)'); lg.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = lg; c.fillRect(100, 880, 420, 400); }
  fillRR(c, 360, 1000, 180, 14, 4, '#5E6670'); txt(c, 'KASZTANOWA', 450, 990, 16, '#E8E4DA', 900);
  if (o.bus != null) { // autobus w dole: oświetlone okna, w jednym stoi on
    c.save(); c.translate(o.bus, 770); c.scale(.42, .42); busOutside(c, lt, { x: 0, open: false });
    if (o.man) { c.save(); c.beginPath(); c.rect(-1200, 960, 200, 220); c.clip(); c.fillStyle = '#F3D99A'; c.fillRect(-1200, 960, 200, 220); person(c, 'pasazer', -1100, 1230, .62, { t: lt, mouth: 'grin', aR: 2.2 + Math.sin(lt * 4) * .5, still: true }); c.restore(); }
    if (o.led) { fillRR(c, -560, 900, 380, 46, 6, '#0B0C10'); txt(c, o.led, -370, 923, 26, '#FFB020', 900); }
    c.restore();
  }
  snowfall(c, lt, 50, .7);
  c.restore();
  // rama okna, parapet, firanka
  c.strokeStyle = '#D9DCE6'; c.lineWidth = 24; c.strokeRect(140, 300, 800, 1060); c.fillStyle = '#D9DCE6'; c.fillRect(528, 300, 24, 1060);
  fillRR(c, 100, 1360, 880, 40, 6, '#E8E4DA'); c.fillStyle = 'rgba(230,225,215,.35)'; for (let i = 0; i < 6; i++) c.fillRect(140 + i * 24 + Math.sin(lt + i) * 4, 300, 14, 1060);
}

function cabMini(c, x, y, w, h, lt, o = {}, who) { c.save(); c.translate(x + w / 2, y); c.scale(w / 760, h / 1560); c.translate(-540, -160); cabFull(c, lt, o); if (who) who(c); c.restore(); }
// ===================== SCENY =====================

// ===== tła serii SKRÓTEM =====
// szereg garaży: blaszane drzwi z numerami, graffiti, kałuże z odbiciem, kontener, płot, za garażami blok, migająca latarnia
function garagesBg(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 1000); sky.addColorStop(0, '#04060C'); sky.addColorStop(1, '#151B2C'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  // blok za garażami
  fillRR(c, 120, 220, 840, 640, 0, '#0E1322'); for (let r = 0; r < 8; r++) for (let q = 0; q < 8; q++) if (hash(r * 8 + q + 31) > .8) fillRR(c, 150 + q * 102, 250 + r * 74, 50, 40, 2, hash(r + q) > .5 ? '#E8B860' : '#5C7FB8');
  const off = o.scroll || 0, first = o.first ?? 11;
  // dach garaży
  c.fillStyle = '#2A2F3A'; c.fillRect(0, 820, W, 40);
  for (let i = -1; i < 5; i++) {
    const gx = i * 300 - (off % 300), num = first + i + Math.floor(off / 300);
    c.fillStyle = '#3A404C'; c.fillRect(gx, 860, 300, 520);
    const open = (o.open13 && num === 13 ? o.open13 : 0) || (o.openNum === num ? o.openAmt : 0), inside = (o.openNum === num && o.insideN) || (num === 13 ? o.inside13 : null), darkIn = o.openNum === num && o.darkInside;
    // drzwi blaszane z przetłoczeniami
    const dh = 420 * (1 - open);
    if (open > 0) { c.fillStyle = inside && !darkIn ? '#E8C27A' : '#07080C'; c.fillRect(gx + 30, 940, 240, 420);
      if (inside && !darkIn) { for (let k = 0; k < 4; k++) fillRR(c, gx + 40 + k * 56, 960, 44, 20, 3, '#B89A60'); fillRR(c, gx + 200, 1180, 56, 180, 6, '#6A5640'); circ(c, gx + 228, 1220, 6, '#2A2D36'); c.strokeStyle = '#3A3020'; c.lineWidth = 3; c.beginPath(); c.moveTo(gx + 150, 940); c.lineTo(gx + 150, 990); c.stroke(); circ(c, gx + 150, 998, 12, '#FFF3C4');
        const g = c.createRadialGradient(gx + 150, 1000, 6, gx + 150, 1200, 330); g.addColorStop(0, 'rgba(255,220,140,.6)'); g.addColorStop(1, 'rgba(255,220,140,0)'); c.fillStyle = g; c.fillRect(gx - 200, 900, 700, 700); }
      if (inside) { c.save(); c.beginPath(); c.rect(gx + 30, 940, 240, 420); c.clip(); inside(c, gx + 150, 1360); c.restore(); } }
    const dg = c.createLinearGradient(gx + 30, 0, gx + 270, 0); dg.addColorStop(0, num === 13 ? '#5E5248' : '#6E7682'); dg.addColorStop(1, num === 13 ? '#4A4038' : '#58606C');
    c.fillStyle = dg; c.fillRect(gx + 30, 940, 240, dh);
    c.fillStyle = 'rgba(0,0,0,.18)'; for (let k = 0; k < 8; k++) c.fillRect(gx + 30, 950 + k * 52, 240, 6);
    if (dh > 380) { fillRR(c, gx + 136, 1300, 28, 12, 4, '#2A2D36'); }
    fillRR(c, gx + 110, 890, 80, 40, 6, '#E8E4DA'); txt(c, String(num), gx + 150, 911, 28, num === 13 ? '#D7263D' : '#14161B', 900);
    if (hash(num) > .55 && num !== 13) { c.strokeStyle = ['#E85A4F', '#4FA8E8', '#30A46C'][num % 3]; c.lineWidth = 8; c.beginPath(); c.moveTo(gx + 60, 1100 + hash(num + 2) * 80); c.bezierCurveTo(gx + 110, 1040, gx + 170, 1160, gx + 240, 1080); c.stroke(); }
  }
  // asfalt z kałużami (odbicia)
  c.fillStyle = '#16191F'; c.fillRect(0, 1380, W, 540);
  for (const [px, pw] of [[160, 220], [620, 300]]) { const x = ((px - off * .4) % 1300 + 1300) % 1300 - 100; c.save(); c.globalAlpha = .55; fillRR(c, x, 1600, pw, 50, 25, '#2A3550'); c.restore(); }
  // kontener
  if (!o.noBin) { fillRR(c, ((860 - off * .5) % 1400 + 1400) % 1400 - 200, 1240, 200, 180, 8, '#2E5A3A'); }
  // latarnia: zepsuta, miga
  const fl = o.lampOff ? 0 : (hash(Math.floor(lt * 9)) > .35 ? 1 : .15);
  c.fillStyle = '#20242F'; c.fillRect(940, 700, 12, 700); fillRR(c, 900, 690, 90, 16, 8, '#2A2F3C');
  if (fl > .2) { const g = c.createRadialGradient(945, 720, 6, 945, 1200, 520); g.addColorStop(0, `rgba(255,200,120,${.35 * fl})`); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(420, 700, 660, 1000); }
  for (let k = 0; k < 40; k++) circ(c, hash(k) * W, ((hash(k + 9) * 1500 + lt * 60) % 1500) + 200, 1.6 + hash(k + 3) * 2, 'rgba(235,240,255,.55)');
}
// wyjście z hali sportowej: drzwi z szybą, napis HALA, zegar 21:47, kosz, świetlówka
function gymExit(c, lt) {
  c.fillStyle = '#0B0F1C'; c.fillRect(0, 0, W, H);
  fillRR(c, 0, 300, W, 1100, 0, '#C9C4B4'); for (let r = 0; r < 14; r++) for (let q = 0; q < 8; q++) { c.fillStyle = (r + q) % 2 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.05)'; c.fillRect(q * 140 + (r % 2) * 70, 300 + r * 78, 140, 78); }
  fillRR(c, 260, 360, 560, 90, 10, '#1E5AA8'); txt(c, 'HALA SPORTOWA', 540, 405, 52, '#FFFFFF', 900);
  fillRR(c, 300, 520, 480, 860, 6, '#8A939E'); fillRR(c, 320, 540, 210, 600, 4, '#F2E6C0'); fillRR(c, 550, 540, 210, 600, 4, '#F2E6C0');
  c.strokeStyle = '#E85A4F'; c.lineWidth = 6; c.beginPath(); c.arc(430, 760, 60, 0, 7); c.stroke(); c.beginPath(); c.moveTo(430, 700); c.lineTo(430, 820); c.moveTo(370, 760); c.lineTo(490, 760); c.stroke(); // piłka na plakacie
  fillRR(c, 860, 460, 180, 120, 10, '#14161B'); txt(c, '21:47', 950, 520, 52, '#FF3B30', 900);
  c.fillStyle = '#1A1E2A'; c.fillRect(0, 1380, W, 540); c.fillStyle = '#DDE2EC'; c.fillRect(0, 1380, W, 30);
  const g = c.createRadialGradient(540, 500, 20, 540, 900, 800); g.addColorStop(0, 'rgba(255,250,230,.25)'); g.addColorStop(1, 'rgba(255,250,230,0)'); c.fillStyle = g; c.fillRect(0, 300, W, 1300);
}
// mapa w aplikacji: kwartały bloków z nazwami ulic, park, sklep 24h, rząd garaży, latarnie (działające / zepsute),
// ludzie na ulicy, niebieska kropka „Ty”, trasy rysują się po kolei, na dole karty wyboru trasy
function routeMap(c, lt, pick) {
  c.fillStyle = '#0B0E18'; c.fillRect(0, 0, W, H);
  bigPhone(c, (cc, x, y, w, h) => {
    cc.save(); cc.beginPath(); cc.rect(x, y, w, h); cc.clip();
    cc.fillStyle = '#E9E6DE'; cc.fillRect(x, y, w, h); // tło mapy (tryb dzienny aplikacji, ciemny kadr filmu)
    const hh = h - 400, X = v => x + v * w, Y = v => y + 160 + v * hh;
    // park
    fillRR(cc, X(.05), Y(.36), w * .32, hh * .17, 18, '#BFD8B0'); for (let i = 0; i < 9; i++) circ(cc, X(.09 + (i % 3) * .1), Y(.39 + Math.floor(i / 3) * .05), 12, '#9CC48A'); txt(cc, 'Park', X(.21), Y(.445), 20, '#4F7A42', 800);
    // kwartały bloków
    const blocks = [[.05, .08, .26, .2], [.36, .08, .24, .12], [.65, .08, .3, .2], [.42, .36, .2, .17], [.68, .36, .27, .17], [.05, .6, .3, .16], [.68, .6, .27, .16], [.05, .82, .26, .12]];
    for (const [bx, by, bw, bh] of blocks) { fillRR(cc, X(bx), Y(by), w * bw, hh * bh, 10, '#D7D2C6'); for (let i = 0; i < 3; i++) fillRR(cc, X(bx) + 14 + i * (w * bw - 28) / 3, Y(by) + 14, (w * bw - 28) / 3 - 10, hh * bh - 28, 6, '#CBC5B6'); }
    // ulice (białe) z nazwami
    cc.fillStyle = '#FFFFFF'; cc.fillRect(X(.31), y, w * .05, h); cc.fillRect(X(.62), y, w * .06, h); cc.fillRect(x, Y(.29), w, hh * .07); cc.fillRect(x, Y(.54), w, hh * .06); cc.fillRect(x, Y(.77), w, hh * .05);
    cc.save(); cc.translate(X(.335), Y(.7)); cc.rotate(-Math.PI / 2); txt(cc, 'ul. Długa', 0, 0, 18, '#8A8F9A', 800); cc.restore();
    txt(cc, 'ul. Kasztanowa', X(.82), Y(.325), 18, '#8A8F9A', 800); txt(cc, 'ul. Szkolna', X(.18), Y(.57), 18, '#8A8F9A', 800);
    // rząd garaży między halą a domem
    for (let i = 0; i < 7; i++) fillRR(cc, X(.4) + i * 30, Y(.62), 26, 40, 3, i === 3 ? '#C9A08A' : '#A9AEB8'); txt(cc, 'GARAŻE', X(.52), Y(.705), 18, '#6E7380', 900);
    // hala, sklep, dom
    fillRR(cc, X(.07), Y(.83), w * .22, hh * .09, 12, '#1E5AA8'); txt(cc, 'HALA', X(.18), Y(.875), 24, '#fff', 900);
    fillRR(cc, X(.7), Y(.62), w * .14, hh * .06, 10, '#30A46C'); txt(cc, '24h', X(.77), Y(.65), 20, '#fff', 900);
    fillRR(cc, X(.7), Y(.12), w * .22, hh * .1, 12, '#2E2E3A'); txt(cc, 'DOM', X(.81), Y(.17), 24, '#fff', 900);
    const P = (a, b) => [X(a), Y(b)];
    const street = [P(.18, .83), P(.18, .795), P(.65, .795), P(.65, .325), P(.81, .325), P(.81, .22)];
    const cut = [P(.18, .83), P(.38, .68), P(.58, .6), P(.58, .42), P(.74, .24), P(.81, .22)];
    function path(pts, prog, col, wdt, dash) { const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
      let left = tot * prog; cc.strokeStyle = col; cc.lineWidth = wdt; cc.lineCap = 'round'; cc.lineJoin = 'round'; cc.setLineDash(dash || []); cc.beginPath(); cc.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < pts.length && left > 0; i++) { const f = Math.min(1, left / L[i - 1]); cc.lineTo(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); left -= L[i - 1]; } cc.stroke(); cc.setLineDash([]); }
    const p1 = eio(clamp((lt - .3) / 2)), p2 = eio(clamp((lt - 2.8) / 1.6));
    path(street, p1, 'rgba(0,0,0,.15)', 18); path(street, p1, '#2F7BF6', 12);
    path(cut, p2, '#E8343F', 10, [18, 14]);
    // latarnie: na ulicy świecą, przy garażach zepsute
    if (p1 > .3) for (const [lx, ly] of [[.3, .79], [.5, .79], [.66, .65], [.66, .45], [.76, .32]]) { cc.save(); cc.globalAlpha = clamp((p1 - .3) * 3); circ(cc, X(lx), Y(ly), 14, 'rgba(255,200,80,.45)'); circ(cc, X(lx), Y(ly), 6, '#F5B82E'); cc.restore(); }
    if (p2 > .3) for (const [lx, ly] of [[.45, .65], [.58, .5]]) { cc.save(); cc.globalAlpha = clamp((p2 - .3) * 3); circ(cc, X(lx), Y(ly), 8, '#8A8F9A'); cc.strokeStyle = '#E8343F'; cc.lineWidth = 3; cc.beginPath(); cc.moveTo(X(lx) - 7, Y(ly) - 7); cc.lineTo(X(lx) + 7, Y(ly) + 7); cc.moveTo(X(lx) + 7, Y(ly) - 7); cc.lineTo(X(lx) - 7, Y(ly) + 7); cc.stroke(); cc.restore(); }
    // ludzie na ulicy
    if (p1 > .6) for (const [px, py] of [[.42, .81], [.68, .5]]) { circ(cc, X(px), Y(py) - 10, 6, '#4A4F5C'); fillRR(cc, X(px) - 6, Y(py) - 4, 12, 16, 5, '#4A4F5C'); }
    // niebieska kropka „Ty”
    const pu = .5 + .5 * Math.sin(lt * 5); circ(cc, X(.18), Y(.83), 22 + pu * 10, 'rgba(47,123,246,.2)'); circ(cc, X(.18), Y(.83), 12, '#fff'); circ(cc, X(.18), Y(.83), 8, '#2F7BF6');
    // pasek wyszukiwania i bateria
    fillRR(cc, x + 24, y + 70, w - 48, 70, 35, '#FFFFFF'); txt(cc, '🔍  Dom · Kasztanowa 12', x + 60, y + 105, 24, '#2A2D36', 700, 'left');
    txt(cc, '21:48', x + 40, y + 34, 22, '#2A2D36', 900, 'left'); fillRR(cc, x + w - 110, y + 20, 70, 28, 6, '#2A2D36'); fillRR(cc, x + w - 106, y + 24, 6, 20, 2, '#E8343F'); txt(cc, '4%', x + w - 64, y + 35, 18, '#E8343F', 900);
    // karty wyboru trasy
    const cy0 = y + h - 230; fillRR(cc, x, cy0, w, 230, 30, '#FFFFFF');
    const opt = (ox, title, sub, col, sel) => { fillRR(cc, ox, cy0 + 30, w / 2 - 36, 170, 20, sel ? col : '#F1F2F5'); txt(cc, title, ox + (w / 2 - 36) / 2, cy0 + 90, 40, sel ? '#fff' : col, 900); txt(cc, sub, ox + (w / 2 - 36) / 2, cy0 + 140, 18, sel ? '#fff' : '#6E7380', 800); };
    opt(x + 24, '15 min', 'ulicą · światło, ludzie', '#2F7BF6', false); opt(x + w / 2 + 12, '5 min', 'garaże · nieoświetlone', '#E8343F', pick);
    if (lt > 3.8 && lt < 5.0) { const a = clamp((lt - 3.8) / .3), fx = x + w * .75, fy = cy0 + 120; cc.save(); cc.globalAlpha = a; circ(cc, fx, fy, 30 + (lt - 4.4 > 0 ? (lt - 4.4) * 60 : 0), 'rgba(0,0,0,.12)'); circ(cc, fx, fy, 18, 'rgba(40,40,50,.55)'); cc.restore(); }
    if (pick) { fillRR(cc, x + 30, y + 150, w - 60, 60, 16, '#E8343F'); txt(cc, '⚠ Trasa przez nieoświetlony teren', x + w / 2, y + 180, 22, '#fff', 900); }
    cc.restore();
  }, 1, 300);
}
// pokój Mai: okno na garaże, biurko z lampką, plakat koszykówki, łóżko, dywan, kaloryfer, torba sportowa
function majaRoom(c, lt, o = {}) {
  c.fillStyle = '#2E4A5A'; c.fillRect(0, 0, W, 1420);
  for (let r = 0; r < 16; r++) { c.fillStyle = 'rgba(255,255,255,.04)'; c.fillRect(0, r * 90, W, 4); }
  fillRR(c, 560, 360, 440, 600, 8, '#05070D'); // okno
  c.save(); c.beginPath(); c.rect(560, 360, 440, 600); c.clip(); c.translate(560, 360); c.scale(440 / W, 600 / 1400); garagesBg(c, lt, { first: 11, open13: o.open13 || 0, inside13: o.inside13, lampOff: o.lampOff, noBin: true }); c.restore();
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 16; c.strokeRect(560, 360, 440, 600); c.fillStyle = '#E8E4DA'; c.fillRect(772, 360, 16, 600);
  fillRR(c, 530, 955, 500, 26, 4, '#E8E4DA'); for (let i = 0; i < 9; i++) fillRR(c, 580 + i * 44, 990, 30, 140, 6, '#D6D1C2');
  fillRR(c, 80, 260, 240, 320, 6, '#E8833A'); circ(c, 200, 420, 80, '#C25E1E'); c.strokeStyle = '#2A1A10'; c.lineWidth = 6; c.beginPath(); c.arc(200, 420, 80, 0, 7); c.moveTo(120, 420); c.lineTo(280, 420); c.moveTo(200, 340); c.lineTo(200, 500); c.stroke(); txt(c, 'MVP', 200, 300, 36, '#fff', 900);
  fillRR(c, 60, 1080, 440, 26, 6, '#6B4A2F'); c.fillStyle = '#5A3D26'; c.fillRect(80, 1106, 18, 300); c.fillRect(460, 1106, 18, 300);
  fillRR(c, 380, 1000, 10, 80, 4, '#2A2D36'); c.beginPath(); c.moveTo(350, 1000); c.lineTo(420, 1000); c.lineTo(405, 960); c.lineTo(365, 960); c.fillStyle = o.dark ? '#5A4A2A' : '#F5C542'; c.fill();
  c.fillStyle = '#3A2A20'; c.fillRect(0, 1420, W, 500); fillRR(c, 140, 1520, 800, 280, 20, '#2E6B8A'); for (let i = 0; i < 7; i++) circ(c, 220 + i * 110, 1660, 26, 'rgba(255,255,255,.15)');
  // torba sportowa
  fillRR(c, 640, 1440, 300, 150, 40, '#1E5AA8'); fillRR(c, 700, 1410, 180, 40, 20, '#16478A'); txt(c, 'MAJA · 7', 790, 1520, 30, '#FFFFFF', 900);
  if (!o.dark) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(390, 1000, 20, 390, 1000, 700); g.addColorStop(0, 'rgba(255,220,150,.3)'); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(0, 300, W, 1500); c.restore(); }
}
function keyTag(c, x, y, s = 1, a = 1) { c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(s, s); c.strokeStyle = '#C9CDD2'; c.lineWidth = 8; c.beginPath(); c.arc(0, 0, 26, 0, 7); c.stroke(); fillRR(c, 20, -8, 120, 16, 4, '#C9CDD2'); fillRR(c, 110, 6, 12, 22, 3, '#C9CDD2'); fillRR(c, 86, 6, 12, 16, 3, '#C9CDD2');
  c.rotate(.5); fillRR(c, -90, -30, 70, 90, 10, '#E8343F'); txt(c, '13', -55, 15, 40, '#fff', 900); c.restore(); }


// ===== nowe tła odc. 2 =====
// telefon: czat z nieznanym numerem (wiadomości wpadają po kolei)
function chatPhone(c, lt, msgs, o = {}) {
  bigPhone(c, (cc, x, y, w, h) => {
    cc.fillStyle = '#0F1014'; cc.fillRect(x, y, w, h);
    fillRR(cc, x, y, w, 170, 0, '#17181E'); circ(cc, x + 90, y + 110, 40, '#2A2C33'); txt(cc, '?', x + 90, y + 112, 40, '#8A8F9A', 900);
    txt(cc, o.title || 'Nieznany numer', x + 150, y + 100, 32, '#FFFFFF', 900, 'left'); txt(cc, o.sub || '+48 7•• ••• •13', x + 150, y + 140, 22, 'rgba(255,255,255,.55)', 600, 'left');
    let yy = y + 220;
    for (const [t0, text, mine] of msgs) { if (lt < t0) continue; const p = back(clamp((lt - t0) / .3)); const lines = text.split('\n'), bw = Math.min(w - 100, 60 + Math.max(...lines.map(l => l.length)) * 16), bh = 40 + lines.length * 40, bx = mine ? x + w - 30 - bw : x + 30;
      cc.save(); cc.translate(bx + (mine ? bw : 0), yy); cc.scale(p, p); cc.translate(-(bx + (mine ? bw : 0)), -yy);
      fillRR(cc, bx, yy, bw, bh, 30, mine ? '#3B6FE0' : '#2A2C33'); lines.forEach((l, i) => txt(cc, l, bx + 26, yy + 40 + i * 40, 29, '#FFFFFF', 600, 'left')); cc.restore(); yy += bh + 20; }
    if (o.typing && lt > o.typing) { fillRR(cc, x + 30, yy, 120, 60, 30, '#2A2C33'); for (let i = 0; i < 3; i++) circ(cc, x + 62 + i * 28, yy + 30, 7, `rgba(255,255,255,${.3 + .6 * Math.abs(Math.sin(lt * 5 + i))})`); }
    fillRR(cc, x + 30, y + h - 120, w - 60, 80, 40, '#1C1D23'); txt(cc, 'Wiadomość…', x + 80, y + h - 80, 28, 'rgba(255,255,255,.4)', 600, 'left');
  }, 1, 300);
}
// zawieszka na torbie: imię, numer i telefon — widać z daleka
function bagTag(c, x, y, s = 1, glow = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(c, -300, 40, 600, 300, 80, '#1E5AA8'); fillRR(c, -200, 0, 400, 80, 40, '#16478A'); txt(c, 'MAJA · 7', 0, 200, 70, '#FFFFFF', 900);
  c.strokeStyle = '#C9CDD2'; c.lineWidth = 8; c.beginPath(); c.moveTo(200, 80); c.quadraticCurveTo(260, 160, 250, 230); c.stroke();
  c.save(); c.translate(250, 300); c.rotate(-.12); if (glow) { c.shadowColor = '#FFE36A'; c.shadowBlur = 40 * glow; } fillRR(c, -150, -70, 300, 150, 16, '#F5C542'); c.shadowColor = 'transparent';
  txt(c, 'MAJA K.', 0, -28, 36, '#14161B', 900); txt(c, 'tel. 512 ••• 417', 0, 22, 30, '#14161B', 800); txt(c, 'KS SOKÓŁ · nr 7', 0, 58, 22, '#14161B', 700); c.restore();
  c.restore();
}
// korytarz szkolny: szafki z numerami, okna z dniem, tablica ogłoszeń, zegar 14:35, kosz
function schoolBg(c, lt) {
  c.fillStyle = '#E4E0D2'; c.fillRect(0, 0, W, 1420); c.fillStyle = '#3E6B8A'; c.fillRect(0, 1000, W, 420);
  for (let i = 0; i < 3; i++) { fillRR(c, 80 + i * 340, 300, 260, 300, 6, '#BFE0F2'); c.fillStyle = '#E8E4DA'; c.fillRect(205 + i * 340, 300, 10, 300); c.fillRect(80 + i * 340, 445, 260, 10); for (let k = 0; k < 3; k++) circ(c, 120 + i * 340 + k * 70, 560 - hash(i * 3 + k) * 60, 30, '#7FB069'); }
  circ(c, 960, 200, 50, '#FFFFFF'); c.strokeStyle = '#2A2D36'; c.lineWidth = 6; c.beginPath(); c.arc(960, 200, 50, 0, 7); c.moveTo(960, 200); c.lineTo(960, 168); c.moveTo(960, 200); c.lineTo(990, 214); c.stroke(); txt(c, '14:35', 960, 280, 26, '#2A2D36', 900);
  fillRR(c, 80, 650, 420, 300, 8, '#B8875A'); for (let i = 0; i < 5; i++) { c.save(); c.translate(130 + (i % 3) * 120, 700 + Math.floor(i / 3) * 130); c.rotate((hash(i) - .5) * .2); fillRR(c, 0, 0, 100, 110, 3, ['#FFFFFF', '#F5C542', '#9FD3F5', '#F28CB1', '#FFFFFF'][i]); c.restore(); }
  txt(c, 'TRENING: PN, ŚR, PT 20:00–21:45', 290, 980, 20, '#14161B', 900);
  for (let i = 0; i < 9; i++) { const lx = 540 + (i % 5) * 104, ly = i < 5 ? 640 : 1020; if (ly === 1020 && i >= 9) continue; }
  for (let i = 0; i < 5; i++) { fillRR(c, 560 + i * 100, 660, 92, 740, 6, ['#C23A3A', '#1E5AA8', '#C23A3A', '#1E5AA8', '#C23A3A'][i]); for (let k = 0; k < 4; k++) c.fillRect(580 + i * 100, 690 + k * 14, 52, 5); fillRR(c, 630 + i * 100, 980, 10, 40, 4, '#C9CDD2'); txt(c, String(21 + i), 606 + i * 100, 760, 24, '#FFFFFF', 900); }
  c.fillStyle = '#C9C2AE'; c.fillRect(0, 1420, W, 500); for (let i = 0; i < 12; i++) { c.fillStyle = 'rgba(0,0,0,.05)'; c.fillRect(i * 90, 1420, 4, 500); }
}
// radiowóz z boku z migającymi światłami
function policeCar(c, lt, x, y, s = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  fillRR(c, -330, -120, 660, 140, 40, '#F2F2EE'); fillRR(c, -200, -220, 380, 120, 40, '#F2F2EE'); fillRR(c, -180, -200, 160, 90, 14, '#1A2030'); fillRR(c, 0, -200, 160, 90, 14, '#1A2030');
  fillRR(c, -330, -70, 660, 40, 0, '#1E3E8A'); txt(c, 'POLICJA', 0, -48, 34, '#FFFFFF', 900);
  const on = Math.floor(lt * 5) % 2; fillRR(c, -80, -250, 70, 30, 8, on ? '#3C7BFF' : '#1A3060'); fillRR(c, 10, -250, 70, 30, 8, on ? '#4A1018' : '#FF3B4E');
  circ(c, -200, 20, 56, '#141518'); circ(c, -200, 20, 26, '#8A8F9A'); circ(c, 210, 20, 56, '#141518'); circ(c, 210, 20, 26, '#8A8F9A');
  c.restore();
}


// ===== odc. 2 v2: pokój Mai nocą, telefon na szafce, drzwi mieszkania od środka =====
function nightstandPhone(c, lt, o = {}) { // zbliżenie: szafka nocna, lampka, budzik 01:12, telefon wibruje
  c.fillStyle = '#141A26'; c.fillRect(0, 0, W, H);
  for (let r = 0; r < 20; r++) { c.fillStyle = 'rgba(255,255,255,.025)'; c.fillRect(0, r * 96, W, 3); }
  fillRR(c, 60, 1160, 960, 760, 20, '#5A3D26'); fillRR(c, 60, 1160, 960, 40, 12, '#6B4A2F'); fillRR(c, 120, 1320, 840, 220, 10, '#4A3220'); fillRR(c, 500, 1410, 80, 20, 8, '#C9A15A');
  fillRR(c, 120, 980, 200, 180, 30, '#1E1E24'); txt(c, '01:12', 220, 1070, 64, '#FF3B30', 900); // budzik
  c.fillStyle = '#2A2D36'; c.fillRect(870, 900, 12, 260); c.beginPath(); c.moveTo(800, 900); c.lineTo(950, 900); c.lineTo(920, 820); c.lineTo(830, 820); c.fillStyle = '#5A4A2A'; c.fill(); // lampka zgaszona
  const vib = o.vib ? Math.sin(lt * 70) * 6 : 0;
  c.save(); c.translate(540 + vib, 1110); c.rotate(-.06); fillRR(c, -170, -300, 340, 600, 40, '#0E0F12'); fillRR(c, -156, -286, 312, 572, 30, o.screen ? '#1B2133' : '#05060A');
  if (o.screen) { txt(c, '01:12', 0, -200, 64, '#FFFFFF', 300); fillRR(c, -140, -100, 280, 150, 22, 'rgba(255,255,255,.14)'); txt(c, 'Nieznany numer', -120, -60, 22, '#FFFFFF', 900, 'left'); txt(c, o.screen, -120, -10, 24, '#FFFFFF', 600, 'left'); }
  c.restore();
  if (o.screen) { const g = c.createRadialGradient(540, 1100, 20, 540, 1100, 600); g.addColorStop(0, 'rgba(160,190,255,.28)'); g.addColorStop(1, 'rgba(160,190,255,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(0, 500, W, 1300); c.restore(); }
}
function flatDoorInside(c, lt, o = {}) { // przedpokój Mai: drzwi z zamkiem, łańcuchem i wizjerem, wieszak, buty, lustro, pasek światła pod drzwiami
  c.fillStyle = '#2E3A44'; c.fillRect(0, 0, W, 1420); for (let r = 0; r < 18; r++) for (let q = 0; q < 9; q++) { c.fillStyle = 'rgba(255,255,255,.035)'; c.fillRect(q * 120 + (r % 2) * 60, r * 80, 50, 4); }
  c.fillStyle = '#3A2A20'; c.fillRect(0, 1420, W, 500); for (let i = 0; i < 12; i++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, 1440 + i * 40, W, 3); }
  quilted(c, 330, 520, 420, 900, '#6B4A2F', '#583B24', '#C9A15A', 64); c.strokeStyle = '#3A2818'; c.lineWidth = 14; c.strokeRect(330, 520, 420, 900);
  circ(c, 540, 760, 18, '#1B1C22'); c.strokeStyle = '#C9A15A'; c.lineWidth = 6; c.beginPath(); c.arc(540, 760, 22, 0, 7); c.stroke(); // wizjer
  fillRR(c, 680, 1000, 46, 90, 8, '#C9A15A'); circ(c, 703, 1060, 8, '#2A1A10'); // zamek
  const kr = o.lockTurn || 0; c.save(); c.translate(703, 1060); c.rotate(kr * Math.PI / 2); fillRR(c, -4, -14, 8, 28, 3, '#2A1A10'); c.restore();
  c.save(); c.translate(700, 1153); c.rotate(o.handle || 0); fillRR(c, -60, -13, 90, 26, 10, '#C9A15A'); c.restore(); circ(c, 700, 1153, 16, '#B08A48'); // klamka (o.handle = obrót)
  c.strokeStyle = '#C9CDD2'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(640 + i * 16, 900 + Math.sin(i / 5 * Math.PI) * 28, 9, 6, .3, 0, 7); c.stroke(); } fillRR(c, 720, 880, 26, 40, 6, '#C9CDD2'); // łańcuch założony
  fillRR(c, 820, 560, 200, 18, 6, '#5A3D26'); for (let i = 0; i < 3; i++) { fillRR(c, 840 + i * 60, 578, 10, 40, 4, '#2A2D36'); } fillRR(c, 830, 610, 70, 220, 24, '#C23A3A'); fillRR(c, 910, 610, 70, 180, 24, '#1E5AA8'); // wieszak z kurtkami
  fillRR(c, 60, 560, 200, 300, 12, '#9FB3C2'); fillRR(c, 72, 572, 176, 276, 8, '#C9D6E0'); // lustro
  for (let i = 0; i < 3; i++) fillRR(c, 820 + i * 70, 1380, 60, 30, 10, ['#F2F2EE', '#2A2D36', '#C23A3A'][i]); // buty
  if (o.underLight) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(0, 1400, 0, 1560); g.addColorStop(0, `rgba(255,220,150,${.75 * o.underLight})`); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(330, 1400, 420, 160); c.restore();
    if (o.feet) { fillRR(c, 460, 1404, 54, 14, 4, 'rgba(10,8,12,.92)'); fillRR(c, 560, 1404, 54, 14, 4, 'rgba(10,8,12,.92)'); } }
}


// ===== SAMA W DOMU: tła i rekwizyty =====
function cat(c, x, y, s = 1, o = {}) { // kot Pączek: rudy, śpi zwinięty albo siedzi i patrzy
  c.save(); c.translate(x, y); c.scale(s, s);
  if (o.sleep) { ell(c, 0, 0, 90, 46, '#D9822B'); ell(c, -60, -18, 36, 30, '#D9822B'); c.fillStyle = '#D9822B'; c.beginPath(); c.moveTo(-86, -38); c.lineTo(-78, -66); c.lineTo(-64, -42); c.fill(); c.beginPath(); c.moveTo(-50, -44); c.lineTo(-40, -70); c.lineTo(-32, -40); c.fill();
    c.strokeStyle = '#B5651D'; c.lineWidth = 6; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(10 + i * 26, -10, 22, Math.PI * 1.1, Math.PI * 1.6); c.stroke(); } c.strokeStyle = '#3A2010'; c.lineWidth = 3; c.beginPath(); c.arc(-70, -18, 6, 0, Math.PI); c.stroke(); c.beginPath(); c.arc(-50, -18, 6, 0, Math.PI); c.stroke();
    c.strokeStyle = '#D9822B'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(80, 10); c.quadraticCurveTo(110, 40, 60, 46); c.stroke(); c.lineCap = 'butt'; }
  else { ell(c, 0, 0, 56, 70, '#D9822B'); circ(c, 0, -90, 44, '#D9822B'); c.fillStyle = '#D9822B'; c.beginPath(); c.moveTo(-40, -110); c.lineTo(-30, -150); c.lineTo(-10, -124); c.fill(); c.beginPath(); c.moveTo(40, -110); c.lineTo(30, -150); c.lineTo(10, -124); c.fill();
    const blink = o.t != null && (o.t % 3.4) < .12; for (const ex of [-16, 16]) { if (blink) { c.fillStyle = '#3A2010'; c.fillRect(ex - 8, -94, 16, 3); } else { ell(c, ex, -94, 9, 11, '#C9E36A'); ell(c, ex, -94, 3, 9, '#14161B'); } }
    c.fillStyle = '#E87C8C'; c.beginPath(); c.moveTo(-5, -78); c.lineTo(5, -78); c.lineTo(0, -72); c.fill(); }
  c.restore();
}
// pokój Niny: łóżko z kołdrą we wzór, lampki LED, plakaty, roślina, biurko z laptopem, okno na blok naprzeciw, zegar
function ninaRoom(c, lt, o = {}) {
  c.fillStyle = '#3A4A5E'; c.fillRect(0, 0, W, 1420); for (let r = 0; r < 24; r++) for (let q = 0; q < 10; q++) { c.fillStyle = 'rgba(255,255,255,.04)'; c.fillRect(q * 110 + (r % 2) * 55, r * 64, 6, 6); }
  // okno na blok naprzeciw
  fillRR(c, 600, 300, 400, 520, 8, '#070A14'); for (let r = 0; r < 7; r++) for (let q = 0; q < 4; q++) { const lit = hash(r * 4 + q + 3) > .72; fillRR(c, 630 + q * 92, 330 + r * 70, 56, 40, 2, lit ? '#E8B860' : '#121828'); }
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 14; c.strokeRect(600, 300, 400, 520); c.fillStyle = '#E8E4DA'; c.fillRect(793, 300, 14, 520); c.fillStyle = 'rgba(230,225,215,.28)'; for (let i = 0; i < 5; i++) c.fillRect(600 + i * 20, 300, 12, 520);
  // lampki LED na sznurku
  for (let i = 0; i < 14; i++) { const lx = 60 + i * 70, ly = 230 + Math.sin(i * .9) * 26; const on = .6 + .4 * Math.sin(lt * 2 + i); circ(c, lx, ly, 9, `rgba(255,${190 + (i % 3) * 20},${120 + (i % 2) * 80},${on})`); }
  c.strokeStyle = 'rgba(40,40,40,.6)'; c.lineWidth = 2; c.beginPath(); for (let i = 0; i < 14; i++) c.lineTo(60 + i * 70, 230 + Math.sin(i * .9) * 26); c.stroke();
  // plakaty i zegar
  fillRR(c, 80, 320, 200, 260, 4, '#2E2A4A'); circ(c, 180, 420, 60, '#F28CB1'); txt(c, 'K-POP', 180, 540, 30, '#FFFFFF', 900); fillRR(c, 320, 360, 160, 200, 4, '#E8E4DA'); c.fillStyle = '#30A46C'; c.beginPath(); c.moveTo(340, 540); c.lineTo(400, 420); c.lineTo(460, 540); c.fill();
  circ(c, 400, 660, 50, '#E8E4DA'); c.strokeStyle = '#2A2D36'; c.lineWidth = 5; c.beginPath(); c.moveTo(400, 660); c.lineTo(400, 622); c.moveTo(400, 660); c.lineTo(436, 674); c.stroke();
  // biurko z laptopem i kubkiem, roślina
  fillRR(c, 600, 900, 440, 24, 4, '#B8875A'); c.fillStyle = '#9A6F48'; c.fillRect(620, 924, 16, 480); c.fillRect(1004, 924, 16, 480);
  fillRR(c, 700, 820, 200, 84, 6, '#2A2D36'); fillRR(c, 680, 896, 240, 10, 4, '#3A3F4C'); fillRR(c, 950, 850, 40, 50, 8, '#E85A4F');
  fillRR(c, 80, 1000, 90, 90, 10, '#B0603A'); for (let i = 0; i < 6; i++) { c.save(); c.translate(125, 1000); c.rotate(-1.2 + i * .48); ell(c, 0, -60, 16, 50, '#3F8A4E'); c.restore(); }
  // łóżko z kołdrą w kratkę
  fillRR(c, 60, 1180, 620, 260, 30, '#2E4A7A'); for (let r = 0; r < 4; r++) for (let q = 0; q < 8; q++) if ((r + q) % 2) fillRR(c, 80 + q * 74, 1200 + r * 56, 70, 52, 6, '#3B5E96'); fillRR(c, 80, 1120, 200, 90, 30, '#E8E4DA');
  c.fillStyle = '#2E2430'; c.fillRect(0, 1440, W, 480); fillRR(c, 160, 1560, 760, 240, 120, '#C24E6A'); for (let i = 0; i < 6; i++) circ(c, 280 + i * 104, 1680, 22, 'rgba(255,255,255,.18)'); // okrągły dywan
  if (o.dark) { c.fillStyle = 'rgba(4,6,12,.45)'; c.fillRect(0, 0, W, H); }
}
// salon: meblościanka z szufladą, telewizor, kanapa, dywan, akwarium, zegar ścienny
function livingRoom(c, lt, o = {}) {
  c.fillStyle = '#4A3E36'; c.fillRect(0, 0, W, 1420); for (let r = 0; r < 18; r++) { c.fillStyle = 'rgba(255,255,255,.035)'; c.fillRect(0, r * 80, W, 3); }
  fillRR(c, 80, 300, 920, 1100, 6, '#6B4A2F'); for (let r = 0; r < 3; r++) fillRR(c, 100, 330 + r * 150, 600, 130, 4, '#5A3D26');
  for (let i = 0; i < 12; i++) fillRR(c, 120 + i * 46, 350 + hash(i) * 30, 34, 100 - hash(i) * 30, 3, ['#E85A4F', '#4FA8E8', '#F5C542', '#30A46C', '#7B4FC9', '#E8E4DA'][i % 6]);
  for (let i = 0; i < 4; i++) { c.save(); c.translate(160 + i * 140, 560); fillRR(c, -26, -40, 52, 70, 8, ['#C9D6E0', '#E8D27A', '#C9D6E0', '#E8D27A'][i]); c.restore(); } // kryształy
  fillRR(c, 740, 330, 240, 420, 4, '#2A2D36'); fillRR(c, 756, 346, 208, 150, 4, '#0B0F1C'); txt(c, '00:51', 860, 420, 34, '#5FD0FF', 800); // telewizor/dekoder
  // szuflady
  for (let i = 0; i < 3; i++) { const open = o.drawer && i === 1 ? o.drawer : 0; fillRR(c, 100, 820 + i * 150 + 0, 600, 130, 4, '#5A3D26'); if (open) { fillRR(c, 90, 830 + i * 150, 620, 140 + 40 * open, 6, '#7A5634'); fillRR(c, 300, 840 + i * 150, 200, 90, 6, '#F2E6C0'); txt(c, 'NA WAKACJE', 400, 885 + i * 150, 22, '#7A2E2E', 900); } fillRR(c, 360, 880 + i * 150 + (open ? 40 : 0), 80, 16, 8, '#C9A15A'); }
  // akwarium z rybkami
  fillRR(c, 740, 820, 240, 170, 8, '#2A6A8A'); for (let k = 0; k < 4; k++) { const fx = 760 + ((lt * 30 + k * 60) % 200), fy = 860 + k * 28; ell(c, fx, fy, 12, 7, ['#F5A142', '#E85A4F', '#F5C542', '#FFFFFF'][k]); }
  c.fillStyle = '#3A2A20'; c.fillRect(0, 1420, W, 500); fillRR(c, 120, 1500, 840, 300, 20, '#8E2F3A'); for (let i = 0; i < 6; i++) { c.strokeStyle = '#E8C77A'; c.lineWidth = 5; c.beginPath(); c.moveTo(200 + i * 130, 1560); c.lineTo(250 + i * 130, 1650); c.lineTo(200 + i * 130, 1740); c.lineTo(150 + i * 130, 1650); c.closePath(); c.stroke(); }
  { const g = c.createRadialGradient(860, 420, 20, 860, 600, 600); g.addColorStop(0, 'rgba(95,208,255,.18)'); g.addColorStop(1, 'rgba(95,208,255,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(200, 200, 880, 1000); c.restore(); }
}
// ekran połączenia: zdjęcie kontaktu, imię, czas rozmowy, przyciski
function callScreen(c, lt, o = {}) {
  bigPhone(c, (cc, x, y, w, h) => {
    const g = cc.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#2A2F45'); g.addColorStop(1, '#0E1018'); cc.fillStyle = g; cc.fillRect(x, y, w, h);
    txt(cc, o.sub || 'połączenie przychodzące', x + w / 2, y + 120, 26, 'rgba(255,255,255,.6)', 600);
    circ(cc, x + w / 2, y + 300, 120, '#E8C4A8'); circ(cc, x + w / 2, y + 260, 60, '#F2C6A6'); c.save(); cc.beginPath(); cc.arc(x + w / 2, y + 300, 120, 0, 7); cc.clip(); fillRR(cc, x + w / 2 - 90, y + 330, 180, 120, 60, '#7A2E52'); circ(cc, x + w / 2, y + 230, 66, '#3B2A22'); circ(cc, x + w / 2, y + 262, 50, '#F2C6A6'); cc.restore(); // zdjęcie mamy
    txt(cc, o.name || 'Mama ❤', x + w / 2, y + 480, 52, '#FFFFFF', 900);
    if (o.timer != null) txt(cc, '00:' + String(Math.floor(o.timer)).padStart(2, '0'), x + w / 2, y + 540, 30, 'rgba(255,255,255,.7)', 700);
    if (o.wave) for (let i = 0; i < 18; i++) { const hh = 10 + Math.abs(Math.sin(lt * 9 + i * .8)) * 60 * o.wave; fillRR(cc, x + 120 + i * 22, y + 640 - hh / 2, 12, hh, 6, 'rgba(255,255,255,.7)'); }
    if (o.incoming) { const p = .5 + .5 * Math.sin(lt * 6); circ(cc, x + 150, y + h - 200, 60 + p * 10, 'rgba(232,52,63,.3)'); circ(cc, x + 150, y + h - 200, 56, '#E8343F'); circ(cc, x + w - 150, y + h - 200, 60 + p * 10, 'rgba(48,164,108,.3)'); circ(cc, x + w - 150, y + h - 200, 56, '#30A46C'); txt(cc, '✆', x + w - 150, y + h - 198, 50, '#fff', 900); txt(cc, '✆', x + 150, y + h - 198, 50, '#fff', 900); }
    else { circ(cc, x + w / 2, y + h - 200, 56, '#E8343F'); txt(cc, '✆', x + w / 2, y + h - 198, 50, '#fff', 900); for (let i = 0; i < 3; i++) { circ(cc, x + 140 + i * 170, y + h - 380, 44, 'rgba(255,255,255,.14)'); } }
  }, 1, o.y ?? 300);
}
// wesele w okienku: parkiet, światła disco, stoły z obrusem, tort
function weddingInset(c, lt, x, y, w, h, talk) {
  fillRR(c, x - 14, y - 14, w + 28, h + 28, 24, '#0E0F12'); c.save(); c.beginPath(); c.roundRect(x, y, w, h, 16); c.clip();
  c.fillStyle = '#2A1E3A'; c.fillRect(x, y, w, h); for (let k = 0; k < 8; k++) { const cx2 = x + hash(k) * w, cy2 = y + hash(k + 3) * h * .6; circ(c, cx2, cy2, 30 + 20 * Math.sin(lt * 3 + k), `rgba(${['255,90,160', '90,200,255', '255,220,90'][k % 3]},.35)`); }
  fillRR(c, x, y + h * .7, w, h * .3, 0, '#4A2A20'); fillRR(c, x + 20, y + h * .62, w * .5, 30, 6, '#F2F2EE'); circ(c, x + w * .2, y + h * .55, 30, '#F5E6C8');
  person(c, 'kobieta', x + w * .7, y + h + 120, 1.0, { t: lt, look: -1, phone: 2, aR: 2.0, talk, mouth: talk ? null : 'smile' }); fillRR(c, x + w * .7 - 40, y + h + 120 - 175, 80, 24, 8, '#7A2E52');
  c.restore(); txt(c, 'WESELE CIOCI · RADOM', x + w / 2, y + h + 44, 22, '#F5C542', 900);
}


// ===== SAM W DOMU: tła i rekwizyty =====
// widok z okna Kuby: blok naprzeciw z numerem 12, szyld „SKLEP U ZBYSZKA 24h”, przystanek KASZTANOWA, latarnia, śnieg, auta
function streetView(c, lt, x, y, w, h, o = {}) {
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.translate(x, y); c.scale(w / 1080, h / 1080);
  const sky = c.createLinearGradient(0, 0, 0, 600); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#141A2E'); c.fillStyle = sky; c.fillRect(0, 0, 1080, 1080);
  fillRR(c, 120, 60, 760, 560, 0, '#232A42'); for (let r = 0; r < 6; r++) for (let q = 0; q < 7; q++) { const lit = hash(r * 7 + q + 11) > .7; fillRR(c, 150 + q * 104, 90 + r * 84, 60, 50, 3, lit ? '#E8B860' : '#111628'); }
  fillRR(c, 820, 80, 60, 40, 4, '#E8E4DA'); txt(c, '12', 850, 101, 26, '#1E5AA8', 900); // numer bloku
  c.fillStyle = '#1A2034'; c.fillRect(120, 560, 760, 60);
  // sklep na parterze z szyldem
  fillRR(c, 160, 600, 420, 200, 4, '#2A2E38'); fillRR(c, 180, 680, 380, 120, 4, '#F2F6E8'); const on = .8 + .2 * Math.sin(lt * 9); fillRR(c, 170, 610, 400, 60, 8, `rgba(40,200,120,${on})`); txt(c, 'SKLEP U ZBYSZKA 24h', 370, 641, 30, '#FFFFFF', 900);
  c.fillStyle = '#DDE2EC'; c.fillRect(0, 800, 1080, 280); c.fillStyle = '#121624'; c.fillRect(0, 900, 1080, 180);
  // przystanek
  fillRR(c, 680, 700, 200, 16, 4, '#5E6670'); c.fillStyle = '#9AA3AE'; c.fillRect(690, 716, 8, 100); c.fillRect(862, 716, 8, 100); fillRR(c, 900, 640, 50, 50, 25, '#F5C542'); txt(c, 'A', 925, 666, 28, '#14161B', 900); c.fillStyle = '#9AA3AE'; c.fillRect(922, 690, 6, 130); txt(c, 'KASZTANOWA', 780, 690, 22, '#E8E4DA', 900);
  // latarnia i postać pod nią (opcjonalnie)
  c.fillStyle = '#20242F'; c.fillRect(600, 520, 10, 300); fillRR(c, 572, 512, 66, 14, 7, '#2A2F3C'); { const g = c.createRadialGradient(605, 530, 6, 605, 800, 300); g.addColorStop(0, 'rgba(255,200,120,.45)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(300, 520, 610, 480); }
  if (o.man) { person(c, 'sasiad', 640, 860, .85, { t: lt, mouth: 'grin', look: 0, lookY: -1, still: true, aR: 2.6 + Math.sin(lt * 5) * .2, phone: 1 }); const hx = 640 + 40, hy2 = 860 - 230; const g = c.createRadialGradient(hx, hy2, 2, hx, hy2, 70); g.addColorStop(0, 'rgba(220,235,255,.95)'); g.addColorStop(1, 'rgba(220,235,255,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(hx - 70, hy2 - 70, 140, 140); c.restore(); }
  // auta
  for (const [ax, col] of [[60, '#3A4052'], [330, '#5A2A30']]) { fillRR(c, ax, 840, 230, 60, 22, col); fillRR(c, ax + 40, 805, 140, 50, 18, col); c.fillStyle = '#E8EDF5'; c.fillRect(ax + 40, 798, 140, 9); }
  for (let k = 0; k < 60; k++) circ(c, hash(k) * 1080, (hash(k + 9) * 1080 + lt * 70) % 1080, 2 + hash(k + 3) * 3, 'rgba(235,240,255,.75)');
  c.restore();
}
// pokój Kuby: biurko gamingowe z monitorem i podświetleniem RGB, fotel, plakat nad łóżkiem, półka z figurkami, okno na ulicę
function kubaRoom(c, lt, o = {}) {
  c.fillStyle = '#2C3346'; c.fillRect(0, 0, W, 1440); for (let r = 0; r < 20; r++) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(0, r * 76, W, 3); }
  // okno
  fillRR(c, 60, 320, 380, 520, 6, '#05070F'); streetView(c, lt, 60, 320, 380, 520, { man: o.man });
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 14; c.strokeRect(60, 320, 380, 520); c.fillStyle = '#E8E4DA'; c.fillRect(243, 320, 14, 520); c.fillStyle = 'rgba(230,225,215,.22)'; for (let i = 0; i < 4; i++) c.fillRect(60 + i * 20, 320, 12, 520);
  fillRR(c, 40, 840, 420, 22, 4, '#E8E4DA'); for (let i = 0; i < 8; i++) fillRR(c, 80 + i * 44, 870, 30, 120, 6, '#D6D1C2'); // kaloryfer
  // plakat nad łóżkiem (gra) i półka z figurkami
  fillRR(c, 520, 220, 260, 180, 4, '#1A1030'); c.fillStyle = '#7B4FC9'; c.beginPath(); c.moveTo(560, 380); c.lineTo(650, 250); c.lineTo(740, 380); c.fill(); txt(c, 'LEVEL 94', 650, 300, 26, '#F5C542', 900);
  fillRR(c, 820, 260, 220, 14, 3, '#6B4A2F'); for (let i = 0; i < 4; i++) { circ(c, 850 + i * 52, 236, 14, ['#E85A4F', '#4FA8E8', '#F5C542', '#30A46C'][i]); fillRR(c, 840 + i * 52, 244, 20, 18, 4, ['#E85A4F', '#4FA8E8', '#F5C542', '#30A46C'][i]); }
  // biurko z monitorem, klawiatura RGB, myszka, puszka
  fillRR(c, 500, 1000, 560, 26, 4, '#1E1E24'); c.fillStyle = '#16161A'; c.fillRect(520, 1026, 16, 400); c.fillRect(1024, 1026, 16, 400);
  fillRR(c, 560, 640, 440, 290, 12, '#0E0F12'); fillRR(c, 574, 654, 412, 250, 6, o.screen ? '#0B1420' : '#1A2A40'); c.fillStyle = '#16161A'; c.fillRect(770, 930, 20, 70); fillRR(c, 720, 990, 120, 12, 4, '#16161A');
  if (o.screen) o.screen(c, 574, 654, 412, 250); else { fillRR(c, 574, 780, 412, 124, 0, '#2E4A2E'); for (let i = 0; i < 5; i++) fillRR(c, 600 + i * 76, 720 - hash(i) * 60, 50, 60 + hash(i) * 60, 3, '#4A5A70'); }
  for (let i = 0; i < 10; i++) fillRR(c, 600 + i * 24, 976, 20, 14, 3, `hsl(${(lt * 120 + i * 36) % 360},80%,60%)`); fillRR(c, 900, 974, 30, 20, 10, '#2A2D36'); fillRR(c, 960, 960, 24, 36, 6, '#30A46C');
  { const g = c.createLinearGradient(0, 1026, 0, 1080); g.addColorStop(0, `hsla(${(lt * 120) % 360},80%,60%,.5)`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(500, 1026, 560, 54); }
  // podłoga, dywan, łóżko z kocem
  c.fillStyle = '#3A2E28'; c.fillRect(0, 1440, W, 480); fillRR(c, 120, 1540, 800, 260, 20, '#3E5A7A'); for (let i = 0; i < 9; i++) c.fillRect(140 + i * 90, 1540, 30, 260);
  if (o.dark) { c.fillStyle = 'rgba(3,5,10,.5)'; c.fillRect(0, 0, W, H); }
  // poświata monitora
  c.save(); c.globalCompositeOperation = 'lighter'; const mg = c.createRadialGradient(780, 780, 20, 780, 900, 700); mg.addColorStop(0, 'rgba(120,170,255,.28)'); mg.addColorStop(1, 'rgba(120,170,255,0)'); c.fillStyle = mg; c.fillRect(100, 300, 980, 1300); c.restore();
}
// fotel gamingowy (z tyłu postaci siedzącej)
function gamingChair(c, x, y) { fillRR(c, x - 90, y - 420, 180, 330, 40, '#1E1E24'); fillRR(c, x - 60, y - 400, 120, 40, 16, '#D7263D'); fillRR(c, x - 100, y - 120, 200, 40, 16, '#1E1E24'); c.fillStyle = '#16161A'; c.fillRect(x - 8, y - 80, 16, 70); fillRR(c, x - 80, y - 14, 160, 14, 6, '#16161A'); }
// czat w grze (na monitorze lub w dużym ujęciu)
function gameChat(c, lt, msgs, x, y, w, h, o = {}) {
  fillRR(c, x, y, w, h, 18, 'rgba(10,12,20,.94)'); fillRR(c, x, y, w, 70, 18, '#1B2133'); circ(c, x + 44, y + 35, 22, '#30A46C'); txt(c, o.name || 'Szymek_14', x + 80, y + 35, 30, '#FFFFFF', 900, 'left');
  txt(c, o.status || '● online · rozmowa głosowa', x + w - 24, y + 35, 22, o.off ? '#8A8F9A' : '#30A46C', 800, 'right');
  let yy = y + 100; for (const [t0, text, mine] of msgs) { if (lt < t0) continue; const p = back(clamp((lt - t0) / .3)); const bw = Math.min(w - 80, 60 + text.length * 15), bx = mine ? x + w - 30 - bw : x + 30;
    c.save(); c.translate(bx + (mine ? bw : 0), yy); c.scale(p, p); c.translate(-(bx + (mine ? bw : 0)), -yy); fillRR(c, bx, yy, bw, 64, 30, mine ? '#3B6FE0' : '#2A2C38'); txt(c, text, bx + 24, yy + 33, 28, '#FFFFFF', 700, 'left'); c.restore(); yy += 80; }
  if (o.photo && lt > o.photo) { const p = back(clamp((lt - o.photo) / .3)); c.save(); c.translate(x + w - 30, yy); c.scale(p, p); c.translate(-(x + w - 30), -yy); streetView(c, lt, x + w - 330, yy, 300, 300); c.strokeStyle = '#3B6FE0'; c.lineWidth = 6; c.strokeRect(x + w - 330, yy, 300, 300); c.restore(); }
}
// lornetka (POV z bloku naprzeciw): dwa koła, w środku okno Kuby
function binocularPOV(c, lt, inner) {
  c.fillStyle = '#020204'; c.fillRect(0, 0, W, H);
  c.save(); c.beginPath(); c.arc(360, 960, 330, 0, 7); c.arc(720, 960, 330, 0, 7); c.clip(); inner(c); const vg = c.createRadialGradient(540, 960, 260, 540, 960, 560); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.9)'); c.fillStyle = vg; c.fillRect(0, 600, W, 720); c.restore();
  c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 2; c.beginPath(); c.moveTo(540, 900); c.lineTo(540, 1020); c.moveTo(480, 960); c.lineTo(600, 960); c.stroke();
}


// ===== WINDA: bardzo szczegółowe tła =====
const FL = 9; // piętro Kuby
// ściana klatki: kremowa góra, zielona lamperia, odpryski, rysy
function stairWall(c, x, y, w, h, split) {
  c.fillStyle = '#D8D2BE'; c.fillRect(x, y, w, h); c.fillStyle = '#3F6B55'; c.fillRect(x, y + split, w, h - split); c.fillStyle = '#2F5543'; c.fillRect(x, y + split, w, 10);
  for (let i = 0; i < 26; i++) { const px = x + hash(i + 3) * w, py = y + split + 20 + hash(i + 7) * (h - split - 40); c.fillStyle = 'rgba(230,225,210,.35)'; c.beginPath(); c.ellipse(px, py, 4 + hash(i) * 10, 3 + hash(i + 1) * 6, hash(i + 2), 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(60,50,40,.15)'; c.lineWidth = 2; for (let i = 0; i < 10; i++) { const px = x + hash(i + 40) * w, py = y + hash(i + 50) * split; c.beginPath(); c.moveTo(px, py); c.lineTo(px + 30 + hash(i) * 50, py + hash(i + 9) * 10); c.stroke(); }
}
function terrazzo(c, x, y, w, h) { c.fillStyle = '#8E8676'; c.fillRect(x, y, w, h); for (let i = 0; i < 260; i++) { c.fillStyle = ['#B8AE98', '#6E6658', '#D1C7B0', '#5A544A'][i % 4]; c.beginPath(); c.arc(x + hash(i) * w, y + hash(i + 300) * h, 2 + hash(i + 600) * 4, 0, 7); c.fill(); } c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 3; for (let q = 0; q < 8; q++) { c.beginPath(); c.moveTo(x + q * 160, y); c.lineTo(x + q * 160 - 80, y + h); c.stroke(); } }
// lampa sufitowa w kratce, migocząca, z ćmą
function cageLamp(c, x, y, lt, on = 1, flick = 0) {
  const f = on * (flick && hash(Math.floor(lt * 13)) > .65 ? .15 : 1);
  fillRR(c, x - 50, y - 10, 100, 20, 6, '#5E6670'); c.fillStyle = `rgba(255,245,210,${.35 + .65 * f})`; c.beginPath(); c.ellipse(x, y + 34, 40, 30, 0, 0, 7); c.fill();
  c.strokeStyle = '#3A3F4C'; c.lineWidth = 4; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(x + i * 16, y + 4); c.quadraticCurveTo(x + i * 20, y + 60, x + i * 10, y + 66); c.stroke(); }
  if (f > .2) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y + 40, 8, x, y + 300, 700); g.addColorStop(0, `rgba(255,235,180,${.45 * f})`); g.addColorStop(1, 'rgba(255,235,180,0)'); c.fillStyle = g; c.fillRect(x - 700, y, 1400, 1100); c.restore();
    const mx = x + Math.sin(lt * 7) * 40, my = y + 50 + Math.cos(lt * 5) * 20; c.fillStyle = 'rgba(60,50,40,.8)'; c.beginPath(); c.ellipse(mx, my, 5, 3, lt * 9, 0, 7); c.fill(); }
}
// drzwi windy (na korytarzu): rama, dwa skrzydła, rysy, okienko, wyświetlacz, przyciski wezwania, tabliczka
function elevDoor(c, lt, x, y, w, h, o = {}) {
  fillRR(c, x - 34, y - 34, w + 68, h + 34, 6, '#7D858E'); fillRR(c, x - 20, y - 20, w + 40, h + 20, 4, '#9AA2AB');
  const p = o.open || 0, dw = w / 2 * (1 - p);
  c.fillStyle = '#2A2D36'; c.fillRect(x, y, w, h);
  if (p > 0 && o.inCab) { c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); o.inCab(c, x, y, w, h); c.restore(); }
  const dg = c.createLinearGradient(x, 0, x + w, 0); dg.addColorStop(0, '#A9B1BA'); dg.addColorStop(.5, '#CBD2D9'); dg.addColorStop(1, '#A3ABB4');
  c.fillStyle = dg; c.fillRect(x, y, dw, h); c.fillRect(x + w - dw, y, dw, h);
  c.strokeStyle = 'rgba(80,88,98,.35)'; c.lineWidth = 2; for (let i = 0; i < 9; i++) { const sx = x + hash(i + 70) * w; if (sx < x + dw || sx > x + w - dw) { c.beginPath(); c.moveTo(sx, y + 80 + hash(i) * 300); c.lineTo(sx + 26, y + 120 + hash(i + 3) * 300); c.stroke(); } }
  c.fillStyle = '#6E7680'; c.fillRect(x + dw - 2, y, 4, h); c.fillRect(x + w - dw - 2, y, 4, h);
  if (dw > 30) { fillRR(c, x + dw - 60, y + 160, 40, 90, 6, 'rgba(30,34,42,.7)'); fillRR(c, x + w - dw + 20, y + 160, 40, 90, 6, 'rgba(30,34,42,.7)'); }
  // wyświetlacz nad drzwiami
  fillRR(c, x + w / 2 - 70, y - 120, 140, 70, 8, '#101216'); txt(c, String(o.floor ?? 0), x + w / 2 + 14, y - 84, 46, '#FF3B30', 900);
  if (o.dir) { c.fillStyle = '#FF3B30'; c.beginPath(); if (o.dir < 0) { c.moveTo(x + w / 2 - 50, y - 96); c.lineTo(x + w / 2 - 30, y - 96); c.lineTo(x + w / 2 - 40, y - 74); } else { c.moveTo(x + w / 2 - 50, y - 76); c.lineTo(x + w / 2 - 30, y - 76); c.lineTo(x + w / 2 - 40, y - 96); } c.fill(); }
  // panel wezwania
  const px = x + w + 70; fillRR(c, px - 30, y + 260, 60, 130, 8, '#7F868E'); fillRR(c, px - 22, y + 270, 44, 110, 6, '#9AA2AB');
  circ(c, px, y + 325, 18, o.called ? '#FFB020' : '#D4D7DC'); if (o.called) { c.save(); c.shadowColor = '#FFB020'; c.shadowBlur = 20; circ(c, px, y + 325, 12, '#FFD27A'); c.restore(); }
  c.fillStyle = '#2A2D36'; c.beginPath(); c.moveTo(px - 7, y + 330); c.lineTo(px + 7, y + 330); c.lineTo(px, y + 318); c.fill();
  // tabliczka udźwigu
  fillRR(c, x + w + 40, y + 90, 120, 70, 4, '#E8E4DA'); txt(c, 'UDŹWIG', x + w + 100, y + 108, 14, '#14161B', 900); txt(c, '630 kg', x + w + 100, y + 128, 16, '#14161B', 900); txt(c, '8 osób', x + w + 100, y + 147, 14, '#14161B', 700);
}
// parter: drzwi wejściowe z siatką w szybie, skrzynki, tablica, kwiatek, kaloryfer, schody w górę, winda
function lobbyFull(c, lt, o = {}) {
  stairWall(c, 0, 0, W, 1440, 820);
  terrazzo(c, 0, 1440, W, 480);
  // drzwi wejściowe (lewo) — szyba z siatką, za nią śnieg
  fillRR(c, 20, 640, 210, 800, 6, '#5A3D26'); fillRR(c, 44, 680, 162, 420, 4, '#0C1220');
  c.save(); c.beginPath(); c.rect(44, 680, 162, 420); c.clip(); for (let k = 0; k < 20; k++) circ(c, 44 + hash(k) * 162, 680 + ((hash(k + 3) * 420 + lt * 60) % 420), 2.5, 'rgba(235,240,255,.8)'); c.strokeStyle = 'rgba(200,210,220,.35)'; c.lineWidth = 2; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(44 + i * 16, 680); c.lineTo(44 + i * 16 - 160, 1100); c.moveTo(44 + i * 16, 680); c.lineTo(44 + i * 16 + 160, 1100); c.stroke(); } c.restore();
  fillRR(c, 190, 1120, 24, 60, 6, '#C9A15A'); txt(c, '12', 125, 660, 22, '#E8E4DA', 900);
  if (o.doorOpen) { c.fillStyle = 'rgba(180,200,230,.12)'; c.fillRect(20, 640, 210, 800); }
  // skrzynki na listy z numerami i wystającymi listami
  fillRR(c, 270, 560, 300, 260, 6, '#6E7680'); for (let r = 0; r < 4; r++) for (let q = 0; q < 4; q++) { const n = 80 + r * 4 + q; fillRR(c, 282 + q * 72, 572 + r * 60, 64, 52, 3, '#8C939C'); c.fillStyle = '#2A2D36'; c.fillRect(290 + q * 72, 590 + r * 60, 48, 5); txt(c, String(n + 12), 314 + q * 72, 612 + r * 60, 13, '#14161B', 900); if (hash(n) > .6) fillRR(c, 296 + q * 72, 580 + r * 60, 34, 12, 2, '#F2EEE4'); }
  // tablica ogłoszeń
  fillRR(c, 290, 260, 280, 250, 6, '#B8875A'); const notes = [['PRZEGLĄD WINDY', '12.11 · 8–14'], ['ZAGINĄŁ KOT', 'rudy, „Pączek”'], ['ZEBRANIE', 'wspólnoty 20.11'], ['ZAKAZ', 'palenia na klatce']];
  notes.forEach(([a, b], i) => { c.save(); c.translate(310 + (i % 2) * 130, 280 + Math.floor(i / 2) * 110); c.rotate((hash(i + 5) - .5) * .12); fillRR(c, 0, 0, 120, 96, 3, ['#FFFFFF', '#F5E07A', '#CDE6F5', '#FFFFFF'][i]); txt(c, a, 60, 30, 12, '#14161B', 900); txt(c, b, 60, 56, 11, '#3A3F4C', 700); circ(c, 60, 6, 5, '#D7263D'); c.restore(); });
  // winda w środku
  elevDoor(c, lt, 640, 560, 300, 880, { open: o.elevOpen || 0, floor: o.floor ?? 0, dir: o.dir, called: o.called, inCab: o.inCab });
  // kaloryfer i kwiatek w donicy
  fillRR(c, 260, 1180, 260, 180, 8, '#E8E4DA'); for (let i = 0; i < 9; i++) fillRR(c, 268 + i * 28, 1190, 20, 160, 6, '#D6D1C2');
  fillRR(c, 520, 1300, 90, 120, 12, '#B0603A'); for (let i = 0; i < 7; i++) { c.save(); c.translate(565, 1300); c.rotate(-1.3 + i * .43); ell(c, 0, -80, 20, 70, i % 2 ? '#3F8A4E' : '#357A43'); c.restore(); }
  // wycieraczka i mokre ślady butów
  fillRR(c, 30, 1450, 220, 70, 8, '#3A2E24'); if (o.prints) for (let i = 0; i < 7; i++) ell(c, 260 + i * 60, 1560 + (i % 2) * 26, 16, 9, 'rgba(60,70,90,.35)');
  // kosz i graffiti
  fillRR(c, 1000, 1280, 60, 150, 8, '#2A2D36'); txt(c, 'KS SOKÓŁ', 1010, 1100, 22, 'rgba(40,40,60,.35)', 900);
  cageLamp(c, 540, 40, lt, o.lightOff ? 0 : 1, o.flick);
}
// wnętrze kabiny: stal szczotkowana, lustro, poręcz, panel z Braille’em, ALARM, STOP, wyświetlacz, naklejka UDT, kratka wentylatora, graffiti
function cabFull(c, lt, o = {}) {
  c.fillStyle = '#8C939C'; c.fillRect(0, 0, W, H);
  c.strokeStyle = 'rgba(255,255,255,.08)'; c.lineWidth = 2; for (let i = 0; i < 120; i++) { c.beginPath(); c.moveTo(0, i * 16); c.lineTo(W, i * 16 + 4); c.stroke(); }
  // sufit z panelem świetlnym i wentylatorem
  fillRR(c, 0, 0, W, 170, 0, '#5E6670'); const fl = o.flicker && hash(Math.floor(lt * 14)) > .55 ? .15 : 1; fillRR(c, 220, 50, 640, 70, 12, `rgba(255,252,235,${fl})`); c.strokeStyle = 'rgba(0,0,0,.2)'; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(220 + i * 54, 50); c.lineTo(220 + i * 54, 120); c.stroke(); }
  circ(c, 960, 90, 40, '#3A3F4C'); for (let i = 0; i < 6; i++) { c.save(); c.translate(960, 90); c.rotate(lt * 8 + i); fillRR(c, -4, -34, 8, 30, 3, '#5E6670'); c.restore(); }
  // lustro (lewa ściana) z odbiciem
  fillRR(c, 60, 260, 360, 1000, 8, '#5E6670'); fillRR(c, 76, 276, 328, 968, 6, '#B8C6D0'); if (o.mirror) { c.save(); c.beginPath(); c.rect(76, 276, 328, 968); c.clip(); c.globalAlpha = .55; o.mirror(c); c.restore(); } c.fillStyle = 'rgba(255,255,255,.22)'; c.beginPath(); c.moveTo(100, 276); c.lineTo(160, 276); c.lineTo(100, 400); c.fill();
  // poręcz
  fillRR(c, 40, 1130, 1000, 22, 11, '#C9CDD2'); for (const hx of [80, 1000]) fillRR(c, hx, 1130, 14, 60, 4, '#9AA2AB');
  // panel
  const px = 780, py = 420; fillRR(c, px, py, 200, 560, 12, '#5E6670'); fillRR(c, px + 12, py + 12, 176, 536, 8, '#9AA2AB');
  fillRR(c, px + 30, py + 26, 140, 60, 6, '#101216'); txt(c, String(o.floor ?? 0), px + 100, py + 57, 40, '#FF3B30', 900);
  for (let n = 0; n <= 10; n++) { const col = n % 2, row = Math.floor(n / 2), bx = px + 60 + col * 80, by = py + 140 + row * 58; const lit = (o.lit || []).includes(n); circ(c, bx, by, 22, lit ? '#FFB020' : '#D4D7DC'); if (lit) { c.save(); c.shadowColor = '#FFB020'; c.shadowBlur = 14; circ(c, bx, by, 15, '#FFD27A'); c.restore(); } txt(c, String(n), bx, by + 1, 18, '#14161B', 900); for (let d = 0; d < 3; d++) circ(c, bx + 28, by - 6 + d * 6, 1.6, '#2A2D36'); }
  fillRR(c, px + 30, py + 470, 60, 50, 10, o.alarm ? '#FFE36A' : '#F5C542'); txt(c, '🔔', px + 60, py + 496, 24, '#14161B', 900);
  fillRR(c, px + 110, py + 470, 60, 50, 10, o.stop ? '#FF3B30' : '#C23A3A'); txt(c, 'STOP', px + 140, py + 496, 14, '#FFFFFF', 900);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) circ(c, px + 70 + i * 20, py + 548 + j * 10, 2.5, '#3A3F4C'); // głośnik
  // naklejki: UDT i instrukcja awaryjna
  fillRR(c, 800, 1010, 160, 90, 6, '#E8E4DA'); txt(c, 'UDT', 880, 1030, 18, '#1E5AA8', 900); txt(c, 'przegląd: 10.2026', 880, 1056, 13, '#14161B', 800); txt(c, 'nr 94/12', 880, 1078, 13, '#14161B', 700);
  fillRR(c, 470, 300, 220, 120, 6, '#FFF3C4'); txt(c, 'W RAZIE AWARII', 580, 330, 15, '#C23A3A', 900); txt(c, 'naciśnij ALARM', 580, 356, 15, '#14161B', 800); txt(c, 'i czekaj na pomoc', 580, 380, 14, '#14161B', 700);
  c.strokeStyle = 'rgba(40,40,60,.35)'; c.lineWidth = 4; c.beginPath(); c.moveTo(500, 560); c.lineTo(560, 540); c.lineTo(600, 580); c.stroke(); txt(c, 'Ola+?', 560, 620, 22, 'rgba(40,40,60,.35)', 900);
  // podłoga z gumy w paski
  c.fillStyle = '#3A3F4C'; c.fillRect(0, 1440, W, 480); c.fillStyle = 'rgba(0,0,0,.25)'; for (let i = 0; i < 30; i++) c.fillRect(i * 38, 1440, 14, 480);
}
// klatka: schody (półpiętro), poręcz, okno, numer piętra, włącznik z pomarańczowym światełkiem, lampa, drzwi mieszkań
function stairFull(c, lt, floor, o = {}) {
  stairWall(c, 0, 0, W, 1440, 860); terrazzo(c, 0, 1440, W, 480);
  txt(c, String(floor), 170, 470, 160, 'rgba(40,60,50,.6)', 900); txt(c, 'PIĘTRO', 170, 570, 30, 'rgba(40,60,50,.6)', 900);
  // okno na półpiętrze
  fillRR(c, 720, 140, 300, 340, 6, '#0B1020'); for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) if (hash(r * 3 + q + floor) > .55) fillRR(c, 750 + q * 90, 170 + r * 76, 46, 36, 2, '#E8B860'); for (let k = 0; k < 12; k++) circ(c, 720 + hash(k) * 300, 140 + ((hash(k + 3) * 340 + lt * 50) % 340), 2.2, 'rgba(235,240,255,.75)');
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 14; c.strokeRect(720, 140, 300, 340); c.fillStyle = '#E8E4DA'; c.fillRect(864, 140, 12, 340);
  // schody: stopnie z nosami, cienie
  for (let i = 0; i < 13; i++) { const sx = 60 + i * 64, sy = 1460 - i * 62; fillRR(c, sx, sy, 300, 18, 3, '#A49C88'); c.fillStyle = '#7A7262'; c.fillRect(sx, sy + 18, 300, 44); c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(sx, sy + 18, 300, 8); }
  // poręcz: metalowe tralki + drewniany pochwyt
  c.strokeStyle = '#2A2D36'; c.lineWidth = 6; for (let i = 0; i < 13; i++) { c.beginPath(); c.moveTo(70 + i * 64, 1240 - i * 62); c.lineTo(70 + i * 64, 1460 - i * 62); c.stroke(); }
  c.strokeStyle = '#6B4A2F'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(40, 1260); c.lineTo(900, 440); c.stroke(); c.lineCap = 'butt';
  // włącznik z pomarańczową lampką (czasowy)
  fillRR(c, 40, 760, 54, 74, 8, '#E8E4DA'); fillRR(c, 52, 772, 30, 50, 6, '#D6D1C2'); const sw = o.switchGlow ?? 1; c.save(); c.shadowColor = '#FF9A2A'; c.shadowBlur = 16 * sw; circ(c, 67, 812, 6, sw ? '#FF9A2A' : '#7A4A20'); c.restore();
  // licznik/skrzynka elektryczna
  fillRR(c, 960, 560, 100, 150, 6, '#8C939C'); txt(c, '⚡', 1010, 630, 40, '#F5C542', 900);
  cageLamp(c, 540, 40, lt, o.lightOff ? 0 : 1, o.flick);
}
// korytarz 9. piętra: drzwi 93, 94 (Kuby), 95, winda, wycieraczki, numer piętra
function landing9(c, lt, o = {}) {
  stairWall(c, 0, 0, W, 1440, 860); terrazzo(c, 0, 1440, W, 480);
  txt(c, '9', 540, 200, 120, 'rgba(40,60,50,.55)', 900);
  elevDoor(c, lt, 60, 600, 280, 840, { open: o.elevOpen || 0, floor: o.floor ?? 9, inCab: o.inCab, called: false });
  // drzwi 94
  quilted(c, 560, 560, 300, 880, '#6B4A2F', '#583B24', '#C9A15A', 60); c.strokeStyle = '#3A2818'; c.lineWidth = 12; c.strokeRect(560, 560, 300, 880);
  fillRR(c, 670, 600, 80, 44, 22, '#C9A15A'); txt(c, '94', 710, 623, 26, '#3A2A1A', 900); circ(c, 710, 700, 12, '#1B1C22'); fillRR(c, 800, 1000, 40, 70, 6, '#C9A15A'); fillRR(c, 790, 1100, 60, 18, 8, '#C9A15A');
  fillRR(c, 560, 1440, 300, 50, 8, '#7A5634'); txt(c, 'WITAMY', 710, 1466, 22, '#C9A15A', 900);
  // drzwi 95 (prawo, kawałek)
  quilted(c, 950, 560, 200, 880, '#4A3A30', '#3A2E24', '#9C7A43', 60); fillRR(c, 960, 600, 60, 36, 18, '#C9A15A'); txt(c, '95', 990, 619, 20, '#3A2A1A', 900);
  fillRR(c, 20, 760, 54, 74, 8, '#E8E4DA'); c.save(); const sw = o.switchGlow ?? 1; c.shadowColor = '#FF9A2A'; c.shadowBlur = 16 * sw; circ(c, 47, 812, 6, sw ? '#FF9A2A' : '#7A4A20'); c.restore();
  cageLamp(c, 540, 40, lt, o.lightOff ? 0 : 1, o.flick);
}

function cabMini(c, x, y, w, h, lt, o = {}, who) { c.save(); c.translate(x + w / 2, y); c.scale(w / 760, h / 1560); c.translate(-540, -160); cabFull(c, lt, o); if (who) who(c); c.restore(); }

// ===================== v2: „Nie przytrzymuj drzwi!” — nowe tła =====================
function bricks(c, x, y, w, h) {
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.fillStyle = '#4A2219'; c.fillRect(x, y, w, h);
  const bw = 72, bh = 28; for (let r = 0; r * bh < h; r++) for (let q = -1; q * bw < w + bw; q++) { const bx = x + q * bw + (r % 2) * bw / 2, by = y + r * bh;
    c.fillStyle = ['#7E3E2C', '#6C3324', '#8A4834', '#5E2B1F', '#764030'][Math.floor(hash(r * 31 + q * 7) * 5)]; c.fillRect(bx + 3, by + 3, bw - 6, bh - 6); }
  c.restore();
}
// drzwi windy v2: ościeżnica w trzech warstwach, szczotkowana stal, refleks, odciski palców, naklejka, listwa, próg z rowkami,
// wyświetlacz ze strzałką, panel wezwania ▲▼ z Braille’em, tabliczka pożarowa, udźwig
function elevDoor2(c, lt, x, y, w, h, o = {}) {
  fillRR(c, x - 64, y - 200, w + 128, h + 200, 4, '#B4AD9B');
  for (let i = 1; i < 7; i++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(x - 64, y - 200 + i * (h + 200) / 7, w + 128, 2); }
  c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(x + w / 2 - 1, y - 200, 2, 180);
  fillRR(c, x - 30, y - 30, w + 60, h + 30, 4, '#5E6670'); fillRR(c, x - 22, y - 22, w + 44, h + 22, 3, '#AEB6BF'); fillRR(c, x - 8, y - 8, w + 16, h + 8, 2, '#6E7680');
  const p = o.open || 0, dw = w / 2 * (1 - p);
  c.fillStyle = '#14161B'; c.fillRect(x, y, w, h);
  if (p > 0) { c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); if (o.inCab) o.inCab(c, x, y, w, h); else { c.fillStyle = '#C8C4B4'; c.fillRect(x, y, w, h); } c.restore(); }
  c.save(); c.beginPath(); c.rect(x, y, dw, h); c.rect(x + w - dw, y, dw, h); c.clip();
  const g = c.createLinearGradient(x, 0, x + w, 0); g.addColorStop(0, '#949CA6'); g.addColorStop(.3, '#C6CDD4'); g.addColorStop(.5, '#D9DEE3'); g.addColorStop(.7, '#C0C7CE'); g.addColorStop(1, '#8E96A0');
  c.fillStyle = g; c.fillRect(x, y, w, h);
  c.strokeStyle = 'rgba(255,255,255,.09)'; c.lineWidth = 1; for (let k = 0; k < w; k += 4) { c.beginPath(); c.moveTo(x + k, y); c.lineTo(x + k, y + h); c.stroke(); }
  c.fillStyle = 'rgba(255,255,255,.14)'; c.beginPath(); c.moveTo(x + w * .18, y); c.lineTo(x + w * .34, y); c.lineTo(x + w * .08, y + h); c.lineTo(x - w * .08, y + h); c.fill();
  for (let i = 0; i < 9; i++) ell(c, x + w / 2 + (hash(i + 11) - .5) * w * .7, y + h * .42 + hash(i + 12) * h * .22, 9, 13, 'rgba(80,70,60,.13)');
  c.strokeStyle = 'rgba(70,76,86,.35)'; c.lineWidth = 2; for (let i = 0; i < 6; i++) { const sx = x + hash(i + 70) * w, sy = y + h * .6 + hash(i) * h * .3; c.beginPath(); c.moveTo(sx, sy); c.lineTo(sx + 22, sy + 30); c.stroke(); }
  c.restore();
  if (dw > 60) { const sx = x + dw - 50; c.fillStyle = '#F5C542'; c.beginPath(); c.moveTo(sx, y + 360); c.lineTo(sx + 36, y + 360); c.lineTo(sx + 18, y + 328); c.fill(); txt(c, '!', sx + 18, y + 350, 18, '#14161B', 900); }
  if (dw > 2) { c.fillStyle = '#23262E'; c.fillRect(x + dw - 6, y, 6, h); c.fillRect(x + w - dw, y, 6, h); }
  // próg z rowkami
  fillRR(c, x - 24, y + h - 6, w + 48, 24, 2, '#B8BEC5'); c.fillStyle = '#7D858E'; for (let i = 0; i < (w + 40) / 12; i++) c.fillRect(x - 18 + i * 12, y + h + 2, 5, 12);
  if (p > 0 && !o.dark) { c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .5 * p; const lg = c.createLinearGradient(0, y + h, 0, y + h + 360); lg.addColorStop(0, 'rgba(255,248,225,.55)'); lg.addColorStop(1, 'rgba(255,248,225,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(x, y + h + 10); c.lineTo(x + w, y + h + 10); c.lineTo(x + w + 140, y + h + 360); c.lineTo(x - 140, y + h + 360); c.fill(); c.restore(); }
  // wyświetlacz nad drzwiami
  const dx = x + w / 2; fillRR(c, dx - 92, y - 156, 184, 96, 10, '#3A3F4C'); fillRR(c, dx - 82, y - 146, 164, 76, 6, '#07080B');
  c.save(); c.shadowColor = '#FF3B30'; c.shadowBlur = 16; txt(c, String(o.floor ?? 0), dx + 24, y - 106, 54, '#FF3B30', 900);
  if (o.dir) { c.fillStyle = '#FF3B30'; c.beginPath(); if (o.dir < 0) { c.moveTo(dx - 58, y - 122); c.lineTo(dx - 26, y - 122); c.lineTo(dx - 42, y - 92); } else { c.moveTo(dx - 58, y - 94); c.lineTo(dx - 26, y - 94); c.lineTo(dx - 42, y - 124); } c.fill(); }
  c.restore();
  // tabliczka udźwigu na ościeżnicy
  fillRR(c, dx - 60, y - 52, 120, 26, 3, '#E8E4DA'); txt(c, 'UDŹWIG 630 kg · 8 OSÓB', dx, y - 39, 11, '#14161B', 900);
  // panel wezwania
  const px = o.panelLeft ? x - 64 - 40 : x + w + 64 + 40, py = y + 300;
  fillRR(c, px - 34, py, 68, 190, 8, '#6E7680'); fillRR(c, px - 27, py + 7, 54, 176, 6, '#B3BAC2');
  for (const [k, dir] of [[0, 1], [1, -1]]) { const by = py + 50 + k * 80, lit = o.called && (o.called === dir || o.called === true);
    c.save(); if (lit) { c.shadowColor = '#FFB020'; c.shadowBlur = 22; } circ(c, px, by, 20, lit ? '#FFB020' : '#8C939C'); c.restore(); circ(c, px, by, 15, lit ? '#FFD27A' : '#D4D7DC');
    c.fillStyle = '#2A2D36'; c.beginPath(); if (dir > 0) { c.moveTo(px - 7, by + 5); c.lineTo(px + 7, by + 5); c.lineTo(px, by - 7); } else { c.moveTo(px - 7, by - 5); c.lineTo(px + 7, by - 5); c.lineTo(px, by + 7); } c.fill();
    for (let d = 0; d < 3; d++) circ(c, px + 22, by - 6 + d * 6, 1.6, '#2A2D36'); }
  fillRR(c, px - 30, py - 130, 60, 112, 4, '#FFFFFF'); c.strokeStyle = '#C23A3A'; c.lineWidth = 4; c.strokeRect(px - 26, py - 126, 52, 104);
  txt(c, 'W RAZIE', px, py - 106, 9, '#C23A3A', 900); txt(c, 'POŻARU', px, py - 92, 9, '#C23A3A', 900); txt(c, '🔥', px, py - 66, 20, '#C23A3A', 900); txt(c, 'NIE UŻYWAĆ', px, py - 38, 8, '#14161B', 900);
}
// okno nocą z widokiem na blok naprzeciwko i śnieg
function nightWindow(c, lt, x, y, w, h, seed = 0) {
  fillRR(c, x - 16, y - 16, w + 32, h + 32, 4, '#E8E4DA'); c.fillStyle = '#081022'; c.fillRect(x, y, w, h);
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip();
  c.fillStyle = '#1A2238'; c.fillRect(x + w * .12, y + h * .25, w * .8, h); for (let r = 0; r < 6; r++) for (let q = 0; q < 5; q++) fillRR(c, x + w * .16 + q * w * .15, y + h * .3 + r * h * .13, w * .09, h * .07, 2, hash(r * 5 + q + seed) > .62 ? '#E8B860' : '#121A2C');
  for (let k = 0; k < 16; k++) circ(c, x + hash(k + seed) * w, y + ((hash(k + 3) * h + lt * 55) % h), 2.2, 'rgba(235,240,255,.8)');
  c.restore(); c.strokeStyle = '#E8E4DA'; c.lineWidth = 12; c.beginPath(); c.moveTo(x + w / 2, y); c.lineTo(x + w / 2, y + h); c.moveTo(x, y + h * .32); c.lineTo(x + w, y + h * .32); c.stroke();
  fillRR(c, x - 30, y + h + 14, w + 60, 18, 4, '#CFC8B4'); for (let i = 0; i < 3; i++) ell(c, x + w * (.2 + i * .3), y + h + 10, 30, 8, 'rgba(255,255,255,.9)');
}
function timerSwitch(c, x, y, glow = 1) { fillRR(c, x, y, 58, 78, 8, '#E8E4DA'); fillRR(c, x + 12, y + 12, 34, 54, 6, '#D6D1C2'); c.save(); c.shadowColor = '#FF9A2A'; c.shadowBlur = 18 * glow; circ(c, x + 29, y + 52, 6, glow ? '#FF9A2A' : '#7A4A20'); c.restore(); txt(c, '⏱', x + 29, y + 30, 16, '#8C8676', 900); }
// KLATKA: winda tuż obok schodów, w jednym kadrze. Schody z lastryka, poręcz z tralkami, lamperia po skosie, okno na półpiętrze,
// hydrant pod biegiem, skrzynka elektryczna, wyłącznik czasowy, numer piętra na ścianie
const SFY = 1400, SX0 = 440, SRUN = 60, SRISE = 64, SN = 10;
function stairFootY(x) { const i = clamp(Math.floor((x - SX0) / SRUN), -1, SN - 1); return i < 0 ? SFY : SFY - (i + 1) * SRISE; }
function stairElev(c, lt, floor, o = {}) {
  const sl = SRISE / SRUN, topX = SX0 + SN * SRUN, topY = SFY - SN * SRISE;
  c.fillStyle = '#D8D2BE'; c.fillRect(0, 0, W, SFY);
  c.fillStyle = '#C6BFA8'; c.fillRect(0, 0, W, 54); c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 54, W, 4);
  // lamperia: pozioma przy windzie, ukośna wzdłuż schodów
  const LH = 560; c.fillStyle = '#3F6B55'; c.beginPath(); c.moveTo(0, SFY - LH); c.lineTo(SX0, SFY - LH); c.lineTo(topX, topY - LH); c.lineTo(W, topY - LH); c.lineTo(W, SFY); c.lineTo(0, SFY); c.fill();
  c.strokeStyle = '#2C4F3E'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, SFY - LH); c.lineTo(SX0, SFY - LH); c.lineTo(topX, topY - LH); c.lineTo(W, topY - LH); c.stroke();
  for (let i = 0; i < 22; i++) { const px = hash(i + 3) * W, py = SFY - 60 - hash(i + 7) * 420; c.fillStyle = 'rgba(230,225,210,.3)'; c.beginPath(); c.ellipse(px, py, 4 + hash(i) * 10, 3 + hash(i + 1) * 6, hash(i + 2), 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(60,50,40,.16)'; c.lineWidth = 2; for (let i = 0; i < 8; i++) { const px = hash(i + 40) * W, py = 90 + hash(i + 50) * 400; c.beginPath(); c.moveTo(px, py); c.lineTo(px + 30 + hash(i) * 50, py + hash(i + 9) * 14); c.lineTo(px + 50 + hash(i) * 60, py + 20); c.stroke(); }
  // numer piętra malowany na ścianie
  txt(c, floor === 0 ? 'P' : String(floor), 160, 345, 96, 'rgba(40,60,50,.55)', 900); txt(c, floor === 0 ? 'PARTER' : 'PIĘTRO', 160, 418, 24, 'rgba(40,60,50,.55)', 900);
  // okno na półpiętrze
  nightWindow(c, lt, 770, 150, 250, 330, floor);
  // skrzynka elektryczna nad poręczą
  fillRR(c, 520, 470, 150, 190, 6, '#8C939C'); fillRR(c, 530, 480, 130, 170, 4, '#9EA5AD'); txt(c, '⚡', 595, 540, 40, '#F5C542', 900); fillRR(c, 640, 560, 10, 30, 3, '#5E6670'); txt(c, 'NIE DOTYKAĆ', 595, 620, 11, '#C23A3A', 900);
  // bieg schodów: bryła, spód, stopnie
  c.fillStyle = '#B3AC97'; c.beginPath(); c.moveTo(SX0, SFY);
  for (let i = 0; i < SN; i++) { c.lineTo(SX0 + i * SRUN, SFY - (i + 1) * SRISE); c.lineTo(SX0 + (i + 1) * SRUN, SFY - (i + 1) * SRISE); }
  c.lineTo(W, topY); c.lineTo(W, topY + 150); const uy = (x) => SFY + 150 - (x - SX0) * sl; c.lineTo(W, Math.max(topY + 150, uy(W))); c.lineTo(SX0 + 150 / sl, SFY); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 8; c.beginPath(); c.moveTo(SX0 + 150 / sl, SFY); c.lineTo(topX, uy(topX)); c.lineTo(W, uy(topX)); c.stroke();
  for (let i = 0; i < SN; i++) { const sx = SX0 + i * SRUN, sy = SFY - (i + 1) * SRISE;
    fillRR(c, sx - 4, sy - 12, SRUN + 8, 16, 3, '#A49C88'); for (let k = 0; k < 5; k++) circ(c, sx + hash(i * 9 + k) * SRUN, sy - 6 + hash(k + i) * 6, 2, ['#D1C7B0', '#6E6658'][k % 2]);
    c.fillStyle = '#4E4A40'; c.fillRect(sx - 4, sy + 2, SRUN + 8, 5); c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(sx, sy + 7, 10, SRISE - 7); }
  fillRR(c, topX - 4, topY - 12, W - topX + 10, 16, 3, '#A49C88');
  // hydrant pod biegiem
  fillRR(c, 860, 1160, 150, 220, 6, '#C23A3A'); fillRR(c, 872, 1172, 126, 196, 4, '#D94A4A'); c.strokeStyle = '#F2F2EE'; c.lineWidth = 5; c.beginPath(); c.arc(935, 1270, 38, 0, 7); c.stroke(); c.beginPath(); c.arc(935, 1270, 22, 0, 7); c.stroke();
  txt(c, 'HYDRANT', 935, 1195, 16, '#FFFFFF', 900); fillRR(c, 980, 1250, 10, 40, 3, '#8A2020');
  if (o.mid) o.mid(c); // postać na schodach — za poręczą
  // poręcz: tralki + drewniany pochwyt + słupek z zawijasem
  c.strokeStyle = '#23262E'; c.lineWidth = 6; for (let i = 0; i < SN; i++) { const bx = SX0 + i * SRUN + SRUN / 2, by = SFY - (i + 1) * SRISE - 8; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx, by - 230); c.stroke(); }
  for (let bx = topX + 30; bx < W; bx += 60) { c.beginPath(); c.moveTo(bx, topY - 8); c.lineTo(bx, topY - 238); c.stroke(); }
  c.lineWidth = 4; c.beginPath(); c.moveTo(SX0, SFY - 100); c.lineTo(topX, topY - 100); c.lineTo(W, topY - 100); c.stroke();
  c.strokeStyle = '#6B4A2F'; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(SX0 - 10, SFY - 250); c.lineTo(topX, topY - 246); c.lineTo(W + 20, topY - 246); c.stroke();
  c.strokeStyle = 'rgba(255,220,170,.25)'; c.lineWidth = 5; c.beginPath(); c.moveTo(SX0 - 10, SFY - 256); c.lineTo(topX, topY - 252); c.lineTo(W + 20, topY - 252); c.stroke(); c.lineCap = 'butt';
  fillRR(c, SX0 - 22, SFY - 270, 22, 270, 4, '#23262E'); c.strokeStyle = '#6B4A2F'; c.lineWidth = 14; c.beginPath(); c.arc(SX0 - 26, SFY - 238, 16, -1.6, 2.6); c.stroke();
  // podłoga
  terrazzo(c, 0, SFY, W, H - SFY); c.fillStyle = '#3A3A34'; c.fillRect(0, SFY - 14, SX0, 14);
  // winda — tuż obok schodów
  elevDoor2(c, lt, 50, 640, 220, 760, { open: o.elevOpen || 0, floor: o.elevFloor ?? floor, dir: o.dir, called: o.called, inCab: o.inCab });
  timerSwitch(c, 6, 980, o.switchGlow ?? 1);
  if (o.lightOff) { c.fillStyle = 'rgba(2,3,8,.88)'; c.fillRect(0, 0, W, H);
    c.save(); c.shadowColor = '#FF9A2A'; c.shadowBlur = 30; circ(c, 35, 1032, 7, '#FF9A2A'); c.shadowColor = '#FF3B30'; c.shadowBlur = 24; txt(c, String(o.elevFloor ?? floor), 184, 534, 54, '#FF3B30', 900); c.restore();
    c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(160, 520, 10, 160, 520, 320); g.addColorStop(0, 'rgba(255,60,40,.22)'); g.addColorStop(1, 'rgba(255,60,40,0)'); c.fillStyle = g; c.fillRect(0, 200, 600, 700); c.restore();
    const wg = c.createRadialGradient(895, 315, 20, 895, 315, 300); wg.addColorStop(0, 'rgba(120,150,210,.18)'); wg.addColorStop(1, 'rgba(120,150,210,0)'); c.fillStyle = wg; c.fillRect(600, 0, 480, 700);
  } else cageLamp(c, 540, 40, lt, 1, o.flick);
}
// PARTER: winda obok schodów + skrzynki pocztowe, tablica ogłoszeń, drzwi wejściowe z boku
function lobbyStairs(c, lt, o = {}) {
  stairElev(c, lt, 0, Object.assign({ lightOff: false }, o));
  // tablica ogłoszeń nad skrzynką elektryczną zamiast niej
  fillRR(c, 500, 420, 200, 250, 6, '#B8875A'); [['PRZEGLĄD WINDY', '12.11'], ['ZAGINĄŁ KOT', '„Pączek”'], ['ZEBRANIE', '20.11'], ['NIE WPUSZCZAĆ', 'OBCYCH!']].forEach(([a, b], i) => {
    c.save(); c.translate(512 + (i % 2) * 94, 434 + Math.floor(i / 2) * 116); c.rotate((hash(i + 5) - .5) * .14); fillRR(c, 0, 0, 86, 100, 3, ['#FFFFFF', '#F5E07A', '#CDE6F5', '#FFD0D0'][i]); txt(c, a, 43, 34, 9, i === 3 ? '#C23A3A' : '#14161B', 900); txt(c, b, 43, 60, 10, '#3A3F4C', 800); circ(c, 43, 7, 4, '#D7263D'); c.restore(); });
  if (o.lightOff) { c.fillStyle = 'rgba(2,3,8,.88)'; c.fillRect(0, 0, W, H); }
}
// WEJŚCIE DO BLOKU z bliska: cegła, daszek ze śniegiem, drzwi z siatką w szybie (otwierane do nas), domofon z klawiaturą, numer, stopnie, ślady
function entranceFull(c, lt, o = {}) {
  c.fillStyle = '#2E3550'; c.fillRect(0, 0, W, 560);
  for (const [wx, on] of [[40, 1], [820, 0]]) { fillRR(c, wx, 110, 220, 300, 4, '#D8D2BE'); fillRR(c, wx + 14, 124, 192, 272, 2, on ? '#E8B860' : '#121A2C'); if (on) { c.fillStyle = 'rgba(160,60,50,.55)'; c.fillRect(wx + 14, 124, 50, 272); c.fillRect(wx + 156, 124, 50, 272); } c.fillStyle = '#D8D2BE'; c.fillRect(wx + 106, 124, 8, 272); fillRR(c, wx - 10, 404, 240, 16, 3, '#CFC8B4'); ell(c, wx + 110, 400, 100, 9, 'rgba(255,255,255,.9)'); }
  bricks(c, 0, 560, W, 900);
  // daszek ze śniegiem i lampą
  fillRR(c, 200, 560, 680, 70, 4, '#9A9484'); c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(200, 626, 680, 8); for (let i = 0; i < 14; i++) ell(c, 210 + i * 50, 556, 34, 16, '#EEF2F8');
  fillRR(c, 500, 640, 80, 26, 8, '#DDE3E8'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(540, 660, 10, 540, 1000, 700); lg.addColorStop(0, 'rgba(255,236,190,.5)'); lg.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = lg; c.fillRect(0, 600, W, 1300); c.restore();
  // drzwi: rama aluminiowa, skrzydło z siatką w szybie, naświetle
  const dx = 300, dy = 690, dw = 300, dh = 770; fillRR(c, dx - 26, dy - 26, 460, dh + 26, 4, '#2E3440');
  const inside = (cc, x0, y0, w0, h0) => { cc.save(); cc.beginPath(); cc.rect(x0, y0, w0, h0); cc.clip(); cc.fillStyle = '#D8D2BE'; cc.fillRect(x0, y0, w0, h0); cc.fillStyle = '#3F6B55'; cc.fillRect(x0, y0 + h0 * .55, w0, h0); fillRR(cc, x0 + 30, y0 + h0 * .2, 160, 150, 4, '#6E7680'); for (let r = 0; r < 3; r++) for (let q = 0; q < 3; q++) fillRR(cc, x0 + 38 + q * 50, y0 + h0 * .2 + 8 + r * 46, 44, 40, 2, '#8C939C'); cc.fillStyle = '#8E8676'; cc.fillRect(x0, y0 + h0 * .9, w0, h0); cc.restore(); };
  inside(c, dx, dy, 410, dh);
  const p = o.doorOpen || 0, th = p * 1.25, L = dw * Math.cos(th), e = 70 * Math.sin(th);
  c.fillStyle = '#3A4150'; c.beginPath(); c.moveTo(dx, dy); c.lineTo(dx + L, dy - e); c.lineTo(dx + L, dy + dh + e); c.lineTo(dx, dy + dh); c.fill();
  if (L > 40) { const gx = dx + L * .1, gw = L * .8, gy = dy + 50, gh = dh * .55;
    c.save(); c.beginPath(); c.moveTo(gx, gy - e * .1); c.lineTo(gx + gw, gy - e * .9); c.lineTo(gx + gw, gy + gh + e * .9); c.lineTo(gx, gy + gh + e * .1); c.clip();
    if (p < .05) inside(c, gx, gy, gw, gh); else { c.fillStyle = 'rgba(40,46,66,.9)'; c.fillRect(gx, gy - e, gw, gh + 2 * e); }
    if (o.reflect) { c.globalAlpha = o.reflect; person(c, 'obcy', gx + gw * .7, gy + gh + 80, 1.1, { t: lt, still: true, mouth: 'grin' }); c.globalAlpha = 1; }
    c.strokeStyle = 'rgba(200,210,220,.4)'; c.lineWidth = 2; for (let i = -12; i < 14; i++) { c.beginPath(); c.moveTo(gx + i * 22, gy - e); c.lineTo(gx + i * 22 + gh, gy + gh + e); c.moveTo(gx + i * 22, gy - e); c.lineTo(gx + i * 22 - gh, gy + gh + e); c.stroke(); }
    c.restore(); fillRR(c, dx + L - 40, dy + dh * .58, 16, 120, 8, '#C9CDD2'); }
  // stałe skrzydło boczne
  fillRR(c, dx + 310, dy, 100, dh, 2, '#3A4150'); c.save(); c.beginPath(); c.rect(dx + 322, dy + 50, 76, dh * .55); c.clip(); inside(c, dx + 322, dy + 50, 76, dh * .55); c.strokeStyle = 'rgba(200,210,220,.4)'; c.lineWidth = 2; for (let i = -6; i < 8; i++) { c.beginPath(); c.moveTo(dx + 322 + i * 22, dy + 50); c.lineTo(dx + 322 + i * 22 + 400, dy + 450); c.stroke(); } c.restore();
  // numer i tabliczka klatki
  fillRR(c, 720, 720, 120, 60, 6, '#2F5DA8'); txt(c, '12', 780, 750, 34, '#FFFFFF', 900); fillRR(c, 720, 790, 120, 40, 4, '#E8E4DA'); txt(c, 'm. 81–120', 780, 810, 16, '#14161B', 900);
  // domofon z klawiaturą
  const ix = 790, iy = 900; fillRR(c, ix - 6, iy - 6, 132, 262, 10, '#5E6670'); fillRR(c, ix, iy, 120, 250, 8, '#B3BAC2'); fillRR(c, ix + 12, iy + 12, 96, 40, 4, '#0E2A1A'); txt(c, o.lcd || 'KOD', ix + 60, iy + 33, 18, '#6CFF9A', 900);
  const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'C', '0', '🔔']; keys.forEach((k, i) => { const kx = ix + 24 + (i % 3) * 36, ky = iy + 76 + Math.floor(i / 3) * 34; circ(c, kx, ky, 14, o.press === k ? '#6CFF9A' : '#D4D7DC'); txt(c, k, kx, ky + 1, 13, '#14161B', 900); });
  circ(c, ix + 60, iy + 222, 14, '#2A2D36'); c.strokeStyle = '#6CFF9A'; c.lineWidth = 2; c.beginPath(); c.arc(ix + 60, iy + 222, 9, 0, 7); c.stroke();
  // stopnie, śnieg, ślady butów, rower, kosze
  fillRR(c, 220, 1460, 640, 40, 3, '#8C8676'); fillRR(c, 180, 1500, 720, 44, 3, '#7A7466'); c.fillStyle = '#E4EAF2'; c.fillRect(0, 1544, W, H - 1544); for (let i = 0; i < 16; i++) ell(c, hash(i + 70) * W, 1550, 50 + hash(i) * 60, 12, '#F2F5FA');
  for (let i = 0; i < 8; i++) ell(c, 520 + (i % 2) * 50 + Math.sin(i) * 20, 1880 - i * 46, 18, 9, 'rgba(90,100,130,.35)');
  c.strokeStyle = '#1E222C'; c.lineWidth = 8; c.beginPath(); c.arc(80, 1600, 60, 0, 7); c.stroke(); c.beginPath(); c.arc(230, 1600, 60, 0, 7); c.stroke(); c.beginPath(); c.moveTo(80, 1600); c.lineTo(150, 1520); c.lineTo(230, 1600); c.moveTo(150, 1520); c.lineTo(200, 1510); c.stroke(); ell(c, 150, 1500, 30, 8, '#F2F5FA');
  fillRR(c, 930, 1330, 140, 220, 10, '#2E6B3F'); fillRR(c, 920, 1310, 160, 30, 8, '#245633'); ell(c, 1000, 1306, 76, 12, '#F2F5FA');
}
// zbliżenie: domofon z klawiaturą zajmuje kadr, z lewej szyba drzwi — odbija się w niej sylwetka za plecami
function keypadClose(c, lt, o = {}) {
  bricks(c, 0, 0, W, H);
  c.fillStyle = '#2E3440'; c.fillRect(0, 0, 300, H); c.fillStyle = '#1A2034'; c.fillRect(30, 0, 250, H);
  c.save(); c.beginPath(); c.rect(30, 0, 250, H); c.clip();
  if (o.fig) { c.globalAlpha = o.fig * .7; person(c, 'obcy', 150, 1900, 3.2 + o.fig * .6, { t: lt, still: true, mouth: o.grin ? 'grin' : null }); c.globalAlpha = 1; }
  c.fillStyle = 'rgba(140,160,200,.12)'; c.beginPath(); c.moveTo(60, 0); c.lineTo(160, 0); c.lineTo(40, H); c.lineTo(-60, H); c.fill();
  c.strokeStyle = 'rgba(200,210,220,.35)'; c.lineWidth = 3; for (let i = -40; i < 40; i++) { c.beginPath(); c.moveTo(30 + i * 40, 0); c.lineTo(30 + i * 40 + H, H); c.moveTo(30 + i * 40, 0); c.lineTo(30 + i * 40 - H, H); c.stroke(); }
  c.restore();
  const ix = 400, iy = 260, iw = 560, ih = 1340; fillRR(c, ix - 20, iy - 20, iw + 40, ih + 40, 30, '#5E6670'); fillRR(c, ix, iy, iw, ih, 24, '#B3BAC2');
  c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 1; for (let k = 0; k < iw; k += 5) { c.beginPath(); c.moveTo(ix + k, iy); c.lineTo(ix + k, iy + ih); c.stroke(); }
  for (let i = 0; i < 5; i++) for (let j = 0; j < 9; j++) circ(c, ix + 120 + j * 40, iy + 70 + i * 30, 6, '#5E6670');
  fillRR(c, ix + 60, iy + 240, iw - 120, 160, 12, '#0E2A1A'); c.save(); c.shadowColor = '#6CFF9A'; c.shadowBlur = 18; txt(c, o.lcd || 'WPISZ KOD', ix + iw / 2, iy + 320, 60, '#6CFF9A', 900); c.restore();
  const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'C', '0', '🔔']; keys.forEach((k, i) => { const kx = ix + 130 + (i % 3) * 150, ky = iy + 520 + Math.floor(i / 3) * 150, pr = o.press === k;
    circ(c, kx, ky + 6, 58, '#6E7680'); circ(c, kx, ky + (pr ? 6 : 0), 54, pr ? '#9CFFBE' : '#E2E5E9'); txt(c, k, kx, ky + (pr ? 7 : 1), 50, '#14161B', 900); });
  circ(c, ix + iw / 2, iy + 1200, 60, '#2A2D36'); c.strokeStyle = '#6CFF9A'; c.lineWidth = 6; c.beginPath(); c.arc(ix + iw / 2, iy + 1200, 38, 0, 7); c.stroke(); txt(c, 'BRELOK', ix + iw / 2, iy + 1290, 22, '#3A3F4C', 900);
  txt(c, 'DOMOFON · KLATKA 12', ix + iw / 2, iy + 200, 26, '#3A3F4C', 900);
}
// 9. PIĘTRO v2: winda (lewo), drzwi 94 z wycieraczką, 95, schody w dół przy prawej krawędzi, okienko, włącznik
function landing9b(c, lt, o = {}) {
  c.fillStyle = '#D8D2BE'; c.fillRect(0, 0, W, 1400); c.fillStyle = '#C6BFA8'; c.fillRect(0, 0, W, 54);
  c.fillStyle = '#3F6B55'; c.fillRect(0, 840, W, 560); c.fillStyle = '#2C4F3E'; c.fillRect(0, 840, W, 10);
  for (let i = 0; i < 18; i++) { c.fillStyle = 'rgba(230,225,210,.3)'; c.beginPath(); c.ellipse(hash(i + 3) * W, 880 + hash(i + 7) * 480, 4 + hash(i) * 9, 3 + hash(i + 1) * 5, hash(i + 2), 0, 7); c.fill(); }
  txt(c, '9', 540, 210, 120, 'rgba(40,60,50,.55)', 900); txt(c, 'PIĘTRO', 540, 300, 28, 'rgba(40,60,50,.55)', 900);
  terrazzo(c, 0, 1400, W, 520);
  elevDoor2(c, lt, 50, 640, 220, 760, { open: o.elevOpen || 0, floor: o.floor ?? 9, inCab: o.inCab, dark: o.cabDark });
  timerSwitch(c, 6, 980, o.switchGlow ?? 1);
  quilted(c, 500, 560, 290, 840, '#6B4A2F', '#583B24', '#C9A15A', 60); c.strokeStyle = '#3A2818'; c.lineWidth = 12; c.strokeRect(500, 560, 290, 840);
  fillRR(c, 605, 600, 80, 44, 22, '#C9A15A'); txt(c, '94', 645, 623, 26, '#3A2A1A', 900); circ(c, 645, 720, 12, '#1B1C22'); c.strokeStyle = '#C9A15A'; c.lineWidth = 4; c.beginPath(); c.arc(645, 720, 16, 0, 7); c.stroke();
  fillRR(c, 730, 980, 38, 70, 6, '#C9A15A'); circ(c, 749, 1030, 6, '#2A1A10'); fillRR(c, 720, 1090, 60, 18, 8, '#C9A15A');
  fillRR(c, 500, 1404, 290, 46, 8, '#7A5634'); txt(c, 'WITAMY', 645, 1428, 22, '#C9A15A', 900);
  if (o.open94) { c.fillStyle = '#040508'; c.fillRect(506, 566, 278, 834); const g = c.createLinearGradient(506, 0, 784, 0); g.addColorStop(0, 'rgba(30,36,60,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(506, 566, 278, 834);
    c.fillStyle = '#583B24'; c.beginPath(); c.moveTo(500, 560); c.lineTo(440, 520); c.lineTo(440, 1450); c.lineTo(500, 1400); c.fill(); fillRR(c, 446, 1000, 10, 50, 4, '#C9A15A');
    for (let i = 0; i < 4; i++) ell(c, 560 + i * 50, 1420 + (i % 2) * 14, 14, 7, 'rgba(90,100,130,.4)'); }
  fillRR(c, 820, 700, 70, 90, 4, '#FFFFFF'); txt(c, 'DZWONEK', 855, 724, 10, '#14161B', 900); circ(c, 855, 760, 12, '#E8E4DA');
  // schody w dół przy prawej krawędzi
  c.fillStyle = '#8E8676'; c.fillRect(900, 1400, 180, 520); for (let i = 0; i < 8; i++) { const sy = 1400 + i * 64, sx = 900 + i * 40; fillRR(c, sx, sy, W - sx, 14, 3, '#A49C88'); c.fillStyle = '#6E6658'; c.fillRect(sx, sy + 14, W - sx, 50); }
  c.strokeStyle = '#23262E'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { const bx = 920 + i * 40, by = 1400 + i * 64; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx, by - 230); c.stroke(); }
  c.strokeStyle = '#6B4A2F'; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(880, 1150); c.lineTo(1120, 1150 + 240 * 1.6); c.stroke(); c.lineCap = 'butt';
  fillRR(c, 870, 1150, 20, 250, 4, '#23262E');
  if (o.lightOff) { c.fillStyle = 'rgba(2,3,8,.9)'; c.fillRect(0, 0, W, H); c.save(); c.shadowColor = '#FF9A2A'; c.shadowBlur = 30; circ(c, 35, 1032, 7, '#FF9A2A'); c.shadowColor = '#FF3B30'; c.shadowBlur = 24; txt(c, String(o.floor ?? 9), 184, 534, 54, '#FF3B30', 900); c.restore(); }
  else cageLamp(c, 540, 40, lt, 1, o.flick);
}


// ULICA PRZED BLOKIEM (bliżej): fasada z oknami (9. piętro u góry, okno 94 ciemne), parter z cegły, daszek klatki, latarnie, auta pod śniegiem, drzewo
function streetBlock(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 300); sky.addColorStop(0, '#05080F'); sky.addColorStop(1, '#141B2E'); c.fillStyle = sky; c.fillRect(0, 0, W, 300);
  c.fillStyle = '#394157'; c.fillRect(0, 110, W, 1150); c.fillStyle = '#2E354A'; c.fillRect(0, 110, W, 14);
  for (let i = 0; i < 9; i++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 248 + i * 128, W, 3); } for (let q = 1; q < 6; q++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(q * 180 - 2, 110, 3, 1150); }
  for (let r = 0; r < 8; r++) for (let q = 0; q < 6; q++) { const x = 36 + q * 180, y = 140 + r * 128, hv = hash(r * 7 + q * 13 + 3), is94 = r === 0 && q === 3, lit = o.lit94 && is94 ? true : (!is94 && hv > .5);
    fillRR(c, x - 6, y - 6, 120, 92, 3, '#C9C2A8'); fillRR(c, x, y, 108, 80, 2, lit ? (hv > .9 ? '#7FA8E0' : '#E8B860') : '#111827');
    if (lit && hv <= .9) { c.fillStyle = 'rgba(150,60,50,.55)'; c.fillRect(x, y, 22, 80); c.fillRect(x + 86, y, 22, 80); if (hv > .75) { c.fillStyle = 'rgba(60,40,30,.6)'; fillRR(c, x + 40, y + 40, 26, 40, 8, 'rgba(50,35,30,.7)'); } }
    if (lit && hv > .9) { c.fillStyle = `rgba(160,200,255,${.15 + .15 * Math.sin(lt * 9 + q)})`; c.fillRect(x, y, 108, 80); }
    c.fillStyle = '#C9C2A8'; c.fillRect(x + 52, y, 4, 80); fillRR(c, x - 10, y + 80, 128, 9, 2, '#5A6278'); ell(c, x + 54, y + 79, 54, 6, 'rgba(240,245,255,.9)');
    if (is94 && o.mark) { c.save(); c.strokeStyle = '#FF3B30'; c.lineWidth = 6; c.setLineDash([14, 10]); c.beginPath(); c.arc(x + 54, y + 40, 80, 0, 7); c.stroke(); c.restore(); } }
  txt(c, '9 →', 0 + 18, 180, 22, 'rgba(255,255,255,.35)', 900, 'left');
  bricks(c, 0, 1160, W, 360);
  // daszek klatki 12 z lampą, drzwi z siatką
  fillRR(c, 700, 1300, 300, 220, 2, '#2E3440'); fillRR(c, 720, 1320, 120, 200, 2, '#3A4150'); c.fillStyle = 'rgba(232,226,200,.75)'; c.fillRect(732, 1334, 96, 110); fillRR(c, 860, 1320, 120, 200, 2, '#3A4150');
  fillRR(c, 660, 1270, 380, 40, 3, '#9A9484'); for (let i = 0; i < 8; i++) ell(c, 680 + i * 48, 1266, 30, 12, '#EEF2F8'); fillRR(c, 800, 1310, 60, 18, 6, '#DDE3E8'); fillRR(c, 1010, 1200, 60, 36, 4, '#2F5DA8'); txt(c, '12', 1040, 1218, 22, '#FFFFFF', 900);
  c.save(); c.globalCompositeOperation = 'lighter'; const eg = c.createRadialGradient(830, 1320, 10, 830, 1500, 420); eg.addColorStop(0, 'rgba(255,236,190,.5)'); eg.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = eg; c.fillRect(380, 1200, 700, 600); c.restore();
  // chodnik, krawężnik, śnieg, ślady
  c.fillStyle = '#DCE3EC'; c.fillRect(0, 1520, W, 400); c.fillStyle = '#B8C2CF'; c.fillRect(0, 1760, W, 14); c.fillStyle = '#1A1E28'; c.fillRect(0, 1774, W, 146); for (let i = 0; i < 12; i++) ell(c, hash(i + 30) * W, 1525, 60, 10, '#F2F5FA');
  for (let i = 0; i < 14; i++) ell(c, 40 + i * 52, 1690 + (i % 2) * 20, 15, 8, 'rgba(90,100,130,.3)');
  // drzewo + ktoś pod nim
  c.fillStyle = '#1A140F'; c.fillRect(560, 1180, 26, 360); for (const [tx, ty, r] of [[573, 1120, 120], [500, 1180, 80], [650, 1170, 90]]) { circ(c, tx, ty, r, '#0E1420'); ell(c, tx, ty - r * .6, r * .7, r * .25, 'rgba(235,240,250,.55)'); }
  if (o.fig) { c.save(); c.globalAlpha = o.fig; person(c, 'obcy', 620, 1560, 1.0, { t: lt, still: true, look: -1 }); c.restore(); }
  // latarnia
  c.fillStyle = '#1E2330'; c.fillRect(140, 980, 14, 560); fillRR(c, 100, 970, 90, 22, 10, '#2E3446'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(146, 990, 6, 146, 1300, 520); lg.addColorStop(0, 'rgba(255,214,140,.55)'); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(130, 990); c.lineTo(160, 990); c.lineTo(420, 1600); c.lineTo(-140, 1600); c.fill(); c.restore();
  // auto pod śniegiem na pierwszym planie
  fillRR(c, 600, 1720, 520, 170, 50, '#5E2A2A'); fillRR(c, 700, 1640, 320, 110, 40, '#4A2222'); fillRR(c, 720, 1655, 130, 80, 16, '#121826'); fillRR(c, 870, 1655, 130, 80, 16, '#121826'); ell(c, 860, 1640, 170, 26, '#F2F5FA'); ell(c, 860, 1720, 260, 18, '#F2F5FA'); circ(c, 700, 1890, 44, '#0A0C12'); circ(c, 1010, 1890, 44, '#0A0C12'); fillRR(c, 1080, 1760, 30, 30, 8, '#FFB070');
}
// ZBLIŻENIE: zamek drzwi 94, klucz w drżącej dłoni trafia w zamek
function lockClose(c, lt, l) {
  quilted(c, 0, 0, W, H, '#6B4A2F', '#583B24', '#C9A15A', 120);
  fillRR(c, 380, 520, 320, 760, 30, '#C9A15A'); fillRR(c, 400, 540, 280, 720, 24, '#B08A48'); c.strokeStyle = 'rgba(255,240,200,.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(420, 560); c.lineTo(420, 1240); c.stroke();
  circ(c, 540, 760, 70, '#A07A3A'); circ(c, 540, 760, 56, '#C9A15A'); fillRR(c, 532, 720, 16, 80, 6, '#1B120A'); circ(c, 540, 726, 12, '#1B120A');
  c.strokeStyle = 'rgba(60,40,20,.5)'; c.lineWidth = 3; for (let i = 0; i < 9; i++) { const a = hash(i) * 6.28; c.beginPath(); c.moveTo(540 + Math.cos(a) * 30, 760 + Math.sin(a) * 30); c.lineTo(540 + Math.cos(a) * (60 + hash(i + 4) * 40), 760 + Math.sin(a) * (60 + hash(i + 4) * 40)); c.stroke(); }
  fillRR(c, 480, 1040, 120, 50, 20, '#D4AE62'); fillRR(c, 330, 1040, 200, 50, 22, '#D4AE62');
  const ins = l > 2.0, miss = l < 2.0 ? [[-90, 60], [70, -40], [-30, 20]][Math.floor(l / .7) % 3] : [0, 0], sh = ins ? 0 : 1, jx = Math.sin(lt * 47) * 7 * sh, jy = Math.cos(lt * 39) * 6 * sh;
  const kx = 540 + miss[0] * (ins ? 0 : 1) + jx, ky = 790 + miss[1] * (ins ? 0 : 1) + jy, rot = ins ? clamp((l - 2.4) / .5) * 1.4 : 0;
  c.save(); c.translate(kx, ky); c.rotate(rot);
  if (!ins) { c.fillStyle = '#D6DADF'; c.beginPath(); c.moveTo(-8, 0); c.lineTo(8, 0); c.lineTo(8, -70); c.lineTo(-2, -82); c.lineTo(-8, -70); c.fill(); for (let i = 0; i < 4; i++) c.fillRect(8, -20 - i * 14, 6, 8); }
  fillRR(c, -36, 0, 72, 90, 30, '#C9CDD2'); circ(c, 0, 60, 12, '#6B4A2F'); c.restore();
  c.strokeStyle = '#C9CDD2'; c.lineWidth = 8; c.beginPath(); c.arc(kx + 10, ky + 150, 46, 0, 7); c.stroke(); fillRR(c, kx + 40, ky + 170, 30, 110, 10, '#2F5DA8'); fillRR(c, kx - 30, ky + 180, 24, 90, 8, '#C23A3A');
  hand(c, kx + 40, ky + 110, 1.15, KINDS.kuba);
}
function shot(c, cx, cy, k, fn) { c.save(); c.translate(540, 960); c.scale(k, k); c.translate(-cx, -cy); fn(c); c.restore(); }



// ===================== MIESZKANIE KUBY (dopracowane) =====================
// przedpokój Kuby: tapeta w pasy z ornamentem, boazeria, lampa z kloszem, wieszak z kurtkami (mamy i Kuby), szafka na buty, lustro w ramie,
// unifon na ścianie, kalendarz, zdjęcia rodzinne, kaloryfer, parkiet w jodełkę, chodnik we wzór, drzwi obite z dwoma zamkami, łańcuchem i wizjerem
function kubaHall(c, lt, o = {}) {
  c.fillStyle = '#B9A47E'; c.fillRect(0, 0, W, 1420);
  for (let x = 0; x < W; x += 60) { c.fillStyle = 'rgba(120,90,50,.16)'; c.fillRect(x, 0, 22, 1100); for (let y = 30; y < 1100; y += 90) { c.fillStyle = 'rgba(255,240,210,.18)'; c.beginPath(); c.ellipse(x + 41, y + (x / 60 % 2) * 45, 7, 12, 0, 0, 7); c.fill(); } }
  c.fillStyle = '#6B4A2F'; c.fillRect(0, 1100, W, 320); for (let x = 0; x < W; x += 90) { c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(x, 1100, 4, 320); } c.fillStyle = '#4E3420'; c.fillRect(0, 1092, W, 16);
  c.fillStyle = '#E8E0CC'; c.fillRect(0, 0, W, 50); c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, 50, W, 6);
  // lampa sufitowa z kloszem
  c.fillStyle = '#3A2A1A'; c.fillRect(538, 50, 4, 70); c.fillStyle = o.lampOn ? '#F6D9A0' : '#C9B590'; c.beginPath(); c.moveTo(470, 190); c.lineTo(610, 190); c.lineTo(580, 120); c.lineTo(500, 120); c.fill(); fillRR(c, 470, 186, 140, 10, 4, '#8A6A3A');
  if (o.lampOn) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 200, 10, 540, 500, 800); g.addColorStop(0, 'rgba(255,220,160,.35)'); g.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 1420); c.restore(); }
  // wieszak z kurtkami i szalikiem, szafka na buty, buty, klucze w misce
  fillRR(c, 20, 470, 270, 26, 6, '#5A3D26'); for (let i = 0; i < 4; i++) fillRR(c, 45 + i * 66, 494, 12, 40, 4, '#C9A15A');
  fillRR(c, 30, 520, 100, 380, 36, '#B03A3A'); fillRR(c, 44, 540, 72, 30, 10, '#8A2A2A'); fillRR(c, 140, 520, 90, 330, 32, '#4A6A3A'); fillRR(c, 168, 540, 30, 220, 8, '#C9CDD2');
  for (let i = 0; i < 6; i++) fillRR(c, 235, 520 + i * 40, 40, 20, 4, i % 2 ? '#2CB5A8' : '#F2F2EE'); // szalik w paski
  fillRR(c, 20, 1180, 290, 230, 8, '#7A5634'); fillRR(c, 32, 1196, 128, 200, 6, '#8A6440'); fillRR(c, 170, 1196, 128, 200, 6, '#8A6440'); circ(c, 148, 1296, 6, '#C9A15A'); circ(c, 182, 1296, 6, '#C9A15A');
  ell(c, 230, 1170, 50, 14, '#D9D2C2'); fillRR(c, 210, 1150, 16, 20, 4, '#C9CDD2'); fillRR(c, 232, 1156, 20, 14, 4, '#2F5DA8');
  for (const [x, col] of [[50, '#F2F2EE'], [120, '#2A2D36'], [190, '#C23A3A']]) { fillRR(c, x, 1150, 56, 26, 10, col); }
  // zdjęcia rodzinne i kalendarz
  for (const [x, y, w, h] of [[60, 230, 110, 140], [190, 260, 90, 110]]) { fillRR(c, x, y, w, h, 4, '#5A3D26'); fillRR(c, x + 10, y + 10, w - 20, h - 20, 2, '#9FB3C2'); circ(c, x + w / 2, y + h / 2 - 6, 16, '#E3AC88'); fillRR(c, x + w / 2 - 22, y + h / 2 + 10, 44, 30, 10, '#2F5DA8'); }
  fillRR(c, 800, 170, 150, 200, 4, '#FFFFFF'); fillRR(c, 800, 170, 150, 46, 4, '#C23A3A'); txt(c, 'LISTOPAD', 875, 194, 18, '#FFFFFF', 900); for (let r = 0; r < 4; r++) for (let q = 0; q < 5; q++) txt(c, String(r * 5 + q + 3), 822 + q * 26, 240 + r * 32, 14, r === 2 && q === 2 ? '#C23A3A' : '#3A3F4C', 800);
  // lustro w ramie, konsola z telefonem, unifon
  fillRR(c, 790, 420, 230, 380, 16, '#6B4A2F'); fillRR(c, 806, 436, 198, 348, 10, '#B8C6D0'); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.moveTo(830, 436); c.lineTo(880, 436); c.lineTo(830, 520); c.fill();
  if (o.mirror) { c.save(); c.beginPath(); c.rect(806, 436, 198, 348); c.clip(); c.globalAlpha = .5; o.mirror(c); c.restore(); }
  fillRR(c, 780, 860, 260, 26, 6, '#5A3D26'); fillRR(c, 800, 886, 14, 200, 4, '#4E3420'); fillRR(c, 1006, 886, 14, 200, 4, '#4E3420');
  fillRR(c, 840, 820, 80, 40, 10, '#E8E4DA'); fillRR(c, 850, 806, 60, 20, 8, '#D6D1C2'); // telefon stacjonarny
  fillRR(c, 960, 620, 70, 170, 12, '#E8E4DA'); fillRR(c, 970, 636, 50, 100, 8, '#D6D1C2'); circ(c, 995, 760, 10, '#3FA066'); c.strokeStyle = '#B8B2A2'; c.lineWidth = 4; c.beginPath(); c.moveTo(995, 736); c.quadraticCurveTo(1010, 790, 990, 820); c.stroke(); // unifon
  // kaloryfer
  fillRR(c, 800, 1130, 220, 170, 8, '#E8E4DA'); for (let i = 0; i < 8; i++) fillRR(c, 808 + i * 26, 1140, 18, 150, 6, '#D6D1C2');
  // włącznik przy drzwiach
  fillRR(c, 770, 960, 40, 60, 6, '#F2EEE4'); fillRR(c, 780, 972, 20, 36, 4, '#E0DACB');
  // podłoga: parkiet w jodełkę + chodnik we wzór
  c.fillStyle = '#7A5634'; c.fillRect(0, 1420, W, 500); for (let r = 0; r < 12; r++) for (let q = 0; q < 14; q++) { c.save(); c.translate(q * 80 + (r % 2) * 40, 1430 + r * 44); c.rotate(r % 2 ? .5 : -.5); fillRR(c, -36, -9, 72, 18, 2, (q + r) % 3 ? '#8A6440' : '#74522F'); c.restore(); }
  fillRR(c, 260, 1470, 560, 420, 10, '#7A2A2A'); c.strokeStyle = '#D9B26A'; c.lineWidth = 8; c.strokeRect(290, 1500, 500, 360); c.lineWidth = 4; c.strokeRect(320, 1530, 440, 300);
  for (let i = 0; i < 5; i++) { c.save(); c.translate(540, 1680); c.rotate(i * Math.PI / 5); c.strokeStyle = 'rgba(217,178,106,.7)'; c.beginPath(); c.ellipse(0, 0, 120, 40, 0, 0, 7); c.stroke(); c.restore(); }
  for (let i = 0; i < 14; i++) { fillRR(c, 266 + i * 40, 1884, 8, 26, 3, '#D9B26A'); }
  fillRR(c, 360, 1440, 70, 30, 12, '#2CB5A8'); fillRR(c, 440, 1446, 70, 30, 12, '#2CB5A8'); // kapcie Kuby
  // drzwi: ościeżnica, obicie, dwa zamki, wizjer, łańcuch, klamka
  fillRR(c, 300, 490, 480, 940, 6, '#3A2818'); fillRR(c, 312, 502, 456, 924, 4, '#5A3D26');
  quilted(c, 330, 520, 420, 900, '#6B4A2F', '#583B24', '#C9A15A', 64); c.strokeStyle = '#3A2818'; c.lineWidth = 14; c.strokeRect(330, 520, 420, 900);
  circ(c, 540, 760, 18, '#1B1C22'); c.strokeStyle = '#C9A15A'; c.lineWidth = 6; c.beginPath(); c.arc(540, 760, 22, 0, 7); c.stroke();
  fillRR(c, 680, 840, 46, 70, 8, '#C9A15A'); circ(c, 703, 880, 7, '#2A1A10'); // górny zamek
  fillRR(c, 680, 1000, 46, 90, 8, '#C9A15A'); circ(c, 703, 1060, 8, '#2A1A10'); const kr = o.lockTurn || 0; c.save(); c.translate(703, 1060); c.rotate(kr * Math.PI / 2); fillRR(c, -4, -14, 8, 28, 3, '#2A1A10'); c.restore();
  c.save(); c.translate(700, 1153); c.rotate(o.handle || 0); fillRR(c, -60, -13, 90, 26, 10, '#C9A15A'); c.restore(); circ(c, 700, 1153, 16, '#B08A48');
  if (!o.noChain) { c.strokeStyle = '#C9CDD2'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(640 + i * 16, 920 + Math.sin(i / 5 * Math.PI) * 28, 9, 6, .3, 0, 7); c.stroke(); } fillRR(c, 720, 900, 26, 40, 6, '#C9CDD2'); }
  if (o.underLight) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(0, 1410, 0, 1560); g.addColorStop(0, `rgba(255,220,150,${.75 * o.underLight})`); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(330, 1410, 420, 150); c.restore();
    if (o.feet) { fillRR(c, 460, 1414, 54, 14, 4, 'rgba(10,8,12,.92)'); fillRR(c, 560, 1414, 54, 14, 4, 'rgba(10,8,12,.92)'); } }
}
// pokój Kuby nocą (dopracowany): okno z widokiem, biurko z monitorem i klawiaturą RGB, fotel gamingowy, łóżko z kocem w kratę, plakaty, półka z figurkami, lampka nocna, dywan
function kubaRoom2(c, lt, o = {}) {
  c.fillStyle = '#2E3A52'; c.fillRect(0, 0, W, 1420); for (let x = 0; x < W; x += 80) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(x, 0, 40, 1420); }
  c.fillStyle = '#3A2A20'; c.fillRect(0, 1420, W, 500); for (let i = 0; i < 12; i++) { c.fillStyle = 'rgba(0,0,0,.1)'; c.fillRect(0, 1440 + i * 40, W, 3); }
  // okno
  fillRR(c, 360, 260, 380, 520, 6, '#E8E4DA'); fillRR(c, 380, 280, 340, 480, 2, '#0B1020'); for (let r = 0; r < 5; r++) for (let q = 0; q < 4; q++) fillRR(c, 400 + q * 80, 300 + r * 80, 40, 40, 2, hash(r * 4 + q) > .65 ? '#E8B860' : '#121A2C'); snowfall(c, lt, 0); for (let k = 0; k < 14; k++) circ(c, 380 + hash(k) * 340, 280 + ((hash(k + 3) * 480 + lt * 50) % 480), 2.4, 'rgba(235,240,255,.8)');
  c.fillStyle = '#E8E4DA'; c.fillRect(544, 280, 12, 480); fillRR(c, 340, 780, 420, 26, 4, '#D6D1C2'); for (const x of [300, 740]) { c.fillStyle = 'rgba(70,90,140,.85)'; c.fillRect(x, 230, 60, 600); }
  // plakaty i półka
  fillRR(c, 60, 260, 220, 300, 6, '#1E1A2E'); c.fillStyle = '#8A5CF5'; c.beginPath(); c.moveTo(170, 300); c.lineTo(250, 500); c.lineTo(90, 500); c.fill(); txt(c, 'LEVEL 94', 170, 530, 26, '#F5C542', 900);
  fillRR(c, 820, 260, 200, 260, 6, '#C23A3A'); txt(c, 'KS', 920, 340, 70, '#FFFFFF', 900); txt(c, 'SOKÓŁ', 920, 420, 46, '#FFFFFF', 900); txt(c, '#7', 920, 480, 36, '#F5C542', 900);
  fillRR(c, 800, 600, 230, 16, 4, '#5A3D26'); for (let i = 0; i < 4; i++) { fillRR(c, 820 + i * 52, 560, 30, 40, 8, ['#D7263D', '#2F6FEB', '#F5C542', '#30A46C'][i]); circ(c, 835 + i * 52, 552, 12, ['#D7263D', '#2F6FEB', '#F5C542', '#30A46C'][i]); }
  // biurko z monitorem, klawiatura RGB
  fillRR(c, 40, 1000, 480, 26, 6, '#2A2D36'); fillRR(c, 60, 1026, 16, 300, 4, '#1E1E24'); fillRR(c, 480, 1026, 16, 300, 4, '#1E1E24');
  fillRR(c, 110, 720, 340, 230, 12, '#14161B'); fillRR(c, 124, 734, 312, 200, 8, o.screen ? '#1A2C50' : '#0A0C12'); fillRR(c, 266, 950, 30, 50, 4, '#14161B');
  for (let i = 0; i < 12; i++) fillRR(c, 130 + i * 24, 970, 18, 14, 3, `hsl(${(i * 30 + lt * 120) % 360},90%,60%)`);
  // fotel gamingowy
  fillRR(c, 200, 1040, 170, 300, 40, '#1E1E24'); fillRR(c, 230, 1060, 110, 40, 16, '#D7263D'); fillRR(c, 180, 1300, 210, 40, 16, '#1E1E24');
  // łóżko z kocem w kratę, poduszka
  fillRR(c, 600, 1180, 460, 220, 20, '#5A3D26'); fillRR(c, 610, 1140, 440, 140, 30, '#3A5A9A'); for (let i = 0; i < 6; i++) { c.fillStyle = 'rgba(255,255,255,.12)'; c.fillRect(620 + i * 72, 1140, 14, 140); c.fillRect(610, 1150 + i * 22, 440, 6); }
  fillRR(c, 900, 1100, 140, 70, 30, '#E8E4DA');
  // lampka nocna
  fillRR(c, 560, 1060, 30, 120, 6, '#2A2D36'); c.fillStyle = '#F6D9A0'; c.beginPath(); c.moveTo(530, 1060); c.lineTo(620, 1060); c.lineTo(600, 1010); c.lineTo(550, 1010); c.fill();
  if (o.lamp) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(575, 1060, 10, 575, 1060, 420); g.addColorStop(0, 'rgba(255,210,140,.4)'); g.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = g; c.fillRect(150, 640, 860, 860); c.restore(); }
  // dywan
  ell(c, 540, 1660, 420, 150, '#3A4A7A'); c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = 8; c.beginPath(); c.ellipse(540, 1660, 360, 120, 0, 0, 7); c.stroke();
  // światło z okna (księżyc + latarnia)
  c.save(); c.globalCompositeOperation = 'lighter'; const wg = c.createLinearGradient(550, 780, 550, 1700); wg.addColorStop(0, 'rgba(150,180,255,.22)'); wg.addColorStop(1, 'rgba(150,180,255,0)'); c.fillStyle = wg; c.beginPath(); c.moveTo(380, 800); c.lineTo(720, 800); c.lineTo(900, 1700); c.lineTo(200, 1700); c.fill(); c.restore();
}

// ===================== ODC. 2 (kontynuacja): tła =====================
// przedpokój: drzwi uchylone na łańcuch — szpara z ciemnym korytarzem, łańcuch napięty
function doorOnChain(c, lt, o = {}) {
  kubaHall(c, lt, { underLight: 0, noChain: true });
  const gap = o.gap ?? 60, gx = 750 - gap;
  c.fillStyle = '#05060A'; c.fillRect(gx, 520, gap + 4, 900); // ciemna szpara
  if (o.lit) { const g = c.createLinearGradient(gx, 0, gx + gap, 0); g.addColorStop(0, 'rgba(255,230,180,.25)'); g.addColorStop(1, 'rgba(255,230,180,.05)'); c.fillStyle = g; c.fillRect(gx, 520, gap, 900); }
  if (o.inGap) { c.save(); c.beginPath(); c.rect(gx, 520, gap, 900); c.clip(); o.inGap(c, gx, gap); c.restore(); }
  c.fillStyle = '#4A3220'; c.fillRect(gx - 14, 520, 14, 900); // krawędź skrzydła
  // łańcuch napięty przez szparę
  c.strokeStyle = '#D6DADF'; c.lineWidth = 7; for (let i = 0; i < 7; i++) { const x = gx - 60 + i * ((gap + 80) / 7); c.beginPath(); c.ellipse(x, 900, 10, 6, 0, 0, 7); c.stroke(); }
  fillRR(c, gx - 80, 884, 30, 34, 6, '#C9CDD2'); fillRR(c, 752, 884, 30, 34, 6, '#C9CDD2');
  if (o.grab) { const k = o.grab; for (let f = 0; f < 4; f++) { const fy = 860 + f * 30; fillRR(c, gx - 50 * k, fy, 60 + 40 * k, 26, 12, '#16171C'); ell(c, gx + 6, fy + 8, 9, 5, 'rgba(255,255,255,.18)'); } }
}
// widok z okna 9. piętra w dół: podwórko w śniegu, drzewo, latarnia, auta pod śniegiem, ślady prowadzące pod drzewo, postać patrzy w górę
function yardFromWindow(c, lt, o = {}) {
  c.fillStyle = '#0A0D16'; c.fillRect(0, 0, W, H);
  c.save(); c.beginPath(); c.rect(120, 260, 840, 1260); c.clip();
  // dalej: blok naprzeciwko z oknami, ulica z autami pod śniegiem
  c.fillStyle = '#1A2032'; c.fillRect(120, 260, 840, 260); for (let r = 0; r < 3; r++) for (let q = 0; q < 8; q++) fillRR(c, 140 + q * 104, 280 + r * 80, 60, 46, 2, hash(r * 8 + q) > .7 ? '#E8B860' : '#0E1322');
  c.fillStyle = '#2A2F3C'; c.fillRect(120, 520, 840, 120); for (const [x, col] of [[230, '#3A4A6A'], [470, '#6A2A2A'], [760, '#2A2E36']]) { fillRR(c, x - 80, 560, 160, 50, 16, col); fillRR(c, x - 50, 535, 100, 36, 12, col); ell(c, x, 534, 52, 9, '#EEF2F8'); ell(c, x, 560, 76, 7, '#EEF2F8'); circ(c, x - 50, 612, 13, '#0A0C12'); circ(c, x + 50, 612, 13, '#0A0C12'); }
  // podwórko w śniegu (z góry, pod kątem)
  const gg = c.createLinearGradient(0, 640, 0, 1520); gg.addColorStop(0, '#9AA6B8'); gg.addColorStop(1, '#D5DCE6'); c.fillStyle = gg; c.fillRect(120, 640, 840, 880);
  c.fillStyle = '#6A7284'; c.beginPath(); c.moveTo(380, 1520); c.lineTo(520, 640); c.lineTo(580, 640); c.lineTo(560, 1520); c.fill(); // chodnik
  for (let i = 0; i < 10; i++) ell(c, 560 + i * 12 - (i % 2) * 14, 1500 - i * 26, 7, 4, 'rgba(60,70,90,.55)'); // ślady w stronę drzewa
  // latarnia z plamą światła
  const lp = c.createRadialGradient(780, 1180, 10, 780, 1180, 300); lp.addColorStop(0, 'rgba(255,214,140,.5)'); lp.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lp; c.fillRect(480, 880, 600, 600);
  c.fillStyle = '#1E2330'; c.fillRect(774, 860, 12, 320); fillRR(c, 740, 850, 80, 18, 8, '#2E3446'); circ(c, 780, 872, 10, '#FFE0A0');
  // ławka
  fillRR(c, 200, 1280, 170, 22, 4, '#4A3426'); fillRR(c, 210, 1302, 10, 40, 2, '#2A2D36'); fillRR(c, 350, 1302, 10, 40, 2, '#2A2D36'); ell(c, 285, 1278, 80, 6, '#EEF2F8');
  // drzewo: pień, korona w śniegu, cień
  ell(c, 430, 1200, 140, 30, 'rgba(40,50,70,.35)'); c.fillStyle = '#1A140F'; c.fillRect(420, 900, 22, 300); for (const [x, y, r] of [[430, 850, 120], [360, 900, 80], [505, 895, 85]]) { circ(c, x, y, r, '#141A24'); ell(c, x - 10, y - r * .5, r * .8, r * .32, 'rgba(235,240,250,.6)'); }
  if (o.fig) { c.save(); c.globalAlpha = o.fig; ell(c, 530, 1300, 50, 12, 'rgba(20,24,36,.5)'); person(c, 'obcy', 530, 1300, 1.0, { t: lt, look: 0, still: true, mouth: o.grin ? 'grin' : null, aR: o.wave ? 2.6 + Math.sin(lt * 4) * .35 : null }); c.restore(); }
  snow(c, lt, 70, .7); c.restore();
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 34; c.strokeRect(120, 260, 840, 1260); c.lineWidth = 22; c.beginPath(); c.moveTo(540, 260); c.lineTo(540, 640); c.stroke(); c.beginPath(); c.moveTo(120, 640); c.lineTo(960, 640); c.stroke();
  fillRR(c, 60, 1520, 960, 60, 8, '#D6D1C2'); fillRR(c, 820, 1420, 90, 110, 14, '#B0603A'); for (let i = 0; i < 6; i++) { c.save(); c.translate(865, 1420); c.rotate(-1.2 + i * .48); ell(c, 0, -60, 16, 54, i % 2 ? '#3F8A4E' : '#357A43'); c.restore(); }
  for (const x of [0, 960]) { c.fillStyle = 'rgba(230,226,214,.55)'; c.fillRect(x, 200, 120, 1400); for (let k = 0; k < 6; k++) { c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(x + k * 20, 200, 6, 1400); } }
  const fog = c.createRadialGradient(540, 890, 300, 540, 890, 760); fog.addColorStop(0, 'rgba(255,255,255,0)'); fog.addColorStop(1, 'rgba(220,228,238,.3)'); c.fillStyle = fog; c.fillRect(120, 260, 840, 1260);
}
function callOverlay(c, lt, who, sub, y = 1500) { fillRR(c, 140, y, 800, 150, 30, 'rgba(14,16,24,.94)'); circ(c, 230, y + 75, 46, who === '112' ? '#C23A3A' : '#2F6FEB'); txt(c, who === '112' ? '112' : '📞', 230, y + 77, who === '112' ? 30 : 34, '#FFFFFF', 900);
  txt(c, who === '112' ? 'Numer alarmowy 112' : who, 300, y + 55, 32, '#FFFFFF', 900, 'left'); txt(c, sub, 300, y + 100, 26, '#6CFF9A', 800, 'left'); }


// ===================== ODC. 2 „klucze”: tła i rekwizyty =====================
// pęk kluczy z czerwonym breloczkiem „94” (rysowany w punkcie zawieszenia, kołysze się)
function keyRing(c, x, y, s, lt, sw = 1) { c.save(); c.translate(x, y); c.scale(s, s); c.rotate(Math.sin(lt * 2.4) * .18 * sw);
  c.strokeStyle = '#C9CDD2'; c.lineWidth = 8; c.beginPath(); c.arc(0, 60, 40, 0, 7); c.stroke();
  c.save(); c.translate(-20, 96); c.rotate(.5); fillRR(c, -10, 0, 20, 90, 6, '#D6DADF'); for (let i = 0; i < 4; i++) fillRR(c, 10, 30 + i * 14, 8, 8, 2, '#D6DADF'); circ(c, 0, 0, 18, '#B8BEC5'); c.restore();
  c.save(); c.translate(22, 98); c.rotate(-.35); fillRR(c, -8, 0, 16, 80, 5, '#C9A15A'); circ(c, 0, 0, 16, '#B08A48'); c.restore();
  c.save(); c.translate(0, 100); c.rotate(.1); fillRR(c, -44, 0, 88, 120, 22, '#C23A3A'); fillRR(c, -34, 10, 68, 100, 16, '#D94A4A'); txt(c, '94', 0, 62, 50, '#FFFFFF', 900); circ(c, 0, 0, 10, '#7A1A1A'); c.restore();
  c.restore(); }
// zbliżenie: drzwi 94 od zewnątrz, klucz wetknięty w zamek, pęk z breloczkiem kołysze się, drzwi uchylone, w środku pali się światło
function keysDoor(c, lt, o = {}) {
  c.fillStyle = '#3F6B55'; c.fillRect(0, 0, W, H);
  const aj = o.ajar ?? 1; // szpara uchylenia
  c.fillStyle = '#05060A'; c.fillRect(760, 0, 40 + 120 * aj, H);
  if (o.light !== 0) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(760, 0, 900, 0); g.addColorStop(0, `rgba(255,220,150,${.55 * (o.light ?? 1)})`); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(760, 0, 40 + 120 * aj, H); c.restore(); }
  if (o.eyes) creepyFace(c, 828, 800, .9 + .5 * (o.push || 0), o.eyes, lt);
  quilted(c, 0, 0, 760, H, '#6B4A2F', '#583B24', '#C9A15A', 120); c.fillStyle = '#4A3220'; c.fillRect(740, 0, 20, H);
  fillRR(c, 520, 700, 150, 330, 30, '#C9A15A'); fillRR(c, 534, 714, 122, 302, 24, '#B08A48'); circ(c, 595, 820, 52, '#A07A3A'); circ(c, 595, 820, 40, '#C9A15A');
  fillRR(c, 586, 790, 18, 60, 4, '#D6DADF'); fillRR(c, 572, 836, 46, 40, 14, '#C9CDD2'); // klucz w zamku
  keyRing(c, 595, 868, 1.4, lt, o.swing ?? 1);
  fillRR(c, 480, 1180, 260, 60, 26, '#D4AE62'); // klamka
  fillRR(c, 260, 260, 180, 90, 40, '#C9A15A'); txt(c, '94', 350, 306, 60, '#3A2A1A', 900);
}

// przerażająca twarz w szparze: blada, zapadnięte oczodoły, wytrzeszczone białka z maleńkimi źrenicami, nienaturalnie szeroki uśmiech
function creepyFace(c, x, y, s, a, lt) { c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(s, s); c.rotate(-.12 + Math.sin(lt * .7) * .02);
  const fg = c.createRadialGradient(-10, -20, 10, 0, 0, 170); fg.addColorStop(0, '#C9C6B4'); fg.addColorStop(.7, '#7E7C70'); fg.addColorStop(1, 'rgba(30,30,28,0)'); c.fillStyle = fg; c.beginPath(); c.ellipse(0, 0, 130, 170, 0, 0, 7); c.fill();
  for (const ex of [-52, 52]) { const og = c.createRadialGradient(ex, -40, 4, ex, -40, 48); og.addColorStop(0, '#1A1814'); og.addColorStop(1, 'rgba(26,24,20,0)'); c.fillStyle = og; c.beginPath(); c.ellipse(ex, -40, 50, 40, 0, 0, 7); c.fill();
    c.save(); c.shadowColor = '#FFFFFF'; c.shadowBlur = 14; ell(c, ex, -40, 26, 20, '#F2EFE2'); c.restore(); c.strokeStyle = 'rgba(160,40,40,.6)'; c.lineWidth = 1.5; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(ex + (k < 2 ? -24 : 24), -40 + (k % 2 ? 8 : -8)); c.lineTo(ex + (k < 2 ? -10 : 10), -40 + (k % 2 ? 3 : -3)); c.stroke(); }
    const blink = (lt % 4.3) < .12; if (!blink) { circ(c, ex + 2, -38, 5, '#000'); } else { c.fillStyle = '#7E7C70'; c.fillRect(ex - 28, -62, 56, 40); } }
  c.fillStyle = '#100C0A'; c.beginPath(); c.moveTo(-118, 34); c.quadraticCurveTo(0, 150, 118, 34); c.quadraticCurveTo(0, 74, -118, 34); c.fill();
  c.fillStyle = '#EDE8D6'; for (let k = -9; k <= 9; k++) { const tx = k * 12, top = 44 + Math.abs(k) * -1.2 + (k * k) * .25; c.beginPath(); c.moveTo(tx - 5, top + 6); c.lineTo(tx + 5, top + 6); c.lineTo(tx, top + 28 - Math.abs(k) * .8); c.fill(); }
  for (let k = -8; k <= 8; k++) { const tx = k * 13, bot = 112 - Math.abs(k) * 4.2; c.beginPath(); c.moveTo(tx - 5, bot); c.lineTo(tx + 5, bot); c.lineTo(tx, bot - 22 + Math.abs(k)); c.fill(); }
  c.strokeStyle = 'rgba(30,26,22,.6)'; c.lineWidth = 3; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 118, 34); c.quadraticCurveTo(sx * 140, 10, sx * 132, -6); c.stroke(); }
  c.restore(); }
// czat SMS (pełny ekran telefonu)
function smsScreen(c, lt, msgs, o = {}) {
  c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); fillRR(c, 90, 140, 900, 1660, 70, '#16171C'); fillRR(c, 110, 160, 860, 1620, 56, '#0E1018');
  txt(c, o.time || '16:32', 160, 210, 28, '#FFFFFF', 800, 'left'); fillRR(c, 860, 196, 60, 26, 7, '#FFFFFF');
  circ(c, 540, 300, 50, '#3A3F4C'); txt(c, '?', 540, 304, 54, '#FFFFFF', 900); txt(c, 'Nieznany numer', 540, 390, 34, '#FFFFFF', 900); txt(c, '+48 7** *** 112', 540, 432, 24, '#9AA2AB', 700);
  let y = 500; for (const [me, t, ok] of msgs) { const lines = t.split('\n'); font(c, 34, 700); const tw = Math.min(700, Math.max(...lines.map(l => c.measureText(l).width)) + 56), th = 30 + lines.length * 46;
    fillRR(c, me ? 930 - tw : 150, y, tw, th, 28, me ? '#2F6FEB' : '#2A2D36'); lines.forEach((l, i) => txt(c, l, me ? 930 - tw + 28 : 178, y + 38 + i * 46, 34, '#FFFFFF', 700, 'left')); y += th + 26; }
  if (o.typing) { fillRR(c, 150, y, 130, 70, 30, '#2A2D36'); for (let i = 0; i < 3; i++) circ(c, 185 + i * 30, y + 35, 9, `rgba(255,255,255,${.4 + .5 * ((Math.floor(lt * 4) + i) % 3 === 0)})`); }
  fillRR(c, 150, 1640, 780, 90, 45, '#1E2230'); txt(c, o.draft || 'Wiadomość', 200, 1686, 30, o.draft ? '#FFFFFF' : '#5E6670', 700, 'left'); circ(c, 880, 1686, 34, '#2F6FEB'); txt(c, '↑', 880, 1688, 34, '#FFFFFF', 900);
}
// ławka przy drzewie (do streetBlock)
function bench(c, x, y) { fillRR(c, x - 120, y - 70, 240, 22, 6, '#5A3D26'); fillRR(c, x - 120, y - 120, 240, 18, 6, '#5A3D26'); fillRR(c, x - 110, y - 50, 14, 50, 3, '#2A2D36'); fillRR(c, x + 96, y - 50, 14, 50, 3, '#2A2D36'); ell(c, x, y - 72, 110, 8, '#EEF2F8'); }
function chatCard(c, lt, x, y, w, rows, bat) { fillRR(c, x, y, w, 70 + rows.length * 96, 26, 'rgba(14,16,24,.94)'); txt(c, 'Mama ❤', x + 30, y + 36, 28, '#FFFFFF', 900, 'left'); txt(c, `🔋 ${bat}%`, x + w - 30, y + 36, 24, bat < 10 ? '#FF3B30' : '#9AA2AB', 800, 'right');
  rows.forEach(([me, t], i) => { const ry = y + 70 + i * 96; font(c, 26, 800); const tw = Math.min(w - 80, c.measureText(t).width + 40); fillRR(c, me ? x + w - 20 - tw : x + 20, ry, tw, 76, 22, me ? '#2F6FEB' : '#2A2D36'); txt(c, t, me ? x + w - 20 - tw / 2 : x + 20 + tw / 2, ry + 38, 26, '#FFFFFF', 800); }); }



// ===================== GRUPA KLASOWA: postacie, czat, pokoje =====================
KINDS.bartek = Object.assign({}, KINDS.zuzia, { jacket: '#2A2D36', dark: '#1E2028', pants: '#2F3A52', skin: '#EDB58C', shoes: '#F2F2EE' });
// Bartek: klasowy błazen — czarna bluza z nadrukiem, czapka z daszkiem tył-na-przód, rozczochrane włosy
function personB(c, x, y, s, o = {}) { person(c, 'bartek', x, y, s, o); if (o.alpha === 0) return; const hy = y - 238 * s + (o.sit ? 40 * s : 0);
  c.save(); if (o.alpha != null) c.globalAlpha = o.alpha;
  c.fillStyle = '#3A2414'; c.beginPath(); c.ellipse(x, hy - 22 * s, 54 * s, 38 * s, 0, Math.PI, 0); c.fill(); for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(x + i * 14 * s - 8 * s, hy - 30 * s); c.lineTo(x + i * 14 * s, hy - 6 * s); c.lineTo(x + i * 14 * s + 8 * s, hy - 30 * s); c.fill(); }
  c.fillStyle = '#C23A3A'; c.beginPath(); c.ellipse(x, hy - 40 * s, 50 * s, 26 * s, 0, Math.PI, 0); c.fill(); fillRR(c, x + 20 * s, hy - 46 * s, 50 * s, 12 * s, 6 * s, '#9A2A2A'); circ(c, x, hy - 66 * s, 5 * s, '#9A2A2A');
  if (!o.back) { const py = y - 130 * s + (o.sit ? 40 * s : 0); fillRR(c, x - 30 * s, py, 60 * s, 30 * s, 8 * s, '#F5C542'); txt(c, 'LOL', x, py + 16 * s, 18 * s, '#14161B', 900); }
  c.restore(); }
// czat grupowy (pełny ekran): nagłówek grupy, wiadomości z imionami w kolorach, zdjęcia, wiadomości systemowe
const NC = { Bartek: '#E0533A', Zuzia: '#1E9E8E', Lena: '#6A7FD6', Kuba: '#F2A51E', 'Nowy Uczeń': '#FF3B30', 'p. Wiśniewska': '#8A5CF5', Ty: '#2F6FEB' };
function groupChat(c, lt, title, msgs, o = {}) {
  c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); fillRR(c, 70, 110, 940, 1700, 70, '#16171C'); fillRR(c, 90, 130, 900, 1660, 56, '#0E1018');
  txt(c, o.time || '20:14', 140, 178, 26, '#FFFFFF', 800, 'left'); fillRR(c, 880, 166, 56, 24, 7, '#FFFFFF');
  circ(c, 170, 250, 40, o.avatar || '#3A5AA8'); txt(c, o.ava || '8B', 170, 252, 30, '#FFFFFF', 900); txt(c, title, 230, 238, 34, '#FFFFFF', 900, 'left'); txt(c, o.sub || '27 członków', 230, 276, 22, '#9AA2AB', 700, 'left');
  c.fillStyle = '#23262E'; c.fillRect(90, 310, 900, 2);
  let y = 340; const vis = msgs.slice(-(o.max || 9)); const pop = o.pop ?? 1;
  vis.forEach((m, mi) => { const [who, text, kind] = m; const last = mi === vis.length - 1 && pop < 1; if (last) { c.save(); c.globalAlpha = pop; c.translate(0, (1 - pop) * 40); }
    if (who === 'sys') { const red = kind === 'red'; font(c, 22, 800); const tw = c.measureText(text).width + 50; fillRR(c, 540 - tw / 2, y, tw, 46, 23, red ? 'rgba(255,59,48,.25)' : '#23262E'); txt(c, text, 540, y + 24, 22, red ? '#FF6B6B' : '#9AA2AB', 800); y += 66; if (last) c.restore(); return; }
    const me = who === 'Ty'; const lines = text.split('\n'); font(c, 30, 700); const tw = Math.min(680, Math.max(...lines.map(l => c.measureText(l).width), kind === 'photo' ? 520 : 0) + 50);
    const ph = kind === 'photo' ? 320 : 0, th = (me ? 24 : 58) + lines.length * 40 + ph + 16;
    if (!me) { circ(c, 140, y + 30, 26, NC[who] || '#666'); txt(c, who === 'Nowy Uczeń' ? '?' : who[0], 140, y + 32, 24, '#FFFFFF', 900); }
    const bx = me ? 950 - tw : 180; fillRR(c, bx, y, tw, th, 24, me ? '#2F6FEB' : (who === 'Nowy Uczeń' ? '#2A1416' : '#23262E'));
    if (!me) txt(c, who, bx + 22, y + 28, 22, NC[who] || '#AAA', 900, 'left');
    if (kind === 'photo' && m[3]) { c.save(); rr(c, bx + 14, y + (me ? 14 : 48), tw - 28, ph - 20, 16); c.clip(); m[3](c, bx + 14, y + (me ? 14 : 48), tw - 28, ph - 20); c.restore(); }
    lines.forEach((l, i) => txt(c, l, bx + 22, y + (me ? 38 : 72) + ph + i * 40, 30, '#FFFFFF', 700, 'left'));
    txt(c, (o.time || '20:14') + (me ? ' ✓✓' : ''), bx + tw - 16, y + th - 14, 16, me ? 'rgba(255,255,255,.7)' : '#6E7680', 700, 'right');
    if (!me) circ(c, 160, y + 50, 7, who === 'Nowy Uczeń' ? '#FF3B30' : '#30A46C');
    y += th + 20; if (last) c.restore(); });
  if (o.typing) { circ(c, 140, y + 30, 26, NC[o.typing] || '#666'); txt(c, o.typing === 'Nowy Uczeń' ? '?' : o.typing[0], 140, y + 32, 24, '#FFFFFF', 900); fillRR(c, 180, y + 4, 140, 56, 26, '#23262E'); for (let i = 0; i < 3; i++) circ(c, 220 + i * 30, y + 32, 8, `rgba(255,255,255,${.4 + .5 * ((Math.floor(lt * 4) + i) % 3 === 0)})`); }
  fillRR(c, 130, 1690, 820, 76, 38, '#1E2230'); txt(c, o.draft || 'Wiadomość', 180, 1728, 28, o.draft ? '#FFFFFF' : '#5E6670', 700, 'left');
}
// zdjęcia w czacie
function photoWindow(c, x, y, w, h) { c.fillStyle = '#0A1022'; c.fillRect(x, y, w, h); c.fillStyle = '#2A3350'; c.fillRect(x + w * .1, y + h * .1, w * .8, h); for (let r = 0; r < 4; r++) for (let q = 0; q < 5; q++) fillRR(c, x + w * .14 + q * w * .15, y + h * .16 + r * h * .2, w * .09, h * .12, 2, r === 0 && q === 3 ? '#FFD36A' : '#141A2C'); c.strokeStyle = 'rgba(255,59,48,.9)'; c.lineWidth = 4; c.beginPath(); c.arc(x + w * .14 + 3 * w * .15 + w * .045, y + h * .16 + h * .06, w * .07, 0, 7); c.stroke(); for (let k = 0; k < 20; k++) circ(c, x + hash(k) * w, y + hash(k + 3) * h, 2, 'rgba(255,255,255,.6)'); }
function photoStop(c, x, y, w, h) { c.fillStyle = '#5A6878'; c.fillRect(x, y, w, h); c.fillStyle = '#C9D2DE'; c.fillRect(x, y + h * .7, w, h * .3); fillRR(c, x + w * .1, y + h * .15, w * .5, h * .55, 4, 'rgba(180,210,230,.4)'); fillRR(c, x + w * .65, y + h * .1, 30, h * .6, 3, '#2A2D36'); fillRR(c, x + w * .6, y + h * .1, 80, 50, 6, '#F5C542'); txt(c, '17', x + w * .6 + 40, y + h * .1 + 26, 30, '#14161B', 900);
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); person(c, 'zuzia', x + w * .35, y + h * .95, .6, { t: 0, look: 1, still: true }); fillRR(c, x + w * .35 - 30, y + h * .95 - 120, 60, 70, 12, '#C23A3A'); c.restore(); c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(x, y, w, h); }
function photoDoor3(c, x, y, w, h) { c.fillStyle = '#3F6B55'; c.fillRect(x, y, w, h); quilted(c, x + w * .25, y + h * .05, w * .5, h * .95, '#5A4636', '#4A3828', '#9C7A43', 30); fillRR(c, x + w * .44, y + h * .14, w * .12, h * .1, 8, '#C9A15A'); txt(c, '3', x + w * .5, y + h * .19, 26, '#3A2A1A', 900); circ(c, x + w * .5, y + h * .34, 6, '#1B1C22');
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(x, y, w, h); txt(c, 'Kwiatowa 12', x + w - 16, y + h - 20, 20, 'rgba(255,255,255,.7)', 800, 'right'); }
// pokój z odcieniem (dla Zuzi, Bartka, Leny) — ten sam detal co pokój Kuby, inna kolorystyka i ozdoby
function teenRoom(c, lt, tint, deco) { kubaRoom2(c, lt, { lamp: true }); fillRR(c, 820, 260, 200, 260, 6, '#2A2D36'); c.fillStyle = tint; c.beginPath(); c.arc(920, 360, 60, 0, 7); c.fill(); txt(c, '♪', 920, 362, 70, '#14161B', 900); txt(c, 'TOUR 2026', 920, 470, 26, '#FFFFFF', 900); fillRR(c, 60, 260, 220, 300, 6, '#F2EEE4'); for (let i = 0; i < 6; i++) fillRR(c, 80 + (i % 3) * 66, 280 + Math.floor(i / 3) * 130, 56, 110, 4, ['#E8B860', '#9FB3C2', '#F6C9DA'][i % 3]); c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = tint; c.fillRect(0, 0, W, H); c.restore(); if (deco) deco(c); }
// dzielony ekran: 2 lub 3 pokoje jeden pod drugim, każdy z postacią z telefonem
function splitRooms(c, lt, panels) { const n = panels.length, h = H / n;
  panels.forEach(([name, col, draw, cy], i) => { c.save(); c.beginPath(); c.rect(0, i * h, W, h); c.clip(); c.translate(0, i * h - (cy || 760)); draw(c); c.restore();
    font(c, 30, 900); const tw = c.measureText(name).width + 40; fillRR(c, 30, i * h + (i ? 30 : 230), tw, 52, 26, col); txt(c, name, 30 + tw / 2, i * h + (i ? 56 : 256), 30, '#FFFFFF', 900);
    if (i) { c.fillStyle = '#05060A'; c.fillRect(0, i * h - 5, W, 10); } }); }

function banner(c, lt, t0, app, title, text, y = 300) { if (lt < t0 || lt > t0 + 3.2) return; const p = eout(clamp((lt - t0) / .35)) * (1 - clamp((lt - t0 - 2.8) / .4)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * -60);
  c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 30; fillRR(c, 60, y, 960, 150, 34, 'rgba(240,242,245,.97)'); c.shadowColor = 'transparent'; fillRR(c, 90, y + 30, 90, 90, 22, title.startsWith('Nowy') ? '#FF3B30' : '#3A5AA8'); txt(c, title.startsWith('Nowy') ? '?' : '8B', 135, y + 76, 34, '#FFFFFF', 900);
  txt(c, app, 205, y + 48, 24, '#65676B', 800, 'left'); txt(c, 'teraz', 990, y + 48, 22, '#65676B', 700, 'right'); txt(c, title, 205, y + 86, 28, '#14161B', 900, 'left'); txt(c, text, 205, y + 122, 28, '#14161B', 700, 'left'); c.restore(); }
function popT(lt, ts) { let last = -9; for (const t of ts) if (lt >= t) last = t; return clamp((lt - last) / .3); }
const sitP = (kind, tint, o = {}) => (lt) => (c) => { if (kind === 'kuba') kubaRoom2(c, lt, { lamp: true, screen: true }); else teenRoom(c, lt, tint);
  const po = Object.assign({ t: lt, sit: true, phone: true, look: -1 }, o.p ? o.p(lt) : {}); if (kind === 'bartek') personB(c, 760, 1330, 1.7, po); else person(c, kind, 760, 1330, 1.7, Object.assign(kind === 'kuba' ? { home: true } : {}, po));
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(740, 990, 10, 740, 990, 220); g.addColorStop(0, 'rgba(160,200,255,.4)'); g.addColorStop(1, 'rgba(160,200,255,0)'); c.fillStyle = g; c.fillRect(500, 760, 480, 480); c.restore(); night(c, .45, [{ x: 740, y: 990, r: 360, a: .8 }]); };
const PK = sitP('kuba'), PZ = sitP('zuzia', '#F6C9DA'), PB = sitP('bartek', '#F6DDB8'), PL = sitP('nina', '#CFCBF6');

// ===================== GRUPA KLASOWA ODC. 2: klasa, łazienka =====================
// sala lekcyjna od frontu: tablica z tematem, zegar, okna ze śniegiem, gazetka, mapa, ławki w dwóch rzędach
function classroom(c, lt, o = {}) {
  c.fillStyle = '#E6DCC4'; c.fillRect(0, 0, W, 1400); c.fillStyle = '#9DB89A'; c.fillRect(0, 900, W, 500); c.fillStyle = '#7E9C7A'; c.fillRect(0, 892, W, 12);
  c.fillStyle = '#F2EEE4'; c.fillRect(0, 0, W, 60);
  for (let i = 0; i < 2; i++) { const lx = 300 + i * 480; c.fillStyle = '#E8E4DA'; c.fillRect(lx, 60, 200, 14); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(lx + 100, 80, 10, lx + 100, 300, 500); g.addColorStop(0, 'rgba(255,255,240,.25)'); g.addColorStop(1, 'rgba(255,255,240,0)'); c.fillStyle = g; c.fillRect(lx - 400, 60, 1000, 900); c.restore(); }
  // okno (lewo) ze śniegiem
  fillRR(c, 20, 180, 200, 560, 4, '#F2EEE4'); c.fillStyle = '#9FB8D0'; c.fillRect(36, 196, 168, 528); for (let k = 0; k < 18; k++) circ(c, 36 + hash(k) * 168, 196 + ((hash(k + 3) * 528 + lt * 60) % 528), 3, 'rgba(255,255,255,.9)'); c.fillStyle = '#F2EEE4'; c.fillRect(114, 196, 12, 528); c.fillRect(36, 450, 168, 12);
  for (let i = 0; i < 6; i++) fillRR(c, 40 + i * 28, 740, 20, 14, 3, '#3F8A4E');
  // tablica z tematem
  fillRR(c, 270, 180, 560, 330, 6, '#5A3D26'); fillRR(c, 284, 194, 532, 302, 4, '#2E4A3A'); c.fillStyle = 'rgba(255,255,255,.06)'; for (let i = 0; i < 6; i++) c.fillRect(300 + i * 90, 210, 40, 270);
  txt(c, o.board || 'Temat: Bezpieczeństwo w sieci', 550, 250, 26, 'rgba(240,240,230,.9)', 700); txt(c, o.board2 || '1. Nie podawaj adresu', 550, 300, 22, 'rgba(240,240,230,.75)', 700); txt(c, '2. Nie odpisuj obcym', 550, 340, 22, 'rgba(240,240,230,.75)', 700); txt(c, '17.11.2026', 760, 470, 18, 'rgba(240,240,230,.7)', 700);
  fillRR(c, 284, 496, 532, 14, 3, '#7A5634'); fillRR(c, 320, 486, 40, 12, 3, '#F2F2EE'); fillRR(c, 380, 488, 30, 10, 3, '#F5C542');
  // zegar, gazetka, godło-free: mapa Polski jako prostokąt z konturem, plakat „8B”
  circ(c, 920, 230, 60, '#F2EEE4'); c.strokeStyle = '#2A2D36'; c.lineWidth = 6; c.beginPath(); c.arc(920, 230, 60, 0, 7); c.stroke(); c.lineWidth = 6; c.beginPath(); c.moveTo(920, 230); c.lineTo(920, 186); c.moveTo(920, 230); c.lineTo(948, 240); c.stroke();
  fillRR(c, 860, 330, 200, 260, 6, '#B8875A'); [['#FFFFFF', 'DYŻURY'], ['#F5E07A', 'WYCIECZKA'], ['#CDE6F5', 'OCENY'], ['#FFD0D0', '8B ❤']].forEach(([col, t], i) => { c.save(); c.translate(874 + (i % 2) * 92, 346 + Math.floor(i / 2) * 116); c.rotate((hash(i) - .5) * .12); fillRR(c, 0, 0, 82, 100, 3, col); txt(c, t, 41, 50, 12, '#14161B', 900); c.restore(); });
  // ławki: tylny rząd (mniejszy), przedni rząd
  for (const [y, s] of [[1180, .8], [1560, 1.0]]) for (let i = 0; i < 3; i++) { const x = 180 + i * 360; fillRR(c, x - 150 * s, y - 40 * s, 300 * s, 40 * s, 6, '#B08A58'); fillRR(c, x - 150 * s, y, 300 * s, 160 * s, 4, '#8A6A40'); c.fillStyle = '#5A5E66'; c.fillRect(x - 140 * s, y + 160 * s, 10, 120 * s); c.fillRect(x + 130 * s, y + 160 * s, 10, 120 * s); }
  c.fillStyle = '#B9A47E'; c.fillRect(0, 1400, W, 520); for (let i = 0; i < 14; i++) { c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(0, 1420 + i * 36, W, 3); }
}
// uczniowie w ławkach: rysowani ZA blatem (najpierw postać, potem blat) — zwraca funkcję do rysowania blatów
function deskRow(c, lt, row) { // row: [[x, kind, opts], ...], y blatu i skala
  const { y, s, kids } = row; for (const [x, kind, o] of kids) { if (!kind) continue; const po = Object.assign({ t: lt, sit: true, still: true }, o || {}); if (kind === 'bartek') personB(c, x, y + 120 * s, 2.0 * s, po); else person(c, kind, x, y + 120 * s, 2.0 * s, po); }
  for (const [x] of kids) { fillRR(c, x - 150 * s, y - 40 * s, 300 * s, 40 * s, 6, '#B08A58'); fillRR(c, x - 150 * s, y, 300 * s, 160 * s, 4, '#8A6A40'); } }
// szkolna łazienka: kafelki, umywalki, lustra, kabiny, migająca świetlówka
function schoolBathroom(c, lt, o = {}) {
  c.fillStyle = '#D8DEE2'; c.fillRect(0, 0, W, 1420); for (let r = 0; r < 24; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(120,130,140,.25)'; c.lineWidth = 2; c.strokeRect(q * 80, r * 60, 80, 60); }
  c.fillStyle = '#6A9AB0'; c.fillRect(0, 780, W, 20);
  const fl = hash(Math.floor(lt * 9)) > .85 ? .4 : 1; fillRR(c, 300, 40, 480, 26, 6, `rgba(240,250,255,${fl})`);
  for (let i = 0; i < 3; i++) { const x = 560 + i * 170; fillRR(c, x, 1000, 3, 420, 0, '#9AA2AB'); }
  for (let i = 0; i < 3; i++) { const x = 600 + i * 170; fillRR(c, x - 70, 200, 150, 820, 6, '#8FB0C0'); fillRR(c, x + 50, 600, 12, 40, 4, '#C9CDD2'); }
  for (let i = 0; i < 2; i++) { const x = 140 + i * 230; fillRR(c, x - 80, 420, 160, 200, 8, '#B8C6D0'); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.moveTo(x - 60, 430); c.lineTo(x - 20, 430); c.lineTo(x - 60, 500); c.fill(); fillRR(c, x - 90, 760, 180, 60, 20, '#F2F2EE'); fillRR(c, x - 10, 720, 20, 40, 6, '#C9CDD2'); }
  c.fillStyle = '#9AA6AE'; c.fillRect(0, 1420, W, 500); for (let r = 0; r < 8; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(80,90,100,.25)'; c.strokeRect(q * 80 + (r % 2) * 40, 1420 + r * 64, 80, 64); }
}

Object.assign(NC, { 'Mama Bartka': '#E0533A', 'Tata Zuzi': '#1E9E8E', 'Mama Maji': '#C23A6A', 'Mama Kuby': '#F2A51E', 'Mama Leny': '#6A7FD6', Lena: '#6A7FD6' });
function photoUnderWindow(c, x, y, w, h) { c.fillStyle = '#0A1022'; c.fillRect(x, y, w, h); c.fillStyle = '#C9D2DE'; c.fillRect(x, y + h * .62, w, h * .38);
  const lp = c.createRadialGradient(x + w * .6, y + h * .7, 5, x + w * .6, y + h * .7, w * .5); lp.addColorStop(0, 'rgba(255,214,140,.55)'); lp.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lp; c.fillRect(x, y, w, h);
  c.fillStyle = '#1E2330'; c.fillRect(x + w * .6, y + h * .2, 6, h * .5); circ(c, x + w * .6 + 3, y + h * .2, 8, '#FFE0A0');
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); person(c, 'obcy', x + w * .45, y + h * .9, .55, { t: 0, look: 0, still: true, aR: 2.6 }); c.restore();
  for (let k = 0; k < 20; k++) circ(c, x + hash(k) * w, y + hash(k + 3) * h, 2, 'rgba(255,255,255,.6)'); c.strokeStyle = 'rgba(230,226,214,.6)'; c.lineWidth = 6; c.strokeRect(x + 3, y + 3, w - 6, h - 6); c.beginPath(); c.moveTo(x + w / 2, y); c.lineTo(x + w / 2, y + h); c.stroke(); }
function capSilhouette(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#0A0B10'; c.beginPath(); c.ellipse(0, 0, 90, 110, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-200, 260); c.quadraticCurveTo(0, 90, 200, 260); c.fill();
  c.fillStyle = '#C23A3A'; c.beginPath(); c.ellipse(0, -60, 92, 50, 0, Math.PI, 0); c.fill(); fillRR(c, 40, -70, 100, 22, 10, '#9A2A2A'); c.restore(); }

// ===================== SCENY: GRUPA KLASOWA · ODC. 3 „Nie otwieraj znajomemu głosowi!” (wzór wirala: noc, pukanie, wizjer) =====================
// DYLEMAT na koniec każdego filmu: pytanie do widza + 3 odpowiedzi do wpisania w komentarzu
function dilemma(c, lt, q, opts, t0) { if (lt < t0) return; const p = eout(clamp((lt - t0) / .5)); c.save(); c.globalAlpha = p; c.fillStyle = 'rgba(0,0,0,.6)'; c.fillRect(0, 0, W, H);
  c.translate(0, (1 - p) * 40); fillRR(c, 60, 360, 960, 1140, 40, 'rgba(14,16,24,.96)'); c.strokeStyle = '#F5C542'; c.lineWidth = 4; rr(c, 60, 360, 960, 1140, 40); c.stroke();
  fillRR(c, 300, 330, 480, 64, 32, '#F5C542'); txt(c, 'KTO TO JEST?', 540, 362, 34, '#14161B', 900);
  q.split('\n').forEach((l, i) => txt(c, l, 540, 470 + i * 52, 42, '#FFFFFF', 900));
  opts.forEach(([k, t], i) => { const y = 640 + i * 220, a = clamp((lt - t0 - .6 - i * .5) / .4); c.save(); c.globalAlpha = p * a; c.translate((1 - a) * 60, 0);
    fillRR(c, 110, y, 860, 180, 28, ['#2F6FEB', '#30A46C', '#D7263D'][i]); circ(c, 200, y + 90, 56, 'rgba(255,255,255,.2)'); txt(c, k, 200, y + 92, 64, '#FFFFFF', 900);
    t.split('\n').forEach((l, j, arr) => txt(c, l, 290, y + 90 + (j - (arr.length - 1) / 2) * 44, 36, '#FFFFFF', 800, 'left')); c.restore(); });
  const b = 1 + .05 * Math.sin(lt * 6); c.save(); c.translate(540, 1400); c.scale(b, b); txt(c, '👇 Typuj w komentarzu: A, B czy C', 0, -10, 38, '#F5C542', 900); txt(c, 'Odpowiedź w odcinku 4…', 0, 44, 30, '#FF6B6B', 800); c.restore(); c.restore(); }
function waveCompare(c, lt, x, y, w) { const bars = 46, seed = 7; for (const [row, lab] of [[0, '1. RAZ'], [1, '2. RAZ']]) { const yy = y + row * 150; fillRR(c, x - 20, yy - 70, w + 40, 130, 20, 'rgba(14,16,24,.92)'); txt(c, lab, x, yy - 44, 22, '#F5C542', 900, 'left'); txt(c, '0:04', x + w, yy - 44, 20, '#9AA2AB', 800, 'right');
  for (let i = 0; i < bars; i++) { const h = 10 + Math.abs(Math.sin(i * 1.7 + seed) * 30 + Math.sin(i * .43) * 18), bx = x + i * (w / bars); const played = i / bars < ((lt * .5) % 1); fillRR(c, bx, yy - h / 2 + 10, w / bars - 4, h, 3, played ? '#FF3B30' : '#6E7680'); } }
  txt(c, '=', x + w / 2, y + 74, 40, '#FF3B30', 900); }
function wallClock(c, x, y, r, hh, mm) { circ(c, x, y, r + 8, '#5A3D26'); circ(c, x, y, r, '#F2EEE4'); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; fillRR(c, x + Math.sin(a) * r * .82 - 3, y - Math.cos(a) * r * .82 - 8, 6, 16, 2, '#2A2D36'); }
  c.strokeStyle = '#14161B'; c.lineCap = 'round'; c.lineWidth = 8; const ha = ((hh % 12) + mm / 60) / 12 * 6.283, ma = mm / 60 * 6.283; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(ha) * r * .5, y - Math.cos(ha) * r * .5); c.stroke(); c.lineWidth = 5; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(ma) * r * .78, y - Math.cos(ma) * r * .78); c.stroke(); c.lineCap = 'butt'; circ(c, x, y, 7, '#C23A3A'); }
function phoneCall(c, lt, name, sub, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 980); c.rotate(-.03); c.shadowColor = 'rgba(120,150,255,.4)'; c.shadowBlur = 90; fillRR(c, -330, -560, 660, 1120, 70, '#16171C'); c.shadowColor = 'transparent'; fillRR(c, -312, -542, 624, 1084, 56, '#0B0D14');
  txt(c, '01:14', -250, -500, 24, '#FFFFFF', 800, 'left'); fillRR(c, 200, -510, 50, 22, 6, '#FFFFFF'); fillRR(c, 202, -508, 18, 18, 4, '#FF3B30'); txt(c, '18%', 190, -498, 20, '#FF6B6B', 800, 'right');
  c.save(); c.beginPath(); c.arc(0, -260, 130, 0, 7); c.clip(); c.fillStyle = '#CFCBF6'; c.fillRect(-130, -390, 260, 260); person(c, 'nina', 0, 130, 1.55, { t: lt, look: 0, still: true, mouth: 'smile' }); c.restore(); c.strokeStyle = '#6A7FD6'; c.lineWidth = 6; c.beginPath(); c.arc(0, -260, 134, 0, 7); c.stroke();
  txt(c, name, 0, -60, 56, '#FFFFFF', 900); txt(c, sub, 0, 0, 30, o.red ? '#FF3B30' : '#9AA2AB', 800);
  if (o.wave) for (let k = 0; k < 3; k++) { c.strokeStyle = `rgba(48,164,108,${.6 - k * .18})`; c.lineWidth = 6; c.beginPath(); c.arc(0, -260, 150 + k * 26 + (lt * 50 % 26), 0, 7); c.stroke(); }
  for (const [x, col, ic] of [[-160, '#3A3F4C', '🔇'], [0, '#3A3F4C', '⌨'], [160, '#3A3F4C', '🔊']]) { circ(c, x, 220, 56, col); txt(c, ic, x, 224, 40, '#FFFFFF', 900); } circ(c, 0, 400, 66, '#FF3B30'); txt(c, '✆', 0, 404, 54, '#FFFFFF', 900); c.restore(); }
const tapedPeep = (cc, cx, cy, r, lt, o = {}) => { cc.fillStyle = '#030305'; cc.fillRect(cx - r, cy - r, r * 2, r * 2);
  for (let i = -3; i <= 3; i++) { cc.save(); cc.translate(cx, cy + i * 110); cc.rotate(-.18 + i * .05); const g = cc.createLinearGradient(0, -50, 0, 50); g.addColorStop(0, '#1A1B20'); g.addColorStop(.45, '#3A3C44'); g.addColorStop(.55, '#2A2C33'); g.addColorStop(1, '#141519'); cc.fillStyle = g; cc.fillRect(-r * 1.4, -50, r * 2.8, 100); cc.strokeStyle = 'rgba(255,255,255,.06)'; cc.lineWidth = 2; for (let k = 0; k < 30; k++) { cc.beginPath(); cc.moveTo(-r * 1.4 + k * 30, -50); cc.lineTo(-r * 1.4 + k * 30 + 10, 50); cc.stroke(); } cc.restore(); }
  cc.strokeStyle = 'rgba(80,80,90,.35)'; cc.lineWidth = 3; for (let i = -6; i < 7; i++) { cc.beginPath(); cc.moveTo(cx - r, cy + i * 40 + Math.sin(i) * 10); cc.lineTo(cx + r, cy + i * 40 - 20); cc.stroke(); }
  if (o.peel) { cc.save(); cc.beginPath(); cc.moveTo(cx + r, cy - r); cc.lineTo(cx + r - o.peel * 2 * r, cy - r); cc.lineTo(cx + r, cy - r + o.peel * 2 * r); cc.closePath(); cc.clip(); cc.save(); cc.translate(cx, cy); cc.scale(.62, .62); cc.translate(-540, -1000); stairElev(cc, lt, 9, { flick: true }); cc.restore(); cc.restore(); } };
const hallKnock = (c, lt, ks, o = {}) => { const sh = ks.some(k => lt > k && lt < k + .12) ? 9 : 0; c.save(); c.translate(sh, 0); kubaHall(c, lt, Object.assign({ underLight: 1 }, o)); c.restore(); };
// 0. ODPOWIEDŹ Z ODC. 3: nagranie z monitoringu klatki Kuby, 01:10 — kaptur, klucze. B: obcy z klatki.
// 0. HAK: pikowane drzwi 94 z bliska, czarny wizjer. PUK. PUK. PUK.
// 1. 01:12 — Kuba sam. Mama na nocnej zmianie. Telefon milczy.
// 2. PUKANIE. Nikt nie dzwonił domofonem — ktoś już jest w klatce.
// 3. WIZJER: czarno. Zaklejony od zewnątrz.
// 4. GŁOS LENY: „Kuba! To ja, Lena! Uciekłam mu! Otwórz, proszę!” — „Lena?!” (BŁĄD 1)
// 5. TELEFON: Kuba dzwoni do Leny. Za drzwiami odzywa się dzwonek jej telefonu.
// 6. PUŁAPKA: znowu ten sam głos, słowo w słowo. Kuba przekręca zamek (BŁĄD 2)… i zamiera. To nagranie.
// 7. Najpierw MAMA LENY (sprawdzenie, czy to naprawdę Lena): „Lena śpi obok mnie. Telefon zgubiła wczoraj w szkole.”
// 8. Potem 112 + ZASADA
// rękawiczka (czarna, bez skóry) — ręka obcego
const GLOVE = { jacket: '#1A1B22', dark: '#0E0F14', skin: '#24252C' };
function glove(c, fx, fy, ang, s = 1) { c.save(); c.translate(fx, fy); c.scale(s, s); c.rotate(ang); fillRR(c, 170, -70, 700, 140, 50, GLOVE.jacket); fillRR(c, 150, -78, 60, 156, 20, GLOVE.dark); fillRR(c, 40, -56, 150, 112, 46, GLOVE.skin); fillRR(c, -6, -18, 90, 38, 19, GLOVE.skin); c.strokeStyle = 'rgba(255,255,255,.08)'; c.lineWidth = 3; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(60, -30 + i * 30); c.lineTo(170, -30 + i * 30); c.stroke(); } c.restore(); }
// szkolna szatnia: kafelki, kraty boksów, wieszaki z kurtkami, ławka, buty, świetlówka, plan lekcji, zegar
function szatnia(c, lt, o = {}) {
  c.fillStyle = '#C9CFC4'; c.fillRect(0, 0, W, 1420); for (let r = 0; r < 24; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(110,120,110,.22)'; c.lineWidth = 2; c.strokeRect(q * 80, r * 60, 80, 60); }
  c.fillStyle = '#5E7F6A'; c.fillRect(0, 980, W, 440); c.fillStyle = '#4A6A56'; c.fillRect(0, 972, W, 12);
  const fl = (o.flick && hash(Math.floor(lt * 9)) > .7) ? .25 : 1; fillRR(c, 300, 30, 480, 26, 6, `rgba(240,250,255,${fl})`); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 60, 10, 540, 500, 900); g.addColorStop(0, `rgba(230,245,255,${.2 * fl})`); g.addColorStop(1, 'rgba(230,245,255,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 1400); c.restore();
  fillRR(c, 60, 140, 260, 70, 8, '#2F6FEB'); txt(c, 'SZATNIA 8B', 190, 176, 30, '#FFFFFF', 900);
  fillRR(c, 380, 120, 220, 300, 6, '#F2EEE4'); txt(c, 'PLAN LEKCJI', 490, 150, 18, '#14161B', 900); for (let i = 0; i < 7; i++) { fillRR(c, 396, 172 + i * 34, 188, 24, 3, ['#CDE6F5', '#F5E07A', '#FFD0D0', '#D4F0D0'][i % 4]); }
  wallClock(c, 700, 230, 60, o.hh ?? 2, o.mm ?? 20); fillRR(c, 820, 130, 160, 220, 6, '#FFFFFF'); txt(c, 'ZGUBIONE', 900, 160, 18, '#C23A3A', 900); txt(c, 'RZECZY', 900, 184, 18, '#C23A3A', 900); fillRR(c, 840, 210, 120, 120, 8, '#9AA2AB');
  fillRR(c, 0, 610, W, 22, 4, '#8A6A40'); const jk = ['#C0392B', '#2E86C1', null, '#1E8449', '#B9770E', '#34495E'];
  for (let i = 0; i < 6; i++) { const x = 90 + i * 180; fillRR(c, x - 6, 620, 12, 40, 4, '#9AA2AB'); if (!jk[i]) continue; c.save(); c.translate(x, 660); c.rotate((hash(i) - .5) * .06); fillRR(c, -70, 0, 140, 420, 30, jk[i]); fillRR(c, -40, -10, 80, 50, 20, 'rgba(0,0,0,.25)'); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(-3, 40, 6, 370); for (let k = 0; k < 4; k++) circ(c, 14, 70 + k * 80, 6, 'rgba(255,255,255,.4)'); c.restore(); }
  // kurtka Leny: fioletowa, brelok „L”, kieszeń
  if (o.lenaJacket !== false) { c.save(); c.translate(450, 660); fillRR(c, -80, 0, 160, 450, 34, '#9B6BC9'); fillRR(c, -46, -10, 92, 56, 22, '#7E50A8'); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(-3, 46, 6, 390); fillRR(c, -70, 270, 64, 90, 10, '#7E50A8'); circ(c, 50, 120, 14, '#F5C542'); txt(c, 'L', 50, 121, 16, '#14161B', 900); c.restore(); }
  fillRR(c, 40, 1240, 1000, 40, 8, '#B08A58'); c.fillStyle = '#5A5E66'; c.fillRect(80, 1280, 14, 140); c.fillRect(986, 1280, 14, 140);
  for (let i = 0; i < 4; i++) { const x = 220 + i * 230; fillRR(c, x - 46, 1130, 92, 110, 28, ['#2A2D36', '#C0392B', '#2E86C1', '#1E8449'][i]); c.strokeStyle = 'rgba(255,255,255,.4)'; c.lineWidth = 3; c.beginPath(); c.moveTo(x - 20, 1130); c.lineTo(x, 1110); c.lineTo(x + 20, 1130); c.stroke(); }
  c.strokeStyle = 'rgba(60,70,70,.7)'; c.lineWidth = 4; for (let x = 900; x < W; x += 34) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 1420); c.stroke(); } for (let y = 0; y < 1420; y += 34) { c.beginPath(); c.moveTo(900, y); c.lineTo(W, y); c.stroke(); }
  c.fillStyle = '#9AA6AE'; c.fillRect(0, 1420, W, 500); for (let r = 0; r < 8; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(80,90,100,.25)'; c.strokeRect(q * 80 + (r % 2) * 40, 1420 + r * 64, 80, 64); }
}
// telefon Leny: ekran blokady
function lenaLock(c, x, y, s, a = 0) { c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); fillRR(c, -60, -110, 120, 220, 18, '#16171C'); fillRR(c, -54, -104, 108, 208, 14, '#3B2A5A'); txt(c, '14:20', 0, -60, 26, '#FFFFFF', 900); fillRR(c, -44, -20, 88, 34, 8, 'rgba(255,255,255,.2)'); txt(c, '💬 8B klasa', 0, -3, 12, '#FFFFFF', 800); txt(c, 'Lena 💜', 0, 70, 14, '#FFFFFF', 800); c.restore(); }
// czerwona czapka z daszkiem wystająca z kieszeni (trop A) i pęk kluczy z żółtym brelokiem (trop B)
function capInPocket(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-.3); c.fillStyle = '#C23A3A'; c.beginPath(); c.ellipse(0, 0, 44, 26, 0, Math.PI, 0); c.fill(); fillRR(c, 10, -6, 56, 14, 7, '#9A2A2A'); c.restore(); }
// zakapturzony: postać bez twarzy (czarna plama w kapturze)
function hooded(c, x, y, s, o = {}) { person(c, 'kaptur', x, y, s, Object.assign({ still: true }, o)); if (!o.back) { const hy = y - 238 * s; c.fillStyle = '#060608'; c.beginPath(); c.ellipse(x, hy + 4 * s, 40 * s, 46 * s, 0, 0, 7); c.fill(); if (o.eyes) { circ(c, x - 14 * s, hy, 3.5 * s, `rgba(255,255,255,${o.eyes})`); circ(c, x + 14 * s, hy, 3.5 * s, `rgba(255,255,255,${o.eyes})`); } } }
// 9. WCZORAJ, SZATNIA: Lena wiesza kurtkę (telefon w kieszeni), Zuzia obok, Bartek nagrywa. Dzwonek. Wszyscy wychodzą.
//    Ktoś zostaje: kaptur, bez twarzy. Z kieszeni wystaje czerwony daszek, u pasa klucze z żółtym brelokiem. Zabiera telefon.
// 10. 00:41 — z telefonu Leny ktoś pisze na grupie klasowej. Bartek, Zuzia… i Kuba odpisuje.
// ekran telefonu: wiadomości głosowe Leny pocięte i sklejone w jedno nagranie
function spliceScreen(c, lt, x, y, s, a) { c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.shadowColor = 'rgba(120,150,255,.5)'; c.shadowBlur = 50; fillRR(c, -200, -340, 400, 680, 44, '#16171C'); c.shadowColor = 'transparent'; fillRR(c, -186, -326, 372, 652, 34, '#0B0D14');
  txt(c, 'Lena 💜 · wiadomości głosowe', 0, -280, 20, '#C9CDD2', 800);
  const msgs = [['„…Kuba!…”', '0:01'], ['„…to ja, Lena…”', '0:02'], ['„…uciekłam mu…”', '0:02'], ['„…otwórz, proszę…”', '0:02']];
  msgs.forEach(([t, d], i) => { const yy = -220 + i * 86, on = lt > .6 + i * .5; fillRR(c, -160, yy, 320, 66, 20, on ? '#7E50A8' : '#2A2D36'); txt(c, '▶', -132, yy + 33, 22, '#FFFFFF', 900); txt(c, t, -104, yy + 33, 20, '#FFFFFF', 800, 'left'); txt(c, d, 146, yy + 33, 16, 'rgba(255,255,255,.7)', 800, 'right'); });
  txt(c, '✂  ✂  ✂', 0, 150, 30, '#F5C542', 900); fillRR(c, -160, 190, 320, 90, 18, '#1E2230'); for (let k = 0; k < 40; k++) { const h = 8 + Math.abs(Math.sin(k * 1.7) * 30 + Math.sin(k * .5) * 10); fillRR(c, -150 + k * 7.5, 235 - h / 2, 4, h, 2, k / 40 < clamp(lt / 3.2) ? '#FF4D6D' : '#5A5E66'); }
  txt(c, 'nagranie_kuba.m4a  0:07', 0, 300, 18, '#C9CDD2', 800); c.restore(); }
// 11. 01:10 — KILKA MINUT PRZED PUKANIEM: zakapturzony idzie po schodach na klatce Kuby, w ręku sklejone nagranie, klucze dzwonią.
//     Pod drzwiami Kuby (nr 3) zakleja wizjer taśmą.
// 9. DRUGIE NAPIĘCIE: cienie pod drzwiami wracają. Pod drzwiami wsuwa się kartka: „WIEM, ŻE SŁUCHASZ.”
// 10. ZAKOŃCZENIE: wizjer jaśnieje — taśma schodzi. Oko i uśmiech tuż przy szkle. Głos Leny… który przechodzi w męski: „Dobranoc, Kuba.”

// ===================== SCENY: GRUPA KLASOWA · ODC. 4 „Nie zostawaj sam w szatni!” =====================
KINDS.szatniarz = Object.assign({}, KINDS.obcy, { jacket: '#56606B', dark: '#454E58', pants: '#2A2D36', shoes: '#111214' });
// pan z szatni: szary fartuch roboczy, identyfikator, klucze u pasa
function szatniarz(c, x, y, s, o = {}) { person(c, 'szatniarz', x, y, s, Object.assign({ still: true }, o)); if (o.back) return; c.save(); if (o.alpha != null) c.globalAlpha = o.alpha;
  fillRR(c, x + 18 * s, y - 196 * s, 46 * s, 30 * s, 4 * s, '#F2EEE4'); fillRR(c, x + 18 * s, y - 196 * s, 46 * s, 9 * s, 3 * s, '#2F6FEB'); c.restore();
  if (o.keys !== false) keyRing(c, x - 40 * s, y - 128 * s, .32 * s, o.t || 0, 1.2); }
// pudło „ZGUBIONE RZECZY” z bliska: szalik, rękawiczka, piórnik, czerwona czapka Bartka, telefon Leny
function lostBox(c, lt, o = {}) { c.fillStyle = '#5E7F6A'; c.fillRect(0, 0, W, H); for (let r = 0; r < 20; r++) for (let q = 0; q < 10; q++) { c.strokeStyle = 'rgba(0,0,0,.08)'; c.lineWidth = 2; c.strokeRect(q * 120, r * 100, 120, 100); }
  fillRR(c, 120, 820, 840, 820, 10, '#9C7347'); // tył pudła
  // rzeczy
  c.save(); c.translate(260, 860); c.rotate(-.2); for (let i = 0; i < 6; i++) fillRR(c, i * 46, 0, 46, 220, 8, i % 2 ? '#2E86C1' : '#F2EEE4'); c.restore();
  fillRR(c, 640, 900, 150, 190, 60, '#1E8449'); fillRR(c, 600, 960, 70, 90, 30, '#1E8449');
  fillRR(c, 300, 1060, 300, 90, 30, '#F5C542'); txt(c, '✏', 450, 1105, 40, '#14161B', 900);
  // czerwona czapka z daszkiem i metką
  c.save(); c.translate(720, 1120); c.rotate(.15); c.fillStyle = '#C23A3A'; c.beginPath(); c.ellipse(0, 0, 150, 92, 0, Math.PI, 0); c.fill(); fillRR(c, 40, -18, 210, 44, 22, '#9A2A2A'); fillRR(c, -60, -70, 120, 40, 6, '#F2EEE4'); txt(c, 'B. K. 8B', 0, -50, 26, '#14161B', 900); c.restore();
  // telefon Leny: fioletowe etui z naklejką „L”
  if (!o.phoneGone) { c.save(); c.translate(460, 1010); c.rotate(-.12); fillRR(c, -110, -190, 220, 380, 34, '#9B6BC9'); fillRR(c, -96, -176, 192, 352, 26, '#0B0D14'); circ(c, 0, 120, 26, '#F5C542'); txt(c, 'L', 0, 122, 30, '#14161B', 900);
    if (o.glow) { c.globalAlpha = o.glow; fillRR(c, -96, -176, 192, 352, 26, '#3B2A5A'); txt(c, '14:36', 0, -110, 40, '#FFFFFF', 900); c.globalAlpha = 1; } c.restore(); }
  fillRR(c, 80, 1180, 920, 520, 14, '#B98A55'); fillRR(c, 80, 1180, 920, 30, 8, '#A47A49'); c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(530, 1210, 6, 490);
  c.save(); c.translate(540, 1420); c.rotate(-.04); txt(c, 'ZGUBIONE', 0, -40, 84, '#1B1C22', 900); txt(c, 'RZECZY', 0, 50, 84, '#1B1C22', 900); c.restore();
  c.fillStyle = '#3E4E44'; c.fillRect(0, 1700, W, 220); }
// duży telefon Leny w dłoni Kuby: powiadomienia (z możliwym zdjęciem)
function phoneBig(c, lt, msgs, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); if (o.bg) o.bg(c);
  const sh = o.shake ? Math.sin(lt * 80) * o.shake : 0; c.save(); c.translate(540 + sh, 980); c.rotate(-.03);
  c.shadowColor = 'rgba(160,120,255,.45)'; c.shadowBlur = 90; fillRR(c, -340, -600, 680, 1200, 80, o.caseCol || '#9B6BC9'); c.shadowColor = 'transparent'; fillRR(c, -312, -572, 624, 1144, 60, '#0B0D14');
  const bg = c.createLinearGradient(0, -572, 0, 572); bg.addColorStop(0, o.scr1 || '#3B2A5A'); bg.addColorStop(1, '#0B0D14'); fillRR(c, -312, -572, 624, 1144, 60, bg);
  txt(c, o.time || '14:36', 0, -440, 120, '#FFFFFF', 800); txt(c, o.date || 'czwartek, 19 listopada', 0, -350, 30, 'rgba(255,255,255,.8)', 700);
  let yy = -270; msgs.forEach(([from, text, photo, ts], i) => { const y = yy; yy += (photo ? 420 : 180) + 30; const a = clamp((lt - (ts || 0)) / .3); if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * -30);
    const hgt = photo ? 420 : 180; fillRR(c, -290, y, 580, hgt, 36, 'rgba(40,42,52,.92)'); circ(c, -236, y + 56, 30, from === 'Nowy Uczeń' ? '#FF3B30' : '#5A5E66'); txt(c, from[0], -236, y + 58, 30, '#FFFFFF', 900);
    txt(c, from, -190, y + 44, 28, '#FFFFFF', 900, 'left'); txt(c, 'teraz', 270, y + 44, 22, 'rgba(255,255,255,.6)', 700, 'right');
    text.split('\n').forEach((l, j) => txt(c, l, -190, y + 96 + j * 40, 32, '#E8E8EE', 700, 'left'));
    if (photo) { c.save(); c.beginPath(); rr(c, -250, y + 150, 500, 250, 20); c.clip(); photo(c, -250, y + 150, 500, 250); c.restore(); }
    c.restore(); });
  c.restore(); if (o.hand !== false) hand(c, 830 + sh, 1500, 1.15, o.handKind || KINDS.kuba);
  if (o.shake) { c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 5; for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) { c.beginPath(); c.arc(540 + sx * 380, 980, 30 + k * 26, sx > 0 ? -.6 : Math.PI - .6, sx > 0 ? .6 : Math.PI + .6); c.stroke(); } } }
// zdjęcie: Kuba śpi — zrobione z wnętrza jego pokoju, nocą, z datownikiem
function photoSleep(c, x, y, w, h) { c.fillStyle = '#0B1020'; c.fillRect(x, y, w, h); fillRR(c, x + w * .08, y + h * .45, w * .84, h * .45, 8, '#2A3350'); fillRR(c, x + w * .12, y + h * .4, w * .3, h * .2, 10, '#C9D2DE'); circ(c, x + w * .27, y + h * .44, h * .11, '#E3AC88'); c.fillStyle = '#F5C542'; c.beginPath(); c.ellipse(x + w * .27, y + h * .37, h * .12, h * .07, 0, Math.PI, 0); c.fill(); fillRR(c, x + w * .35, y + h * .5, w * .55, h * .3, 10, '#3A5A9A');
  fillRR(c, x + w * .62, y + h * .08, w * .28, h * .26, 3, '#1B2340'); c.fillStyle = 'rgba(160,200,255,.12)'; c.fillRect(x, y, w, h); txt(c, '02:14', x + w - 10, y + h - 14, h * .1, '#FF9A2A', 900, 'right'); }
// tablica na zapleczu: zdjęcia połączone czerwoną nitką, lista klasy, dorobione klucze na biurku
function backWall(c, lt, o = {}) { c.fillStyle = '#4A4F58'; c.fillRect(0, 0, W, H); for (let i = 0; i < 14; i++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(i * 80, 0, 40, 1500); }
  fillRR(c, 60, 180, 960, 1060, 12, '#7A5634'); fillRR(c, 80, 200, 920, 1020, 8, '#B88B5A'); for (let k = 0; k < 220; k++) circ(c, 80 + hash(k) * 920, 200 + hash(k + 7) * 1020, 2, 'rgba(90,60,30,.35)');
  const P = [[130, 250, 300, 220, photoDoor3, 'Kwiatowa 12/3'], [620, 240, 330, 220, photoUnderWindow, 'okno Leny'], [140, 640, 300, 210, photoStop, 'przystanek'], [640, 650, 300, 210, photoWindow, '8B · 3 piętro'], [380, 440, 320, 220, photoSleep, '???']];
  const ctr = P.map(([x, y, w, h]) => [x + w / 2, y + h / 2]); c.strokeStyle = '#D7263D'; c.lineWidth = 5; c.beginPath(); c.moveTo(...ctr[0]); c.lineTo(...ctr[1]); c.lineTo(...ctr[3]); c.lineTo(...ctr[2]); c.lineTo(...ctr[0]); c.moveTo(...ctr[0]); c.lineTo(540, 1000); c.stroke();
  P.forEach(([x, y, w, h, fn, cap], i) => { const a = clamp((lt - (o.t0 || 0) - i * .6) / .3); c.save(); c.globalAlpha = Math.max(.15, a); c.translate(x + w / 2, y + h / 2); c.rotate((hash(i + 3) - .5) * .12); fillRR(c, -w / 2 - 12, -h / 2 - 12, w + 24, h + 70, 4, '#F2EEE4'); fn(c, -w / 2, -h / 2, w, h); txt(c, cap, 0, h / 2 + 30, 24, '#14161B', 800); c.restore(); circ(c, x + w / 2, y - 6, 10, '#D7263D'); });
  // lista klasy z zakreślonymi imionami
  c.save(); c.translate(540, 1030); c.rotate(.04); fillRR(c, -150, -120, 300, 240, 4, '#FFFFFF'); txt(c, 'KLASA 8B', 0, -90, 26, '#14161B', 900); ['Bartek K.', 'Kuba S.', 'Lena W.', 'Zuzia M.'].forEach((n, i) => { txt(c, n, -120, -44 + i * 44, 24, '#14161B', 700, 'left'); if (i === 1 || i === 2) { c.strokeStyle = '#D7263D'; c.lineWidth = 4; c.beginPath(); c.ellipse(-60, -44 + i * 44, 80, 22, 0, 0, 7); c.stroke(); } }); c.restore(); circ(c, 540, 905, 10, '#D7263D');
  // biurko: nowe klucze świeżo dorobione, przywieszka „3”
  fillRR(c, 0, 1500, W, 420, 0, '#5A3D26'); fillRR(c, 0, 1490, W, 24, 4, '#7A5634');
  if (o.desk !== false) { for (let i = 0; i < 3; i++) { c.save(); c.translate(600 + i * 120, 1640 + (i % 2) * 30); c.rotate(-.5 + i * .3); fillRR(c, -10, 0, 22, 110, 6, '#E6C76A'); for (let k = 0; k < 4; k++) fillRR(c, 12, 30 + k * 16, 10, 9, 2, '#E6C76A'); circ(c, 0, 0, 22, '#D4B355'); circ(c, 0, 0, 8, '#5A3D26'); c.restore(); }
    c.save(); c.translate(300, 1680); c.rotate(-.1); fillRR(c, -90, -40, 180, 80, 10, '#F5C542'); txt(c, '3', 0, 2, 50, '#14161B', 900); c.restore(); }
}
// pusta czarna szatnia z latarkami policji
function flashBeams(c, lt) { c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 2; i++) { const a = Math.sin(lt * 1.3 + i * 2) * .4, x = 300 + i * 500; const g = c.createRadialGradient(x, 1900, 10, x + Math.sin(a) * 600, 900, 500); g.addColorStop(0, 'rgba(255,250,220,.35)'); g.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x - 20, 1920); c.lineTo(x + Math.sin(a) * 900 - 300, 500); c.lineTo(x + Math.sin(a) * 900 + 300, 500); c.lineTo(x + 20, 1920); c.fill(); } c.restore(); }
// budynek szkoły z zewnątrz (zmierzch), radiowóz
function schoolOutside(c, lt) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#1A2340'); sky.addColorStop(1, '#5A4A6A'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  fillRR(c, -20, 300, 1120, 900, 0, '#C9A27A'); c.fillStyle = '#B08A62'; for (let r = 0; r < 16; r++) c.fillRect(-20, 300 + r * 56, 1120, 3);
  fillRR(c, 300, 230, 480, 100, 8, '#E8E4DA'); txt(c, 'SZKOŁA PODSTAWOWA NR 8', 540, 282, 30, '#14161B', 900);
  for (let r = 0; r < 3; r++) for (let q = 0; q < 5; q++) { const lit = hash(r * 5 + q) > .4; fillRR(c, 60 + q * 200, 380 + r * 230, 140, 160, 4, lit ? '#F2D08A' : '#2A3350'); c.fillStyle = '#E8E4DA'; c.fillRect(126 + q * 200, 380 + r * 230, 8, 160); }
  fillRR(c, 420, 980, 240, 220, 6, '#5A3D26'); fillRR(c, 440, 1000, 200, 200, 4, '#F2D08A');
  c.fillStyle = '#2A2D36'; c.fillRect(0, 1200, W, 720); c.fillStyle = '#3A3F48'; c.fillRect(0, 1200, W, 120); snow(c, lt, 60, .6); }

const S4 = 'GRUPA KLASOWA · ODC. 4';
// monitoring z prawdziwą godziną (01:10:ss)
function cctvAt(c, lt, label, hm) { cctv(c, lt, label); c.fillStyle = 'rgba(40,44,42,.92)'; c.fillRect(50, 274, 300, 38); const sec = 4 + Math.floor(lt); txt(c, hm + ':' + String(sec).padStart(2, '0'), 60, 292, 28, '#E8F0E8', 700, 'left'); }
// 0. HAK: pudło „ZGUBIONE RZECZY” — telefon Leny i czerwona czapka Bartka.
// 1. RANO W KLASIE: wszyscy patrzą na Bartka (czerwona czapka). Bartek się broni. Lena milczy. Maja… się uśmiecha.
// 2. PRZERWA: Lena mówi Kubie prawdę — wysyłała „Nowemu Uczniowi” głosówki.
// 3. ZUZIA COŚ WIDZIAŁA: zdjęcie z wczoraj — nowy pan z szatni fotografuje kurtki.
// 2. Pudło rzeczy znalezionych: telefon Leny i czapka Bartka.
// 3. Telefon Leny się świeci: „Znalazłeś 🙂 Zostań tam. Zaraz przyjdę.”
// 4. Pan z szatni: szeroki uśmiech, klucze u pasa. „Zgubiłeś coś, Kuba? Chodź na zaplecze.”
// 5. Te same klucze: teraz (pas pana z szatni) i wczoraj (zakapturzony w szatni).
// 6. Kuba: „To pan zabrał telefon Leny!” Uśmiech znika. Światło gaśnie. „Nikt cię tu nie usłyszy, Kuba.”
// 7. Ucieczka na korytarz, do p. Wiśniewskiej. ZASADA.
// 8. Policja. Szatnia pusta. Monitoring z klatki Kuby: ten sam człowiek. ODPOWIEDŹ Z ODC. 3: B.
// 9. Zaplecze: tablica ze zdjęciami (drzwi Kuby, okno Leny, przystanek), lista klasy, dorobione klucze.
// 10. Grupa klasowa: Bartek niewinny, Lena dziękuje, Zuzia przeprasza… a Maja wychodzi z grupy.
// pytanie-zagadka (wersja z własnym nagłówkiem i stopką)
function dilemma4(c, lt, pill, q, opts, t0, foot) { if (lt < t0) return; const p = eout(clamp((lt - t0) / .5)); c.save(); c.globalAlpha = p; c.fillStyle = 'rgba(0,0,0,.6)'; c.fillRect(0, 0, W, H);
  c.translate(0, (1 - p) * 40); fillRR(c, 60, 360, 960, 1140, 40, 'rgba(14,16,24,.96)'); c.strokeStyle = '#F5C542'; c.lineWidth = 4; rr(c, 60, 360, 960, 1140, 40); c.stroke();
  fillRR(c, 300, 330, 480, 64, 32, '#F5C542'); txt(c, pill, 540, 362, 34, '#14161B', 900);
  q.split('\n').forEach((l, i) => txt(c, l, 540, 470 + i * 52, 42, '#FFFFFF', 900));
  opts.forEach(([k, t], i) => { const y = 640 + i * 220, a = clamp((lt - t0 - .6 - i * .5) / .4); c.save(); c.globalAlpha = p * a; c.translate((1 - a) * 60, 0);
    fillRR(c, 110, y, 860, 180, 28, ['#2F6FEB', '#30A46C', '#D7263D'][i]); circ(c, 200, y + 90, 56, 'rgba(255,255,255,.2)'); txt(c, k, 200, y + 92, 64, '#FFFFFF', 900);
    t.split('\n').forEach((l, j, arr) => txt(c, l, 290, y + 90 + (j - (arr.length - 1) / 2) * 44, 36, '#FFFFFF', 800, 'left')); c.restore(); });
  const b = 1 + .05 * Math.sin(lt * 6); c.save(); c.translate(540, 1400); c.scale(b, b); txt(c, '👇 Typuj w komentarzu: A, B czy C', 0, -10, 38, '#F5C542', 900); txt(c, foot, 0, 44, 30, '#FF6B6B', 800); c.restore(); c.restore(); }
// 11. ZAKOŃCZENIE: wieczór, mama w domu, spokój… SMS: zdjęcie okna Kuby. „Zgubiłem klucze 🙂 Ale dorobiłem zapasowe.” Zamek w drzwiach się przekręca. Ciemność.

// ===================== CO ZROBISZ? · ODC. 1 „Obcy w aucie zna twoje imię” =====================
KINDS.kierowca = Object.assign({}, KINDS.sasiad, { jacket: '#5A3A28', dark: '#47301F', pants: '#22252B', skin: '#E8B48E' });
// ciemny sedan z boku (przodem w lewo); o.win: szyba kierowcy opuszczona (0..1), o.driver: rysuj kierowcę, o.mouth, o.door: tylne drzwi otwarte (0..1), o.lights
function carSide(c, lt, x, y, s, o = {}) { c.save(); c.translate(x, y); c.scale(s, s);
  if (o.lights) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(-470, -150, 10, -900, -100, 700); g.addColorStop(0, 'rgba(255,240,200,.55)'); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-460, -170); c.lineTo(-1500, -420); c.lineTo(-1500, 120); c.lineTo(-460, -110); c.fill(); c.restore(); }
  ell(c, 0, 8, 470, 24, 'rgba(0,0,0,.5)');
  c.fillStyle = '#1C2030'; c.beginPath(); c.moveTo(-460, -60); c.lineTo(-460, -170); c.quadraticCurveTo(-440, -230, -330, -250); c.lineTo(-230, -260); c.lineTo(-140, -400); c.quadraticCurveTo(-120, -420, -90, -420); c.lineTo(200, -420); c.quadraticCurveTo(240, -420, 260, -390); c.lineTo(330, -260); c.lineTo(430, -245); c.quadraticCurveTo(470, -235, 470, -170); c.lineTo(470, -60); c.closePath(); c.fill();
  c.fillStyle = 'rgba(255,255,255,.06)'; c.fillRect(-440, -215, 900, 10);
  // okna: przednie (kierowca) i tylne
  const fw = [-210, -395, 0, -265], rw = [20, -395, 230, -265];
  const winPath = (cc, [x0, y0, x1, y1], slant) => { cc.beginPath(); cc.moveTo(x0 + (slant ? 70 : 0), y0); cc.lineTo(x1 - (slant ? 0 : 50), y0); cc.lineTo(x1, y1); cc.lineTo(x0, y1); cc.closePath(); };
  c.save(); winPath(c, fw, true); c.clip(); c.fillStyle = '#05060A'; c.fillRect(-230, -420, 260, 180);
  if (o.driver !== false) { c.save(); c.globalAlpha = 1; person(c, 'kierowca', -105, -330 + 238 * 1.0 + 40, 1.0, { t: lt, look: 1, mouth: o.mouth === undefined ? 'grin' : o.mouth, still: true }); c.restore(); }
  const gl = 1 - (o.win || 0); if (gl > 0) { c.fillStyle = 'rgba(30,40,60,.88)'; c.fillRect(-230, -420, 260, 160 * gl + 5); c.fillStyle = 'rgba(160,190,230,.12)'; c.beginPath(); c.moveTo(-150, -395); c.lineTo(-100, -395); c.lineTo(-170, -395 + 150 * gl); c.lineTo(-210, -395 + 150 * gl); c.fill(); }
  c.restore(); c.strokeStyle = '#2C3246'; c.lineWidth = 8; winPath(c, fw, true); c.stroke();
  c.save(); winPath(c, rw, false); c.clip(); c.fillStyle = '#0B0D14'; c.fillRect(0, -420, 260, 180); c.fillStyle = 'rgba(30,40,60,.85)'; c.fillRect(0, -420, 260, 180); if (o.photosVisible) { for (let k = 0; k < 3; k++) fillRR(c, 60 + k * 50, -320 + k * 8, 40, 30, 3, 'rgba(240,235,220,.6)'); } c.restore(); c.strokeStyle = '#2C3246'; winPath(c, rw, false); c.stroke();
  // drzwi, klamki
  c.strokeStyle = 'rgba(0,0,0,.45)'; c.lineWidth = 5; c.beginPath(); c.moveTo(10, -400); c.lineTo(10, -70); c.moveTo(-230, -260); c.lineTo(-240, -70); c.moveTo(330, -260); c.lineTo(330, -70); c.stroke();
  fillRR(c, -120, -200, 60, 14, 6, '#3A4058'); fillRR(c, 120, -200, 60, 14, 6, '#3A4058');
  if (o.door) { const d = o.door; c.fillStyle = '#05060A'; c.beginPath(); c.moveTo(12, -398); c.lineTo(328, -262); c.lineTo(328, -72); c.lineTo(12, -72); c.fill(); c.save(); c.translate(330, 0); c.scale(1 - d * .7, 1); c.fillStyle = '#232838'; c.beginPath(); c.moveTo(0, -260); c.lineTo(d * 180, -250); c.lineTo(d * 180, -70); c.lineTo(0, -70); c.fill(); c.restore(); }
  // koła, światła
  for (const wx of [-290, 300]) { circ(c, wx, -40, 78, '#0A0B10'); circ(c, wx, -40, 40, '#3A4058'); circ(c, wx, -40, 14, '#1C2030'); }
  fillRR(c, -470, -175, 40, 34, 10, o.lights ? '#FFF4D0' : '#8A8F98'); fillRR(c, 440, -180, 34, 40, 8, '#C21B2A');
  if (o.brake) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(460, -160, 5, 460, -160, 140); g.addColorStop(0, 'rgba(255,40,40,.6)'); g.addColorStop(1, 'rgba(255,40,40,0)'); c.fillStyle = g; c.fillRect(320, -300, 300, 300); c.restore(); }
  c.restore(); }
// ulica nocą z chodnikiem (do scen z autem)
function nightStreet(c, lt, o = {}) { streetBg(c, lt, {}); snowfall(c, lt, 70, .7); c.fillStyle = '#3A3F4A'; c.fillRect(0, 1500, W, 50); c.fillStyle = '#1A1D24'; c.fillRect(0, 1550, W, 370); for (let i = 0; i < 6; i++) fillRR(c, ((i * 260 - (o.road || 0) * 1) % 1300 + 1300) % 1300 - 100, 1760, 140, 12, 4, 'rgba(230,230,210,.4)'); }
// zdjęcie Kuby zrobione z ukrycia (pod halą, nocą) z datownikiem
function photoKuba(c, x, y, w, h, stamp, ang = 0) { c.save(); c.translate(x, y); c.rotate(ang); fillRR(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 60, 4, '#F2EEE4');
  c.save(); c.beginPath(); c.rect(-w / 2, -h / 2, w, h); c.clip(); c.fillStyle = '#0E1322'; c.fillRect(-w / 2, -h / 2, w, h); const g = c.createRadialGradient(-w * .2, -h * .3, 5, -w * .2, -h * .1, w * .6); g.addColorStop(0, 'rgba(255,200,120,.45)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(-w / 2, -h / 2, w, h);
  c.fillStyle = '#2A3350'; c.fillRect(-w / 2, h * .25, w, h * .25); person(c, 'kuba', w * .08, h * .42, h / 620, { t: 0, look: -1, duffel: true, still: true }); c.restore();
  txt(c, stamp, w / 2 - 8, h / 2 + 30, Math.max(16, h * .09), '#E8590C', 900, 'right'); c.restore(); }
// tylne siedzenie z bliska: zdjęcia Kuby rozłożone na kanapie
function backSeat(c, lt) { c.fillStyle = '#0B0D14'; c.fillRect(0, 0, W, H); fillRR(c, -40, 700, W + 80, 900, 80, '#22252E'); fillRR(c, 60, 360, 420, 420, 60, '#2A2D38'); fillRR(c, 600, 360, 420, 420, 60, '#2A2D38'); c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 6; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(0, 900 + i * 120); c.lineTo(W, 900 + i * 120); c.stroke(); }
  [['PN 21:47', 300, 980, -.2], ['ŚR 21:46', 640, 940, .12], ['PT 21:48', 470, 1260, -.05], ['PN 21:45', 820, 1250, .2]].forEach(([s, x, y, a], i) => photoKuba(c, x, y, 300, 220, s, a));
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(560, 1100, 10, 560, 1100, 520); g.addColorStop(0, 'rgba(255,230,180,.18)'); g.addColorStop(1, 'rgba(255,230,180,0)'); c.fillStyle = g; c.fillRect(0, 500, W, 1200); c.restore(); }
// sklep całodobowy z zewnątrz
function shopFront(c, lt, o = {}) { nightStreet(c, lt); fillRR(c, 80, 560, 920, 960, 0, '#3A3F4A'); c.fillStyle = '#2E333D'; for (let r = 0; r < 14; r++) c.fillRect(80, 560 + r * 70, 920, 3);
  fillRR(c, 140, 600, 800, 120, 10, '#1E8449'); txt(c, 'SKLEP 24h', 540, 662, 72, '#FFFFFF', 900);
  fillRR(c, 140, 780, 500, 700, 6, '#F2E9C8'); for (let i = 0; i < 4; i++) { fillRR(c, 170, 830 + i * 150, 440, 14, 3, '#B9A47E'); for (let k = 0; k < 9; k++) fillRR(c, 180 + k * 48, 790 + i * 150, 36, 40, 4, ['#C0392B', '#2E86C1', '#F5C542', '#1E8449'][(k + i) % 4]); }
  fillRR(c, 680, 780, 240, 720, 6, '#C9D6DE'); c.fillStyle = 'rgba(255,255,255,.3)'; c.fillRect(780, 780, 6, 720); txt(c, '24h', 800, 900, 44, '#1E8449', 900);
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(400, 1100, 20, 400, 1300, 700); g.addColorStop(0, 'rgba(255,240,190,.45)'); g.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = g; c.fillRect(0, 700, W, 1220); c.restore(); }
// domofon z ekranem: na ekranie mężczyzna z torbą Kuby
function intercom(c, lt, o = {}) { c.fillStyle = '#CFC6B0'; c.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 60) { c.fillStyle = 'rgba(120,90,50,.08)'; c.fillRect(x, 0, 22, H); }
  fillRR(c, 170, 360, 740, 1220, 40, '#E8E4DA'); fillRR(c, 200, 390, 680, 1160, 30, '#2A2D36'); fillRR(c, 240, 430, 600, 760, 16, '#0A0D14');
  c.save(); c.beginPath(); rr(c, 240, 430, 600, 760, 16); c.clip(); c.fillStyle = '#1B2236'; c.fillRect(240, 430, 600, 760); c.fillStyle = '#2A3048'; c.fillRect(240, 980, 600, 210);
  person(c, 'kierowca', 560, 1340 + 120, 2.6, { t: lt, look: 0, mouth: o.mouth ?? 'grin', still: true });
  if (o.bag !== false) { fillRR(c, 300, 1050, 300, 150, 20, '#1E5AA8'); fillRR(c, 410, 1030, 80, 30, 10, '#123C70'); c.save(); c.translate(560, 1110); c.rotate(.1); fillRR(c, -60, -24, 120, 48, 8, '#F2EEE4'); txt(c, 'KUBA', 0, 2, 26, '#14161B', 900); c.restore(); }
  c.fillStyle = 'rgba(160,220,255,.1)'; c.fillRect(240, 430, 600, 760); c.fillStyle = 'rgba(255,255,255,.05)'; for (let y = 430; y < 1190; y += 6) c.fillRect(240, y, 600, 2); c.restore();
  txt(c, 'KAMERA · WEJŚCIE', 290, 465, 20, '#9AE6B4', 800, 'left'); if (Math.floor(lt * 2) % 2) circ(c, 810, 460, 9, '#FF3B30');
  fillRR(c, 260, 1240, 260, 120, 24, '#3A4058'); txt(c, '🔔', 390, 1300, 54, '#FFFFFF', 900); fillRR(c, 560, 1240, 260, 120, 24, o.pressGlow ? '#30A46C' : '#3A4058'); txt(c, '🔑 OTWÓRZ', 690, 1300, 32, '#FFFFFF', 900); }
// linie prędkości (bieg)
function speedLines(c, lt, a = .5) { c.strokeStyle = `rgba(255,255,255,${a})`; c.lineWidth = 4; for (let k = 0; k < 26; k++) { const y = hash(k) * H, x = ((hash(k + 5) * W + lt * 2400) % (W + 400)) - 200; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 160 + hash(k + 2) * 200, y); c.stroke(); } }
// wielka twarz z bliska (postać przeskalowana; głowa ok. y)
function faceClose(c, lt, kind, x, y, s, o = {}) { person(c, kind, x, y + 238 * s, s, Object.assign({ t: lt, still: true }, o)); }

KINDS.kasjerka = Object.assign({}, KINDS.kobieta, { jacket: '#1E8449', dark: '#176A3A', pants: '#1E8449', skin: '#F0C4A0' });
const P = (z1 = 1.08, d = 3) => { const f = push(1, z1, d); return (lt) => { const b = f(lt); b.x = (b.x || 0) + Math.sin(lt * 1.3) * 7 + Math.sin(lt * 3.7) * 2; b.y = (b.y || 0) + Math.cos(lt * 1.05) * 6; return b; }; };
// ---------- POSTACIE Z BLISKA (HD): szczegółowe twarze do zbliżeń ----------
// o.kind: kuba | kierowca | kasjerka | mama ; o.expr: neutral | fear | shock | smile | grin | cold | angry | talk ; o.look (-1..1), o.lookY, o.t, o.sweat, o.tears, o.dark
function faceHD(c, x, y, s, o = {}) { const t = o.t || 0, kd = o.kind || 'kuba', ex = o.expr || 'neutral'; c.save(); c.translate(x, y); c.scale(s, s);
  const SK = o.skin || { kuba: '#F3C3A0', kierowca: '#E2AE88', kasjerka: '#F0C4A0', mama: '#EFC09C', zosia: '#F6CDB0', policjant: '#E6B08A', babcia: '#F0C8B0', strazak: '#E2AE88', sasiad: '#D9A47E' }[kd], SKD = shade(SK, -.14);
  // tułów i ubranie
  const cloth = o.cloth || (o.home && kd === 'kuba' ? '#2F4A7A' : { kuba: '#5E7A3A', kierowca: '#5A3A28', kasjerka: '#1E8449', mama: '#D98CA8', zosia: '#B79CE0', policjant: '#1F2C4C', babcia: '#8A3A4A', strazak: '#1E2A40', sasiad: '#4A6A8A' }[kd]);
  if (!o.noBody) {
  c.fillStyle = cloth; c.beginPath(); c.moveTo(-430, 900); c.quadraticCurveTo(-420, 380, -150, 330); c.lineTo(150, 330); c.quadraticCurveTo(420, 380, 430, 900); c.fill();
  c.fillStyle = shade(cloth, -.18); c.beginPath(); c.moveTo(-430, 900); c.quadraticCurveTo(-410, 520, -260, 420); c.lineTo(-230, 900); c.fill();
  if (kd === 'kuba' && o.home) { c.fillStyle = 'rgba(255,255,255,.18)'; for (let k = 0; k < 6; k++) c.fillRect(-430, 420 + k * 80, 860, 26); fillRR(c, -90, 330, 180, 70, 30, '#24395E'); }
  if (kd === 'kuba' && !o.home) { c.strokeStyle = '#3E5426'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 360); c.lineTo(0, 900); c.stroke(); fillRR(c, -240, 440, 120, 100, 14, '#4E6830'); fillRR(c, 170, 420, 110, 64, 10, '#F5C542'); txt(c, '94', 225, 453, 40, '#14161B', 900);
    // szalik w paski
    for (let k = 0; k < 7; k++) { fillRR(c, -190 + k * 54, 300, 54, 110, 20, k % 2 ? '#F2EEE4' : '#1E9E8E'); } fillRR(c, 60, 360, 90, 260, 30, '#1E9E8E'); for (let k = 0; k < 4; k++) fillRR(c, 60, 400 + k * 56, 90, 22, 6, '#F2EEE4'); }
  if (kd === 'kierowca') { c.fillStyle = '#47301F'; c.beginPath(); c.moveTo(-170, 320); c.lineTo(-40, 520); c.lineTo(-120, 560); c.lineTo(-260, 380); c.fill(); c.beginPath(); c.moveTo(170, 320); c.lineTo(40, 520); c.lineTo(120, 560); c.lineTo(260, 380); c.fill(); fillRR(c, -60, 320, 120, 200, 10, '#2A2D36'); c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 4; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-380 + k * 30, 600 + k * 50); c.lineTo(-300 + k * 30, 640 + k * 50); c.stroke(); } }
  if (kd === 'zosia') { for (let k = 0; k < 14; k++) txt(c, '★', -360 + (k % 7) * 120, 520 + Math.floor(k / 7) * 140, 50, 'rgba(255,240,180,.7)', 900); fillRR(c, -110, 330, 220, 60, 30, '#F2EEE4'); }
  if (kd === 'mama') { c.fillStyle = '#C47292'; c.beginPath(); c.moveTo(-170, 330); c.lineTo(0, 620); c.lineTo(170, 330); c.lineTo(110, 330); c.lineTo(0, 520); c.lineTo(-110, 330); c.fill(); }
  if (kd === 'policjant') { fillRR(c, -60, 330, 120, 260, 6, '#9BB0D0'); fillRR(c, -330, 520, 660, 90, 10, '#D8E84A'); fillRR(c, 140, 420, 170, 70, 8, '#F2EEE4'); txt(c, 'POLICJA', 225, 455, 30, '#1F2C4C', 900); }
  if (kd === 'kasjerka') { fillRR(c, -120, 330, 240, 80, 20, '#F2EEE4'); fillRR(c, 150, 420, 160, 60, 8, '#F2EEE4'); txt(c, 'KASA 1', 230, 452, 28, '#1E8449', 900); }
  // szyja
  fillRR(c, -70, 200, 140, 160, 40, SKD);
  }
  // włosy z tyłu (mama, kasjerka)
  if (kd === 'mama') { c.fillStyle = '#3B2A22'; c.beginPath(); c.ellipse(0, -20, 300, 340, 0, 0, 7); c.fill(); fillRR(c, -300, -20, 600, 420, 120, '#3B2A22'); }
  if (kd === 'kasjerka') { c.fillStyle = '#5A3A26'; circ(c, 0, -300, 90, '#5A3A26'); c.beginPath(); c.ellipse(0, -40, 280, 300, 0, 0, 7); c.fill(); }
  // uszy
  for (const sx of [-1, 1]) { ell(c, sx * 255, 20, 40, 62, SK); ell(c, sx * 258, 22, 20, 34, SKD); }
  // głowa z cieniowaniem
  const g = c.createRadialGradient(-80, -100, 40, 0, 0, 320); g.addColorStop(0, shade(SK, .06)); g.addColorStop(1, SKD); c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 250, 285, 0, 0, 7); c.fill();
  // zarost i zmarszczki (kierowca)
  if (kd === 'kierowca') { for (let k = 0; k < 160; k++) { const a = Math.PI * (.12 + .76 * hash(k)), r = 150 + hash(k + 9) * 110; circ(c, Math.cos(a) * r * .95, 40 + Math.sin(a) * r * .9, 3.2, 'rgba(70,50,40,.45)'); }
    c.strokeStyle = 'rgba(120,70,50,.35)'; c.lineWidth = 5; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(-110, -170 - k * 26); c.quadraticCurveTo(0, -182 - k * 26, 110, -170 - k * 26); c.stroke(); } }
  if (o.creepy) { for (const sx of [-1, 1]) { const g2 = c.createRadialGradient(sx * 100, -20, 20, sx * 100, -20, 110); g2.addColorStop(0, 'rgba(60,20,30,.55)'); g2.addColorStop(1, 'rgba(60,20,30,0)'); c.fillStyle = g2; c.fillRect(sx * 100 - 120, -140, 240, 240); const g3 = c.createRadialGradient(sx * 150, 120, 10, sx * 150, 120, 110); g3.addColorStop(0, 'rgba(70,50,50,.35)'); g3.addColorStop(1, 'rgba(70,50,50,0)'); c.fillStyle = g3; c.fillRect(sx * 150 - 120, 0, 240, 240); }
    c.strokeStyle = 'rgba(90,50,40,.45)'; c.lineWidth = 5; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-150, -150 - k * 24); c.quadraticCurveTo(0, -165 - k * 24, 150, -150 - k * 24); c.stroke(); } for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 60, 80); c.quadraticCurveTo(sx * 110, 170, sx * 90, 230); c.stroke(); c.beginPath(); c.moveTo(sx * 190, -40); c.lineTo(sx * 225, -20); c.moveTo(sx * 190, -15); c.lineTo(sx * 222, 0); c.stroke(); } }
  // policzki, piegi
  if (!o.creepy) { ell(c, -150, 90, 52, 34, 'rgba(235,110,110,.28)'); ell(c, 150, 90, 52, 34, 'rgba(235,110,110,.28)'); }
  if (kd === 'kuba') for (let k = 0; k < 14; k++) circ(c, (k % 2 ? 1 : -1) * (120 + hash(k) * 70), 50 + hash(k + 3) * 70, 5, 'rgba(160,90,60,.55)');
  // oczy
  const lx = (o.look || 0) * 14, ly = (o.lookY || 0) * 10 + (ex === 'fear' ? -2 : 0); const wide = ex === 'shock' || ex === 'fear'; const blink = !o.noBlink && (t % 4) > 3.85;
  for (const sx of [-1, 1]) { const ex0 = sx * 100, ey0 = -20; c.save();
    if (kd === 'kierowca') { c.fillStyle = 'rgba(80,50,60,.35)'; c.beginPath(); c.ellipse(ex0, ey0 + 34, 62, 30, 0, 0, Math.PI); c.fill(); }
    const rw = wide ? 60 : 52, rh = blink ? 4 : wide ? 56 : (ex === 'cold' ? 28 : ex === 'grin' ? 34 : 44);
    c.beginPath(); c.ellipse(ex0, ey0, rw, rh, 0, 0, 7); c.fillStyle = '#FBFAF6'; c.fill(); c.clip();
    if (o.blood) { c.strokeStyle = 'rgba(200,40,40,.55)'; c.lineWidth = 3; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(ex0 + sx * 60, ey0 + (k - 3) * 12); c.quadraticCurveTo(ex0 + sx * 30, ey0 + (k - 3) * 6, ex0 + sx * 18, ey0 + (k - 3) * 3); c.stroke(); } }
    const ir = wide ? 20 : 24, ic = { kuba: '#5A3A22', kierowca: '#6A7A8A', kasjerka: '#4A6A3A', mama: '#5A3A22' }[kd];
    circ(c, ex0 + lx, ey0 + ly, ir, ic); circ(c, ex0 + lx, ey0 + ly, wide ? 9 : 12, '#0B0C10'); circ(c, ex0 + lx - 7, ey0 + ly - 8, 6, '#FFFFFF');
    c.restore(); c.strokeStyle = o.creepy ? 'rgba(170,40,50,.8)' : 'rgba(40,25,20,.6)'; c.lineWidth = o.creepy ? 8 : 5; c.beginPath(); c.ellipse(ex0, ey0, rw, rh, 0, o.creepy ? 0 : Math.PI * 1.05, o.creepy ? 7 : Math.PI * 1.95); c.stroke();
    if (ex === 'cold' || ex === 'grin') { c.fillStyle = SK; c.beginPath(); c.ellipse(ex0, ey0 - rh * .6, rw + 4, rh * .7, 0, Math.PI, 0); c.fill(); c.strokeStyle = 'rgba(40,25,20,.7)'; c.beginPath(); c.moveTo(ex0 - rw, ey0 - rh * .55); c.lineTo(ex0 + rw, ey0 - rh * .55); c.stroke(); } }
  // brwi
  const brow = { neutral: [0, 0], fear: [.32, -10], shock: [.1, -26], smile: [-.1, -6], grin: [-.25, 4], cold: [-.3, 10], angry: [-.42, 8], talk: [0, 0] }[ex] || [0, 0];
  const bc = { kuba: '#6A4A2A', kierowca: '#2A1E18', kasjerka: '#5A3A26', mama: '#3B2A22', zosia: '#7A5030', policjant: '#3A2A1E', babcia: '#B8B8B8', strazak: '#3A2A1E', sasiad: o.hair || '#2A1E18' }[kd];
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 100, -100 + brow[1]); c.rotate(sx * brow[0]); fillRR(c, -56, -11, 112, 22, 11, bc); c.restore(); }
  // nos
  c.fillStyle = shade(SK, -.2); c.beginPath(); c.ellipse(0, 60, 30, 22, 0, 0, Math.PI); c.fill(); circ(c, -12, 66, 5, 'rgba(60,30,20,.4)'); circ(c, 12, 66, 5, 'rgba(60,30,20,.4)');
  // usta
  const talkO = (o.talk ? Math.abs(Math.sin(t * 14)) : 0);
  c.save(); c.translate(0, 150);
  if (ex === 'shock' || ex === 'fear' && !o.talk) { const h = ex === 'shock' ? 56 : 34; c.fillStyle = '#5A1E1E'; c.beginPath(); c.ellipse(0, 0, ex === 'shock' ? 40 : 46, h, 0, 0, 7); c.fill(); c.fillStyle = '#C0505A'; c.beginPath(); c.ellipse(0, h * .5, 26, h * .35, 0, 0, 7); c.fill(); }
  else if (ex === 'grin') { c.fillStyle = '#3A1414'; c.beginPath(); c.moveTo(-130, -20); c.quadraticCurveTo(0, 90, 130, -20); c.quadraticCurveTo(0, 30, -130, -20); c.fill(); c.fillStyle = '#F6F2E6'; c.beginPath(); c.moveTo(-118, -14); c.quadraticCurveTo(0, 70, 118, -14); c.quadraticCurveTo(0, 18, -118, -14); c.fill(); c.strokeStyle = 'rgba(80,60,50,.5)'; c.lineWidth = 3; for (let k = -5; k <= 5; k++) { c.beginPath(); c.moveTo(k * 20, 8 - Math.abs(k) * 2); c.lineTo(k * 20, 40 - Math.abs(k) * 5); c.stroke(); } c.strokeStyle = 'rgba(60,30,25,.8)'; c.lineWidth = 6; c.beginPath(); c.moveTo(-140, -26); c.quadraticCurveTo(-135, -10, -122, -12); c.moveTo(140, -26); c.quadraticCurveTo(135, -10, 122, -12); c.stroke(); }
  else if (ex === 'smile') { c.strokeStyle = '#7A2A2A'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(-70, -10); c.quadraticCurveTo(0, 40 + talkO * 10, 70, -10); c.stroke(); }
  else if (ex === 'angry') { c.fillStyle = '#5A1E1E'; fillRR(c, -60, -14, 120, 30 + talkO * 26, 14, '#5A1E1E'); fillRR(c, -54, -12, 108, 12, 4, '#F6F2E6'); }
  else { if (o.talk) { c.fillStyle = '#5A1E1E'; c.beginPath(); c.ellipse(0, 0, 44, 8 + talkO * 30, 0, 0, 7); c.fill(); } else { c.strokeStyle = '#7A2A2A'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(-50, 0); c.quadraticCurveTo(0, ex === 'cold' ? 2 : 8, 50, 0); c.stroke(); } }
  c.restore();
  // pot, łzy
  if (o.sweat) { c.fillStyle = 'rgba(180,220,255,.8)'; c.beginPath(); const sy = -120 + ((t * 60) % 140); c.moveTo(200, sy); c.quadraticCurveTo(220, sy + 30, 200, sy + 40); c.quadraticCurveTo(180, sy + 30, 200, sy); c.fill(); }
  if (o.tears) { c.fillStyle = 'rgba(160,210,255,.75)'; for (const sx of [-1, 1]) fillRR(c, sx * 100 - 8, 30, 16, 60 + (t * 40 % 60), 8, 'rgba(160,210,255,.7)'); }
  // włosy / czapka
  if (kd === 'kuba' && o.home) { c.fillStyle = '#6A4A2A'; c.beginPath(); c.moveTo(-255, -40); c.quadraticCurveTo(-260, -300, 0, -305); c.quadraticCurveTo(260, -300, 255, -40); c.quadraticCurveTo(200, -150, 120, -170); for (let k = 0; k < 7; k++) { const xx = 120 - k * 40; c.lineTo(xx - 20, -260 + (k % 2) * 50); c.lineTo(xx - 40, -175); } c.quadraticCurveTo(-200, -150, -255, -40); c.fill(); for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-120 + k * 60, -290); c.lineTo(-100 + k * 60, -360 + (k % 2) * 20); c.lineTo(-80 + k * 60, -290); c.fill(); } }
  if (kd === 'zosia') { c.fillStyle = '#7A5030'; c.beginPath(); c.moveTo(-255, -20); c.quadraticCurveTo(-260, -300, 0, -300); c.quadraticCurveTo(260, -300, 255, -20); c.quadraticCurveTo(140, -210, 0, -200); c.quadraticCurveTo(-140, -210, -255, -20); c.fill(); for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 300, 40, 70, 150, sx * .2, 0, 7); c.fill(); c.save(); c.translate(sx * 270, -110); fillRR(c, -50, -24, 100, 48, 24, '#FF6B9A'); circ(c, 0, 0, 20, '#E0507A'); c.restore(); } }
  if (kd === 'policjant') { fillRR(c, -230, -150, 460, 60, 16, '#16203A'); c.fillStyle = '#1F2C4C'; c.beginPath(); c.moveTo(-270, -150); c.quadraticCurveTo(-240, -330, 0, -340); c.quadraticCurveTo(240, -330, 270, -150); c.fill(); fillRR(c, -280, -165, 560, 30, 12, '#2A3A5E'); circ(c, 0, -240, 34, '#F5C542'); txt(c, '★', 0, -237, 40, '#7A5A20', 900); }
  if (kd === 'babcia') { c.fillStyle = '#D8D8D8'; c.beginPath(); c.moveTo(-255, -30); c.quadraticCurveTo(-260, -300, 0, -300); c.quadraticCurveTo(260, -300, 255, -30); c.quadraticCurveTo(170, -200, 0, -190); c.quadraticCurveTo(-170, -200, -255, -30); c.fill(); circ(c, 0, -330, 80, '#D0D0D0'); for (let k = 0; k < 6; k++) { c.strokeStyle = 'rgba(150,150,150,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(0, -330, 30 + k * 8, k, k + 2); c.stroke(); }
    c.strokeStyle = '#7A5A3A'; c.lineWidth = 9; for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 100, -20, 70, 0, 7); c.stroke(); } c.beginPath(); c.moveTo(-30, -24); c.lineTo(30, -24); c.stroke(); c.strokeStyle = 'rgba(120,70,50,.3)'; c.lineWidth = 4; for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(sx * 175, -40 + k * 18); c.lineTo(sx * 215, -50 + k * 18); c.stroke(); } }
  if (kd === 'strazak') { c.fillStyle = '#F5C542'; c.beginPath(); c.ellipse(0, -170, 300, 200, 0, Math.PI, 0); c.fill(); fillRR(c, -320, -190, 640, 50, 20, '#D9A82A'); c.fillStyle = '#C21B2A'; fillRR(c, -40, -360, 80, 180, 20, '#E8B83A'); fillRR(c, -120, -300, 240, 60, 10, '#C21B2A'); txt(c, 'PSP', 0, -268, 44, '#FFFFFF', 900); if (o.mask) { fillRR(c, -150, 60, 300, 200, 80, '#2A2D36'); circ(c, 0, 170, 50, '#4A4F58'); } }
  if (kd === 'sasiad') { c.fillStyle = o.hair || '#2A1E18'; c.beginPath(); c.moveTo(-252, -60); c.quadraticCurveTo(-260, -300, 0, -300); c.quadraticCurveTo(260, -300, 252, -60); c.quadraticCurveTo(160, -210, 0, -205); c.quadraticCurveTo(-160, -210, -252, -60); c.fill(); if (o.cap) { fillRR(c, -270, -250, 540, 140, 60, o.cap); } }
  if (kd === 'kuba' && !o.home) { c.fillStyle = '#6A4A2A'; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-200 + k * 70, -170); c.lineTo(-170 + k * 70, -110); c.lineTo(-140 + k * 70, -170); c.fill(); }
    c.fillStyle = '#F2A51E'; c.beginPath(); c.ellipse(0, -190, 270, 190, 0, Math.PI, 0); c.fill(); fillRR(c, -280, -230, 560, 90, 40, '#D98E12'); c.strokeStyle = 'rgba(160,100,10,.5)'; c.lineWidth = 6; for (let k = -6; k <= 6; k++) { c.beginPath(); c.moveTo(k * 40, -226); c.lineTo(k * 40, -146); c.stroke(); } circ(c, 0, -390, 64, '#F5C542'); for (let k = 0; k < 10; k++) circ(c, Math.cos(k) * 40, -390 + Math.sin(k * 1.7) * 40, 14, '#E8B13A'); }
  if (kd === 'kierowca' && o.bald) { c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.ellipse(-60, -200, 110, 40, -.3, 0, 7); c.fill(); c.strokeStyle = 'rgba(120,70,50,.35)'; c.lineWidth = 5; c.beginPath(); c.moveTo(80, -150); c.lineTo(150, -60); c.stroke(); }
  if (kd === 'kierowca' && !o.bald) { c.fillStyle = '#2A1E18'; c.beginPath(); c.moveTo(-250, -60); c.quadraticCurveTo(-270, -300, 0, -300); c.quadraticCurveTo(250, -300, 255, -80); c.quadraticCurveTo(200, -210, 40, -200); c.quadraticCurveTo(-120, -230, -250, -60); c.fill(); c.fillStyle = 'rgba(255,255,255,.08)'; c.beginPath(); c.ellipse(-60, -250, 120, 22, -.2, 0, 7); c.fill(); }
  if (kd === 'kasjerka') { c.fillStyle = '#5A3A26'; c.beginPath(); c.moveTo(-255, -40); c.quadraticCurveTo(-250, -290, 0, -295); c.quadraticCurveTo(250, -290, 255, -40); c.quadraticCurveTo(160, -200, 0, -190); c.quadraticCurveTo(-160, -200, -255, -40); c.fill(); }
  if (kd === 'mama') { c.fillStyle = '#3B2A22'; c.beginPath(); c.moveTo(-260, 0); c.quadraticCurveTo(-250, -300, 0, -300); c.quadraticCurveTo(250, -300, 260, 0); c.quadraticCurveTo(170, -190, 0, -200); c.quadraticCurveTo(-170, -190, -260, 0); c.fill(); }
  if (o.dark) { c.fillStyle = `rgba(4,5,10,${o.dark})`; c.fillRect(-600, -700, 1200, 1700); }
  c.restore(); }
// czerwony celownik z podpisem (jak oznaczenie dowodu)
function target(c, lt, x, y, w, h, lab, t0 = 0) { if (lt < t0) return; const p = eout(clamp((lt - t0) / .25)); const k = 1.4 - .4 * p; c.save(); c.translate(x, y); c.scale(k, k); c.globalAlpha = p; c.strokeStyle = '#FF2A35'; c.lineWidth = 7; const L = Math.min(w, h) * .28;
  for (const [sx, sy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { c.beginPath(); c.moveTo(sx * w / 2, sy * h / 2 - sy * L); c.lineTo(sx * w / 2, sy * h / 2); c.lineTo(sx * w / 2 - sx * L, sy * h / 2); c.stroke(); }
  c.lineWidth = 3; c.beginPath(); c.moveTo(-16, 0); c.lineTo(16, 0); c.moveTo(0, -16); c.lineTo(0, 16); c.stroke();
  if (lab) { c.font = '900 40px ' + FONT; const tw = c.measureText(lab).width + 30; fillRR(c, -tw / 2, h / 2 + 16, tw, 56, 6, 'rgba(120,0,10,.85)'); c.strokeStyle = '#FF2A35'; c.lineWidth = 3; rr(c, -tw / 2, h / 2 + 16, tw, 56, 6); c.stroke(); txt(c, lab, 0, h / 2 + 45, 34, '#FF5A62', 900); } c.restore(); }
// czerwona przekrzywiona etykieta „ZASADA #n”
function ruleTag(c, lt, n, t0 = 0, x = 540, y = 470) { if (lt < t0) return; const p = back(clamp((lt - t0) / .3)); c.save(); c.translate(x, y); c.rotate(-.06); c.scale(p, p); fillRR(c, -170, -42, 340, 84, 10, '#D7263D'); c.strokeStyle = '#FFFFFF'; c.lineWidth = 4; rr(c, -160, -32, 320, 64, 6); c.stroke(); txt(c, 'ZASADA #' + n, 0, 3, 46, '#FFFFFF', 900); c.restore(); }
const FACE = (kd, ex, o = {}) => (c, lt) => { const bg = o.bg || '#0E1220'; c.fillStyle = bg; c.fillRect(0, 0, W, H); if (o.scene) o.scene(c, lt); faceHD(c, 540, o.y || 900, o.s || 1.25, Object.assign({ kind: kd, expr: ex, t: lt }, o)); if (o.night !== false) night(c, o.n ?? .3, [{ x: 540, y: o.y || 900, r: 640, a: .9 }]); };

// ---------- POSTAĆ HD w całości (duża głowa, ubranie ze wzorem) ----------
// y = stopy; s = skala (s=1 → ok. 1000 px wysokości). o: kind, expr, home, look, talk, walk, arms ('down'|'up'|'phone'|'reach'|'hold'), item ('teddy'|'phone'|'flash')
function personHD(c, x, y, s, o = {}) { const kd = o.kind || 'kuba', t = o.t || 0; c.save(); c.translate(x, y); c.scale(s, s); if (o.flip) c.scale(-1, 1);
  const cloth = o.cloth || (o.home && kd === 'kuba' ? '#2F4A7A' : { kuba: '#5E7A3A', kierowca: '#5A3A28', mama: '#D98CA8', zosia: '#B79CE0', policjant: '#1F2C4C', kasjerka: '#1E8449', babcia: '#8A3A4A', strazak: '#1E2A40', sasiad: '#4A6A8A' }[kd]);
  const pants = o.pants || (o.home && kd === 'kuba' ? '#2F4A7A' : { kuba: '#2F3A52', kierowca: '#22252B', mama: '#D98CA8', zosia: '#B79CE0', policjant: '#16203A', kasjerka: '#2A2D36', babcia: '#5A4A5A', strazak: '#1E2A40', sasiad: '#2A2D36' }[kd]);
  const SK = o.skin || { kuba: '#F3C3A0', kierowca: '#E2AE88', kasjerka: '#F0C4A0', mama: '#EFC09C', zosia: '#F6CDB0', policjant: '#E6B08A', babcia: '#F0C8B0', strazak: '#E2AE88', sasiad: '#D9A47E' }[kd];
  const wk = o.walk != null ? Math.sin(o.walk) : 0, bob = o.walk != null ? Math.abs(Math.cos(o.walk)) * 10 : Math.sin(t * 2) * 3; const small = kd === 'zosia' ? .8 : 1;
  c.scale(small, small);
  ell(c, 0, 0, 170, 22, 'rgba(0,0,0,.35)');
  // nogi + kapcie/buty
  for (const [sx, ph] of [[-1, wk], [1, -wk]]) { c.save(); c.translate(sx * 60, -330); c.rotate(ph * .35); fillRR(c, -48, 0, 96, 300, 40, pants); if (o.home && kd === 'kuba') { c.fillStyle = 'rgba(255,255,255,.18)'; for (let k = 0; k < 4; k++) c.fillRect(-48, 40 + k * 70, 96, 20); } fillRR(c, -60, 280, 130, 60, 30, o.home || kd === 'zosia' || kd === 'mama' ? '#E8DCC8' : '#14161B'); c.restore(); }
  // tułów
  c.translate(0, -bob); const ty = -720, th = 420; const g = c.createLinearGradient(-170, 0, 170, 0); g.addColorStop(0, shade(cloth, .08)); g.addColorStop(1, shade(cloth, -.15)); c.fillStyle = g; c.beginPath(); c.moveTo(-170, ty + 80); c.quadraticCurveTo(-170, ty, -90, ty); c.lineTo(90, ty); c.quadraticCurveTo(170, ty, 170, ty + 80); c.lineTo(kd === 'mama' || kd === 'zosia' ? 210 : 160, ty + th + (kd === 'mama' || kd === 'zosia' ? 90 : 0)); c.lineTo(kd === 'mama' || kd === 'zosia' ? -210 : -160, ty + th + (kd === 'mama' || kd === 'zosia' ? 90 : 0)); c.closePath(); c.fill();
  c.save(); c.clip(); if (o.home && kd === 'kuba') { c.fillStyle = 'rgba(255,255,255,.18)'; for (let k = 0; k < 6; k++) c.fillRect(-200, ty + 40 + k * 70, 400, 22); }
  if (kd === 'zosia') for (let k = 0; k < 10; k++) txt(c, '★', -150 + (k % 4) * 100, ty + 80 + Math.floor(k / 4) * 120, 44, 'rgba(255,240,180,.75)', 900);
  if (kd === 'mama') { c.fillStyle = '#C47292'; c.beginPath(); c.moveTo(-90, ty); c.lineTo(20, ty + 300); c.lineTo(60, ty + 300); c.lineTo(-30, ty); c.fill(); fillRR(c, -180, ty + 250, 360, 40, 10, '#C47292'); }
  if (kd === 'policjant') { fillRR(c, -170, ty + 210, 340, 70, 0, '#D8E84A'); fillRR(c, 40, ty + 90, 110, 50, 6, '#F2EEE4'); txt(c, 'POLICJA', 95, ty + 115, 20, '#1F2C4C', 900); }
  if (kd === 'kierowca') { c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, ty); c.lineTo(0, ty + th); c.stroke(); }
  if (kd === 'strazak') { for (const yy of [ty + 200, ty + 300]) fillRR(c, -170, yy, 340, 30, 0, '#D8E84A'); fillRR(c, -170, ty + 214, 340, 6, 0, '#C9CDD2'); }
  if (kd === 'babcia') { for (let k = 0; k < 5; k++) circ(c, 0, ty + 60 + k * 70, 10, '#E8D8B0'); c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 6; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(-170 + k * 45, ty); c.lineTo(-170 + k * 45, ty + th + 90); c.stroke(); } }
  if (o.vest) { fillRR(c, -170, ty + 30, 340, 340, 20, '#F2C200'); fillRR(c, -170, ty + 200, 340, 30, 0, '#C9CDD2'); fillRR(c, -120, ty + 90, 240, 70, 8, '#F2EEE4'); txt(c, o.vest, 0, ty + 125, 26, '#14161B', 900); }
  c.restore();
  // ręce
  const arm = (sx, ang, len = 300) => { c.save(); c.translate(sx * 160, ty + 60); c.rotate(ang); fillRR(c, -42, 0, 84, len, 40, shade(cloth, -.05)); if (o.home && kd === 'kuba') { c.fillStyle = 'rgba(255,255,255,.18)'; for (let k = 0; k < 4; k++) c.fillRect(-42, 40 + k * 66, 84, 18); } circ(c, 0, len + 10, 44, SK); c.restore(); };
  const A = o.arms || 'down', sw = o.walk != null ? Math.sin(o.walk) * .4 : 0;
  if (A === 'up') { arm(-1, 2.6); arm(1, -2.6); } else if (A === 'reach') { arm(-1, sw * .3); arm(1, -1.3, 320); } else if (A === 'hold' || A === 'phone') { arm(-1, .1 + sw * .3); arm(1, -2.3, 240); } else { arm(-1, .12 + sw); arm(1, -.12 - sw); }
  // głowa (faceHD bez tułowia)
  faceHD(c, 0, ty - 150, .62, Object.assign({}, o, { noBody: true }));
  // rekwizyty
  if (o.item === 'teddy') { c.save(); c.translate(-140, ty + 260); circ(c, 0, 0, 80, '#B0773A'); circ(c, 0, -100, 64, '#B0773A'); circ(c, -48, -150, 24, '#B0773A'); circ(c, 48, -150, 24, '#B0773A'); circ(c, -22, -108, 8, '#14161B'); circ(c, 22, -108, 8, '#14161B'); ell(c, 0, -84, 20, 14, '#E8C79A'); c.restore(); }
  if (o.item === 'phone' || A === 'phone') { c.save(); c.translate(160 + Math.sin(-2.3) * -240 * 0 + 120, ty - 40); fillRR(c, -36, -64, 72, 128, 12, '#14161B'); fillRR(c, -30, -58, 60, 116, 8, '#5FD0FF'); c.restore(); }
  if (o.item === 'flash') { c.save(); c.translate(320, ty + 80); fillRR(c, -20, -60, 40, 120, 10, '#14161B'); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(0, -60, 5, 0, -500, 500); lg.addColorStop(0, 'rgba(255,250,220,.6)'); lg.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(-14, -60); c.lineTo(-300, -900); c.lineTo(300, -900); c.lineTo(14, -60); c.fill(); c.restore(); }
  c.restore(); }
// łazienka w bloku: kafelki, wanna, umywalka, lustro, pralka, drzwi z zamkiem i szparą światła
function homeBath(c, lt, o = {}) { c.fillStyle = '#D9E4E8'; c.fillRect(0, 0, W, 1450); for (let r = 0; r < 26; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(110,130,140,.25)'; c.lineWidth = 2; c.strokeRect(q * 80, r * 56, 80, 56); } c.fillStyle = '#5A8AA0'; c.fillRect(0, 760, W, 16);
  fillRR(c, 40, 980, 560, 440, 40, '#F2F2EE'); fillRR(c, 60, 1000, 520, 80, 30, '#DDE6EA'); fillRR(c, 460, 860, 20, 140, 8, '#C9CDD2');
  fillRR(c, 700, 380, 260, 330, 14, '#B8CAD4'); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.moveTo(720, 400); c.lineTo(800, 400); c.lineTo(720, 520); c.fill(); fillRR(c, 680, 900, 300, 80, 30, '#F2F2EE'); fillRR(c, 810, 850, 20, 60, 6, '#C9CDD2'); fillRR(c, 700, 980, 260, 440, 10, '#E8E8E4'); circ(c, 830, 1180, 90, '#9AA6AE'); circ(c, 830, 1180, 70, '#3A4A5A');
  fillRR(c, 300, 300, 30, 160, 6, '#C9CDD2'); for (let k = 0; k < 3; k++) fillRR(c, 260, 330 + k * 40, 110, 26, 6, ['#FF8A8A', '#8AC8FF', '#FFD86A'][k]);
  c.fillStyle = '#B9C4C8'; c.fillRect(0, 1450, W, 470); for (let r = 0; r < 8; r++) for (let q = 0; q < 14; q++) { c.strokeStyle = 'rgba(80,90,100,.25)'; c.strokeRect(q * 80 + (r % 2) * 40, 1450 + r * 60, 80, 60); }
  if (o.dark) { c.fillStyle = `rgba(2,3,8,${o.dark})`; c.fillRect(0, 0, W, H); } }
// drzwi łazienki od środka (z bliska): zamek, szpara pod drzwiami ze światłem i cieniem stóp
function bathDoor(c, lt, o = {}) { c.fillStyle = '#D9E4E8'; c.fillRect(0, 0, W, H); fillRR(c, 180, 120, 720, 1500, 6, '#EDE7DA'); c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 6; c.strokeRect(240, 200, 600, 560); c.strokeRect(240, 840, 600, 680);
  fillRR(c, 760, 860, 50, 110, 10, '#C9CDD2'); fillRR(c, 700, 960, 130, 24, 10, '#C9CDD2'); circ(c, 785, 1040, 22, '#9AA2AB'); c.save(); c.translate(785, 1040); c.rotate(o.locked ? Math.PI / 2 : 0); fillRR(c, -6, -18, 12, 36, 4, '#5A5E66'); c.restore();
  const gl = o.gap ?? 1; c.fillStyle = `rgba(255,220,150,${.8 * gl})`; c.fillRect(180, 1620, 720, 20); if (o.feet) { fillRR(c, 400, 1620, 90, 20, 4, 'rgba(10,8,12,.95)'); fillRR(c, 560, 1620, 90, 20, 4, 'rgba(10,8,12,.95)'); }
  c.fillStyle = '#B9C4C8'; c.fillRect(0, 1640, W, 280); if (o.dark) { c.fillStyle = `rgba(2,3,8,${o.dark})`; c.fillRect(0, 0, W, H); if (o.feet || gl > 0) { c.fillStyle = `rgba(255,220,150,${.8 * gl})`; c.fillRect(180, 1620, 720, 20); if (o.feet) { fillRR(c, 400, 1620, 90, 20, 4, 'rgba(10,8,12,1)'); fillRR(c, 560, 1620, 90, 20, 4, 'rgba(10,8,12,1)'); } } } }
// sypialnia mamy: łóżko, szafka, lampka, zasłony
function momRoom(c, lt, o = {}) { c.fillStyle = '#3A3550'; c.fillRect(0, 0, W, 1420); for (let x = 0; x < W; x += 90) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(x, 0, 40, 1420); } fillRR(c, 600, 200, 380, 520, 8, '#1B2236'); c.fillStyle = '#7A4A6A'; c.fillRect(560, 180, 90, 580); c.fillRect(930, 180, 90, 580); for (let k = 0; k < 20; k++) circ(c, 620 + hash(k) * 340, 220 + hash(k + 4) * 480, 3, 'rgba(255,255,255,.7)');
  fillRR(c, 80, 1100, 900, 360, 30, '#8A6A50'); fillRR(c, 100, 1060, 860, 220, 40, '#E8DCC8'); fillRR(c, 120, 1020, 260, 120, 40, '#F2EEE4'); fillRR(c, 360, 1110, 600, 260, 40, '#C47292');
  fillRR(c, 40, 900, 160, 200, 10, '#6A4A30'); fillRR(c, 80, 820, 80, 80, 30, '#F5D58A'); if (o.lamp) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(120, 850, 10, 120, 850, 600); g.addColorStop(0, 'rgba(255,220,150,.45)'); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(0, 300, W, 1200); c.restore(); }
  c.fillStyle = '#2A2438'; c.fillRect(0, 1420, W, 500); }
// klawiatura telefonu z numerem (z bliska, w dłoni)
function dialPad(c, lt, num, o = {}) { c.fillStyle = '#0B0D14'; c.fillRect(0, 0, W, H); if (o.bg) o.bg(c); c.save(); c.translate(540, 980); c.rotate(-.04); fillRR(c, -330, -600, 660, 1200, 80, '#16171C'); fillRR(c, -306, -576, 612, 1152, 60, '#0E1018');
  txt(c, o.time || '23:33', -230, -520, 30, '#FFFFFF', 800); txt(c, num, 0, -380, 110, '#FFFFFF', 700); if (o.sub) txt(c, o.sub, 0, -280, 34, o.subCol || '#30D158', 800);
  const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#']; keys.forEach((k, i) => { const kx = -190 + (i % 3) * 190, ky = -150 + Math.floor(i / 3) * 170; const hot = o.hot && o.hot.includes(k) && Math.floor(lt * 4) % 2 === 0; circ(c, kx, ky, 70, hot ? '#5A6070' : '#2A2D36'); txt(c, k, kx, ky + 2, 56, '#FFFFFF', 700); });
  circ(c, 0, 520, 70, o.endCall ? '#FF3B30' : '#30D158'); txt(c, '📞', 0, 522, 54, '#FFFFFF', 900); c.restore(); hand(c, 900, 1560, 1.15, o.hk || KINDS.kobieta); }
const D = (fn) => fn;

// ===== rekwizyty i tła pełnego odcinka =====

function motes(c, lt, x, y, r, n = 26, col = '255,235,190', a = .55) { c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < n; k++) { const h = hash(k + 7000), h2 = hash(k + 7100); const px = x + (h - .5) * 2 * r + Math.sin(lt * .7 + k) * 30, py = y + (((h2 - .5) * 2 * r + lt * (12 + h * 18)) % (2 * r) + 2 * r) % (2 * r) - r; const tw = .5 + .5 * Math.sin(lt * 3 + k * 1.7); c.fillStyle = `rgba(${col},${a * tw * (1 - Math.hypot(px - x, py - y) / (r * 1.5))})`; c.beginPath(); c.arc(px, py, 2 + h * 3, 0, 7); c.fill(); } c.restore(); }
const NIGHT = (c, a = .5, x = 540, y = 1100, r = 640) => night(c, a, [{ x, y, r, a: .9 }]);
// latarka telefonu (stożek światła)
function flashCone(c, x, y, ang = -Math.PI / 2, a = .5) { motes(c, (typeof _lt === 'number' ? _lt : 0), x + Math.cos(ang) * 600, y + Math.sin(ang) * 600, 260, 16, '255,250,225', a * .9); c.save(); c.globalCompositeOperation = 'lighter'; c.translate(x, y); c.rotate(ang + Math.PI / 2); const g = c.createRadialGradient(0, 0, 10, 0, -500, 700); g.addColorStop(0, `rgba(255,250,225,${a})`); g.addColorStop(1, 'rgba(255,250,225,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-20, 0); c.lineTo(-420, -1100); c.lineTo(420, -1100); c.lineTo(20, 0); c.fill(); c.restore(); }
// przedpokój po ciemku z latarką
function hallDark(c, lt, o = {}) { kubaHall(c, lt, Object.assign({ underLight: 0 }, o)); c.fillStyle = `rgba(2,3,8,${o.dark ?? .82})`; c.fillRect(0, 0, W, H); if (o.flash !== false) flashCone(c, o.fx ?? 540, o.fy ?? 1900, o.fa ?? -1.75, .55); }
// dym (warstwy kłębów)
function smoke(c, lt, a = .6, y0 = 0) { for (let k = 0; k < 26; k++) { const x = (hash(k) * W + Math.sin(lt * .5 + k) * 60 + lt * 30 * (hash(k + 3) - .5)) % (W + 200) - 100, y = y0 + hash(k + 7) * (H - y0) - (lt * 40 * hash(k + 1)) % 400; const r = 120 + hash(k + 2) * 180; const g = c.createRadialGradient(x, y, 10, x, y, r); g.addColorStop(0, `rgba(150,150,155,${a * .5})`); g.addColorStop(1, 'rgba(150,150,155,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); } }
// wóz strażacki z boku
function fireTruck(c, lt, x, y, s = 1) { c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 10, 640, 30, 'rgba(0,0,0,.45)'); fillRR(c, -620, -420, 1240, 380, 20, '#C21B2A'); fillRR(c, -620, -420, 330, 380, 30, '#D62635'); fillRR(c, -590, -390, 250, 150, 14, '#AFC6E0'); fillRR(c, -260, -400, 840, 40, 6, '#9AA2AB'); for (let k = 0; k < 12; k++) fillRR(c, -240 + k * 68, -440, 14, 60, 4, '#C9CDD2'); fillRR(c, -240, -470, 820, 26, 6, '#C9CDD2');
  fillRR(c, -620, -150, 1240, 40, 0, '#F2EEE4'); txt(c, 'STRAŻ POŻARNA · 998', 0, -128, 34, '#C21B2A', 900); for (let k = 0; k < 4; k++) fillRR(c, -200 + k * 190, -330, 150, 150, 8, '#9E1824'); for (const wx of [-430, 180, 430]) { circ(c, wx, -30, 80, '#0A0B10'); circ(c, wx, -30, 38, '#9AA2AB'); }
  const on = Math.floor(lt * 6) % 2; fillRR(c, -560, -470, 160, 40, 10, on ? '#3A8AFF' : '#1A3A8A'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(-480, -450, 10, -480, -450, 600); g.addColorStop(0, on ? 'rgba(60,120,255,.5)' : 'rgba(255,40,40,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(-1200, -1200, 2400, 1600); c.restore(); c.restore(); }
// drzwi od strony klatki z tabliczką
function doorOutside(c, lt, o = {}) { photoDoor3(c, 0, 0, W, H); c.save(); c.translate(540, 520); fillRR(c, -220, -60, 440, 120, 8, '#C9A15A'); c.strokeStyle = '#7A5A20'; c.lineWidth = 4; rr(c, -210, -50, 420, 100, 6); c.stroke(); txt(c, 'KOWALSCY', 0, -14, 40, '#3A2A10', 900); txt(c, 'Anna · Kuba · Zosia', 0, 30, 30, '#3A2A10', 800); c.restore(); if (o.note) { const p = clamp(o.note); c.save(); c.translate(540, 1880 - p * 160); fillRR(c, -150, -10, 300, 200, 4, '#F2EEE4'); c.restore(); } }
// kartka wsunięta pod drzwi (z bliska, od środka)
function noteClose(c, lt, p = 1) { c.fillStyle = '#5A3D26'; c.fillRect(0, 0, W, H); c.fillStyle = '#4A3220'; for (let i = 0; i < 12; i++) c.fillRect(0, i * 170, W, 4); c.save(); c.translate(540, 1100 - p * 120); c.rotate(-.06); fillRR(c, -330, -230, 660, 460, 6, '#F2EEE4'); c.strokeStyle = 'rgba(0,0,0,.08)'; c.lineWidth = 2; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-300, -170 + k * 48); c.lineTo(300, -170 + k * 48); c.stroke(); } txt(c, 'WYJDŹCIE.', 0, -50, 96, '#14161B', 900); txt(c, 'GAZ!', 0, 80, 120, '#C23A3A', 900); c.restore(); }
// dziurka od klucza z wytrychem
function keyholePick(c, lt) { c.fillStyle = '#4A3220'; c.fillRect(0, 0, W, H); fillRR(c, 360, 560, 360, 800, 40, '#C9A15A'); fillRR(c, 380, 580, 320, 760, 30, '#B8904A'); c.fillStyle = '#14161B'; c.beginPath(); c.arc(540, 900, 60, 0, 7); c.fill(); c.fillRect(515, 900, 50, 180); const j = Math.sin(lt * 26) * 10; c.save(); c.translate(540 + j, 950); c.rotate(.3 + Math.sin(lt * 18) * .08); fillRR(c, -8, -20, 16, 420, 6, '#9AA2AB'); fillRR(c, -8, -20, 60, 14, 4, '#9AA2AB'); c.restore(); c.save(); c.translate(560 - j, 990); c.rotate(-.2); fillRR(c, -6, 0, 12, 380, 6, '#7A8088'); c.restore(); }
// router: diody gasną
function routerClose(c, lt, off) { c.fillStyle = '#1B2236'; c.fillRect(0, 0, W, H); fillRR(c, 140, 900, 800, 240, 40, '#E8E4DA'); for (let k = 0; k < 6; k++) circ(c, 260 + k * 110, 1020, 18, off ? '#3A3F48' : (Math.floor(lt * 8 + k) % 3 ? '#30D158' : '#9AE6B4')); fillRR(c, 300, 660, 20, 260, 8, '#C9CDD2'); fillRR(c, 760, 660, 20, 260, 8, '#C9CDD2'); }
// krzesło pod klamką
function chairAtDoor(c, x, y, s = 1, ang = -.35) { c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ang); c.strokeStyle = '#6A4A2A'; c.lineWidth = 26; c.lineCap = 'round'; c.beginPath(); c.moveTo(-120, 0); c.lineTo(-120, -420); c.moveTo(120, 0); c.lineTo(120, -200); c.moveTo(-120, -200); c.lineTo(160, -200); c.stroke(); fillRR(c, -150, -230, 330, 40, 10, '#8A6A40'); c.restore(); }
// miś z bliska: szew, w środku mikrofon z czerwoną diodą
function teddyClose(c, lt, o = {}) { c.fillStyle = '#2E3A52'; c.fillRect(0, 0, W, H); const B = '#B0773A'; circ(c, 540, 1240, 380, B); circ(c, 540, 760, 260, B); circ(c, 360, 560, 90, B); circ(c, 720, 560, 90, B); circ(c, 360, 560, 50, '#E8C79A'); circ(c, 720, 560, 50, '#E8C79A'); ell(c, 540, 840, 90, 64, '#E8C79A'); circ(c, 460, 740, 22, '#14161B'); circ(c, 620, 740, 22, '#14161B'); circ(c, 540, 820, 20, '#3A2010');
  c.strokeStyle = '#3A2010'; c.lineWidth = 6; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(440 + k * 28, 1120); c.lineTo(456 + k * 28, 1160); c.stroke(); } c.strokeStyle = '#2A1408'; c.lineWidth = 4; c.beginPath(); c.moveTo(430, 1140); c.lineTo(700, 1140); c.stroke();
  if (o.open) { c.fillStyle = '#F2E8D0'; c.beginPath(); c.ellipse(560, 1150, 150, 70 * o.open, 0, 0, 7); c.fill(); fillRR(c, 500, 1120, 120, 60, 8, '#14161B'); if (Math.floor(lt * 3) % 2 === 0) { circ(c, 590, 1135, 9, '#FF3B30'); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 590, 1135, 40, 'rgba(255,40,40,.35)'); c.restore(); } } }
function deviceClose(c, lt) { c.fillStyle = '#1B1408'; c.fillRect(0, 0, W, H); fillRR(c, 240, 760, 600, 360, 30, '#14161B'); fillRR(c, 270, 790, 540, 300, 20, '#22252E'); for (let k = 0; k < 7; k++) for (let q = 0; q < 4; q++) circ(c, 330 + k * 60, 860 + q * 50, 10, '#0B0C10'); fillRR(c, 700, 830, 70, 40, 6, '#2A2D36'); const on = Math.floor(lt * 3) % 2 === 0; circ(c, 735, 1050, 18, on ? '#FF3B30' : '#5A1010'); if (on) { c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 735, 1050, 90, 'rgba(255,40,40,.3)'); c.restore(); } txt(c, 'REC', 670, 1052, 28, on ? '#FF3B30' : '#5A1010', 900, 'right'); c.strokeStyle = '#C21B2A'; c.lineWidth = 6; c.beginPath(); c.moveTo(270, 1100); c.quadraticCurveTo(160, 1300, 60, 1350); c.stroke(); }
// mokry ręcznik pod drzwiami
function towelGap(c, lt, p = 1) { bathDoor(c, lt, { locked: true, gap: 1 - p, dark: .4 }); c.save(); c.globalAlpha = p; fillRR(c, 160, 1570, 760, 90, 30, '#5A8AC8'); c.strokeStyle = 'rgba(255,255,255,.3)'; c.lineWidth = 6; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(200 + k * 90, 1580); c.lineTo(220 + k * 90, 1650); c.stroke(); } for (let k = 0; k < 6; k++) circ(c, 220 + k * 120, 1680 + ((lt * 80 + k * 30) % 60), 6, 'rgba(160,210,255,.8)'); c.restore(); }
// tłum sąsiadów pod blokiem (różne postacie)
const NEIGH = [{ kind: 'sasiad', cloth: '#4A6A8A', hair: '#2A1E18' }, { kind: 'babcia' }, { kind: 'sasiad', cloth: '#7A3A2A', hair: '#8A6A40', skin: '#F0C4A0' }, { kind: 'sasiad', cloth: '#2F5A3A', hair: '#14161B', skin: '#C08060' }, { kind: 'sasiad', cloth: '#5A4A7A', hair: '#B0B0B0' }, { kind: 'sasiad', cloth: '#8A6A2A', hair: '#3A2A1E', cap: '#2A3A5E' }];
function crowd(c, lt, y, s, idx = [0, 2, 3, 4, 5], o = {}) { idx.forEach((k, i) => { const n = NEIGH[k]; personHD(c, 120 + i * (840 / Math.max(1, idx.length - 1)), y + (i % 2) * 30, s, Object.assign({ t: lt + i, expr: o.expr || 'fear', look: (i % 2 ? -1 : 1) * .5, arms: i % 3 === 1 ? 'hold' : 'down' }, n)); }); }
const PEEP = (fn) => (c, lt) => peepPOV(c, lt, (cc, cx, cy, r) => { cc.fillStyle = '#3A4058'; cc.fillRect(cx - r, cy - r, r * 2, r * 2); fn(cc, cx, cy, r, lt); });
// ===== OTWARCIE jak we wzorze: twarz z bliska → „Proste.” → 1:00 → blok z jednym oknem =====
function villainFace(c, lt, s = 1.5, ex = 'cold') { c.fillStyle = '#0E120E'; c.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 70) { c.fillStyle = 'rgba(60,80,60,.18)'; c.fillRect(x, 0, 30, H); } faceHD(c, 540, 860, s, { kind: 'kierowca', bald: true, expr: ex, t: lt, blood: true, look: 0, cloth: '#2F3A2A', noBlink: true, creepy: true, skin: '#D8C0A8' }); NIGHT(c, .35, 540, 860, 720); }
function lcdCard(c, lt, str, sub) { c.fillStyle = '#050507'; c.fillRect(0, 0, W, H); const p = back(clamp(lt / .35)); c.save(); c.translate(540, 900); c.scale(p, p); c.strokeStyle = '#FF2A2A'; c.lineWidth = 14; c.shadowColor = '#FF2A2A'; c.shadowBlur = 40; c.beginPath(); c.arc(0, 0, 300, 0, 7); c.stroke(); c.lineWidth = 6; for (let k = 0; k < 60; k++) { const a = k / 60 * 6.283; c.beginPath(); c.moveTo(Math.cos(a) * 270, Math.sin(a) * 270); c.lineTo(Math.cos(a) * (k % 5 ? 255 : 240), Math.sin(a) * (k % 5 ? 255 : 240)); c.stroke(); } c.font = `900 170px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#FF3B30'; c.fillText(str, 0, -10); c.shadowBlur = 0; c.font = `900 50px ${FONT}`; c.fillStyle = '#FF8A8A'; c.fillText(sub, 0, 140); c.restore(); }
// blok nocą: ciemne okna, jedno świeci (latarka) — zbliżenie kamerą przez shot()
function blockNight(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#161C2E'); c.fillStyle = sky; c.fillRect(0, 0, W, H); snowfall(c, lt, 80, .6); fillRR(c, 60, 120, 960, 1800, 0, '#232A3A'); for (let r = 0; r < 11; r++) for (let q = 0; q < 5; q++) { const x = 120 + q * 176, y = 180 + r * 160, lit = r === 6 && q === 2; fillRR(c, x - 8, y - 8, 136, 116, 4, '#3A4256'); fillRR(c, x, y, 120, 100, 3, lit ? '#F5C878' : '#0A0E1A'); fillRR(c, x - 12, y + 104, 144, 12, 3, '#4A5266'); if (lit) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x + 60, y + 50, 5, x + 60, y + 50, 260); g.addColorStop(0, 'rgba(255,210,140,.45)'); g.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = g; c.fillRect(x - 260, y - 260, 640, 620); c.restore(); c.fillStyle = 'rgba(40,30,30,.85)'; circ(c, x + 40, y + 50, 16, 'rgba(40,30,30,.85)'); fillRR(c, x + 26, y + 64, 28, 36, 8, 'rgba(40,30,30,.85)'); circ(c, x + 82, y + 58, 12, 'rgba(40,30,30,.85)'); fillRR(c, x + 72, y + 70, 22, 30, 6, 'rgba(40,30,30,.85)'); } } }
// okno kuchni od zewnątrz: rama, firanka, w środku mama, Kuba i Zosia ze światłem telefonu
function familyWindow(c, lt, o = {}) { c.fillStyle = '#1B2236'; c.fillRect(0, 0, W, H); snowfall(c, lt, 60, .7); fillRR(c, 90, 330, 900, 1280, 10, '#E8E4DA'); c.save(); c.beginPath(); c.rect(130, 370, 820, 1200); c.clip(); c.fillStyle = '#2A2028'; c.fillRect(130, 370, 820, 1200); c.fillStyle = '#7A3A3A'; c.fillRect(130, 370, 110, 1200); c.fillRect(840, 370, 110, 1200); wallClock(c, 760, 480, 46, 3, 0);
  personHD(c, 380, 1880, .95, { kind: 'mama', expr: o.expr || 'fear', t: lt, look: 1, arms: 'phone' }); personHD(c, 640, 1900, .8, { kind: 'kuba', home: true, expr: o.expr || 'fear', t: lt, look: -1 }); personHD(c, 820, 1940, .65, { kind: 'zosia', expr: 'neutral', t: lt, item: 'teddy', look: -1 });
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(560, 1000, 10, 560, 1000, 520); g.addColorStop(0, 'rgba(200,220,255,.35)'); g.addColorStop(1, 'rgba(200,220,255,0)'); c.fillStyle = g; c.fillRect(0, 300, W, 1400); c.restore(); c.fillStyle = 'rgba(160,190,230,.08)'; c.fillRect(130, 370, 820, 1200); c.restore(); fillRR(c, 525, 330, 30, 1280, 4, '#E8E4DA'); fillRR(c, 90, 960, 900, 26, 4, '#E8E4DA'); fillRR(c, 60, 1600, 960, 40, 6, '#C9C2A8'); for (let k = 0; k < 10; k++) circ(c, 120 + k * 90, 1596, 10, 'rgba(255,255,255,.9)'); }

// ===================== POSTACIE W STYLU „TOON” (czysty wektor, jak we wzorze; własne projekty) =====================
// Głowa = zaokrąglony kwadrat bez szyi, oczy = białe kółka z czarną źrenicą, cienkie brwi, mała kropka nosa, rumieńce.
const TOON = {
  kuba:    { skin: '#F1C9A5', hair: '#7A4A2A', top: '#3E6FB0', top2: '#2E5A94', pants: '#3E6FB0', shoe: '#E8DCC8', print: 'stripes' },
  kubaOut: { skin: '#F1C9A5', hair: '#7A4A2A', top: '#5E7A3A', top2: '#4E6830', pants: '#2F3A52', shoe: '#14161B', print: 'zip' },
  mama:    { skin: '#F2C7A8', hair: '#8A3A22', top: '#D98CA8', top2: '#C47292', pants: '#D98CA8', shoe: '#E8DCC8', print: 'robe' },
  zosia:   { skin: '#F6D0B4', hair: '#8A5A30', top: '#B79CE0', top2: '#A288D0', pants: '#B79CE0', shoe: '#E8DCC8', print: 'stars' },
  zly:     { skin: '#D9C2A8', hair: null, top: '#3A4234', top2: '#2E3529', pants: '#22252B', shoe: '#14161B', print: 'zip' },
  policjant: { skin: '#E6B890', hair: '#3A2A1E', top: '#22325A', top2: '#1A2848', pants: '#1A2848', shoe: '#0E0F12', print: 'police' },
  strazak: { skin: '#E6B890', hair: '#3A2A1E', top: '#1E2A40', top2: '#16203A', pants: '#1E2A40', shoe: '#0E0F12', print: 'fire' },
  babcia:  { skin: '#F2CDB6', hair: '#D4D4D4', top: '#8A3A4A', top2: '#74303E', pants: '#5A4A5A', shoe: '#3A2A2A', print: 'cardigan' },
  sasiad:  { skin: '#E0AE88', hair: '#2A1E18', top: '#4A6A8A', top2: '#3A5A7A', pants: '#2A2D36', shoe: '#14161B', print: 'zip' },
};
function toonPal(o) { const k = o.kind === 'kuba' ? (o.home === false ? 'kubaOut' : 'kuba') : o.kind === 'kierowca' ? 'zly' : o.kind; const P0 = TOON[k] || TOON.sasiad; return Object.assign({}, P0, o.skin ? { skin: o.skin } : {}, o.cloth ? { top: o.cloth, top2: shade(o.cloth, -.12) } : {}, o.hair ? { hair: o.hair } : {}); }
// głowa w układzie: środek (0,0), szer. 300, wys. 290; dla „zly” dłuższa i z detalami
function toonHead(c, o, P) { const kd = o.kind === 'kierowca' ? 'zly' : o.kind, ex = o.expr || 'neutral', t = o.t || 0, villain = kd === 'zly';
  const hw = villain ? 150 : 150, hh = villain ? 175 : 145, r = villain ? 120 : 110;
  // włosy z tyłu
  if (kd === 'mama') { c.fillStyle = P.hair; fillRR(c, -hw - 14, -hh - 10, hw * 2 + 28, hh * 1.6, 90, P.hair); c.save(); c.translate(hw - 10, 40); c.rotate(.25 + Math.sin(t * 1.5) * .03); fillRR(c, -26, 0, 62, 260, 30, shade(P.hair, -.08)); c.restore(); }
  if (kd === 'zosia') { for (const sx of [-1, 1]) { c.save(); c.translate(sx * (hw + 10), 10); c.rotate(sx * .25); fillRR(c, -34, -20, 68, 150, 34, P.hair); c.restore(); } }
  if (kd === 'babcia' && o.scarf === false) { circ(c, 0, -hh - 30, 58, P.hair); }
  // uszy
  for (const sx of [-1, 1]) { ell(c, sx * (hw - 4), 6, 22, 30, shade(P.skin, -.06)); }
  // twarz (squircle) + cień z prawej
  fillRR(c, -hw, -hh, hw * 2, hh * 2, r, P.skin); c.save(); rr(c, -hw, -hh, hw * 2, hh * 2, r); c.clip(); c.fillStyle = 'rgba(120,60,40,.10)'; c.beginPath(); c.ellipse(hw + 20, 20, 80, hh * 1.3, 0, 0, 7); c.fill(); c.restore();
  // detale złoczyńcy: oczodoły, zmarszczki, zarost, policzki zapadnięte
  if (villain) { for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 62, -6, 10, sx * 62, -6, 70); g.addColorStop(0, 'rgba(70,25,35,.55)'); g.addColorStop(1, 'rgba(70,25,35,0)'); c.fillStyle = g; c.fillRect(sx * 62 - 80, -86, 160, 160); }
    c.strokeStyle = 'rgba(110,70,55,.45)'; c.lineWidth = 3; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-90, -110 - k * 13); c.quadraticCurveTo(0, -120 - k * 13, 90, -110 - k * 13); c.stroke(); } for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 30, 50); c.quadraticCurveTo(sx * 70, 110, sx * 60, 150); c.stroke(); for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(sx * 112, -20 + k * 12); c.lineTo(sx * 132, -26 + k * 12); c.stroke(); } }
    for (let k = 0; k < 140; k++) { const a = Math.PI * (.1 + .8 * hash(k)), rr2 = 90 + hash(k + 9) * 70; circ(c, Math.cos(a) * rr2, 40 + Math.sin(a) * rr2 * .9, 2.2, 'rgba(70,55,45,.5)'); }
    c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.ellipse(-50, -130, 60, 22, -.3, 0, 7); c.fill(); }
  // rumieńce
  if (!villain && !o.noBlush) { circ(c, -92, 52, 26, 'rgba(240,120,120,.32)'); circ(c, 92, 52, 26, 'rgba(240,120,120,.32)'); }
  // oczy
  const lx = (o.look || 0) * 8, ly = (o.lookY || 0) * 6; const blink = !o.noBlink && (t % 4.2) > 4.05;
  const ew = ex === 'shock' || ex === 'fear' ? 30 : 25, eh = blink ? 3 : (ex === 'shock' ? 32 : ex === 'fear' ? 29 : 25);
  for (const sx of [-1, 1]) { const ex0 = sx * 60, ey0 = villain ? -4 : 2; c.save(); c.beginPath(); c.ellipse(ex0, ey0, ew, eh, 0, 0, 7); c.fillStyle = '#FFFFFF'; c.fill(); c.clip();
    if (villain || o.blood) { c.strokeStyle = 'rgba(200,40,50,.6)'; c.lineWidth = 2.5; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(ex0 + sx * 30, ey0 + (k - 3) * 8); c.quadraticCurveTo(ex0 + sx * 16, ey0 + (k - 3) * 4, ex0 + sx * 6, ey0 + (k - 3) * 2); c.stroke(); } if (villain) circ(c, ex0 + lx, ey0 + ly, 11, '#8AA0B0'); }
    circ(c, ex0 + lx, ey0 + ly, villain ? 5 : (ex === 'shock' ? 8 : 10), '#14161B'); circ(c, ex0 + lx - 3, ey0 + ly - 4, 3, '#FFFFFF');
    if (ex === 'tired' || ex === 'cold' || (villain && ex !== 'shock')) { c.fillStyle = P.skin; c.fillRect(ex0 - 40, ey0 - 40, 80, 40 - eh * (ex === 'cold' ? .2 : .35)); }
    c.restore(); if (villain) { c.strokeStyle = 'rgba(190,50,60,.85)'; c.lineWidth = 5; c.beginPath(); c.ellipse(ex0, ey0, ew + 1, eh + 1, 0, 0, 7); c.stroke(); }
    if (['mama', 'zosia', 'babcia'].includes(kd) && !blink) { c.strokeStyle = '#2A1A14'; c.lineWidth = 4; c.lineCap = 'round'; for (let k = 0; k < 3; k++) { const a = -2.4 + k * .35; c.beginPath(); c.moveTo(ex0 + Math.cos(a) * ew * sx * -1, ey0 + Math.sin(a) * eh); c.lineTo(ex0 + Math.cos(a) * (ew + 12) * sx * -1, ey0 + Math.sin(a) * (eh + 10)); c.stroke(); } }
    if (ex === 'tired' || ex === 'cold' || villain) { c.strokeStyle = 'rgba(60,35,30,.7)'; c.lineWidth = 3; c.beginPath(); c.moveTo(ex0 - ew, ey0 - eh * (ex === 'cold' || villain ? .8 : .65) + 22 * (villain ? .5 : .6)); c.lineTo(ex0 + ew, ey0 - eh * (ex === 'cold' || villain ? .8 : .65) + 22 * (villain ? .5 : .6)); c.stroke(); } }
  // brwi
  const B = { neutral: [0, 0], tired: [.08, 4], fear: [.28, -6], shock: [.05, -16], smile: [-.06, -4], grin: [-.22, 4], cold: [-.25, 6], angry: [-.38, 6] }[ex] || [0, 0];
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 60, (villain ? -58 : -48) + B[1]); c.rotate(sx * B[0]); fillRR(c, -26, -4, 52, 8, 4, villain ? '#4A3A30' : shade(P.hair || '#5A4030', -.15)); c.restore(); }
  // nos
  ell(c, 0, villain ? 46 : 40, villain ? 12 : 8, villain ? 9 : 6, shade(P.skin, -.18));
  // usta
  const tk = o.talk ? Math.abs(Math.sin(t * 13)) : 0; c.save(); c.translate(0, villain ? 98 : 82);
  if (ex === 'grin') { c.fillStyle = '#3A1414'; c.beginPath(); c.moveTo(-80, -8); c.quadraticCurveTo(0, 56, 80, -8); c.quadraticCurveTo(0, 16, -80, -8); c.fill(); c.fillStyle = '#F2EEE0'; c.beginPath(); c.moveTo(-72, -4); c.quadraticCurveTo(0, 44, 72, -4); c.quadraticCurveTo(0, 12, -72, -4); c.fill(); c.strokeStyle = 'rgba(90,70,60,.55)'; c.lineWidth = 2; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(k * 15, 6 - Math.abs(k)); c.lineTo(k * 15, 26 - Math.abs(k) * 3); c.stroke(); } }
  else if (ex === 'shock' || (ex === 'fear' && !o.talk)) { const h = ex === 'shock' ? 22 : 14; ell(c, 0, 0, ex === 'shock' ? 16 : 12, h, '#6A1E24'); }
  else if (ex === 'smile') { c.strokeStyle = '#6A2A2A'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(-26, -4); c.quadraticCurveTo(0, 16 + tk * 6, 26, -4); c.stroke(); }
  else if (o.talk) { ell(c, 0, 0, 16, 4 + tk * 14, '#6A1E24'); }
  else if (ex === 'angry') { fillRR(c, -26, -6, 52, 14, 6, '#6A1E24'); fillRR(c, -22, -6, 44, 5, 2, '#F2EEE0'); }
  else { c.strokeStyle = '#6A2A2A'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(-18, 0); c.lineTo(18, ex === 'cold' ? 0 : 2); c.stroke(); }
  c.restore();
  if (o.tears) { for (const sx of [-1, 1]) fillRR(c, sx * 60 - 6, 28, 12, 30 + (t * 40 % 40), 6, 'rgba(150,200,255,.75)'); }
  if (o.sweat) { const sy = -60 + ((t * 50) % 90); c.fillStyle = 'rgba(170,215,255,.85)'; c.beginPath(); c.moveTo(130, sy); c.quadraticCurveTo(144, sy + 22, 130, sy + 28); c.quadraticCurveTo(116, sy + 22, 130, sy); c.fill(); }
  // włosy / nakrycia głowy (z przodu)
  if (P.hair && kd !== 'zly') { c.save(); c.globalAlpha = .0; c.restore(); }
  if (kd === 'kuba' && o.hat) { fillRR(c, -hw - 6, -112, hw * 2 + 12, 52, 24, P.hair); for (const px of [-60, 0, 60]) { c.fillStyle = P.hair; c.beginPath(); c.moveTo(px - 24, -64); c.lineTo(px + 4, -40); c.lineTo(px + 22, -64); c.fill(); } c.fillStyle = o.hat; c.beginPath(); c.ellipse(0, -hh + 20, hw + 16, 150, 0, Math.PI, 0); c.fill(); fillRR(c, -hw - 22, -hh + 4, hw * 2 + 44, 62, 28, shade(o.hat, -.15)); c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 6; for (let k = -6; k <= 6; k++) { c.beginPath(); c.moveTo(k * 24, -hh + 8); c.lineTo(k * 24, -hh + 62); c.stroke(); } circ(c, 0, -hh - 140, 46, '#F2EEE4'); }
  else if (kd === 'kuba') { c.fillStyle = P.hair; c.beginPath(); c.moveTo(-hw - 6, -20); c.quadraticCurveTo(-hw - 6, -hh - 10, 0, -hh - 16); c.quadraticCurveTo(hw + 6, -hh - 10, hw + 6, -20); c.quadraticCurveTo(hw - 10, -80, 60, -88); c.lineTo(20, -60); c.lineTo(-10, -92); c.quadraticCurveTo(-90, -80, -hw - 6, -20); c.fill(); for (const [px, h] of [[-50, 60], [0, 78], [50, 58]]) { c.beginPath(); c.moveTo(px - 30, -hh); c.lineTo(px + 6, -hh - h); c.lineTo(px + 30, -hh); c.fill(); } }
  if (kd === 'mama') { c.fillStyle = P.hair; c.beginPath(); c.moveTo(-hw - 8, 10); c.quadraticCurveTo(-hw - 10, -hh - 14, 10, -hh - 16); c.quadraticCurveTo(hw + 10, -hh - 12, hw + 8, 10); c.quadraticCurveTo(hw - 10, -70, 40, -96); c.quadraticCurveTo(-60, -60, -hw + 10, -40); c.lineTo(-hw - 8, 10); c.fill(); }
  if (kd === 'zosia') { c.fillStyle = P.hair; c.beginPath(); c.moveTo(-hw - 6, -10); c.quadraticCurveTo(-hw - 6, -hh - 12, 0, -hh - 14); c.quadraticCurveTo(hw + 6, -hh - 12, hw + 6, -10); c.quadraticCurveTo(hw - 20, -88, 0, -84); c.quadraticCurveTo(-hw + 20, -88, -hw - 6, -10); c.fill(); for (const sx of [-1, 1]) { c.save(); c.translate(sx * (hw + 6), -40); fillRR(c, -26, -14, 52, 28, 14, '#FF6B9A'); circ(c, 0, 0, 11, '#E0507A'); c.restore(); } }
  if (kd === 'babcia' && o.scarf !== false) { c.fillStyle = '#B8343A'; c.beginPath(); c.moveTo(-hw - 24, 40); c.quadraticCurveTo(-hw - 30, -hh - 40, 0, -hh - 44); c.quadraticCurveTo(hw + 30, -hh - 40, hw + 24, 40); c.quadraticCurveTo(hw - 10, -60, 0, -70); c.quadraticCurveTo(-hw + 10, -60, -hw - 24, 40); c.fill(); for (let k = 0; k < 9; k++) { const fx = -110 + (k % 5) * 55, fy = -hh - 10 + Math.floor(k / 5) * 50; for (let q = 0; q < 5; q++) circ(c, fx + Math.cos(q * 1.256) * 9, fy + Math.sin(q * 1.256) * 9, 6, '#F2D86A'); circ(c, fx, fy, 5, '#FFFFFF'); } c.save(); c.translate(0, hh + 6); c.fillStyle = '#9A2A30'; c.beginPath(); c.moveTo(-30, 0); c.lineTo(-60, 50); c.lineTo(-10, 20); c.lineTo(10, 20); c.lineTo(60, 50); c.lineTo(30, 0); c.fill(); circ(c, 0, 4, 18, '#B8343A'); c.restore(); c.strokeStyle = '#8A6A4A'; c.lineWidth = 5; for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 60, 2, 38, 0, 7); c.stroke(); } c.beginPath(); c.moveTo(-22, -2); c.lineTo(22, -2); c.stroke(); }
  if (kd === 'babcia' && o.scarf === false) { c.fillStyle = P.hair; c.beginPath(); c.moveTo(-hw - 6, 0); c.quadraticCurveTo(-hw - 6, -hh - 10, 0, -hh - 12); c.quadraticCurveTo(hw + 6, -hh - 10, hw + 6, 0); c.quadraticCurveTo(hw - 20, -80, 0, -80); c.quadraticCurveTo(-hw + 20, -80, -hw - 6, 0); c.fill(); c.strokeStyle = '#8A6A4A'; c.lineWidth = 5; for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 60, 2, 38, 0, 7); c.stroke(); } c.beginPath(); c.moveTo(-22, -2); c.lineTo(22, -2); c.stroke(); }
  if (kd === 'sasiad') { c.fillStyle = P.hair; c.beginPath(); c.moveTo(-hw - 4, -30); c.quadraticCurveTo(-hw - 4, -hh - 10, 0, -hh - 12); c.quadraticCurveTo(hw + 4, -hh - 10, hw + 4, -30); c.quadraticCurveTo(hw - 20, -90, 0, -92); c.quadraticCurveTo(-hw + 20, -90, -hw - 4, -30); c.fill(); if (o.cap) { fillRR(c, -hw - 10, -hh - 30, hw * 2 + 20, 90, 40, o.cap); } }
  if (['kuba', 'mama', 'zosia', 'sasiad', 'babcia'].includes(kd)) { c.strokeStyle = 'rgba(255,255,255,.22)'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.arc(-30, -hh + 70, 90, Math.PI * 1.15, Math.PI * 1.45); c.stroke(); }
  if (kd === 'policjant') { fillRR(c, -hw - 14, -hh - 40, hw * 2 + 28, 70, 20, '#1A2848'); fillRR(c, -hw - 30, -hh + 20, hw * 2 + 60, 26, 13, '#0E1630'); circ(c, 0, -hh - 6, 20, '#F5C542'); }
  if (o.shades) { c.fillStyle = '#0A0A0E'; for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 60, 0, 44, 32, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(sx * 60 - 16, -12, 12, 6, -.4, 0, 7); c.fill(); c.fillStyle = '#0A0A0E'; } c.strokeStyle = '#0A0A0E'; c.lineWidth = 6; c.beginPath(); c.moveTo(-16, -4); c.lineTo(16, -4); c.stroke(); }
  if (o.fedora) { const fc = o.fedora === true ? '#14141A' : o.fedora; c.fillStyle = fc; c.beginPath(); c.ellipse(0, -hh + 30, hw + 90, 44, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-hw + 10, -hh + 30); c.quadraticCurveTo(-hw + 20, -hh - 150, 0, -hh - 130); c.quadraticCurveTo(hw - 20, -hh - 150, hw - 10, -hh + 30); c.fill(); fillRR(c, -hw + 4, -hh - 6, (hw - 4) * 2, 30, 4, '#3A1A1A'); c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.moveTo(-30, -hh - 120); c.quadraticCurveTo(0, -hh - 90, 30, -hh - 120); c.lineTo(20, -hh - 60); c.lineTo(-20, -hh - 60); c.fill(); }
  if (o.stache) { c.fillStyle = o.stache; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(0, 58); c.quadraticCurveTo(sx * 60, 48, sx * 96, 92); c.quadraticCurveTo(sx * 60, 76, 0, 78); c.fill(); } }
  if (o.helmet) { const hc = o.helmet === true ? '#F2F2EE' : o.helmet; c.fillStyle = hc; c.beginPath(); c.ellipse(0, -hh + 34, hw + 22, 150, 0, Math.PI, 0); c.fill(); fillRR(c, -hw - 44, -hh + 22, hw * 2 + 88, 30, 15, shade(hc, -.12)); fillRR(c, -14, -hh - 112, 28, 130, 10, shade(hc, -.08)); fillRR(c, -44, -hh - 50, 88, 62, 14, '#2A2D36'); const on = o.lampOn !== false; circ(c, 0, -hh - 19, 22, on ? '#FFF6D0' : '#4A4A44'); if (on) { c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(12px)'; circ(c, 0, -hh - 19, 46, `rgba(255,240,190,${o.lampA ?? .7})`); c.restore(); } }
  if (kd === 'strazak') { c.fillStyle = '#F5C542'; c.beginPath(); c.ellipse(0, -hh + 20, hw + 30, 120, 0, Math.PI, 0); c.fill(); fillRR(c, -hw - 40, -hh + 10, hw * 2 + 80, 30, 15, '#D9A82A'); fillRR(c, -60, -hh - 60, 120, 36, 8, '#C21B2A'); txt(c, 'PSP', 0, -hh - 42, 26, '#FFFFFF', 900); if (o.mask) { fillRR(c, -90, 30, 180, 120, 50, '#2A2D36'); circ(c, 0, 96, 30, '#4A4F58'); } }
}
// cała postać: y = stopy, s = skala (s=1 ≈ 1000 px)
function toon(c, x, y, s, o = {}) { const P = toonPal(o), kd = o.kind === 'kierowca' ? 'zly' : o.kind, t = o.t || 0; c.save(); c.translate(x, y); c.scale(s, s); const small = kd === 'zosia' ? .78 : 1; c.scale(small, small);
  const wk = o.walk != null ? Math.sin(o.walk) : 0, bob = o.walk != null ? Math.abs(Math.cos(o.walk)) * 10 : Math.sin(t * 2.2) * 3;
  ell(c, 0, 0, 160, 20, 'rgba(0,0,0,.3)');
  // nogi (krótkie) i buty
  for (const [sx, ph] of [[-1, wk], [1, -wk]]) { c.save(); c.translate(sx * 52, -250); c.rotate(ph * .3); fillRR(c, -42, 0, 84, 230, 36, P.pants); if (P.print === 'stripes') { c.fillStyle = 'rgba(255,255,255,.22)'; for (let k = 0; k < 4; k++) c.fillRect(-42, 30 + k * 52, 84, 16); } fillRR(c, -50, 210, 112, 52, 26, P.shoe); c.restore(); }
  c.translate(0, -bob);
  // tułów: miękka bryła, szersza u dołu
  const ty = -640, bw = kd === 'mama' || kd === 'zosia' || kd === 'babcia' ? 210 : 175; const g = c.createLinearGradient(-200, 0, 200, 0); g.addColorStop(0, shade(P.top, .06)); g.addColorStop(.6, P.top); g.addColorStop(1, P.top2); c.fillStyle = g;
  c.beginPath(); c.moveTo(-130, ty); c.quadraticCurveTo(-178, ty + 8, -178, ty + 90); c.lineTo(-bw, -230); c.quadraticCurveTo(0, -205, bw, -230); c.lineTo(178, ty + 90); c.quadraticCurveTo(178, ty + 8, 130, ty); c.closePath(); c.fill();
  c.save(); c.clip();
  if (P.print === 'stripes') { c.fillStyle = 'rgba(255,255,255,.2)'; for (let k = 0; k < 7; k++) c.fillRect(-220, ty + 50 + k * 58, 440, 18); }
  if (P.print === 'stars') for (let k = 0; k < 12; k++) txt(c, '★', -150 + (k % 4) * 100, ty + 80 + Math.floor(k / 4) * 120, 38, 'rgba(255,245,200,.8)', 900);
  if (P.print === 'robe') { c.fillStyle = P.top2; c.beginPath(); c.moveTo(-70, ty); c.lineTo(30, ty + 300); c.lineTo(70, ty + 300); c.lineTo(-20, ty); c.fill(); fillRR(c, -200, ty + 250, 400, 36, 10, P.top2); }
  if (P.print === 'zip') { c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, ty + 30); c.lineTo(0, -210); c.stroke(); fillRR(c, -150, ty + 230, 100, 70, 10, P.top2); fillRR(c, 50, ty + 230, 100, 70, 10, P.top2); }
  if (P.print === 'police') { fillRR(c, -200, ty + 210, 400, 64, 0, '#D8E84A'); fillRR(c, -200, ty + 230, 400, 8, 0, '#C9CDD2'); fillRR(c, 30, ty + 90, 110, 46, 6, '#F2EEE4'); txt(c, 'POLICJA', 85, ty + 113, 18, '#1A2848', 900); }
  if (P.print === 'fire') { for (const yy of [ty + 200, ty + 300]) { fillRR(c, -200, yy, 400, 26, 0, '#D8E84A'); fillRR(c, -200, yy + 10, 400, 6, 0, '#C9CDD2'); } }
  if (P.print === 'cardigan') { for (let k = 0; k < 5; k++) circ(c, -16, ty + 70 + k * 70, 9, '#E8D8B0'); c.strokeStyle = 'rgba(255,255,255,.14)'; c.lineWidth = 5; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-200 + k * 48, ty); c.lineTo(-200 + k * 48, -200); c.stroke(); } }
  if (o.vest) { fillRR(c, -180, ty + 20, 360, 380, 16, '#F2C200'); fillRR(c, -180, ty + 220, 360, 26, 0, '#C9CDD2'); fillRR(c, -120, ty + 80, 240, 64, 8, '#F2EEE4'); txt(c, o.vest, 0, ty + 112, 24, '#14161B', 900); }
  c.restore();
  c.save(); c.globalAlpha = .18; ell(c, 0, ty + 14, 150, 40, '#000'); c.restore(); c.strokeStyle = 'rgba(0,0,0,.12)'; c.lineWidth = 6; c.lineCap = 'round'; for (const [a1, b1, a2, b2] of [[-120, ty + 300, -80, -260], [110, ty + 330, 70, -250], [-40, ty + 380, -30, -240]]) { c.beginPath(); c.moveTo(a1, b1); c.quadraticCurveTo((a1 + a2) / 2 + 20, (b1 + b2) / 2, a2, b2); c.stroke(); }
  fillRR(c, -bw + 6, -262, bw * 2 - 12, 34, 14, P.top2);
  if (kd === 'babcia') { c.fillStyle = '#E8DCC8'; c.beginPath(); c.moveTo(-120, ty + 180); c.lineTo(120, ty + 180); c.lineTo(160, -240); c.lineTo(-160, -240); c.fill(); c.fillStyle = '#C9405A'; for (let k = 0; k < 4; k++) fillRR(c, -150, ty + 240 + k * 70, 300, 10, 4, '#C9405A'); }
  // kołnierz
  if (kd === 'kuba' || kd === 'zosia') { c.fillStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.moveTo(-70, ty + 2); c.lineTo(0, ty + 70); c.lineTo(70, ty + 2); c.lineTo(40, ty + 2); c.lineTo(0, ty + 44); c.lineTo(-40, ty + 2); c.fill(); }
  if (kd === 'zly' || kd === 'sasiad') { c.fillStyle = P.top2; c.beginPath(); c.moveTo(-110, ty - 6); c.lineTo(-20, ty + 80); c.lineTo(-60, ty + 100); c.lineTo(-140, ty + 20); c.fill(); c.beginPath(); c.moveTo(110, ty - 6); c.lineTo(20, ty + 80); c.lineTo(60, ty + 100); c.lineTo(140, ty + 20); c.fill(); }
  // ręce: rękaw + mitenkowa dłoń z kciukiem
  const hand = (hx, hy) => { circ(c, hx, hy, 34, P.skin); ell(c, hx + 22, hy - 14, 12, 16, P.skin); c.strokeStyle = shade(P.skin, -.18); c.lineWidth = 3; for (let k = -1; k <= 1; k++) { c.beginPath(); c.moveTo(hx + k * 12, hy + 14); c.lineTo(hx + k * 12, hy + 30); c.stroke(); } };
  const sleeve = (x0, y0, x1, y1) => { c.strokeStyle = shade(P.top, -.04); c.lineWidth = 74; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2 + (x0 < 0 ? -30 : 30), (y0 + y1) / 2, x1, y1); c.stroke(); if (P.print === 'stripes') { c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = 74; c.setLineDash([16, 40]); c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2 + (x0 < 0 ? -30 : 30), (y0 + y1) / 2, x1, y1); c.stroke(); c.setLineDash([]); } };
  const A = o.arms || (o.item ? 'hold' : 'down'), sw = o.walk != null ? Math.sin(o.walk) * 60 : 0;
  const L = A === 'up' ? [-230, ty - 160] : A === 'hold' || A === 'phone' ? [-60, ty + 230] : [-200 - sw * .3, -300 + sw], R = A === 'up' ? [230, ty - 160] : A === 'reach' || A === 'point' ? [330, ty + 120] : A === 'hold' ? [60, ty + 230] : A === 'phone' ? [120, ty + 40] : [200 + sw * .3, -300 - sw];
  sleeve(-150, ty + 70, L[0], L[1] - 30); sleeve(150, ty + 70, R[0], R[1] - 30);
  if (o.item === 'teddy') { c.save(); c.translate(0, ty + 230); circ(c, 0, 0, 74, '#B0773A'); circ(c, 0, -92, 58, '#B0773A'); circ(c, -44, -136, 22, '#B0773A'); circ(c, 44, -136, 22, '#B0773A'); circ(c, -20, -98, 7, '#14161B'); circ(c, 20, -98, 7, '#14161B'); ell(c, 0, -78, 18, 12, '#E8C79A'); c.restore(); }
  if (o.item === 'mug') { fillRR(c, -50, ty + 160, 100, 110, 16, '#F2EEE4'); }
  if (A === 'phone' || o.item === 'phone') { c.save(); c.translate(R[0] - 10, R[1] - 80); fillRR(c, -30, -56, 60, 112, 10, '#14161B'); fillRR(c, -24, -50, 48, 100, 6, '#5FD0FF'); c.restore(); }
  if (o.item === 'flash') { c.save(); c.translate(R[0], R[1] - 40); fillRR(c, -18, -50, 36, 100, 10, '#14161B'); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(0, -50, 5, 0, -500, 500); lg.addColorStop(0, 'rgba(255,250,220,.55)'); lg.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(-12, -50); c.lineTo(-280, -900); c.lineTo(280, -900); c.lineTo(12, -50); c.fill(); c.restore(); }
  hand(L[0], L[1]); hand(R[0], R[1]);
  // głowa osadzona na ramionach (bez szyi)
  c.save(); c.translate(0, ty - 140); toonHead(c, Object.assign({ kind: kd }, o), P); c.restore();
  c.restore(); }
// zbliżenie (głowa + ramiona), jak we wzorze
function toonClose(c, lt, kind, expr, o = {}) { const bg = o.bg || '#1A1E2A'; c.fillStyle = bg; c.fillRect(0, 0, W, H); if (o.scene) o.scene(c, lt); toon(c, 540, (o.y || 880) + 780 * (o.s || 2.0), o.s || 2.0, Object.assign({ kind, expr, t: lt }, o)); if (o.night !== false) night(c, o.n ?? .3, [{ x: 540, y: o.y || 880, r: 700, a: .9 }]); }
// podmiana: wszystkie postacie w odcinku rysuje „toon”
function personHD(c, x, y, s, o = {}) { toon(c, x, y, s, o); }
function villainFace(c, lt, s = 1.5, ex = 'cold') { c.fillStyle = '#0E120E'; c.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 70) { c.fillStyle = 'rgba(60,80,60,.18)'; c.fillRect(x, 0, 30, H); } toon(c, 540, 860 + 780 * s * 1.45, s * 1.45, { kind: 'kierowca', expr: ex, t: lt, look: 0, noBlink: true }); NIGHT(c, .3, 540, 860, 760); }

function TFACE(kd, ex, o = {}) { return (c, lt) => toonClose(c, lt, kd === 'kierowca' ? 'kierowca' : kd, ex, o); }

// ===================== POLSKIE LEGENDY GROZY · STRZYGA =====================
TOON.babcia = Object.assign({}, TOON.babcia, { top: '#6A4A7A', top2: '#5A3A6A', pants: '#3A2A3A' });
TOON.kubaZima = { skin: '#F1C9A5', hair: '#7A4A2A', top: '#B03A2E', top2: '#8E2E24', pants: '#2F3A52', shoe: '#3A2A1E', print: 'zip' };
// chata babci: bale, piec kaflowy, okno z firanką i szronem, obrazek, świeca, zegar z kukułką, łóżko z narzutą
function chata(c, lt, o = {}) { c.fillStyle = '#6A4A30'; c.fillRect(0, 0, W, 1480); for (let r = 0; r < 14; r++) { fillRR(c, -20, r * 108, W + 40, 100, 50, r % 2 ? '#7A5638' : '#734F33'); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, r * 108 + 96, W, 6); }
  // piec kaflowy
  fillRR(c, 700, 380, 340, 1100, 10, '#2E6A5A'); for (let r = 0; r < 9; r++) for (let q = 0; q < 3; q++) { fillRR(c, 712 + q * 110, 392 + r * 118, 102, 110, 8, (r + q) % 2 ? '#3A7A68' : '#347262'); c.strokeStyle = 'rgba(255,255,255,.15)'; c.lineWidth = 3; c.beginPath(); c.arc(763 + q * 110, 447 + r * 118, 26, 0, 7); c.stroke(); }
  fillRR(c, 760, 1180, 220, 140, 10, '#1A1A1A'); if (o.fire !== false) { const f = .7 + .3 * Math.sin(lt * 9); fillRR(c, 775, 1200, 190, 110, 8, `rgba(255,${120 + 60 * f | 0},40,.9)`); for (let k = 0; k < 10; k++) { const ph = (lt * .8 + hash(k + 300)) % 1; circ(c, 800 + hash(k + 310) * 140 + Math.sin(ph * 9 + k) * 10, 1290 - ph * 120, 4 * (1 - ph), `rgba(255,${180 + 60 * hash(k) | 0},80,${1 - ph})`); } motes(c, lt, 870, 1100, 300, 14, '255,190,120', .4); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(870, 1260, 10, 870, 1260, 700); g.addColorStop(0, `rgba(255,150,60,${.35 * f})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(0, 400, W, 1500); c.restore(); }
  // okno z firanką i szronem
  if (o.window !== false) { fillRR(c, 120, 300, 420, 520, 8, '#E8DCC8'); c.fillStyle = o.dawn ? '#8AA6C8' : '#0B1226'; c.fillRect(144, 324, 372, 472); for (let k = 0; k < 30; k++) circ(c, 144 + hash(k) * 372, 324 + ((hash(k + 5) * 472 + lt * 50) % 472), 3, 'rgba(255,255,255,.8)'); c.fillStyle = 'rgba(230,240,255,.35)'; for (let k = 0; k < 18; k++) { const x = 144 + hash(k + 40) * 372, y = 770 - hash(k + 3) * 120; c.beginPath(); c.arc(x, y, 30 + hash(k) * 40, Math.PI, 0); c.fill(); } fillRR(c, 322, 324, 16, 472, 2, '#E8DCC8'); fillRR(c, 144, 552, 372, 14, 2, '#E8DCC8');
    c.fillStyle = 'rgba(250,245,235,.85)'; c.beginPath(); c.moveTo(120, 290); c.quadraticCurveTo(200, 520, 150, 830); c.lineTo(110, 830); c.lineTo(110, 290); c.fill(); c.beginPath(); c.moveTo(540, 290); c.quadraticCurveTo(460, 520, 510, 830); c.lineTo(550, 830); c.lineTo(550, 290); c.fill(); fillRR(c, 90, 270, 480, 30, 8, '#5A3A20'); fillRR(c, 100, 820, 460, 40, 6, '#5A3A20'); }
  // obrazek, zegar z kukułką
  fillRR(c, 600, 120, 120, 150, 6, '#C9A15A'); fillRR(c, 612, 132, 96, 126, 4, '#3A5A8A'); circ(c, 660, 180, 26, '#F5D58A');
  if (o.clock !== false) { fillRR(c, 250, 60, 160, 180, 10, '#4A3020'); c.fillStyle = '#4A3020'; c.beginPath(); c.moveTo(230, 70); c.lineTo(330, 0); c.lineTo(430, 70); c.fill(); circ(c, 330, 150, 52, '#F2EEE4'); const hh = o.hh ?? 11, mm = o.mm ?? 50; c.strokeStyle = '#14161B'; c.lineWidth = 5; c.beginPath(); c.moveTo(330, 150); c.lineTo(330 + Math.sin((hh % 12 + mm / 60) / 12 * 6.283) * 28, 150 - Math.cos((hh % 12 + mm / 60) / 12 * 6.283) * 28); c.moveTo(330, 150); c.lineTo(330 + Math.sin(mm / 60 * 6.283) * 42, 150 - Math.cos(mm / 60 * 6.283) * 42); c.stroke(); c.strokeStyle = '#C9A15A'; c.lineWidth = 3; c.beginPath(); c.moveTo(310, 240); c.lineTo(310, 300 + Math.sin(lt * 3) * 6); c.moveTo(350, 240); c.lineTo(350, 320 - Math.sin(lt * 3) * 6); c.stroke(); }
  // podłoga, chodnik
  c.fillStyle = '#5A3E28'; c.fillRect(0, 1480, W, 440); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(k * 130, 1480, 4, 440); } for (let k = 0; k < 6; k++) { c.fillStyle = ['#7A2A2A', '#2A4A6A', '#C8A040', '#2A5A3A', '#7A2A2A', '#5A2A5A'][k]; c.beginPath(); c.ellipse(540, 1760, 440 - k * 60, 120 - k * 16, 0, 0, 7); c.fill(); }
  if (o.candle) { fillRR(c, 80, 1100, 260, 30, 6, '#6A4A2A'); fillRR(c, 190, 1010, 30, 90, 6, '#F2EEE4'); const f = Math.sin(lt * 14) * 4; c.fillStyle = '#FFB830'; c.beginPath(); c.ellipse(205 + f * .3, 996, 10, 22, 0, 0, 7); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(205, 1000, 5, 205, 1000, 420); g.addColorStop(0, 'rgba(255,190,90,.45)'); g.addColorStop(1, 'rgba(255,190,90,0)'); c.fillStyle = g; c.fillRect(0, 500, 800, 1100); c.restore(); } }
// zimowa wieś nocą: księżyc, pagórki, chaty z oświetlonymi oknami, kościół, płot, choinki, śnieg
function wiesZima(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1300); sky.addColorStop(0, o.day ? '#7A90B0' : '#05070F'); sky.addColorStop(1, o.day ? '#C8D4E0' : '#1A2238'); c.fillStyle = sky; c.fillRect(0, 0, W, H); if (!o.day) { circ(c, 820, 260, 90, '#F2EEDA'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(820, 260, 60, 820, 260, 380); g.addColorStop(0, 'rgba(240,240,220,.25)'); g.addColorStop(1, 'rgba(240,240,220,0)'); c.fillStyle = g; c.fillRect(300, 0, 780, 700); c.restore(); }
  c.fillStyle = o.day ? '#E8EEF4' : '#C8D2E0'; c.beginPath(); c.moveTo(0, 1000); c.quadraticCurveTo(300, 860, 600, 960); c.quadraticCurveTo(860, 1040, 1080, 920); c.lineTo(1080, H); c.lineTo(0, H); c.fill();
  for (let k = 0; k < 7; k++) { const x = 40 + k * 160, y = 940 + Math.sin(k) * 30; c.fillStyle = '#1A2A22'; c.beginPath(); c.moveTo(x, y - 200); c.lineTo(x - 50, y); c.lineTo(x + 50, y); c.fill(); c.fillStyle = 'rgba(240,245,255,.8)'; c.beginPath(); c.moveTo(x, y - 200); c.lineTo(x - 20, y - 130); c.lineTo(x + 20, y - 130); c.fill(); }
  // kościół
  fillRR(c, 760, 760, 180, 240, 4, '#D8D0C0'); fillRR(c, 820, 560, 60, 220, 4, '#D8D0C0'); c.fillStyle = '#5A3A2A'; c.beginPath(); c.moveTo(810, 560); c.lineTo(850, 470); c.lineTo(890, 560); c.fill(); fillRR(c, 846, 430, 8, 50, 2, '#C9A15A'); fillRR(c, 832, 452, 36, 8, 2, '#C9A15A'); fillRR(c, 836, 620, 28, 44, 14, o.day ? '#3A4A5A' : '#F5C878');
  // chaty
  for (const [x, y, s] of [[120, 1180, 1], [430, 1240, 1.15], [700, 1300, .9]]) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -10, -160, 260, 170, 4, '#6A4A30'); for (let r = 0; r < 5; r++) { c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(-10, -160 + r * 34, 260, 4); } c.fillStyle = '#E8EEF4'; c.beginPath(); c.moveTo(-40, -150); c.lineTo(120, -280); c.lineTo(280, -150); c.fill(); c.fillStyle = '#4A3A2A'; c.beginPath(); c.moveTo(-20, -152); c.lineTo(120, -262); c.lineTo(260, -152); c.lineTo(240, -152); c.lineTo(120, -248); c.lineTo(0, -152); c.fill(); fillRR(c, 40, -110, 60, 60, 4, o.day ? '#3A4A5A' : '#F5C878'); fillRR(c, 150, -110, 60, 60, 4, o.dark ? '#0B1226' : (o.day ? '#3A4A5A' : '#F5C878')); fillRR(c, 200, -320, 30, 90, 4, '#5A3A2A'); c.restore(); }
  for (let k = 0; k < 14; k++) { fillRR(c, k * 80, 1460, 12, 90, 3, '#5A3A2A'); } fillRR(c, 0, 1480, W, 10, 3, '#5A3A2A'); fillRR(c, 0, 1520, W, 10, 3, '#5A3A2A');
  snowfall(c, lt, 120, .8); }
// cmentarz: drewniane krzyże, mgła, świeży grób, płot
function cmentarz(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1300); sky.addColorStop(0, o.day ? '#8A9AB0' : '#05070F'); sky.addColorStop(1, o.day ? '#D0D8E0' : '#1A2030'); c.fillStyle = sky; c.fillRect(0, 0, W, H); c.fillStyle = o.day ? '#E8EEF4' : '#B8C2D0'; c.fillRect(0, 1100, W, 820);
  for (let k = 0; k < 9; k++) { const x = 80 + (k % 5) * 220 + (k > 4 ? 110 : 0), y = 1180 + (k > 4 ? 200 : 0), s = k > 4 ? 1.2 : .85; c.save(); c.translate(x, y); c.scale(s, s); c.rotate((hash(k) - .5) * .12); fillRR(c, -10, -200, 20, 220, 3, '#4A3420'); fillRR(c, -60, -160, 120, 18, 3, '#4A3420'); fillRR(c, -50, 10, 100, 30, 14, 'rgba(255,255,255,.85)'); c.restore(); }
  // świeży grób Jadwigi
  c.save(); c.translate(540, 1650); fillRR(c, -230, -50, 460, 120, 50, o.dug ? '#2A1E16' : '#3A2A1E'); if (o.dug) { c.fillStyle = '#05060A'; c.beginPath(); c.ellipse(0, 0, 140, 40, 0, 0, 7); c.fill(); } fillRR(c, -14, -360, 28, 320, 4, '#5A3A20'); fillRR(c, -90, -300, 180, 24, 4, '#5A3A20'); fillRR(c, -100, -250, 200, 70, 6, '#E8E0D0'); txt(c, '† JADWIGA', 0, -215, 28, '#3A2A1E', 900); c.restore();
  for (let k = 0; k < 6; k++) { const x = (lt * 30 * (k % 2 ? 1 : -1) + k * 220) % (W + 400) - 200; const g = c.createRadialGradient(x, 1300 + k * 60, 20, x, 1300 + k * 60, 300); g.addColorStop(0, 'rgba(220,230,240,.25)'); g.addColorStop(1, 'rgba(220,230,240,0)'); c.fillStyle = g; c.fillRect(x - 300, 1000, 600, 600); } snowfall(c, lt, 80, .7); }
// STRZYGA (toon): blada, siwozielona skóra, długie czarne splątane włosy, okrągłe żółte sowie oczy, dwa rzędy zębów, biała koszula śmiertelna
function strzygaHead(c, lt, o = {}) { const t = lt; c.fillStyle = '#14161B'; c.beginPath(); c.moveTo(-200, -60); c.quadraticCurveTo(-210, -260, 0, -250); c.quadraticCurveTo(210, -260, 200, -60); c.lineTo(210, 220); c.lineTo(-210, 220); c.fill(); for (let k = 0; k < 14; k++) { c.strokeStyle = '#14161B'; c.lineWidth = 14; c.beginPath(); const x0 = -200 + k * 30; c.moveTo(x0, 80); c.quadraticCurveTo(x0 + Math.sin(t * 2 + k) * 20, 200, x0 + (hash(k) - .5) * 60, 260 + hash(k + 3) * 60); c.stroke(); }
  fillRR(c, -140, -170, 280, 330, 120, '#B8C4B0'); c.save(); rr(c, -140, -170, 280, 330, 120); c.clip(); c.fillStyle = 'rgba(60,80,60,.2)'; c.beginPath(); c.ellipse(140, 0, 80, 200, 0, 0, 7); c.fill(); c.restore();
  c.fillStyle = '#14161B'; c.beginPath(); c.moveTo(-150, -40); c.quadraticCurveTo(-150, -200, 0, -200); c.quadraticCurveTo(150, -200, 150, -40); c.quadraticCurveTo(70, -150, 0, -120); c.quadraticCurveTo(-70, -150, -150, -40); c.fill();
  for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 55, -10, 10, sx * 55, -10, 70); g.addColorStop(0, 'rgba(40,20,20,.7)'); g.addColorStop(1, 'rgba(40,20,20,0)'); c.fillStyle = g; c.fillRect(sx * 55 - 80, -90, 160, 160); circ(c, sx * 55, -10, 40, '#F5C518'); c.save(); c.shadowColor = '#F5C518'; c.shadowBlur = o.glow ? 40 : 15; circ(c, sx * 55, -10, 38, '#F7D23A'); c.restore(); circ(c, sx * 55 + (o.look || 0) * 6, -10, 14, '#05060A'); circ(c, sx * 55 - 6, -18, 5, '#FFFFFF'); }
  ell(c, 0, 50, 10, 8, '#7A8A70'); c.strokeStyle = 'rgba(60,70,55,.45)'; c.lineWidth = 3; for (const [a, b2, c2, d] of [[-120, -60, -90, -20], [100, 60, 130, 110], [-60, -150, -40, -110], [70, -120, 90, -80]]) { c.beginPath(); c.moveTo(a, b2); c.lineTo((a + c2) / 2 + 8, (b2 + d) / 2); c.lineTo(c2, d); c.stroke(); }
  // dwa rzędy zębów
  c.save(); c.translate(0, 110); const op = o.open ?? .6; c.fillStyle = '#2A0A0A'; c.beginPath(); c.ellipse(0, 0, 80, 18 + op * 40, 0, 0, 7); c.fill(); for (let row = 0; row < 2; row++) for (let k = -5; k <= 5; k++) { c.fillStyle = row ? '#D8D0B8' : '#F2EEE0'; c.beginPath(); const yy = -12 - op * 30 + row * 16; c.moveTo(k * 14 - 7, yy); c.lineTo(k * 14 + 7, yy); c.lineTo(k * 14, yy + 22 - row * 4); c.fill(); c.beginPath(); const y2 = 10 + op * 30 - row * 16; c.moveTo(k * 14 - 7, y2); c.lineTo(k * 14 + 7, y2); c.lineTo(k * 14, y2 - 20 + row * 4); c.fill(); } c.restore(); }
function strzyga(c, x, y, s, o = {}) { const t = o.t || 0; c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 160, 20, 'rgba(0,0,0,.3)'); c.fillStyle = '#E8E4DA'; c.beginPath(); c.moveTo(-160, -640); c.lineTo(160, -640); c.lineTo(230, -10); for (let k = 0; k < 10; k++) c.lineTo(230 - k * 46, -10 - (k % 2) * 40); c.lineTo(-230, -10); c.closePath(); c.fill(); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < 5; k++) c.fillRect(-130 + k * 60, -620, 8, 580); c.fillStyle = 'rgba(90,70,50,.25)'; for (let k = 0; k < 12; k++) circ(c, (hash(k) - .5) * 360, -200 + hash(k + 3) * 180, 16 + hash(k) * 20, 'rgba(90,70,50,.22)');
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 150, -600); c.rotate(sx * (o.arms === 'reach' ? -1.2 : -.15)); fillRR(c, -36, 0, 72, 380, 34, '#E8E4DA'); c.translate(0, 390); circ(c, 0, 0, 34, '#B8C4B0'); for (let k = -2; k <= 2; k++) { c.save(); c.rotate(k * .25); fillRR(c, -6, 10, 12, 90, 6, '#B8C4B0'); fillRR(c, -6, 90, 12, 34, 4, '#2A2A1E'); c.restore(); } c.restore(); }
  c.translate(0, -800); strzygaHead(c, t, o); c.restore(); }
function strzygaClose(c, lt, o = {}) { c.fillStyle = o.bg || '#05070F'; c.fillRect(0, 0, W, H); if (o.scene) o.scene(c, lt); c.save(); c.translate(540, o.y || 860); c.scale(o.s || 2.4, o.s || 2.4); strzygaHead(c, lt, o); c.restore(); NIGHT(c, o.n ?? .35, 540, o.y || 860, 720); }
// karta „TO JEST…” (własny projekt)
function kartaStwora(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 300, 60, '#C9CDD2', 900); txt(c, 'STRZYGA', 540, 420, 130, '#FFFFFF', 900); txt(c, 'upiorzyca o dwóch duszach · Polska, wierzenia ludowe', 540, 510, 30, '#E8B13A', 800);
  fillRR(c, 190, 590, 700, 760, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 190, 590, 700, 760, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 200, 600, 680, 740, 16); c.clip(); cmentarz(c, lt, {}); strzyga(c, 540, 1500, .95, { t: lt, glow: true }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1430, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1470, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); } txt(c, 'Nie otwieraj okna po zmroku.', 540, 1580, 38, '#FF6B6B', 900); c.restore(); }
// dwa serca w sylwetce
function dwaSerca(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); c.fillStyle = '#1E222C'; c.beginPath(); c.ellipse(540, 620, 170, 190, 0, 0, 7); c.fill(); fillRR(c, 330, 800, 420, 900, 160, '#1E222C'); const b = 1 + .08 * Math.abs(Math.sin(lt * 4)); for (const [x, col] of [[460, '#D7263D'], [620, '#7A2A8A']]) { c.save(); c.translate(x, 1050); c.scale(b, b); c.shadowColor = col; c.shadowBlur = 40; c.fillStyle = col; c.beginPath(); c.moveTo(0, 60); c.bezierCurveTo(-90, -10, -60, -90, 0, -40); c.bezierCurveTo(60, -90, 90, -10, 0, 60); c.fill(); c.restore(); } }
// mak i sierp
function makSierp(c, lt, o = {}) { c.fillStyle = '#2A1E14'; c.fillRect(0, 0, W, H); fillRR(c, 80, 600, 920, 900, 20, '#5A3A20'); for (let k = 0; k < 400; k++) circ(c, 200 + hash(k) * 680, 900 + hash(k + 7) * 500, 4, '#1A1A22'); if (o.sickle !== false) { c.save(); c.translate(540, 820); c.strokeStyle = '#C9CDD2'; c.lineWidth = 26; c.lineCap = 'round'; c.beginPath(); c.arc(0, 0, 220, Math.PI * 1.1, Math.PI * 1.95); c.stroke(); fillRR(c, 190, -20, 200, 50, 20, '#7A4A2A'); c.restore(); } }
// kogut o świcie
function kogut(c, lt) { wiesZima(c, lt, { day: true }); c.save(); c.translate(540, 1500); circ(c, 0, 0, 110, '#C0392B'); circ(c, 80, -130, 60, '#C0392B'); c.fillStyle = '#E8B13A'; c.beginPath(); c.moveTo(130, -130); c.lineTo(190, -110 - Math.abs(Math.sin(lt * 8)) * 20); c.lineTo(130, -110); c.fill(); for (let k = 0; k < 3; k++) circ(c, 60 + k * 26, -190, 18, '#E0202A'); circ(c, 96, -140, 8, '#14161B'); c.fillStyle = '#1A3A2A'; c.beginPath(); c.moveTo(-90, -40); c.quadraticCurveTo(-240, -200, -180, 40); c.fill(); c.restore(); }

// ===================== PROFESJONALNE WYKOŃCZENIE POSTACI (nadpisuje toon z wcześniejszych odcinków) =====================
const _toonBase = toon, _toonHeadBase = toonHead;
// głowa: cieniowanie dwoma tonami + światło na krawędzi + lekki przechył i oddech
toonHead = function (c, o, P) { const t = o.t || 0; c.save(); c.rotate((o.tilt ?? Math.sin(t * .9) * .025)); _toonHeadBase(c, o, P);
  const kd = o.kind === 'kierowca' ? 'zly' : o.kind; if (kd !== 'zly') { const hw = 150, hh = 145; c.save(); rr(c, -hw, -hh, hw * 2, hh * 2, 110); c.clip(); c.fillStyle = 'rgba(255,255,255,.07)'; c.beginPath(); c.ellipse(-hw + 10, -40, 50, hh * 1.1, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(90,40,30,.08)'; c.beginPath(); c.moveTo(hw * .3, -hh); c.quadraticCurveTo(hw * .9, 0, hw * .3, hh); c.lineTo(hw + 20, hh); c.lineTo(hw + 20, -hh); c.fill(); c.restore();
    ell(c, -10, 34, 6, 3, 'rgba(255,255,255,.35)'); }
  c.restore(); };
toon = function (c, x, y, s, o = {}) { const t = o.t || 0; const br = 1 + Math.sin(t * 2.4) * .008; c.save(); c.translate(x, y); c.scale(1, br); c.translate(-x, -y); _toonBase(c, x, y, s, o); c.restore();
  // wykończenie ubrania: szwy, zamek z ząbkami, kieszeń, podeszwy (rysowane w tej samej skali)
  const P = toonPal(o), kd = o.kind === 'kierowca' ? 'zly' : o.kind; if (o.noFinish) return; c.save(); c.translate(x, y); c.scale(s, s * br); if (kd === 'zosia') c.scale(.78, .78);
  const bob = o.walk != null ? Math.abs(Math.cos(o.walk)) * 10 : Math.sin(t * 2.2) * 3; c.translate(0, -bob); const ty = -640;
  c.strokeStyle = 'rgba(0,0,0,.16)'; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(-150, ty + 60); c.quadraticCurveTo(-172, ty + 200, -168, -260); c.moveTo(150, ty + 60); c.quadraticCurveTo(172, ty + 200, 168, -260); c.stroke(); c.setLineDash([]);
  if (P.print === 'zip' || o.jacket) { c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, ty + 30); c.lineTo(0, -232); c.stroke(); c.fillStyle = '#C9CDD2'; for (let k = 0; k < 18; k++) c.fillRect(k % 2 ? 2 : -8, ty + 40 + k * 21, 6, 8); fillRR(c, -8, ty + 30, 16, 34, 4, '#9AA2AB'); }
  if (P.print === 'knit' || o.knit) { c.strokeStyle = 'rgba(255,255,255,.14)'; c.lineWidth = 4; for (let col = 0; col < 8; col++) for (let k = 0; k < 9; k++) { const xx = -150 + col * 42, yy = ty + 50 + k * 42; c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx + 10, yy + 14); c.lineTo(xx + 20, yy); c.stroke(); } }
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 52, 0); fillRR(c, -54, -20, 116, 20, 8, shade(P.shoe, -.35)); c.restore(); }
  c.restore(); };
// ===================== BEBOK: tła, potwór, rekwizyty =====================
TOON.wujek = { skin: '#E6B08A', hair: '#4A3A2A', top: '#4A5A3A', top2: '#3A4A2E', pants: '#2A2D36', shoe: '#14161B', print: 'knit' };
// familok nocą: czerwona cegła, białe obramienia okien, komin, szyb kopalni z kołem, mgła, latarnia
function familok(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1200); sky.addColorStop(0, '#0A0C16'); sky.addColorStop(1, '#2A2A3A'); c.fillStyle = sky; c.fillRect(0, 0, W, H); circ(c, 200, 220, 70, '#E8E4D0');
  // szyb kopalni
  c.save(); c.translate(820, 300); c.strokeStyle = '#1A1A22'; c.lineWidth = 16; c.beginPath(); c.moveTo(-120, 600); c.lineTo(0, 0); c.lineTo(120, 600); c.moveTo(-90, 450); c.lineTo(90, 450); c.moveTo(-60, 300); c.lineTo(60, 300); c.moveTo(-90, 450); c.lineTo(60, 300); c.stroke(); c.save(); c.rotate(lt * .4); c.lineWidth = 8; c.beginPath(); c.arc(0, 0, 70, 0, 7); c.stroke(); for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(k * 1.047) * 70, Math.sin(k * 1.047) * 70); c.stroke(); } c.restore(); if (Math.floor(lt * 1.5) % 2) circ(c, 0, -30, 10, '#FF3B30'); c.restore();
  // hałda
  c.fillStyle = '#1E1E26'; c.beginPath(); c.moveTo(500, 900); c.quadraticCurveTo(700, 700, 1080, 820); c.lineTo(1080, 960); c.lineTo(500, 960); c.fill();
  // familok
  fillRR(c, -20, 820, 1120, 1100, 0, '#9A3A2A'); for (let r = 0; r < 40; r++) for (let q = 0; q < 16; q++) { c.fillStyle = (r + q) % 3 ? 'rgba(0,0,0,.06)' : 'rgba(255,255,255,.04)'; c.fillRect(q * 72 + (r % 2) * 36 - 20, 830 + r * 28, 70, 26); }
  c.fillStyle = '#5A2A20'; c.beginPath(); c.moveTo(-40, 830); c.lineTo(540, 640); c.lineTo(1120, 830); c.fill(); fillRR(c, 700, 620, 70, 160, 4, '#7A3020');
  for (const [x, y, lit] of [[120, 940, 0], [440, 940, 1], [760, 940, 0], [120, 1300, 1], [440, 1300, 0], [760, 1300, 1]]) { fillRR(c, x - 16, y - 16, 232, 272, 6, '#E8E0D0'); fillRR(c, x, y, 200, 240, 4, lit && !o.dark ? '#F5C878' : '#0B1226'); fillRR(c, x + 94, y, 12, 240, 2, '#E8E0D0'); fillRR(c, x, y + 110, 200, 12, 2, '#E8E0D0'); if (lit && !o.dark) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x + 100, y + 120, 10, x + 100, y + 120, 300); g.addColorStop(0, 'rgba(255,200,120,.3)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(x - 200, y - 200, 600, 640); c.restore(); } fillRR(c, x - 10, y + 250, 220, 20, 4, '#B8A890'); for (let k = 0; k < 3; k++) circ(c, x + 40 + k * 60, y + 236, 22, '#C0392B'); }
  fillRR(c, 410, 1640, 260, 280, 6, '#3A2A1E');
  for (let k = 0; k < 5; k++) { const xx = (lt * 20 + k * 260) % (W + 300) - 150; const g = c.createRadialGradient(xx, 1750, 20, xx, 1750, 320); g.addColorStop(0, 'rgba(200,200,210,.18)'); g.addColorStop(1, 'rgba(200,200,210,0)'); c.fillStyle = g; c.fillRect(xx - 320, 1430, 640, 640); } }
// śląska kuchnia: ściany z wałkowanym wzorem, kredens, piec, kafelki, obrus, zegar, okno z pelargoniami
function kuchnia(c, lt, o = {}) { c.fillStyle = '#C8B88A'; c.fillRect(0, 0, W, 1460); for (let r = 0; r < 18; r++) for (let q = 0; q < 12; q++) { c.fillStyle = 'rgba(120,90,50,.18)'; const xx = q * 96 + (r % 2) * 48, yy = r * 82; c.beginPath(); c.moveTo(xx, yy + 20); c.lineTo(xx + 14, yy); c.lineTo(xx + 28, yy + 20); c.lineTo(xx + 14, yy + 40); c.fill(); } c.fillStyle = '#7A6A4A'; c.fillRect(0, 980, W, 14);
  fillRR(c, 40, 380, 360, 1080, 10, '#6A4A30'); for (let r = 0; r < 2; r++) for (let q = 0; q < 2; q++) { fillRR(c, 64 + q * 168, 410 + r * 260, 150, 230, 6, '#A8C8D8'); c.fillStyle = 'rgba(255,255,255,.3)'; c.fillRect(70 + q * 168, 420 + r * 260, 20, 210); } for (let k = 0; k < 5; k++) circ(c, 110 + k * 60, 480 + (k % 2) * 260, 22, ['#F2EEE4', '#C0392B', '#F2EEE4', '#2E86C1', '#F2EEE4'][k]); fillRR(c, 40, 950, 360, 40, 6, '#5A3A20'); for (let q = 0; q < 2; q++) fillRR(c, 64 + q * 168, 1010, 150, 420, 6, '#7A5638');
  fillRR(c, 560, 260, 380, 440, 8, '#E8E0D0'); c.fillStyle = o.night ? '#0B1226' : '#8AB0D0'; c.fillRect(580, 280, 340, 400); fillRR(c, 744, 280, 12, 400, 2, '#E8E0D0'); for (let k = 0; k < 3; k++) { fillRR(c, 600 + k * 110, 640, 70, 60, 10, '#8A4A2A'); circ(c, 635 + k * 110, 620, 34, '#C0392B'); circ(c, 610 + k * 110, 640, 20, '#2E7A3A'); }
  fillRR(c, 460, 1100, 600, 60, 10, '#E8E0D0'); for (let k = 0; k < 10; k++) fillRR(c, 470 + k * 60, 1110, 28, 40, 4, k % 2 ? '#C0392B' : '#E8E0D0'); fillRR(c, 500, 1160, 20, 300, 6, '#6A4A30'); fillRR(c, 1000, 1160, 20, 300, 6, '#6A4A30');
  wallClock(c, 470, 160, 56, o.hh ?? 21, o.mm ?? 30);
  c.fillStyle = '#6A4A30'; c.fillRect(0, 1460, W, 460); for (let r = 0; r < 6; r++) for (let q = 0; q < 10; q++) { c.fillStyle = (r + q) % 2 ? '#7A5A3A' : '#5A3A20'; c.fillRect(q * 120 + (r % 2) * 60 - 60, 1460 + r * 80, 118, 78); }
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 200, 20, 540, 500, 900); g.addColorStop(0, 'rgba(255,220,150,.25)'); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 1500); c.restore(); fillRR(c, 480, 0, 120, 120, 40, '#E8D8A8'); }
// sypialnia: dwa łóżka, klapa na strych w suficie, drabina
function sypialnia(c, lt, o = {}) { c.fillStyle = '#3A4256'; c.fillRect(0, 0, W, 1460); for (let x = 0; x < W; x += 90) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(x, 0, 40, 1460); } c.fillStyle = '#2E3446'; c.fillRect(0, 0, W, 150);
  fillRR(c, 360, 40, 360, 120, 4, '#1A1E2A'); if (o.hatchOpen) { c.fillStyle = '#05060A'; c.fillRect(372, 50, 336, 100); c.save(); c.translate(372, 150); c.rotate(-.9); fillRR(c, 0, 0, 336, 26, 4, '#5A4A3A'); c.restore(); if (o.eyes) { c.save(); c.shadowColor = '#F2F2D0'; c.shadowBlur = 30; circ(c, 500, 100, 10, '#F2F2D0'); circ(c, 580, 100, 10, '#F2F2D0'); c.restore(); } } else { fillRR(c, 372, 50, 336, 100, 4, '#5A4A3A'); if (o.lock !== false) fillRR(c, 520, 120, 40, 50, 8, '#9AA2AB'); }
  if (o.ladder) { c.strokeStyle = '#8A6A40'; c.lineWidth = 22; c.beginPath(); c.moveTo(420, 150); c.lineTo(360, 1460); c.moveTo(660, 150); c.lineTo(720, 1460); c.stroke(); for (let k = 0; k < 9; k++) { const yy = 260 + k * 140, f = (yy - 150) / 1310; c.beginPath(); c.moveTo(420 - 60 * f, yy); c.lineTo(660 + 60 * f, yy); c.stroke(); } }
  for (const [x, emp] of [[40, false], [700, o.zosiaGone]]) { fillRR(c, x, 1160, 340, 320, 20, '#6A4A30'); fillRR(c, x + 10, 1120, 320, 120, 30, '#E8E0D0'); fillRR(c, x + 30, 1100, 120, 70, 30, '#F2EEE4'); if (emp) { fillRR(c, x + 60, 1180, 280, 140, 30, '#C9405A'); c.save(); c.translate(x + 200, 1250); c.rotate(.4); fillRR(c, -120, -40, 240, 80, 30, '#B83A50'); c.restore(); } else fillRR(c, x + 10, 1170, 320, 180, 40, '#3E6FB0'); }
  if (o.slipper) { fillRR(c, 820, 1520, 90, 40, 20, '#F2A0C0'); }
  c.fillStyle = '#4A3A2A'; c.fillRect(0, 1460, W, 460); fillRR(c, 200, 1600, 680, 220, 20, '#5A6A8A'); }
// strych: skosy dachu, belki, kurz w świetle księżyca, worki, kufer, stare meble, pajęczyny
function strych(c, lt, o = {}) { c.fillStyle = '#14120E'; c.fillRect(0, 0, W, H); c.fillStyle = '#2A2218'; c.beginPath(); c.moveTo(0, 1500); c.lineTo(540, 300); c.lineTo(1080, 1500); c.fill(); for (let k = 0; k < 8; k++) { c.strokeStyle = '#3A2E20'; c.lineWidth = 30; c.beginPath(); c.moveTo(540 - k * 72, 300 + k * 160); c.lineTo(540 + k * 72, 300 + k * 160); c.stroke(); } c.strokeStyle = '#4A3A28'; c.lineWidth = 36; c.beginPath(); c.moveTo(0, 1500); c.lineTo(540, 300); c.lineTo(1080, 1500); c.stroke();
  fillRR(c, 470, 560, 140, 120, 6, '#5A4A3A'); c.fillStyle = '#1E2A44'; c.fillRect(482, 572, 116, 96); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(540, 620, 400, 1600); g.addColorStop(0, 'rgba(180,200,255,.28)'); g.addColorStop(1, 'rgba(180,200,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(482, 620); c.lineTo(598, 620); c.lineTo(760, 1600); c.lineTo(260, 1600); c.fill(); c.restore();
  for (let k = 0; k < 40; k++) circ(c, 380 + hash(k) * 320, 700 + ((hash(k + 4) * 900 + lt * 20) % 900), 2.5, 'rgba(220,220,240,.5)');
  c.fillStyle = '#3A3226'; c.fillRect(0, 1500, W, 420); for (let k = 0; k < 10; k++) { c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, 1500 + k * 44, W, 4); }
  // worki, kufer, krzesło, pajęczyny
  for (const [x, y, s, mv] of [[150, 1600, 1, 0], [330, 1640, .8, 0], [800, 1620, 1.1, o.moving ? 1 : 0], [940, 1700, .7, 0]]) { const w = mv ? Math.sin(lt * 7) * 10 : 0; c.save(); c.translate(x + w, y); c.scale(s, s); c.fillStyle = '#8A7050'; c.beginPath(); c.moveTo(-90, 120); c.quadraticCurveTo(-110, -40, -30, -110); c.lineTo(30, -110); c.quadraticCurveTo(110, -40, 90, 120); c.closePath(); c.fill(); c.strokeStyle = '#5A4630'; c.lineWidth = 6; c.beginPath(); c.moveTo(-34, -100); c.lineTo(34, -100); c.stroke(); fillRR(c, -40, -20, 40, 40, 4, '#7A6040'); c.restore(); }
  fillRR(c, 560, 1580, 200, 130, 8, '#5A3A20'); fillRR(c, 560, 1580, 200, 30, 6, '#4A2A14'); fillRR(c, 648, 1610, 24, 30, 4, '#C9A15A');
  c.strokeStyle = 'rgba(220,220,230,.25)'; c.lineWidth = 2; for (const [cx, cy] of [[100, 1300], [980, 1300]]) for (let k = 0; k < 6; k++) { c.beginPath(); c.arc(cx, cy, 30 + k * 26, cx < 540 ? -1.2 : 1.9, cx < 540 ? 0.2 : 3.3); c.stroke(); }
  if (o.slipper) fillRR(c, 420, 1760, 90, 40, 20, '#F2A0C0'); }
// BEBOK: wysoki, przygarbiony, kudłaty cień, białe świecące oczy, długie palce, worek z łatami
function bebok(c, x, y, s, o = {}) { const t = o.t || 0; c.save(); c.translate(x, y); c.scale(s, s); const sw = Math.sin(t * 1.6) * 8;
  // worek
  if (o.sack !== false) { c.save(); c.translate(260, -60); c.rotate(.15 + Math.sin(t * 2) * .05); c.fillStyle = '#7A6040'; c.beginPath(); c.moveTo(-120, 60); c.quadraticCurveTo(-150, -200, -40, -300); c.lineTo(40, -300); c.quadraticCurveTo(150, -200, 120, 60); c.closePath(); c.fill(); fillRR(c, -60, -160, 70, 60, 6, '#5A4630'); fillRR(c, 20, -60, 60, 50, 6, '#8A7458'); c.strokeStyle = '#3A2A1A'; c.lineWidth = 8; c.beginPath(); c.moveTo(-44, -290); c.lineTo(44, -290); c.stroke(); c.restore(); }
  // futro: bryła + kosmyki
  c.fillStyle = '#1A1612'; c.beginPath(); c.moveTo(-230, 0); c.quadraticCurveTo(-260, -700, -80, -900 + sw); c.quadraticCurveTo(0, -960 + sw, 80, -900 + sw); c.quadraticCurveTo(260, -700, 230, 0); c.closePath(); c.fill();
  for (let k = 0; k < 40; k++) { const a = hash(k) * Math.PI - Math.PI, r = 200 + hash(k + 3) * 60, px = Math.cos(a) * r * .9, py = -450 + Math.sin(a) * 450; c.strokeStyle = k % 3 ? '#2A241C' : '#3A3226'; c.lineWidth = 10; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + Math.sin(t * 2 + k) * 14, py + 60, px + (hash(k + 7) - .5) * 40, py + 120); c.stroke(); }
  // ręce z długimi palcami
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 190, -620); c.rotate(sx * (o.reach ? -1.1 : -.25) + Math.sin(t * 1.4) * .05); fillRR(c, -34, 0, 68, 560, 30, '#1E1A14'); c.translate(0, 560); for (let k = -2; k <= 2; k++) { c.save(); c.rotate(k * .22); fillRR(c, -7, 0, 14, 140, 7, '#2A241C'); fillRR(c, -6, 130, 12, 26, 4, '#B8B0A0'); c.restore(); } c.restore(); }
  // oczy
  c.save(); c.shadowColor = '#F2F2D0'; c.shadowBlur = 50; for (const sx of [-1, 1]) { ell(c, sx * 70, -780 + sw, 46, 54, '#F2F2D8'); circ(c, sx * 70 + (o.look || 0) * 10, -780 + sw, 9, '#05060A'); } c.restore();
  if (o.mouth) { c.strokeStyle = '#05060A'; c.lineWidth = 8; c.beginPath(); c.moveTo(-60, -680 + sw); c.quadraticCurveTo(0, -650 + sw, 60, -680 + sw); c.stroke(); }
  c.restore(); }
function kartaBeboka(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 300, 60, '#C9CDD2', 900); txt(c, 'BEBOK', 540, 420, 140, '#FFFFFF', 900); txt(c, 'potwór z ciemnych kątów · Śląsk, wierzenia ludowe', 540, 510, 30, '#E8B13A', 800);
  fillRR(c, 190, 590, 700, 760, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 190, 590, 700, 760, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 200, 600, 680, 740, 16); c.clip(); strych(c, lt, {}); bebok(c, 500, 1420, .78, { t: lt }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1430, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2 && k < 4; fillRR(c, 300 + k * 100, 1470, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); } txt(c, 'Bądź w domu przed zmrokiem.', 540, 1580, 38, '#FF6B6B', 900); c.restore(); }

// ---------- SCENY ----------
// ===================== SKARBNIK: dekoracje kopalni =====================
const _cacheK = {}; function layer(key, w, h, fn) { if (_cacheK[key]) return _cacheK[key]; const cv = document.createElement('canvas'); cv.width = w; cv.height = h; fn(cv.getContext('2d')); return (_cacheK[key] = cv); }
// zewnątrz: ceglany budynek nadszybia i wieża wyciągowa z kołami
function kopalniaZew(c, lt, o = {}) { const g = c.createLinearGradient(0, 0, 0, 1300); g.addColorStop(0, o.dusk ? '#2A2A40' : '#8FA8C0'); g.addColorStop(1, o.dusk ? '#6A4A50' : '#D8D4C8'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  // chmury, hałda, komin z dymem
  for (let k = 0; k < 5; k++) { const cx = ((k * 260 + lt * 12) % 1400) - 150, cy = 140 + hash(k + 60) * 260; c.fillStyle = o.dusk ? 'rgba(90,70,90,.55)' : 'rgba(255,255,255,.7)'; for (let q = 0; q < 4; q++) { c.beginPath(); c.ellipse(cx + q * 60, cy + (q % 2) * 14, 80, 40, 0, 0, 7); c.fill(); } }
  c.fillStyle = o.dusk ? '#3A3036' : '#7A7470'; c.beginPath(); c.moveTo(-50, 1000); c.quadraticCurveTo(160, 640, 420, 1000); c.fill(); c.fillStyle = o.dusk ? '#2E262C' : '#6A6460'; c.beginPath(); c.moveTo(700, 1000); c.quadraticCurveTo(1000, 700, 1200, 1000); c.fill();
  fillRR(c, 880, 330, 70, 640, 6, o.dusk ? '#4A2A22' : '#7A3A2A'); for (let k = 0; k < 4; k++) fillRR(c, 874, 360 + k * 150, 82, 14, 4, '#F2F2EE'); for (let k = 0; k < 8; k++) { const ph = (lt * .15 + k / 8) % 1; c.fillStyle = `rgba(${o.dusk ? '120,110,120' : '220,220,220'},${.5 * (1 - ph)})`; c.beginPath(); c.arc(915 + ph * 260 + Math.sin(ph * 6 + k) * 20, 320 - ph * 300, 40 + ph * 90, 0, 7); c.fill(); }
  // wieża (kratownica)
  c.strokeStyle = '#3A2A24'; c.lineWidth = 16; c.beginPath(); c.moveTo(560, 1250); c.lineTo(660, 260); c.lineTo(760, 1250); c.stroke(); c.lineWidth = 7; for (let k = 0; k < 9; k++) { const y = 360 + k * 100, a = (y - 260) / 990; c.beginPath(); c.moveTo(660 - 100 * a, y); c.lineTo(660 + 100 * a, y + 100); c.moveTo(660 + 100 * a, y); c.lineTo(660 - 100 * a, y + 100); c.stroke(); }
  for (const dx of [-70, 70]) { const ang = lt * 2 * (dx < 0 ? 1 : -1); c.save(); c.translate(660 + dx, 250); c.strokeStyle = '#2A1E1A'; c.lineWidth = 12; c.beginPath(); c.arc(0, 0, 70, 0, 7); c.stroke(); for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(ang + k) * 70, Math.sin(ang + k) * 70); c.stroke(); } c.restore(); }
  // budynek z cegły
  c.fillStyle = '#8A3A2A'; c.fillRect(80, 900, 920, 500); for (let j = 0; j < 40; j++) for (let i = 0; i < 24; i++) { c.fillStyle = `rgba(${hash(i * 3 + j) > .5 ? '120,50,36' : '96,40,30'},.6)`; c.fillRect(80 + i * 40 + (j % 2) * 20, 900 + j * 12.5, 36, 9); }
  c.fillStyle = '#5A2A20'; c.beginPath(); c.moveTo(60, 900); c.lineTo(540, 760); c.lineTo(1020, 900); c.fill(); for (let k = 0; k < 6; k++) { fillRR(c, 140 + k * 150, 1000, 90, 170, 40, o.dusk ? '#F2C870' : '#2A3440'); c.fillStyle = '#5A2A20'; c.fillRect(181 + k * 150, 1000, 8, 170); }
  txt(c, 'KOPALNIA', 540, 870, 54, '#F2E8D0', 900);
  for (const [tx, ts] of [[40, 1], [1040, .9]]) { c.fillStyle = '#3A2A1E'; c.fillRect(tx - 10, 1180, 20, 230); for (let q = 0; q < 5; q++) { c.fillStyle = o.dusk ? ['#5A3A1E', '#6A4422', '#4A3018'][q % 3] : ['#C8782A', '#B85A22', '#D89A3A'][q % 3]; c.beginPath(); c.arc(tx + (hash(q + tx) - .5) * 90, 1140 - q * 30 + hash(q) * 30, 70 * ts, 0, 7); c.fill(); } }
  c.strokeStyle = '#2A2A2E'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 1360); c.lineTo(W, 1360); c.moveTo(0, 1320); c.lineTo(W, 1320); c.stroke(); for (let x = 10; x < W; x += 50) { c.beginPath(); c.moveTo(x, 1300); c.lineTo(x, 1400); c.stroke(); }
  for (const lx of [240, 840]) { fillRR(c, lx - 6, 1060, 12, 340, 4, '#2A2A2E'); fillRR(c, lx - 30, 1046, 60, 22, 8, '#2A2A2E'); if (o.dusk) { c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(30px)'; c.fillStyle = 'rgba(255,200,120,.5)'; c.beginPath(); c.arc(lx, 1080, 120, 0, 7); c.fill(); c.restore(); circ(c, lx, 1072, 12, '#FFE7B0'); } }
  c.fillStyle = '#5A5A58'; c.fillRect(0, 1400, W, 520); c.fillStyle = '#4A4A48'; for (let k = 0; k < 12; k++) c.fillRect(k * 100, 1560 + (k % 2) * 40, 70, 8);
  if (o.bus) { c.save(); c.translate(o.bus, 1560); fillRR(c, -330, -230, 660, 230, 30, '#E8B21E'); for (let k = 0; k < 5; k++) fillRR(c, -290 + k * 120, -200, 100, 80, 10, '#3A4A5A'); fillRR(c, -330, -40, 660, 20, 4, '#2A2A2A'); for (const sx of [-1, 1]) { circ(c, sx * 220, 0, 46, '#1A1A1A'); circ(c, sx * 220, 0, 20, '#8A8A8A'); } txt(c, 'SZKOŁA', 0, -100, 40, '#1A1A1A', 900); c.restore(); } }
// winda-klatka: kraty, zjazd w dół (smugi świateł)
function klatkaWindy(c, lt, o = {}) { c.fillStyle = '#0C0D10'; c.fillRect(0, 0, W, H); const sp = o.speed ?? 1; for (let k = 0; k < 7; k++) { const y = ((k * 330 - lt * 900 * sp) % 2310 + 2310) % 2310 - 300; c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(14px)'; c.fillStyle = 'rgba(255,200,120,.25)'; c.fillRect(0, y, W, 50); c.restore(); } fillRR(c, 0, 1880, W, 60, 0, '#2A2C30'); if (o.kids) crowdT(c, lt, 1960, .62, o.expr || 'fear', 5, { helmet: '#F2C200', lampOn: false, x0: 150, w: 780 });
  c.strokeStyle = '#4A4E56'; c.lineWidth = 14; for (let x = 60; x < W; x += 120) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } c.lineWidth = 10; for (let y = 180; y < H; y += 360) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
const fl = o.flick ? (Math.sin(lt * 37) > .3 ? 1 : .2) : 1; c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(40px)'; c.fillStyle = `rgba(255,220,150,${.22 * fl})`; c.beginPath(); c.arc(540, 120, 300, 0, 7); c.fill(); c.restore(); fillRR(c, 500, 60, 80, 60, 10, `rgba(255,230,160,${fl})`); }
// chodnik kopalni: obudowa łukowa, węgiel, tory, lampy na kablu
function chodnikLayer() { return layer('chodnik', W, H, (x) => { x.fillStyle = '#07080A'; x.fillRect(0, 0, W, H); const VPx = 540, VPy = 860;
  for (let k = 12; k >= 0; k--) { const t = Math.pow(k / 12, 1.6), s = .08 + t * 1.25, cx = VPx, cy = VPy + 420 * s; const w = 620 * s, h = 760 * s; const sh = Math.floor(20 + 50 * (1 - k / 12));
    x.fillStyle = `rgb(${sh},${sh - 2},${sh - 4})`; x.beginPath(); x.moveTo(cx - w, cy); x.lineTo(cx - w, cy - h * .55); x.quadraticCurveTo(cx, cy - h * 1.25, cx + w, cy - h * .55); x.lineTo(cx + w, cy); x.closePath(); x.fill();
    x.strokeStyle = `rgb(${60 + 60 * (1 - k / 12)},${46 + 40 * (1 - k / 12)},${30})`; x.lineWidth = Math.max(2, 40 * s); x.beginPath(); x.moveTo(cx - w, cy); x.lineTo(cx - w, cy - h * .55); x.quadraticCurveTo(cx, cy - h * 1.25, cx + w, cy - h * .55); x.lineTo(cx + w, cy); x.stroke(); }
  // węgiel w ścianach
  for (let k = 0; k < 260; k++) { const a = hash(k + 3000), b = hash(k + 3001); const side = a > .5 ? 1 : -1, xx = 540 + side * (120 + b * 420), yy = 500 + hash(k + 3002) * 900; x.fillStyle = `rgba(${10 + hash(k) * 30},${10 + hash(k) * 28},${12 + hash(k) * 30},.9)`; x.beginPath(); x.moveTo(xx, yy); x.lineTo(xx + 30 * side, yy + 14); x.lineTo(xx + 10, yy + 34); x.fill(); if (k % 9 === 0) { x.fillStyle = 'rgba(200,210,230,.25)'; x.fillRect(xx + 4, yy + 4, 6, 2); } }
  // podłoga i tory
  x.fillStyle = '#1A1612'; x.beginPath(); x.moveTo(-80, H); x.lineTo(470, 900); x.lineTo(610, 900); x.lineTo(W + 80, H); x.fill(); for (let k = 0; k < 16; k++) { const t = Math.pow(k / 16, 1.8), y = 900 + t * 1020, w = 70 + t * 520; fillRR(x, 540 - w, y, w * 2, 6 + t * 26, 4, '#3A2A1E'); } x.strokeStyle = '#8A8A90'; x.lineWidth = 10; for (const sx of [-1, 1]) { x.beginPath(); x.moveTo(540 + sx * 26, 900); x.lineTo(540 + sx * 380, H); x.stroke(); } }); }
function chodnik(c, lt, o = {}) { c.drawImage(chodnikLayer(), 0, 0); const on = o.dark ? 0 : (o.flick ? (Math.sin(lt * 31) * Math.sin(lt * 7) > -.3 ? 1 : .1) : 1);
  if (on) { for (let k = 0; k < 6; k++) { const t = Math.pow(k / 6, 1.6), s = .1 + t * 1.2, y = 860 + 420 * s - 760 * s * .95, x = 540; c.strokeStyle = '#111'; c.lineWidth = 3; c.beginPath(); c.moveTo(x - 600 * s, y - 20 * s); c.quadraticCurveTo(x, y + 30 * s, x + 600 * s, y - 20 * s); c.stroke(); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = `blur(${20 * s + 6}px)`; c.fillStyle = `rgba(255,200,120,${.35 * on})`; c.beginPath(); c.arc(x, y + 20 * s, 160 * s + 20, 0, 7); c.fill(); c.restore(); circ(c, x, y + 20 * s, 10 * s + 3, `rgba(255,235,180,${on})`); } }
  if (o.lamp) skarbLamp(c, lt, o.lamp[0], o.lamp[1], o.lamp[2] || 1); NIGHT(c, o.dark ? .82 : .35, o.lx ?? 540, o.ly ?? 900, o.lr ?? 700); }
function headBeam(c, lt, tx, ty, a = 1) { const sh = Math.sin(lt * 7) * 10; c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(24px)'; const g = c.createRadialGradient(tx + sh, ty, 10, tx + sh, ty, 320); g.addColorStop(0, `rgba(255,245,215,${.45 * a})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(500, H); c.lineTo(tx + sh - 320, ty); c.arc(tx + sh, ty, 320, Math.PI, 0); c.lineTo(580, H); c.fill(); c.restore(); }
function skarbLamp(c, lt, x, y, s = 1) { const fl = .8 + .2 * Math.sin(lt * 9) * Math.sin(lt * 3.7); c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(40px)'; c.fillStyle = `rgba(150,255,170,${.45 * fl})`; c.beginPath(); c.arc(0, 0, 220, 0, 7); c.fill(); c.restore(); c.strokeStyle = '#3A3022'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, -80); c.lineTo(0, -40); c.stroke(); fillRR(c, -26, -40, 52, 90, 10, '#4A3A22'); fillRR(c, -18, -30, 36, 60, 6, `rgba(190,255,190,${fl})`); c.restore(); }
// klasa w toonach (różne fryzury i kurtki)
const KIDS = [{ kind: 'kuba', home: false, cloth: '#B03A2E' }, { kind: 'sasiad', cloth: '#2E6AA0', hair: '#E0B040' }, { kind: 'zosia', cloth: '#E06A9A', hair: '#2A1A10' }, { kind: 'sasiad', cloth: '#3A8A4A', hair: '#1A1210' }, { kind: 'zosia', cloth: '#E8B21E', hair: '#C86A2A' }, { kind: 'sasiad', cloth: '#7A3A8A', hair: '#5A3A22' }];
function crowdT(c, lt, y, s, expr = 'neutral', n = 6, o = {}) { for (let i = 0; i < n; i++) { const k = KIDS[(i + (o.from || 0)) % KIDS.length]; toon(c, (o.x0 ?? 120) + i * ((o.w ?? 840) / (n - 1)), y + (i % 2) * 26, s, Object.assign({ t: lt + i, expr, look: (i % 2 ? -1 : 1) * .4, helmet: o.helmet, lampOn: o.lampOn, walk: o.walk != null ? o.walk + i : undefined }, k)); } }
// karta „liczenie dzieci”
function liczenie(c, lt, n0, n1) { c.fillStyle = '#0A0B0E'; c.fillRect(0, 0, W, H); const p = clamp(lt / 1.6); txt(c, 'ZJECHAŁO', 540, 640, 60, '#C8CCD4', 900); txt(c, String(n0), 540, 820, 200, '#FFFFFF', 900); txt(c, 'WYJECHAŁO', 540, 1020, 60, '#C8CCD4', 900); const v = p < 1 ? n0 : n1; c.save(); if (p >= 1) { c.shadowColor = '#FF2A35'; c.shadowBlur = 30; } txt(c, String(v), 540, 1200, 200, p >= 1 ? '#FF3B47' : '#FFFFFF', 900); c.restore(); }
// HUD: zegar akcji, głębokość, licznik windy
function hudMine(c, clock, depth, timer) { c.save(); fillRR(c, 40, 130, 260, 70, 12, 'rgba(8,8,12,.85)'); c.font = "900 50px 'DejaVu Sans Mono', monospace"; c.textBaseline = 'middle'; c.shadowColor = '#FF2A2A'; c.shadowBlur = 16; c.fillStyle = '#FF3B30'; c.fillText(clock, 62, 166); c.shadowBlur = 0; if (timer) { fillRR(c, 700, 130, 340, 70, 12, 'rgba(8,8,12,.85)'); c.font = "800 22px Inter, sans-serif"; c.fillStyle = '#C8CCD4'; c.fillText('WINDA ZA', 718, 166); c.font = "900 44px 'DejaVu Sans Mono', monospace"; c.fillStyle = '#FFD23F'; c.shadowColor = '#FFB020'; c.shadowBlur = 14; c.fillText(timer, 860, 166); c.shadowBlur = 0; } if (depth) { fillRR(c, 40, 214, 200, 52, 10, 'rgba(8,8,12,.85)'); c.font = "800 28px Inter, sans-serif"; c.fillStyle = '#8ACFFF'; c.fillText('↓ ' + depth, 60, 241); } c.restore(); }
// SKARBNIK: stary górnik – głowa (czako z pióropuszem i pyrlikiem, broda, sadza, świecące oczy)
function skarbnikHead(c, t, o = {}) { const glow = o.glow ?? 1, open = o.open ?? 0, grin = o.grin ?? .6; c.save();
  // broda: gęsta, siwa masa z pasmami
  { const sw = Math.sin(t * 1.2) * 8; const bg = c.createLinearGradient(0, 60, 0, 560); bg.addColorStop(0, '#ECE8DE'); bg.addColorStop(.6, '#C6C0B2'); bg.addColorStop(1, '#7E786C'); c.fillStyle = bg; c.beginPath(); c.moveTo(-150, 30); c.quadraticCurveTo(-210, 280, -130, 440); c.quadraticCurveTo(-70, 500 + sw, -36, 570 + sw); c.lineTo(-4, 520); c.lineTo(26, 590 - sw); c.quadraticCurveTo(80, 480, 130, 440); c.quadraticCurveTo(210, 280, 150, 30); c.closePath(); c.fill();
    c.lineCap = 'round'; for (let k = 0; k < 44; k++) { const h = hash(k + 4100), sx = -150 + k * 7; c.strokeStyle = h > .5 ? 'rgba(255,255,250,.5)' : 'rgba(100,94,84,.42)'; c.lineWidth = 2.5 + h * 3; c.beginPath(); c.moveTo(sx, 110 + h * 40); c.quadraticCurveTo(sx * 1.06 + Math.sin(t + k) * 4, 280 + h * 60, sx * .5 + sw * .5, 400 + h * 160); c.stroke(); } }
  // uszy z kępkami włosów
  for (const sx of [-1, 1]) { ell(c, sx * 142, -6, 26, 44, '#7A6658'); c.strokeStyle = '#DAD6CA'; c.lineWidth = 4; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(sx * 140, -10 + k * 8); c.lineTo(sx * (158 + k * 4), -22 + k * 10); c.stroke(); } }
  // twarz: pociągła, zapadnięte policzki
  const fg = c.createRadialGradient(-40, -50, 20, 0, 10, 230); fg.addColorStop(0, '#A8927E'); fg.addColorStop(.55, '#7C6656'); fg.addColorStop(1, '#3A2C24'); c.fillStyle = fg; c.beginPath(); c.moveTo(0, -165); c.bezierCurveTo(110, -165, 145, -90, 140, -10); c.bezierCurveTo(136, 70, 100, 130, 0, 150); c.bezierCurveTo(-100, 130, -136, 70, -140, -10); c.bezierCurveTo(-145, -90, -110, -165, 0, -165); c.fill();
  c.save(); c.clip(); for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 90, 50, 5, sx * 90, 50, 80); g.addColorStop(0, 'rgba(30,20,16,.45)'); g.addColorStop(1, 'rgba(30,20,16,0)'); c.fillStyle = g; c.fillRect(sx * 90 - 90, -40, 180, 180); }
  const sg = c.createLinearGradient(0, -165, 0, -60); sg.addColorStop(0, 'rgba(15,12,10,.55)'); sg.addColorStop(1, 'rgba(15,12,10,0)'); c.fillStyle = sg; c.fillRect(-150, -170, 300, 120);
  for (let k = 0; k < 10; k++) { c.fillStyle = `rgba(18,14,12,${.08 + hash(k + 4200) * .1})`; c.beginPath(); c.ellipse((hash(k + 4201) - .5) * 240, (hash(k + 4202) - .5) * 260, 12 + hash(k) * 26, 6 + hash(k) * 12, hash(k) * 3, 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(28,20,16,.55)'; c.lineWidth = 3; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-80 + k * 4, -112 + k * 13); c.quadraticCurveTo(0, -124 + k * 13, 80 - k * 4, -112 + k * 13); c.stroke(); }
  for (const sx of [-1, 1]) { for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(sx * 104, -26 + k * 10); c.lineTo(sx * 132, -40 + k * 16); c.stroke(); } c.beginPath(); c.moveTo(sx * 34, 20); c.quadraticCurveTo(sx * 74, 70, sx * 66, 120); c.stroke(); c.beginPath(); c.moveTo(sx * 40, -4); c.quadraticCurveTo(sx * 62, 4, sx * 90, 0); c.stroke(); } c.restore();
  // oczodoły + świecące oczy
  for (const sx of [-1, 1]) { const ex = sx * 58, ey = -24; const og = c.createRadialGradient(ex, ey, 6, ex, ey, 56); og.addColorStop(0, 'rgba(8,6,4,.95)'); og.addColorStop(1, 'rgba(8,6,4,0)'); c.fillStyle = og; c.beginPath(); c.ellipse(ex, ey, 56, 42, 0, 0, 7); c.fill();
    c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(10px)'; c.fillStyle = `rgba(150,255,140,${.75 * glow})`; c.beginPath(); c.ellipse(ex, ey, 26, 14, 0, 0, 7); c.fill(); c.restore(); c.fillStyle = `rgba(225,255,205,${glow})`; c.beginPath(); c.ellipse(ex, ey, 17, 9, sx * .08, 0, 7); c.fill(); circ(c, ex + (o.look || 0) * 6, ey, 4.5, '#06140A'); }
  // krzaczaste brwi z pasm
  for (const sx of [-1, 1]) { c.strokeStyle = '#E2DED2'; c.lineCap = 'round'; for (let k = 0; k < 12; k++) { c.lineWidth = 6; c.beginPath(); c.moveTo(sx * (18 + k * 8), -62 - Math.sin(k / 11 * 3) * 18); c.lineTo(sx * (30 + k * 9), -86 - Math.sin(k / 11 * 3) * 22 + hash(k + sx) * 10); c.stroke(); } }
  // długi, garbaty nos
  { const ng = c.createLinearGradient(-30, 0, 30, 0); ng.addColorStop(0, '#8A7262'); ng.addColorStop(.6, '#6E5848'); ng.addColorStop(1, '#4A3A30'); c.fillStyle = ng; c.beginPath(); c.moveTo(-10, -40); c.quadraticCurveTo(-16, 0, -34, 52); c.quadraticCurveTo(-30, 78, 0, 80); c.quadraticCurveTo(30, 78, 34, 52); c.quadraticCurveTo(16, 0, 12, -40); c.fill(); c.fillStyle = 'rgba(255,240,220,.18)'; c.beginPath(); c.ellipse(-6, 30, 6, 24, 0, 0, 7); c.fill(); for (const sx of [-1, 1]) ell(c, sx * 13, 70, 7, 5, 'rgba(20,10,8,.6)'); }
  // usta: uśmiech z zębami
  c.save(); c.translate(0, 122); c.fillStyle = '#160A08'; c.beginPath(); c.moveTo(-62 - grin * 22, -grin * 12); c.quadraticCurveTo(0, 30 + open * 60, 62 + grin * 22, -grin * 12); c.quadraticCurveTo(0, 6, -62 - grin * 22, -grin * 12); c.fill(); for (let k = 0; k < 9; k++) { const tc = k % 3 ? '#D6C99A' : '#A08E62'; fillRR(c, -52 + k * 12, 0, 9, 12 + hash(k) * 9, 2, tc); } c.restore();
  // wąsy: sumiaste, opadające
  for (const sx of [-1, 1]) { const mg = c.createLinearGradient(0, 80, sx * 140, 160); mg.addColorStop(0, '#F2EEE4'); mg.addColorStop(1, '#B8B2A4'); c.fillStyle = mg; c.beginPath(); c.moveTo(0, 82); c.quadraticCurveTo(sx * 80, 72, sx * 130, 150); c.quadraticCurveTo(sx * 120, 170, sx * 104, 150); c.quadraticCurveTo(sx * 70, 108, 0, 108); c.fill(); }
  // czako górnicze: czarny walec, daszek, złota taśma, pyrlik i żelazko, pióropusz
  { const cg = c.createLinearGradient(-130, 0, 130, 0); cg.addColorStop(0, '#08080A'); cg.addColorStop(.35, '#26262C'); cg.addColorStop(1, '#0A0A0C'); c.fillStyle = cg; c.beginPath(); c.moveTo(-128, -128); c.lineTo(-114, -300); c.lineTo(114, -300); c.lineTo(128, -128); c.closePath(); c.fill(); c.fillStyle = '#1A1A1E'; c.beginPath(); c.ellipse(0, -300, 114, 16, 0, 0, 7); c.fill();
    fillRR(c, -130, -152, 260, 22, 4, '#B8923A'); c.fillStyle = '#050506'; c.beginPath(); c.moveTo(-150, -132); c.quadraticCurveTo(0, -96, 150, -132); c.lineTo(130, -128); c.quadraticCurveTo(0, -112, -130, -128); c.fill();
    c.save(); c.translate(0, -218); for (const sx of [-1, 1]) { c.save(); c.rotate(sx * .75); fillRR(c, -5, -46, 10, 92, 3, '#D8B04A'); fillRR(c, -20, -54, 40, 18, 4, '#E8C45A'); c.restore(); } circ(c, 0, 0, 6, '#F2D27A'); c.restore();
    c.save(); c.translate(0, -300); for (let k = 0; k < 26; k++) { const a = -Math.PI / 2 + (k / 25 - .5) * 1.5, len = 110 + hash(k + 500) * 50, wob = Math.sin(t * 2.4 + k) * .05; c.save(); c.rotate(a + Math.PI / 2 + wob); const fgr = c.createLinearGradient(0, 0, 0, -len); fgr.addColorStop(0, '#9A9A9A'); fgr.addColorStop(1, k % 3 ? '#F4F4F2' : '#DADAD6'); c.fillStyle = fgr; c.beginPath(); c.moveTo(-5, 0); c.quadraticCurveTo(-22, -len * .6, 0, -len); c.quadraticCurveTo(22, -len * .6, 5, 0); c.fill(); c.restore(); } circ(c, 0, 0, 16, '#B8923A'); c.restore(); }
  c.restore(); }
function skarbnik(c, x, y, s, t, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); c.globalAlpha = o.alpha ?? 1; const g = c.createLinearGradient(-200, 0, 200, 0); g.addColorStop(0, '#16161C'); g.addColorStop(.6, '#34343E'); g.addColorStop(1, '#121216'); c.fillStyle = g; c.beginPath(); c.moveTo(-220, 0); c.quadraticCurveTo(-250, -500, -215, -750); c.quadraticCurveTo(0, -830, 215, -750); c.quadraticCurveTo(250, -500, 220, 0); c.closePath(); c.fill(); c.strokeStyle = 'rgba(130,255,150,.35)'; c.lineWidth = 6; c.stroke(); c.fillStyle = '#0C0C10'; c.beginPath(); c.moveTo(-90, -790); c.lineTo(0, -640); c.lineTo(90, -790); c.fill(); for (let k = 0; k < 6; k++) circ(c, 0, -700 + k * 110, 9, '#C8A050'); fillRR(c, -200, -330, 400, 34, 6, '#0A0A0A'); fillRR(c, -24, -336, 48, 46, 6, '#C8A050'); for (const sx of [-1, 1]) { fillRR(c, sx * 150 - 50, -790, 100, 30, 10, '#C8A050'); for (let k = 0; k < 5; k++) fillRR(c, sx * 150 - 44 + k * 20, -762, 6, 40, 3, '#C8A050'); } c.fillStyle = 'rgba(255,255,255,.05)'; c.beginPath(); c.moveTo(-120, -760); c.lineTo(-60, -60); c.lineTo(-100, -60); c.lineTo(-170, -700); c.fill();
  c.strokeStyle = '#141416'; c.lineWidth = 50; c.lineCap = 'round'; c.beginPath(); c.moveTo(-140, -720); c.quadraticCurveTo(-260, -500, -220, -330); c.stroke(); c.beginPath(); c.moveTo(140, -720); c.quadraticCurveTo(260, -560, 230, -460); c.stroke(); for (let f = 0; f < 4; f++) { c.strokeStyle = '#8A7868'; c.lineWidth = 12; c.beginPath(); c.moveTo(-220, -330); c.lineTo(-240 + f * 14, -260); c.stroke(); }
  skarbLamp(c, t, 250, -420, 1.1); c.translate(0, -930); c.scale(1.0, 1.0); skarbnikHead(c, t, o); c.restore(); }

function kartaSkarbnika(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 230, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#3ACF6A'; c.shadowBlur = 26; txt(c, 'SKARBNIK', 540, 340, 140, '#FFFFFF', 900); c.restore(); txt(c, 'duch kopalni · Śląsk, wierzenia górników', 540, 425, 30, '#E8B13A', 800);
  fillRR(c, 170, 480, 740, 760, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 170, 480, 740, 760, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 180, 490, 720, 740, 16); c.clip(); chodnik(c, lt, { dark: true }); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 0, W, H); skarbnik(c, 540, 1700, .78, lt, { grin: .5 + Math.sin(lt * 2) * .1, look: Math.sin(lt * 1.3) * .6 }); NIGHT(c, .4, 560, 900, 520); green(c, .07); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2 && k < 4; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'MIESZKA: chodniki kopalń', 540, 1430, 32, '#FFFFFF', 800); txt(c, 'NIE ZNOSI: gwizdania pod ziemią', 540, 1478, 32, '#FFFFFF', 800); c.restore(); }
// band
function band(c, lt, t, t0 = 0, y = 560, col = '#14161D') { if (lt < t0) return; const p = eout(clamp((lt - t0) / .3)); c.save(); c.globalAlpha = p; c.font = "900 50px Inter, sans-serif"; const w = c.measureText(t).width + 70; fillRR(c, 540 - w / 2, y - 44, w, 88, 14, col); txt(c, t, 540, y + 2, 50, '#FFFFFF', 900); c.restore(); }
function blokPRL(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1200); sky.addColorStop(0, o.dusk ? '#2A3048' : '#05070F'); sky.addColorStop(1, o.dusk ? '#6A6A80' : '#1A2030'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (const [bx, bw, bh, fl] of [[-60, 560, 1100, 10], [560, 600, 1000, 9]]) { const top = 1400 - bh; fillRR(c, bx, top, bw, bh, 0, '#8A8C90'); c.fillStyle = 'rgba(0,0,0,.08)'; for (let r = 0; r < fl; r++) c.fillRect(bx, top + 40 + r * (bh - 80) / fl - 4, bw, 4); for (let r = 0; r < fl; r++) for (let q = 0; q < Math.floor(bw / 90); q++) { const wx = bx + 30 + q * 90, wy = top + 50 + r * (bh - 80) / fl; const lit = hash(r * 31 + q * 7 + bx) > (o.dusk ? .4 : .62); fillRR(c, wx, wy, 56, 64, 3, lit ? (hash(r + q) > .5 ? '#F5C878' : '#E8D8A0') : '#1A2230'); if (lit && hash(r * 3 + q) > .7) { c.fillStyle = 'rgba(80,140,220,.35)'; c.fillRect(wx, wy, 56, 64); } fillRR(c, wx, wy + 60, 56, 6, 2, '#6A6C70'); } fillRR(c, bx + bw / 2 - 70, 1250, 140, 150, 6, '#4A4C50'); fillRR(c, bx + bw / 2 - 60, 1260, 120, 140, 4, o.dusk ? '#E8D8A0' : '#C8B880'); }
  if (o.window) { const [wx, wy] = o.window; c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(20px)'; c.fillStyle = 'rgba(255,220,150,.5)'; c.fillRect(wx - 30, wy - 30, 116, 124); c.restore(); }
  c.fillStyle = '#E8EEF4'; c.fillRect(0, 1400, W, 520); c.fillStyle = '#C8D0DC'; c.fillRect(0, 1560, W, 200); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < 8; k++) c.fillRect(k * 160, 1650, 80, 8);
  for (const tx of [120, 960]) { c.strokeStyle = '#2A2420'; c.lineWidth = 16; c.beginPath(); c.moveTo(tx, 1460); c.lineTo(tx, 1180); c.stroke(); c.lineWidth = 6; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(tx, 1300 - k * 20); c.lineTo(tx + (k % 2 ? 90 : -90), 1220 - k * 26); c.stroke(); } }
  for (const lx of [340, 760]) { fillRR(c, lx - 7, 1180, 14, 300, 4, '#2A2A30'); fillRR(c, lx - 40, 1166, 80, 24, 10, '#2A2A30'); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(40px)'; c.fillStyle = 'rgba(255,190,110,.45)'; c.beginPath(); c.moveTo(lx - 30, 1190); c.lineTo(lx - 200, 1560); c.lineTo(lx + 200, 1560); c.lineTo(lx + 30, 1190); c.fill(); c.restore(); circ(c, lx, 1188, 14, '#FFE2A8'); }
  if (o.car !== false) { fillRR(c, 820, 1590, 230, 70, 26, '#6A2A2A'); fillRR(c, 860, 1550, 140, 54, 20, '#5A2020'); c.fillStyle = '#F2F6FA'; c.fillRect(860, 1546, 140, 10); circ(c, 860, 1664, 22, '#111'); circ(c, 1010, 1664, 22, '#111'); }
  snowfall(c, lt, 140, .9); }
function oknoNoc(c, lt, o = {}) { blokPRL(c, lt, { car: false }); c.save(); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, 0, W, H); if (o.inner) o.inner(c, lt); c.restore(); c.fillStyle = '#2A2E3A'; c.fillRect(0, 0, W, 140); c.fillRect(0, 1780, W, 140); c.fillRect(0, 0, 90, H); c.fillRect(W - 90, 0, 90, H); fillRR(c, 90, 140, W - 180, 1640, 0, 'rgba(0,0,0,0)'); c.strokeStyle = '#E8E4DC'; c.lineWidth = 30; c.strokeRect(105, 155, W - 210, 1610); c.beginPath(); c.moveTo(540, 155); c.lineTo(540, 1765); c.stroke(); c.fillStyle = 'rgba(230,240,255,.35)'; for (let k = 0; k < 16; k++) { const x = 120 + hash(k + 40) * 840, y = 1740 - hash(k + 3) * 100; c.beginPath(); c.arc(x, y, 30 + hash(k) * 40, Math.PI, 0); c.fill(); } fillRR(c, 60, 1760, W - 120, 50, 8, '#C8C0B0'); }
function korytarz(c, lt, o = {}) { c.fillStyle = '#5A6A60'; c.fillRect(0, 0, W, H); c.fillStyle = '#7A8A7E'; c.fillRect(0, 0, W, 900); c.fillStyle = '#4A5A50'; c.fillRect(0, 900, W, 520); const fl = o.flick ? (Math.sin(lt * 37) * Math.sin(lt * 11) > -.2 ? 1 : .15) : (o.light ?? 1);
  // perspektywa
  c.fillStyle = '#2A2E2A'; c.beginPath(); c.moveTo(380, 600); c.lineTo(700, 600); c.lineTo(700, 1200); c.lineTo(380, 1200); c.fill(); c.fillStyle = '#6A6A62'; c.beginPath(); c.moveTo(0, H); c.lineTo(380, 1200); c.lineTo(700, 1200); c.lineTo(W, H); c.fill(); for (let k = 0; k < 40; k++) circ(c, hash(k + 50) * W, 1250 + hash(k + 51) * 670, 4, 'rgba(255,255,255,.15)');
  c.fillStyle = '#5A6A60'; c.beginPath(); c.moveTo(0, 0); c.lineTo(380, 600); c.lineTo(380, 1200); c.lineTo(0, H); c.fill(); c.beginPath(); c.moveTo(W, 0); c.lineTo(700, 600); c.lineTo(700, 1200); c.lineTo(W, H); c.fill();
  const door = (pts, num, col) => { c.fillStyle = col; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); pts.slice(1).forEach(p => c.lineTo(p[0], p[1])); c.fill(); };
  door([[60, 260], [300, 520], [300, 1260], [60, 1560]], 101, '#6A3A24'); door([[1020, 260], [780, 520], [780, 1260], [1020, 1560]], 102, '#5A3220'); door([[470, 760], [610, 760], [610, 1150], [470, 1150]], 103, '#6A3A24');
  fillRR(c, 150, 600, 70, 40, 6, '#C8A050'); txt(c, '101', 185, 620, 26, '#14161B', 900); fillRR(c, 860, 600, 70, 40, 6, '#C8A050'); txt(c, '102', 895, 620, 26, '#14161B', 900); circ(c, 250, 900, 10, '#C8A050'); circ(c, 830, 900, 10, '#C8A050');
  fillRR(c, 360, 300, 360, 30, 10, '#D8DCD0'); if (fl > .5) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = `rgba(220,255,230,${.25 * fl})`; c.beginPath(); c.moveTo(360, 330); c.lineTo(0, H); c.lineTo(W, H); c.lineTo(720, 330); c.fill(); c.restore(); }
  NIGHT(c, fl > .5 ? .35 : .85, 540, 700, 700); }
function wizjer(c, lt, inner) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.save(); c.beginPath(); c.arc(540, 900, 470, 0, 7); c.clip(); c.translate(540, 900); c.scale(.85, .85); c.translate(-540, -900); inner(c, lt); const g = c.createRadialGradient(540, 900, 200, 540, 900, 560); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.95)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); c.strokeStyle = 'rgba(120,120,110,.4)'; c.lineWidth = 10; c.beginPath(); c.arc(540, 900, 470, 0, 7); c.stroke(); }
// drzwi mieszkania od środka: wizjer, klamka, łańcuch, wieszak, szpara pod drzwiami
function drzwiSrodek(c, lt, o = {}) { c.fillStyle = '#4A4A58'; c.fillRect(0, 0, W, H); for (let k = 0; k < 18; k++) { c.fillStyle = k % 2 ? 'rgba(255,255,255,.04)' : 'rgba(0,0,0,.05)'; c.fillRect(k * 60, 0, 30, H); } c.fillStyle = '#5A3A28'; c.fillRect(0, 1640, W, 280);
  fillRR(c, 260, 220, 560, 1440, 8, '#6A4A30'); fillRR(c, 290, 250, 500, 1380, 6, '#7A5638'); for (const [y, h] of [[300, 520], [880, 700]]) { c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 6; c.strokeRect(340, y, 400, h); }
  circ(c, 540, 600, 18, '#1A1A1A'); circ(c, 540, 600, 10, '#8AB0D8'); const hang = o.handle || 0; c.save(); c.translate(720, 980); fillRR(c, -20, -50, 40, 100, 10, '#C8A050'); c.rotate(hang * .6); fillRR(c, -100, -14, 110, 28, 14, '#D8B060'); c.restore(); fillRR(c, 680, 1060, 60, 30, 6, '#C8A050');
  c.strokeStyle = '#B8BCC4'; c.lineWidth = 6; c.beginPath(); c.moveTo(740, 780); for (let k = 0; k < 8; k++) c.lineTo(740 - k * 10, 800 + k * 22 + (k % 2) * 6); c.stroke(); fillRR(c, 680, 760, 60, 30, 6, '#B8BCC4');
  fillRR(c, 860, 400, 160, 20, 8, '#5A3A20'); for (let k = 0; k < 3; k++) fillRR(c, 880 + k * 50, 420, 10, 40, 4, '#C8A050'); c.fillStyle = '#2A4A7A'; c.beginPath(); c.moveTo(890, 460); c.lineTo(950, 460); c.lineTo(980, 900); c.lineTo(870, 900); c.fill();
  const gap = o.gap ?? 1; c.fillStyle = `rgba(220,255,230,${.55 * gap})`; c.fillRect(300, 1630, 480, 10); if (o.feet) { c.fillStyle = '#000'; c.fillRect(420, 1630, 60, 10); c.fillRect(560, 1630, 60, 10); }
  if (o.scratches) { c.strokeStyle = '#D8C8A0'; c.lineWidth = 7; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(380 + k * 60, 1100); c.lineTo(460 + k * 60, 1380); c.stroke(); } }
  NIGHT(c, o.dark ?? .7, 540, 1300, 600); }
function telefon(c, lt, o = {}) { c.fillStyle = o.bg || '#0A0C12'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 980); c.rotate(-.04); fillRR(c, -270, -540, 540, 1080, 70, '#14161B'); fillRR(c, -248, -518, 496, 1036, 56, o.screen || '#1A2030'); fillRR(c, -60, -500, 120, 30, 15, '#05060A');
  if (o.call) { txt(c, o.call, 0, -260, 64, '#FFFFFF', 900); txt(c, o.sub || 'połączenie…', 0, -180, 32, '#9AA2AB', 700); circ(c, 0, -400, 80, '#3A4256'); txt(c, o.call[0], 0, -396, 70, '#FFFFFF', 900); for (const [bx, col] of [[-130, '#FF3B30'], [130, '#34C759']]) circ(c, bx, 360, 60, col); if (o.wave) for (let k = 0; k < 3; k++) { const ph = (lt * 1.2 + k / 3) % 1; c.save(); c.globalAlpha = 1 - ph; c.strokeStyle = '#34C759'; c.lineWidth = 4; c.beginPath(); c.arc(0, -400, 80 + ph * 80, 0, 7); c.stroke(); c.restore(); } }
  if (o.sms) { txt(c, o.from || 'Nieznany', 0, -400, 44, '#FFFFFF', 900); txt(c, 'teraz', 0, -350, 26, '#9AA2AB', 700); const lines = o.sms; const p = clamp(lt / .4); c.save(); c.globalAlpha = p; fillRR(c, -230, -170, 460, 70 + lines.length * 60, 30, '#2C2E36'); lines.forEach((l, i) => txt(c, l, 0, -118 + i * 60, 40, '#FFFFFF', 800)); c.restore(); }
  c.restore(); }
function backHead(c, x, y, s, col = '#5A3A22', body = '#C8402A') { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = body; c.beginPath(); c.moveTo(-380, 300); c.quadraticCurveTo(-360, 0, -160, -40); c.lineTo(160, -40); c.quadraticCurveTo(360, 0, 380, 300); c.fill(); c.fillStyle = col; c.beginPath(); c.ellipse(0, -200, 170, 180, 0, 0, 7); c.fill(); for (const [px, h] of [[-90, 60], [-20, 90], [60, 70], [110, 40]]) { c.beginPath(); c.moveTo(px - 36, -340); c.lineTo(px + 4, -340 - h); c.lineTo(px + 36, -340); c.fill(); } for (const sx of [-1, 1]) ell(c, sx * 168, -190, 24, 36, '#D8A080'); c.restore(); }
// ===================== KLAUN: postać =====================
// głowa klauna: środek (0,0); biała twarz, rudy kędzierzawy wianek, czerwony nos, szeroki czerwony uśmiech, niebieskie romby przy oczach
function klaunHead(c, t, o = {}) { const grin = o.grin ?? .7, look = o.look || 0; c.save(); c.rotate(Math.sin(t * .8) * .04 + (o.tilt || 0));
  // kręcone rude włosy po bokach
  c.fillStyle = o.hairCol || '#E2541E'; for (const sx of [-1, 1]) for (let k = 0; k < 7; k++) { const a = -1.1 + k * .35; c.beginPath(); c.arc(sx * (150 + Math.cos(a) * 40), -40 + Math.sin(a) * 120 + k * 10, 56, 0, 7); c.fill(); }
  // łysa czaszka, twarz
  const g = c.createRadialGradient(-30, -60, 20, 0, 0, 220); g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#D8D4CC'); c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 150, 175, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(120,110,100,.25)'; c.lineWidth = 3; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-70 + k * 10, -130 + k * 8); c.quadraticCurveTo(0, -140 + k * 8, 70 - k * 10, -130 + k * 8); c.stroke(); }
  // romby przy oczach
  for (const sx of [-1, 1]) { c.fillStyle = '#2A5AC8'; c.beginPath(); c.moveTo(sx * 58, -110); c.lineTo(sx * 92, -30); c.lineTo(sx * 58, 46); c.lineTo(sx * 24, -30); c.fill(); }
  // oczy
  for (const sx of [-1, 1]) { const ex = sx * 58, ey = -30; c.fillStyle = '#F6F4EC'; c.beginPath(); c.ellipse(ex, ey, 30, o.wide ? 30 : 22, 0, 0, 7); c.fill(); circ(c, ex + look * 10, ey, o.wide ? 9 : 12, '#141418'); circ(c, ex + look * 10 + 3, ey - 4, 3, '#FFF'); c.strokeStyle = '#141418'; c.lineWidth = 6; c.beginPath(); c.moveTo(ex - 36, ey - 46 + sx * 0); c.quadraticCurveTo(ex, ey - 64 - (o.brow || 0) * 10, ex + 36, ey - 40 - sx * 10 * (o.brow || 0)); c.stroke(); }
  // szeroki uśmiech
  const gw = 90 + grin * 40; c.fillStyle = '#C81E28'; c.beginPath(); c.moveTo(-gw - 20, 50); c.quadraticCurveTo(0, 170 + grin * 30, gw + 20, 50); c.quadraticCurveTo(0, 110, -gw - 20, 50); c.fill();
  c.fillStyle = '#1A0608'; c.beginPath(); c.moveTo(-gw, 66); c.quadraticCurveTo(0, 150 + grin * 30, gw, 66); c.quadraticCurveTo(0, 100, -gw, 66); c.fill();
  c.fillStyle = '#F0EAD8'; for (let k = -5; k <= 5; k++) { const x = k * gw / 6; const y = 72 + (1 - Math.pow(k / 6, 2)) * 22; c.beginPath(); c.moveTo(x - 9, y); c.lineTo(x + 9, y); c.lineTo(x, y + 18); c.fill(); }
  // nos
  const ng = c.createRadialGradient(-10, 0, 4, 0, 10, 46); ng.addColorStop(0, '#FF6A6A'); ng.addColorStop(1, '#B0101A'); c.fillStyle = ng; c.beginPath(); c.arc(0, 14, 40, 0, 7); c.fill(); circ(c, -12, 0, 9, 'rgba(255,255,255,.6)');
  // mały kapelusik
  if (o.hat !== false) { c.save(); c.translate(40, -170); c.rotate(.25); fillRR(c, -60, -8, 120, 18, 8, '#1A1A1E'); fillRR(c, -38, -70, 76, 66, 10, '#1A1A1E'); fillRR(c, -38, -22, 76, 12, 4, '#C81E28'); c.restore(); }
  c.restore(); }
// cały klaun: stopy na (x,y); o.balloon, o.wave, o.still (stoi jak figura)
function klaun(c, x, y, s, t, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 220, 26, 'rgba(0,0,0,.45)');
  // wielkie buty
  for (const sx of [-1, 1]) { c.fillStyle = '#C81E28'; c.beginPath(); c.ellipse(sx * 90, -26, 110, 40, 0, 0, 7); c.fill(); }
  // spodnie w kratę
  for (const sx of [-1, 1]) { fillRR(c, sx * 70 - 50, -480, 100, 460, 30, '#E8C020'); }
  c.save(); c.beginPath(); for (const sx of [-1, 1]) rr(c, sx * 70 - 50, -480, 100, 460, 30); c.clip(); c.strokeStyle = 'rgba(40,90,200,.6)'; c.lineWidth = 8; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(-140, -480 + k * 40); c.lineTo(140, -480 + k * 40); c.stroke(); } c.restore();
  // kubrak w paski z pomponami
  c.fillStyle = '#F2F0EA'; c.beginPath(); c.moveTo(-150, -820); c.lineTo(150, -820); c.lineTo(190, -440); c.lineTo(-190, -440); c.fill(); c.save(); c.clip(); c.fillStyle = '#C81E28'; for (let k = -4; k <= 4; k++) c.fillRect(k * 60 - 15, -830, 30, 400); c.restore();
  for (let k = 0; k < 3; k++) circ(c, 0, -760 + k * 100, 22, ['#2A5AC8', '#1AAA5A', '#E8C020'][k]);
  // ręce w białych rękawiczkach
  const wave = o.wave ? Math.sin(t * 5) * .4 : 0; for (const sx of [-1, 1]) { c.save(); c.translate(sx * 150, -800); c.rotate(sx === 1 && o.wave ? -2.4 + wave : sx * .2); fillRR(c, -26, 0, 52, 300, 26, '#F2F0EA'); c.save(); c.beginPath(); rr(c, -26, 0, 52, 300, 26); c.clip(); c.fillStyle = '#C81E28'; for (let k = 0; k < 6; k++) c.fillRect(-30, k * 60, 60, 26); c.restore(); circ(c, 0, 320, 44, '#FFFFFF'); c.restore(); }
  // kryza
  for (let k = 0; k < 10; k++) { const a = Math.PI + k * Math.PI / 9; c.fillStyle = k % 2 ? '#2A5AC8' : '#F2F0EA'; c.beginPath(); c.ellipse(Math.cos(a) * 130, -830 + Math.sin(a) * -10, 60, 34, a, 0, 7); c.fill(); }
  c.save(); c.translate(0, -1000); c.scale(.85, .85); klaunHead(c, t, o); c.restore();
  // balonik na sznurku z lewej ręki
  if (o.balloon) { const bx = -230 + Math.sin(t * 1.2) * 12, by = -1380; c.strokeStyle = '#E8E4DC'; c.lineWidth = 3; c.beginPath(); c.moveTo(-170, -470); c.quadraticCurveTo(-240, -900, bx, by + 120); c.stroke(); const bg = c.createRadialGradient(bx - 30, by - 40, 10, bx, by, 130); bg.addColorStop(0, '#FF6A6A'); bg.addColorStop(1, '#A0101A'); c.fillStyle = bg; c.beginPath(); c.ellipse(bx, by, 100, 120, 0, 0, 7); c.fill(); circ(c, bx - 34, by - 46, 16, 'rgba(255,255,255,.5)'); }
  c.restore(); }
// sam czerwony balonik (dryfuje)
function balonik(c, lt, x, y, s = 1) { c.save(); c.translate(x + Math.sin(lt * 1.3) * 10, y + Math.sin(lt * .9) * 8); c.scale(s, s); c.strokeStyle = '#E8E4DC'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 120); c.quadraticCurveTo(30, 260, -10, 420); c.stroke(); const bg = c.createRadialGradient(-30, -40, 10, 0, 0, 130); bg.addColorStop(0, '#FF6A6A'); bg.addColorStop(1, '#A0101A'); c.fillStyle = bg; c.beginPath(); c.ellipse(0, 0, 100, 120, 0, 0, 7); c.fill(); circ(c, -34, -46, 16, 'rgba(255,255,255,.5)'); c.restore(); }
// pokój Zosi: różowe ściany, łóżeczko ze śpiącą Zosią, lampka, szafa, półka z zabawkami; o.clown (0..1 widoczność figury w rogu), o.light, o.balloon, o.nose (czerwony nos na łóżku), o.empty
function pokojZosi(c, lt, o = {}) { const on = o.light ?? 0; c.fillStyle = '#C89AA8'; c.fillRect(0, 0, W, 1320); for (let x = 0; x < W; x += 80) for (let y = 40; y < 1320; y += 110) { c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.arc(x + ((y / 110) % 2) * 40, y, 8, 0, 7); c.fill(); }
  c.fillStyle = '#7A5A48'; c.fillRect(0, 1320, W, 600); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 1320 + k * 70, W, 3); }
  // dywan w gwiazdki
  ell(c, 540, 1700, 420, 120, '#E8D8E0'); for (let k = 0; k < 8; k++) { c.fillStyle = '#E8B13A'; c.save(); c.translate(240 + k * 80, 1690 + (k % 2) * 30); c.beginPath(); for (let q = 0; q < 5; q++) { const a = -Math.PI / 2 + q * 2.513; c.lineTo(Math.cos(a) * 14, Math.sin(a) * 14); c.lineTo(Math.cos(a + 1.256) * 6, Math.sin(a + 1.256) * 6); } c.fill(); c.restore(); }
  // okno z zasłoną
  fillRR(c, 360, 200, 330, 420, 8, '#F0EAE0'); c.fillStyle = '#08101E'; c.fillRect(378, 218, 294, 384); circ(c, 600, 300, 30, '#EDE8D0'); for (let k = 0; k < 9; k++) circ(c, 390 + hash(k + 7) * 270, 240 + hash(k + 9) * 340, 2, '#FFF'); fillRR(c, 520, 218, 10, 384, 2, '#F0EAE0'); for (const sx of [0, 1]) { c.fillStyle = '#E890B0'; c.beginPath(); c.moveTo(340 + sx * 370, 180); c.quadraticCurveTo(370 + sx * 330, 420, 340 + sx * 370 - (sx ? -20 : 20), 660); c.lineTo(340 + sx * 370 + (sx ? 40 : -40), 660); c.lineTo(340 + sx * 370 + (sx ? 40 : -40), 180); c.fill(); }
  // szafa po prawej
  fillRR(c, 800, 380, 260, 960, 10, '#E8DCC8'); c.strokeStyle = 'rgba(0,0,0,.2)'; c.lineWidth = 4; c.beginPath(); c.moveTo(930, 400); c.lineTo(930, 1320); c.stroke(); circ(c, 910, 860, 8, '#C8A050'); circ(c, 950, 860, 8, '#C8A050'); if (o.wardrobe) { c.fillStyle = '#0A0A0C'; c.fillRect(932, 400, 40 * o.wardrobe, 920); }
  // półka z zabawkami
  fillRR(c, 360, 720, 330, 20, 4, '#A07850'); fillRR(c, 380, 650, 60, 70, 20, '#C8763A'); circ(c, 395, 650, 14, '#C8763A'); circ(c, 425, 650, 14, '#C8763A'); fillRR(c, 470, 660, 50, 60, 6, '#3AA0D8'); fillRR(c, 540, 640, 40, 80, 6, '#F2C21A'); fillRR(c, 600, 670, 70, 50, 10, '#7AC85A');
  // figura klauna w lewym rogu
  if (o.clown) { c.save(); c.globalAlpha = o.clown; klaun(c, 200, 1420, .62, o.still ? 0 : lt, { still: true, grin: o.grin ?? .7, look: o.look ?? .6, hat: true }); c.restore(); }
  // łóżeczko ze śpiącą Zosią
  fillRR(c, 300, 1160, 520, 300, 20, '#F2EEE6'); fillRR(c, 300, 1100, 40, 380, 10, '#E8DCC8'); fillRR(c, 780, 1100, 40, 380, 10, '#E8DCC8'); fillRR(c, 340, 1180, 440, 150, 30, '#FFFFFF');
  if (!o.empty) { c.save(); c.translate(430, 1200); c.scale(.42, .42); toonHead(c, { kind: 'zosia', expr: 'tired', t: lt }, toonPal({ kind: 'zosia' })); c.restore(); }
  fillRR(c, 380, 1230, 420, 200, 30, '#F0A8C0'); for (let k = 0; k < 5; k++) circ(c, 450 + k * 70, 1320, 12, '#FFFFFF'); if (o.empty) { c.fillStyle = 'rgba(0,0,0,.08)'; c.beginPath(); c.ellipse(560, 1290, 170, 40, 0, 0, 7); c.fill(); }
  if (o.nose) { const ng = c.createRadialGradient(470, 1210, 4, 480, 1220, 40); ng.addColorStop(0, '#FF6A6A'); ng.addColorStop(1, '#B0101A'); c.fillStyle = ng; c.beginPath(); c.arc(480, 1220, 34, 0, 7); c.fill(); }
  // lampka nocna (gwiazdka) na szafce
  fillRR(c, 860, 1360, 160, 150, 10, '#E8DCC8'); fillRR(c, 905, 1290, 70, 70, 30, '#FFE8A0'); const lamp = o.lamp ?? 1; if (lamp) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(940, 1320, 10, 940, 1320, 460); lg.addColorStop(0, 'rgba(255,220,140,.45)'); lg.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = lg; c.fillRect(400, 860, 680, 900); c.restore(); }
  if (o.balloon) balonik(c, lt, o.balloon[0], o.balloon[1], o.balloon[2] || .8);
  if (on) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,230,190,.16)'; c.fillRect(0, 0, W, H); c.restore(); }
  NIGHT(c, on ? .15 : (o.dark ?? .55), 900, 1300, 650); }
// Kuba z telefonem przy uchu (zbliżenie)
function kubaTel(c, lt, o = {}) { toonClose(c, lt, 'kuba', o.expr || 'fear', { kind: 'kuba', home: true, talk: o.talk, look: o.look ?? 1, tears: o.tears, bg: '#2A2030', scene: (cc, l) => { pokojZosi(cc, l, { clown: o.clown ? 1 : 0, dark: .5 }); }, n: .5 }); c.save(); c.translate(820, 980); c.rotate(.25); fillRR(c, -60, -150, 120, 300, 24, '#14161B'); fillRR(c, -50, -136, 100, 272, 16, '#2A3A5A'); c.restore(); if (o.waves) { for (let k = 0; k < 3; k++) { const ph = (lt * 1.4 + k / 3) % 1; c.save(); c.globalAlpha = 1 - ph; c.strokeStyle = '#FFFFFF'; c.lineWidth = 6; c.beginPath(); c.arc(860, 900, 60 + ph * 120, -1.2, -.2); c.stroke(); c.restore(); } } }
// ===================== KLAUN: plenery =====================
// park nocą: alejka w perspektywie, latarnie (o.off = indeksy zgaszonych, o.flick = indeks mrugającej), ławki, drzewa, bloki w tle; o.klaun = {x,y,s,wave,balloon,grin,look}; o.prints, o.benchBalloon
function park(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#04060E'); sky.addColorStop(1, '#161C2C'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  // bloki w oddali z oknami
  for (const [bx, bw, bh] of [[-40, 360, 420], [360, 300, 360], [700, 420, 460]]) { const top = 860 - bh; fillRR(c, bx, top, bw, bh, 0, '#262B38'); for (let r = 0; r < Math.floor(bh / 46); r++) for (let q = 0; q < Math.floor(bw / 46); q++) { const lit = hash(r * 13 + q * 7 + bx) > .66; fillRR(c, bx + 14 + q * 46, top + 16 + r * 46, 22, 26, 2, lit ? (hash(r + q + bx) > .5 ? '#E8C070' : '#8AA8D8') : '#161A24'); } }
  // śnieżny trawnik
  c.fillStyle = '#C8D0DC'; c.fillRect(0, 860, W, H - 860); c.fillStyle = 'rgba(255,255,255,.35)'; for (let k = 0; k < 30; k++) ell(c, hash(k + 1) * W, 900 + hash(k + 2) * 1000, 60 + hash(k) * 80, 10, 'rgba(255,255,255,.25)');
  // alejka
  c.fillStyle = '#8A909C'; c.beginPath(); c.moveTo(500, 860); c.lineTo(580, 860); c.lineTo(980, H); c.lineTo(100, H); c.fill(); c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.moveTo(500, 860); c.lineTo(515, 860); c.lineTo(160, H); c.lineTo(100, H); c.fill(); c.beginPath(); c.moveTo(565, 860); c.lineTo(580, 860); c.lineTo(980, H); c.lineTo(920, H); c.fill();
  // drzewa nagie
  const tree = (x, y, s) => { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = '#141018'; c.lineCap = 'round'; c.lineWidth = 34; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -520); c.stroke(); c.lineWidth = 14; for (let k = 0; k < 7; k++) { const yy = -260 - k * 40, d = k % 2 ? 1 : -1; c.beginPath(); c.moveTo(0, yy); c.quadraticCurveTo(d * 80, yy - 60, d * (140 + k * 6), yy - 150); c.stroke(); } c.lineWidth = 6; for (let k = 0; k < 10; k++) { const d = k % 2 ? 1 : -1; c.beginPath(); c.moveTo(d * 60, -380 - k * 22); c.lineTo(d * 120, -470 - k * 24); c.stroke(); } c.fillStyle = 'rgba(240,244,250,.6)'; for (let k = 0; k < 5; k++) ell(c, (k % 2 ? 1 : -1) * (70 + k * 10), -330 - k * 50, 30, 7, 'rgba(240,244,250,.6)'); c.restore(); };
  tree(80, 1300, 1.2); tree(1000, 1380, 1.3); tree(300, 960, .55); tree(800, 980, .6); tree(460, 880, .3); tree(650, 885, .32);
  // latarnie wzdłuż alejki (para dla każdej głębokości)
  const L = [[400, 900, .35], [690, 905, .38], [290, 1060, .6], [800, 1070, .62], [140, 1400, 1.0], [960, 1420, 1.05]];
  L.forEach(([x, y, s], i) => { const off = (o.off || []).includes(i); let on = off ? 0 : 1; if (o.flick === i) on = o.flickOn ?? (Math.sin(lt * 31) * Math.sin(lt * 7) > 0 ? 1 : .1); c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -9, -560, 18, 560, 4, '#22242C'); fillRR(c, -50, -590, 100, 34, 12, '#22242C'); circ(c, 0, -556, 16, on > .5 ? '#FFE6B0' : '#3A3A40'); c.restore(); if (on > .5) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y - 556 * s, 4, x, y, 340 * s + 60); g.addColorStop(0, `rgba(255,210,140,${.5 * on})`); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x - 20 * s, y - 556 * s); c.lineTo(x - 260 * s, y + 20); c.lineTo(x + 260 * s, y + 20); c.lineTo(x + 20 * s, y - 556 * s); c.fill(); ell(c, x, y + 6, 240 * s, 40 * s, `rgba(255,220,160,${.18 * on})`); c.restore(); } });
  // ławki
  c.save(); c.translate(250, 1180); c.scale(.7, .7); bench(c, 0, 0); c.restore(); c.save(); c.translate(860, 1600); c.scale(1.1, 1.1); bench(c, 0, 0); c.restore();
  if (o.benchBalloon) { c.strokeStyle = '#E8E4DC'; c.lineWidth = 3; c.beginPath(); c.moveTo(980, 1490); c.quadraticCurveTo(1000, 1300, 960 + Math.sin(lt * 1.2) * 10, 1170); c.stroke(); balonik(c, lt, 960, 1060, .9); if (o.benchBalloon > 1) { c.save(); c.translate(960 + Math.sin(lt * 1.3) * 10, 1060 + Math.sin(lt * .9) * 8); c.rotate(-.08); c.font = "900 54px 'DejaVu Sans', sans-serif"; c.textAlign = 'center'; c.fillStyle = '#14080A'; c.fillText('KUBA', 0, 20); c.restore(); } }
  // kosz na śmieci
  fillRR(c, 700, 1180, 60, 90, 8, '#2A3A2A');
  // ślady wielkich butów
  if (o.prints) { for (let k = 0; k < 9; k++) { const y = 1900 - k * 110, x = 560 + (k % 2 ? 40 : -40) - k * 8, s = 1 - k * .07; c.fillStyle = 'rgba(40,46,60,.55)'; c.beginPath(); c.ellipse(x, y, 60 * s, 24 * s, (k % 2 ? .2 : -.2), 0, 7); c.fill(); } }
  if (o.klaun) { const k = o.klaun; c.save(); c.globalAlpha = k.a ?? 1; klaun(c, k.x, k.y, k.s, lt, k); c.restore(); }
  if (o.front) o.front(c, lt);
  snowfall(c, lt, 120, .85); NIGHT(c, o.dark ?? .4, o.lx ?? 540, o.ly ?? 1100, 700); }
// hala sportowa wieczorem
function hala(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#06080F'); sky.addColorStop(1, '#1A2030'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  fillRR(c, 40, 420, 1000, 900, 0, '#8A929E'); c.fillStyle = '#7A828E'; for (let k = 0; k < 12; k++) c.fillRect(40, 440 + k * 74, 1000, 6); c.fillStyle = '#5A6A8A'; c.beginPath(); c.moveTo(20, 420); c.quadraticCurveTo(540, 280, 1060, 420); c.fill();
  fillRR(c, 220, 500, 640, 110, 10, '#1E4AA0'); txt(c, 'HALA SPORTOWA', 540, 558, 60, '#FFFFFF', 900);
  for (let q = 0; q < 6; q++) fillRR(c, 90 + q * 160, 680, 110, 200, 4, '#E8D8A0');
  fillRR(c, 400, 980, 280, 340, 6, '#2A2E36'); fillRR(c, 410, 990, 125, 330, 2, '#E8D8A0'); fillRR(c, 545, 990, 125, 330, 2, '#E8D8A0'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 1300, 10, 540, 1400, 500); g.addColorStop(0, 'rgba(255,220,150,.4)'); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(0, 900, W, 900); c.restore();
  c.fillStyle = '#E8EEF4'; c.fillRect(0, 1320, W, 600); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < 8; k++) c.fillRect(k * 160, 1500, 80, 8);
  snowfall(c, lt, 120, .85); NIGHT(c, .25, 540, 1200, 700); }
// wnętrze nocnego sklepu: regały, lada, ekspedientka
function sklepIn(c, lt, o = {}) { c.fillStyle = '#E8E4D8'; c.fillRect(0, 0, W, H); for (let k = 0; k < 6; k++) fillRR(c, 40 + k * 170, 0, 6, 1100, 0, 'rgba(0,0,0,.05)'); fillRR(c, 0, 80, W, 30, 0, '#D0D8C8'); for (let k = 0; k < 4; k++) { const y = 260 + k * 210; fillRR(c, 40, y + 140, 1000, 18, 3, '#B8A47E'); for (let q = 0; q < 18; q++) fillRR(c, 50 + q * 55, y + 70 - (q % 3) * 10, 44, 70 + (q % 3) * 10, 4, ['#C0392B', '#2E86C1', '#F5C542', '#1E8449', '#8E44AD'][(q + k) % 5]); }
  for (let k = 0; k < 4; k++) { c.fillStyle = 'rgba(255,255,255,.9)'; c.fillRect(140 + k * 240, 40, 160, 20); }
  c.fillStyle = '#C8C0B0'; c.fillRect(0, 1180, W, 740); if (o.pani) toon(c, 760, 1500, .6, { kind: 'babcia', expr: o.paniExpr || 'fear', t: lt, look: -1, talk: o.talk, cloth: '#2A8A5A' });
  fillRR(c, 460, 1300, 660, 260, 10, '#6A4A30'); fillRR(c, 460, 1290, 660, 30, 8, '#8A6A48'); fillRR(c, 880, 1220, 140, 90, 8, '#1A1A1E'); fillRR(c, 890, 1228, 120, 60, 4, '#3AA07A');
  if (o.kids) { toon(c, 200, 1860, .62, { kind: 'kuba', home: false, expr: 'fear', t: lt, look: 1, tears: true }); toon(c, 400, 1880, .62, Object.assign({ expr: 'shock', t: lt, look: 1 }, BARTEK)); }
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(200,230,255,.08)'; c.fillRect(0, 0, W, H); c.restore(); }
const BARTEK = { kind: 'sasiad', cloth: '#C83A2A', hair: '#C86A2A' };
// ===================== MOMO: postać i telefon =====================
// głowa Momo (własny projekt): szara, wydłużona twarz, ogromne wyłupiaste oczy z małymi źrenicami, długie czarne strąki włosów, za szeroki cienki uśmiech
function momoHead(c, t, o = {}) { const look = o.look || 0, open = o.open ?? .3; c.save(); c.rotate(Math.sin(t * .7) * .03 + (o.tilt || 0));
  c.fillStyle = '#08080A'; c.beginPath(); c.moveTo(-170, -150); c.quadraticCurveTo(-230, 200, -210, 520); c.lineTo(-110, 520); c.lineTo(-130, 120); c.lineTo(130, 120); c.lineTo(110, 520); c.lineTo(210, 520); c.quadraticCurveTo(230, 200, 170, -150); c.quadraticCurveTo(0, -300, -170, -150); c.fill();
  const g = c.createRadialGradient(-30, -60, 20, 0, 0, 230); g.addColorStop(0, '#D8DCCF'); g.addColorStop(1, '#8E9688'); c.fillStyle = g; c.beginPath(); c.ellipse(0, 10, 140, 190, 0, 0, 7); c.fill();
  c.fillStyle = '#08080A'; c.beginPath(); c.moveTo(-150, -120); c.quadraticCurveTo(-10, -230, 20, -170); c.quadraticCurveTo(-80, -100, -128, 40); c.fill(); c.beginPath(); c.moveTo(150, -120); c.quadraticCurveTo(60, -200, 30, -170); c.quadraticCurveTo(100, -100, 126, 20); c.fill();
  // ogromne oczy
  for (const sx of [-1, 1]) { const ex = sx * 62, ey = -24; const rg = c.createRadialGradient(ex, ey, 10, ex, ey, 80); rg.addColorStop(0, 'rgba(30,20,20,.0)'); rg.addColorStop(1, 'rgba(40,30,30,.55)'); c.fillStyle = rg; c.beginPath(); c.arc(ex, ey, 80, 0, 7); c.fill(); const eg = c.createRadialGradient(ex - 10, ey - 12, 6, ex, ey, 56); eg.addColorStop(0, '#FFF8E0'); eg.addColorStop(1, '#D8C890'); c.fillStyle = eg; c.beginPath(); c.arc(ex, ey, 54, 0, 7); c.fill(); c.strokeStyle = 'rgba(180,40,40,.5)'; c.lineWidth = 2; for (let k = 0; k < 6; k++) { const a = k * 1.05; c.beginPath(); c.moveTo(ex + Math.cos(a) * 52, ey + Math.sin(a) * 52); c.lineTo(ex + Math.cos(a + .2) * 30, ey + Math.sin(a + .2) * 30); c.stroke(); } circ(c, ex + look * 14, ey, o.pupil || 9, '#050505'); if (o.glow) { c.save(); c.shadowColor = '#FFE070'; c.shadowBlur = 30; c.strokeStyle = 'rgba(255,230,120,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(ex, ey, 54, 0, 7); c.stroke(); c.restore(); } }
  // strąki włosów na twarzy (po bokach, na czole)
  c.fillStyle = '#060607'; c.beginPath(); c.moveTo(-160, -170); c.quadraticCurveTo(0, -250, 160, -170); c.lineTo(150, -110); c.quadraticCurveTo(60, -150, 20, -120); c.quadraticCurveTo(-30, -160, -150, -100); c.fill();
  for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 150, -140); c.quadraticCurveTo(sx * 118, 60, sx * 136, 300); c.lineTo(sx * 176, 300); c.quadraticCurveTo(sx * 170, 40, sx * 165, -140); c.fill(); c.beginPath(); c.moveTo(sx * 96, -120); c.quadraticCurveTo(sx * 70, -40, sx * 100, 60); c.lineTo(sx * 112, 50); c.quadraticCurveTo(sx * 92, -40, sx * 110, -120); c.fill(); }
  // nos: dwie szparki
  for (const sx of [-1, 1]) ell(c, sx * 10, 60, 4, 9, '#3A3A34');
  // za szeroki uśmiech
  c.strokeStyle = '#2A1214'; c.lineWidth = 6; c.beginPath(); c.moveTo(-130, 104); c.quadraticCurveTo(0, 150 + open * 20, 130, 104); c.stroke(); if (open > 0) { c.fillStyle = '#0A0304'; c.beginPath(); c.moveTo(-132, 102); c.quadraticCurveTo(0, 160 + open * 90, 132, 102); c.quadraticCurveTo(0, 128, -132, 102); c.fill(); c.fillStyle = '#C8C0A0'; for (let k = -6; k <= 6; k++) { const x = k * 19, y = 112 + (1 - Math.pow(k / 7, 2)) * 14; c.beginPath(); c.moveTo(x - 6, y); c.lineTo(x + 6, y); c.lineTo(x, y + 14); c.fill(); } } for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 130, 104); c.lineTo(sx * 144, 92); c.stroke(); }
  c.restore(); }
// mała ikonka-awatar
function momoAvatar(c, x, y, r) { c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.clip(); c.fillStyle = '#14141A'; c.fillRect(x - r, y - r, 2 * r, 2 * r); c.translate(x, y + r * .1); c.scale(r / 190, r / 190); momoHead(c, 0, {}); c.restore(); }
// komunikator na pełnym ekranie; msgs: [{w:'m'|'k', t: tekst, p: funkcja zdjęcia, at: czas pojawienia}], o.name, o.time, o.typing, o.shake, o.battery
function czat(c, lt, msgs, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); const sh = o.shake ? Math.sin(lt * 80) * o.shake : 0; c.save(); c.translate(540 + sh, 960); c.rotate(-.02);
  c.shadowColor = 'rgba(120,160,255,.35)'; c.shadowBlur = 90; fillRR(c, -360, -640, 720, 1280, 80, '#1A1C22'); c.shadowColor = 'transparent'; fillRR(c, -334, -614, 668, 1228, 60, '#0F1117');
  // pasek górny
  txt(c, o.time || '03:03', -250, -570, 30, '#FFFFFF', 800); fillRR(c, 200, -586, 70, 32, 8, (o.battery ?? 40) < 10 ? '#FF3B30' : '#3A3E48'); txt(c, (o.battery ?? 40) + '%', 235, -570, 22, '#FFFFFF', 900);
  fillRR(c, -334, -540, 668, 120, 0, '#171A22'); if (o.unknown) { circ(c, -250, -480, 40, '#5A5E66'); txt(c, '?', -250, -478, 44, '#FFFFFF', 900); } else momoAvatar(c, -250, -480, 40); txt(c, o.name || 'Nieznany numer', -190, -494, 34, '#FFFFFF', 900, 'left'); txt(c, o.sub || 'online', -190, -452, 24, '#5AC86A', 700, 'left');
  let y = -380; msgs.forEach((m) => { const a = clamp((lt - (m.at || 0)) / .25); const hh = m.p ? 380 : 40 + m.t.split('\n').length * 46; if (a > 0) { c.save(); c.globalAlpha = a; const me = m.w === 'k'; const bw = m.p ? 440 : Math.min(520, Math.max(...m.t.split('\n').map(l => l.length)) * 22 + 70); const bx = me ? 300 - bw : -300; fillRR(c, bx, y, bw, hh, 28, me ? '#2A6AE0' : '#2A2D36'); if (m.p) { c.save(); c.beginPath(); rr(c, bx + 14, y + 14, bw - 28, hh - 28, 18); c.clip(); m.p(c, bx + 14, y + 14, bw - 28, hh - 28, lt); c.restore(); } else m.t.split('\n').forEach((l, j) => txt(c, l, bx + 30, y + 44 + j * 46, 34, '#FFFFFF', 800, 'left')); c.restore(); } y += hh + 26; });
  if (o.typing) { fillRR(c, -300, y, 140, 70, 30, '#2A2D36'); for (let k = 0; k < 3; k++) circ(c, -264 + k * 34, y + 35, 10, `rgba(255,255,255,${.3 + .7 * Math.max(0, Math.sin(lt * 8 - k))})`); }
  // pole pisania
  fillRR(c, -310, 470, 520, 80, 40, '#1E2028'); txt(c, o.draft || 'Wiadomość…', -270, 510, 28, o.draft ? '#FFFFFF' : '#6A6E78', 700, 'left'); circ(c, 260, 510, 40, '#2A6AE0');
  c.restore(); if (o.vignette !== false) NIGHT(c, .4, 540, 960, 760); }
// zdjęcie: blok nocą, jedno zapalone okno (okno Kuby)
function fotoBlok(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.fillStyle = '#05070E'; c.fillRect(0, 0, w, h); fillRR(c, w * .1, h * .18, w * .8, h * .82, 0, '#5A5E68'); for (let r = 0; r < 7; r++) for (let q = 0; q < 6; q++) { const lit = r === 3 && q === 2; fillRR(c, w * .14 + q * w * .12, h * .24 + r * h * .1, w * .07, h * .06, 2, lit ? '#F5C878' : '#141824'); } c.strokeStyle = '#FF2A35'; c.lineWidth = 5; c.beginPath(); c.arc(w * .14 + 2 * w * .12 + w * .035, h * .24 + 3 * h * .1 + h * .03, 26, 0, 7); c.stroke(); c.fillStyle = 'rgba(255,255,255,.06)'; c.fillRect(0, 0, w, h); for (let k = 0; k < 40; k++) circ(c, hash(k) * w, hash(k + 5) * h, 1.5, 'rgba(255,255,255,.25)'); c.restore(); }
// zdjęcie: mama i Kuba śpią, zrobione z wnętrza pokoju (z góry, flesz)
function fotoSpia(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.fillStyle = '#20242E'; c.fillRect(0, 0, w, h); fillRR(c, w * .08, h * .2, w * .84, h * .75, 14, '#C8C0B0'); fillRR(c, w * .1, h * .22, w * .8, h * .2, 10, '#F0ECE4'); fillRR(c, w * .1, h * .45, w * .8, h * .5, 10, '#8A6AA8'); c.save(); c.translate(w * .32, h * .33); c.scale(.16, .16); toonHead(c, { kind: 'mama', expr: 'tired', t: 0 }, toonPal({ kind: 'mama' })); c.restore(); c.save(); c.translate(w * .66, h * .34); c.scale(.15, .15); toonHead(c, { kind: 'kuba', expr: 'tired', t: 0 }, toonPal({ kind: 'kuba' })); c.restore(); const g = c.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w * .7); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(0,0,0,.55)'); c.fillStyle = g; c.fillRect(0, 0, w, h); c.restore(); }
// połączenie wideo: twarz Momo na ekranie dzwoniącego telefonu
function dzwoni(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); const sh = Math.sin(lt * 70) * (o.shake ?? 8); c.save(); c.translate(540 + sh, 960); c.rotate(-.02); fillRR(c, -360, -640, 720, 1280, 80, '#1A1C22'); c.save(); c.beginPath(); rr(c, -334, -614, 668, 1228, 60); c.clip(); c.fillStyle = '#0A0B0E'; c.fillRect(-334, -614, 668, 1228); c.save(); c.translate(0, -120); c.scale(1.55, 1.55); momoHead(c, lt, { glow: true, open: o.open || 0 }); c.restore(); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-334, -614, 668, 1228); txt(c, 'MOMO', 0, -500, 64, '#FFFFFF', 900); txt(c, 'połączenie wideo…', 0, -440, 30, '#C8CCD4', 700); for (const [bx, col] of [[-150, '#FF3B30'], [150, '#34C759']]) circ(c, bx, 460, 70, col); c.restore(); c.restore(); for (let k = 0; k < 3; k++) { const ph = (lt * 1.3 + k / 3) % 1; c.save(); c.globalAlpha = 1 - ph; c.strokeStyle = '#FFFFFF'; c.lineWidth = 6; rr(c, 180 - ph * 60, 320 - ph * 60, 720 + ph * 120, 1280 + ph * 120, 90); c.stroke(); c.restore(); } NIGHT(c, .35, 540, 960, 760); }
function pokojBartka(c, lt, o = {}) { const on = o.light ?? 0; c.fillStyle = '#3A4A6A'; c.fillRect(0, 0, W, H); for (let k = 0; k < 18; k++) { c.fillStyle = 'rgba(255,255,255,.04)'; c.fillRect(k * 60, 0, 24, 1300); }
  fillRR(c, 660, 160, 340, 420, 8, '#E8E4DC'); c.fillStyle = '#08101E'; c.fillRect(680, 180, 300, 380); circ(c, 900, 260, 34, '#EDE8D0'); for (let k = 0; k < 10; k++) circ(c, 690 + hash(k) * 280, 200 + hash(k + 3) * 340, 2, '#FFFFFF'); fillRR(c, 820, 180, 12, 380, 2, '#E8E4DC'); c.fillStyle = 'rgba(60,90,160,.6)'; c.beginPath(); c.moveTo(650, 150); c.quadraticCurveTo(700, 380, 670, 600); c.lineTo(640, 600); c.lineTo(640, 150); c.fill();
  for (const [x, y, col, t] of [[120, 220, '#D8263A', 'GAME'], [330, 260, '#2A8ACA', 'SPACE']]) { fillRR(c, x, y, 170, 230, 6, col); txt(c, t, x + 85, y + 200, 28, '#FFFFFF', 900); circ(c, x + 85, y + 100, 50, 'rgba(255,255,255,.3)'); }
  fillRR(c, 40, 600, 420, 30, 6, '#5A3A28'); fillRR(c, 40, 880, 420, 30, 6, '#5A3A28'); for (const x of [40, 430]) fillRR(c, x, 560, 30, 720, 6, '#5A3A28'); fillRR(c, 70, 540, 360, 70, 20, '#D8D2C0'); fillRR(c, 70, 820, 360, 70, 20, '#3A7A5A');
  c.fillStyle = '#5A4A3A'; c.fillRect(0, 1300, W, 620); for (let k = 0; k < 10; k++) { c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, 1300 + k * 62, W, 3); } fillRR(c, 80, 1400, 920, 420, 40, '#8A2A3A'); c.strokeStyle = '#E8C060'; c.lineWidth = 6; c.beginPath(); rr(c, 110, 1430, 860, 360, 30); c.stroke();
  for (const [x, y, col] of [[40, 1560, '#2A6AB0'], [860, 1520, '#3AA06A'], [700, 1750, '#E8A020']]) { fillRR(c, x, y, 200, 340, 70, col); fillRR(c, x + 20, y + 10, 160, 80, 30, 'rgba(255,255,255,.25)'); }
  c.save(); c.translate(940, 1360); c.rotate(.3); fillRR(c, -50, -70, 100, 140, 14, '#F2C21A'); txt(c, 'CHIPSY', 0, 0, 20, '#C81E28', 900); c.restore(); fillRR(c, 520, 1240, 200, 60, 10, '#1A1A1E');
  if (on) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,230,180,.15)'; c.fillRect(0, 0, W, H); c.restore(); }
  if (o.candles !== false) candles(c, lt, o.candlesOut || 0, 1); NIGHT(c, on ? .2 : (o.dark ?? .55), 540, 1300, 700); }
function candles(c, lt, out = 0, a = 1) { const P = [[200, 1480], [880, 1480], [200, 1760], [880, 1760]]; P.forEach(([x, y], i) => { fillRR(c, x - 18, y - 70, 36, 90, 8, '#F2EEDF'); if (i >= out) { const f = Math.sin(lt * 13 + i) * 3; c.fillStyle = '#FFB830'; c.beginPath(); c.ellipse(x + f * .3, y - 86, 9, 20, 0, 0, 7); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(40px)'; c.fillStyle = `rgba(255,170,80,${.35 * a})`; c.beginPath(); c.arc(x, y - 90, 220, 0, 7); c.fill(); c.restore(); } else { for (let q = 0; q < 3; q++) { const ph = (lt * .6 + q / 3) % 1; c.fillStyle = `rgba(200,200,200,${.35 * (1 - ph)})`; c.beginPath(); c.arc(x + Math.sin(ph * 6 + q) * 12, y - 90 - ph * 200, 8 + ph * 20, 0, 7); c.fill(); } } }); }

// ===================== MOMO: kolonie w górach =====================
// ośrodek kolonijny nocą: drewniany budynek, góry, las, śnieg; o.lit = indeks zapalonego okna (lub -1), o.photo (ziarno zdjęcia)
function osrodek(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1000); sky.addColorStop(0, '#03050C'); sky.addColorStop(1, '#1A2236'); c.fillStyle = sky; c.fillRect(0, 0, W, H); for (let k = 0; k < 60; k++) circ(c, hash(k) * W, hash(k + 3) * 600, 1.6, 'rgba(255,255,255,.6)');
  c.fillStyle = '#2A3248'; c.beginPath(); c.moveTo(0, 760); c.lineTo(260, 420); c.lineTo(520, 700); c.lineTo(760, 380); c.lineTo(1080, 720); c.lineTo(1080, 1000); c.lineTo(0, 1000); c.fill(); c.fillStyle = '#E8EEF6'; for (const [x, y] of [[260, 420], [760, 380]]) { c.beginPath(); c.moveTo(x, y); c.lineTo(x - 70, y + 90); c.lineTo(x + 70, y + 90); c.fill(); }
  const pine = (x, y, s, col) => { c.fillStyle = col; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x, y - 300 * s + k * 60 * s); c.lineTo(x - (70 + k * 30) * s, y - 120 * s + k * 40 * s); c.lineTo(x + (70 + k * 30) * s, y - 120 * s + k * 40 * s); c.fill(); } c.fillStyle = 'rgba(240,246,255,.7)'; c.beginPath(); c.moveTo(x, y - 300 * s); c.lineTo(x - 30 * s, y - 240 * s); c.lineTo(x + 30 * s, y - 240 * s); c.fill(); };
  for (let k = 0; k < 14; k++) pine(hash(k + 20) * W, 980 + hash(k + 21) * 40, .8 + hash(k) * .4, '#0C1420');
  // budynek
  fillRR(c, 120, 820, 840, 560, 0, '#5A3E28'); c.fillStyle = 'rgba(0,0,0,.18)'; for (let k = 0; k < 14; k++) c.fillRect(120, 830 + k * 40, 840, 4); c.fillStyle = '#2A2028'; c.beginPath(); c.moveTo(80, 830); c.lineTo(540, 600); c.lineTo(1000, 830); c.fill(); c.fillStyle = '#E8EEF6'; c.beginPath(); c.moveTo(100, 830); c.lineTo(540, 610); c.lineTo(980, 830); c.lineTo(960, 840); c.lineTo(540, 640); c.lineTo(120, 840); c.fill();
  fillRR(c, 300, 870, 480, 70, 8, '#E8E0C8'); txt(c, 'OŚRODEK „SOSENKA”', 540, 906, 42, '#3A2A1A', 900);
  let n = 0; for (let r = 0; r < 2; r++) for (let q = 0; q < 6; q++) { const wx = 170 + q * 130, wy = 980 + r * 170; const lit = o.lit === n || (o.lit === undefined && hash(n + 4) > .5); fillRR(c, wx, wy, 90, 110, 4, lit ? '#F5C878' : '#121722'); c.strokeStyle = '#E8E0C8'; c.lineWidth = 6; c.strokeRect(wx, wy, 90, 110); c.beginPath(); c.moveTo(wx + 45, wy); c.lineTo(wx + 45, wy + 110); c.stroke(); if (lit && o.lit === n) { c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(18px)'; c.fillStyle = 'rgba(255,210,130,.5)'; c.fillRect(wx - 20, wy - 20, 130, 150); c.restore(); } n++; }
  fillRR(c, 490, 1250, 100, 130, 6, '#3A2A1A'); c.fillStyle = '#E8EEF4'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 30; k++) ell(c, hash(k + 40) * W, 1400 + hash(k + 41) * 500, 60, 10, 'rgba(255,255,255,.4)');
  for (let k = 0; k < 4; k++) pine(k < 2 ? 40 + k * 90 : 960 + (k - 2) * 90, 1560 + k * 30, 1.6, '#08101A');
  snowfall(c, lt, 120, .85); }
// widok z okna pokoju: las w śniegu, między drzewami świeci telefon
function oknoLas(c, lt, o = {}) { c.fillStyle = '#050810'; c.fillRect(0, 0, W, H); c.fillStyle = '#C8D2E0'; c.fillRect(0, 1200, W, 720); for (let k = 0; k < 22; k++) { const x = hash(k + 7) * W, y = 1150 + hash(k + 8) * 400, s = .7 + hash(k) * .8; c.fillStyle = '#060A12'; c.fillRect(x - 12 * s, y - 700 * s, 24 * s, 700 * s); for (let q = 0; q < 4; q++) { c.beginPath(); c.moveTo(x, y - 760 * s + q * 120 * s); c.lineTo(x - (90 + q * 40) * s, y - 520 * s + q * 110 * s); c.lineTo(x + (90 + q * 40) * s, y - 520 * s + q * 110 * s); c.fill(); } }
  if (o.phone) { const [px, py] = o.phone; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(px, py, 2, px, py, 120); g.addColorStop(0, 'rgba(170,200,255,.95)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(px - 140, py - 140, 280, 280); c.restore(); fillRR(c, px - 9, py - 16, 18, 32, 3, '#E0ECFF'); if (o.figure) { c.fillStyle = 'rgba(0,0,0,.85)'; c.beginPath(); c.ellipse(px, py - 70, 30, 40, 0, 0, 7); c.fill(); c.fillRect(px - 34, py - 40, 68, 180); } }
  snowfall(c, lt, 90, .7); c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(0, 0, W, H);
  c.fillStyle = '#3A2A1C'; c.fillRect(0, 0, W, 130); c.fillRect(0, 1790, W, 130); c.fillRect(0, 0, 90, H); c.fillRect(W - 90, 0, 90, H); c.strokeStyle = '#6A4A2C'; c.lineWidth = 34; c.strokeRect(105, 145, W - 210, 1630); c.beginPath(); c.moveTo(540, 145); c.lineTo(540, 1775); c.stroke(); c.fillStyle = 'rgba(230,240,255,.4)'; for (let k = 0; k < 14; k++) { c.beginPath(); c.arc(120 + hash(k + 60) * 840, 1760, 30 + hash(k) * 40, Math.PI, 0); c.fill(); } }
// stary telewizor kineskopowy na szafce w pokoju (włącza się sam)
function telewizor(c, lt, o = {}) { pokojBartka(c, lt, { light: 0, candles: false, dark: .8 }); c.save(); c.translate(540, 1000); fillRR(c, -330, 160, 660, 340, 10, '#4A3424'); fillRR(c, -300, -260, 600, 440, 40, '#2A2A2E'); fillRR(c, -270, -230, 430, 380, 60, '#0A0B0C'); if (o.on) { c.save(); c.beginPath(); rr(c, -270, -230, 430, 380, 60); c.clip(); c.fillStyle = '#1A1E1A'; c.fillRect(-270, -230, 430, 380); for (let k = 0; k < 400; k++) circ(c, -270 + hash(k + Math.floor(lt * 20)) * 430, -230 + hash(k * 3 + Math.floor(lt * 20)) * 380, 2, `rgba(255,255,255,${.15 + hash(k) * .3})`); if (o.face) { c.save(); c.translate(-55, -10); c.scale(.85, .85); momoHead(c, lt, { glow: true, open: .4 }); c.restore(); } c.fillStyle = 'rgba(0,0,0,.25)'; for (let y = -230; y < 150; y += 6) c.fillRect(-270, y, 430, 2); c.restore(); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(-55, -40, 10, -55, -40, 700); g.addColorStop(0, 'rgba(180,220,200,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(-1000, -1000, 2000, 2000); c.restore(); } for (let k = 0; k < 2; k++) circ(c, 230, -150 + k * 90, 26, '#5A5A60'); c.strokeStyle = '#2A2A2E'; c.lineWidth = 8; c.beginPath(); c.moveTo(-60, -260); c.lineTo(-160, -440); c.moveTo(60, -260); c.lineTo(160, -440); c.stroke(); c.restore(); }
// zdjęcie: ośrodek nocą, zapalone jedno okno
function fotoOsrodek(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.scale(w / 1080, h / 1920); c.translate(0, -300); osrodek(c, lt, { lit: 8 }); c.restore(); c.save(); c.translate(x, y); c.strokeStyle = '#FF2A35'; c.lineWidth = 5; const wx = (170 + 2 * 130 + 45) * w / 1080, wy = (980 + 170 + 55 - 300) * h / 1920; c.beginPath(); c.arc(wx, wy, 34 * w / 440, 0, 7); c.stroke(); c.fillStyle = 'rgba(255,255,255,.05)'; c.fillRect(0, 0, w, h); c.restore(); }
// zdjęcie: dzieci śpią na piętrowych łóżkach, zrobione z wnętrza pokoju
function fotoDorm(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.scale(w / 1080, h / 1920); pokojBartka(c, 0, { light: 0, candles: false, dark: .3 }); for (const [hx, hy, k] of [[160, 510, 'kuba'], [330, 790, 'sasiad'], [700, 1500, 'zosia']]) { c.save(); c.translate(hx, hy); c.scale(.32, .32); toonHead(c, { kind: k, expr: 'tired', t: 0 }, toonPal({ kind: k })); c.restore(); } const g = c.createRadialGradient(540, 900, 50, 540, 900, 900); g.addColorStop(0, 'rgba(255,255,255,.2)'); g.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); c.restore(); }
// ===================== GRA: nowe osiedle i mieszkanie =====================
// nowy blok: biało-grafitowa elewacja, drewniane wstawki, szklane balkony, plac zabaw, parking; o.mark (indeks okna Kuby), o.day
function nowyBlok(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, o.day ? '#6A8AB8' : '#0A1024'); sky.addColorStop(1, o.day ? '#C8D8E8' : '#2A3456'); c.fillStyle = sky; c.fillRect(0, 0, W, H); if (!o.day) for (let k = 0; k < 50; k++) circ(c, hash(k) * W, hash(k + 3) * 500, 1.5, 'rgba(255,255,255,.5)');
  // dalsze bloki
  for (const [bx, bw, bh, col] of [[-60, 300, 520, '#3A4260'], [820, 320, 600, '#343C58']]) { fillRR(c, bx, 1160 - bh, bw, bh, 0, o.day ? '#B8C0CC' : col); for (let r = 0; r < 8; r++) for (let q = 0; q < 4; q++) fillRR(c, bx + 24 + q * 70, 1160 - bh + 30 + r * 60, 40, 34, 2, hash(r * 9 + q + bx) > .55 ? '#F2D08A' : (o.day ? '#8A9AB0' : '#1A2036')); }
  // główny budynek
  const X = 150, Y = 380, BW = 780, BH = 780; fillRR(c, X, Y, BW, BH, 0, o.day ? '#F2F2F0' : '#D8DCE2'); fillRR(c, X, Y, 230, BH, 0, o.day ? '#4A4E56' : '#3A3E48'); fillRR(c, X + BW - 120, Y, 120, BH, 0, '#B07A4A'); c.fillStyle = 'rgba(0,0,0,.06)'; for (let k = 0; k < 30; k++) c.fillRect(X + BW - 120 + k * 4, Y, 1, BH);
  fillRR(c, X - 20, Y - 30, BW + 40, 34, 4, '#2A2E36');
  let n = 0; for (let r = 0; r < 6; r++) for (let q = 0; q < 4; q++) { const wx = X + 30 + q * 150, wy = Y + 40 + r * 120; const lit = o.mark === n || (!o.day && hash(n * 3 + 7) > .5); const g = c.createLinearGradient(wx, wy, wx, wy + 90); g.addColorStop(0, lit ? '#FFE2A0' : (o.day ? '#9AB8D8' : '#1A2238')); g.addColorStop(1, lit ? '#F2B860' : (o.day ? '#6A88B0' : '#121A2C')); fillRR(c, wx, wy, q === 0 ? 150 : 120, 90, 2, g); c.strokeStyle = '#2A2E36'; c.lineWidth = 4; c.strokeRect(wx, wy, q === 0 ? 150 : 120, 90); if (q > 0 && r < 5) { c.fillStyle = 'rgba(180,210,230,.35)'; c.fillRect(wx - 6, wy + 70, 132, 44); c.strokeStyle = 'rgba(220,235,245,.8)'; c.lineWidth = 3; c.strokeRect(wx - 6, wy + 70, 132, 44); } if (lit && o.mark === n) { c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(18px)'; c.fillStyle = 'rgba(255,210,130,.5)'; c.fillRect(wx - 20, wy - 20, 160, 130); c.restore(); } n++; }
  // wejście
  fillRR(c, X + 300, Y + BH - 160, 200, 160, 4, '#2A2E36'); fillRR(c, X + 312, Y + BH - 150, 176, 150, 2, o.day ? '#8AA8C8' : '#F2D8A0'); fillRR(c, X + 280, Y + BH - 190, 240, 30, 4, '#2A2E36'); fillRR(c, X + 530, Y + BH - 150, 60, 40, 6, '#1E1E22'); txt(c, '7A', X + 560, Y + BH - 130, 26, '#FFFFFF', 900);
  // teren: trawa, chodnik, drzewka, plac zabaw, parking
  c.fillStyle = o.day ? '#8AB870' : '#22342A'; c.fillRect(0, 1160, W, 760); c.fillStyle = o.day ? '#D8D4CC' : '#4A4C52'; c.beginPath(); c.moveTo(X + 300, 1160); c.lineTo(X + 500, 1160); c.lineTo(760, H); c.lineTo(320, H); c.fill();
  for (const tx of [80, 1000]) { fillRR(c, tx - 8, 1180, 16, 200, 4, '#4A3A2A'); c.fillStyle = o.day ? '#5A9A4A' : '#1A3A26'; c.beginPath(); c.arc(tx, 1160, 90, 0, 7); c.fill(); }
  c.strokeStyle = '#E86A3A'; c.lineWidth = 10; c.beginPath(); c.moveTo(80, 1520); c.lineTo(130, 1380); c.lineTo(180, 1520); c.moveTo(105, 1450); c.lineTo(155, 1450); c.stroke(); fillRR(c, 60, 1530, 140, 20, 6, '#3AA0D8'); c.strokeStyle = '#F2C21A'; c.lineWidth = 8; c.beginPath(); c.moveTo(220, 1520); c.quadraticCurveTo(260, 1420, 300, 1420); c.stroke();
  for (const [cx, col] of [[860, '#C8C8CC'], [1010, '#2A4A7A']]) { fillRR(c, cx - 90, 1600, 180, 70, 24, col); fillRR(c, cx - 60, 1560, 120, 50, 18, col); c.fillStyle = 'rgba(160,200,230,.6)'; c.fillRect(cx - 50, 1568, 100, 34); circ(c, cx - 55, 1675, 20, '#111'); circ(c, cx + 55, 1675, 20, '#111'); }
  for (const lx of [300, 780]) { fillRR(c, lx - 5, 1200, 10, 260, 3, '#2A2A30'); fillRR(c, lx - 40, 1196, 80, 10, 4, '#2A2A30'); if (!o.day) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(lx, 1210, 4, lx, 1400, 260); lg.addColorStop(0, 'rgba(255,240,200,.4)'); lg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = lg; c.fillRect(lx - 260, 1200, 520, 400); c.restore(); } }
  if (!o.day) NIGHT(c, o.dark ?? .3, 540, 900, 760); }
// zdjęcie nowego bloku z zaznaczonym oknem
function fotoNowyBlok(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.scale(w / 1080, h / 1920); c.translate(0, -150); nowyBlok(c, lt, { mark: 9, dark: .45 }); c.restore(); c.save(); c.translate(x, y); const wx = (150 + 30 + 1 * 150 + 60) * w / 1080, wy = (380 + 40 + 2 * 120 + 45 - 150) * h / 1920; c.strokeStyle = '#FF2A35'; c.lineWidth = 5; c.beginPath(); c.arc(wx, wy, 26 * w / 440 + 10, 0, 7); c.stroke(); c.restore(); }
// nowoczesny pokój Kuby: szare ściany + granatowa ściana, LED, biurko z monitorem, fotel, łóżko, okno na miasto
function pokojNowy(c, lt, o = {}) { c.fillStyle = '#C8CCD2'; c.fillRect(0, 0, W, 1380); fillRR(c, 0, 0, 420, 1380, 0, '#2A3456'); c.fillStyle = '#8A7058'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, 1380 + k * 60, W, 3); }
  // okno z widokiem na miasto
  fillRR(c, 520, 160, 480, 640, 6, '#E8ECF0'); c.save(); c.beginPath(); c.rect(536, 176, 448, 608); c.clip(); const sk = c.createLinearGradient(0, 176, 0, 784); sk.addColorStop(0, '#0A1024'); sk.addColorStop(1, '#2A3456'); c.fillStyle = sk; c.fillRect(536, 176, 448, 608); for (let k = 0; k < 7; k++) { const bx = 536 + k * 70, bh = 180 + hash(k + 2) * 260; fillRR(c, bx, 784 - bh, 60, bh, 0, '#1A2036'); for (let r = 0; r < 8; r++) circ(c, bx + 15 + (r % 2) * 28, 800 - bh + r * 30, 5, hash(k * 7 + r) > .5 ? '#F2D08A' : '#2A3050'); } c.restore(); fillRR(c, 756, 176, 8, 608, 2, '#E8ECF0'); for (const sx of [0, 1]) { c.fillStyle = '#5A6478'; c.fillRect(490 + sx * 500, 130, 50, 700); }
  // LED nad biurkiem
  const led = `hsl(${(lt * 30) % 360}, 80%, 60%)`; fillRR(c, 40, 760, 360, 8, 4, led); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createLinearGradient(0, 760, 0, 1100); lg.addColorStop(0, 'rgba(160,90,255,.35)'); lg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = lg; c.fillRect(30, 760, 380, 340); c.restore();
  // biurko, monitor, fotel
  fillRR(c, 30, 1080, 400, 26, 6, '#2A2A30'); for (const lx of [50, 400]) fillRR(c, lx, 1100, 14, 260, 4, '#1A1A1E'); fillRR(c, 90, 860, 280, 180, 10, '#0E0E12'); fillRR(c, 100, 870, 260, 160, 6, o.screen || '#1A2A4A'); fillRR(c, 215, 1040, 30, 40, 4, '#1A1A1E'); fillRR(c, 150, 1180, 180, 240, 30, '#1A1A1E'); fillRR(c, 170, 1100, 140, 140, 30, '#C81E28');
  // półka z figurkami, roślina
  fillRR(c, 60, 560, 300, 14, 4, '#B07A4A'); for (let k = 0; k < 5; k++) fillRR(c, 80 + k * 56, 500, 36, 60, 8, ['#E86A3A', '#3AA0D8', '#F2C21A', '#7AC85A', '#E06A9A'][k]);
  fillRR(c, 930, 1240, 90, 120, 14, '#E8E4DC'); c.fillStyle = '#3A7A4A'; for (let k = 0; k < 7; k++) { c.beginPath(); c.ellipse(975 + Math.cos(k) * 40, 1180 - k * 14, 20, 60, k * .4 - 1.2, 0, 7); c.fill(); }
  // łóżko
  fillRR(c, 480, 1180, 560, 260, 20, '#4A4E58'); fillRR(c, 500, 1150, 520, 160, 30, '#D8DCE2'); fillRR(c, 520, 1120, 180, 70, 26, '#FFFFFF'); fillRR(c, 500, 1240, 520, 160, 30, '#5A6478');
  // dywan okrągły
  ell(c, 540, 1660, 380, 110, '#A8B0BC'); ell(c, 540, 1660, 300, 80, '#B8C0CC');
  NIGHT(c, o.dark ?? .2, o.lx ?? 700, o.ly ?? 900, 800); }
// otwarta kuchnia z wyspą
function kuchniaNowa(c, lt, o = {}) { c.fillStyle = '#ECEAE6'; c.fillRect(0, 0, W, 1380); c.fillStyle = '#B8A890'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 8; k++) { c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(k * 140, 1380, 3, 540); }
  fillRR(c, 0, 300, 600, 300, 0, '#FFFFFF'); for (let k = 0; k < 4; k++) { c.strokeStyle = 'rgba(0,0,0,.08)'; c.lineWidth = 3; c.strokeRect(k * 150, 300, 150, 300); fillRR(c, k * 150 + 60, 560, 30, 8, 3, '#2A2A30'); } fillRR(c, 0, 820, 600, 400, 0, '#FFFFFF'); fillRR(c, 0, 800, 620, 26, 4, '#3A3A40'); for (let k = 0; k < 4; k++) { c.strokeStyle = 'rgba(0,0,0,.08)'; c.strokeRect(k * 150, 830, 150, 380); } c.fillStyle = '#D8D4CC'; c.fillRect(0, 600, 600, 200); for (let x = 0; x < 600; x += 60) for (let y = 600; y < 800; y += 30) { c.strokeStyle = 'rgba(0,0,0,.05)'; c.strokeRect(x + ((y / 30) % 2) * 30, y, 60, 30); }
  fillRR(c, 640, 260, 360, 520, 6, '#E8ECF0'); const sk = c.createLinearGradient(0, 276, 0, 760); sk.addColorStop(0, o.night ? '#0A1024' : '#9AC0E8'); sk.addColorStop(1, o.night ? '#2A3456' : '#DCE8F4'); c.fillStyle = sk; c.fillRect(656, 276, 328, 488); fillRR(c, 816, 276, 8, 488, 2, '#E8ECF0');
  fillRR(c, 860, 820, 200, 560, 10, '#D8DCE0'); fillRR(c, 860, 1080, 200, 6, 2, '#B8BCC0'); fillRR(c, 1030, 900, 10, 120, 4, '#8A8E94');
  fillRR(c, 200, 1220, 640, 220, 12, '#B07A4A'); fillRR(c, 180, 1200, 680, 30, 8, '#F2F0EC'); for (const sx of [300, 540, 760]) { fillRR(c, sx - 40, 1440, 80, 24, 8, '#2A2A30'); fillRR(c, sx - 6, 1460, 12, 160, 3, '#2A2A30'); }
  for (const lx of [340, 540, 740]) { c.strokeStyle = '#2A2A30'; c.lineWidth = 3; c.beginPath(); c.moveTo(lx, 0); c.lineTo(lx, 900); c.stroke(); c.fillStyle = '#2A2A30'; c.beginPath(); c.moveTo(lx - 50, 960); c.lineTo(lx + 50, 960); c.lineTo(lx + 30, 900); c.lineTo(lx - 30, 900); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(lx, 970, 4, lx, 1150, 260); g.addColorStop(0, 'rgba(255,220,160,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(lx - 260, 960, 520, 400); c.restore(); }
  fillRR(c, 420, 1150, 120, 60, 10, '#3A7A4A'); circ(c, 640, 1170, 30, '#E8A020'); circ(c, 690, 1180, 26, '#C81E28');
  if (o.night) { c.fillStyle = 'rgba(0,0,20,.3)'; c.fillRect(0, 0, W, H); } }
// sypialnia mamy: łóżko z tapicerowanym zagłówkiem, lampki, szafa z lustrem; o.mamaInBed
function sypialniaNowa(c, lt, o = {}) { c.fillStyle = '#D8D0C8'; c.fillRect(0, 0, W, 1380); fillRR(c, 0, 0, W, 1380, 0, 'rgba(140,110,90,.15)'); c.fillStyle = '#9A8068'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, 1380 + k * 60, W, 3); }
  fillRR(c, 700, 200, 360, 1180, 6, '#E8E2DA'); fillRR(c, 720, 220, 160, 1140, 4, '#B8C8D4'); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.moveTo(740, 240); c.lineTo(790, 240); c.lineTo(740, 600); c.fill();
  fillRR(c, 80, 760, 560, 300, 40, '#6A7A8A'); for (let k = 0; k < 4; k++) fillRR(c, 100 + k * 132, 780, 120, 260, 30, '#7A8A9A'); fillRR(c, 40, 1040, 640, 360, 30, '#F2EEE8'); fillRR(c, 40, 1180, 640, 220, 30, '#A88AA8');
  if (o.mamaInBed) { c.save(); c.translate(240, 1080); c.scale(.38, .38); toonHead(c, { kind: 'mama', expr: o.mamaExpr || 'tired', t: lt }, toonPal({ kind: 'mama' })); c.restore(); }
  for (const nx of [-10, 640]) { fillRR(c, nx, 1060, 110, 140, 8, '#B07A4A'); fillRR(c, nx + 40, 980, 30, 80, 4, '#2A2A30'); c.fillStyle = '#F2E8D0'; c.beginPath(); c.moveTo(nx + 15, 980); c.lineTo(nx + 95, 980); c.lineTo(nx + 80, 920); c.lineTo(nx + 30, 920); c.fill(); }
  fillRR(c, 260, 260, 260, 340, 4, '#E8ECF0'); c.fillStyle = '#0A1024'; c.fillRect(272, 272, 236, 316); circ(c, 440, 340, 24, '#EDE8D0');
  NIGHT(c, o.dark ?? .4, 400, 1000, 760); }
// ===================== PAN BEZ TWARZY: postać =====================
// bardzo wysoki, chudy, w długim grafitowym płaszczu; gładka blada głowa bez rysów; długie ręce i palce; o.a, o.tilt, o.reach
function bezTwarzy(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 130, 18, 'rgba(0,0,0,.4)');
  for (const sx of [-1, 1]) { fillRR(c, sx * 34 - 15, -900, 30, 900, 12, '#121418'); c.fillStyle = '#08080A'; c.beginPath(); c.ellipse(sx * 46, -6, 40, 13, 0, 0, 7); c.fill(); }
  // płaszcz z fakturą, postrzępiony dół
  const g = c.createLinearGradient(-150, -1700, 150, -500); g.addColorStop(0, '#3E424A'); g.addColorStop(.6, '#262930'); g.addColorStop(1, '#16181C'); c.fillStyle = g; c.beginPath(); c.moveTo(-92, -1640); c.lineTo(92, -1640); c.quadraticCurveTo(150, -1200, 175, -640); for (let k = 0; k <= 8; k++) c.lineTo(175 - k * 44, -640 + (k % 2 ? 46 : 0) + Math.sin(t * 2 + k) * 6); c.quadraticCurveTo(-150, -1200, -92, -1640); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 3; for (let k = -3; k <= 3; k++) { c.beginPath(); c.moveTo(k * 18, -1560); c.quadraticCurveTo(k * 30, -1100, k * 48, -660); c.stroke(); } c.strokeStyle = 'rgba(255,255,255,.05)'; c.lineWidth = 2; for (let k = 0; k < 40; k++) { const yy = -1600 + k * 24; c.beginPath(); c.moveTo(-120 - k * .6, yy); c.lineTo(120 + k * .6, yy + 6); c.stroke(); }
  fillRR(c, -100, -1180, 200, 24, 8, '#1A1C20'); fillRR(c, -14, -1186, 28, 36, 4, '#5A5A5E'); for (const sx of [-1, 1]) { fillRR(c, sx * 80 - 30, -1060, 60, 70, 8, 'rgba(0,0,0,.25)'); } for (let k = 0; k < 4; k++) circ(c, 16, -1520 + k * 110, 8, '#0A0A0C');
  c.fillStyle = '#2C2F36'; c.beginPath(); c.moveTo(-96, -1650); c.lineTo(-20, -1480); c.lineTo(0, -1600); c.lineTo(20, -1480); c.lineTo(96, -1650); c.lineTo(70, -1690); c.lineTo(0, -1610); c.lineTo(-70, -1690); c.fill();
  // ręce: długie, kościste palce ze stawami
  const reach = o.reach || 0; for (const sx of [-1, 1]) { c.save(); c.translate(sx * 104, -1610); c.rotate(sx * (.07 + (sx > 0 ? reach : 0) * -1.2) + Math.sin(t * .8 + sx) * .02); fillRR(c, -21, 0, 42, 860, 18, '#22252B'); fillRR(c, -24, 820, 48, 40, 10, '#2C2F36'); c.translate(0, 860); fillRR(c, -20, 0, 40, 64, 14, '#D4D8D8'); for (let f = 0; f < 4; f++) { c.save(); c.translate(-15 + f * 10, 58); c.rotate((f - 1.5) * .06 + Math.sin(t * 1.5 + f) * .03); const L = 170 + (f === 1 || f === 2 ? 40 : 0); c.strokeStyle = '#C8CCCC'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, L * .45); c.lineTo(2, L * .8); c.lineTo(0, L); c.stroke(); circ(c, 0, L * .45, 6, '#B8BCBC'); circ(c, 2, L * .8, 5, '#B8BCBC'); c.restore(); } c.restore(); }
  // szyja i głowa bez twarzy: żyłki, wgłębienia
  fillRR(c, -20, -1780, 40, 170, 12, '#CDD1D1'); c.strokeStyle = 'rgba(120,130,140,.4)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-6, -1770); c.lineTo(-10, -1640); c.stroke();
  c.save(); c.translate(0, -1900); c.rotate((o.tilt ?? .12) + Math.sin(t * .6) * .03); const hg = c.createRadialGradient(-30, -50, 10, 0, 0, 140); hg.addColorStop(0, '#F6F8F8'); hg.addColorStop(.7, '#C8CED0'); hg.addColorStop(1, '#9AA2A6'); c.fillStyle = hg; c.beginPath(); c.ellipse(0, 0, 90, 130, 0, 0, 7); c.fill();
  for (const sx of [-1, 1]) { const eg = c.createRadialGradient(sx * 34, -8, 2, sx * 34, -8, 34); eg.addColorStop(0, 'rgba(60,70,80,.45)'); eg.addColorStop(1, 'rgba(60,70,80,0)'); c.fillStyle = eg; c.beginPath(); c.ellipse(sx * 34, -8, 34, 22, 0, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(60,70,80,.25)'; c.beginPath(); c.ellipse(0, 62, 34, 7, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(110,130,160,.35)'; c.lineWidth = 2; for (const [a, b2, cc, d] of [[-60, -90, -30, -40], [50, -100, 20, -50], [-70, 40, -40, 80], [60, 30, 40, 90]]) { c.beginPath(); c.moveTo(a, b2); c.quadraticCurveTo((a + cc) / 2 + 10, (b2 + d) / 2, cc, d); c.stroke(); }
  c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(-34, -70, 26, 12, -.5, 0, 7); c.fill(); c.restore();
  c.restore(); }
// ===================== jesienny las we mgle =====================
// o.fog (0..1), o.path, o.sign, o.figure {x,y,s,a}, o.kids [[x,y,s,opts]], o.clearing, o.flash
function lasJesien(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, o.dusk ? '#2A2A3A' : '#8A9098'); sky.addColorStop(1, o.dusk ? '#4A4650' : '#C8C4BC'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  // warstwy drzew w głębi (mgła): różne pnie, pochylenia, gałęzie i jesienne korony
  const fogA = o.fog ?? .6; for (let L = 0; L < 4; L++) { const trunk = ['#8E8C88', '#6E6A64', '#4E4840', '#33291F'][L]; const leafs = [['#B8A890', '#C8B8A0'], ['#B8885A', '#C89A5A', '#A8786A'], ['#C8762E', '#D8A030', '#A8482A'], ['#D8862A', '#E8B030', '#B8441E', '#8A6A2A']][L]; const n = 7 + L * 2; for (let k = 0; k < n; k++) { const x = ((k * 151 + L * 67) % 1260) - 90 + hash(k + L * 10) * 40, w = 12 + L * 10 + hash(k * 3 + L) * 14, h = 900 + L * 120 + hash(k + 7 * L) * 200, lean = (hash(k * 5 + L) - .5) * 60; if (o.clearing && L < 3 && x > 300 && x < 780) continue; const top = 1150 - h; c.fillStyle = trunk; c.beginPath(); c.moveTo(x - w / 2, 1160); c.lineTo(x - w * .3 + lean, top); c.lineTo(x + w * .3 + lean, top); c.lineTo(x + w / 2, 1160); c.fill(); c.strokeStyle = trunk; c.lineCap = 'round'; for (let b = 0; b < 5; b++) { const by = top + 100 + b * (h * .14), d = (b % 2 ? 1 : -1), bl = 70 + L * 25 + hash(b + k) * 40, bx = x + lean * (1 - (by - top) / h); c.lineWidth = Math.max(3, w * .35 - b); c.beginPath(); c.moveTo(bx, by); c.quadraticCurveTo(bx + d * bl * .5, by - 30, bx + d * bl, by - 70 - hash(b * k + 1) * 40); c.stroke(); } for (let q = 0; q < 6 + L * 2; q++) { const cx = x + lean + (hash(q * 7 + k + L) - .5) * (180 + L * 60), cy = top + 40 + hash(q * 3 + k * 2 + L) * (260 + L * 40); c.fillStyle = leafs[q % leafs.length]; c.globalAlpha = .75; c.beginPath(); c.ellipse(cx, cy, 50 + L * 18 + hash(q + k) * 30, 36 + L * 12, hash(q) * 2, 0, 7); c.fill(); c.globalAlpha = 1; } } c.fillStyle = `rgba(205,205,200,${fogA * (.55 - L * .1)})`; c.fillRect(0, 0, W, H); }
  // ściółka
  const gg = c.createLinearGradient(0, 1100, 0, H); gg.addColorStop(0, '#6A4A2A'); gg.addColorStop(1, '#3A2A1A'); c.fillStyle = gg; c.fillRect(0, 1120, W, H - 1120); for (let k = 0; k < 220; k++) { const x = hash(k + 3) * W, y = 1130 + hash(k + 4) * 790; c.fillStyle = ['#C8641E', '#E8A020', '#A83A1A', '#8A5A2A', '#D8862A'][k % 5]; c.save(); c.translate(x, y); c.rotate(hash(k) * 6); c.beginPath(); c.ellipse(0, 0, 10 + hash(k + 9) * 8, 5, 0, 0, 7); c.fill(); c.restore(); }
  for (let k = 0; k < 10; k++) ell(c, hash(k + 30) * W, 1200 + hash(k + 31) * 600, 60, 16, 'rgba(70,100,40,.55)');
  // ścieżka
  if (o.path !== false && !o.clearing) { c.fillStyle = '#8A6A48'; c.beginPath(); c.moveTo(500, 1130); c.lineTo(580, 1130); c.lineTo(820, H); c.lineTo(260, H); c.fill(); for (let k = 0; k < 30; k++) circ(c, 400 + hash(k + 60) * 300, 1200 + hash(k + 61) * 700, 4 + hash(k) * 4, 'rgba(60,40,24,.5)'); }
  if (o.clearing) ell(c, 540, 1500, 520, 260, 'rgba(120,130,60,.5)');
  // grzyby
  for (const [mx, my, ms] of [[150, 1620, 1], [200, 1660, .7], [900, 1580, .9]]) { c.save(); c.translate(mx, my); c.scale(ms, ms); fillRR(c, -10, -40, 20, 44, 8, '#F2E8D0'); c.fillStyle = '#C81E28'; c.beginPath(); c.ellipse(0, -40, 34, 22, 0, Math.PI, 0); c.fill(); for (let k = 0; k < 4; k++) circ(c, -18 + k * 12, -48 + (k % 2) * 6, 4, '#FFF'); c.restore(); }
  // tablica ścieżki
  if (o.sign) { c.save(); c.translate(850, 1420); fillRR(c, -10, 0, 20, 220, 4, '#5A3A1E'); fillRR(c, -160, -130, 320, 140, 8, '#7A5230'); fillRR(c, -148, -118, 296, 116, 4, '#E8D8B0'); txt(c, 'ŚCIEŻKA', 0, -84, 34, '#3A2A1A', 900); txt(c, 'PRZYRODNICZA', 0, -40, 30, '#3A2A1A', 900); circ(c, 120, -100, 8, '#3A7A3A'); c.restore(); }
  // pierwszy plan: grube pnie z korą
  for (const [tx, tw] of [[30, 130], [1060, 150]]) { const tg = c.createLinearGradient(tx - tw / 2, 0, tx + tw / 2, 0); tg.addColorStop(0, '#2A1E14'); tg.addColorStop(.5, '#5A4430'); tg.addColorStop(1, '#2A1E14'); c.fillStyle = tg; c.fillRect(tx - tw / 2, 0, tw, H); c.strokeStyle = 'rgba(20,12,6,.5)'; c.lineWidth = 4; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(tx - tw / 2 + 10 + (k % 5) * tw / 5, k * 140); c.quadraticCurveTo(tx - tw / 2 + 20 + (k % 5) * tw / 5, k * 140 + 70, tx - tw / 2 + 10 + (k % 5) * tw / 5, k * 140 + 140); c.stroke(); } ell(c, tx, 900, tw * .4, 20, 'rgba(80,120,50,.6)'); }
  if (o.figure) { const f = o.figure; c.save(); c.globalAlpha = (f.a ?? 1) * (1 - fogA * .35); bezTwarzy(c, f.x, f.y, f.s, lt, f); c.restore(); }
  (o.kids || []).forEach(([x, y, s, k]) => toon(c, x, y, s, Object.assign({ t: lt }, k)));
  // mgła przy ziemi
  for (let k = 0; k < 5; k++) { const x = ((k * 300 + lt * 30) % 1500) - 200; c.fillStyle = `rgba(220,220,216,${fogA * .25})`; c.beginPath(); c.ellipse(x, 1200 + k * 90, 380, 70, 0, 0, 7); c.fill(); }
  for (let k = 0; k < 8; k++) { const ph = (lt * .3 + k / 8) % 1, x = hash(k + 90) * W + Math.sin(lt + k) * 60; c.save(); c.translate(x, ph * H); c.rotate(lt * 2 + k); c.fillStyle = ['#E8A020', '#C8641E', '#A83A1A'][k % 3]; c.beginPath(); c.ellipse(0, 0, 14, 7, 0, 0, 7); c.fill(); c.restore(); }
  if (o.flash) { c.fillStyle = `rgba(255,255,255,${o.flash})`; c.fillRect(0, 0, W, H); }
  NIGHT(c, o.dark ?? .25, o.lx ?? 540, o.ly ?? 1100, 760); }
// ===================== dom na skraju lasu: widok z okna poddasza =====================
// ogród, płot ze sztachet, furtka, latarnia, ściana lasu; o.figure {x,y,s}, o.lamp (0..1)
function ogrodNoc(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1000); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#1A2234'); c.fillStyle = sky; c.fillRect(0, 0, W, H); for (let k = 0; k < 60; k++) circ(c, hash(k) * W, hash(k + 3) * 500, 1.4, 'rgba(255,255,255,.5)'); circ(c, 860, 220, 50, '#E8E4D0');
  for (let k = 0; k < 16; k++) { const x = (k * 77) % 1180 - 40, h = 420 + hash(k + 5) * 200; c.fillStyle = '#0A0E14'; c.beginPath(); c.moveTo(x, 900 - h); for (let q = 0; q < 5; q++) { c.lineTo(x - 40 - q * 18, 900 - h + 80 + q * 90); c.lineTo(x - 10 - q * 10, 900 - h + 70 + q * 90); } c.lineTo(x, 900); for (let q = 4; q >= 0; q--) { c.lineTo(x + 10 + q * 10, 900 - h + 70 + q * 90); c.lineTo(x + 40 + q * 18, 900 - h + 80 + q * 90); } c.fill(); }
  c.fillStyle = '#16241A'; c.fillRect(0, 900, W, 1020); for (let k = 0; k < 140; k++) { c.strokeStyle = 'rgba(40,70,40,.6)'; c.lineWidth = 3; const x = hash(k + 7) * W, y = 920 + hash(k + 8) * 1000; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 5, y - 18); c.stroke(); }
  // płot ze sztachet i furtka
  for (let x = -20; x < W + 20; x += 46) { if (x > 480 && x < 620) continue; fillRR(c, x, 1020, 30, 160, 6, '#C8C0B0'); c.fillStyle = '#C8C0B0'; c.beginPath(); c.moveTo(x, 1020); c.lineTo(x + 15, 1000); c.lineTo(x + 30, 1020); c.fill(); } fillRR(c, -20, 1060, W + 40, 16, 4, '#B8B0A0'); fillRR(c, -20, 1140, W + 40, 16, 4, '#B8B0A0'); c.save(); c.translate(500, 1020); c.rotate(-.05); for (let k = 0; k < 3; k++) fillRR(c, k * 42, 0, 30, 160, 6, '#C8C0B0'); c.restore();
  // ścieżka do domu, latarnia
  c.fillStyle = '#5A5A56'; c.beginPath(); c.moveTo(500, 1180); c.lineTo(620, 1180); c.lineTo(760, H); c.lineTo(360, H); c.fill(); for (let k = 0; k < 8; k++) fillRR(c, 420 + k * 6, 1220 + k * 90, 220 - k * 0, 50, 8, 'rgba(120,120,116,.5)');
  const lamp = o.lamp ?? 1; fillRR(c, 700, 760, 14, 420, 4, '#2A2A30'); fillRR(c, 680, 740, 54, 40, 10, '#2A2A30'); circ(c, 707, 784, 14, lamp > .5 ? '#FFE6B0' : '#3A3A40'); if (lamp > .5) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(707, 790, 4, 707, 1100, 380); g.addColorStop(0, 'rgba(255,220,150,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(690, 790); c.lineTo(450, 1200); c.lineTo(960, 1200); c.lineTo(724, 790); c.fill(); c.restore(); }
  // krzaki, huśtawka
  for (const [bx, by, br] of [[120, 1200, 90], [220, 1240, 70], [960, 1230, 100]]) { c.fillStyle = '#0E1A12'; c.beginPath(); c.arc(bx, by, br, 0, 7); c.fill(); }
  c.strokeStyle = '#3A3A40'; c.lineWidth = 8; c.beginPath(); c.moveTo(860, 1500); c.lineTo(920, 1300); c.lineTo(980, 1500); c.moveTo(920, 1300); c.lineTo(1060, 1300); c.stroke();
  if (o.figure) { const f = o.figure; bezTwarzy(c, f.x, f.y, f.s, lt, f); }
  NIGHT(c, o.dark ?? .35, 707, 1000, 700); }
// rama okna poddasza (skośne)
function oknoPoddasze(c, lt, inner) { c.fillStyle = '#3A2A1E'; c.fillRect(0, 0, W, H); c.save(); c.beginPath(); c.moveTo(140, 260); c.lineTo(940, 260); c.lineTo(940, 1560); c.lineTo(140, 1560); c.clip(); inner(c, lt); c.restore(); c.strokeStyle = '#E8E0D0'; c.lineWidth = 40; c.strokeRect(140, 260, 800, 1300); c.beginPath(); c.moveTo(540, 260); c.lineTo(540, 1560); c.stroke(); c.fillStyle = 'rgba(255,255,255,.06)'; c.beginPath(); c.moveTo(180, 300); c.lineTo(400, 300); c.lineTo(180, 900); c.fill(); fillRR(c, 100, 1560, 880, 60, 8, '#D8D0C0'); c.fillStyle = '#5A4230'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 120); c.lineTo(0, 260); c.fill(); for (let k = 0; k < 6; k++) { c.save(); c.translate(80 + k * 50, 1640); c.rotate(.5); fillRR(c, -4, 0, 8, 40, 3, '#3A7A3A'); c.restore(); } fillRR(c, 40, 1700, 160, 120, 14, '#C8643A'); }
// pokój na poddaszu: skosy, belki, okno dachowe, lampki, biurko, łóżko; o.light (0..1)
function poddasze(c, lt, o = {}) { const on = o.light ?? 0; c.fillStyle = '#C8B89A'; c.fillRect(0, 0, W, H); c.fillStyle = '#A89070'; c.beginPath(); c.moveTo(0, 0); c.lineTo(380, 0); c.lineTo(0, 700); c.fill(); c.beginPath(); c.moveTo(W, 0); c.lineTo(700, 0); c.lineTo(W, 700); c.fill(); for (const [x1, x2] of [[60, 0], [200, 0], [880, W], [1020, W]]) { c.strokeStyle = '#6A4A2E'; c.lineWidth = 30; c.beginPath(); c.moveTo(x1, 0); c.lineTo(x2, x2 ? 700 - (W - x1) * 1.5 : 700 - x1 * 1.6); c.stroke(); }
  fillRR(c, 0, 0, W, 50, 0, '#6A4A2E');
  // okno dachowe
  fillRR(c, 760, 200, 220, 300, 6, '#E8E0D0'); c.fillStyle = '#0A1020'; c.fillRect(776, 216, 188, 268); for (let k = 0; k < 10; k++) circ(c, 786 + hash(k) * 170, 226 + hash(k + 2) * 250, 2, '#FFF');
  // lampki (girlanda)
  c.strokeStyle = '#2A2A2A'; c.lineWidth = 2; c.beginPath(); c.moveTo(100, 300); c.quadraticCurveTo(540, 440, 700, 300); c.stroke(); for (let k = 0; k < 12; k++) { const tt = k / 11, x = lerp(100, 700, tt), y = 300 + Math.sin(tt * Math.PI) * 110; const lit = on > .5 || o.fairy; circ(c, x, y + 10, 9, lit ? ['#FFD27A', '#FF8A8A', '#8AD8FF'][k % 3] : '#4A4A4A'); if (lit) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y + 10, 2, x, y + 10, 40); g.addColorStop(0, 'rgba(255,220,140,.4)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - 40, y - 30, 80, 80); c.restore(); } }
  // plakaty, półka z książkami
  fillRR(c, 300, 560, 170, 230, 4, '#2A6AB0'); txt(c, 'KOSMOS', 385, 760, 26, '#FFF', 900); circ(c, 385, 650, 50, '#F2C21A'); fillRR(c, 520, 600, 220, 16, 4, '#6A4A2E'); for (let k = 0; k < 8; k++) fillRR(c, 530 + k * 26, 520, 20, 80, 3, ['#C8402A', '#2A6AB0', '#3A8A4A', '#E8A020'][k % 4]);
  // biurko, laptop, krzesło
  fillRR(c, 60, 1100, 440, 24, 6, '#8A6440'); for (const lx of [80, 470]) fillRR(c, lx, 1120, 16, 260, 4, '#5A4028'); fillRR(c, 180, 1010, 200, 90, 8, '#2A2A30'); fillRR(c, 190, 1018, 180, 76, 4, '#1A2A4A'); fillRR(c, 380, 1060, 60, 40, 8, '#C8402A');
  // łóżko z kocem w kratę
  fillRR(c, 560, 1160, 520, 240, 20, '#6A4A2E'); fillRR(c, 580, 1130, 480, 160, 30, '#F2EEE6'); fillRR(c, 600, 1110, 160, 70, 26, '#FFFFFF'); c.save(); c.beginPath(); rr(c, 580, 1220, 480, 170, 30); c.clip(); c.fillStyle = '#A8302A'; c.fillRect(580, 1220, 480, 170); c.strokeStyle = 'rgba(20,20,20,.35)'; c.lineWidth = 10; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(580 + k * 44, 1220); c.lineTo(580 + k * 44, 1390); c.stroke(); c.beginPath(); c.moveTo(580, 1230 + k * 44); c.lineTo(1060, 1230 + k * 44); c.stroke(); } c.restore();
  c.fillStyle = '#7A5A3A'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 1380 + k * 60, W, 3); } ell(c, 540, 1700, 360, 100, '#3A5A7A'); ell(c, 540, 1700, 280, 76, '#4A6A8A');
  if (on > .5) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,220,170,.12)'; c.fillRect(0, 0, W, H); c.restore(); }
  NIGHT(c, on > .5 ? .15 : (o.dark ?? .6), o.lx ?? 400, o.ly ?? 600, 760); }
// zdjęcie z wycieczki (do galerii); stage 0..3: jak daleko stoi postać
function fotoLas(c, x, y, w, h, lt, stage = 1) { c.save(); c.translate(x, y); c.scale(w / 1080, h / 1920); c.translate(0, -300); const F = [null, { x: 900, y: 1180, s: .42, a: .7 }, { x: 760, y: 1320, s: .6, a: .85 }, { x: 640, y: 1500, s: .78 }][stage]; lasJesien(c, 0, { clearing: true, fog: .5, path: false, figure: F, kids: [[260, 1720, .45, { kind: 'kuba', home: false, expr: 'smile' }], [420, 1730, .45, Object.assign({ expr: 'grin' }, BARTEK)], [560, 1720, .43, { kind: 'zosia', expr: 'smile', cloth: '#E06A9A' }], [700, 1735, .45, { kind: 'sasiad', expr: 'smile', cloth: '#3A6A8A' }], [840, 1725, .43, { kind: 'zosia', expr: 'smile', cloth: '#E8A020', hair: '#2A1E18' }]], dark: .1 }); c.restore(); }
// galeria w telefonie: duże zdjęcie + miniatury
function galeria(c, lt, stage, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 960); c.rotate(-.02); fillRR(c, -380, -660, 760, 1320, 80, '#1A1C22'); fillRR(c, -354, -634, 708, 1268, 60, '#000'); c.save(); c.beginPath(); rr(c, -354, -634, 708, 1268, 60); c.clip(); txt(c, 'Wycieczka · pt', 0, -560, 34, '#FFFFFF', 900); fotoLas(c, -340, -500, 680, 820, lt, stage); for (let k = 0; k < 4; k++) { c.save(); c.globalAlpha = k + 1 === stage ? 1 : .6; fotoLas(c, -330 + k * 168, 360, 150, 180, lt, Math.min(3, k + 1)); c.restore(); if (k + 1 === stage) { c.strokeStyle = '#FFFFFF'; c.lineWidth = 5; c.strokeRect(-330 + k * 168, 360, 150, 180); } } c.restore(); c.restore(); NIGHT(c, .35, 540, 960, 760); }
// ===================== LALKA: postać (własny rysunek) =====================
// głowa lalki w układzie (0,0), promień ok. 100; o.eyes: 'open' | 'closed' | 'evil'; o.grin 0..1; o.look -1..1; o.scars; o.back (tył głowy)
function lalkaHead(c, t, o = {}) {
  const look = o.look || 0, grin = o.grin ?? .3, ev = o.eyes === 'evil';
  // rude, splątane włosy (tył)
  c.fillStyle = '#8E2A14'; c.beginPath(); for (let k = 0; k <= 22; k++) { const a = Math.PI * (1.02 + k / 22 * .96), r = 118 + (k % 2 ? 26 : -4) + hash(k + 7) * 14; c.lineTo(Math.cos(a) * r, Math.sin(a) * r * 1.05 - 6); } c.lineTo(104, 40); c.lineTo(-104, 40); c.fill();
  if (o.back) { c.fillStyle = '#B23A1C'; c.beginPath(); c.ellipse(0, -4, 108, 116, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(70,16,6,.6)'; c.lineWidth = 4; for (let k = -5; k <= 5; k++) { c.beginPath(); c.moveTo(k * 8, -110); c.quadraticCurveTo(k * 22, -20, k * 18 + Math.sin(k) * 10, 100); c.stroke(); } return; }
  // twarz: porcelanowa, blada, z pęknięciami
  const fg = c.createRadialGradient(-24, -30, 10, 0, 0, 120); fg.addColorStop(0, ev ? '#F6E2D2' : '#FBE6D4'); fg.addColorStop(.75, '#EAC7AE'); fg.addColorStop(1, '#C99A80'); c.fillStyle = fg; c.beginPath(); c.ellipse(0, 6, 96, 104, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(90,50,40,.35)'; c.lineWidth = 2; c.beginPath(); c.moveTo(70, -60); c.lineTo(52, -30); c.lineTo(60, -8); c.lineTo(44, 14); c.moveTo(52, -30); c.lineTo(30, -36); c.stroke();
  // piegi
  for (let k = 0; k < 16; k++) { const sx = k % 2 ? 1 : -1; circ(c, sx * (30 + hash(k) * 34), 18 + hash(k + 3) * 22, 2.4, 'rgba(150,80,50,.55)'); }
  // blizny ze szwami
  if (o.scars !== false) { c.strokeStyle = '#8A3A34'; c.lineWidth = 4; c.lineCap = 'round'; const sc = [[-78, -40, -18, 12], [20, -78, 70, -20], [-30, 60, 10, 92]]; for (const [x1, y1, x2, y2] of sc) { c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); const n = 5; for (let i = 1; i < n; i++) { const px = lerp(x1, x2, i / n), py = lerp(y1, y2, i / n), dx = -(y2 - y1), dy = x2 - x1, L = Math.hypot(dx, dy); c.beginPath(); c.moveTo(px - dx / L * 9, py - dy / L * 9); c.lineTo(px + dx / L * 9, py + dy / L * 9); c.stroke(); } } c.lineCap = 'butt'; }
  // oczy
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 36, -14);
    if (o.eyes === 'closed') { c.strokeStyle = '#3A2018'; c.lineWidth = 5; c.beginPath(); c.arc(0, -2, 20, .2, Math.PI - .2); c.stroke(); for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-16 + k * 8, 14); c.lineTo(-20 + k * 9, 24); c.stroke(); } c.restore(); continue; }
    ell(c, 0, 0, 27, 24, ev ? '#F2E4E0' : '#FBFBF8'); if (ev) { c.strokeStyle = 'rgba(200,30,30,.6)'; c.lineWidth = 1.6; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(Math.cos(k) * 26, Math.sin(k) * 22); c.lineTo(Math.cos(k) * 12 + 3, Math.sin(k) * 9); c.stroke(); } }
    const ix = look * 9; circ(c, ix, 2, 15, ev ? '#3A8AD8' : '#4A9AE0'); circ(c, ix, 2, 7, '#05070A'); circ(c, ix - 5, -4, 4, '#FFFFFF');
    c.fillStyle = '#E2B89C'; c.beginPath(); c.ellipse(0, -10, 30, 16, 0, Math.PI, 0); c.fill(); // ciężka powieka
    c.strokeStyle = '#2A1410'; c.lineWidth = 3; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-22 + k * 9, -18); c.lineTo(-26 + k * 10, -30); c.stroke(); }
    c.restore(); }
  // brwi: groźne, opadające do środka
  c.strokeStyle = '#7A2410'; c.lineWidth = 9; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 62, ev ? -56 : -50); c.lineTo(sx * 14, ev ? -34 : -42); c.stroke(); } c.lineCap = 'butt';
  // nos
  c.fillStyle = 'rgba(180,110,90,.55)'; c.beginPath(); c.ellipse(0, 20, 9, 6, 0, 0, 7); c.fill();
  // usta: szeroki uśmiech z zębami
  const w = 40 + grin * 30, h = 8 + grin * 26; c.save(); c.translate(0, 52); c.fillStyle = '#4A0E10'; c.beginPath(); c.moveTo(-w, 0); c.quadraticCurveTo(0, h * 2.2, w, 0); c.quadraticCurveTo(0, h * .7, -w, 0); c.fill();
  if (grin > .25) { c.fillStyle = '#F2EBDA'; for (let k = -4; k <= 4; k++) { const x = k * w / 5, yy = h * .5 * (1 - Math.pow(k / 5, 2)); c.beginPath(); c.moveTo(x - w / 12, yy + 2); c.lineTo(x + w / 12, yy + 2); c.lineTo(x, yy + h * .55); c.fill(); } }
  c.strokeStyle = '#7A2A24'; c.lineWidth = 3; c.beginPath(); c.moveTo(-w - 6, -6); c.quadraticCurveTo(-w, 2, -w + 4, 4); c.moveTo(w + 6, -6); c.quadraticCurveTo(w, 2, w - 4, 4); c.stroke(); c.restore();
  // grzywka
  c.fillStyle = '#A8341A'; c.beginPath(); c.moveTo(-100, -40); for (let k = 0; k <= 10; k++) { const x = -100 + k * 20; c.lineTo(x, -80 - (k % 2 ? 0 : 26) - hash(k + 40) * 10); } c.lineTo(100, -40); c.quadraticCurveTo(60, -70, 30, -56); c.quadraticCurveTo(0, -78, -30, -56); c.quadraticCurveTo(-60, -70, -100, -40); c.fill();
  c.fillStyle = 'rgba(255,190,150,.18)'; c.beginPath(); c.ellipse(-40, -40, 30, 12, -.4, 0, 7); c.fill();
  if (ev) { c.save(); c.globalCompositeOperation = 'multiply'; const vg = c.createRadialGradient(0, 0, 40, 0, 0, 130); vg.addColorStop(0, 'rgba(255,255,255,0)'); vg.addColorStop(1, 'rgba(120,60,60,.5)'); c.fillStyle = vg; c.beginPath(); c.ellipse(0, 6, 96, 104, 0, 0, 7); c.fill(); c.restore(); }
}
// cała lalka (ok. 60 cm wysokości – jak dziecko do pasa); y = stopy; o.sit, o.back, o.eyes, o.grin, o.look, o.arm (uniesiona ręka 0..1)
function lalka(c, x, y, s, t, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const sit = o.sit, back = o.back;
  ell(c, 0, 0, 120, 16, 'rgba(0,0,0,.35)');
  // nogi i trampki
  if (sit) { for (const sx of [-1, 1]) { fillRR(c, sx * 46 - 30, -120, 60, 110, 20, '#2E5A9A'); fillRR(c, sx * 46 - 34, -20, 74, 34, 14, '#F2F0EA'); fillRR(c, sx * 46 - 34, 0, 74, 12, 6, '#C8302A'); } }
  else { for (const sx of [-1, 1]) { fillRR(c, sx * 34 - 28, -200, 56, 190, 18, '#2E5A9A'); fillRR(c, sx * 34 - 34, -26, 72, 34, 14, '#F2F0EA'); fillRR(c, sx * 34 - 34, -4, 72, 12, 6, '#C8302A'); c.strokeStyle = '#C8302A'; c.lineWidth = 3; c.beginPath(); c.moveTo(sx * 34 - 20, -18); c.lineTo(sx * 34 + 20, -18); c.stroke(); } }
  const by = sit ? -110 : -190;
  // tułów: koszulka w paski + ogrodniczki
  c.save(); c.beginPath(); rr(c, -96, by - 250, 192, 260, 46); c.clip(); const cols = ['#D8402E', '#F2B23A', '#3E8A4A', '#2E6AB2', '#8A3AA0']; for (let k = 0; k < 14; k++) { c.fillStyle = cols[k % 5]; c.fillRect(-100, by - 250 + k * 20, 200, 20); } c.restore();
  if (!back) { fillRR(c, -84, by - 150, 168, 160, 26, '#2E5A9A'); fillRR(c, -52, by - 200, 104, 70, 12, '#2E5A9A'); for (const sx of [-1, 1]) { c.strokeStyle = '#2E5A9A'; c.lineWidth = 18; c.beginPath(); c.moveTo(sx * 44, by - 196); c.lineTo(sx * 70, by - 246); c.stroke(); circ(c, sx * 40, by - 186, 9, '#E8C04A'); } fillRR(c, -30, by - 120, 60, 40, 6, '#244C86'); c.strokeStyle = 'rgba(255,255,255,.25)'; c.setLineDash([6, 6]); c.lineWidth = 2; rr(c, -78, by - 144, 156, 148, 22); c.stroke(); c.setLineDash([]); }
  else { fillRR(c, -84, by - 140, 168, 150, 26, '#2E5A9A'); c.strokeStyle = '#2E5A9A'; c.lineWidth = 18; c.beginPath(); c.moveTo(-60, by - 240); c.lineTo(50, by - 140); c.moveTo(60, by - 240); c.lineTo(-50, by - 140); c.stroke(); }
  // ręce
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 92, by - 226); const up = sx > 0 ? (o.arm || 0) : 0; c.rotate(sx * (.18 + Math.sin(t * .7 + sx) * .02) - up * sx * 2.2); c.save(); c.beginPath(); rr(c, -22, 0, 44, 150, 20); c.clip(); for (let k = 0; k < 8; k++) { c.fillStyle = cols[(k + 2) % 5]; c.fillRect(-24, k * 20, 48, 20); } c.restore(); fillRR(c, -20, 140, 40, 46, 18, '#EAC7AE'); for (let f = 0; f < 3; f++) fillRR(c, -16 + f * 11, 176, 9, 22, 4, '#EAC7AE'); c.restore(); }
  // głowa
  c.save(); c.translate(0, by - 330); c.rotate((o.tilt || 0) + Math.sin(t * .9) * .015); c.scale(.92, .92); lalkaHead(c, t, Object.assign({}, o, { back })); c.restore();
  c.restore(); }
// ===================== STRYCH BABCI (stary dom) =====================
// o.bulb (0..1), o.box: 'closed' | 'open' | null, o.dust
function strych(c, lt, o = {}) {
  // ściany z desek
  c.fillStyle = '#5A3E28'; c.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 72) { const g = c.createLinearGradient(x, 0, x + 72, 0); g.addColorStop(0, '#4E3522'); g.addColorStop(.5, '#6A4A30'); g.addColorStop(1, '#4A321F'); c.fillStyle = g; c.fillRect(x, 0, 70, 1300); c.strokeStyle = 'rgba(30,18,10,.35)'; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x + 10 + k * 14, 0); c.bezierCurveTo(x + 18 + k * 14, 400, x + 4 + k * 14, 800, x + 12 + k * 14, 1300); c.stroke(); } circ(c, x + 36, 300 + hash(x) * 700, 7, 'rgba(30,18,10,.5)'); }
  // skosy dachu i belki
  c.fillStyle = '#3A2616'; c.beginPath(); c.moveTo(0, 0); c.lineTo(420, 0); c.lineTo(0, 760); c.fill(); c.beginPath(); c.moveTo(W, 0); c.lineTo(660, 0); c.lineTo(W, 760); c.fill();
  for (const [x1, y1, x2, y2] of [[0, 640, 400, 0], [W, 640, 680, 0]]) { c.strokeStyle = '#2A1A0E'; c.lineWidth = 46; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); c.strokeStyle = '#4A3220'; c.lineWidth = 30; c.stroke(); }
  fillRR(c, -20, 520, W + 40, 50, 4, '#3A2616'); fillRR(c, -20, 528, W + 40, 30, 4, '#4E3522');
  // okrągłe okienko z księżycem
  circ(c, 540, 300, 130, '#2A1A0E'); circ(c, 540, 300, 112, '#0E1A30'); circ(c, 590, 260, 34, '#EDE8D0'); c.strokeStyle = '#2A1A0E'; c.lineWidth = 12; c.beginPath(); c.moveTo(428, 300); c.lineTo(652, 300); c.moveTo(540, 188); c.lineTo(540, 412); c.stroke();
  // smuga księżycowego światła z kurzem
  c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createLinearGradient(540, 300, 600, 1500); lg.addColorStop(0, 'rgba(170,190,230,.28)'); lg.addColorStop(1, 'rgba(170,190,230,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(470, 340); c.lineTo(610, 340); c.lineTo(860, 1560); c.lineTo(340, 1560); c.fill();
  for (let k = 0; k < 40; k++) { const x = 400 + hash(k) * 380 + Math.sin(lt * .7 + k) * 14, y = 400 + ((hash(k + 4) * 1100 + lt * 18) % 1100); circ(c, x, y, 2 + hash(k + 8) * 2, 'rgba(230,230,255,.5)'); } c.restore();
  // pajęczyny w rogach
  c.strokeStyle = 'rgba(220,220,220,.45)'; c.lineWidth = 1.5; for (const [cx, sx] of [[0, 1], [W, -1]]) { for (let k = 1; k <= 4; k++) { c.beginPath(); c.arc(cx, 580, k * 40, sx > 0 ? -Math.PI / 2 : Math.PI, sx > 0 ? 0 : -Math.PI / 2); c.stroke(); } for (let a = 0; a < 5; a++) { c.beginPath(); c.moveTo(cx, 580); const ang = (sx > 0 ? -Math.PI / 2 : Math.PI) + a * Math.PI / 8 * (sx > 0 ? 1 : 1); c.lineTo(cx + Math.cos(ang) * 170, 580 + Math.sin(ang) * 170); c.stroke(); } }
  // podłoga z desek
  const fl = c.createLinearGradient(0, 1300, 0, H); fl.addColorStop(0, '#5A3C24'); fl.addColorStop(1, '#3A2616'); c.fillStyle = fl; c.fillRect(0, 1300, W, 620); for (let k = 0; k < 10; k++) { c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, 1300 + k * 64, W, 3); }
  // graty: kufer, konik na biegunach, lustro pod prześcieradłem, kartony
  c.save(); c.translate(150, 1330); fillRR(c, -120, -150, 240, 160, 12, '#5A2E1E'); fillRR(c, -126, -170, 252, 50, 20, '#6A3A26'); for (const bx of [-80, 80]) fillRR(c, bx - 8, -170, 16, 180, 2, '#8A7A5A'); fillRR(c, -16, -130, 32, 28, 4, '#C8A850'); c.restore();
  c.save(); c.translate(900, 1340); c.strokeStyle = '#4A3020'; c.lineWidth = 12; c.beginPath(); c.arc(0, 40, 160, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); fillRR(c, -90, -150, 160, 70, 30, '#C8B8A0'); fillRR(c, 50, -210, 70, 90, 26, '#C8B8A0'); circ(c, 96, -180, 6, '#14161B'); c.fillStyle = '#6A3A26'; c.beginPath(); c.moveTo(40, -210); c.lineTo(20, -150); c.lineTo(60, -160); c.fill(); for (const lx of [-70, 40]) fillRR(c, lx, -90, 16, 80, 4, '#4A3020'); c.restore();
  c.save(); c.translate(820, 1000); c.fillStyle = '#D8D4CC'; c.beginPath(); c.moveTo(-110, -320); c.quadraticCurveTo(0, -360, 110, -320); c.lineTo(140, 300); c.quadraticCurveTo(0, 320, -140, 300); c.fill(); c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 3; for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(k * 40, -330); c.quadraticCurveTo(k * 50, 0, k * 60, 300); c.stroke(); } c.restore();
  for (const [bx, by2, bw, bh] of [[60, 1180, 220, 160], [100, 1040, 160, 140], [980, 1220, 200, 170]]) { fillRR(c, bx - bw / 2, by2 - bh, bw, bh, 6, '#A88458'); fillRR(c, bx - bw / 2, by2 - bh, bw, 18, 4, '#B8946A'); c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(bx - 4, by2 - bh, 8, bh); }
  // pudełko z lalką (na środku podłogi)
  if (o.box) { c.save(); c.translate(540, 1520); fillRR(c, -170, -120, 340, 140, 10, '#7A5A3A'); if (o.box === 'closed') { fillRR(c, -180, -140, 360, 40, 8, '#8A6A44'); fillRR(c, -90, -100, 180, 54, 4, '#E8E0C8'); txt(c, 'NIE OTWIERAĆ', 0, -72, 28, '#A8241E', 900); } else { c.fillStyle = '#3A2A1A'; c.fillRect(-160, -112, 320, 30); c.save(); c.translate(-170, -120); c.rotate(-1.1); fillRR(c, 0, -40, 360, 40, 8, '#8A6A44'); c.restore(); c.save(); c.beginPath(); c.rect(-160, -300, 320, 200); c.clip(); c.translate(0, -60); c.scale(.42, .42); c.rotate(-.1); lalkaHead(c, lt, { eyes: 'closed', grin: .15 }); c.restore(); } c.restore(); }
  // żarówka na kablu
  const bulb = o.bulb ?? 0; c.strokeStyle = '#1A1208'; c.lineWidth = 3; c.beginPath(); c.moveTo(300, 560); c.lineTo(300 + Math.sin(lt * 1.2) * 6, 760); c.stroke(); circ(c, 300 + Math.sin(lt * 1.2) * 6, 780, 22, bulb > .5 ? '#FFE8B0' : '#5A5040');
  if (bulb > .5) { c.save(); c.globalCompositeOperation = 'lighter'; const bg = c.createRadialGradient(300, 780, 10, 300, 780, 520); bg.addColorStop(0, 'rgba(255,200,120,.45)'); bg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = bg; c.fillRect(0, 0, W, H); c.restore(); }
  NIGHT(c, o.dark ?? (bulb > .5 ? .35 : .55), bulb > .5 ? 300 : 560, bulb > .5 ? 900 : 1300, 760); }
// ===================== POKÓJ KUBY (nowoczesny, nowe mieszkanie) =====================
// o.szafa {open, shake, scratch, key}, o.shelf: 'back'|'front'|null, o.chair: lalka na fotelu, o.lamp (monitor+lampka 0..1), o.bed: {expr}, o.bedDoll, o.time, o.led (0..1)
function pokojKam(c, lt, o = {}) {
  const led = o.led ?? 1, lamp = o.lamp ?? 0;
  // ściana: szałwiowa, z muralem gór
  const wg = c.createLinearGradient(0, 0, 0, 1360); wg.addColorStop(0, '#4E6462'); wg.addColorStop(1, '#3A4C4A'); c.fillStyle = wg; c.fillRect(0, 0, W, 1360);
  c.save(); c.beginPath(); c.rect(380, 120, 700, 640); c.clip(); c.fillStyle = 'rgba(220,230,226,.10)'; c.beginPath(); c.moveTo(380, 760); c.lineTo(560, 380); c.lineTo(700, 560); c.lineTo(860, 300); c.lineTo(1080, 620); c.lineTo(1080, 760); c.fill(); c.fillStyle = 'rgba(220,230,226,.07)'; c.beginPath(); c.moveTo(380, 760); c.lineTo(480, 560); c.lineTo(640, 700); c.lineTo(800, 480); c.lineTo(980, 700); c.lineTo(1080, 640); c.lineTo(1080, 760); c.fill(); circ(c, 960, 260, 50, 'rgba(240,236,214,.14)'); c.restore();
  // sufit i taśma LED (fiolet)
  fillRR(c, 0, 0, W, 70, 0, '#2E3A3A'); fillRR(c, 0, 66, W, 8, 0, led > 0 ? '#C86AFF' : '#3A3A40');
  if (led > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createLinearGradient(0, 70, 0, 520); lg.addColorStop(0, `rgba(170,80,255,${.45 * led})`); lg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = lg; c.fillRect(0, 70, W, 450); c.restore(); }
  // okno z żaluzjami (środek) + pasy światła na podłodze
  c.save(); c.translate(536, 0); c.scale(.78, 1); fillRR(c, -200, 210, 400, 560, 6, '#E6E4DE'); c.fillStyle = '#0A1226'; c.fillRect(-182, 228, 364, 524); for (let k = 0; k < 40; k++) circ(c, -170 + hash(k) * 340, 240 + hash(k + 5) * 200, 1.6, '#FFF'); circ(c, 110, 300, 34, '#EDE8D0');
  c.fillStyle = '#18202C'; c.fillRect(-182, 520, 364, 232); for (let r = 0; r < 2; r++) for (let q = 0; q < 4; q++) fillRR(c, -170 + q * 90, 540 + r * 100, 60, 70, 2, hash(r * 4 + q + 9) > .55 ? '#E8B860' : '#121620');
  for (let k = 0; k < 15; k++) { fillRR(c, -186, 236 + k * 34, 372, 16, 3, 'rgba(214,210,200,.85)'); }
  fillRR(c, -220, 770, 440, 22, 6, '#E6E4DE'); for (const [px, pc] of [[-150, '#3E7A4A'], [120, '#4E8A5A']]) { fillRR(c, px - 26, 726, 52, 46, 8, '#C86A4A'); for (let k = 0; k < 5; k++) { c.fillStyle = pc; c.beginPath(); c.ellipse(px + (k - 2) * 12, 700 - Math.abs(k - 2) * 6, 10, 30, (k - 2) * .35, 0, 7); c.fill(); } }
  c.restore();
  // plakaty
  fillRR(c, 400, 860, 120, 170, 4, '#1A1A22'); fillRR(c, 410, 870, 100, 120, 2, '#7A3AA8'); circ(c, 460, 920, 30, '#F2C21A'); fillRR(c, 410, 1000, 100, 16, 2, '#E8E8F0'); fillRR(c, 560, 880, 100, 140, 4, '#E8E4DA'); c.strokeStyle = '#D7263D'; c.lineWidth = 6; c.beginPath(); c.moveTo(580, 1000); c.lineTo(610, 930); c.lineTo(640, 980); c.stroke();
  // szafa po babci: ciemny orzech z rzeźbionym zwieńczeniem, klucz w zamku
  const sz = o.szafa || {}, sh = (sz.shake || 0) * Math.sin(lt * 40) * 6; c.save(); c.translate(40 + sh, 0);
  fillRR(c, 0, 300, 330, 1060, 8, '#2E1C10'); c.fillStyle = '#3E2616'; c.beginPath(); c.moveTo(-14, 300); c.lineTo(344, 300); c.lineTo(330, 270); c.quadraticCurveTo(165, 190, 0, 270); c.fill(); circ(c, 165, 236, 18, '#5A3A20'); for (const fx of [10, 300]) fillRR(c, fx, 1340, 20, 30, 6, '#2E1C10');
  const op = sz.open || 0; c.fillStyle = '#07060A'; c.fillRect(14, 330, 302, 1010);
  if (op > 0) { c.fillStyle = '#0E0A0E'; c.fillRect(14, 330, 302, 1010); c.strokeStyle = '#2A2028'; c.lineWidth = 8; c.beginPath(); c.moveTo(20, 420); c.lineTo(310, 420); c.stroke(); for (let k = 0; k < 3; k++) { c.strokeStyle = '#4A4048'; c.lineWidth = 4; c.beginPath(); c.moveTo(80 + k * 80, 420); c.lineTo(80 + k * 80, 450); c.stroke(); } }
  for (const side of [0, 1]) { const wdt = 151 * (1 - op * .85); const x0 = side ? 316 - wdt : 14; c.save(); fillRR(c, x0, 330, wdt, 1010, 4, side ? '#4A2E1C' : '#46301A'); c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 4; const iw = Math.max(0, wdt - 36 * (1 - op)), ix = x0 + 18 * (1 - op); rr(c, ix, 360, iw, 420, 6); c.stroke(); rr(c, ix, 820, iw, 480, 6); c.stroke(); if (iw > 40) { c.strokeStyle = 'rgba(200,160,90,.25)'; c.lineWidth = 3; c.beginPath(); c.ellipse(ix + iw / 2, 570, iw * .3, 120, 0, 0, 7); c.stroke(); }
    c.strokeStyle = 'rgba(20,10,4,.35)'; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x0 + 20 + k * 30 * (1 - op * .8), 340); c.bezierCurveTo(x0 + 30 + k * 30, 700, x0 + 10 + k * 30, 1000, x0 + 24 + k * 30 * (1 - op * .8), 1330); c.stroke(); }
    if (sz.scratch && !side) { c.strokeStyle = `rgba(240,220,190,${.7 * sz.scratch})`; c.lineWidth = 3; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x0 + 40 + k * 22, 980); c.lineTo(x0 + 70 + k * 22, 1160); c.stroke(); } }
    c.restore(); }
  if (op < .2) { fillRR(c, 150, 760, 30, 50, 6, '#C8A850'); c.save(); c.translate(165, 800); c.rotate((sz.key || 0) * Math.PI / 2); fillRR(c, -5, 0, 10, 40, 3, '#B8A070'); c.strokeStyle = '#B8A070'; c.lineWidth = 6; c.beginPath(); c.arc(0, 54, 14, 0, 7); c.stroke(); c.restore(); }
  c.restore();
  // biała półka z podświetleniem i figurkami
  fillRR(c, 700, 640, 340, 16, 4, '#F2F0EA'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,230,190,.18)'; c.fillRect(700, 656, 340, 40); c.restore(); fillRR(c, 960, 570, 50, 70, 8, '#E8E4DA'); for (let k = 0; k < 4; k++) { c.fillStyle = '#4E8A5A'; c.beginPath(); c.ellipse(985 + (k - 1.5) * 10, 560, 8, 24, (k - 1.5) * .4, 0, 7); c.fill(); } fillRR(c, 900, 590, 30, 50, 6, '#3E6FB0'); circ(c, 915, 582, 14, '#F2C7A8');
  if (o.shelf) { lalka(c, 790, 640, .5, lt, { sit: true, back: o.shelf === 'back', eyes: 'open', grin: .25, look: -.4 }); }
  // białe biurko z monitorem
  fillRR(c, 660, 1040, 400, 22, 6, '#F2F0EA'); for (const lx of [680, 1030]) fillRR(c, lx, 1060, 14, 280, 4, '#D8D6D0');
  c.save(); c.translate(900, 1040); fillRR(c, -10, -60, 20, 60, 4, '#2A2A30'); fillRR(c, -60, -10, 120, 10, 4, '#2A2A30'); fillRR(c, -150, -260, 300, 200, 10, '#14161B'); fillRR(c, -140, -250, 280, 180, 6, lamp > .5 ? '#2A4A7A' : '#0A0C12'); if (lamp > .5) { txt(c, '▶', 0, -160, 50, 'rgba(255,255,255,.6)', 900); } c.restore();
  fillRR(c, 720, 1010, 120, 30, 6, '#2A2A30'); fillRR(c, 860, 1020, 50, 20, 8, '#3A3A44');
  if (lamp > .5) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(900, 880, 10, 900, 900, 460); g.addColorStop(0, 'rgba(120,170,255,.45)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(380, 400, 700, 1000); c.restore(); }
  // fotel gamingowy (czarno-czerwony)
  c.save(); c.translate(800, 1340); fillRR(c, -100, -250, 200, 40, 14, '#1A1A20'); fillRR(c, -86, -560, 172, 330, 40, '#1A1A20'); fillRR(c, -30, -560, 60, 330, 20, '#C8302A'); fillRR(c, -70, -520, 140, 40, 16, '#2A2A30'); for (const sx of [-1, 1]) fillRR(c, sx * 96 - 12, -330, 24, 110, 8, '#2A2A30'); fillRR(c, -8, -210, 16, 150, 4, '#3A3A44'); for (const a2 of [-.9, -.3, .3, .9]) { c.save(); c.rotate(a2); fillRR(c, -6, -60, 12, 70, 4, '#2A2A30'); c.restore(); } c.restore();
  if (o.chair) lalka(c, 800, 1100, .86, lt, Object.assign({ sit: true }, o.chair));
  // podłoga w jodełkę, puszysty dywan
  c.fillStyle = '#8A6A48'; c.fillRect(0, 1370, W, 560); c.save(); c.beginPath(); c.rect(0, 1370, W, 560); c.clip(); for (let r = 0; r < 12; r++) for (let q = -1; q < 14; q++) { const x = q * 90, y = 1370 + r * 50; c.fillStyle = (r + q) % 2 ? '#94744E' : '#7E5E3E'; c.save(); c.translate(x, y); c.rotate((q % 2 ? 1 : -1) * .5); c.fillRect(0, 0, 100, 26); c.restore(); } c.restore();
  c.save(); c.translate(560, 1680); ell(c, 0, 0, 380, 130, '#C8C4BC'); for (let k = 0; k < 90; k++) { const a2 = hash(k) * 7, r2 = hash(k + 3); circ(c, Math.cos(a2) * 360 * r2, Math.sin(a2) * 120 * r2, 6, 'rgba(240,236,228,.5)'); } c.restore();
  // pasy księżycowego światła z żaluzji
  if (led < 1 || (o.dark ?? 0) > .5) { c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 7; k++) { c.fillStyle = 'rgba(150,170,220,.10)'; c.beginPath(); c.moveTo(380 + k * 40, 760); c.lineTo(400 + k * 40, 760); c.lineTo(500 + k * 90, 1900); c.lineTo(440 + k * 90, 1900); c.fill(); } c.restore(); }
  // łóżko: szara rama, zagłówek z lampkami, kołdra w gwiazdki
  if (o.bed) { fillRR(c, 380, 1300, 720, 420, 26, '#5A5A62'); fillRR(c, 1020, 1060, 70, 660, 20, '#6A6A72'); for (let k = 0; k < 8; k++) { const lit = (Math.floor(lt * 2) + k) % 3 !== 0; circ(c, 1055, 1090 + k * 26, 6, lit ? '#FFE6A0' : '#5A5040'); }
    fillRR(c, 400, 1270, 680, 180, 40, '#E8E4DA'); fillRR(c, 760, 1200, 300, 130, 50, '#FFFFFF'); fillRR(c, 780, 1215, 260, 100, 44, '#F2F0EA');
    if (o.bedDoll) { c.save(); c.translate(720, 1250); c.rotate(-.25); c.scale(.62, .62); lalkaHead(c, lt, Object.assign({ eyes: 'evil', grin: .9, look: 1 }, o.bedDoll)); c.restore(); }
    c.save(); c.translate(900, 1262); c.scale(.66, .66); toonHead(c, Object.assign({ kind: 'kuba', expr: o.bed.expr || 'fear', t: lt, look: o.bed.look ?? -1 }, o.bed), toonPal({ kind: 'kuba' })); c.restore();
    c.save(); c.beginPath(); rr(c, 390, 1330, 690, 360, 40); c.clip(); c.fillStyle = '#2A3354'; c.fillRect(390, 1330, 690, 360); for (let k = 0; k < 26; k++) { const sx = 400 + hash(k + 70) * 670, sy = 1350 + hash(k + 71) * 320; c.fillStyle = 'rgba(240,210,120,.7)'; c.beginPath(); for (let q = 0; q < 10; q++) { const rr2 = q % 2 ? 5 : 12, a3 = q / 10 * Math.PI * 2 - Math.PI / 2; c.lineTo(sx + Math.cos(a3) * rr2, sy + Math.sin(a3) * rr2); } c.fill(); } c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(390, 1330, 690, 16); c.restore(); }
  if (o.time) { fillRR(c, 230, 1250, 170, 150, 8, '#F2F0EA'); fillRR(c, 240, 1300, 150, 6, 2, '#D8D6D0'); budzikMini(c, 315, 1215, .8, o.time); }
  NIGHT(c, o.dark ?? (lamp > .5 ? .25 : .55), lamp > .5 ? 900 : (o.lx ?? 630), lamp > .5 ? 880 : (o.ly ?? 500), 760); }
function budzikMini(c, x, y, s, time) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -80, -50, 160, 90, 16, '#1A1C22'); fillRR(c, -68, -38, 136, 66, 8, '#0A0A0C'); c.save(); c.shadowColor = '#FF3030'; c.shadowBlur = 16; txt(c, time, 0, -4, 46, '#FF3B30', 900); c.restore(); c.restore(); }
// zbliżenie: budzik na szafce nocnej
function budzikClose(c, lt, time) { c.fillStyle = '#0A0B10'; c.fillRect(0, 0, W, H); fillRR(c, -40, 1100, W + 80, 900, 30, '#4A3020'); c.save(); c.translate(540, 960); fillRR(c, -360, -200, 720, 380, 60, '#1A1C22'); fillRR(c, -320, -160, 640, 300, 30, '#050506'); c.save(); c.shadowColor = '#FF2020'; c.shadowBlur = 50; txt(c, time, 0, -4, 230, '#FF3B30', 900); c.restore(); c.restore(); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(540, 960, 40, 540, 960, 700); g.addColorStop(0, 'rgba(255,40,40,.25)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
// zbliżenie: drzwi szafy z rysami i kluczem
function szafaClose(c, lt, o = {}) { const sh = (o.shake || 0) * Math.sin(lt * 45) * 8; c.save(); c.translate(sh, 0); c.fillStyle = '#4E321E'; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(30,16,8,.4)'; c.lineWidth = 3; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(k * 96, 0); c.bezierCurveTo(k * 96 + 30, 600, k * 96 - 20, 1200, k * 96 + 10, H); c.stroke(); } fillRR(c, 520, 0, 40, H, 0, '#1A0E08');
  c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 8; rr(c, 80, 140, 380, 700, 10); c.stroke(); rr(c, 620, 140, 380, 700, 10); c.stroke(); rr(c, 80, 960, 380, 820, 10); c.stroke(); rr(c, 620, 960, 380, 820, 10); c.stroke();
  fillRR(c, 470, 880, 140, 150, 20, '#C8A850'); fillRR(c, 528, 930, 24, 50, 6, '#1A1208'); c.save(); c.translate(540, 960); c.rotate((o.key || 0) * Math.PI / 2); fillRR(c, -12, 0, 24, 110, 6, '#B8A070'); c.strokeStyle = '#B8A070'; c.lineWidth = 16; c.beginPath(); c.arc(0, 150, 40, 0, 7); c.stroke(); c.restore();
  if (o.scratch) { c.strokeStyle = `rgba(245,226,196,${o.scratch})`; c.lineCap = 'round'; for (let k = 0; k < 5; k++) { c.lineWidth = 7 - k * .6; c.beginPath(); c.moveTo(160 + k * 60, 1150 + hash(k) * 40); c.quadraticCurveTo(190 + k * 64, 1350, 210 + k * 62, 1560); c.stroke(); } c.lineCap = 'butt'; }
  c.restore(); NIGHT(c, o.dark ?? .55, 540, 960, 700); }
// zbliżenie z góry: otwarte pudełko na strychu, w środku lalka (oczy zamknięte)
function pudloClose(c, lt) { c.fillStyle = '#4E3522'; c.fillRect(0, 0, W, H); for (let k = 0; k < 14; k++) { c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(0, k * 140, W, 4); }
  fillRR(c, 100, 560, 880, 1000, 14, '#A88458'); fillRR(c, 130, 590, 820, 940, 8, '#2A1C12'); c.save(); c.beginPath(); c.rect(130, 590, 820, 940); c.clip(); for (let k = 0; k < 30; k++) { c.fillStyle = 'rgba(230,220,190,.25)'; c.fillRect(140 + hash(k) * 780, 600 + hash(k + 2) * 900, 60, 6); }
  c.save(); c.translate(560, 1060); c.rotate(-Math.PI / 2); lalka(c, 0, 340, .95, lt, { eyes: lt > 2.4 ? 'open' : 'closed', grin: .2, look: 0 }); c.restore(); c.restore();
  c.save(); c.translate(120, 560); c.rotate(-.5); fillRR(c, 0, -60, 900, 60, 8, '#B8946A'); c.restore(); fillRR(c, 600, 380, 340, 110, 10, '#E8E0C8'); txt(c, 'NIE OTWIERAĆ', 770, 438, 40, '#A8241E', 900);
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(560, 1000, 40, 560, 1000, 700); g.addColorStop(0, 'rgba(255,200,120,.25)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); NIGHT(c, .4, 560, 1000, 700); }
// karta postaci
function kartaLalka(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'LALECZKA CHUCKY', 540, 330, 92, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z pokoju dziecka', 540, 415, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); pokojKam(c, lt, { dark: .7 }); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 0, W, H); lalka(c, 540, 1270, 1.3, lt, { eyes: 'open', grin: .7, look: 0 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: w nocy, w pokoju dziecka', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'NIE ZNOSI: gdy ktoś odwraca się do niej plecami', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
function rozmowaB(c, lt, kto) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 960); fillRR(c, -360, -640, 720, 1280, 80, '#1A1C22'); fillRR(c, -334, -614, 668, 1228, 60, '#14203A'); circ(c, 0, -360, 110, '#3A4256'); c.save(); c.translate(0, -350); c.scale(.55, .55); toonHead(c, Object.assign({ expr: 'neutral', t: lt }, BABCIA), toonPal(BABCIA)); c.restore(); txt(c, kto, 0, -170, 64, '#FFFFFF', 900); txt(c, 'połączenie · 00:0' + Math.floor(lt), 0, -100, 32, '#9AA2AB', 700); circ(c, 0, 460, 70, '#FF3B30'); c.restore(); for (let k = 0; k < 3; k++) { const ph = (lt * 1.2 + k / 3) % 1; c.save(); c.globalAlpha = 1 - ph; c.strokeStyle = '#FFFFFF'; c.lineWidth = 5; c.beginPath(); c.arc(540, 600, 120 + ph * 120, 0, 7); c.stroke(); c.restore(); } NIGHT(c, .35, 540, 960, 760); }
// ===================== TEN, KTÓRY ODPISUJE: wygląda jak prawdziwy Mikołaj =====================
// czerwona czapka z białym futrem i pomponem, rumiane policzki, wielka biała broda i wąsy, czerwony kubrak z białym futrem,
// czarny pas ze złotą klamrą, czarne buty, worek. Groza: puste czarne oczy z małymi świecącymi źrenicami i za szeroki uśmiech spod brody.
function odpisHead(c, t, o = {}) { const gr = o.grin ?? .8, ev = o.eyes !== 'kind';
  // czapka: czerwona, opadająca na bok, pompon
  c.fillStyle = '#B8121E'; c.beginPath(); c.moveTo(-118, -70); c.quadraticCurveTo(-110, -230, 20, -250); c.quadraticCurveTo(150, -250, 220, -120 + Math.sin(t * 1.2) * 6); c.lineTo(190, -96); c.quadraticCurveTo(120, -170, 60, -150); c.quadraticCurveTo(110, -110, 118, -70); c.fill();
  c.fillStyle = 'rgba(0,0,0,.18)'; c.beginPath(); c.moveTo(20, -250); c.quadraticCurveTo(150, -250, 220, -120); c.lineTo(200, -110); c.quadraticCurveTo(130, -220, 20, -236); c.fill();
  circ(c, 214, -104 + Math.sin(t * 1.2) * 6, 34, '#F4F2EE');
  // twarz: rumiana, ale szarawa
  const fg = c.createRadialGradient(-20, -10, 10, 0, 0, 120); fg.addColorStop(0, '#F2D2C0'); fg.addColorStop(.75, '#D8B0A0'); fg.addColorStop(1, '#B89080'); c.fillStyle = fg; c.beginPath(); c.ellipse(0, -10, 100, 108, 0, 0, 7); c.fill();
  for (const sx of [-1, 1]) { c.fillStyle = 'rgba(220,90,90,.45)'; c.beginPath(); c.ellipse(sx * 58, 26, 26, 18, 0, 0, 7); c.fill(); }
  // oczy
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 38, -24); if (ev) { ell(c, 0, 0, 24, 22, '#050407'); circ(c, (o.look || 0) * 6, -2, 5, '#F8F0E0'); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, (o.look || 0) * 6, -2, 10, 'rgba(255,200,120,.35)'); c.restore(); } else { c.strokeStyle = '#3A2018'; c.lineWidth = 6; c.beginPath(); c.arc(0, 4, 18, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); } c.restore(); }
  // krzaczaste białe brwi, opadające do środka
  c.fillStyle = '#F4F2EE'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 72, -66); c.quadraticCurveTo(sx * 40, -78, sx * 12, -52); c.quadraticCurveTo(sx * 40, -58, sx * 72, -50); c.fill(); }
  c.fillStyle = '#D88A80'; c.beginPath(); c.ellipse(0, 10, 18, 15, 0, 0, 7); c.fill(); // okrągły nos
  // futrzane obszycie czapki
  c.fillStyle = '#F4F2EE'; fillRR(c, -130, -110, 260, 54, 27, '#F4F2EE'); c.fillStyle = 'rgba(0,0,0,.06)'; for (let k = 0; k < 9; k++) circ(c, -112 + k * 28, -84, 10, 'rgba(0,0,0,.05)');
  // wielka broda
  c.fillStyle = '#F4F2EE'; c.beginPath(); c.moveTo(-104, 0); c.quadraticCurveTo(-140, 150, -60, 240); c.quadraticCurveTo(0, 290 + Math.sin(t * 1.3) * 6, 60, 240); c.quadraticCurveTo(140, 150, 104, 0); c.quadraticCurveTo(60, 70, 0, 66); c.quadraticCurveTo(-60, 70, -104, 0); c.fill();
  c.strokeStyle = 'rgba(160,160,170,.35)'; c.lineWidth = 3; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(k * 22, 80); c.quadraticCurveTo(k * 28, 170, k * 16, 250); c.stroke(); }
  // uśmiech: za szeroki, widoczny przez brodę
  const w = 50 + gr * 26; c.save(); c.translate(0, 70); c.fillStyle = '#2A0608'; c.beginPath(); c.moveTo(-w, -4); c.quadraticCurveTo(0, 30 + gr * 18, w, -4); c.quadraticCurveTo(0, 10, -w, -4); c.fill(); c.fillStyle = '#EDE6D0'; for (let k = -5; k <= 5; k++) { const x = k * w / 6, yy = 2 + 7 * (1 - Math.pow(k / 6, 2)); c.beginPath(); c.moveTo(x - 4, yy); c.lineTo(x + 4, yy); c.lineTo(x, yy + 10); c.fill(); } c.restore();
  // wąsy
  for (const sx of [-1, 1]) { c.fillStyle = '#FFFFFF'; c.beginPath(); c.moveTo(0, 40); c.quadraticCurveTo(sx * 50, 24, sx * 96, 50); c.quadraticCurveTo(sx * 60, 66, 0, 56); c.fill(); } }
function odpisujacy(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 170, 22, 'rgba(0,0,0,.4)');
  // nogi i czarne buty z futrem
  for (const sx of [-1, 1]) { fillRR(c, sx * 62 - 44, -560, 88, 520, 30, '#A8101C'); fillRR(c, sx * 62 - 56, -230, 112, 50, 24, '#F4F2EE'); fillRR(c, sx * 62 - 60, -190, 120, 190, 30, '#0E0C0C'); fillRR(c, sx * 62 - 70, -40, 150, 46, 20, '#0E0C0C'); }
  // kubrak: szeroki, czerwony, z białym futrem
  const g = c.createLinearGradient(-200, -1400, 200, -500); g.addColorStop(0, '#C8162A'); g.addColorStop(1, '#7A0A14'); c.fillStyle = g; c.beginPath(); c.moveTo(-150, -1380); c.quadraticCurveTo(-260, -1000, -240, -520); c.lineTo(240, -520); c.quadraticCurveTo(260, -1000, 150, -1380); c.quadraticCurveTo(0, -1430, -150, -1380); c.fill();
  fillRR(c, -250, -580, 500, 80, 36, '#F4F2EE'); fillRR(c, -26, -1380, 52, 820, 18, '#F4F2EE');
  fillRR(c, -250, -880, 500, 70, 10, '#0E0C0C'); fillRR(c, -56, -892, 112, 94, 10, '#D8B040'); fillRR(c, -34, -870, 68, 50, 6, '#0E0C0C');
  // ręce w czarnych rękawiczkach
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 190, -1320); c.rotate(sx * (.22 - (sx > 0 ? (o.reach || 0) * 1.3 : 0)) + Math.sin(t * .8 + sx) * .02); fillRR(c, -44, 0, 88, 560, 36, '#B8121E'); fillRR(c, -50, 520, 100, 60, 26, '#F4F2EE'); c.translate(0, 580); fillRR(c, -40, 0, 80, 90, 28, '#0E0C0C'); for (let f = 0; f < 4; f++) { c.save(); c.translate(-28 + f * 19, 76); c.rotate((f - 1.5) * .08); fillRR(c, -8, 0, 16, 70, 8, '#0E0C0C'); c.restore(); } c.restore(); }
  // worek na plecach, który się rusza
  if (o.sack !== false) { c.save(); c.translate(-300, -900); const mv = Math.sin(t * 5) * 10; c.fillStyle = '#6A5236'; c.beginPath(); c.moveTo(-40, -360); c.quadraticCurveTo(-230, 0 + mv, -150, 300); c.quadraticCurveTo(0, 380, 150, 300); c.quadraticCurveTo(230, 0 - mv, 40, -360); c.fill(); c.strokeStyle = 'rgba(30,20,10,.5)'; c.lineWidth = 4; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-110 + k * 66, -180); c.quadraticCurveTo(-100 + k * 66, 60, -120 + k * 76, 290); c.stroke(); } fillRR(c, -56, -380, 112, 40, 12, '#3A2A1A'); c.restore(); }
  c.save(); c.translate(0, -1560); c.rotate((o.tilt ?? .1) + Math.sin(t * .6) * .03); c.scale(1.3, 1.3); odpisHead(c, t, o); c.restore();
  c.restore(); }
// ===================== ZIMOWE OSIEDLE DOMKÓW =====================
// o.box (stara skrzynka przy lesie), o.figure {x,y,s}, o.kid, o.dusk, o.lamp (0..1)
function ulicaZima(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1100); if (o.dusk) { sky.addColorStop(0, '#2A2A54'); sky.addColorStop(1, '#C86A6A'); } else { sky.addColorStop(0, '#04060E'); sky.addColorStop(1, '#16203A'); } c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 70; k++) circ(c, hash(k) * W, hash(k + 3) * 560, 1.5, 'rgba(255,255,255,.7)'); circ(c, 860, 220, 50, '#EDE8D0');
  // las w tle
  for (let k = 0; k < 18; k++) { const x = k * 66 - 20, h = 380 + hash(k + 5) * 160; c.fillStyle = '#0A1018'; c.beginPath(); c.moveTo(x, 960 - h); c.lineTo(x - 60, 960); c.lineTo(x + 60, 960); c.fill(); c.fillStyle = 'rgba(230,236,246,.5)'; c.beginPath(); c.moveTo(x, 960 - h); c.lineTo(x - 22, 960 - h + 90); c.lineTo(x + 22, 960 - h + 90); c.fill(); }
  // domki z dwuspadowym dachem, okna, lampki
  for (const [hx, hw, col] of [[110, 300, '#6A3A2E'], [430, 280, '#4A5A6A']]) { fillRR(c, hx - hw / 2, 760, hw, 260, 4, col); c.fillStyle = '#2A1E1A'; c.beginPath(); c.moveTo(hx - hw / 2 - 30, 770); c.lineTo(hx, 600); c.lineTo(hx + hw / 2 + 30, 770); c.fill(); c.fillStyle = '#F2F4F8'; c.beginPath(); c.moveTo(hx - hw / 2 - 30, 770); c.lineTo(hx, 600); c.lineTo(hx + hw / 2 + 30, 770); c.lineTo(hx + hw / 2 + 10, 790); c.lineTo(hx, 630); c.lineTo(hx - hw / 2 - 10, 790); c.fill();
    for (const wx of [-70, 70]) { fillRR(c, hx + wx - 34, 830, 68, 80, 4, '#E8B860'); c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(hx + wx - 2, 830, 4, 80); } for (let k = 0; k < 10; k++) { const on = (Math.floor(lt * 3) + k) % 3 !== 0; circ(c, hx - hw / 2 + k * hw / 9, 772 + Math.sin(k) * 4, 6, on ? ['#FF4A4A', '#FFD23F', '#4AE08A', '#5AA8FF'][k % 4] : '#2A2A30'); } }
  // śnieg na ziemi, droga, zaspy
  c.fillStyle = '#DDE4EE'; c.fillRect(0, 1000, W, 920); c.fillStyle = '#B8C2D2'; c.beginPath(); c.moveTo(380, 1000); c.lineTo(700, 1000); c.lineTo(1000, H); c.lineTo(120, H); c.fill(); for (let k = 0; k < 40; k++) { c.fillStyle = 'rgba(160,170,190,.35)'; c.beginPath(); c.ellipse(hash(k + 20) * W, 1040 + hash(k + 21) * 860, 40, 8, 0, 0, 7); c.fill(); }
  // latarnia
  const lamp = o.lamp ?? 1; fillRR(c, 760, 640, 14, 400, 4, '#1A1A20'); fillRR(c, 740, 620, 54, 40, 10, '#1A1A20'); circ(c, 767, 664, 14, lamp > .5 ? '#FFE6B0' : '#3A3A40'); if (lamp > .5) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(767, 900, 10, 767, 900, 420); g.addColorStop(0, 'rgba(255,214,150,.4)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
  // stara skrzynka pocztowa przy lesie
  if (o.box) { c.save(); c.translate(940, 1120); fillRR(c, -10, -60, 20, 220, 4, '#3A3A40'); fillRR(c, -90, -210, 180, 170, 18, '#7A2A22'); c.fillStyle = 'rgba(90,50,30,.6)'; for (let k = 0; k < 8; k++) circ(c, -70 + hash(k) * 140, -190 + hash(k + 2) * 140, 6 + hash(k + 4) * 8, 'rgba(120,70,40,.7)'); fillRR(c, -60, -170, 120, 16, 4, '#1A0A08'); c.fillStyle = '#F2F4F8'; fillRR(c, -96, -222, 192, 22, 10, '#F2F4F8'); txt(c, 'POCZTA', 0, -90, 24, '#E8C8A0', 900); c.restore(); }
  if (o.figure) { const f = o.figure; odpisujacy(c, f.x, f.y, f.s, lt, f); }
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  snowfall(c, lt, 90, .85);
  NIGHT(c, o.dark ?? (o.dusk ? .2 : .45), o.lx ?? 767, o.ly ?? 900, 760); }
// kartka z odręcznym pismem; lines = [tekst], o.ink (kolor), o.reveal (ile znaków)
function listClose(c, lt, lines, o = {}) { c.fillStyle = o.bg || '#2A1E16'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 980); c.rotate(o.rot ?? -.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 40; fillRR(c, -400, -560, 800, 1120, 8, o.paper || '#F4EEDC'); c.shadowColor = 'transparent';
  c.strokeStyle = 'rgba(80,120,180,.25)'; c.lineWidth = 2; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-360, -340 + k * 110); c.lineTo(360, -340 + k * 110); c.stroke(); }
  let n = o.reveal ?? 9999; c.textAlign = 'left'; c.font = `italic 700 ${o.size || 68}px Georgia, serif`; c.fillStyle = o.ink || '#2A3A7A'; lines.forEach((l, i) => { const s = l.slice(0, Math.max(0, n)); n -= l.length; c.fillText(s, -340, -360 + i * 110); }); c.textAlign = 'center'; c.restore(); }
// koperta na wycieraczce
function kopertaClose(c, lt) { c.fillStyle = '#3A2A20'; c.fillRect(0, 0, W, H); fillRR(c, 90, 700, 900, 620, 30, '#6A5A3A'); for (let k = 0; k < 30; k++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(110, 720 + k * 20, 860, 6); } fillRR(c, 0, 0, W, 520, 0, '#5A3A26'); fillRR(c, 0, 500, W, 40, 0, '#3A2416');
  c.save(); c.translate(540, 1010); c.rotate(-.06); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 30; fillRR(c, -330, -200, 660, 400, 10, '#EDE6D4'); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-330, -200); c.lineTo(0, 30); c.lineTo(330, -200); c.stroke();
  circ(c, 0, 30, 56, '#9A1420'); circ(c, 0, 30, 40, '#B81E2A'); txt(c, 'M', 0, 34, 44, '#6A0A12', 900); c.font = 'italic 700 46px Georgia, serif'; c.fillStyle = '#5A1010'; c.fillText('Do Kuby', 0, 150); c.restore();
  NIGHT(c, .35, 540, 1000, 700); }
// szyba z szronem i śladami długich palców
function oknoClose(c, lt, o = {}) { c.fillStyle = '#0A1020'; c.fillRect(0, 0, W, H); for (let k = 0; k < 60; k++) circ(c, hash(k) * W, (hash(k + 4) * H + lt * 60) % H, 3, 'rgba(255,255,255,.6)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(200,220,255,.2)'; c.fillRect(0, 0, W, H); c.restore();
  for (let k = 0; k < 160; k++) { const x = hash(k + 7) * W, y = hash(k + 8) * H; c.strokeStyle = 'rgba(235,245,255,.35)'; c.lineWidth = 2; c.beginPath(); for (let q = 0; q < 6; q++) { const a = q / 6 * Math.PI * 2; c.moveTo(x, y); c.lineTo(x + Math.cos(a) * 16, y + Math.sin(a) * 16); } c.stroke(); }
  c.fillStyle = 'rgba(215,230,250,.42)'; c.fillRect(0, 0, W, H); const p = clamp((lt - .3) / 1.6);
  c.strokeStyle = 'rgba(10,16,32,.85)'; c.lineWidth = 26; c.lineCap = 'round'; for (let f = 0; f < 4; f++) { c.beginPath(); c.moveTo(250 + f * 70, 380); c.lineTo(250 + f * 70 + 30, 380 + 520 * p); c.stroke(); } c.lineCap = 'butt';
  if (o.word && lt > 1.6) { const a = clamp((lt - 1.6) / .5); c.save(); c.globalAlpha = a; c.font = '900 150px Georgia, serif'; c.textAlign = 'center'; c.fillStyle = 'rgba(6,10,24,.92)'; c.fillText(o.word, 540, 1320); c.textAlign = 'left'; c.restore(); }
  fillRR(c, 0, 0, W, 60, 0, '#E6E2DA'); fillRR(c, 0, H - 60, W, 60, 0, '#E6E2DA'); fillRR(c, 0, 0, 60, H, 0, '#E6E2DA'); fillRR(c, W - 60, 0, 60, H, 0, '#E6E2DA'); }
// telefon z powiadomieniem albo zdjęciem
function telClose(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 960); c.rotate(-.02); fillRR(c, -360, -660, 720, 1320, 80, '#1A1C22'); fillRR(c, -334, -634, 668, 1268, 60, '#0A0C14'); c.save(); c.beginPath(); rr(c, -334, -634, 668, 1268, 60); c.clip();
  if (o.photo) { c.save(); c.translate(-334, -634); c.scale(668 / 1080, 1268 / 1920); o.photo(c); c.restore(); c.fillStyle = 'rgba(160,200,255,.08)'; c.fillRect(-334, -634, 668, 1268); txt(c, o.time || '03:07', 230, -560, 30, '#FFFFFF', 800); }
  else { txt(c, o.clock || '23:41', 0, -380, 150, '#FFFFFF', 700); txt(c, 'czwartek, 5 grudnia', 0, -270, 34, '#C9CDD2', 700); }
  if (o.notif) { const a = eout(clamp((lt - .5) / .4)); c.save(); c.translate(0, -120 + (1 - a) * -80); c.globalAlpha = a; fillRR(c, -300, -80, 600, 170, 30, 'rgba(240,240,245,.95)'); circ(c, -230, 0, 44, '#C81E2A'); txt(c, '🎅', -230, 4, 50, '#FFF', 900); c.textAlign = 'left'; c.font = '900 34px Inter, sans-serif'; c.fillStyle = '#14161B'; c.fillText(o.notif[0], -170, -12); c.font = '700 30px Inter, sans-serif'; c.fillStyle = '#4A4E58'; c.fillText(o.notif[1], -170, 36); c.textAlign = 'center'; c.restore(); }
  c.restore(); c.restore(); }
// klamka drzwi (zbliżenie)
function klamkaClose(c, lt, turn) { c.fillStyle = '#5A3E28'; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(30,18,10,.35)'; c.lineWidth = 3; for (let k = 0; k < 10; k++) { c.beginPath(); c.moveTo(k * 120, 0); c.bezierCurveTo(k * 120 + 40, 600, k * 120 - 30, 1200, k * 120, H); c.stroke(); } fillRR(c, 0, 0, 120, H, 0, '#E6E2DA');
  c.save(); c.translate(400, 960); fillRR(c, -60, -200, 120, 420, 30, '#C8C4BC'); circ(c, 0, 120, 26, '#2A2A30'); c.save(); c.rotate(turn * .6); fillRR(c, -20, -30, 380, 60, 30, '#D8D4CC'); fillRR(c, -20, -30, 380, 20, 10, '#F2F0EA'); circ(c, 0, 0, 50, '#D8D4CC'); c.restore(); c.restore(); c.fillStyle = 'rgba(255,220,160,.18)'; c.fillRect(0, H - 90, W, 90); NIGHT(c, .55, 400, 960, 600); }
// pudełko z kokardą (zbliżenie) i telefon w środku
function prezentClose(c, lt, open) { c.fillStyle = '#2A1E16'; c.fillRect(0, 0, W, H); c.fillStyle = '#7A5A3A'; c.fillRect(0, 1300, W, 620); c.save(); c.translate(540, 1150); fillRR(c, -320, -200, 640, 420, 20, '#1E5A3A'); fillRR(c, -40, -200, 80, 420, 6, '#C8302A');
  if (open < .5) { fillRR(c, -340, -260, 680, 90, 18, '#2A6A48'); fillRR(c, -40, -260, 80, 90, 6, '#C8302A'); for (const sx of [-1, 1]) { c.save(); c.scale(sx, 1); c.fillStyle = '#C8302A'; c.beginPath(); c.ellipse(90, -290, 100, 50, -.4, 0, 7); c.fill(); c.restore(); } }
  else { fillRR(c, -300, -200, 600, 40, 6, '#0A0A0C'); c.save(); c.translate(0, -230 - (open - .5) * 400); fillRR(c, -120, -220, 240, 440, 30, '#14161B'); fillRR(c, -104, -204, 208, 408, 20, '#2A4A7A'); txt(c, '1 nowe zdjęcie', 0, 0, 24, '#FFFFFF', 800); c.restore(); }
  c.restore(); NIGHT(c, .45, 540, 1000, 700); }
// świąteczny pokój Kuby: drzwi (lewo), choinka, okno (środek-prawo), łóżko, szafka z budzikiem
// o.bed {expr}, o.open (okno otwarte 0..1), o.door 0..1, o.hand, o.gift, o.time, o.dark
function pokojSwieta(c, lt, o = {}) { c.fillStyle = '#E8D8C0'; c.fillRect(0, 0, W, 1360); for (let x = 0; x < W; x += 60) { c.fillStyle = (x / 60) % 2 ? 'rgba(160,60,50,.12)' : 'rgba(255,255,255,.05)'; c.fillRect(x, 0, 30, 1360); } fillRR(c, 0, 1300, W, 60, 0, '#8A5A3A');
  // girlanda pod sufitem
  c.strokeStyle = '#2A4A2A'; c.lineWidth = 14; c.beginPath(); c.moveTo(0, 60); c.quadraticCurveTo(540, 170, W, 60); c.stroke(); for (let k = 0; k < 16; k++) { const t = k / 15, x = t * W, y = 60 + Math.sin(t * Math.PI) * 55; const on = (Math.floor(lt * 2) + k) % 3 !== 0; circ(c, x, y + 16, 9, on ? ['#FF4A4A', '#FFD23F', '#4AE08A', '#5AA8FF'][k % 4] : '#3A3A40'); }
  // drzwi do pokoju (lewo)
  const dr = o.door || 0; fillRR(c, 30, 380, 300, 940, 6, '#3A2616'); const hg = c.createLinearGradient(44, 0, 316, 0); hg.addColorStop(0, dr > 0 ? '#6A4A30' : '#0A0608'); hg.addColorStop(1, '#0A0608'); c.fillStyle = hg; c.fillRect(44, 394, 272, 926); c.save(); c.translate(44, 394); c.scale(1 - dr * .8, 1); fillRR(c, 0, 0, 272, 926, 4, '#7A5434'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 4; rr(c, 30, 40, 212, 360, 6); c.stroke(); rr(c, 30, 460, 212, 420, 6); c.stroke(); fillRR(c, 220, 470, 40, 14, 6, '#D8D4CC'); c.restore();
  if (o.hand && dr > 0) { c.save(); c.translate(70 + dr * 120, 860); for (let f = 0; f < 4; f++) { c.save(); c.translate(0, f * 22); c.rotate(.1 * f); fillRR(c, 0, -8, 170 + f * 10, 16, 8, '#0A0A0C'); c.restore(); } fillRR(c, -80, -30, 90, 110, 20, '#0A0A0C'); fillRR(c, -200, -20, 130, 90, 20, '#4A0E14'); c.restore(); }
  // choinka z lampkami
  c.save(); c.translate(440, 1300); fillRR(c, -20, -60, 40, 60, 4, '#5A3A20'); for (let k = 0; k < 4; k++) { c.fillStyle = ['#1E5A32', '#22663A', '#287042', '#2E7A48'][k]; c.beginPath(); c.moveTo(0, -560 + k * 110); c.lineTo(-150 + k * 20 - 40 * (3 - k) / 3, -280 + k * 70 - 0); c.lineTo(150 - k * 20 + 40 * (3 - k) / 3, -280 + k * 70); c.fill(); } for (let k = 0; k < 18; k++) { const on = (Math.floor(lt * 3) + k) % 2 === 0; circ(c, -110 + hash(k + 50) * 220, -500 + hash(k + 51) * 420, 7, on ? ['#FFD23F', '#FF4A4A', '#5AA8FF'][k % 3] : '#2A3A2A'); } c.fillStyle = '#FFD23F'; c.beginPath(); for (let q = 0; q < 10; q++) { const r = q % 2 ? 14 : 34, a = q / 10 * Math.PI * 2 - Math.PI / 2; c.lineTo(Math.cos(a) * r, -580 + Math.sin(a) * r); } c.fill(); c.restore();
  // okno: zimowa noc, latarnia; o.open → skrzydło uchylone, firanka faluje, śnieg wpada
  const op = o.open || 0; c.save(); c.translate(780, 0); fillRR(c, -220, 240, 440, 640, 8, '#F2F0EA'); c.fillStyle = '#08101E'; c.fillRect(-200, 260, 400, 600); for (let k = 0; k < 30; k++) circ(c, -190 + hash(k) * 380, 270 + ((hash(k + 1) * 600 + lt * 50) % 600), 3, 'rgba(255,255,255,.7)'); fillRR(c, -200, 700, 400, 160, 0, '#DDE4EE'); fillRR(c, 120, 520, 10, 200, 2, '#1A1A20'); circ(c, 125, 520, 12, '#FFE6B0');
  if (o.figWin) odpisujacy(c, 60, 860, .2, lt, { sack: true });
  fillRR(c, -8, 260, 16, 600, 0, '#F2F0EA'); if (op > 0) { c.save(); c.translate(200, 260); c.scale(1 - op * .7, 1); fillRR(c, -200, 0, 200, 600, 4, 'rgba(220,230,240,.25)'); c.strokeStyle = '#F2F0EA'; c.lineWidth = 16; rr(c, -200, 0, 200, 600, 4); c.stroke(); c.restore(); } else fillRR(c, -200, 550, 400, 14, 0, '#F2F0EA');
  const wv = op * Math.sin(lt * 4) * 40; c.fillStyle = 'rgba(250,246,236,.75)'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 220, 220); c.lineTo(sx * 110, 220); c.quadraticCurveTo(sx * 150 + wv, 560, sx * 190 + wv * 1.5, 900); c.lineTo(sx * 250, 900); c.fill(); } fillRR(c, -260, 210, 520, 18, 6, '#8A6440'); fillRR(c, -240, 880, 480, 26, 6, '#F2F0EA'); c.restore();
  if (op > 0) for (let k = 0; k < 40; k++) { const p = (lt * .6 + hash(k)) % 1; circ(c, 780 + (hash(k + 2) - .5) * 400 - p * 300, 600 + p * 900, 4, `rgba(255,255,255,${.8 * (1 - p)})`); }
  // podłoga
  const fl = c.createLinearGradient(0, 1360, 0, H); fl.addColorStop(0, '#8A6440'); fl.addColorStop(1, '#5A3E28'); c.fillStyle = fl; c.fillRect(0, 1360, W, 560); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, 1380 + k * 60, W, 3); }
  // szafka nocna z budzikiem
  fillRR(c, 300, 1250, 160, 150, 8, '#6A4A30'); if (o.time) budzikMini(c, 380, 1215, .8, o.time);
  // łóżko z kocem w kratę i Kubą
  if (o.bed) { fillRR(c, 480, 1300, 620, 420, 26, '#6A4A30'); fillRR(c, 1030, 1080, 60, 640, 14, '#6A4A30'); fillRR(c, 500, 1270, 580, 180, 40, '#F2EEE6'); fillRR(c, 760, 1200, 300, 130, 50, '#FFFFFF');
    c.save(); c.translate(900, 1262); c.scale(.66, .66); toonHead(c, Object.assign({ kind: 'kuba', expr: o.bed.expr || 'fear', t: lt, look: o.bed.look ?? -1 }, o.bed), toonPal({ kind: 'kuba' })); c.restore();
    c.save(); c.beginPath(); rr(c, 490, 1330, 590, 360, 40); c.clip(); c.fillStyle = '#A8302A'; c.fillRect(490, 1330, 590, 360); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(30,30,30,.25)'; c.fillRect(490 + k * 70, 1330, 22, 360); c.fillRect(490, 1340 + k * 44, 590, 12); } c.restore(); }
  if (o.gift) { c.save(); c.translate(700, 1780); fillRR(c, -90, -110, 180, 120, 10, '#1E5A3A'); fillRR(c, -14, -110, 28, 120, 4, '#C8302A'); fillRR(c, -100, -130, 200, 34, 10, '#2A6A48'); c.fillStyle = '#C8302A'; c.beginPath(); c.ellipse(-30, -146, 34, 18, -.4, 0, 7); c.ellipse(30, -146, 34, 18, .4, 0, 7); c.fill(); c.restore(); }
  NIGHT(c, o.dark ?? .58, o.lx ?? 780, o.ly ?? 560, 760); }
// karta postaci
function kartaOdpis(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'TEN, KTÓRY ODPISUJE', 540, 330, 82, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z listów do Mikołaja', 540, 415, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); ulicaZima(c, lt, { dark: .5 }); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 0, W, H); odpisujacy(c, 560, 1900, .62, lt, {}); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: w nocy przed Mikołajkami', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'ZABIERA: tych, którzy łamią obietnice', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// ===================== BIAŁY BUS: kierowca =====================
// głowa w układzie (0,0), ok. 100 promienia: zapadnięta blada twarz, szary kaszkiet, okrągłe okulary z odblaskiem, za szeroki uśmiech
// o.grin 0..1, o.glare 0..1 (odblask w okularach zasłania oczy), o.look
function kierHead(c, t, o = {}) { const gr = o.grin ?? .7, gl = o.glare ?? .6;
  for (const sx of [-1, 1]) ell(c, sx * 92, 4, 16, 28, '#B8A898');
  const fg = c.createRadialGradient(-20, -20, 10, 0, 0, 140); fg.addColorStop(0, '#E2DAD0'); fg.addColorStop(.7, '#C8BCB0'); fg.addColorStop(1, '#9A8C80'); c.fillStyle = fg; c.beginPath(); c.ellipse(0, 6, 90, 122, 0, 0, 7); c.fill();
  // zapadnięte policzki i oczodoły
  for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 52, 50, 4, sx * 52, 50, 60); g.addColorStop(0, 'rgba(70,50,50,.35)'); g.addColorStop(1, 'rgba(70,50,50,0)'); c.fillStyle = g; c.fillRect(sx * 52 - 60, -10, 120, 120); const e = c.createRadialGradient(sx * 36, -18, 4, sx * 36, -18, 44); e.addColorStop(0, 'rgba(40,20,26,.75)'); e.addColorStop(1, 'rgba(40,20,26,0)'); c.fillStyle = e; c.fillRect(sx * 36 - 50, -70, 100, 100); }
  // oczy: małe, jasne źrenice, czerwone obwódki
  for (const sx of [-1, 1]) { ell(c, sx * 36, -18, 17, 11, '#EDE6D8'); circ(c, sx * 36 + (o.look || 0) * 5, -18, 5, '#0A0A0C'); c.strokeStyle = 'rgba(170,40,50,.7)'; c.lineWidth = 2.5; c.beginPath(); c.ellipse(sx * 36, -18, 18, 12, 0, 0, 7); c.stroke(); }
  // okulary w cienkich drucianych oprawkach z odblaskiem
  c.strokeStyle = '#2A2A2E'; c.lineWidth = 4; for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 36, -16, 28, 0, 7); c.stroke(); c.beginPath(); c.moveTo(sx * 64, -20); c.lineTo(sx * 90, -26); c.stroke(); } c.beginPath(); c.moveTo(-8, -18); c.quadraticCurveTo(0, -24, 8, -18); c.stroke();
  if (gl > 0) for (const sx of [-1, 1]) { c.save(); c.beginPath(); c.arc(sx * 36, -16, 26, 0, 7); c.clip(); c.globalAlpha = gl; const g = c.createLinearGradient(sx * 36 - 26, -42, sx * 36 + 26, 10); g.addColorStop(0, 'rgba(255,255,240,.0)'); g.addColorStop(.35, 'rgba(255,255,240,.95)'); g.addColorStop(.6, 'rgba(255,240,200,.6)'); g.addColorStop(1, 'rgba(255,255,240,0)'); c.fillStyle = g; c.fillRect(sx * 36 - 30, -46, 60, 60); c.restore(); }
  // brwi uniesione
  c.strokeStyle = '#4A4038'; c.lineWidth = 6; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 60, -56); c.quadraticCurveTo(sx * 36, -66, sx * 14, -54); c.stroke(); }
  // nos długi
  c.fillStyle = 'rgba(120,90,80,.4)'; c.beginPath(); c.moveTo(0, -14); c.lineTo(-12, 34); c.quadraticCurveTo(0, 42, 12, 34); c.fill();
  // zarost
  for (let k = 0; k < 120; k++) { const a = Math.PI * (.12 + .76 * hash(k + 90)), r2 = 60 + hash(k + 91) * 60; circ(c, Math.cos(a) * r2 * .95, 30 + Math.sin(a) * r2 * .8, 1.8, 'rgba(60,50,46,.45)'); }
  // uśmiech: od ucha do ucha, dużo zębów
  const w = 48 + gr * 34, dh = 10 + gr * 26; c.save(); c.translate(0, 62); c.fillStyle = '#1E0408'; c.beginPath(); c.moveTo(-w, -8 - gr * 10); c.quadraticCurveTo(0, dh + 14, w, -8 - gr * 10); c.quadraticCurveTo(0, 4, -w, -8 - gr * 10); c.fill();
  c.save(); c.clip(); c.fillStyle = '#EAE2CC'; for (let k = -7; k <= 7; k++) { const x = k * w / 8; fillRR(c, x - w / 18, -6, w / 9 - 2, 16, 3, '#EAE2CC'); fillRR(c, x - w / 18 + 2, dh - 4, w / 9 - 4, 14, 3, '#D8D0B8'); } c.restore();
  c.strokeStyle = 'rgba(70,30,30,.5)'; c.lineWidth = 3; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * w, -8 - gr * 10); c.quadraticCurveTo(sx * (w + 10), -20 - gr * 10, sx * (w + 4), -30 - gr * 10); c.stroke(); } c.restore();
  // kaszkiet: szary, z daszkiem
  c.fillStyle = '#4A4E54'; c.beginPath(); c.moveTo(-98, -64); c.quadraticCurveTo(-110, -150, 0, -150); c.quadraticCurveTo(116, -150, 104, -70); c.quadraticCurveTo(0, -94, -98, -64); c.fill();
  c.fillStyle = '#3A3E44'; c.beginPath(); c.moveTo(-96, -66); c.quadraticCurveTo(-20, -104, 120, -62); c.quadraticCurveTo(40, -40, -96, -56); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-40, -146); c.quadraticCurveTo(10, -110, 0, -80); c.stroke(); circ(c, 4, -148, 6, '#3A3E44'); }
// cały kierowca: wysoki, chudy, szara kurtka robocza z odblaskiem, czarne rękawiczki; y = stopy; o.reach (ręka do przodu)
function kierowca(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 140, 20, 'rgba(0,0,0,.4)');
  for (const sx of [-1, 1]) { fillRR(c, sx * 46 - 34, -640, 68, 600, 26, '#23262C'); fillRR(c, sx * 46 - 44, -50, 104, 50, 20, '#0E0E10'); }
  const g = c.createLinearGradient(-160, -1500, 160, -600); g.addColorStop(0, '#9AA0A6'); g.addColorStop(1, '#5A6066'); c.fillStyle = g; c.beginPath(); c.moveTo(-120, -1480); c.quadraticCurveTo(-190, -1100, -170, -600); c.lineTo(170, -600); c.quadraticCurveTo(190, -1100, 120, -1480); c.quadraticCurveTo(0, -1510, -120, -1480); c.fill();
  fillRR(c, -172, -880, 344, 34, 0, '#C9CDD2'); fillRR(c, -172, -874, 344, 10, 0, '#E8EEF2'); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -1470); c.lineTo(0, -610); c.stroke(); fillRR(c, -120, -760, 90, 70, 8, '#4E545A'); fillRR(c, 30, -760, 90, 70, 8, '#4E545A');
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 140, -1440); c.rotate(sx * .12 - (sx > 0 ? (o.reach || 0) * 1.2 : 0) + Math.sin(t * .7 + sx) * .02); fillRR(c, -36, 0, 72, 640, 30, '#7A8086'); c.translate(0, 640); fillRR(c, -34, 0, 68, 80, 24, '#0E0E10'); for (let f = 0; f < 4; f++) fillRR(c, -26 + f * 16, 66, 13, 74 + (f === 1 || f === 2 ? 10 : 0), 6, '#0E0E10'); c.restore(); }
  c.fillStyle = '#5A6066'; c.beginPath(); c.moveTo(-70, -1490); c.lineTo(0, -1420); c.lineTo(70, -1490); c.fill();
  c.save(); c.translate(0, -1620); c.rotate((o.tilt ?? .12) + Math.sin(t * .6) * .03); c.scale(1.25, 1.25); kierHead(c, t, o); c.restore();
  c.restore(); }
// ===================== BIAŁY BUS: pojazd =====================
// widok z boku, kabina z lewej; x = środek, y = ziemia; o.lights, o.driver (0..1), o.door (0..1 odsunięcie bocznych drzwi), o.bag (plecak w środku), o.smoke
function busVan(c, lt, x, y, s, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 500, 30, 'rgba(0,0,0,.55)');
  // nadwozie
  const g = c.createLinearGradient(0, -560, 0, -40); g.addColorStop(0, '#F2F2EC'); g.addColorStop(.7, '#D8D8D0'); g.addColorStop(1, '#8A8070'); c.fillStyle = g;
  c.beginPath(); c.moveTo(-470, -90); c.lineTo(-470, -250); c.quadraticCurveTo(-460, -300, -400, -320); c.lineTo(-300, -500); c.quadraticCurveTo(-280, -560, -200, -560); c.lineTo(440, -560); c.quadraticCurveTo(470, -560, 470, -520); c.lineTo(470, -90); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(60,60,60,.35)'; c.lineWidth = 4; c.stroke();
  // brud i rdza
  for (let k = 0; k < 26; k++) { c.fillStyle = `rgba(${110 + hash(k) * 40},${70 + hash(k + 1) * 30},40,${.25 + hash(k + 2) * .35})`; c.beginPath(); c.ellipse(-440 + hash(k + 3) * 890, -110 - hash(k + 4) * 160, 10 + hash(k + 5) * 26, 6 + hash(k + 6) * 12, 0, 0, 7); c.fill(); }
  const dirt = c.createLinearGradient(0, -260, 0, -90); dirt.addColorStop(0, 'rgba(110,90,60,0)'); dirt.addColorStop(1, 'rgba(90,70,50,.7)'); c.fillStyle = dirt; c.fillRect(-470, -260, 940, 170);
  // szyba kabiny (jedyne okno) + kierowca
  c.save(); c.beginPath(); c.moveTo(-386, -330); c.lineTo(-296, -490); c.lineTo(-190, -490); c.lineTo(-190, -330); c.closePath(); c.fillStyle = '#0A0C12'; c.fill(); c.clip();
  if (o.driver) { c.save(); c.globalAlpha = o.driver; c.translate(-250, -360); c.scale(.62, .62); kierHead(c, lt, { grin: o.grin ?? .6, glare: .9, look: -1 }); c.restore(); }
  c.fillStyle = 'rgba(160,190,220,.12)'; c.beginPath(); c.moveTo(-320, -490); c.lineTo(-280, -490); c.lineTo(-360, -330); c.lineTo(-386, -330); c.fill(); c.restore();
  c.strokeStyle = 'rgba(60,60,60,.5)'; c.lineWidth = 5; c.beginPath(); c.moveTo(-180, -500); c.lineTo(-180, -100); c.stroke(); fillRR(c, -230, -300, 40, 12, 6, '#5A5A5A');
  // lusterko
  fillRR(c, -420, -420, 30, 60, 8, '#2A2A2E');
  // boczne drzwi przesuwne: kontur i otwór
  const dx = (o.door || 0) * 290; fillRR(c, -120, -500, 300, 410, 6, '#06070A');
  if (o.door) { c.save(); c.beginPath(); c.rect(-120, -500, 300, 410); c.clip(); const ig = c.createRadialGradient(30, -300, 10, 30, -300, 260); ig.addColorStop(0, 'rgba(60,50,46,.5)'); ig.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = ig; c.fillRect(-120, -500, 300, 410);
    if (o.bag) { c.save(); c.translate(-10, -170); c.rotate(-.2); fillRR(c, -60, -80, 120, 140, 26, '#E8B020'); fillRR(c, -44, -10, 88, 54, 12, '#C8901A'); fillRR(c, -40, -96, 80, 24, 12, '#3A3A3E'); c.restore(); c.save(); c.translate(-30, -250); c.rotate(.3 + Math.sin(lt * 2) * .2); c.strokeStyle = '#C9CDD2'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 30); c.stroke(); txt(c, '⚽', 0, 48, 30, '#FFFFFF', 900); c.restore(); }
    if (o.eyes) for (const sx of [-1, 1]) { circ(c, 110 + sx * 16, -380, 5, `rgba(255,240,220,${o.eyes * (.6 + .4 * Math.sin(lt * 3))})`); }
    c.restore(); }
  c.save(); c.translate(dx, 0); const dg = c.createLinearGradient(0, -500, 0, -90); dg.addColorStop(0, '#EEEEE8'); dg.addColorStop(1, '#9A9080'); fillRR(c, -120, -500, 300, 410, 6, dg); c.strokeStyle = 'rgba(60,60,60,.45)'; c.lineWidth = 4; rr(c, -120, -500, 300, 410, 6); c.stroke(); fillRR(c, -100, -300, 50, 14, 6, '#4A4A4A'); fillRR(c, -120, -96, 300, 10, 2, '#2A2A2A'); c.restore();
  // listwa, zderzak, brak tablicy (pusta, brudna ramka)
  fillRR(c, -480, -110, 960, 40, 10, '#3A3A3E'); fillRR(c, -478, -200, 70, 46, 6, '#C8C2B0'); txt(c, '', -443, -176, 20, '#555', 900);
  // reflektor i światło
  fillRR(c, -478, -290, 34, 56, 10, o.lights ? '#FFF6D0' : '#BDBAB0');
  if (o.lights) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(-480, -262, 8, -900, -120, 700); lg.addColorStop(0, 'rgba(255,245,200,.75)'); lg.addColorStop(1, 'rgba(255,245,200,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(-478, -290); c.lineTo(-1500, -500); c.lineTo(-1500, 200); c.lineTo(-478, -234); c.fill(); circ(c, -470, -262, 46, 'rgba(255,250,220,.5)'); c.restore(); }
  // tylne światło
  fillRR(c, 452, -330, 22, 90, 6, '#B01818'); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 470, -286, 50, 'rgba(255,40,40,.35)'); c.restore();
  // koła
  for (const wx of [-290, 300]) { circ(c, wx, -60, 86, '#0C0C0E'); circ(c, wx, -60, 44, '#5A5C60'); circ(c, wx, -60, 14, '#2A2A2E'); c.fillStyle = '#2A2A2A'; c.beginPath(); c.arc(wx, -70, 104, Math.PI, 0); c.lineTo(wx + 104, -90); c.lineTo(wx - 104, -90); c.fill(); }
  ell(c, 0, -556, 400, 10, 'rgba(240,244,250,.9)');
  // spaliny
  if (o.smoke !== false) for (let k = 0; k < 6; k++) { const p = ((lt * .6 + k / 6) % 1); c.fillStyle = `rgba(200,205,215,${.28 * (1 - p)})`; c.beginPath(); c.arc(500 + p * 160, -70 - p * 120, 16 + p * 46, 0, 7); c.fill(); }
  c.restore(); }
// widok z przodu (bus jedzie za Kubą): x,y = środek dołu
function busFront(c, lt, x, y, s, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 300, 24, 'rgba(0,0,0,.5)');
  const g = c.createLinearGradient(0, -620, 0, 0); g.addColorStop(0, '#E8E8E2'); g.addColorStop(1, '#8A8478'); fillRR(c, -260, -620, 520, 560, 40, g);
  fillRR(c, -220, -580, 440, 200, 24, '#07080C'); if (o.driver) { c.save(); c.beginPath(); rr(c, -220, -580, 440, 200, 24); c.clip(); c.translate(o.dx ?? 80, o.dy ?? -430); c.scale(o.ds ?? .6, o.ds ?? .6); kierHead(c, lt, { grin: .8, glare: o.glare ?? 1 }); c.restore(); }
  c.fillStyle = 'rgba(180,200,230,.12)'; c.beginPath(); c.moveTo(-200, -580); c.lineTo(-120, -580); c.lineTo(-200, -400); c.fill();
  fillRR(c, -270, -170, 540, 90, 20, '#3A3A3E'); fillRR(c, -80, -150, 160, 46, 6, '#C8C2B0');
  for (const sx of [-1, 1]) { fillRR(c, sx * 190 - 50, -300, 100, 60, 18, '#FFF6D0'); }
  for (const sx of [-1, 1]) { fillRR(c, sx * 260 - 30, -60, 60, 70, 12, '#0C0C0E'); }
  c.restore();
  if (o.lights !== false) { c.save(); c.globalCompositeOperation = 'lighter'; for (const sx of [-1, 1]) { const hx = x + sx * 190 * s, hy = y - 270 * s; const lg = c.createRadialGradient(hx, hy, 4, hx, hy, 420 * s + 120); lg.addColorStop(0, 'rgba(255,250,220,.95)'); lg.addColorStop(.25, 'rgba(255,240,190,.35)'); lg.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = lg; c.fillRect(hx - 800, hy - 800, 1600, 1600); } c.restore(); } }
// zbliżenie: tył busa, brudne drzwi, napisane palcem POMOCY, brak tablicy
function busRear(c, lt, o = {}) { c.fillStyle = '#0A0D16'; c.fillRect(0, 0, W, H); c.fillStyle = '#1A1E28'; c.fillRect(0, 1500, W, 420);
  const g = c.createLinearGradient(0, 200, 0, 1500); g.addColorStop(0, '#E8E8E2'); g.addColorStop(.6, '#BEB8AC'); g.addColorStop(1, '#7A7060'); fillRR(c, 90, 200, 900, 1300, 40, g);
  c.strokeStyle = 'rgba(40,40,40,.6)'; c.lineWidth = 8; c.beginPath(); c.moveTo(540, 210); c.lineTo(540, 1490); c.stroke(); fillRR(c, 500, 820, 26, 120, 8, '#3A3A3E'); fillRR(c, 556, 820, 26, 120, 8, '#3A3A3E');
  for (let k = 0; k < 90; k++) { c.fillStyle = `rgba(${100 + hash(k) * 40},${80 + hash(k + 1) * 30},50,${.15 + hash(k + 2) * .3})`; c.beginPath(); c.ellipse(100 + hash(k + 3) * 880, 300 + hash(k + 4) * 1180, 8 + hash(k + 5) * 40, 6 + hash(k + 6) * 20, hash(k) * 3, 0, 7); c.fill(); }
  const dirt = c.createLinearGradient(0, 700, 0, 1500); dirt.addColorStop(0, 'rgba(100,80,55,.15)'); dirt.addColorStop(1, 'rgba(80,62,45,.8)'); c.fillStyle = dirt; c.fillRect(90, 700, 900, 800);
  // napis palcem (czystsze smugi), pojawia się
  const rv = clamp(o.write ?? 1); c.save(); c.globalAlpha = .9; c.translate(540, 640); c.rotate(-.05); c.font = "italic 900 150px Inter, sans-serif"; c.textAlign = 'center'; c.textBaseline = 'middle'; const word = 'POMOCY'; const n = Math.floor(word.length * rv + .001); c.lineWidth = 16; c.strokeStyle = 'rgba(245,244,236,.95)'; c.lineJoin = 'round'; c.strokeText(word.slice(0, n), 0, 0); c.fillStyle = 'rgba(200,190,170,.5)'; c.fillText(word.slice(0, n), 0, 0); c.restore();
  // odcisk dłoni od środka (mały)
  if (o.hand) { c.save(); c.globalAlpha = o.hand; c.translate(760, 1060); c.fillStyle = 'rgba(245,244,236,.85)'; c.beginPath(); c.ellipse(0, 0, 40, 48, 0, 0, 7); c.fill(); for (let f = 0; f < 5; f++) { c.save(); c.rotate(-.6 + f * .3); fillRR(c, -9, -110, 18, 64, 9, 'rgba(245,244,236,.85)'); c.restore(); } c.restore(); }
  // światła i pusta ramka tablicy
  for (const sx of [-1, 1]) { fillRR(c, 540 + sx * 420 - 40, 960, 80, 300, 16, '#9A1010'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(540 + sx * 420, 1110, 10, 540 + sx * 420, 1110, 300); lg.addColorStop(0, 'rgba(255,40,40,.55)'); lg.addColorStop(1, 'rgba(255,40,40,0)'); c.fillStyle = lg; c.fillRect(0, 700, W, 900); c.restore(); }
  fillRR(c, 60, 1380, 960, 110, 20, '#2A2A2E'); fillRR(c, 360, 1260, 360, 100, 8, '#5A5448'); c.strokeStyle = '#2A2A2E'; c.lineWidth = 6; rr(c, 360, 1260, 360, 100, 8); c.stroke(); for (const sx of [-1, 1]) circ(c, 540 + sx * 150, 1310, 8, '#2A2A2E');
  for (let k = 0; k < 8; k++) { const p = ((lt * .6 + k / 8) % 1); c.fillStyle = `rgba(200,205,215,${.3 * (1 - p)})`; c.beginPath(); c.arc(220 + p * 60, 1540 - p * 260, 30 + p * 80, 0, 7); c.fill(); }
  snow(c, lt, 60, .7); NIGHT(c, .35, 540, 900, 760); }
// ===================== ulica pod szkołą po zmroku =====================
// o.bus {x,s,lights,driver,door,bag}, o.kid {x,y,s,o}, o.dark
function ulicaSzkola(c, lt, o = {}) { schoolOutside(c, lt);
  // ogrodzenie i furtka
  c.fillStyle = '#1E2230'; for (let k = 0; k < 28; k++) c.fillRect(k * 40, 1110, 8, 130); c.fillRect(0, 1110, W, 10); c.fillRect(0, 1200, W, 8);
  // latarnia
  c.fillStyle = '#1E2330'; c.fillRect(150, 700, 16, 720); fillRR(c, 110, 690, 96, 24, 10, '#2E3446'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(158, 710, 6, 158, 1100, 560); lg.addColorStop(0, 'rgba(255,214,140,.55)'); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(140, 710); c.lineTo(176, 710); c.lineTo(520, 1560); c.lineTo(-220, 1560); c.fill(); c.restore();
  // jezdnia
  c.fillStyle = '#1A1D24'; c.fillRect(0, 1420, W, 500); c.fillStyle = '#C9CED8'; c.fillRect(0, 1410, W, 16); for (let i = 0; i < 6; i++) fillRR(c, i * 220 - 40, 1760, 130, 12, 4, 'rgba(230,230,210,.35)'); for (let i = 0; i < 14; i++) ell(c, hash(i + 50) * W, 1414, 50, 9, '#EEF2F8');
  if (o.bus) { const b = o.bus; busVan(c, lt, b.x ?? 620, b.y ?? 1640, b.s ?? .78, b); }
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  snowfall(c, lt, 70, .8); NIGHT(c, o.dark ?? .38, o.lx ?? 158, o.ly ?? 1100, 620); }
// ===================== garaże: Kuba idzie, z tyłu reflektory busa =====================
// o.dist 0..1 (jak blisko bus), o.kidExpr, o.run
function garazeIdzie(c, lt, o = {}) { garagesBg(c, lt, {}); const d = o.dist ?? .3;
  NIGHT(c, .35, 760, 1200, 700); busFront(c, lt, 780, 1340 + d * 220, .3 + d * .42, { driver: d > .45 });
  toon(c, 330, 1900, .95, { kind: 'kuba', home: false, t: lt, expr: o.kidExpr || 'fear', walk: lt * (o.run ? 14 : 7), look: o.look ?? 1 });
  breathPuff(c, 380, 1130, lt);
  snowfall(c, lt, 60, .7); }
// widok z okna: bus pod blokiem, obok kierowca patrzy w górę
function oknoBus(c, lt, o = {}) { yardFromWindow(c, lt, {}); c.save(); c.beginPath(); c.rect(137, 660, 806, 760); c.clip(); busVan(c, lt, 660, 1300, .36, { lights: o.lights, smoke: true }); if (o.fig) kierowca(c, 470, 1330, .17, lt, { a: o.fig, grin: 1, glare: 1, tilt: -.25 }); c.restore(); }
// wizjer: rybie oko na klatkę; o.face 0..1 (twarz kierowcy przy wizjerze), o.light
function wizjerView(c, lt, o = {}) { c.fillStyle = '#020204'; c.fillRect(0, 0, W, H); const r = 430; c.save(); c.beginPath(); c.arc(540, 960, r, 0, 7); c.clip();
  c.save(); c.translate(540, 960); c.scale(.62, .62); c.translate(-540, -1000); stairFull(c, lt, 3, {}); c.restore();
  c.fillStyle = `rgba(0,0,0,${o.dark ?? .45})`; c.fillRect(0, 0, W, H);
  if (o.face) { c.save(); c.globalAlpha = clamp(o.face); c.translate(540, 1000); const k = 3.4 + (o.face) * .4; c.scale(k, k * 1.05); kierHead(c, lt, { grin: 1, glare: .2, look: 0 }); c.restore(); }
  const v = c.createRadialGradient(540, 960, r * .4, 540, 960, r); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.95)'); c.fillStyle = v; c.fillRect(0, 0, W, H); c.restore();
  c.strokeStyle = '#3A2A1A'; c.lineWidth = 30; c.beginPath(); c.arc(540, 960, r + 14, 0, 7); c.stroke(); }
// karta postaci
function kartaBus(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'BIAŁY BUS', 540, 330, 110, '#FFFFFF', 900); c.restore(); txt(c, 'legenda spod polskich szkół', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); ulicaSzkola(c, lt, { dark: .5, bus: { x: 560, y: 1180, s: .66, lights: true, driver: 1, grin: .9 } }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: pod szkołą po zmroku', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'ZABIERA: dzieci, które wracają same', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// połączenie od mamy (telefon w dłoni, przedpokój w tle)
function mamaCall(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 980); c.rotate(-.03 + Math.sin(lt * 30) * .004); c.shadowColor = 'rgba(120,150,255,.4)'; c.shadowBlur = 90; fillRR(c, -330, -560, 660, 1120, 70, '#16171C'); c.shadowColor = 'transparent'; fillRR(c, -312, -542, 624, 1084, 56, '#0B0D14');
  txt(c, o.clock || '18:05', -250, -500, 24, '#FFFFFF', 800, 'left'); fillRR(c, 200, -510, 50, 22, 6, '#FFFFFF');
  c.save(); c.beginPath(); c.arc(0, -260, 130, 0, 7); c.clip(); c.fillStyle = '#C8B88A'; c.fillRect(-130, -390, 260, 260); toon(c, 0, 250, .62, Object.assign({ t: lt, expr: 'smile' }, MAMA)); c.restore(); c.strokeStyle = '#30A46C'; c.lineWidth = 6; c.beginPath(); c.arc(0, -260, 134, 0, 7); c.stroke();
  txt(c, 'Mama ❤', 0, -60, 56, '#FFFFFF', 900); txt(c, o.sub || 'połączenie przychodzące', 0, 0, 30, '#9AA2AB', 800);
  for (let k = 0; k < 3; k++) { c.strokeStyle = `rgba(48,164,108,${.6 - k * .18})`; c.lineWidth = 6; c.beginPath(); c.arc(0, -260, 150 + k * 26 + (lt * 50 % 26), 0, 7); c.stroke(); }
  if (o.work) { fillRR(c, -270, 90, 540, 120, 24, 'rgba(48,164,108,.18)'); txt(c, '📍 Praca · Szpital Miejski', 0, 150, 30, '#7FE0A8', 800); }
  circ(c, -160, 400, 66, '#FF3B30'); txt(c, '✆', -160, 404, 54, '#FFFFFF', 900); circ(c, 160, 400, 66, '#30A46C'); txt(c, '✆', 160, 404, 54, '#FFFFFF', 900); c.restore(); }

// ===================== KUCHNIA W BLOKU (wysoki parter) =====================
// lodówka z magnesami, szafki, kafelki we wzór, czajnik, radio, kalendarz, zegar, lampa nad stołem, okno na ulicę (nocą)
// o.van {x, driver} – bus za oknem, o.clock [hh,mm], o.dark
function kuchniaBlok(c, lt, o = {}) {
  c.fillStyle = '#E6D6B4'; c.fillRect(0, 0, W, 1400); for (let x = 0; x < W; x += 54) { c.fillStyle = 'rgba(170,120,70,.08)'; c.fillRect(x, 0, 22, 700); }
  // kafelki
  for (let r = 0; r < 5; r++) for (let q = 0; q < 20; q++) { const x = q * 60, y = 700 + r * 60; fillRR(c, x + 2, y + 2, 56, 56, 4, (r + q) % 2 ? '#F2EEE6' : '#DCE8E4'); if ((r + q) % 2 === 0) { c.fillStyle = '#4A8A86'; for (let k = 0; k < 4; k++) { c.beginPath(); c.ellipse(x + 30 + Math.cos(k * 1.57) * 10, y + 30 + Math.sin(k * 1.57) * 10, 7, 4, k * 1.57, 0, 7); c.fill(); } circ(c, x + 30, y + 30, 4, '#D8A040'); } }
  // okno na ulicę
  const wx = 600, wy = 190, ww = 420, wh = 500; c.save(); c.beginPath(); c.rect(wx, wy, ww, wh); c.clip(); const sky = c.createLinearGradient(0, wy, 0, wy + wh); sky.addColorStop(0, '#060912'); sky.addColorStop(1, '#1C2540'); c.fillStyle = sky; c.fillRect(wx, wy, ww, wh);
  fillRR(c, wx - 20, wy + 60, 240, 400, 0, '#20283A'); fillRR(c, wx + 260, wy + 20, 220, 440, 0, '#1A2132'); for (let r = 0; r < 7; r++) for (let q = 0; q < 3; q++) { if (hash(r * 3 + q + 77) > .5) fillRR(c, wx + 10 + q * 66, wy + 80 + r * 52, 36, 30, 2, hash(r + q) > .6 ? '#7FA0D8' : '#E8B860'); if (hash(r * 5 + q + 12) > .55) fillRR(c, wx + 280 + q * 64, wy + 40 + r * 56, 34, 30, 2, '#E8B860'); }
  c.fillStyle = '#C8D0DC'; c.fillRect(wx, wy + wh - 70, ww, 70); c.fillStyle = '#2A2E38'; c.fillRect(wx, wy + wh - 40, ww, 40);
  c.fillStyle = '#1E2330'; c.fillRect(wx + 340, wy + 180, 8, 260); const lg = c.createRadialGradient(wx + 344, wy + 190, 4, wx + 344, wy + 380, 220); lg.addColorStop(0, 'rgba(255,210,140,.45)'); lg.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = lg; c.fillRect(wx, wy, ww, wh);
  if (o.van) busVan(c, lt, o.van.x, wy + wh - 20, .26, { lights: o.van.lights, driver: o.van.driver, grin: 1 });
  snow(c, lt, 40, .7); c.restore();
  c.strokeStyle = '#F4F2EC'; c.lineWidth = 22; c.strokeRect(wx, wy, ww, wh); c.lineWidth = 14; c.beginPath(); c.moveTo(wx + ww / 2, wy); c.lineTo(wx + ww / 2, wy + wh); c.stroke(); fillRR(c, wx + ww / 2 + 14, wy + 240, 12, 50, 4, '#C9CDD2');
  // firanka i zasłonki
  c.fillStyle = 'rgba(255,255,255,.35)'; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(wx + k * 30, wy - 10); c.quadraticCurveTo(wx + k * 30 + 15, wy + 90, wx + k * 30 + 30, wy - 10); c.fill(); }
  for (const sx of [wx - 70, wx + ww - 10]) { fillRR(c, sx, wy - 30, 80, wh + 90, 10, '#B8484A'); c.fillStyle = 'rgba(0,0,0,.12)'; for (let k = 0; k < 4; k++) c.fillRect(sx + 10 + k * 18, wy - 30, 6, wh + 90); }
  fillRR(c, wx - 90, wy - 44, ww + 180, 16, 6, '#6A4A2A');
  fillRR(c, wx - 20, wy + wh + 4, ww + 40, 26, 4, '#F4F2EC'); // parapet
  fillRR(c, wx + 30, wy + wh - 60, 70, 64, 10, '#B0603A'); for (let i = 0; i < 5; i++) { c.save(); c.translate(wx + 65, wy + wh - 60); c.rotate(-1 + i * .5); ell(c, 0, -40, 12, 40, i % 2 ? '#3F8A4E' : '#357A43'); c.restore(); }
  // lodówka z magnesami i rysunkiem
  fillRR(c, 10, 300, 200, 1100, 18, '#EFEFEA'); c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(10, 700, 200, 6); fillRR(c, 180, 380, 12, 200, 6, '#B8BCC2'); fillRR(c, 180, 760, 12, 200, 6, '#B8BCC2');
  fillRR(c, 40, 400, 120, 150, 4, '#FFFFFF'); c.strokeStyle = '#3A7AD0'; c.lineWidth = 4; c.beginPath(); c.arc(80, 470, 22, 0, 7); c.stroke(); c.strokeStyle = '#E04040'; c.beginPath(); c.moveTo(110, 520); c.lineTo(140, 450); c.stroke(); txt(c, 'MAMA', 100, 532, 16, '#E04040', 900);
  for (const [mx, my, col] of [[50, 600, '#F5C542'], [140, 620, '#E04040'], [90, 820, '#3FA06A']]) circ(c, mx, my, 16, col);
  // szafki górne i zegar, kalendarz
  for (let k = 0; k < 3; k++) { fillRR(c, 230 + k * 120, 110, 114, 380, 6, '#B07A4A'); fillRR(c, 244 + k * 120, 124, 86, 352, 4, '#BE8858'); fillRR(c, 320 + k * 120, 380, 10, 50, 4, '#E0C080'); }
  wallClock(c, 430, 590, 56, ...(o.clock || [18, 10]));
  fillRR(c, 250, 520, 110, 150, 4, '#F4F0E6'); fillRR(c, 250, 520, 110, 40, 4, '#C23A3A'); txt(c, 'GRUDZIEŃ', 305, 541, 14, '#FFFFFF', 900); for (let k = 0; k < 20; k++) txt(c, String(k + 1), 262 + (k % 5) * 21, 580 + Math.floor(k / 5) * 22, 12, k === 3 ? '#C23A3A' : '#2A2D36', 800, 'left');
  // blat i szafki dolne
  fillRR(c, 210, 1000, 870, 40, 4, '#8A6A4A'); for (let k = 0; k < 4; k++) { fillRR(c, 220 + k * 215, 1040, 205, 360, 6, '#B07A4A'); fillRR(c, 300 + k * 215, 1070, 50, 10, 4, '#E0C080'); }
  // czajnik, radio, chleb, jabłka
  c.save(); c.translate(320, 1000); fillRR(c, -60, -130, 120, 130, 40, '#C8302F'); fillRR(c, -30, -150, 60, 24, 10, '#2A2D36'); c.strokeStyle = '#2A2D36'; c.lineWidth = 10; c.beginPath(); c.arc(50, -70, 40, -1.2, 1.2); c.stroke(); c.restore();
  if (o.steam) for (let k = 0; k < 4; k++) { const p = (lt * .5 + k / 4) % 1; c.fillStyle = `rgba(255,255,255,${.3 * (1 - p)})`; c.beginPath(); c.arc(300 + Math.sin(p * 6) * 10, 840 - p * 160, 10 + p * 24, 0, 7); c.fill(); }
  fillRR(c, 440, 920, 160, 80, 12, '#5A5048'); circ(c, 480, 960, 26, '#2A2D36'); fillRR(c, 520, 940, 60, 20, 4, '#E8B860');
  ell(c, 990, 990, 70, 18, '#E8E4DA'); for (const [ax, col] of [[960, '#C8302F'], [1000, '#5AA03A'], [1030, '#C8302F']]) circ(c, ax, 965, 24, col);
  // podłoga w kratkę
  for (let r = 0; r < 6; r++) for (let q = 0; q < 12; q++) { c.fillStyle = (r + q) % 2 ? '#C9B89A' : '#8A7258'; c.fillRect(q * 90, 1400 + r * 90, 90, 90); }
  // lampa nad stołem
  c.fillStyle = '#2A2D36'; c.fillRect(538, 0, 4, 200); c.fillStyle = '#E8A040'; c.beginPath(); c.moveTo(470, 260); c.lineTo(610, 260); c.lineTo(580, 200); c.lineTo(500, 200); c.fill();
  NIGHT(c, o.dark ?? .18, 540, 600, 900); }
// ===================== PRZYSTANEK POD SZKOŁĄ =====================
// kiosk, wiata z plakatem ZAGINĘŁA, tablica LED, rozkład; o.city (x autobusu 17), o.van {x, lights, driver, win}, o.kid
function cityBus(c, lt, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, 0, -520, 1300, 470, 30, '#E8C020'); fillRR(c, 0, -200, 1300, 70, 0, '#C8302F'); for (let k = 0; k < 5; k++) fillRR(c, 220 + k * 210, -460, 180, 200, 10, '#3A4A60'); fillRR(c, 20, -470, 160, 300, 14, '#2A3A50'); fillRR(c, 40, -510, 240, 40, 6, '#0B0C10'); txt(c, '17 OS. SŁONECZNE', 160, -489, 20, '#FFB020', 900); for (const wx of [200, 1050]) { circ(c, wx, -50, 70, '#141518'); circ(c, wx, -50, 32, '#5E6670'); } fillRR(c, 1270, -300, 30, 80, 8, '#FF3030'); c.restore(); }
function przystanek(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, '#070A16'); sky.addColorStop(1, '#2A3050'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 40; k++) circ(c, hash(k + 300) * W, hash(k + 301) * 300, 1.4, 'rgba(255,255,255,.6)');
  // bloki w tle
  for (let b = 0; b < 4; b++) { const bx = -60 + b * 300, bh = 540 + hash(b + 9) * 200; fillRR(c, bx, 1040 - bh, 270, bh, 0, b % 2 ? '#1C2236' : '#232A40'); for (let r = 0; r < 9; r++) for (let q = 0; q < 4; q++) if (hash(b * 50 + r * 4 + q) > .55) fillRR(c, bx + 24 + q * 60, 1040 - bh + 30 + r * 56, 34, 32, 2, hash(b + r + q) > .75 ? '#7FA0D8' : '#E8B860'); ell(c, bx + 135, 1040 - bh, 140, 10, 'rgba(235,240,250,.7)'); }
  // drzewa ze śniegiem
  for (const tx of [90, 980]) { c.fillStyle = '#14100C'; c.fillRect(tx - 8, 760, 16, 300); for (let k = 0; k < 6; k++) { c.strokeStyle = '#14100C'; c.lineWidth = 6; c.beginPath(); c.moveTo(tx, 840 + k * 30); c.lineTo(tx + (k % 2 ? 1 : -1) * (80 - k * 6), 780 + k * 30); c.stroke(); ell(c, tx + (k % 2 ? 1 : -1) * (60 - k * 6), 778 + k * 30, 26, 6, 'rgba(235,240,250,.7)'); } }
  // chodnik i jezdnia
  c.fillStyle = '#C8D0DC'; c.fillRect(0, 1040, W, 320); c.fillStyle = '#9AA4B4'; c.fillRect(0, 1350, W, 18); c.fillStyle = '#1A1D26'; c.fillRect(0, 1368, W, 560); for (let i = 0; i < 6; i++) fillRR(c, i * 220 - 40, 1700, 130, 12, 4, 'rgba(230,230,210,.3)'); for (let k = 0; k < 10; k++) ell(c, hash(k + 40) * W, 1380 + hash(k + 41) * 40, 60, 8, 'rgba(200,190,170,.25)');
  // kiosk RUCH
  fillRR(c, 20, 760, 220, 300, 8, '#3A6A9A'); fillRR(c, 30, 720, 200, 50, 8, '#C8302F'); txt(c, 'RUCH', 130, 746, 32, '#FFFFFF', 900); fillRR(c, 44, 800, 180, 130, 4, '#F2D08A'); for (let k = 0; k < 6; k++) fillRR(c, 54 + (k % 3) * 56, 812 + Math.floor(k / 3) * 60, 46, 52, 2, ['#E04040', '#3A7AD0', '#F5C542'][k % 3]); ell(c, 130, 720, 110, 10, 'rgba(240,244,250,.9)');
  // wiata
  c.fillStyle = '#8A94A0'; c.fillRect(300, 640, 12, 720); c.fillRect(880, 640, 12, 720); fillRR(c, 280, 620, 630, 30, 6, '#5E6670'); ell(c, 595, 618, 320, 10, 'rgba(240,244,250,.95)');
  c.fillStyle = 'rgba(170,200,230,.13)'; c.fillRect(312, 650, 568, 560); c.strokeStyle = 'rgba(200,220,240,.35)'; c.lineWidth = 3; c.strokeRect(312, 650, 568, 560);
  fillRR(c, 380, 1100, 420, 22, 6, '#4A4F58'); c.fillStyle = '#3A3F48'; c.fillRect(410, 1122, 12, 100); c.fillRect(760, 1122, 12, 100);
  // reklama świetlna
  const ag = c.createLinearGradient(0, 690, 0, 1000); ag.addColorStop(0, '#2A5A9A'); ag.addColorStop(1, '#1A3A6A'); fillRR(c, 700, 690, 160, 300, 6, ag); txt(c, 'ŚWIĘTA', 780, 760, 26, '#FFFFFF', 900); txt(c, 'W GALERII', 780, 792, 18, '#F5C542', 900); txt(c, '🎄', 780, 880, 60, '#FFFFFF', 900);
  // plakat ZAGINĘŁA
  c.save(); c.translate(500, 820); c.rotate(-.04); fillRR(c, -90, -120, 180, 240, 2, '#F4F2EA'); txt(c, 'ZAGINĘŁA', 0, -94, 26, '#C8202F', 900); fillRR(c, -50, -70, 100, 100, 2, '#C8D0DC'); c.save(); c.beginPath(); c.rect(-50, -70, 100, 100); c.clip(); c.translate(0, 0); c.scale(.3, .3); toonHead(c, { kind: 'zosia', expr: 'smile', t: 0 }, toonPal({ kind: 'zosia' })); c.restore(); txt(c, 'ZUZIA, 11 LAT', 0, 52, 16, '#14161B', 900); txt(c, 'SP nr 8 · 16:50', 0, 76, 13, '#3A3F48', 800); fillRR(c, -100, -128, 40, 16, 2, 'rgba(240,230,190,.8)'); fillRR(c, 60, -128, 40, 16, 2, 'rgba(240,230,190,.8)'); c.restore();
  // tablica LED i znak przystanku
  fillRR(c, 360, 560, 400, 56, 8, '#0B0C10'); txt(c, o.led || '17  OS. SŁONECZNE  40 min', 560, 589, 24, '#FFB020', 900);
  c.fillStyle = '#8A94A0'; c.fillRect(956, 560, 10, 800); fillRR(c, 920, 470, 82, 82, 41, '#F5C542'); txt(c, 'A', 961, 513, 46, '#14161B', 900); fillRR(c, 900, 560, 122, 40, 4, '#E8E4DA'); txt(c, 'SZKOŁA', 961, 580, 18, '#14161B', 900);
  // kosz i latarnia
  fillRR(c, 230, 1180, 60, 100, 10, '#2A6A4A'); c.fillStyle = '#1E2330'; c.fillRect(1040, 520, 14, 840); fillRR(c, 990, 510, 90, 20, 8, '#2E3446'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(1040, 530, 6, 1000, 1100, 600); lg.addColorStop(0, 'rgba(255,214,140,.5)'); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.fillRect(300, 500, 780, 1000); c.restore();
  // zaspy
  for (let k = 0; k < 8; k++) ell(c, hash(k + 70) * W, 1350, 70 + hash(k + 71) * 60, 16, '#EEF2F8');
  if (o.city != null) cityBus(c, lt, o.city, 1560, .9);
  if (o.van) busVan(c, lt, o.van.x, 1640, .95, Object.assign({ lights: true }, o.van));
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  snowfall(c, lt, 80, .8); NIGHT(c, o.dark ?? .3, 1000, 1100, 700); }
// zbliżenie plakatu na wiacie
function plakatClose(c, lt) { c.fillStyle = '#1A2034'; c.fillRect(0, 0, W, H); for (let k = 0; k < 30; k++) circ(c, hash(k) * W, hash(k + 1) * H, 30 + hash(k + 2) * 60, `rgba(255,210,140,${.04 + hash(k + 3) * .05})`);
  c.save(); c.translate(540, 960); c.rotate(-.04); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 30; fillRR(c, -340, -480, 680, 940, 4, '#F4F2EA'); c.shadowColor = 'transparent';
  txt(c, 'ZAGINĘŁA', 0, -390, 100, '#C8202F', 900); fillRR(c, -200, -310, 400, 400, 4, '#C8D0DC'); c.save(); c.beginPath(); rr(c, -200, -310, 400, 400, 4); c.clip(); c.translate(0, -60); c.scale(1.15, 1.15); toonHead(c, { kind: 'zosia', expr: 'smile', t: 0 }, toonPal({ kind: 'zosia' })); c.restore();
  txt(c, 'ZUZIA, 11 LAT', 0, 150, 56, '#14161B', 900); txt(c, 'ostatnio widziana: przy SP nr 8', 0, 216, 30, '#3A3F48', 800); txt(c, 'wtorek, ok. 16:50', 0, 258, 30, '#3A3F48', 800); txt(c, 'tel. 112', 0, 310, 34, '#14161B', 900);
  c.save(); c.translate(80, 390); c.rotate(-.12); c.font = "italic 800 42px Inter, sans-serif"; c.fillStyle = '#1A2A8A'; c.textAlign = 'center'; c.fillText('biały bus???', 0, 0); c.restore();
  for (const [tx, ty] of [[-340, -480], [340, -480], [-340, 460], [340, 460]]) fillRR(c, tx - 50, ty - 14, 100, 28, 2, 'rgba(240,230,190,.85)'); c.restore();
  c.fillStyle = 'rgba(180,210,240,.08)'; c.beginPath(); c.moveTo(0, 0); c.lineTo(300, 0); c.lineTo(0, 600); c.fill(); snow(c, lt, 50, .7); NIGHT(c, .25, 540, 900, 760); }
// kabina busa z bliska: szyba zjeżdża, kierowca wychyla się; o.win 0..1 (opuszczona), o.grin
function kabinaOkno(c, lt, o = {}) { c.fillStyle = '#0A0E1A'; c.fillRect(0, 0, W, H); for (let k = 0; k < 24; k++) { c.fillStyle = `rgba(${hash(k) > .5 ? '255,200,120' : '160,190,255'},${.08 + hash(k + 1) * .1})`; c.beginPath(); c.arc(hash(k + 2) * W, 200 + hash(k + 3) * 600, 30 + hash(k + 4) * 70, 0, 7); c.fill(); }
  // drzwi kabiny
  const g = c.createLinearGradient(0, 700, 0, 1920); g.addColorStop(0, '#F0F0EA'); g.addColorStop(1, '#9A9080'); c.fillStyle = g; c.beginPath(); c.moveTo(-20, 560); c.lineTo(1100, 460); c.lineTo(1100, 1920); c.lineTo(-20, 1920); c.fill();
  for (let k = 0; k < 30; k++) { c.fillStyle = `rgba(110,90,60,${.15 + hash(k + 50) * .3})`; c.beginPath(); c.ellipse(hash(k + 51) * W, 1300 + hash(k + 52) * 600, 14 + hash(k + 53) * 40, 6 + hash(k + 54) * 14, 0, 0, 7); c.fill(); }
  // otwór okna
  c.save(); c.beginPath(); c.moveTo(60, 620); c.lineTo(1000, 540); c.lineTo(1000, 1200); c.lineTo(60, 1240); c.closePath(); c.fillStyle = '#05060A'; c.fill(); c.clip();
  const dg = c.createRadialGradient(560, 1260, 10, 560, 1100, 600); dg.addColorStop(0, 'rgba(80,200,140,.35)'); dg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = dg; c.fillRect(0, 500, W, 800);
  c.save(); c.translate(560, 960); c.scale(2.5, 2.5); kierHead(c, lt, { grin: o.grin ?? .6, glare: .5, look: -.3 }); c.restore();
  c.save(); c.translate(860, 640); c.rotate(Math.sin(lt * 2) * .15); c.strokeStyle = '#2A2A2E'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, -40); c.lineTo(0, 0); c.stroke(); c.fillStyle = '#2A8A4A'; c.beginPath(); c.moveTo(0, 0); c.lineTo(-30, 50); c.lineTo(-14, 50); c.lineTo(-34, 100); c.lineTo(34, 100); c.lineTo(14, 50); c.lineTo(30, 50); c.fill(); c.restore();
  // szyba (zjeżdża w dół)
  const wy = 620 + (o.win ?? 1) * 640; c.fillStyle = 'rgba(140,170,210,.28)'; c.beginPath(); c.moveTo(60, wy); c.lineTo(1000, wy - 80); c.lineTo(1000, 1300); c.lineTo(60, 1300); c.fill(); c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 6; c.beginPath(); c.moveTo(60, wy); c.lineTo(1000, wy - 80); c.stroke();
  c.restore();
  // ręka w rękawiczce na ramie
  c.save(); c.translate(240, 1240); c.rotate(-.06); fillRR(c, -60, -30, 380, 70, 30, '#7A8086'); fillRR(c, 300, -40, 110, 84, 30, '#0E0E10'); for (let f = 0; f < 4; f++) fillRR(c, 330 + f * 20, 30, 16, 60, 8, '#0E0E10'); c.restore();
  c.strokeStyle = '#3A3A3E'; c.lineWidth = 16; c.beginPath(); c.moveTo(60, 620); c.lineTo(1000, 540); c.stroke(); c.beginPath(); c.moveTo(60, 1240); c.lineTo(1000, 1200); c.stroke(); fillRR(c, 100, 1400, 140, 34, 14, '#5A5A5A');
  snowfall(c, lt, 70, .8); NIGHT(c, .2, 560, 960, 700); }
// blok nocą z zewnątrz: oświetlone okno kuchni na wysokim parterze, pod nim bus i kierowca przy ścianie
function podOknem(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#05070F'); sky.addColorStop(1, '#141B2E'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  c.fillStyle = '#C8C0A8'; c.fillRect(0, 120, W, 1320); for (let k = 0; k < 40; k++) { c.fillStyle = `rgba(90,80,60,${.06 + hash(k + 600) * .08})`; c.beginPath(); c.ellipse(hash(k + 601) * W, 160 + hash(k + 602) * 1200, 30 + hash(k + 603) * 80, 60 + hash(k + 604) * 120, 0, 0, 7); c.fill(); }
  for (let r = 0; r < 2; r++) for (let q = 0; q < 3; q++) { const x = 60 + q * 360, y = 180 + r * 300; fillRR(c, x, y, 220, 220, 2, hash(r * 3 + q + 5) > .6 ? '#E8B860' : '#121828'); c.fillStyle = '#C8C0A8'; c.fillRect(x + 106, y, 8, 220); fillRR(c, x - 10, y + 220, 240, 14, 2, '#8A8478'); }
  // okno kuchni
  const wx = 360, wy = 780; fillRR(c, wx - 14, wy - 14, 388, 388, 4, '#F4F2EC'); fillRR(c, wx, wy, 360, 360, 2, '#F2C878'); c.fillStyle = 'rgba(255,255,255,.35)'; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(wx + k * 30, wy); c.quadraticCurveTo(wx + k * 30 + 15, wy + 70, wx + k * 30 + 30, wy); c.fill(); }
  c.save(); c.beginPath(); c.rect(wx, wy, 360, 360); c.clip(); c.globalAlpha = .55; c.fillStyle = '#5A3A2A'; c.beginPath(); c.ellipse(wx + 110, wy + 200, 60, 70, 0, 0, 7); c.fill(); c.fillRect(wx + 40, wy + 260, 140, 120); c.beginPath(); c.ellipse(wx + 260, wy + 230, 50, 56, 0, 0, 7); c.fill(); c.fillRect(wx + 200, wy + 280, 120, 100); c.restore();
  c.fillStyle = '#F4F2EC'; c.fillRect(wx + 176, wy, 8, 360); fillRR(c, wx - 30, wy + 360, 420, 22, 3, '#8A8478'); ell(c, wx + 180, wy + 358, 200, 8, '#EEF2F8');
  c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(wx + 180, wy + 180, 20, wx + 180, wy + 420, 520); lg.addColorStop(0, 'rgba(255,200,120,.35)'); lg.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = lg; c.fillRect(0, 400, W, 1300); c.restore();
  // cokół, chodnik, śnieg
  c.fillStyle = '#6A6458'; c.fillRect(0, 1320, W, 120); c.fillStyle = '#DDE4EE'; c.fillRect(0, 1440, W, 480); for (let k = 0; k < 10; k++) ell(c, hash(k + 650) * W, 1450, 70, 12, '#F2F5FA');
  if (o.van !== false) busVan(c, lt, 840, 1880, .7, { lights: false });
  if (o.fig) kierowca(c, 560, 1560, .44, lt, { a: o.fig, grin: 1, glare: .8, tilt: -.3 });
  snowfall(c, lt, 70, .8); NIGHT(c, .4, wx + 180, wy + 200, 700); }
// karta postaci
function kartaBus(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'BIAŁY BUS', 540, 330, 110, '#FFFFFF', 900); c.restore(); txt(c, 'legenda spod polskich szkół', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(540, 855); c.scale(.7, .7); c.translate(-540, -960); przystanek(c, lt, { van: { x: 560, lights: true, driver: 1, grin: 1 }, dark: .4 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: pod szkołą po zmroku', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'ZNA: twoje imię i twoje sekrety', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// ===================== GRYGLICKI: postać (czarny kaptur, blada ziarnista twarz jak z kserówki) =====================
// głowa w (0,0): o.mouth 0..1, o.look, o.glitch (drgania VHS)
function gryHead(c, t, o = {}) { const m = o.mouth ?? .2, gj = o.glitch ? (Math.sin(t * 53) > .7 ? (hash(Math.floor(t * 20)) - .5) * 14 : 0) : 0;
  c.save(); c.translate(gj, 0);
  // kaptur: materiał z fałdami, lekko szpiczasty, opada na ramiona
  const hg = c.createLinearGradient(-160, -200, 160, 200); hg.addColorStop(0, '#16161A'); hg.addColorStop(.5, '#08080A'); hg.addColorStop(1, '#020203'); c.fillStyle = hg;
  c.beginPath(); c.moveTo(-160, 240); c.quadraticCurveTo(-190, 40, -150, -90); c.quadraticCurveTo(-110, -215, 8, -232); c.quadraticCurveTo(120, -222, 152, -100); c.quadraticCurveTo(192, 40, 162, 240); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(120,120,130,.18)'; c.lineWidth = 3; for (const [x1, y1, cx, cy, x2, y2] of [[-120, -150, -60, -215, 10, -226], [-150, 0, -165, 90, -150, 200], [150, 0, 168, 90, 152, 200], [-100, 170, -110, 200, -96, 238]]) { c.beginPath(); c.moveTo(x1, y1); c.quadraticCurveTo(cx, cy, x2, y2); c.stroke(); }
  // wewnętrzny cień otworu
  c.fillStyle = '#000'; c.beginPath(); c.ellipse(0, 18, 104, 140, 0, 0, 7); c.fill();
  // twarz
  c.save(); c.beginPath(); c.moveTo(-74, -70); c.quadraticCurveTo(0, -112, 74, -70); c.quadraticCurveTo(96, 20, 70, 100); c.quadraticCurveTo(0, 168, -70, 100); c.quadraticCurveTo(-96, 20, -74, -70); c.clip();
  const fg = c.createRadialGradient(-8, 10, 8, 0, 20, 120); fg.addColorStop(0, '#F4F2EC'); fg.addColorStop(.6, '#DCD8D0'); fg.addColorStop(1, '#6A6662'); c.fillStyle = fg; c.fillRect(-110, -120, 220, 300);
  const sh = c.createLinearGradient(0, -110, 0, -20); sh.addColorStop(0, 'rgba(0,0,0,1)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sh; c.fillRect(-110, -120, 220, 100);
  for (const sx of [-1, 1]) { const g = c.createLinearGradient(sx * 96, 0, sx * 40, 0); g.addColorStop(0, 'rgba(0,0,0,.85)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(sx > 0 ? 40 : -96, -100, 56, 260); }
  // oczy: głębokie, czarne, rozmyte; malutki odblask
  for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 30, -18, 2, sx * 30, -18, 38); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(.5, 'rgba(15,14,16,.8)'); g.addColorStop(1, 'rgba(15,14,16,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(sx * 30, -18, 40, 30, sx * .15, 0, 7); c.fill(); circ(c, sx * 28 + (o.look || 0) * 4, -18, 2.6, `rgba(245,240,225,${.6 + .3 * Math.sin(t * 2)})`); }
  // nos: szeroka smuga i dziurki
  c.fillStyle = 'rgba(80,76,72,.45)'; c.beginPath(); c.moveTo(-6, -4); c.quadraticCurveTo(-20, 32, -16, 42); c.quadraticCurveTo(2, 50, 18, 42); c.quadraticCurveTo(10, 20, 6, -4); c.fill(); c.fillStyle = 'rgba(20,18,20,.8)'; for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 9, 42, 6, 3.5, sx * .3, 0, 7); c.fill(); }
  // usta: szeroki, płaski uśmiech z zębami, otwiera się w czerń
  c.save(); c.translate(0, 72); c.fillStyle = 'rgba(12,10,12,.95)'; c.beginPath(); c.moveTo(-46, -8); c.quadraticCurveTo(0, 8 + m * 40, 46, -8); c.quadraticCurveTo(0, 2 - m * 2, -46, -8); c.fill();
  c.fillStyle = 'rgba(215,208,192,.75)'; for (let k = -5; k <= 5; k++) { const yy = -3 + Math.abs(k) * -.6; c.fillRect(k * 8 - 3, yy, 6, 4 + m * 4); }
  c.strokeStyle = 'rgba(30,26,28,.5)'; c.lineWidth = 2; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 46, -8); c.quadraticCurveTo(sx * 54, -14, sx * 52, -22); c.stroke(); } c.restore();
  // plamy ksero: broda, policzki, czoło
  for (let k = 0; k < 90; k++) { const a = hash(k + 7000) * 6.28, r = 20 + hash(k + 7001) * 80; const x = Math.cos(a) * r * .85, y = 46 + Math.sin(a) * r * .55; c.fillStyle = `rgba(30,28,30,${.12 + hash(k + 7002) * .5})`; c.beginPath(); c.ellipse(x, y, 1.5 + hash(k + 7003) * 7, 1.5 + hash(k + 7004) * 5, hash(k) * 3, 0, 7); c.fill(); }
  // ziarno i paski VHS
  for (let k = 0; k < 520; k++) { const x = (hash(k + 8000) - .5) * 200, y = (hash(k + 8001) - .5) * 280 + 10; const v = hash(k + 8002 + Math.floor(t * 8) * 3); c.fillStyle = v > .5 ? `rgba(255,255,255,${(v - .5) * .5})` : `rgba(0,0,0,${(.5 - v) * .5})`; c.fillRect(x, y, 2 + hash(k + 8003) * 3, 2); }
  const ly = ((t * 60) % 280) - 120; c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(-110, ly, 220, 6);
  c.restore();
  // sznurki kaptura
  c.strokeStyle = '#2A2A30'; c.lineWidth = 5; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 56, 150); c.quadraticCurveTo(sx * 62, 200 + Math.sin(t * 2 + sx) * 4, sx * 52, 250); c.stroke(); fillRR(c, sx * 52 - 5, 248, 10, 16, 3, '#3A3A40'); }
  c.restore(); }
// cała postać w czarnej bluzie z kapturem; y = ziemia; o.crouch (na czworaka), o.reach, o.a, o.tilt
function gryglicki(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 170, 22, 'rgba(0,0,0,.5)');
  const hood = '#0A0A0C', hood2 = '#15151A', skin = '#D6D2CA';
  const hand = (hx, hy, rot, sc = 1) => { c.save(); c.translate(hx, hy); c.rotate(rot); c.scale(sc, sc); fillRR(c, -28, -6, 56, 58, 20, skin); c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(-28, 30, 56, 6); for (let f = 0; f < 4; f++) { c.save(); c.translate(-21 + f * 14, 44); c.rotate((f - 1.5) * .1 + Math.sin(t * 2 + f) * .04); fillRR(c, -5, 0, 10, 78 + (f === 1 || f === 2 ? 18 : 0), 5, skin); c.fillStyle = 'rgba(40,36,36,.5)'; c.fillRect(-4, 72 + (f === 1 || f === 2 ? 18 : 0), 8, 5); c.restore(); } c.save(); c.translate(-30, 14); c.rotate(.7); fillRR(c, -5, 0, 10, 46, 5, skin); c.restore(); c.restore(); };
  if (o.crouch) {
    // tułów poziomo, garb, nogi zgięte
    c.fillStyle = hood; c.beginPath(); c.moveTo(-200, -420); c.quadraticCurveTo(0, -560, 260, -420); c.quadraticCurveTo(340, -330, 280, -250); c.lineTo(-180, -260); c.quadraticCurveTo(-240, -330, -200, -420); c.fill();
    c.fillStyle = hood2; c.beginPath(); c.moveTo(180, -280); c.lineTo(310, -90); c.lineTo(250, -10); c.lineTo(150, -230); c.fill(); fillRR(c, 210, -30, 110, 36, 14, '#060607');
    c.beginPath(); c.moveTo(60, -280); c.lineTo(110, -80); c.lineTo(60, -10); c.lineTo(10, -230); c.fill(); fillRR(c, 20, -30, 100, 34, 14, '#060607');
    for (const [ax, ang] of [[-170, .35], [-60, -.05]]) { c.save(); c.translate(ax, -380); c.rotate(ang + Math.sin(t * 3 + ax) * .04); fillRR(c, -28, 0, 56, 320, 24, hood2); fillRR(c, -30, 300, 60, 26, 10, '#202026'); c.restore(); hand(ax - Math.sin(ang) * 320, -40, ang * .4 - .2, 1.05); }
    c.save(); c.translate(-250, -470); c.rotate(-.35 + (o.tilt || 0)); c.scale(.95, .95); gryHead(c, t, o); c.restore();
  } else {
    // nogi i buty
    for (const sx of [-1, 1]) { fillRR(c, sx * 48 - 28, -640, 56, 610, 24, '#101013'); fillRR(c, sx * 48 - 44, -40, 96, 40, 16, '#050506'); }
    // bluza: szerokie ramiona, przygarbiona, kieszeń kangurka, ściągacz
    const bg = c.createLinearGradient(-200, -1500, 200, -600); bg.addColorStop(0, '#15151A'); bg.addColorStop(1, '#060607'); c.fillStyle = bg;
    c.beginPath(); c.moveTo(-190, -1420); c.quadraticCurveTo(-210, -1000, -160, -620); c.lineTo(160, -620); c.quadraticCurveTo(210, -1000, 190, -1420); c.quadraticCurveTo(0, -1500, -190, -1420); c.fill();
    fillRR(c, -170, -660, 340, 50, 16, '#0E0E12'); c.strokeStyle = 'rgba(255,255,255,.06)'; c.lineWidth = 2; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(-166 + k * 24, -656); c.lineTo(-166 + k * 24, -614); c.stroke(); }
    fillRR(c, -120, -900, 240, 150, 24, '#101014'); c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-120, -900); c.quadraticCurveTo(0, -880, 120, -900); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,.05)'; c.lineWidth = 4; for (const [x1, y1, x2, y2] of [[-120, -1300, -90, -1000], [110, -1280, 80, -980], [-30, -1100, -20, -950]]) { c.beginPath(); c.moveTo(x1, y1); c.quadraticCurveTo((x1 + x2) / 2 + 20, (y1 + y2) / 2, x2, y2); c.stroke(); }
    // ręce: długie rękawy, ściągacze, blade dłonie z długimi palcami
    for (const sx of [-1, 1]) { c.save(); c.translate(sx * 175, -1400); const rot = sx * .1 - (sx > 0 ? (o.reach || 0) * 1.1 : 0) + Math.sin(t * .8 + sx) * .03; c.rotate(rot); fillRR(c, -34, 0, 68, 860, 30, hood2); fillRR(c, -34, 830, 68, 50, 18, '#0E0E12'); hand(0, 870, 0, 1.15); c.restore(); }
    // głowa w kapturze, lekko pochylona do przodu
    c.save(); c.translate(0, -1600); c.rotate(.1 + (o.tilt || 0) + Math.sin(t * .6) * .03); c.scale(1.2, 1.2); gryHead(c, t, o); c.restore();
  }
  c.restore(); }
// ===================== TARCHOMIN NOCĄ =====================
// wysokie bloki, wał nad Wisłą, ścieżka, krzaki, latarnia, rzeka; o.babcia (okno babci z machającą postacią), o.eyes (oczy w krzakach 0..1), o.kid, o.fig, o.dark
function tarchomin(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1000); sky.addColorStop(0, '#04060D'); sky.addColorStop(1, '#1A2238'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 60; k++) circ(c, hash(k + 900) * W, hash(k + 901) * 420, 1.3, 'rgba(255,255,255,.55)');
  // most w oddali (światła)
  c.fillStyle = '#10141E'; c.fillRect(0, 820, W, 16); for (let k = 0; k < 14; k++) circ(c, 40 + k * 80, 812, 4, 'rgba(255,210,140,.8)');
  // bloki: dwa wysokie po lewej, jeden po prawej
  const blocks = [[-40, 120, 380, '#2A3046'], [330, 300, 300, '#232A3E'], [680, 60, 440, '#2E3550']];
  blocks.forEach(([bx, by, bw, col], bi) => { fillRR(c, bx, by, bw, 1000 - by, 0, col); for (let r = 0; r < Math.floor((1000 - by - 60) / 64); r++) for (let q = 0; q < Math.floor(bw / 62); q++) { const lit = hash(bi * 300 + r * 9 + q) > .58; fillRR(c, bx + 18 + q * 62, by + 30 + r * 64, 38, 40, 2, lit ? (hash(r + q + bi) > .8 ? '#7FA0D8' : '#E8B860') : '#0E1220'); } });
  if (o.babcia) { const wx = 700 + 18 + 4 * 62, wy = 60 + 30 + 11 * 64; fillRR(c, wx - 6, wy - 6, 50, 52, 3, '#FFD88A'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(wx + 19, wy + 20, 4, wx + 19, wy + 20, 90); g.addColorStop(0, 'rgba(255,210,140,.6)'); g.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = g; c.fillRect(wx - 90, wy - 90, 200, 200); c.restore(); c.fillStyle = '#4A2A30'; c.beginPath(); c.ellipse(wx + 19, wy + 18, 9, 10, 0, 0, 7); c.fill(); c.fillRect(wx + 8, wy + 28, 22, 18); c.save(); c.translate(wx + 30, wy + 26); c.rotate(-.6 + Math.sin(lt * 6) * .5); c.fillRect(0, -18, 5, 18); c.restore(); if (o.babciaMark) { c.strokeStyle = '#FF2A35'; c.lineWidth = 5; c.beginPath(); c.arc(wx + 19, wy + 20, 50, 0, 7); c.stroke(); } }
  // wał przeciwpowodziowy, rzeka
  c.fillStyle = '#0C1018'; c.fillRect(0, 1000, W, 120); for (let k = 0; k < 24; k++) { c.fillStyle = `rgba(255,210,140,${.12 + hash(k + 50) * .2})`; c.fillRect(hash(k + 51) * W, 1010 + hash(k + 52) * 100, 40 + hash(k + 53) * 80, 3); }
  const grass = c.createLinearGradient(0, 1100, 0, 1920); grass.addColorStop(0, '#1A2418'); grass.addColorStop(1, '#0E140C'); c.fillStyle = grass; c.beginPath(); c.moveTo(0, 1180); c.quadraticCurveTo(540, 1080, W, 1180); c.lineTo(W, H); c.lineTo(0, H); c.fill();
  // ścieżka
  c.fillStyle = '#3A3A40'; c.beginPath(); c.moveTo(470, 1140); c.lineTo(610, 1140); c.lineTo(900, H); c.lineTo(180, H); c.fill(); for (let k = 0; k < 20; k++) ell(c, 300 + hash(k + 70) * 480, 1300 + hash(k + 71) * 600, 20, 5, 'rgba(255,255,255,.05)');
  // latarnia
  c.fillStyle = '#1E2330'; c.fillRect(880, 760, 14, 560); fillRR(c, 836, 750, 96, 22, 10, '#2E3446'); const fl = o.flick ? (Math.sin(lt * 37) > .3 ? 1 : .2) : 1; c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(886, 770, 6, 860, 1300, 560); lg.addColorStop(0, `rgba(255,214,140,${.5 * fl})`); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(870, 770); c.lineTo(902, 770); c.lineTo(1200, 1500); c.lineTo(480, 1500); c.fill(); c.restore();
  // krzaki po lewej
  for (let k = 0; k < 7; k++) { const bx = -40 + k * 70, by = 1240 + hash(k + 80) * 80, r = 90 + hash(k + 81) * 60; c.fillStyle = k % 2 ? '#0A120A' : '#0E170D'; c.beginPath(); c.arc(bx, by, r, 0, 7); c.fill(); }
  if (o.eyes) { const a = o.eyes; for (const sx of [-1, 1]) { circ(c, 220 + sx * 22, 1250, 6, `rgba(255,245,220,${a})`); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 220 + sx * 22, 1250, 18, `rgba(255,240,200,${a * .3})`); c.restore(); } }
  if (o.face) { c.save(); c.globalAlpha = o.face; c.translate(210, 1290); c.scale(.55, .55); gryHead(c, lt, { mouth: .2 }); c.restore(); for (let k = 0; k < 4; k++) { c.fillStyle = '#0A120A'; c.beginPath(); c.arc(130 + k * 60, 1420, 80, 0, 7); c.fill(); } }
  if (o.fig) gryglicki(c, o.fig.x, o.fig.y, o.fig.s, lt, o.fig);
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  NIGHT(c, o.dark ?? .35, 870, 1200, 620); }
// nagrywanie TikToka: selfie Kuby z przedniej kamery; o.creature 0..1 (za plecami), o.zoom (powiększenie tła), o.time, o.rec
function selfieTT(c, lt, o = {}) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
  c.save(); c.beginPath(); rr(c, 40, 120, 1000, 1680, 60); c.clip();
  const z = o.zoom || 1; c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540 - (o.zx || 0), -900 - (o.zy || 0));
  c.save(); c.translate(0, -200); c.scale(1.2, 1.2); c.translate(-120, 0); walWisla(c, lt, { dark: .12 }); c.restore();
  if (o.creature) { c.save(); c.globalAlpha = o.creature; gryglicki(c, 860, 1120, .25, lt, { crouch: true, mouth: .5 }); c.restore(); }
  if (z < 1.5) toon(c, 420, 2500, 2.1, { kind: 'kuba', home: false, t: lt, expr: o.expr || 'smile', talk: !!o.talk, look: 0 });
  c.restore();
  c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, 0, W, H);
  c.restore();
  // UI nagrywania
  if (o.rec !== false) { fillRR(c, 380, 150, 320, 60, 30, 'rgba(0,0,0,.5)'); circ(c, 420, 180, 12, Math.floor(lt * 2) % 2 ? '#FF2A35' : '#7A1218'); txt(c, '00:' + String(Math.floor(lt + 12)).padStart(2, '0'), 470, 182, 30, '#FFFFFF', 800, 'left'); }
  fillRR(c, 80, 1600, 420, 64, 32, 'rgba(0,0,0,.45)'); txt(c, '#gryglicki #tarchomin', 290, 1633, 28, '#FFFFFF', 800);
  if (o.scrub) { fillRR(c, 80, 1700, 920, 10, 5, 'rgba(255,255,255,.3)'); fillRR(c, 80, 1700, 920 * o.scrub, 10, 5, '#FF2A55'); circ(c, 80 + 920 * o.scrub, 1705, 16, '#FFFFFF'); txt(c, 'KLATKA ' + Math.floor(o.scrub * 412), 540, 1760, 28, '#FFFFFF', 900); } }
// komentarze pod filmem TikTok
function ttComments(c, lt, o = {}) { selfieTT(c, lt, { rec: false, expr: 'smile' }); c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(0, 0, W, H);
  fillRR(c, 0, 760, W, 1160, 40, '#FFFFFF'); txt(c, 'Komentarze: 1', 540, 820, 30, '#14161B', 900); c.fillStyle = '#E6E8EC'; c.fillRect(0, 860, W, 2);
  const p = clamp(o.pop ?? 1); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 30);
  circ(c, 120, 950, 44, '#14161B'); c.save(); c.beginPath(); c.arc(120, 950, 44, 0, 7); c.clip(); c.translate(120, 960); c.scale(.28, .28); gryHead(c, lt, { mouth: .1 }); c.restore();
  txt(c, 'gryglicki_tarchomin', 190, 920, 26, '#8A8F98', 800, 'left'); txt(c, 'Fajnie było cię nagrać, Kuba 🙂', 190, 964, 32, '#14161B', 800, 'left'); txt(c, 'Do zobaczenia wieczorem. Otwórz mi.', 190, 1008, 32, '#14161B', 800, 'left'); txt(c, '2 min · Odpowiedz', 190, 1050, 22, '#8A8F98', 700, 'left'); txt(c, '♡ 0', 960, 980, 26, '#8A8F98', 800);
  c.restore(); fillRR(c, 60, 1760, 960, 90, 45, '#F1F2F4'); txt(c, 'Dodaj komentarz…', 120, 1806, 28, '#8A8F98', 700, 'left');
  if (o.profile) { fillRR(c, 140, 1110, 800, 120, 20, '#FDECEC'); txt(c, 'Konto nie istnieje', 540, 1152, 30, '#C8202F', 900); txt(c, '0 filmów · 0 obserwujących · utworzone 22.11.1999', 540, 1196, 22, '#8A5A5A', 800); } }
// mieszkanie babci: przedpokój z drzwiami (kubaHall) i babcia; o.babcia {x, s, o}, o.kid
function babciaHall(c, lt, o = {}) { kubaHall(c, lt, { underLight: o.under ?? 0, lampOn: o.lamp ?? true }); if (o.babcia) toon(c, o.babcia.x, o.babcia.y || 1880, o.babcia.s || .9, Object.assign({ kind: 'babcia', t: lt }, o.babcia.o)); if (o.kid) toon(c, o.kid.x, o.kid.y || 1880, o.kid.s || .8, Object.assign({ kind: 'kuba', home: true, t: lt }, o.kid.o)); NIGHT(c, o.dark ?? .45, o.lx ?? 540, o.ly ?? 700, 800); }
// karta postaci
function kartaGry(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'GRYGLICKI', 540, 330, 110, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z Tarchomina', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(540, 855); c.scale(.7, .7); c.translate(-540, -960); walWisla(c, lt, { dark: .45, fig: { x: 560, y: 1760, s: .62, mouth: .4 } }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: nocą na Tarchominie', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'UDAJE: głosy tych, których kochasz', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// ===================== TARCHOMIN 2.0: bloki z wielkiej płyty, wał, most, podwórko, pokój babci =====================
// blok z wielkiej płyty: x,y = lewy górny róg, w szerokość, fl pięter; o.pal (kolory pasów ocieplenia), o.seed, o.markWin [kolumna, piętro], o.wave (babcia macha)
function blokPlyta(c, lt, x, y, w, fl, o = {}) { const seed = o.seed || 0, cw = 66, fh = 58, cols = Math.floor((w - 30) / cw), h = fl * fh + 50; const pal = o.pal || ['#C9C2B0', '#B8B0A0'];
  fillRR(c, x, y, w, h, 0, pal[0]); for (let r = 0; r < fl; r++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(x, y + 30 + r * fh + fh - 2, w, 2); } for (let q = 0; q <= cols; q++) { c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(x + 15 + q * cw - 1, y, 2, h); }
  if (o.stripe) { c.fillStyle = o.stripe; c.fillRect(x + w * .62, y, w * .14, h); c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(x + w * .62, y, 6, h); }
  fillRR(c, x - 6, y - 10, w + 12, 14, 2, '#5A5A60'); if (o.antenna) { c.strokeStyle = '#3A3A40'; c.lineWidth = 3; c.beginPath(); c.moveTo(x + w * .3, y - 10); c.lineTo(x + w * .3, y - 70); c.moveTo(x + w * .3 - 26, y - 50); c.lineTo(x + w * .3 + 26, y - 50); c.moveTo(x + w * .3 - 18, y - 64); c.lineTo(x + w * .3 + 18, y - 64); c.stroke(); }
  for (let r = 0; r < fl; r++) for (let q = 0; q < cols; q++) { const wx = x + 15 + q * cw + 12, wy = y + 30 + r * fh + 8, hv = hash(seed * 997 + r * 31 + q * 7), lit = hv > .55, isM = o.markWin && o.markWin[0] === q && o.markWin[1] === r;
    const col = isM ? '#FFD88A' : lit ? (hv > .9 ? '#8FB0E8' : hv > .8 ? '#F2C07A' : '#E8B860') : '#141A28'; fillRR(c, wx, wy, 42, 36, 2, col);
    if (lit && !isM) { c.fillStyle = ['rgba(160,60,50,.45)', 'rgba(60,90,60,.4)', 'rgba(180,140,60,.35)', 'rgba(255,255,255,.25)'][Math.floor(hv * 40) % 4]; c.fillRect(wx, wy, 10, 36); c.fillRect(wx + 32, wy, 10, 36); if (hv > .9) { c.fillStyle = `rgba(150,190,255,${.15 + .15 * Math.sin(lt * 8 + q + r)})`; c.fillRect(wx, wy, 42, 36); } }
    c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(wx + 20, wy, 2, 36);
    if (isM) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(wx + 21, wy + 18, 4, wx + 21, wy + 18, 90); g.addColorStop(0, 'rgba(255,210,140,.55)'); g.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = g; c.fillRect(wx - 90, wy - 90, 220, 220); c.restore(); c.fillStyle = '#4A2A30'; c.beginPath(); c.ellipse(wx + 21, wy + 16, 8, 9, 0, 0, 7); c.fill(); c.fillRect(wx + 11, wy + 25, 20, 11); if (o.wave) { c.save(); c.translate(wx + 31, wy + 24); c.rotate(-.6 + Math.sin(lt * 6) * .5); c.fillRect(0, -16, 5, 16); c.restore(); } }
    // balkony co druga kolumna
    if (q % 3 === 1) { const bx = wx - 10, by = wy + 26; fillRR(c, bx, by, 62, 20, 2, o.bal || '#8A8A90'); c.strokeStyle = 'rgba(30,30,36,.6)'; c.lineWidth = 2; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(bx + 4 + k * 11, by); c.lineTo(bx + 4 + k * 11, by + 20); c.stroke(); }
      const hb = hash(seed * 13 + r * 5 + q); if (hb > .7) { c.fillStyle = '#D8D8DC'; c.beginPath(); c.ellipse(bx + 52, by - 8, 9, 11, -.4, 0, 7); c.fill(); c.strokeStyle = '#9A9AA0'; c.beginPath(); c.moveTo(bx + 52, by - 8); c.lineTo(bx + 60, by - 2); c.stroke(); }
      else if (hb > .5) { c.strokeStyle = 'rgba(200,200,200,.5)'; c.lineWidth = 1; c.beginPath(); c.moveTo(bx + 2, by - 10); c.lineTo(bx + 60, by - 10); c.stroke(); for (let k = 0; k < 4; k++) fillRR(c, bx + 6 + k * 14, by - 10, 10, 14 + (k % 2) * 6, 1, ['#C84A4A', '#4A7AC8', '#E8E0D0', '#5AA05A'][k]); }
      else if (hb > .38) { c.fillStyle = '#2E6A3A'; c.beginPath(); c.arc(bx + 12, by - 4, 8, 0, 7); c.arc(bx + 24, by - 6, 7, 0, 7); c.fill(); } } }
  // klatki schodowe: pionowe paski okien i daszki
  for (let k = 0; k < (o.doors || 2); k++) { const dx = x + w * (k + .5) / (o.doors || 2) - 30; fillRR(c, dx - 10, y + h - 6, 80, 12, 2, '#4A4A50'); fillRR(c, dx, y + h + 6, 60, 70, 2, '#3A4150'); c.fillStyle = 'rgba(232,226,200,.7)'; c.fillRect(dx + 8, y + h + 14, 44, 30); fillRR(c, dx + 66, y + h - 30, 30, 20, 2, '#2F5DA8'); txt(c, String((o.nr || 20) + k * 2), dx + 81, y + h - 20, 12, '#FFFFFF', 900); }
  return y + h; }
// most M. Skłodowskiej-Curie (Północny) nocą: x0..x1 na wysokości y, oświetlony, tramwaj
function mostPolnocny(c, lt, y, o = {}) { c.fillStyle = '#121620'; c.fillRect(0, y, W, 26); c.fillStyle = '#1C2230'; c.fillRect(0, y + 26, W, 10);
  for (let k = 0; k < 9; k++) { const px = k * 140 - 20; fillRR(c, px, y + 36, 20, 120, 2, '#0E121A'); }
  c.strokeStyle = '#2A3248'; c.lineWidth = 6; for (let k = 0; k < 7; k++) { const ax = k * 180 - 40; c.beginPath(); c.moveTo(ax, y); c.quadraticCurveTo(ax + 90, y - 54, ax + 180, y); c.stroke(); }
  for (let k = 0; k < 16; k++) { const lx = k * 72; c.fillStyle = '#2A3040'; c.fillRect(lx, y - 40, 3, 40); circ(c, lx + 2, y - 40, 4, '#FFE2A8'); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, lx + 2, y - 40, 14, 'rgba(255,220,150,.25)'); c.restore(); }
  if (o.tram !== false) { const tx = ((lt * 90) % (W + 600)) - 300; fillRR(c, tx, y - 34, 260, 32, 6, '#E8C020'); fillRR(c, tx, y - 14, 260, 8, 0, '#C8302F'); for (let k = 0; k < 7; k++) fillRR(c, tx + 12 + k * 35, y - 30, 26, 12, 2, '#FFF0C0'); c.strokeStyle = '#3A3A40'; c.lineWidth = 2; c.beginPath(); c.moveTo(tx + 120, y - 34); c.lineTo(tx + 140, y - 52); c.stroke(); } }
// wał nad Wisłą: rzeka z odbiciami, most, bloki za wałem, ścieżka, latarnie z ćmami, mgła, krzaki
// o.eyes, o.face, o.fig, o.kid, o.dark, o.flick
function walWisla(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#03050C'); sky.addColorStop(.7, '#141C34'); sky.addColorStop(1, '#2A2A44'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 70; k++) circ(c, hash(k + 900) * W, hash(k + 901) * 380, 1.2 + hash(k + 902), 'rgba(255,255,255,.55)'); circ(c, 180, 170, 46, '#EDE8D0'); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 180, 170, 110, 'rgba(230,230,210,.08)'); c.restore();
  // bloki Tarchomina na drugim planie
  blokPlyta(c, lt, 520, 260, 330, 11, { seed: 3, pal: ['#3A4058', '#323850'], stripe: 'rgba(120,80,110,.35)', antenna: true, doors: 0 });
  blokPlyta(c, lt, 820, 180, 300, 12, { seed: 5, pal: ['#424A62', '#3A4058'], stripe: 'rgba(80,120,110,.35)', doors: 0 });
  blokPlyta(c, lt, -60, 340, 320, 10, { seed: 8, pal: ['#3E4560', '#363C54'], doors: 0 });
  // las nadwiślański
  for (let k = 0; k < 30; k++) { const tx = k * 40 - 20, th = 60 + hash(k + 33) * 50; c.fillStyle = '#0A0E14'; c.beginPath(); c.arc(tx, 900 - th * .4, th * .6, 0, 7); c.fill(); }
  // rzeka
  const rv = c.createLinearGradient(0, 900, 0, 1080); rv.addColorStop(0, '#0C1220'); rv.addColorStop(1, '#141C2E'); c.fillStyle = rv; c.fillRect(0, 900, W, 180);
  mostPolnocny(c, lt, 880, {});
  for (let k = 0; k < 16; k++) { const lx = k * 72; for (let j = 0; j < 5; j++) { const yy = 930 + j * 26, wv = Math.sin(lt * 2 + k + j) * 8; c.fillStyle = `rgba(255,220,150,${.22 - j * .04})`; c.fillRect(lx - 8 + wv, yy, 20 - j * 2, 3); } }
  // mgła nad rzeką
  for (let k = 0; k < 6; k++) { const fx = ((k * 260 + lt * 18) % (W + 400)) - 200; const g = c.createRadialGradient(fx, 1060, 10, fx, 1060, 260); g.addColorStop(0, 'rgba(180,190,210,.16)'); g.addColorStop(1, 'rgba(180,190,210,0)'); c.fillStyle = g; c.fillRect(fx - 260, 900, 520, 320); }
  // wał (trawiasty nasyp) i ścieżka na koronie
  const gr = c.createLinearGradient(0, 1080, 0, 1920); gr.addColorStop(0, '#1C2A1C'); gr.addColorStop(1, '#0C140C'); c.fillStyle = gr; c.beginPath(); c.moveTo(0, 1120); c.quadraticCurveTo(540, 1060, W, 1120); c.lineTo(W, H); c.lineTo(0, H); c.fill();
  for (let k = 0; k < 140; k++) { const gx = hash(k + 400) * W, gy = 1140 + hash(k + 401) * 760, sw = Math.sin(lt * 1.6 + k) * 4; c.strokeStyle = `rgba(${60 + hash(k) * 40},${90 + hash(k + 1) * 50},60,.5)`; c.lineWidth = 2; c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + sw, gy - 14 - hash(k + 2) * 14); c.stroke(); }
  c.fillStyle = '#4A4A50'; c.beginPath(); c.moveTo(500, 1100); c.lineTo(600, 1100); c.lineTo(860, H); c.lineTo(250, H); c.fill(); c.fillStyle = 'rgba(0,0,0,.2)'; for (let k = 0; k < 12; k++) c.fillRect(540 - 40 - k * 25, 1140 + k * 66, 80 + k * 50, 3);
  // ławka, kosz, tablica „WAŁ – ZAKAZ WJAZDU”
  fillRR(c, 760, 1290, 150, 14, 3, '#5A3D26'); fillRR(c, 760, 1260, 150, 12, 3, '#5A3D26'); fillRR(c, 770, 1304, 8, 34, 2, '#2A2D36'); fillRR(c, 892, 1304, 8, 34, 2, '#2A2D36'); fillRR(c, 930, 1280, 40, 60, 6, '#2A5A3A');
  c.fillStyle = '#5A5E66'; c.fillRect(430, 1060, 6, 90); fillRR(c, 390, 1030, 90, 40, 4, '#E8E4DA'); txt(c, 'WAŁ', 435, 1044, 14, '#C8202F', 900); txt(c, 'zakaz wjazdu', 435, 1060, 10, '#14161B', 800);
  // latarnie z ćmami
  for (const [lx, ly, h] of [[700, 1000, 300], [960, 1100, 420]]) { c.fillStyle = '#1E2330'; c.fillRect(lx, ly, 10, h); fillRR(c, lx - 30, ly - 8, 70, 16, 8, '#2E3446'); const fl = o.flick && lx === 960 ? (Math.sin(lt * 37) > .2 ? 1 : .15) : 1; c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(lx + 5, ly, 6, lx, ly + h * .8, h * 1.1); lg.addColorStop(0, `rgba(255,214,140,${.5 * fl})`); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(lx - 10, ly); c.lineTo(lx + 20, ly); c.lineTo(lx + h * .7, ly + h + 80); c.lineTo(lx - h * .7, ly + h + 80); c.fill(); for (let m = 0; m < 6; m++) { const a = lt * (3 + m) + m; circ(c, lx + 5 + Math.cos(a) * (14 + m * 4), ly + 10 + Math.sin(a * 1.3) * (10 + m * 2), 2, `rgba(255,240,200,${.7 * fl})`); } c.restore(); }
  // krzaki po lewej
  for (let k = 0; k < 8; k++) { const bx = -40 + k * 62, by = 1230 + hash(k + 80) * 90, r = 90 + hash(k + 81) * 60; c.fillStyle = k % 2 ? '#0A120A' : '#0E170D'; c.beginPath(); c.arc(bx, by, r, 0, 7); c.fill(); for (let j = 0; j < 8; j++) { c.fillStyle = 'rgba(60,90,50,.25)'; c.beginPath(); c.arc(bx + (hash(k * 9 + j) - .5) * r * 1.4, by + (hash(k * 9 + j + 1) - .7) * r, 12, 0, 7); c.fill(); } }
  if (o.eyes) { const a = o.eyes; for (const sx of [-1, 1]) { circ(c, 220 + sx * 22, 1250, 6, `rgba(255,245,220,${a})`); c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 220 + sx * 22, 1250, 18, `rgba(255,240,200,${a * .3})`); c.restore(); } }
  if (o.face) { c.save(); c.globalAlpha = o.face; c.translate(210, 1290); c.scale(.55, .55); gryHead(c, lt, { mouth: .2 }); c.restore(); for (let k = 0; k < 4; k++) { c.fillStyle = '#0A120A'; c.beginPath(); c.arc(130 + k * 60, 1420, 80, 0, 7); c.fill(); } }
  if (o.fig) gryglicki(c, o.fig.x, o.fig.y, o.fig.s, lt, o.fig);
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  NIGHT(c, o.dark ?? .3, 960, 1200, 700); }
// podwórko między blokami: blok babci (12 pięter) z oknem, trzepak, plac zabaw, ławki, altana śmietnikowa, sklep osiedlowy, auta
// o.wave, o.mark, o.kid, o.fig, o.dark, o.swing
function podworko(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 600); sky.addColorStop(0, '#03050C'); sky.addColorStop(1, '#141C34'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 40; k++) circ(c, hash(k + 500) * W, hash(k + 501) * 120, 1.2, 'rgba(255,255,255,.5)');
  const by = blokPlyta(c, lt, 40, 40, 1000, 18, { seed: 11, pal: ['#B8B4A6', '#A8A496'], stripe: 'rgba(200,120,90,.5)', bal: '#7A8A9A', antenna: true, markWin: [9, 7], wave: o.wave, nr: 22, doors: 3 });
  // ziemia: chodnik, trawnik, piaskownica
  c.fillStyle = '#2A2E36'; c.fillRect(0, by + 76, W, H); c.fillStyle = '#1C2A1C'; c.fillRect(0, by + 160, W, H); c.fillStyle = '#4A4A50'; c.fillRect(0, by + 76, W, 84);
  const gy = by + 160;
  // trzepak
  c.strokeStyle = '#6A7080'; c.lineWidth = 10; c.beginPath(); c.moveTo(80, gy + 300); c.lineTo(80, gy + 120); c.lineTo(340, gy + 120); c.lineTo(340, gy + 300); c.moveTo(80, gy + 170); c.lineTo(340, gy + 170); c.stroke();
  // huśtawka
  c.strokeStyle = '#5A6070'; c.lineWidth = 8; c.beginPath(); c.moveTo(430, gy + 320); c.lineTo(500, gy + 120); c.lineTo(570, gy + 320); c.moveTo(500, gy + 120); c.lineTo(660, gy + 120); c.moveTo(590, gy + 320); c.lineTo(660, gy + 120); c.lineTo(730, gy + 320); c.stroke(); const sa = (o.swing ?? 1) * Math.sin(lt * 2.4) * .35; c.save(); c.translate(580, gy + 120); c.rotate(sa); c.strokeStyle = '#9AA0A8'; c.lineWidth = 3; c.beginPath(); c.moveTo(-26, 0); c.lineTo(-26, 150); c.moveTo(26, 0); c.lineTo(26, 150); c.stroke(); fillRR(c, -34, 148, 68, 12, 3, '#C83A3A'); c.restore();
  // ławka i latarnia
  fillRR(c, 780, gy + 240, 180, 16, 3, '#5A3D26'); fillRR(c, 780, gy + 206, 180, 14, 3, '#5A3D26'); c.fillStyle = '#1E2330'; c.fillRect(1000, gy - 60, 12, 380); fillRR(c, 960, gy - 70, 90, 18, 8, '#2E3446'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(1006, gy - 50, 6, 990, gy + 280, 420); lg.addColorStop(0, 'rgba(255,214,140,.5)'); lg.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = lg; c.fillRect(500, gy - 100, 600, 600); c.restore();
  // sklep osiedlowy w parterze (szyld)
  fillRR(c, 700, by + 6, 300, 60, 4, '#1F7A3A'); txt(c, 'SKLEP 24H', 850, by + 37, 30, '#FFFFFF', 900); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(60,200,110,.18)'; c.fillRect(680, by - 20, 340, 140); c.restore();
  // auta
  for (const [ax, col] of [[140, '#5A2A2A'], [520, '#2A3A5A']]) { fillRR(c, ax, by + 90, 240, 70, 24, col); fillRR(c, ax + 40, by + 60, 150, 44, 18, shade(col, -.1)); fillRR(c, ax + 50, by + 66, 60, 32, 6, '#121826'); fillRR(c, ax + 120, by + 66, 60, 32, 6, '#121826'); circ(c, ax + 50, by + 160, 22, '#0A0C12'); circ(c, ax + 190, by + 160, 22, '#0A0C12'); }
  if (o.fig) gryglicki(c, o.fig.x, o.fig.y, o.fig.s, lt, o.fig);
  if (o.kid) toon(c, o.kid.x, o.kid.y, o.kid.s, Object.assign({ t: lt }, o.kid.o));
  NIGHT(c, o.dark ?? .28, 1000, gy + 100, 700); }
// pokój babci (PRL): meblościanka z kryształami i telewizorem, wersalka (Kuba śpi), dywan we wzór, lampa z abażurem, zegar, makatka, firanki, okno na blok
// o.bed {expr, look}, o.time [h,m], o.lamp, o.door (uchylone drzwi do przedpokoju 0..1)
function pokojBabci(c, lt, o = {}) { c.fillStyle = '#D9C7A4'; c.fillRect(0, 0, W, 1400); for (let x = 0; x < W; x += 60) for (let y = 0; y < 1400; y += 60) { c.fillStyle = 'rgba(150,100,60,.10)'; c.beginPath(); c.arc(x + 30, y + 30, 10, 0, 7); c.fill(); c.fillStyle = 'rgba(150,100,60,.06)'; c.fillRect(x + 28, y, 4, 60); }
  // okno z firanką i blokiem naprzeciwko
  c.save(); c.beginPath(); c.rect(640, 180, 360, 460); c.clip(); c.fillStyle = '#0A1020'; c.fillRect(640, 180, 360, 460); blokPlyta(c, lt, 600, 230, 460, 8, { seed: 21, pal: ['#2A3046', '#232A3E'], doors: 0 }); c.restore();
  c.strokeStyle = '#F2EEE4'; c.lineWidth = 16; c.strokeRect(640, 180, 360, 460); c.beginPath(); c.moveTo(820, 180); c.lineTo(820, 640); c.stroke();
  c.fillStyle = 'rgba(255,255,255,.4)'; for (let k = 0; k < 13; k++) { c.beginPath(); c.moveTo(640 + k * 28, 170); c.quadraticCurveTo(654 + k * 28, 300, 668 + k * 28, 170); c.fill(); } for (const sx of [580, 990]) fillRR(c, sx, 150, 70, 540, 8, '#7A3A3A');
  fillRR(c, 620, 660, 400, 60, 6, '#E8E4DA'); for (let k = 0; k < 8; k++) fillRR(c, 630 + k * 48, 672, 36, 40, 4, '#D6D1C2'); // kaloryfer
  // meblościanka
  fillRR(c, 20, 200, 520, 1180, 6, '#6A4428'); for (let k = 0; k < 3; k++) { fillRR(c, 40 + k * 168, 220, 156, 320, 4, '#7A5030'); }
  fillRR(c, 40, 560, 492, 250, 4, '#2A1E16'); c.fillStyle = 'rgba(200,230,255,.12)'; c.fillRect(40, 560, 492, 250); for (let k = 0; k < 6; k++) { c.fillStyle = 'rgba(220,240,255,.55)'; c.beginPath(); c.moveTo(80 + k * 72, 780); c.lineTo(100 + k * 72, 700); c.lineTo(120 + k * 72, 780); c.fill(); } fillRR(c, 300, 600, 160, 110, 8, '#1A1A1E'); fillRR(c, 312, 610, 136, 90, 6, '#20283A');
  fillRR(c, 40, 830, 492, 530, 4, '#7A5030'); for (let k = 0; k < 3; k++) fillRR(c, 260, 900 + k * 150, 50, 10, 4, '#C9A15A');
  // zegar ścienny i makatka
  wallClock(c, 620, 110, 46, ...(o.time || [2, 0]));
  fillRR(c, 700, 760, 300, 200, 6, '#7A2A3A'); c.strokeStyle = '#E8C060'; c.lineWidth = 3; rr(c, 712, 772, 276, 176, 4); c.stroke(); txt(c, '❦', 850, 862, 70, '#E8C060', 900);
  // wersalka i dywan
  for (let r = 0; r < 4; r++) for (let q = 0; q < 8; q++) { c.fillStyle = (r + q) % 2 ? '#8A2A2A' : '#6A1E22'; c.beginPath(); c.moveTo(80 + q * 120 + 60, 1440 + r * 110); c.lineTo(80 + q * 120 + 120, 1440 + r * 110 + 55); c.lineTo(80 + q * 120 + 60, 1440 + r * 110 + 110); c.lineTo(80 + q * 120, 1440 + r * 110 + 55); c.fill(); }
  c.fillStyle = '#5A3A26'; c.fillRect(0, 1400, W, 40);
  fillRR(c, 560, 1000, 500, 120, 30, '#5A6A3A'); fillRR(c, 560, 1100, 500, 220, 24, '#6A7A44'); for (let k = 0; k < 6; k++) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(580 + k * 80, 1110, 6, 200); }
  if (o.bed) { fillRR(c, 600, 1060, 160, 90, 40, '#F2EEE4'); c.save(); c.translate(680, 1080); c.scale(.42, .42); toonHead(c, Object.assign({ kind: 'kuba', t: lt }, o.bed), toonPal({ kind: 'kuba' })); c.restore(); fillRR(c, 700, 1110, 360, 150, 30, '#B84A5A'); }
  // lampa z abażurem
  c.fillStyle = '#2A2D36'; c.fillRect(538, 0, 4, 120); c.fillStyle = o.lamp ? '#F2C07A' : '#8A6A4A'; c.beginPath(); c.moveTo(470, 180); c.lineTo(610, 180); c.lineTo(580, 120); c.lineTo(500, 120); c.fill();
  NIGHT(c, o.dark ?? .55, 820, 400, 600); }
// ===================== JEFF: postać (własny projekt) =====================
// głowa w (0,0): bardzo blada twarz, długie czarne potargane włosy, okrągłe oczy bez powiek z ciemnymi obwódkami,
// za szeroki uśmiech z ciemnymi liniami aż do policzków; o.grin 0..1, o.look, o.lean
function jeffHead(c, t, o = {}) { const gr = o.grin ?? .8;
  // włosy z tyłu
  c.fillStyle = '#0A0A0C'; c.beginPath(); c.moveTo(-120, -60); c.quadraticCurveTo(-140, -170, -20, -180); c.quadraticCurveTo(120, -186, 128, -60); c.lineTo(140, 150); c.lineTo(100, 120); c.lineTo(84, 190); c.lineTo(-84, 190); c.lineTo(-104, 120); c.lineTo(-142, 150); c.closePath(); c.fill();
  // twarz
  const fg = c.createRadialGradient(-10, -10, 10, 0, 10, 130); fg.addColorStop(0, '#FBFBF8'); fg.addColorStop(.7, '#E6E6E2'); fg.addColorStop(1, '#B8B8B6'); c.fillStyle = fg; c.beginPath(); c.ellipse(0, 10, 92, 118, 0, 0, 7); c.fill();
  // oczy: bez powiek, czarne obwódki
  for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 36, -20, 10, sx * 36, -20, 48); g.addColorStop(0, 'rgba(6,4,6,1)'); g.addColorStop(.75, 'rgba(24,16,22,.85)'); g.addColorStop(1, 'rgba(30,24,28,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(sx * 36, -20, 46, 40, 0, 0, 7); c.fill();
    circ(c, sx * 36, -20, 25, '#F6F4EE'); c.strokeStyle = 'rgba(170,40,50,.55)'; c.lineWidth = 1.6; for (let k = 0; k < 6; k++) { const a = k / 6 * 6.28; c.beginPath(); c.moveTo(sx * 36 + Math.cos(a) * 24, -20 + Math.sin(a) * 24); c.lineTo(sx * 36 + Math.cos(a + .2) * 12, -20 + Math.sin(a + .2) * 12); c.stroke(); }
    circ(c, sx * 36 + (o.look || 0) * 8, -18, 4, '#050407'); }
  for (const sx of [-1, 1]) { const cg = c.createRadialGradient(sx * 56, 40, 4, sx * 56, 40, 50); cg.addColorStop(0, 'rgba(90,80,90,.35)'); cg.addColorStop(1, 'rgba(90,80,90,0)'); c.fillStyle = cg; c.fillRect(sx * 56 - 50, -10, 100, 100); }
  // nos: małe cienie
  c.fillStyle = 'rgba(120,110,110,.35)'; for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 7, 28, 4, 3, 0, 0, 7); c.fill(); }
  // uśmiech: szeroki, wysoko w policzki, ciemne linie
  c.save(); c.translate(0, 62); const w = 58 + gr * 18; c.fillStyle = '#1A0A0C'; c.beginPath(); c.moveTo(-w, -18 - gr * 14); c.quadraticCurveTo(0, 30 + gr * 18, w, -18 - gr * 14); c.quadraticCurveTo(0, 8, -w, -18 - gr * 14); c.fill();
  c.save(); c.clip(); c.fillStyle = '#EDE8DC'; for (let k = -7; k <= 7; k++) { const x = k * w / 8, yy = -6 + Math.pow(k / 8, 2) * -14 * gr; fillRR(c, x - w / 17, yy, w / 8.5 - 2, 13, 2, '#EDE8DC'); } c.restore();
  c.strokeStyle = 'rgba(90,20,26,.75)'; c.lineWidth = 3; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * w, -18 - gr * 14); c.quadraticCurveTo(sx * (w + 14), -40 - gr * 16, sx * (w + 6), -62 - gr * 14); c.stroke(); for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(sx * (w + 2 + k * 3), -26 - k * 12 - gr * 14); c.lineTo(sx * (w + 12 + k * 3), -22 - k * 12 - gr * 14); c.stroke(); } } c.restore();
  // włosy z przodu: gęsta, potargana grzywka do brwi i kosmyki po bokach
  c.fillStyle = '#0A0A0C'; c.beginPath(); c.moveTo(-112, -50); c.quadraticCurveTo(-110, -200, 0, -190); c.quadraticCurveTo(112, -200, 114, -50);
  const pts = [[100, -60], [90, -86], [80, -40], [70, -88], [52, -86], [42, -54], [32, -90], [10, -92], [0, -64], [-10, -92], [-30, -90], [-40, -50], [-50, -88], [-70, -86], [-82, -44], [-92, -86], [-104, -62]]; for (const [px, py] of pts) c.lineTo(px, py); c.closePath(); c.fill();
  for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 98, -60); c.quadraticCurveTo(sx * 118, 40, sx * 100, 160); c.lineTo(sx * 86, 70); c.lineTo(sx * 80, 130); c.quadraticCurveTo(sx * 86, 0, sx * 84, -44); c.fill(); }
  c.strokeStyle = 'rgba(60,60,70,.5)'; c.lineWidth = 2; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(-80 + k * 22, -130); c.quadraticCurveTo(-76 + k * 22, -100, -84 + k * 22, -62); c.stroke(); } }
// cała postać: wysoki, w białej bluzie z kapturem (zsuniętym), czarne spodnie; y = ziemia; o.a, o.reach, o.lean
function jeff(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 150, 20, 'rgba(0,0,0,.45)');
  for (const sx of [-1, 1]) { fillRR(c, sx * 44 - 26, -620, 52, 590, 22, '#141418'); fillRR(c, sx * 44 - 40, -36, 90, 36, 14, '#0A0A0C'); }
  const g = c.createLinearGradient(-200, -1450, 200, -600); g.addColorStop(0, '#F0F0EC'); g.addColorStop(1, '#BCBCB6'); c.fillStyle = g;
  c.beginPath(); c.moveTo(-170, -1400); c.quadraticCurveTo(-200, -1000, -150, -620); c.lineTo(150, -620); c.quadraticCurveTo(200, -1000, 170, -1400); c.quadraticCurveTo(0, -1470, -170, -1400); c.fill();
  fillRR(c, -160, -660, 320, 46, 16, '#D6D6D0'); fillRR(c, -110, -900, 220, 140, 22, '#D0D0CA'); for (let k = 0; k < 9; k++) { c.fillStyle = `rgba(80,70,70,${.08 + hash(k + 900) * .12})`; c.beginPath(); c.ellipse(-120 + hash(k + 901) * 240, -1300 + hash(k + 902) * 600, 10 + hash(k + 903) * 22, 6 + hash(k + 904) * 14, 0, 0, 7); c.fill(); }
  c.fillStyle = '#D8D8D2'; c.beginPath(); c.ellipse(0, -1420, 150, 50, 0, 0, 7); c.fill(); // zsunięty kaptur
  c.strokeStyle = '#9A9A94'; c.lineWidth = 4; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 30, -1390); c.lineTo(sx * 34, -1250); c.stroke(); }
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 160, -1380); c.rotate(sx * .08 - (sx > 0 ? (o.reach || 0) * 1.2 : 0) + Math.sin(t * .8 + sx) * .03); fillRR(c, -32, 0, 64, 820, 28, '#E2E2DC'); fillRR(c, -32, 790, 64, 40, 14, '#CACAC4'); c.translate(0, 830); fillRR(c, -26, 0, 52, 60, 20, '#F2F0EA'); for (let f = 0; f < 4; f++) fillRR(c, -20 + f * 13, 50, 10, 60 + (f === 1 || f === 2 ? 10 : 0), 5, '#F2F0EA'); c.restore(); }
  c.save(); c.translate(0, -1580); c.rotate((o.lean ?? .1) + Math.sin(t * .6) * .03); c.scale(1.2, 1.2); jeffHead(c, t, o); c.restore();
  c.restore(); }
// ===================== POKÓJ KUBY NOCĄ (blok, 4. piętro) =====================
// drzwi na korytarz (lewo), łóżko (środek), okno z żaluzją (prawo), biurko z komputerem, plakaty, pluszak, budzik
// o.bed {expr, look, eyes:'closed'}, o.phone (poświata telefonu na twarzy), o.under (światło pod drzwiami 0..1), o.door (otwarcie 0..1), o.fig (Jeff w drzwiach/obok), o.time, o.dark, o.day
function pokojJ(c, lt, o = {}) { const day = o.day;
  c.fillStyle = day ? '#C8D2DC' : '#3A4254'; c.fillRect(0, 0, W, 1380); for (let x = 0; x < W; x += 80) { c.fillStyle = 'rgba(255,255,255,.03)'; c.fillRect(x, 0, 40, 1380); }
  c.fillStyle = day ? '#9A7A5A' : '#3A2C22'; c.fillRect(0, 1380, W, 540); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 1400 + k * 60, W, 3); }
  // drzwi na korytarz
  const dx = 40, dy = 420, dw = 280, dh = 960, op = clamp(o.door || 0);
  fillRR(c, dx - 16, dy - 16, dw + 32, dh + 16, 4, day ? '#E8E4DA' : '#5A5A60');
  if (op > 0) { const g = c.createLinearGradient(dx, 0, dx + dw, 0); g.addColorStop(0, '#E8C890'); g.addColorStop(1, '#B89060'); c.fillStyle = g; c.fillRect(dx, dy, dw, dh); if (o.fig) jeff(c, dx + dw * .55, dy + dh, .58, lt, Object.assign({ a: 1 }, o.fig)); }
  c.save(); c.translate(dx, dy); c.scale(1 - op * .85, 1); fillRR(c, 0, 0, dw, dh, 2, day ? '#D8D0C0' : '#6A5A48'); c.strokeStyle = 'rgba(0,0,0,.2)'; c.lineWidth = 4; c.strokeRect(30, 40, dw - 60, 380); c.strokeRect(30, 480, dw - 60, 420); fillRR(c, dw - 60, 470, 40, 14, 6, '#C9A15A'); c.restore();
  if (o.under) { c.save(); c.globalCompositeOperation = 'lighter'; const ug = c.createLinearGradient(0, dy + dh, 0, dy + dh + 200); ug.addColorStop(0, `rgba(255,214,150,${.6 * o.under})`); ug.addColorStop(1, 'rgba(255,214,150,0)'); c.fillStyle = ug; c.beginPath(); c.moveTo(dx, dy + dh); c.lineTo(dx + dw, dy + dh); c.lineTo(dx + dw + 120, dy + dh + 220); c.lineTo(dx - 80, dy + dh + 220); c.fill(); fillRR(c, dx, dy + dh - 6, dw, 6, 1, `rgba(255,220,160,${o.under})`); if (o.feet) { c.fillStyle = 'rgba(0,0,0,.85)'; c.fillRect(dx + 70, dy + dh - 6, 50, 6); c.fillRect(dx + 160, dy + dh - 6, 50, 6); } c.restore(); }
  // okno z żaluzją i blokiem naprzeciwko
  c.save(); c.beginPath(); c.rect(700, 200, 320, 420); c.clip(); c.fillStyle = day ? '#AFC8E0' : '#0A1022'; c.fillRect(700, 200, 320, 420); blokPlyta(c, lt, 680, 260, 380, 7, { seed: 33, pal: day ? ['#C8C0B0', '#B8B0A0'] : ['#2A3046', '#232A3E'], doors: 0 }); c.restore();
  c.strokeStyle = '#E8E4DA'; c.lineWidth = 14; c.strokeRect(700, 200, 320, 420); for (let k = 0; k < 9; k++) { c.fillStyle = day ? 'rgba(240,240,236,.5)' : 'rgba(200,200,196,.35)'; c.fillRect(700, 200 + k * 22, 320, 10); } fillRR(c, 680, 620, 360, 24, 4, '#E8E4DA');
  // plakaty i półka
  fillRR(c, 380, 220, 170, 230, 4, '#1E2A4A'); txt(c, '★', 465, 300, 70, '#F5C542', 900); txt(c, 'SPACE', 465, 400, 26, '#FFFFFF', 900); fillRR(c, 380, 480, 260, 16, 4, '#5A3D26'); for (let k = 0; k < 6; k++) fillRR(c, 392 + k * 40, 420, 30, 60, 3, ['#C84A4A', '#4A7AC8', '#5AA05A', '#E8B040', '#8A5AC8', '#E86A3A'][k]);
  // biurko z komputerem
  fillRR(c, 720, 860, 340, 24, 4, '#4A3A2E'); fillRR(c, 740, 884, 20, 220, 3, '#2A2D36'); fillRR(c, 1020, 884, 20, 220, 3, '#2A2D36'); fillRR(c, 790, 700, 220, 150, 8, '#14161B'); fillRR(c, 800, 710, 200, 130, 4, o.pc ? '#3A5AA8' : '#0A0C14'); fillRR(c, 880, 850, 40, 12, 3, '#14161B');
  // łóżko
  fillRR(c, 300, 1000, 640, 90, 30, day ? '#5A6A8A' : '#2A3046'); fillRR(c, 300, 1080, 640, 300, 24, day ? '#4A5A7A' : '#232A3E'); fillRR(c, 300, 960, 40, 420, 10, '#5A3D26');
  if (o.bed) { fillRR(c, 360, 1030, 190, 100, 40, day ? '#F2EEE4' : '#B8B8C0'); c.save(); c.translate(450, 1050); c.scale(.5, .5); toonHead(c, Object.assign({ kind: 'kuba', t: lt }, o.bed), toonPal({ kind: 'kuba' })); c.restore(); fillRR(c, 470, 1100, 470, 230, 40, day ? '#C85A5A' : '#6A2A3A'); for (let k = 0; k < 8; k++) txt(c, '✦', 520 + (k % 4) * 110, 1160 + Math.floor(k / 4) * 90, 26, 'rgba(255,230,180,.35)', 900);
    if (o.phone) { fillRR(c, 560, 1060, 50, 86, 8, '#0E1018'); c.save(); c.globalCompositeOperation = 'lighter'; const pg = c.createRadialGradient(560, 1080, 6, 500, 1060, 220); pg.addColorStop(0, 'rgba(150,190,255,.55)'); pg.addColorStop(1, 'rgba(150,190,255,0)'); c.fillStyle = pg; c.fillRect(260, 840, 480, 440); c.restore(); } }
  // pluszak, szafka nocna z budzikiem
  c.fillStyle = '#B0773A'; circ(c, 900, 1020, 30, '#B0773A'); circ(c, 900, 975, 24, '#B0773A'); circ(c, 882, 958, 9, '#B0773A'); circ(c, 918, 958, 9, '#B0773A');
  fillRR(c, 960, 1080, 120, 200, 6, '#5A3D26'); fillRR(c, 970, 1040, 100, 50, 8, '#14161B'); c.save(); c.shadowColor = '#FF3B30'; c.shadowBlur = 12; txt(c, o.time || '2:47', 1020, 1066, 30, '#FF3B30', 900); c.restore();
  if (o.figBed) jeff(c, o.figBed.x ?? 640, o.figBed.y ?? 1500, o.figBed.s ?? .72, lt, o.figBed);
  if (!day) NIGHT(c, o.dark ?? .6, o.lx ?? 520, o.ly ?? 1080, 520);
}
// zbliżenie: telefon z ekranem; o.screen(c) rysuje w środku (1080x1920 przeskalowane), o.notif [tytuł, tekst, ikona], o.clock, o.time
function telJ(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 960); c.rotate(-.02); c.shadowColor = 'rgba(120,150,255,.4)'; c.shadowBlur = 80; fillRR(c, -360, -660, 720, 1320, 80, '#1A1C22'); c.shadowColor = 'transparent'; fillRR(c, -334, -634, 668, 1268, 60, '#0A0C14'); c.save(); c.beginPath(); rr(c, -334, -634, 668, 1268, 60); c.clip();
  if (o.screen) { c.save(); c.translate(-334, -634); c.scale(668 / 1080, 1268 / 1920); o.screen(c); c.restore(); }
  else { txt(c, o.clock || '2:47', 0, -380, 150, '#FFFFFF', 700); txt(c, 'piątek, 4 grudnia', 0, -270, 34, '#C9CDD2', 700); }
  txt(c, o.time || '02:47', -230, -590, 26, '#FFFFFF', 800);
  if (o.notif) { const a = eout(clamp((lt - .4) / .4)); c.save(); c.translate(0, -140 + (1 - a) * -80); c.globalAlpha = a; fillRR(c, -300, -80, 600, 170, 30, 'rgba(240,240,245,.95)'); circ(c, -230, 0, 44, o.notif[2] || '#14161B'); txt(c, '?', -230, 4, 50, '#FFF', 900); c.textAlign = 'left'; c.font = '900 32px Inter, sans-serif'; c.fillStyle = '#14161B'; c.fillText(o.notif[0], -170, -12); c.font = '700 30px Inter, sans-serif'; c.fillStyle = '#4A4E58'; c.fillText(o.notif[1], -170, 36); c.textAlign = 'center'; c.restore(); }
  if (o.caption) { fillRR(c, -300, 470, 600, 100, 24, 'rgba(47,111,235,.95)'); txt(c, o.caption, 0, 522, 34, '#FFFFFF', 800); }
  c.restore(); c.restore(); }
// POV przez rzęsy: obraz w szparze między powiekami; o.open 0..1, inner(c)
function rzesy(c, lt, open, inner) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); const h = 120 + open * 520; c.save(); c.beginPath(); c.ellipse(540, 960, 620, h, 0, 0, 7); c.clip(); inner(c); c.fillStyle = 'rgba(10,8,12,.35)'; c.fillRect(0, 0, W, H); c.restore();
  const g = c.createRadialGradient(540, 960, h * .4, 540, 960, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.85)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.strokeStyle = '#050407'; c.lineWidth = 7; c.lineCap = 'round'; for (let k = 0; k < 40; k++) { const x = 40 + k * 26, yt = 960 - h * Math.sqrt(Math.max(0, 1 - Math.pow((x - 540) / 620, 2))), yb = 960 + h * Math.sqrt(Math.max(0, 1 - Math.pow((x - 540) / 620, 2))); c.beginPath(); c.moveTo(x, yt - 4); c.quadraticCurveTo(x + 6, yt + 40, x + 14 + (x - 540) * .03, yt + 90); c.stroke(); c.beginPath(); c.moveTo(x, yb + 4); c.quadraticCurveTo(x + 4, yb - 20, x + 8, yb - 44); c.stroke(); } }
// karta postaci
function kartaJeff(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'JEFF THE KILLER', 540, 330, 92, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z internetu', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(540, 855); c.scale(.72, .72); c.translate(-540, -960); pokojJ(c, lt, { door: 1, fig: { grin: 1, look: 0 }, under: 1, dark: .5 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: gdy nie śpisz po północy', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'SZEPCZE: „Idź spać”', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// ===================== NOCNY POCIĄG DO ZAKOPANEGO =====================
// wagon z boku: x = lewy koniec, y = szyny; o.lit (okna świecą), o.win {i, fig} – postać w oknie i
function wagonBok(c, lt, x, y, s, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const L = 1500;
  fillRR(c, 0, -520, L, 470, 30, '#D8DCE0'); fillRR(c, 0, -380, L, 150, 0, '#1E3A6A'); fillRR(c, 0, -228, L, 14, 0, '#C8202F'); fillRR(c, 0, -520, L, 40, 20, '#9AA2AB');
  for (let k = 0; k < 9; k++) { const wx = 70 + k * 150; if (k === 4) { fillRR(c, wx - 10, -470, 110, 400, 6, '#2A3A5A'); fillRR(c, wx, -430, 40, 140, 4, '#E8D8A8'); fillRR(c, wx + 50, -430, 40, 140, 4, '#E8D8A8'); continue; } fillRR(c, wx, -360, 120, 110, 8, o.lit === false ? '#141A28' : '#F2D898'); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(wx + 58, -360, 4, 110); c.fillStyle = 'rgba(120,80,50,.35)'; c.fillRect(wx, -360, 22, 110);
    if (o.win && o.win.i === k) { c.save(); c.beginPath(); rr(c, wx, -360, 120, 110, 8); c.clip(); c.fillStyle = '#E8D8A8'; c.fillRect(wx, -360, 120, 110); jeff(c, wx + 60, -150, .12, lt, { grin: 1, reach: o.win.wave ? .9 + Math.sin(lt * 6) * .3 : 0 }); c.restore(); } }
  txt(c, 'IC', 120, -470, 34, '#1E3A6A', 900); txt(c, '2', 1400, -470, 40, '#1E3A6A', 900);
  for (const wx of [180, 360, 1140, 1320]) { circ(c, wx, -20, 46, '#141518'); circ(c, wx, -20, 20, '#5E6670'); } fillRR(c, 120, -60, 1260, 30, 6, '#2A2D36');
  c.restore(); }
// peron nocą: wiata, lampy, tablica stacji, żółta linia, śnieg; o.name, o.train (x wagonu), o.kid, o.mama, o.fig {x,s}
function peron(c, lt, o = {}) { const day = o.day; const sky = c.createLinearGradient(0, 0, 0, 900); if (day) { sky.addColorStop(0, '#7AA0D0'); sky.addColorStop(1, '#D8E4F0'); } else { sky.addColorStop(0, '#04060E'); sky.addColorStop(1, '#1C2440'); } c.fillStyle = sky; c.fillRect(0, 0, W, H);
  if (day) { c.fillStyle = '#8A98B0'; c.beginPath(); c.moveTo(0, 820); c.lineTo(180, 560); c.lineTo(300, 650); c.lineTo(470, 380); c.lineTo(560, 470); c.lineTo(640, 420); c.lineTo(820, 600); c.lineTo(1000, 520); c.lineTo(W, 700); c.lineTo(W, 900); c.lineTo(0, 900); c.fill(); c.fillStyle = '#F4F6FA'; c.beginPath(); c.moveTo(430, 440); c.lineTo(470, 380); c.lineTo(520, 430); c.lineTo(500, 470); c.fill(); for (let k = 0; k < 16; k++) { const tx = k * 70; c.fillStyle = '#2A4A3A'; c.beginPath(); c.moveTo(tx, 760); c.lineTo(tx - 30, 900); c.lineTo(tx + 30, 900); c.fill(); ell(c, tx, 790, 16, 6, '#F4F6FA'); } }
  else { for (let k = 0; k < 60; k++) circ(c, hash(k + 300) * W, hash(k + 301) * 400, 1.3, 'rgba(255,255,255,.55)'); blokPlyta(c, lt, 640, 300, 460, 9, { seed: 44, pal: ['#2A3046', '#232A3E'], doors: 0 }); }
  // tory i peron
  c.fillStyle = day ? '#8A8A90' : '#1A1C22'; c.fillRect(0, 900, W, 240); for (let k = 0; k < 20; k++) fillRR(c, k * 60, 1080, 40, 14, 2, day ? '#5A4A3A' : '#2A2420'); c.fillStyle = '#9AA2AB'; c.fillRect(0, 1070, W, 6); c.fillRect(0, 1110, W, 6);
  if (o.train != null) wagonBok(c, lt, o.train, 1110, .72, { lit: !day, win: o.win });
  c.fillStyle = day ? '#C8C8C4' : '#4A4C54'; c.fillRect(0, 1140, W, 780); fillRR(c, 0, 1140, W, 22, 0, '#F2C200'); for (let k = 0; k < 14; k++) ell(c, hash(k + 50) * W, 1180 + hash(k + 51) * 700, 80, 10, day ? 'rgba(255,255,255,.7)' : 'rgba(230,236,246,.25)');
  // wiata z tablicą
  c.fillStyle = '#3A3F48'; c.fillRect(160, 600, 14, 560); c.fillRect(900, 600, 14, 560); fillRR(c, 120, 580, 840, 34, 6, '#5E6670'); ell(c, 540, 578, 420, 12, day ? '#F4F6FA' : 'rgba(240,244,250,.9)');
  fillRR(c, 360, 640, 360, 80, 8, '#1E3A6A'); c.strokeStyle = '#FFFFFF'; c.lineWidth = 3; rr(c, 368, 648, 344, 64, 6); c.stroke(); txt(c, o.name || 'WARSZAWA WSCHODNIA', 540, 682, o.name && o.name.length > 14 ? 28 : 34, '#FFFFFF', 900);
  if (!day) for (const lx of [260, 820]) { fillRR(c, lx - 40, 620, 80, 16, 6, '#2E3446'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(lx, 640, 6, lx, 1000, 460); lg.addColorStop(0, 'rgba(255,220,160,.45)'); lg.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(lx - 30, 640); c.lineTo(lx + 30, 640); c.lineTo(lx + 320, 1600); c.lineTo(lx - 320, 1600); c.fill(); c.restore(); }
  if (o.fig) jeff(c, o.fig.x, o.fig.y ?? 1500, o.fig.s ?? .5, lt, o.fig);
  if (o.mama) toon(c, o.mama.x, 1880, o.mama.s || .8, Object.assign({ kind: 'mama', cloth: '#3A6A8A', hair: '#6A3A22', t: lt }, o.mama.o));
  if (o.kid) toon(c, o.kid.x, 1880, o.kid.s || .72, Object.assign({ kind: 'kuba', home: false, t: lt }, o.kid.o));
  snowfall(c, lt, 70, day ? .9 : .7); if (!day) NIGHT(c, o.dark ?? .3, 540, 1200, 700); }
// przedział z kuszetkami (widok od drzwi na okno): 3 półki po bokach, okno, stolik, niebieska lampka; Kuba na górnej po lewej, mama na dolnej po prawej
// o.kuba {expr, look, eyes}, o.phone, o.mama (śpi), o.station (stacja mija za oknem), o.dark, o.lamp
function przedzial(c, lt, o = {}) { c.fillStyle = '#2A2E38'; c.fillRect(0, 0, W, H);
  // okno z przesuwającą się nocą
  c.save(); c.beginPath(); rr(c, 370, 520, 340, 400, 24); c.clip(); c.fillStyle = '#060A14'; c.fillRect(370, 520, 340, 400); for (let k = 0; k < 14; k++) { const x = 370 + (((hash(k + 60) * 900) - lt * 900 * (1 + hash(k) * 2)) % 900 + 900) % 900 - 200; c.fillStyle = `rgba(255,210,150,${.2 + hash(k + 61) * .5})`; c.fillRect(x, 560 + hash(k + 62) * 300, 40 + hash(k + 63) * 90, 3); }
  for (let k = 0; k < 8; k++) { const tx = 370 + (((k * 140) - lt * 600) % 1120 + 1120) % 1120 - 200; c.fillStyle = '#0C1410'; c.beginPath(); c.moveTo(tx, 760); c.lineTo(tx - 50, 920); c.lineTo(tx + 50, 920); c.fill(); }
  if (o.station) { const sx = 900 - clamp(o.station.p) * 900; c.fillStyle = '#3A3C44'; c.fillRect(sx - 200, 820, 600, 100); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(sx + 100, 640, 4, sx + 100, 820, 220); lg.addColorStop(0, 'rgba(255,220,160,.6)'); lg.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = lg; c.fillRect(sx - 150, 600, 500, 320); c.restore(); c.fillStyle = '#2A2D36'; c.fillRect(sx + 96, 640, 6, 180); fillRR(c, sx - 40, 700, 120, 34, 4, '#1E3A6A'); txt(c, o.station.name || 'PODLESIE', sx + 20, 718, 16, '#FFFFFF', 900); if (o.station.fig) jeff(c, sx + 200, 860, .09, lt, { grin: 1, reach: o.station.wave ? .9 + Math.sin(lt * 6) * .3 : 0 }); }
  snowfall(c, lt * 3, 30, .5); c.restore();
  c.strokeStyle = '#8A8E98'; c.lineWidth = 16; rr(c, 370, 520, 340, 400, 24); c.stroke(); c.fillStyle = '#6A2A3A'; c.fillRect(360, 500, 60, 440); c.fillRect(660, 500, 60, 440); fillRR(c, 380, 940, 320, 30, 6, '#5A5E66'); fillRR(c, 500, 900, 30, 46, 6, '#3A8ADA'); fillRR(c, 560, 910, 40, 36, 6, '#F2F0EA');
  // półki po bokach (perspektywa)
  for (const side of [-1, 1]) { const x0 = side < 0 ? 0 : W, x1 = side < 0 ? 360 : 720; for (let r = 0; r < 3; r++) { const y = 420 + r * 420; c.fillStyle = '#3A3E4A'; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y + 140); c.lineTo(x1, y + 190); c.lineTo(x0, y + 120); c.fill(); c.fillStyle = r === 0 ? '#2A3A6A' : '#2A3A6A'; c.beginPath(); c.moveTo(x0, y - 40); c.lineTo(x1, y + 110); c.lineTo(x1, y + 140); c.lineTo(x0, y); c.fill(); c.fillStyle = '#E8E4DA'; c.beginPath(); c.moveTo(x0 + side * -10, y - 40); c.lineTo(x0 + side * -140, y - 4); c.lineTo(x0 + side * -140, y + 20); c.lineTo(x0 + side * -10, y - 14); c.fill(); } }
  c.strokeStyle = '#9AA2AB'; c.lineWidth = 8; c.beginPath(); c.moveTo(330, 200); c.lineTo(330, 1500); c.stroke(); for (let k = 0; k < 10; k++) { c.beginPath(); c.moveTo(310, 260 + k * 120); c.lineTo(350, 260 + k * 120); c.stroke(); }
  fillRR(c, 0, 80, W, 80, 0, '#4A4E58'); for (let k = 0; k < 3; k++) fillRR(c, 120 + k * 300, 40, 220, 90, 10, ['#C84A4A', '#3A6A9A', '#4A8A5A'][k]);
  // Kuba na górnej półce po lewej
  if (o.kuba !== false) { fillRR(c, 0, 790, 330, 80, 20, '#C8C8D0'); c.save(); c.translate(175, 770); c.scale(.85, .85); toonHead(c, Object.assign({ kind: 'kuba', t: lt }, o.kuba || {}), toonPal({ kind: 'kuba' })); c.restore(); fillRR(c, 190, 800, 170, 120, 30, '#5A6A8A');
    if (o.phone) { fillRR(c, 240, 740, 50, 84, 8, '#0E1018'); c.save(); c.globalCompositeOperation = 'lighter'; const pg = c.createRadialGradient(250, 760, 6, 160, 770, 260); pg.addColorStop(0, 'rgba(150,190,255,.6)'); pg.addColorStop(1, 'rgba(150,190,255,0)'); c.fillStyle = pg; c.fillRect(-100, 500, 600, 560); c.restore(); } }
  // mama na dolnej po prawej
  if (o.mama !== false) { fillRR(c, 760, 1220, 320, 80, 24, '#C8C8D0'); c.save(); c.translate(960, 1210); c.scale(.55, .55); toonHead(c, { kind: 'mama', t: lt, eyes: 'closed', expr: 'tired' }, toonPal({ kind: 'mama', hair: '#6A3A22' })); c.restore(); fillRR(c, 740, 1250, 260, 140, 40, '#8A5A6A'); }
  if (o.fig) jeff(c, o.fig.x ?? 540, o.fig.y ?? 1900, o.fig.s ?? .9, lt, o.fig);
  // niebieska lampka nocna
  c.save(); c.globalCompositeOperation = 'lighter'; const nl = c.createRadialGradient(540, 200, 10, 540, 400, 700); nl.addColorStop(0, `rgba(90,120,255,${o.lamp ?? .25})`); nl.addColorStop(1, 'rgba(90,120,255,0)'); c.fillStyle = nl; c.fillRect(0, 0, W, H); c.restore(); fillRR(c, 500, 170, 80, 24, 8, '#5A7AFF');
  NIGHT(c, o.dark ?? .45, 540, 700, 700); }
// drzwi przedziału z matową szybą: o.word (napis na zaparowanej szybie), o.sil (sylwetka za szybą 0..1), o.open (0..1), o.fig (Jeff w środku)
function drzwiPrz(c, lt, o = {}) { c.fillStyle = '#2A2E38'; c.fillRect(0, 0, W, H); const op = clamp(o.open || 0);
  fillRR(c, 140, 160, 800, 1620, 10, '#5A5E66');
  c.save(); c.beginPath(); c.rect(170, 190, 740, 1560); c.clip(); const cg = c.createLinearGradient(0, 190, 0, 1750); cg.addColorStop(0, '#E8C890'); cg.addColorStop(1, '#8A6A48'); c.fillStyle = cg; c.fillRect(170, 190, 740, 1560); c.fillStyle = '#6A4A3A'; c.fillRect(170, 1500, 740, 250); for (let k = 0; k < 4; k++) { fillRR(c, 200 + k * 180, 260, 140, 260, 8, '#141A28'); }
  if (o.fig) jeff(c, 560, 1820, .56, lt, o.fig); c.restore();
  c.save(); c.translate(170 + op * 680, 0); fillRR(c, 0, 190, 740, 1560, 6, '#6A6E78'); c.save(); c.beginPath(); rr(c, 60, 260, 620, 760, 10); c.clip(); c.fillStyle = 'rgba(230,236,240,.55)'; c.fillRect(60, 260, 620, 760);
  if (o.sil) { c.save(); c.globalAlpha = o.sil * .8; c.fillStyle = '#C8C8C4'; c.beginPath(); c.ellipse(360, 520, 90, 110, 0, 0, 7); c.fill(); c.fillRect(220, 620, 280, 500); c.fillStyle = '#1A1A1E'; c.beginPath(); c.ellipse(360, 470, 100, 80, 0, Math.PI, 0); c.fill(); c.restore(); }
  for (let k = 0; k < 200; k++) circ(c, 60 + hash(k + 40) * 620, 260 + hash(k + 41) * 760, 2 + hash(k + 42) * 3, 'rgba(255,255,255,.3)');
  if (o.word) { const a = clamp(o.word); c.save(); c.globalAlpha = a; c.font = '900 120px Georgia, serif'; c.textAlign = 'center'; c.fillStyle = 'rgba(40,40,50,.85)'; c.fillText('IDŹ', 370, 600); c.fillText('SPAĆ', 370, 740); c.textAlign = 'left'; for (let k = 0; k < 6; k++) { c.fillStyle = 'rgba(40,40,50,.5)'; c.fillRect(250 + k * 50, 610 + hash(k) * 30, 5, 40 + hash(k + 1) * 60); } c.restore(); }
  c.restore(); c.fillStyle = '#8A2A3A'; for (let k = 0; k < 8; k++) c.fillRect(60 + k * 78, 260, 40, 160); fillRR(c, 640, 1040, 30, 120, 10, '#C9CDD2'); c.restore();
  NIGHT(c, o.dark ?? .5, 540, 800, 700); }
// korytarz wagonu w perspektywie: okna po lewej, drzwi przedziałów po prawej, lampy gasną od końca; o.off (ile lamp zgasło 0..6), o.figD (0 daleko..1 blisko)
function korytarzW(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); const vx = 540, vy = 820;
  const P = (x, y, d) => [vx + (x - vx) * d, vy + (y - vy) * d];
  c.fillStyle = '#3A2A26'; c.beginPath(); c.moveTo(...P(0, H, 1)); c.lineTo(...P(W, H, 1)); c.lineTo(...P(W, H, .08)); c.lineTo(...P(0, H, .08)); c.fill();
  c.fillStyle = '#C8C0B0'; c.beginPath(); c.moveTo(...P(0, 0, 1)); c.lineTo(...P(W, 0, 1)); c.lineTo(...P(W, 0, .08)); c.lineTo(...P(0, 0, .08)); c.fill();
  c.fillStyle = '#8A8478'; c.beginPath(); c.moveTo(...P(0, 0, 1)); c.lineTo(...P(0, H, 1)); c.lineTo(...P(0, H, .08)); c.lineTo(...P(0, 0, .08)); c.fill();
  c.fillStyle = '#9A9484'; c.beginPath(); c.moveTo(...P(W, 0, 1)); c.lineTo(...P(W, H, 1)); c.lineTo(...P(W, H, .08)); c.lineTo(...P(W, 0, .08)); c.fill();
  for (let k = 0; k < 7; k++) { const d0 = 1 / (1 + k * .55), d1 = 1 / (1 + (k + .6) * .55); // okna po lewej
    const a = P(0, 500, d0), b = P(0, 500, d1), cc = P(0, 1050, d1), dd = P(0, 1050, d0); c.fillStyle = '#0A1020'; c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.lineTo(...cc); c.lineTo(...dd); c.fill();
    const e = P(W, 360, d0), f = P(W, 360, d1), g = P(W, 1500, d1), h = P(W, 1500, d0); c.fillStyle = '#6A5A48'; c.beginPath(); c.moveTo(...e); c.lineTo(...f); c.lineTo(...g); c.lineTo(...h); c.fill(); c.fillStyle = 'rgba(230,236,240,.25)'; const e2 = P(W, 420, d0 * .98), g2 = P(W, 900, d1 * 1.02); c.fillRect(Math.min(e2[0], g2[0]), e2[1], Math.abs(g2[0] - e2[0]) * .7, g2[1] - e2[1]);
    const lp = P(540, 0, (d0 + d1) / 2), on = k < 7 - (o.off || 0) || (k === 7 - (o.off || 0) - 1 && Math.sin(lt * 40) > 0); fillRR(c, lp[0] - 60 * d0, lp[1] - 10, 120 * d0, 20 * d0 + 4, 4, on ? '#FFF2C8' : '#3A3A40'); if (on) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(lp[0], lp[1], 4, lp[0], lp[1] + 300 * d0, 500 * d0); lg.addColorStop(0, 'rgba(255,230,170,.35)'); lg.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = lg; c.fillRect(lp[0] - 600, lp[1], 1200, 900 * d0 + 200); c.restore(); } }
  if (o.figD != null) { const d = .12 + o.figD * .7, fp = P(540, H, d); jeff(c, fp[0], fp[1], 1.0 * d, lt, { grin: 1 }); }
  c.fillStyle = `rgba(0,0,0,${.25 + (o.off || 0) * .1})`; c.fillRect(0, 0, W, H); }
// karta postaci
function kartaJeff2(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'JEFF THE KILLER', 540, 330, 92, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z internetu', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(540, 855); c.scale(.72, .72); c.translate(-540, -960); korytarzW(c, lt, { figD: .55 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: gdy nie śpisz po północy', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'SZEPCZE: „Idź spać”', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }

// ===================== KRAMPUS (własny wygląd) =====================
// głowa: rogi kozła, kudłate futro, ciemnoczerwona skóra, bursztynowe oczy z poziomą źrenicą, kły, długi jęzor
// o.look (-1..1), o.tongue (0..1), o.glow (0..1), o.open (otwarcie paszczy 0..1)
function kHorn(c, sx, t) {
  c.save(); c.scale(sx, 1);
  const g = c.createLinearGradient(60, -80, 230, -360); g.addColorStop(0, '#2A1A12'); g.addColorStop(.6, '#4A3424'); g.addColorStop(1, '#C8B89A'); c.fillStyle = g;
  c.beginPath(); c.moveTo(40, -90); c.bezierCurveTo(120, -150, 250, -170, 240, -300); c.bezierCurveTo(236, -340, 210, -370, 180, -380);
  c.bezierCurveTo(206, -350, 214, -320, 200, -292); c.bezierCurveTo(180, -220, 110, -170, 80, -60); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(10,6,4,.55)'; c.lineWidth = 3; for (let k = 0; k < 9; k++) { const u = k / 9; const x1 = 60 + u * 170, y1 = -90 - u * 200 - Math.sin(u * 3) * 20; c.beginPath(); c.moveTo(x1 - 14, y1 + 8); c.quadraticCurveTo(x1 + 6, y1 - 4, x1 + 22 - u * 10, y1 - 22); c.stroke(); }
  c.restore(); }
function krampusHead(c, t, o = {}) { const op = o.open ?? .6, tg = o.tongue ?? 1, gl = o.glow ?? 1;
  // rogi
  for (const sx of [-1, 1]) kHorn(c, sx, t);
  // grzywa z tyłu
  c.fillStyle = '#140C08'; c.beginPath(); for (let k = 0; k <= 40; k++) { const a = Math.PI * .95 + k / 40 * Math.PI * 1.1, r = (k % 2 ? 150 : 195) + hash(k + 70) * 25; const x = Math.cos(a) * r * 1.05, y = Math.sin(a) * r + 10; k ? c.lineTo(x, y) : c.moveTo(x, y); }
  c.lineTo(170, 160); for (let k = 0; k <= 12; k++) c.lineTo(160 - k * 27, 230 + (k % 2 ? -30 : 20) + hash(k + 5) * 20); c.closePath(); c.fill();
  // uszy
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 112, -20); c.rotate(sx * (.5 + Math.sin(t * 1.3) * .05)); c.fillStyle = '#3A1810'; c.beginPath(); c.ellipse(sx * 40, 0, 56, 20, 0, 0, 7); c.fill(); c.fillStyle = '#7A3A2A'; c.beginPath(); c.ellipse(sx * 44, 2, 38, 9, 0, 0, 7); c.fill(); c.restore(); }
  // twarz (wydłużona, skóra jak rzeźbiona maska)
  const fg = c.createRadialGradient(-12, -10, 10, 0, 20, 150); fg.addColorStop(0, '#8A3424'); fg.addColorStop(.6, '#5A1E14'); fg.addColorStop(1, '#2A0C08'); c.fillStyle = fg;
  c.beginPath(); c.moveTo(-100, -70); c.quadraticCurveTo(-110, 60, -60, 140); c.quadraticCurveTo(0, 190, 60, 140); c.quadraticCurveTo(110, 60, 100, -70); c.quadraticCurveTo(0, -130, -100, -70); c.fill();
  // zmarszczki
  c.strokeStyle = 'rgba(20,4,2,.55)'; c.lineWidth = 3; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-50, -86 + k * 10); c.quadraticCurveTo(0, -100 + k * 10, 50, -86 + k * 10); c.stroke(); }
  for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 22, 30); c.quadraticCurveTo(sx * 60, 50, sx * 72, 100); c.stroke(); c.beginPath(); c.moveTo(sx * 80, -6); c.quadraticCurveTo(sx * 92, 20, sx * 86, 50); c.stroke(); }
  // krzaczaste brwi, ostro w dół
  c.fillStyle = '#120806'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 12, -36); c.lineTo(sx * 92, -70); c.lineTo(sx * 98, -50); c.lineTo(sx * 70, -48); c.lineTo(sx * 20, -24); c.closePath(); c.fill(); }
  // oczy: głęboko osadzone, bursztynowe, pozioma źrenica (koza)
  for (const sx of [-1, 1]) { const ex = sx * 46, ey = -14;
    ell(c, ex, ey, 34, 22, '#0A0302');
    const eg = c.createRadialGradient(ex, ey, 2, ex, ey, 22); eg.addColorStop(0, '#FFE680'); eg.addColorStop(.6, '#FFA51E'); eg.addColorStop(1, '#B04A08'); c.fillStyle = eg; c.beginPath(); c.ellipse(ex, ey, 22, 14, 0, 0, 7); c.fill();
    fillRR(c, ex - 13 + (o.look || 0) * 6, ey - 3, 26, 6, 3, '#050101');
    c.save(); c.globalCompositeOperation = 'lighter'; const hg = c.createRadialGradient(ex, ey, 2, ex, ey, 60); hg.addColorStop(0, `rgba(255,170,40,${.45 * gl})`); hg.addColorStop(1, 'rgba(255,120,20,0)'); c.fillStyle = hg; c.fillRect(ex - 60, ey - 60, 120, 120); c.restore();
    circ(c, ex - 8, ey - 5, 3, 'rgba(255,255,255,.8)'); }
  // pysk z nozdrzami
  const ng = c.createLinearGradient(0, 10, 0, 80); ng.addColorStop(0, '#6A2418'); ng.addColorStop(1, '#3A100A'); c.fillStyle = ng; c.beginPath(); c.moveTo(-18, 0); c.quadraticCurveTo(-46, 60, -34, 76); c.quadraticCurveTo(0, 88, 34, 76); c.quadraticCurveTo(46, 60, 18, 0); c.fill();
  for (const sx of [-1, 1]) { c.fillStyle = '#0A0202'; c.beginPath(); c.ellipse(sx * 16, 66, 9, 6, sx * .5, 0, 7); c.fill(); }
  // broda z kudłów
  c.fillStyle = '#140C08'; c.beginPath(); c.moveTo(-70, 150); for (let k = 0; k <= 10; k++) c.lineTo(-70 + k * 14, 170 + (k % 2 ? 70 : 30) + hash(k + 33) * 26); c.lineTo(70, 150); c.quadraticCurveTo(0, 175, -70, 150); c.fill();
  // paszcza: szeroka, z kłami
  c.save(); c.translate(0, 112); const mw = 70, mh = 14 + op * 40;
  c.fillStyle = '#6A0E12'; c.beginPath(); c.moveTo(-mw - 6, -10); c.quadraticCurveTo(0, mh * 1.7 + 8, mw + 6, -10); c.quadraticCurveTo(0, 0, -mw - 6, -10); c.fill(); c.fillStyle = '#1A0303'; c.beginPath(); c.moveTo(-mw, -6); c.quadraticCurveTo(0, mh * 1.6, mw, -6); c.quadraticCurveTo(0, 6, -mw, -6); c.fill();
  c.fillStyle = '#EDE2C8'; for (let k = -4; k <= 4; k++) { const x = k * 15, top = -4 + Math.abs(k) * -1; const len = (Math.abs(k) === 3 ? 30 : 14) + op * 4; c.beginPath(); c.moveTo(x - 6, top); c.lineTo(x, top + len); c.lineTo(x + 6, top); c.fill(); }
  for (let k = -3; k <= 3; k++) { const x = k * 17, bot = mh * .78 * (1 - Math.pow(k / 4.4, 2)); const len = Math.abs(k) === 2 ? 26 : 12; c.beginPath(); c.moveTo(x - 6, bot); c.lineTo(x, bot - len); c.lineTo(x + 6, bot); c.fill(); }
  // jęzor
  if (tg > 0) { const sw = Math.sin(t * 2.2) * 14; const tg2 = c.createLinearGradient(0, 0, 0, 220); tg2.addColorStop(0, '#B8202C'); tg2.addColorStop(1, '#E04050'); c.fillStyle = tg2;
    c.beginPath(); c.moveTo(-20, mh * .5); c.bezierCurveTo(-30, 80 * tg, -10 + sw, 160 * tg, 6 + sw, 230 * tg); c.bezierCurveTo(20 + sw, 200 * tg, 30, 90 * tg, 22, mh * .5); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(90,0,10,.6)'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, mh * .6); c.quadraticCurveTo(-4 + sw * .5, 120 * tg, 6 + sw, 210 * tg); c.stroke(); }
  c.restore();
  // grzywa z przodu (kosmyki na czole i po bokach)
  c.fillStyle = '#1C120C'; c.beginPath(); c.moveTo(-104, -60); c.quadraticCurveTo(-60, -140, 0, -132); c.quadraticCurveTo(60, -140, 104, -60);
  for (const [px, py] of [[90, -76], [76, -54], [62, -92], [40, -70], [26, -100], [6, -78], [-10, -102], [-30, -74], [-46, -96], [-62, -62], [-80, -86], [-92, -56]]) c.lineTo(px, py); c.closePath(); c.fill();
  for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 98, -60); c.quadraticCurveTo(sx * 126, 40, sx * 98, 150); c.lineTo(sx * 92, 90); c.lineTo(sx * 84, 120); c.quadraticCurveTo(sx * 96, 30, sx * 88, -40); c.fill(); }
}
// łańcuch: od (x1,y1) do (x2,y2), zwis sag
function kChain(c, x1, y1, x2, y2, sag, t) { const n = Math.max(6, Math.floor(Math.hypot(x2 - x1, y2 - y1) / 22)); c.lineWidth = 5; c.strokeStyle = '#8A8E96';
  for (let i = 0; i < n; i++) { const u = i / (n - 1), x = x1 + (x2 - x1) * u, y = y1 + (y2 - y1) * u + Math.sin(u * Math.PI) * sag + Math.sin(t * 3 + i) * 1.5; c.beginPath(); c.ellipse(x, y, 13, 7, (i % 2 ? .2 : 1.4) + Math.atan2(y2 - y1, x2 - x1), 0, 7); c.stroke(); } }
// dzwonek
function kBell(c, x, y, s, t, ph = 0) { c.save(); c.translate(x, y); c.rotate(Math.sin(t * 9 + ph) * .3); c.scale(s, s);
  const g = c.createLinearGradient(-20, 0, 20, 0); g.addColorStop(0, '#6A4A10'); g.addColorStop(.4, '#E8C050'); g.addColorStop(1, '#7A5410'); c.fillStyle = g;
  c.beginPath(); c.moveTo(-8, 0); c.quadraticCurveTo(-12, 18, -24, 36); c.lineTo(24, 36); c.quadraticCurveTo(12, 18, 8, 0); c.closePath(); c.fill(); circ(c, 0, 38, 6, '#3A2A08'); c.strokeStyle = '#8A8E96'; c.lineWidth = 3; c.beginPath(); c.arc(0, -4, 6, 0, 7); c.stroke(); c.restore(); }
// rózga: wiązka brzozowych witek
function kRod(c, x, y, s, rot) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.lineCap = 'round';
  for (let k = 0; k < 9; k++) { c.strokeStyle = k % 3 ? '#4A2E1A' : '#6A4428'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-20 + k * 5, -160, -60 + k * 15, -300 - hash(k) * 40); c.stroke(); }
  fillRR(c, -14, -20, 28, 60, 6, '#C8302C'); c.fillStyle = '#E8E0D0'; c.fillRect(-14, -4, 28, 6); c.restore(); }
// worek: o.move (ruch w środku)
function kSack(c, x, y, s, t, move = 1) { c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(t * 5) * 10 * move, b2 = Math.sin(t * 3.4 + 1) * 8 * move;
  const g = c.createRadialGradient(-30, -60, 20, 0, -20, 220); g.addColorStop(0, '#8A7458'); g.addColorStop(1, '#3A2E20'); c.fillStyle = g;
  c.beginPath(); c.moveTo(-40, -200); c.quadraticCurveTo(-170 - b, -150, -160, 0); c.quadraticCurveTo(-150 + b2, 120, 0, 130); c.quadraticCurveTo(160, 120, 160 + b, 0); c.quadraticCurveTo(170, -150, 40, -200); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(20,14,8,.5)'; c.lineWidth = 3; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-100 + k * 50, -120); c.quadraticCurveTo(-90 + k * 50 + b * .5, 0, -110 + k * 55, 110); c.stroke(); }
  if (move) { c.fillStyle = 'rgba(20,14,8,.35)'; c.beginPath(); c.ellipse(-50 + b * 2, -40 + b2, 40, 26, .4, 0, 7); c.fill(); } // coś się wypycha
  fillRR(c, -50, -224, 100, 34, 10, '#2A2016'); c.strokeStyle = '#6A5A40'; c.lineWidth = 6; c.beginPath(); c.moveTo(-46, -208); c.lineTo(46, -208); c.stroke(); c.restore(); }
// cała postać: zgarbiona, kudłata, kozie nogi z kopytami, łańcuch z dzwonkami, rózga, worek; y = ziemia
// o.a, o.sack (1 = worek na plecach), o.rod, o.reach (prawa ręka do przodu 0..1), o.walk (faza kroku), o.head {…}
function krampus(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 200, 24, 'rgba(0,0,0,.5)');
  const wk = o.walk != null ? Math.sin(o.walk) : 0, breath = Math.sin(t * 1.6) * 6;
  if (o.sack) kSack(c, 150, -1080, 1.15, t, o.sackMove ?? 1);
  // kozie nogi (zgięte do tyłu) z kopytami
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 70, -640); c.rotate(sx * .05 + wk * sx * .12);
    c.fillStyle = '#2A1A10'; c.beginPath(); c.moveTo(-60, 0); c.quadraticCurveTo(-80, 200, -10, 330); c.quadraticCurveTo(-50, 480, -30, 590); c.lineTo(30, 590); c.quadraticCurveTo(20, 470, 60, 330); c.quadraticCurveTo(80, 160, 60, 0); c.closePath(); c.fill();
    for (let k = 0; k < 10; k++) { c.strokeStyle = '#2A1A10'; c.lineWidth = 4; c.beginPath(); const yy = 40 + k * 50; c.moveTo(-40, yy); c.lineTo(-56 - hash(k + sx) * 14, yy + 30); c.stroke(); }
    fillRR(c, -44, 580, 88, 50, 10, '#0A0604'); c.fillStyle = '#2A2420'; c.fillRect(-3, 584, 6, 46); c.restore(); }
  // tułów: kudłate futro, zgarbiony
  c.save(); c.translate(0, -640 + breath * .3);
  const bg = c.createLinearGradient(-260, -800, 260, 0); bg.addColorStop(0, '#4A3020'); bg.addColorStop(1, '#1C120A'); c.fillStyle = bg;
  c.beginPath(); c.moveTo(-200, -760); c.quadraticCurveTo(-290, -380, -170, 0); c.lineTo(170, 0); c.quadraticCurveTo(290, -380, 200, -760); c.quadraticCurveTo(0, -880, -200, -760); c.fill(); c.strokeStyle = 'rgba(150,175,230,.35)'; c.lineWidth = 10; c.beginPath(); c.moveTo(200, -760); c.quadraticCurveTo(290, -380, 170, 0); c.stroke();
  c.fillStyle = '#120A06'; c.beginPath(); c.moveTo(-180, -40); for (let k = 0; k <= 16; k++) c.lineTo(-180 + k * 22.5, (k % 2 ? 60 : 10) + hash(k + 11) * 30); c.lineTo(180, -40); c.fill();
  for (let k = 0; k < 46; k++) { const fx = -210 + hash(k + 400) * 420, fy = -760 + hash(k + 401) * 720; c.strokeStyle = k % 3 ? 'rgba(60,40,24,.6)' : 'rgba(8,4,2,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(fx, fy); c.quadraticCurveTo(fx + 8, fy + 20, fx - 4 + hash(k) * 10, fy + 44); c.stroke(); }
  // łańcuch przez pierś z dzwonkami
  kChain(c, -200, -700, 190, -260, 40, t); kChain(c, -170, -120, 180, -150, 30, t);
  for (let k = 0; k < 5; k++) kBell(c, -150 + k * 78, -120 + Math.sin(k) * 10 + 16, 1, t, k);
  c.restore();
  // ręce: długie, chude, szpony
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 205, -1360 + breath * .3); const rch = sx > 0 ? (o.reach || 0) : 0; c.rotate(-sx * .12 - rch * sx * 1.1 + Math.sin(t * .9 + sx) * .03);
    fillRR(c, -40, 0, 80, 560, 36, '#2E1E12'); c.fillStyle = 'rgba(150,175,230,.25)'; c.fillRect(30, 20, 8, 520); for (let k = 0; k < 7; k++) { c.strokeStyle = '#2A1A10'; c.lineWidth = 4; c.beginPath(); c.moveTo(-36, 60 + k * 70); c.lineTo(-56, 90 + k * 70); c.stroke(); }
    c.translate(0, 560); fillRR(c, -34, 0, 68, 70, 24, '#4A1C12');
    for (let f = 0; f < 4; f++) { const fx = -26 + f * 17; fillRR(c, fx - 6, 50, 12, 70 + (f === 1 || f === 2 ? 18 : 0), 6, '#4A1C12'); c.fillStyle = '#E8DCC0'; c.beginPath(); c.moveTo(fx - 5, 116 + (f === 1 || f === 2 ? 18 : 0)); c.lineTo(fx, 150 + (f === 1 || f === 2 ? 18 : 0)); c.lineTo(fx + 5, 116 + (f === 1 || f === 2 ? 18 : 0)); c.fill(); }
    if (sx < 0 && o.rod !== false) kRod(c, 0, 60, 1.1, -.3);
    if (sx > 0 && o.chainHand) { kChain(c, 0, 80, -40, 340, 20, t); kBell(c, -40, 340, 1.3, t, 3); }
    c.restore(); }
  // kudłate barki (łączą ręce z tułowiem)
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 190, -1350 + breath * .3); c.fillStyle = '#24160C'; c.beginPath(); for (let k = 0; k <= 22; k++) { const a = k / 22 * 6.283, r = (k % 2 ? 70 : 100) + hash(k + sx * 7 + 50) * 18; const x = Math.cos(a) * r * 1.1, y = Math.sin(a) * r * .9; k ? c.lineTo(x, y) : c.moveTo(x, y); } c.closePath(); c.fill(); c.strokeStyle = 'rgba(150,175,230,.25)'; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 92, -1.4, sx > 0 ? .2 : -1.0); c.stroke(); c.restore(); }
  // głowa
  c.save(); c.translate(0, -1540 + breath * .5); c.rotate((o.lean ?? .06) + Math.sin(t * .5) * .03); c.scale(1.25, 1.25); krampusHead(c, t, o.head || {}); c.restore();
  c.restore(); }

// ===================== KRAMPUS: scenerie =====================
function logWall(c, x, y, w, h, o = {}) { const lh = o.lh || 64, base = o.col || '#6A4426';
  for (let yy = y, i = 0; yy < y + h; yy += lh, i++) { const g = c.createLinearGradient(0, yy, 0, yy + lh); g.addColorStop(0, shade(base, .14)); g.addColorStop(.5, base); g.addColorStop(1, shade(base, -.38)); c.fillStyle = g; c.fillRect(x, yy, w, lh);
    c.strokeStyle = 'rgba(30,16,8,.35)'; c.lineWidth = 2; for (let k = 0; k < 5; k++) { const sx = x + hash(i * 7 + k) * w; c.beginPath(); c.moveTo(sx, yy + lh * (.3 + hash(i + k) * .3)); c.lineTo(sx + 50 + hash(i * 3 + k) * 90, yy + lh * (.35 + hash(i + k) * .3)); c.stroke(); }
    for (let k = 0; k < 2; k++) { const kx = x + hash(i * 13 + k + 5) * w; ell(c, kx, yy + lh * .5, 9, 6, 'rgba(40,20,10,.45)'); }
    c.fillStyle = 'rgba(225,215,190,.22)'; c.fillRect(x, yy + lh - 5, w, 4); } }
function planks(c, x, y, w, h, col = '#5A3A22') { c.fillStyle = col; c.fillRect(x, y, w, h); for (let k = 0; k * 46 < h; k++) { c.fillStyle = k % 2 ? 'rgba(0,0,0,.12)' : 'rgba(255,255,255,.03)'; c.fillRect(x, y + k * 46, w, 44); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(x, y + k * 46 + 44, w, 2); for (let q = 0; q < 3; q++) { c.fillRect(x + hash(k * 5 + q) * w, y + k * 46, 2, 44); } } }
function folkRug(c, x, y, w, h) { const cols = ['#B8302C', '#2E6A4A', '#E8C050', '#2E4A8A', '#E8E0D0']; for (let k = 0; k < 14; k++) { c.fillStyle = cols[k % 5]; c.fillRect(x, y + k * h / 14, w, h / 14 + 1); } c.fillStyle = 'rgba(0,0,0,.15)'; for (let k = 0; k < w; k += 18) c.fillRect(x + k, y, 2, h); c.strokeStyle = '#E8E0D0'; c.lineWidth = 3; for (let k = 0; k < w; k += 14) { c.beginPath(); c.moveTo(x + k, y + h); c.lineTo(x + k, y + h + 18); c.stroke(); c.beginPath(); c.moveTo(x + k, y); c.lineTo(x + k, y - 18); c.stroke(); } }
function cuckoo(c, x, y, time = '2:47', lt = 0) { c.save(); c.translate(x, y); c.fillStyle = '#3A2214'; c.beginPath(); c.moveTo(-90, -120); c.lineTo(0, -190); c.lineTo(90, -120); c.lineTo(80, 110); c.lineTo(-80, 110); c.closePath(); c.fill();
  for (const sx of [-1, 1]) { c.fillStyle = '#2A180C'; c.beginPath(); c.moveTo(0, -196); c.lineTo(sx * 110, -116); c.lineTo(sx * 96, -104); c.lineTo(0, -176); c.fill(); }
  fillRR(c, -26, -150, 52, 40, 6, '#1A0E08'); circ(c, 0, 0, 62, '#E8DCC0'); c.strokeStyle = '#3A2214'; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, 62, 0, 7); c.stroke();
  for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; c.fillStyle = '#3A2214'; c.fillRect(Math.cos(a) * 50 - 2, Math.sin(a) * 50 - 2, 4, 4); }
  const [hh, mm] = time.split(':').map(Number); c.strokeStyle = '#1A0E08'; c.lineCap = 'round'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); const ha = ((hh % 12) + mm / 60) / 12 * 6.283 - 1.5708; c.lineTo(Math.cos(ha) * 30, Math.sin(ha) * 30); c.stroke(); c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); const ma = mm / 60 * 6.283 - 1.5708; c.lineTo(Math.cos(ma) * 46, Math.sin(ma) * 46); c.stroke();
  for (const sx of [-1, 1]) { c.strokeStyle = '#8A6A2A'; c.lineWidth = 3; c.beginPath(); c.moveTo(sx * 24, 110); c.lineTo(sx * 24, 260 + (sx > 0 ? 40 : 0)); c.stroke(); c.fillStyle = '#C8A040'; c.beginPath(); c.ellipse(sx * 24, 290 + (sx > 0 ? 40 : 0), 12, 30, 0, 0, 7); c.fill(); }
  c.strokeStyle = '#8A6A2A'; c.beginPath(); c.moveTo(0, 110); c.lineTo(Math.sin(lt * 3) * 30, 220); c.stroke(); circ(c, Math.sin(lt * 3) * 30, 228, 16, '#C8A040'); c.restore(); }
function holyPic(c, x, y, lt) { fillRR(c, x - 70, y - 90, 140, 180, 6, '#B8902A'); fillRR(c, x - 58, y - 78, 116, 156, 4, '#2A3A6A'); circ(c, x, y - 24, 30, '#E8C080'); c.strokeStyle = 'rgba(255,220,120,.8)'; c.lineWidth = 3; c.beginPath(); c.arc(x, y - 30, 42, 0, 7); c.stroke(); fillRR(c, x - 34, y + 4, 68, 70, 20, '#6A2A3A');
  fillRR(c, x - 12, y + 110, 24, 34, 6, '#A0202A'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y + 120, 2, x, y + 120, 80); g.addColorStop(0, `rgba(255,80,60,${.5 + Math.sin(lt * 9) * .1})`); g.addColorStop(1, 'rgba(255,60,40,0)'); c.fillStyle = g; c.fillRect(x - 80, y + 40, 160, 160); c.restore(); }
function tileStove(c, x, y, w, h, lt, fire = 1) { c.fillStyle = '#20382A'; c.fillRect(x - 10, y - 10, w + 20, h + 10);
  const tw = w / 5, th = 70; for (let r = 0; r * th < h; r++) for (let q = 0; q < 5; q++) { const tx = x + q * tw, ty = y + r * th; const g = c.createLinearGradient(tx, ty, tx + tw, ty + th); g.addColorStop(0, '#5E9A72'); g.addColorStop(1, '#2E5A40'); c.fillStyle = g; fillRR(c, tx + 3, ty + 3, tw - 6, th - 6, 6, g); c.strokeStyle = 'rgba(230,240,220,.35)'; c.lineWidth = 2; c.beginPath(); c.arc(tx + tw / 2, ty + th / 2, 14, 0, 7); c.stroke(); }
  fillRR(c, x - 24, y - 40, w + 48, 40, 6, '#2A4A36'); fillRR(c, x - 10, y + h - 40, w + 20, 40, 4, '#1A2A20');
  const dx = x + w / 2 - 60, dy = y + h - 210; fillRR(c, dx, dy, 120, 110, 8, '#1A1A1E'); if (fire) { const f = .7 + Math.sin(lt * 11) * .15 + Math.sin(lt * 23) * .08; const g = c.createRadialGradient(dx + 60, dy + 70, 4, dx + 60, dy + 60, 60); g.addColorStop(0, `rgba(255,220,120,${f})`); g.addColorStop(1, 'rgba(200,60,10,.4)'); c.fillStyle = g; fillRR(c, dx + 14, dy + 20, 92, 76, 6, g);
    for (let k = 0; k < 4; k++) { c.fillStyle = '#1A1A1E'; c.fillRect(dx + 14 + k * 26, dy + 20, 6, 76); }
    c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(dx + 60, dy + 80, 10, dx + 60, dy + 80, 420); lg.addColorStop(0, `rgba(255,150,60,${.35 * f * fire})`); lg.addColorStop(1, 'rgba(255,120,40,0)'); c.fillStyle = lg; c.fillRect(dx - 420, dy - 340, 840, 840); c.restore(); } }
function hangLamp(c, x, y, lt, on = 1) { c.strokeStyle = '#1A1A1A'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, y); c.stroke(); c.fillStyle = '#E8DCC0'; c.beginPath(); c.moveTo(x - 90, y + 70); c.quadraticCurveTo(x, y - 30, x + 90, y + 70); c.closePath(); c.fill(); c.fillStyle = '#B8302C'; c.fillRect(x - 90, y + 62, 180, 10);
  if (on) { circ(c, x, y + 76, 16, '#FFF2C0'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y + 120, 10, x, y + 400, 620); g.addColorStop(0, `rgba(255,210,140,${.32 * on})`); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(x - 700, y, 1400, 1500); c.restore(); } }
function snowWin(c, x, y, w, h, lt, o = {}) { // okno góralskie: rama, 4 szyby, widok, szron, śnieg na parapecie, firanka
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip();
  if (o.view) o.view(c, lt); else { const g = c.createLinearGradient(0, y, 0, y + h); if (o.day) { g.addColorStop(0, '#B8CCE4'); g.addColorStop(1, '#E8EEF6'); } else { g.addColorStop(0, '#060A18'); g.addColorStop(1, '#1A2440'); } c.fillStyle = g; c.fillRect(x, y, w, h);
    for (let k = 0; k < 6; k++) { const sx = x + 20 + k * w / 5.5, sh = 80 + hash(k + 20) * 90; c.fillStyle = o.day ? '#4A6A5A' : '#0A1210'; c.beginPath(); c.moveTo(sx, y + h - 40 - sh); c.lineTo(sx - 36, y + h - 40); c.lineTo(sx + 36, y + h - 40); c.fill(); }
    c.fillStyle = o.day ? '#F2F6FA' : '#8A96B0'; c.fillRect(x, y + h - 44, w, 44); snowfallBox(c, lt, x, y, w, h, 18); }
  // szron w rogach
  for (const [cx, cy] of [[x, y], [x + w, y], [x, y + h], [x + w, y + h]]) { const g = c.createRadialGradient(cx, cy, 4, cx, cy, w * .35); g.addColorStop(0, 'rgba(230,240,255,.55)'); g.addColorStop(1, 'rgba(230,240,255,0)'); c.fillStyle = g; c.fillRect(cx - w * .4, cy - w * .4, w * .8, w * .8); }
  if (o.fog) { c.fillStyle = `rgba(220,230,240,${o.fog})`; c.fillRect(x, y, w, h); }
  c.restore();
  const fc = o.frame || '#E8E4DA'; c.fillStyle = fc; c.fillRect(x - 18, y - 18, w + 36, 18); c.fillRect(x - 18, y + h, w + 36, 22); c.fillRect(x - 18, y, 18, h); c.fillRect(x + w, y, 18, h); c.fillRect(x + w / 2 - 7, y, 14, h); c.fillRect(x, y + h * .42, w, 12);
  c.fillStyle = '#F4F6FA'; c.beginPath(); c.moveTo(x - 24, y + h + 4); c.quadraticCurveTo(x + w / 2, y + h - 18, x + w + 24, y + h + 4); c.fill();
  if (o.curtain !== false) for (const sx of [0, 1]) { c.fillStyle = 'rgba(240,236,226,.85)'; c.beginPath(); const cx0 = sx ? x + w + 18 : x - 18; c.moveTo(cx0, y - 30); c.quadraticCurveTo(cx0 + (sx ? -60 : 60), y + h * .4, cx0 + (sx ? -26 : 26), y + h + 20); c.lineTo(cx0 + (sx ? 30 : -30), y + h + 20); c.lineTo(cx0 + (sx ? 30 : -30), y - 30); c.fill(); c.strokeStyle = 'rgba(180,170,150,.5)'; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(cx0 + (sx ? 20 - k * 10 : -20 + k * 10), y - 20); c.lineTo(cx0 + (sx ? 10 - k * 6 : -10 + k * 6), y + h); c.stroke(); } }
}
function snowfallBox(c, lt, x, y, w, h, n = 20) { for (let k = 0; k < n; k++) { const px = x + ((hash(k + 300) * w + Math.sin(lt + k) * 10) % w + w) % w, py = y + (hash(k + 400) * h + lt * (40 + hash(k) * 50)) % h; circ(c, px, py, 2 + hash(k + 7) * 2, 'rgba(240,245,255,.85)'); } }
// izba: o.day, o.time, o.babcia {x, expr, look, talk, walk}, o.pan (racuchy), o.dark
function izba(c, lt, o = {}) { const day = o.day;
  logWall(c, 0, 0, W, 1380, { col: day ? '#8A5E36' : '#5A3A22' }); planks(c, 0, 1380, W, 540, day ? '#7A5232' : '#4A3020');
  folkRug(c, 180, 1560, 720, 200);
  snowWin(c, 590, 380, 300, 360, lt, { day });
  holyPic(c, 470, 230, lt);
  cuckoo(c, 990, 330, o.time || (day ? '8:10' : '9:05'), lt);
  // półka z malowanymi talerzami
  fillRR(c, 560, 860, 380, 16, 3, '#3A2214'); for (let k = 0; k < 4; k++) { circ(c, 610 + k * 92, 820, 40, '#F0E8D8'); c.strokeStyle = ['#2E4A8A', '#B8302C', '#2E6A4A', '#B8302C'][k]; c.lineWidth = 5; c.beginPath(); c.arc(610 + k * 92, 820, 30, 0, 7); c.stroke(); circ(c, 610 + k * 92, 820, 9, ['#E8C050', '#2E4A8A', '#B8302C', '#E8C050'][k]); }
  tileStove(c, 40, 560, 320, 820, lt, 1);
  if (o.pan) { fillRR(c, 120, 520, 170, 26, 10, '#1A1A1E'); for (let k = 0; k < 4; k++) ell(c, 150 + k * 38, 516, 18, 8, '#D8A050'); for (let k = 0; k < 3; k++) { const p = (lt * .5 + k / 3) % 1; c.fillStyle = `rgba(240,240,240,${.3 * (1 - p)})`; c.beginPath(); c.arc(200 + Math.sin(p * 6 + k) * 20, 500 - p * 160, 14 + p * 30, 0, 7); c.fill(); } }
  // stół z obrusem, dzbanek, świeca
  fillRR(c, 640, 1170, 420, 30, 6, '#5A3A22'); c.fillStyle = '#F2EEE4'; c.beginPath(); c.moveTo(630, 1166); c.lineTo(1070, 1166); c.lineTo(1080, 1290); c.lineTo(620, 1290); c.fill(); c.fillStyle = '#B8302C'; c.fillRect(620, 1276, 460, 10);
  fillRR(c, 680, 1290, 22, 140, 4, '#4A2E1A'); fillRR(c, 1000, 1290, 22, 140, 4, '#4A2E1A');
  fillRR(c, 900, 1060, 80, 110, 30, '#E8E0D0'); c.fillStyle = '#2E4A8A'; c.fillRect(900, 1100, 80, 12); fillRR(c, 966, 1080, 28, 50, 14, '#E8E0D0');
  fillRR(c, 760, 1110, 20, 56, 4, '#F2EEE4'); circ(c, 770, 1100, 7 + Math.sin(lt * 14) * 1.5, '#FFD27A');
  hangLamp(c, 540, 360, lt, day ? 0 : 1);
  if (o.babcia) { const b = o.babcia; toon(c, b.x || 300, b.y || 1640, b.s || .62, Object.assign({ kind: 'babcia', t: lt }, b)); }
  if (o.kuba) { const k = o.kuba; toon(c, k.x || 760, k.y || 1680, k.s || .55, Object.assign({ kind: 'kuba', home: true, t: lt }, k)); }
  if (!day) night(c, o.dark ?? .35, [{ x: 200, y: 1300, r: 520, a: .9 }, { x: 540, y: 600, r: 560, a: .8 }]);
  else { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(740, 560, 20, 740, 900, 900); g.addColorStop(0, 'rgba(255,240,210,.25)'); g.addColorStop(1, 'rgba(255,240,210,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
}
// chata w oddali
function chata(c, x, y, s, lt, lit = 1, seed = 0) { c.save(); c.translate(x, y); c.scale(s, s);
  for (let k = 0; k < 6; k++) { const g = c.createLinearGradient(0, -k * 40 - 40, 0, -k * 40); g.addColorStop(0, '#4A3020'); g.addColorStop(1, '#2A1A10'); c.fillStyle = g; c.fillRect(-160, -k * 40 - 40, 320, 38); }
  c.fillStyle = '#1A1A22'; c.beginPath(); c.moveTo(-200, -230); c.lineTo(0, -420); c.lineTo(200, -230); c.fill(); c.fillStyle = '#DDE4F0'; c.beginPath(); c.moveTo(-210, -226); c.lineTo(0, -430); c.lineTo(210, -226); c.lineTo(190, -246); c.lineTo(0, -404); c.lineTo(-190, -246); c.fill();
  fillRR(c, 60, -440, 40, 120, 3, '#3A2A22'); for (let k = 0; k < 4; k++) { const p = (lt * .25 + k / 4 + seed) % 1; c.fillStyle = `rgba(200,205,220,${.28 * (1 - p)})`; c.beginPath(); c.arc(80 + p * 60 + Math.sin(p * 5) * 14, -450 - p * 220, 16 + p * 40, 0, 7); c.fill(); }
  for (const wx of [-90, 50]) { fillRR(c, wx, -170, 60, 70, 3, lit ? '#FFC870' : '#1A1E2A'); c.fillStyle = '#2A1A10'; c.fillRect(wx + 27, -170, 6, 70); c.fillRect(wx, -138, 60, 6); }
  if (lit) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, -130, 10, 0, -130, 220); g.addColorStop(0, 'rgba(255,190,100,.3)'); g.addColorStop(1, 'rgba(255,190,100,0)'); c.fillStyle = g; c.fillRect(-240, -350, 480, 440); c.restore(); }
  c.fillStyle = '#E8EEF6'; c.beginPath(); c.ellipse(0, 4, 230, 26, 0, 0, 7); c.fill(); c.restore(); }
function spruce(c, x, y, h, col = '#0E1A16', snow = '#C8D4E4') { for (let k = 0; k < 4; k++) { const w = h * (.42 - k * .08), yy = y - k * h * .22; c.fillStyle = col; c.beginPath(); c.moveTo(x, yy - h * .36); c.lineTo(x - w, yy); c.lineTo(x + w, yy); c.fill(); c.fillStyle = snow; c.beginPath(); c.moveTo(x - w * .2, yy - h * .25); c.lineTo(x - w * .9, yy - 4); c.lineTo(x - w * .5, yy - 6); c.fill(); } c.fillStyle = '#1A120C'; c.fillRect(x - h * .03, y, h * .06, h * .08); }
function kapliczka(c, x, y, s, lt) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -40, -260, 80, 260, 4, '#8A8A90'); fillRR(c, -60, -330, 120, 90, 6, '#A8A8B0'); fillRR(c, -40, -320, 80, 70, 4, '#1A1A22'); circ(c, 0, -290, 14, '#4A5A8A');
  c.fillStyle = '#3A2A22'; c.beginPath(); c.moveTo(-80, -330); c.lineTo(0, -400); c.lineTo(80, -330); c.fill(); c.fillStyle = '#E8EEF6'; c.beginPath(); c.moveTo(-86, -328); c.lineTo(0, -406); c.lineTo(86, -328); c.lineTo(70, -340); c.lineTo(0, -390); c.lineTo(-70, -340); c.fill();
  c.fillStyle = '#2A2A2E'; c.fillRect(-4, -460, 8, 70); c.fillRect(-22, -440, 44, 8);
  fillRR(c, -12, -268, 24, 30, 4, '#B8202C'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, -260, 4, 0, -260, 140); g.addColorStop(0, `rgba(255,120,60,${.55 + Math.sin(lt * 10) * .1})`); g.addColorStop(1, 'rgba(255,100,40,0)'); c.fillStyle = g; c.fillRect(-140, -400, 280, 280); c.restore(); c.restore(); }
// wioska pod Tatrami nocą; o.fig {x,y,s}, o.day
function wioska(c, lt, o = {}) { const day = o.day;
  const sky = c.createLinearGradient(0, 0, 0, 1000); if (day) { sky.addColorStop(0, '#6E90C0'); sky.addColorStop(1, '#D8E4F2'); } else { sky.addColorStop(0, '#02040C'); sky.addColorStop(1, '#1A2442'); } c.fillStyle = sky; c.fillRect(0, 0, W, H);
  if (!day) { for (let k = 0; k < 90; k++) circ(c, hash(k + 1) * W, hash(k + 2) * 760, .8 + hash(k + 3) * 1.8, `rgba(255,255,255,${.3 + .5 * Math.abs(Math.sin(lt * 1.5 + k))})`); circ(c, 820, 330, 64, '#F2F0E4'); circ(c, 800, 316, 12, 'rgba(200,200,190,.6)'); circ(c, 840, 350, 8, 'rgba(200,200,190,.5)'); c.save(); c.globalCompositeOperation = 'lighter'; const mg = c.createRadialGradient(820, 330, 60, 820, 330, 320); mg.addColorStop(0, 'rgba(200,215,255,.3)'); mg.addColorStop(1, 'rgba(200,215,255,0)'); c.fillStyle = mg; c.fillRect(400, 0, 680, 700); c.restore(); }
  // Tatry
  const pk = [[0, 860], [90, 760], [170, 800], [290, 600], [380, 700], [470, 640], [560, 520], [660, 680], [760, 610], [880, 720], [980, 640], [1080, 760], [1080, 980], [0, 980]];
  c.fillStyle = day ? '#7A8CA8' : '#1C2438'; c.beginPath(); pk.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.fill();
  c.fillStyle = day ? '#F2F6FA' : '#AAB6CC'; for (let i = 1; i < 12; i++) { const [x, y] = pk[i]; if (y < 720) { c.beginPath(); c.moveTo(x, y); c.lineTo(x - 50, y + 70); c.lineTo(x - 18, y + 56); c.lineTo(x, y + 80); c.lineTo(x + 22, y + 58); c.lineTo(x + 50, y + 70); c.fill(); } }
  // las (dalszy)
  for (let k = 0; k < 26; k++) spruce(c, k * 44 + hash(k) * 20 - 10, 1020 + hash(k + 9) * 30, 150 + hash(k + 4) * 80, day ? '#2E4A3A' : '#08120E', day ? '#F2F6FA' : '#6A788E');
  // śnieg
  const sg = c.createLinearGradient(0, 1000, 0, H); sg.addColorStop(0, day ? '#E8EEF6' : '#56627E'); sg.addColorStop(1, day ? '#FFFFFF' : '#8A96B0'); c.fillStyle = sg; c.fillRect(0, 1030, W, H);
  if (o.fig) { const f = o.fig; krampus(c, f.x, f.y, f.s, lt, Object.assign({ sack: 1 }, f)); }
  chata(c, 150, 1240, .55, lt, 1, .1); chata(c, 900, 1210, .45, lt, !day && 1, .5); chata(c, 640, 1150, .3, lt, 0, .3);
  kapliczka(c, o.kx || 380, 1300, .55, lt);
  if (o.fig2) { const f = o.fig2; krampus(c, f.x, f.y, f.s, lt, Object.assign({ sack: 1 }, f)); }
  // płot
  for (let k = 0; k < 14; k++) { const fx = k * 82; fillRR(c, fx, 1350, 16, 120, 3, day ? '#5A3A22' : '#2A1A10'); c.fillStyle = '#E8EEF6'; c.fillRect(fx - 2, 1346, 20, 8); } c.fillStyle = day ? '#4A2E1A' : '#22160C'; c.fillRect(0, 1380, W, 12); c.fillRect(0, 1430, W, 12);
  // ścieżka i bliskie świerki
  c.fillStyle = day ? 'rgba(150,170,200,.4)' : 'rgba(40,50,70,.4)'; c.beginPath(); c.moveTo(440, 1300); c.quadraticCurveTo(520, 1600, 380, H); c.lineTo(620, H); c.quadraticCurveTo(620, 1600, 470, 1300); c.fill();
  spruce(c, 40, 1900, 700, day ? '#24402E' : '#050A08', day ? '#FFFFFF' : '#5A6880'); spruce(c, 1050, 1880, 620, day ? '#24402E' : '#050A08', day ? '#FFFFFF' : '#5A6880');
  if (!day) snowfall(c, lt, 70, .7);
}
// poddasze: skosy z krokwiami, okienko w szczycie, łóżko z pierzyną, buty na parapecie, skrzynia malowana
// o.kuba {expr, look, eyes, hide (0..1 pierzyna na twarz)}, o.win (cc,lt) widok w okienku, o.dust, o.shake, o.day, o.dark, o.shoe ('empty'|'rod'), o.bell (dzwonek na podłodze, 0..1 dzwoni), o.hand (0..1 ręka spod łóżka), o.bell2
const PWX = 400, PWY = 360, PWW = 280, PWH = 300;
function poddasze(c, lt, o = {}) { const day = o.day, sh = o.shake ? Math.sin(lt * 40) * o.shake * 6 : 0; c.save(); c.translate(sh, 0);
  // ściana szczytowa z desek
  c.fillStyle = day ? '#8A6440' : '#4A3220'; c.fillRect(-20, 0, W + 40, 1420); for (let x = -20; x < W + 20; x += 72) { c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(x, 0, 3, 1420); c.fillStyle = 'rgba(255,255,255,.04)'; c.fillRect(x + 6, 0, 20, 1420); for (let k = 0; k < 3; k++) ell(c, x + 36, hash(x + k) * 1300, 6, 9, 'rgba(30,16,8,.4)'); }
  // skosy dachu
  for (const sx of [0, 1]) { c.fillStyle = day ? '#6A4A2E' : '#2E1E12'; c.beginPath(); if (!sx) { c.moveTo(-20, 0); c.lineTo(540, 0); c.lineTo(-20, 760); } else { c.moveTo(W + 20, 0); c.lineTo(540, 0); c.lineTo(W + 20, 760); } c.fill();
    for (let k = 0; k < 6; k++) { const u = k / 6; c.strokeStyle = day ? '#4A321E' : '#1A1008'; c.lineWidth = 26; c.beginPath(); const x0 = sx ? W + 20 - u * 560 : -20 + u * 560; c.moveTo(x0, 0); c.lineTo(sx ? W + 20 : -20, 760 * (1 - u) + 40); c.stroke(); } }
  c.strokeStyle = day ? '#3A2414' : '#140C06'; c.lineWidth = 40; c.beginPath(); c.moveTo(-20, 770); c.lineTo(540, -10); c.lineTo(W + 20, 770); c.stroke(); fillRR(c, 0, 300, W, 30, 0, day ? '#4A321E' : '#1A1008'); // jętka
  // okienko
  snowWin(c, PWX, PWY, PWW, PWH, lt, { day, view: o.win ? (cc, l) => o.win(cc, l) : null, curtain: false, frame: day ? '#E8E4DA' : '#B8B4AA', fog: o.fog });
  if (!day) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(150,175,230,.10)'; c.beginPath(); c.moveTo(PWX, PWY + PWH); c.lineTo(PWX + PWW, PWY + PWH); c.lineTo(PWX + PWW + 260, 1700); c.lineTo(PWX - 200, 1700); c.fill(); c.restore(); }
  // buty na parapecie
  const bx = PWX + 70, by = PWY + PWH + 4; for (const dx of [0, 90]) { c.fillStyle = '#3A2A20'; c.beginPath(); c.moveTo(bx + dx, by); c.lineTo(bx + dx, by - 70); c.lineTo(bx + dx + 40, by - 70); c.lineTo(bx + dx + 44, by - 26); c.quadraticCurveTo(bx + dx + 80, by - 22, bx + dx + 78, by); c.fill(); c.fillStyle = '#E8E0D0'; c.fillRect(bx + dx - 2, by - 74, 46, 10); }
  if (o.shoe === 'rod') { kRod(c, bx + 20, by - 50, .32, -.2); kBell(c, bx + 112, by - 70, .9, lt, 1); }
  // podłoga
  planks(c, -20, 1420, W + 40, 520, day ? '#7A5232' : '#3A2616');
  // skrzynia malowana
  fillRR(c, 40, 1250, 300, 200, 10, '#2E4A6A'); fillRR(c, 30, 1230, 320, 40, 10, '#24405E'); for (const fx of [110, 270]) { circ(c, fx, 1360, 34, '#B8302C'); for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283; circ(c, fx + Math.cos(a) * 40, 1360 + Math.sin(a) * 40, 12, '#E8C050'); } circ(c, fx, 1360, 12, '#F2EEE4'); }
  // łóżko
  fillRR(c, 600, 980, 40, 500, 8, '#5A3A22'); fillRR(c, 590, 960, 60, 40, 10, '#6A4428'); c.fillStyle = '#5A3A22'; c.beginPath(); c.moveTo(600, 1000); c.quadraticCurveTo(630, 930, 660, 1000); c.fill();
  fillRR(c, 620, 1300, 470, 110, 10, '#4A2E1A'); fillRR(c, 1030, 1150, 40, 330, 8, '#5A3A22');
  c.fillStyle = '#0A0604'; c.fillRect(640, 1410, 400, 70); // pod łóżkiem
  if (o.bell2) { c.save(); c.globalCompositeOperation = 'lighter'; circ(c, 900, 1446, 10 + Math.sin(lt * 20) * 3, `rgba(255,210,100,${.6 * o.bell2})`); c.restore(); }
  if (o.hand) { const ea = clamp(o.hand * 2); for (const ex of [860, 920]) { c.save(); c.globalCompositeOperation = 'lighter'; circ(c, ex, 1440, 12, `rgba(255,208,96,${ea})`); circ(c, ex, 1440, 34, `rgba(255,140,30,${.45 * ea})`); c.restore(); } }
  if (o.hand) { const hp = o.hand; c.save(); c.beginPath(); c.rect(0, 1400, W, 120); c.clip(); c.translate(1000 - hp * 420, 1452); c.rotate(-1.57); fillRR(c, -26, 0, 52, 520, 22, '#2E1E12'); c.translate(0, -10); fillRR(c, -30, -60, 60, 70, 20, '#4A1C12'); for (let f = 0; f < 4; f++) { const fx = -24 + f * 16; fillRR(c, fx - 5, -120, 10, 70, 5, '#4A1C12'); c.fillStyle = '#E8DCC0'; c.beginPath(); c.moveTo(fx - 5, -116); c.lineTo(fx, -150); c.lineTo(fx + 5, -116); c.fill(); } c.restore(); }
  fillRR(c, 650, 1150, 380, 80, 30, '#F2EEE4'); // poduszka
  if (o.kuba !== false) { const k = o.kuba || {}; c.save(); c.translate(780, 1150); c.scale(.36, .36); toonHead(c, Object.assign({ kind: 'kuba', expr: 'neutral', t: lt }, k), toonPal({ kind: 'kuba' })); c.restore(); }
  // pierzyna w czerwoną kratę
  const hide = o.kuba && o.kuba.hide || 0; c.save(); const py = 1250 - hide * 120; c.beginPath(); c.moveTo(640, py + 10); c.quadraticCurveTo(840, py - 40 + Math.sin(lt * 1.6) * 6, 1060, py); c.lineTo(1080, 1330); c.quadraticCurveTo(860, 1370, 630, 1330); c.closePath(); c.fillStyle = '#E8E0D4'; c.fill(); c.clip(); c.fillStyle = 'rgba(184,48,44,.55)'; for (let x = 620; x < 1100; x += 60) c.fillRect(x, 0, 22, 2000); for (let y = py - 60; y < 1400; y += 60) c.fillRect(600, y, 500, 22); c.restore();
  if (o.bell) { const r = o.bell; c.save(); kBell(c, 560, 1540, 1.4, lt * (1 + r * 3), 0); if (r > 0) { c.strokeStyle = `rgba(255,220,140,${.5 * r})`; c.lineWidth = 4; for (let k = 0; k < 3; k++) { const p = (lt * 1.5 + k / 3) % 1; c.globalAlpha = 1 - p; c.beginPath(); c.arc(560, 1570, 50 + p * 120, -2.6, -.5); c.stroke(); } } c.restore(); }
  // kurz z sufitu
  if (o.dust) for (let k = 0; k < 40; k++) { const px = 200 + hash(k + 80) * 700, py2 = (hash(k + 81) * 900 + lt * (120 + hash(k) * 160)) % 1100; circ(c, px, py2, 2 + hash(k + 2) * 2.5, `rgba(220,200,170,${.5 * o.dust})`); }
  c.restore();
  if (!day) night(c, o.dark ?? .5, [{ x: PWX + PWW / 2, y: PWY + PWH, r: 520, a: .7 }, { x: 800, y: 1200, r: 380, a: .5 }]);
}
// schody z poddasza do sieni (widok z boku); o.p pozycja Kuby 0 (góra) .. 1 (dół), o.up (bieg w górę), o.prints (ślady kopyt), o.day
function schody(c, lt, o = {}) { const day = o.day; logWall(c, 0, 0, W, H, { col: day ? '#7A5232' : '#4A3020' });
  c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(0, 0, 360, 260); fillRR(c, 0, 250, 380, 24, 0, '#2A1A10'); // otwór na poddasze
  const N = 11, x0 = 300, y0 = 420, dx = 64, dy = 108;
  for (let i = 0; i < N; i++) { const sx = x0 + i * dx, sy = y0 + i * dy; fillRR(c, sx, sy, dx + 220, 24, 3, day ? '#9A6A40' : '#5A3A22'); c.fillStyle = day ? '#7A5232' : '#3A2414'; c.fillRect(sx, sy + 24, dx + 220, dy - 24);
    if (o.prints && i % 2 === 0) { for (const off of [40, 120]) { ell(c, sx + off + 40, sy + 10, 18, 8, 'rgba(20,12,8,.95)'); ell(c, sx + off + 64, sy + 10, 18, 8, 'rgba(20,12,8,.95)'); c.fillStyle = 'rgba(240,245,255,.8)'; c.fillRect(sx + off + 30, sy + 2, 44, 3); } } }
  c.fillStyle = day ? '#5A3A22' : '#2A1A10'; c.beginPath(); c.moveTo(x0, y0 + 24); c.lineTo(x0 + N * dx, y0 + N * dy + 24); c.lineTo(x0 + N * dx, y0 + N * dy + 120); c.lineTo(x0 - 60, y0 + 140); c.fill();
  // poręcz
  c.strokeStyle = day ? '#4A2E1A' : '#22140A'; c.lineWidth = 18; c.beginPath(); c.moveTo(x0 + 40, y0 - 260); c.lineTo(x0 + 40 + N * dx, y0 - 260 + N * dy); c.stroke(); c.lineWidth = 10; for (let i = 0; i <= N; i += 2) { c.beginPath(); c.moveTo(x0 + 40 + i * dx, y0 - 260 + i * dy); c.lineTo(x0 + 40 + i * dx, y0 + i * dy); c.stroke(); }
  // sień w dole: lampa naftowa
  c.save(); c.translate(950, 1500); fillRR(c, -26, -60, 52, 80, 12, '#3A3A40'); circ(c, 0, -20, 14, day ? '#C8C0A0' : '#FFD27A'); c.restore();
  if (o.p != null) { const p = clamp(o.p), i = p * (N - 2); const kx = x0 + 120 + i * dx, ky = y0 + i * dy; toon(c, kx, ky, .5, { kind: 'kuba', home: true, t: lt, expr: o.expr || 'fear', look: o.up ? -1 : 1, walk: lt * (o.up ? 14 : 6) }); }
  if (!day) night(c, o.dark ?? .4, [{ x: 950, y: 1480, r: 520, a: .8 }, { x: 600, y: 900, r: 520, a: .6 }]);
}
// sień góralska: drzwi z szybką, zasuwa, łańcuch, kożuch, kierpce, ławka, lampa naftowa
// o.handle (0..1), o.out (cc,lt) widok w szybce, o.open (0..1, dzień), o.prints, o.day, o.knock (drgania), o.chain (napięcie 0..1)
const DSX = 470, DSY = 520, DSW = 140, DSH = 150;
function sien(c, lt, o = {}) { const day = o.day, kn = o.knock ? Math.sin(lt * 60) * o.knock * 4 : 0;
  logWall(c, 0, 0, W, 1420, { col: day ? '#7A5232' : '#4A3020' }); planks(c, 0, 1420, W, 520, day ? '#6A4428' : '#33200F');
  // kożuch na kołku
  c.fillStyle = '#2A1A10'; c.fillRect(150, 470, 16, 30); c.fillStyle = '#C8A878'; c.beginPath(); c.moveTo(158, 500); c.quadraticCurveTo(60, 560, 70, 1000); c.lineTo(250, 1000); c.quadraticCurveTo(260, 560, 158, 500); c.fill(); c.fillStyle = '#F2EAD8'; c.fillRect(70, 980, 180, 26); c.fillRect(150, 520, 16, 470); for (let k = 0; k < 5; k++) circ(c, 120 + k * 4, 600 + k * 80, 8, '#6A3A2A'); c.strokeStyle = '#B8302C'; c.lineWidth = 5; for (let k = 0; k < 6; k++) { c.beginPath(); c.arc(110, 700 + k * 40, 10, 0, 3.14); c.stroke(); }
  // kierpce
  for (const kx of [120, 210]) { c.fillStyle = '#4A3020'; c.beginPath(); c.ellipse(kx, 1500, 46, 18, 0, 0, 7); c.fill(); c.strokeStyle = '#C8A878'; c.lineWidth = 3; c.beginPath(); c.ellipse(kx, 1494, 30, 8, 0, 0, 7); c.stroke(); }
  // drzwi
  const op = clamp(o.open || 0); c.fillStyle = '#1A100A'; c.fillRect(310, 400, 460, 1030);
  if (op > 0) { const g = c.createLinearGradient(0, 400, 0, 1420); g.addColorStop(0, '#C8D8EE'); g.addColorStop(1, '#FFFFFF'); c.fillStyle = g; c.fillRect(330, 420, 420, 1000); for (let k = 0; k < 5; k++) spruce(c, 360 + k * 90, 1080, 200, '#2E4A3A', '#FFFFFF'); c.fillStyle = '#F4F7FB'; c.fillRect(330, 1080, 420, 340); }
  c.save(); c.translate(330 + kn, 420); c.scale(1 - op * .8, 1); const dg = c.createLinearGradient(0, 0, 420, 0); dg.addColorStop(0, day ? '#8A5E36' : '#5A3A22'); dg.addColorStop(1, day ? '#6A4428' : '#3A2414'); c.fillStyle = dg; c.fillRect(0, 0, 420, 1000);
  for (let k = 1; k < 5; k++) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(k * 84, 0, 3, 1000); } for (const yy of [140, 820]) { fillRR(c, 10, yy, 400, 36, 4, '#22201E'); for (let k = 0; k < 4; k++) circ(c, 40 + k * 110, yy + 18, 7, '#5A5A60'); }
  // szybka
  c.save(); c.beginPath(); c.rect(DSX - 330, DSY - 420, DSW, DSH); c.clip(); c.translate(-330, -420); if (o.out) o.out(c, lt); else { c.fillStyle = day ? '#D8E4F2' : '#0A1022'; c.fillRect(DSX, DSY, DSW, DSH); snowfallBox(c, lt, DSX, DSY, DSW, DSH, 8); } const fg = c.createRadialGradient(DSX, DSY, 4, DSX, DSY, 120); fg.addColorStop(0, 'rgba(230,240,255,.5)'); fg.addColorStop(1, 'rgba(230,240,255,0)'); c.fillStyle = fg; c.fillRect(DSX, DSY, DSW, DSH); c.restore();
  c.fillStyle = '#2A1A10'; c.fillRect(DSX - 330 - 10, DSY - 420 - 10, DSW + 20, 10); c.fillRect(DSX - 330 - 10, DSY - 420 + DSH, DSW + 20, 10); c.fillRect(DSX - 330 - 10, DSY - 420, 10, DSH); c.fillRect(DSX - 330 + DSW, DSY - 420, 10, DSH); c.fillRect(DSX - 330 + DSW / 2 - 4, DSY - 420, 8, DSH); c.fillRect(DSX - 330, DSY - 420 + DSH / 2 - 4, DSW, 8);
  // klamka (kuta) i zasuwa
  fillRR(c, 330, 500, 56, 110, 8, '#3A3A40'); c.save(); c.translate(358, 545); c.rotate(-(o.handle || 0) * .65); fillRR(c, -130, -12, 140, 26, 12, '#7A7A84'); fillRR(c, -140, -8, 30, 44, 10, '#7A7A84'); c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(-120, -8, 110, 5); c.restore(); circ(c, 358, 545, 14, '#9A9AA4');
  c.restore();
  // łańcuch drzwi → futryna
  if (op < .2) { const tx = 690 + kn, tA = o.chain || 0; kChain(c, tx, 940, 790, 950, 30 * (1 - tA) + 2, lt); fillRR(c, 780, 920, 30, 60, 6, '#2A2A2E'); }
  c.fillStyle = '#2A1A10'; c.fillRect(290, 380, 20, 1050); c.fillRect(770, 380, 20, 1050); c.fillRect(290, 380, 500, 26);
  // światło księżyca spod drzwi
  if (!day && op === 0) { c.save(); c.globalCompositeOperation = 'lighter'; const ug = c.createLinearGradient(0, 1420, 0, 1640); ug.addColorStop(0, 'rgba(170,195,255,.4)'); ug.addColorStop(1, 'rgba(170,195,255,0)'); c.fillStyle = ug; c.beginPath(); c.moveTo(330, 1420); c.lineTo(750, 1420); c.lineTo(820, 1640); c.lineTo(260, 1640); c.fill(); if (o.feet) { c.fillStyle = 'rgba(0,0,0,.9)'; c.fillRect(420, 1414, 70, 8); c.fillRect(560, 1414, 70, 8); } c.restore(); }
  // śnieg nawiany i ślady kopyt
  if (op > 0) { c.fillStyle = '#F4F7FB'; c.beginPath(); c.moveTo(330, 1420); c.quadraticCurveTo(540, 1560, 760, 1420); c.lineTo(900, 1700); c.quadraticCurveTo(540, 1640, 200, 1700); c.fill(); }
  if (o.prints) { for (let i = 0; i < 6; i++) { const px = 520 + i * 70 + (i % 2) * 30, py = 1560 - i * 26; for (const d of [-12, 12]) { c.fillStyle = 'rgba(30,20,14,.8)'; c.beginPath(); c.ellipse(px + d, py, 11, 18, .3, 0, 7); c.fill(); } } }
  // ławka z wiadrem, lampa naftowa
  fillRR(c, 820, 1180, 240, 26, 4, '#5A3A22'); fillRR(c, 840, 1206, 18, 220, 4, '#4A2E1A'); fillRR(c, 1020, 1206, 18, 220, 4, '#4A2E1A'); c.fillStyle = '#7A7A82'; c.beginPath(); c.moveTo(880, 1080); c.lineTo(980, 1080); c.lineTo(964, 1180); c.lineTo(896, 1180); c.fill();
  c.strokeStyle = '#1A1A1A'; c.lineWidth = 3; c.beginPath(); c.moveTo(930, 380); c.lineTo(930, 520); c.stroke(); fillRR(c, 904, 520, 52, 90, 14, '#3A3A40'); circ(c, 930, 560, 16, day ? '#C8C0A0' : '#FFD27A');
  if (!day) night(c, o.dark ?? .45, [{ x: 930, y: 580, r: 460, a: .85 }, { x: 540, y: 1460, r: 380, a: .5 }]);
}
// widok przez szybkę: Krampus z workiem (o.k (0..1) jak blisko)
function outsideK(c, lt, k = 1, o = {}) { c.fillStyle = '#0A1022'; c.fillRect(0, 0, W, H); c.fillStyle = '#56627E'; c.fillRect(0, DSY + DSH * .75, W, 400); snowfallBox(c, lt, DSX, DSY, DSW, DSH, 10);
  if (o.sack) kSack(c, DSX + DSW * .62, DSY + DSH * .9, .32 * k, lt, 1);
  krampus(c, DSX + DSW * .3, DSY + DSH * 1.9 + 200 * (1 - k), .14 * k + .04, lt, { sack: 0, head: { open: .3, tongue: .5 } }); }
// zbliżenie okna (wiszący Krampus do góry nogami); o.hang 0..1, o.fog
function oknoClose(c, lt, o = {}) { c.fillStyle = '#2E1E12'; c.fillRect(0, 0, W, H); planks(c, 0, 0, W, 300, '#3A2616');
  snowWin(c, 150, 380, 780, 980, lt, { curtain: false, frame: '#B8B4AA', fog: o.fog || 0, view: (cc, l) => { const g = cc.createLinearGradient(0, 380, 0, 1360); g.addColorStop(0, '#04060E'); g.addColorStop(1, '#1A2440'); cc.fillStyle = g; cc.fillRect(0, 0, W, H); for (let k = 0; k < 5; k++) spruce(cc, 200 + k * 170, 1360, 360, '#06100C', '#5A6880'); snowfallBox(cc, l, 150, 380, 780, 980, 30);
    const hg = clamp(o.hang || 0); if (hg > 0) { cc.save(); cc.translate(560 + Math.sin(l * 1.3) * 10, 380 - 260 + hg * 560); cc.rotate(Math.PI + Math.sin(l * 1.1) * .05); cc.scale(1.5, 1.5); krampusHead(cc, l, { open: o.open ?? .5, tongue: o.tongue ?? .8, glow: 1, look: 0 }); cc.restore(); }
    for (let k = 0; k < 9; k++) { const ix = 170 + k * 90; cc.fillStyle = 'rgba(220,235,250,.9)'; cc.beginPath(); cc.moveTo(ix - 14, 380); cc.lineTo(ix, 380 + 60 + hash(k + 3) * 90); cc.lineTo(ix + 14, 380); cc.fill(); } } });
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 1400, W, 520); }
// but na parapecie (zbliżenie w dzień)
function butClose(c, lt, o = {}) { snowWin(c, 60, 140, 960, 1100, lt, { day: true, curtain: false }); c.fillStyle = '#7A5232'; c.fillRect(0, 1240, W, 680); fillRR(c, 0, 1240, W, 60, 0, '#E8E4DA');
  c.save(); c.translate(380, 1300); c.scale(2.2, 2.2); c.fillStyle = '#3A2A20'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -150); c.lineTo(90, -150); c.lineTo(96, -56); c.quadraticCurveTo(170, -50, 168, 0); c.closePath(); c.fill(); c.fillStyle = '#E8E0D0'; c.fillRect(-4, -160, 100, 22); for (let k = 0; k < 4; k++) { c.strokeStyle = '#1A120C'; c.lineWidth = 3; c.beginPath(); c.moveTo(20, -126 + k * 20); c.lineTo(76, -126 + k * 20); c.stroke(); } c.restore();
  kRod(c, 470, 1020, 1.2, .15); kBell(c, 720, 1180, 2.2, lt * (o.ring ? 3 : .2), 0);
  if (o.ring) { c.strokeStyle = 'rgba(255,220,140,.6)'; c.lineWidth = 6; for (let k = 0; k < 3; k++) { const p = (lt * 1.5 + k / 3) % 1; c.globalAlpha = 1 - p; c.beginPath(); c.arc(720, 1240, 80 + p * 200, -2.8, -.3); c.stroke(); } c.globalAlpha = 1; } }
// karta postaci
function kartaKramp(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'KRAMPUS', 540, 330, 110, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z gór', 540, 418, 30, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); wioska(c, lt, {}); c.fillStyle = 'rgba(0,0,10,.35)'; c.fillRect(0, 0, W, H); krampus(c, 560, 1500, .5, lt, { sack: 1, chainHand: 1, head: { open: .7, tongue: 1 } }); NIGHT(c, .3, 560, 900, 600); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: w noc przed Mikołajkami', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'SŁYCHAĆ GO: dzwonki i łańcuch', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
// fale dźwięku dzwonków
function bellWaves(c, lt, x, y, a = 1) { c.save(); c.strokeStyle = `rgba(255,214,120,${.7 * a})`; c.lineWidth = 5; for (let k = 0; k < 3; k++) { const p = (lt * 1.2 + k / 3) % 1; c.globalAlpha = 1 - p; c.beginPath(); c.arc(x, y, 30 + p * 140, -1.2, 1.2); c.stroke(); c.beginPath(); c.arc(x, y, 30 + p * 140, 1.94, 4.34); c.stroke(); } c.restore(); txt(c, '♪', x + Math.sin(lt * 4) * 20, y - 60 - (lt * 40) % 80, 44, `rgba(255,214,120,${a})`, 900); }

// ================= BORUTA (własny wygląd: szlachcic-diabeł z Łęczycy) =================
// dukat: złota moneta; s = promień/60
function dukat(c, x, y, s = 1, t = 0, glow = 1) { c.save(); c.translate(x, y); c.scale(s, s);
  if (glow > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const hg = c.createRadialGradient(0, 0, 10, 0, 0, 170); hg.addColorStop(0, `rgba(255,200,60,${.55 * glow * (.8 + .2 * Math.sin(t * 4))})`); hg.addColorStop(1, 'rgba(255,150,20,0)'); c.fillStyle = hg; c.fillRect(-170, -170, 340, 340); c.restore(); }
  const g = c.createRadialGradient(-20, -24, 6, 0, 0, 64); g.addColorStop(0, '#FFF2B0'); g.addColorStop(.45, '#F0C24A'); g.addColorStop(1, '#9A6A10'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 60, 0, 7); c.fill();
  c.strokeStyle = '#7A5208'; c.lineWidth = 5; c.beginPath(); c.arc(0, 0, 52, 0, 7); c.stroke();
  for (let k = 0; k < 36; k++) { const a = k / 36 * Math.PI * 2; c.fillStyle = 'rgba(122,82,8,.7)'; c.fillRect(Math.cos(a) * 56 - 1.5, Math.sin(a) * 56 - 1.5, 3, 3); }
  // korona i rogi zamiast orła
  c.fillStyle = '#8A5A0A'; c.beginPath(); c.moveTo(-26, 4); c.lineTo(-26, -18); c.lineTo(-14, -6); c.lineTo(0, -24); c.lineTo(14, -6); c.lineTo(26, -18); c.lineTo(26, 4); c.closePath(); c.fill();
  c.lineWidth = 4; c.strokeStyle = '#8A5A0A'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 10, 10); c.quadraticCurveTo(sx * 30, 14, sx * 26, 34); c.stroke(); }
  c.font = '900 13px Arial'; c.textAlign = 'center'; c.fillStyle = '#7A5208'; c.fillText('1621', 0, 44);
  c.restore(); }
// głowa: o.grin 0..1 (szerokość uśmiechu/kły), o.glow, o.look, o.hat (domyślnie 1)
function borutaHead(c, t, o = {}) { const gr = o.grin ?? .6, gl = o.glow ?? 1, lk = o.look || 0, br = Math.sin(t * 1.4) * 3;
  // rogi (przebijają kołpak)
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 96, -176); c.scale(sx, 1);
    const hg = c.createLinearGradient(0, 0, 110, -130); hg.addColorStop(0, '#1A0E0A'); hg.addColorStop(.6, '#5A4436'); hg.addColorStop(1, '#D8C8AA'); c.fillStyle = hg;
    c.beginPath(); c.moveTo(-30, 16); c.quadraticCurveTo(60, -10, 96, -96); c.quadraticCurveTo(110, -140, 86, -168); c.quadraticCurveTo(84, -110, 50, -66); c.quadraticCurveTo(20, -34, -10, -40); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(10,4,2,.55)'; c.lineWidth = 4; for (let k = 0; k < 6; k++) { const u = k / 6; c.beginPath(); c.moveTo(-6 + u * 70, -30 - u * 70 + 10); c.lineTo(14 + u * 74, -6 - u * 76 + 8); c.stroke(); } c.restore(); }
  // spiczaste uszy
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 104, -6); c.scale(sx, 1); c.fillStyle = '#B89C84'; c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(50, -60, 86, -96); c.quadraticCurveTo(60, -20, 6, 40); c.closePath(); c.fill(); c.fillStyle = '#8A5A50'; c.beginPath(); c.moveTo(8, -16); c.quadraticCurveTo(44, -44, 70, -78); c.quadraticCurveTo(46, -20, 10, 22); c.closePath(); c.fill(); c.restore(); }
  // twarz: pociągła, blada, ostry podbródek
  const fg = c.createRadialGradient(-30, -30, 20, 0, 30, 220); fg.addColorStop(0, '#E2CDB4'); fg.addColorStop(.6, '#C2A68C'); fg.addColorStop(1, '#7A5A48'); c.fillStyle = fg;
  c.beginPath(); c.moveTo(-104, -120); c.quadraticCurveTo(-120, 20, -92, 110); c.quadraticCurveTo(-50, 200, 0, 214); c.quadraticCurveTo(50, 200, 92, 110); c.quadraticCurveTo(120, 20, 104, -120); c.quadraticCurveTo(0, -160, -104, -120); c.fill();
  // czerwonawe cienie pod oczami i na policzkach
  for (const sx of [-1, 1]) { const g2 = c.createRadialGradient(sx * 46, -4, 4, sx * 46, -4, 60); g2.addColorStop(0, 'rgba(140,30,30,.45)'); g2.addColorStop(1, 'rgba(140,30,30,0)'); c.fillStyle = g2; c.fillRect(sx * 46 - 60, -64, 120, 120);
    c.strokeStyle = 'rgba(80,40,30,.55)'; c.lineWidth = 3; c.beginPath(); c.moveTo(sx * 62, 40); c.quadraticCurveTo(sx * (86 + gr * 10), 80, sx * (80 + gr * 12), 128); c.stroke(); c.beginPath(); c.moveTo(sx * 70, -64); c.quadraticCurveTo(sx * 84, -40, sx * 90, -20); c.stroke(); }
  // brwi: gęste, czarne, w górę na zewnątrz (chytre)
  c.fillStyle = '#0E0A08'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 10, -44); c.quadraticCurveTo(sx * 50, -62, sx * 100, -96); c.lineTo(sx * 96, -74); c.quadraticCurveTo(sx * 52, -44, sx * 14, -30); c.closePath(); c.fill(); }
  // oczy: wąskie, migdałowe, żółto-czerwone, pionowa źrenica
  for (const sx of [-1, 1]) { const ex = sx * 46, ey = -20;
    c.fillStyle = '#1A0808'; c.beginPath(); c.moveTo(ex - 34, ey + 2); c.quadraticCurveTo(ex, ey - 22 - (sx > 0 ? 2 : 0), ex + 34, ey - 6 * sx); c.quadraticCurveTo(ex, ey + 16, ex - 34, ey + 2); c.fill();
    const eg = c.createRadialGradient(ex, ey - 2, 2, ex, ey - 2, 24); eg.addColorStop(0, '#FFF0A0'); eg.addColorStop(.5, '#FFB020'); eg.addColorStop(1, '#C02010'); c.fillStyle = eg; c.beginPath(); c.moveTo(ex - 28, ey + 1); c.quadraticCurveTo(ex, ey - 16, ex + 28, ey - 5 * sx); c.quadraticCurveTo(ex, ey + 11, ex - 28, ey + 1); c.fill();
    c.fillStyle = '#050101'; c.beginPath(); c.ellipse(ex + lk * 8, ey - 3, 4, 12, 0, 0, 7); c.fill();
    c.save(); c.globalCompositeOperation = 'lighter'; const hg = c.createRadialGradient(ex, ey, 2, ex, ey, 70); hg.addColorStop(0, `rgba(255,90,30,${.5 * gl})`); hg.addColorStop(1, 'rgba(255,60,20,0)'); c.fillStyle = hg; c.fillRect(ex - 70, ey - 70, 140, 140); c.restore();
    circ(c, ex - 9, ey - 6, 3, 'rgba(255,255,255,.85)'); }
  // nos: długi, haczykowaty
  const ng = c.createLinearGradient(-20, 0, 24, 0); ng.addColorStop(0, '#D6BEA4'); ng.addColorStop(1, '#9A7A64'); c.fillStyle = ng;
  c.beginPath(); c.moveTo(-8, -26); c.quadraticCurveTo(-14, 30, -26, 64); c.quadraticCurveTo(-6, 80, 14, 70); c.quadraticCurveTo(26, 56, 8, -26); c.closePath(); c.fill();
  c.fillStyle = 'rgba(40,16,10,.7)'; c.beginPath(); c.ellipse(-12, 66, 6, 4, .3, 0, 7); c.fill(); c.beginPath(); c.ellipse(8, 66, 6, 4, -.3, 0, 7); c.fill();
  // uśmiech od ucha do ucha z ostrymi zębami
  c.save(); c.translate(0, 112); const mw = 70 + gr * 26, mh = 10 + gr * 34;
  c.fillStyle = '#3A0606'; c.beginPath(); c.moveTo(-mw, -18); c.quadraticCurveTo(0, mh * 1.9, mw, -18); c.quadraticCurveTo(0, 8, -mw, -18); c.fill();
  c.fillStyle = '#F2EAD6'; for (let k = -6; k <= 6; k++) { const u = k / 6.6, x = u * mw, top = -14 + (1 - u * u) * 4 - (1 - Math.abs(u)) * 0; const len = 10 + gr * 10 + (Math.abs(k) === 4 ? 10 : 0); c.beginPath(); c.moveTo(x - 6, top + (u * u) * -6 + 6 * (1 - u * u)); c.lineTo(x, top + len + (1 - u * u) * 6); c.lineTo(x + 6, top + (u * u) * -6 + 6 * (1 - u * u)); c.fill(); }
  for (let k = -5; k <= 5; k++) { const u = k / 6, x = u * mw * .92, bot = mh * 1.45 * (1 - u * u) - 6; const len = 8 + gr * 8; c.beginPath(); c.moveTo(x - 6, bot); c.lineTo(x, bot - len); c.lineTo(x + 6, bot); c.fill(); }
  c.strokeStyle = '#2A0A06'; c.lineWidth = 3; c.beginPath(); c.moveTo(-mw - 4, -22); c.quadraticCurveTo(0, mh * 2, mw + 4, -22); c.stroke(); c.restore();
  // wąsy sumiaste, podkręcone
  c.fillStyle = '#0E0A08'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(0, 82); c.quadraticCurveTo(sx * 60, 70 + br, sx * 120, 76); c.quadraticCurveTo(sx * 170, 70, sx * 168, 20 + br); c.quadraticCurveTo(sx * 160, 60, sx * 120, 94); c.quadraticCurveTo(sx * 60, 104, 0, 96); c.closePath(); c.fill(); }
  // kozia bródka
  c.beginPath(); c.moveTo(-26, 196); c.quadraticCurveTo(-18, 250, 6, 300 + br); c.quadraticCurveTo(10, 250, 26, 196); c.quadraticCurveTo(0, 212, -26, 196); c.fill();
  // kołpak z futra, aksamitny wierzch, klejnot i pióro czapli
  if (o.hat !== false) { c.save(); c.translate(0, -150);
    c.fillStyle = '#7A0E1A'; c.beginPath(); c.moveTo(-96, -40); c.quadraticCurveTo(-60, -170, 40, -150); c.quadraticCurveTo(110, -120, 96, -40); c.closePath(); c.fill();
    const fh = c.createLinearGradient(0, -70, 0, 30); fh.addColorStop(0, '#3A2A20'); fh.addColorStop(1, '#140C08'); c.fillStyle = fh; fillRR(c, -122, -72, 244, 104, 44, '#2A1C14'); c.fillStyle = fh; fillRR(c, -122, -72, 244, 104, 44, fh);
    for (let k = 0; k < 70; k++) { const fx = -116 + hash(k + 900) * 232, fy = -66 + hash(k + 901) * 92; c.strokeStyle = k % 2 ? 'rgba(110,80,60,.5)' : 'rgba(0,0,0,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(fx, fy); c.lineTo(fx + 3, fy + 12); c.stroke(); }
    // pióro
    c.save(); c.translate(22, -40); c.rotate(.35 + Math.sin(t * 1.2) * .04); const pg = c.createLinearGradient(0, 0, 0, -260); pg.addColorStop(0, '#E8E4DA'); pg.addColorStop(1, '#FFFFFF'); c.fillStyle = pg;
    c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-34, -120, 10, -270); c.quadraticCurveTo(40, -140, 0, 0); c.fill(); c.strokeStyle = 'rgba(150,150,160,.6)'; c.lineWidth = 2; for (let k = 1; k < 14; k++) { c.beginPath(); c.moveTo(4 - k * .2, -k * 18); c.lineTo(-16 + k, -k * 18 + 10); c.stroke(); c.beginPath(); c.moveTo(6, -k * 18); c.lineTo(22 - k * .6, -k * 18 + 8); c.stroke(); } c.restore();
    // klejnot
    circ(c, 22, -30, 22, '#D8A830'); circ(c, 22, -30, 13, '#B0101C'); circ(c, 18, -34, 4, 'rgba(255,255,255,.8)');
    for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; circ(c, 22 + Math.cos(a) * 20, -30 + Math.sin(a) * 20, 3.5, '#F0E6C8'); }
    c.restore(); }
}
// cała postać; y = ziemia; ~2000 j. wysokości. o.coin (prawa ręka uniesiona z dukatem), o.head {...}, o.walk, o.a
function boruta(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 230, 26, 'rgba(0,0,0,.5)');
  const wk = o.walk != null ? Math.sin(o.walk) : 0, breath = Math.sin(t * 1.5) * 5;
  // kopyta spod kontusza
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 70 + (sx > 0 ? wk : -wk) * 20, 0); fillRR(c, -38, -150, 76, 120, 30, '#1E1410'); for (let k = 0; k < 6; k++) { c.strokeStyle = '#3A2A20'; c.lineWidth = 4; c.beginPath(); c.moveTo(-34 + k * 12, -130); c.lineTo(-40 + k * 13, -70); c.stroke(); }
    fillRR(c, -46, -46, 92, 46, 10, '#0A0604'); c.fillStyle = '#3A3430'; c.fillRect(-3, -44, 6, 44); c.restore(); }
  c.save(); c.translate(0, breath * .3);
  // wyloty kontusza (odrzucone rękawy z tyłu)
  for (const sx of [-1, 1]) { c.fillStyle = '#5A0A14'; c.beginPath(); c.moveTo(sx * 190, -1480); c.quadraticCurveTo(sx * 330, -1100, sx * 300, -640); c.lineTo(sx * 230, -660); c.quadraticCurveTo(sx * 240, -1100, sx * 150, -1440); c.closePath(); c.fill(); c.fillStyle = '#D8A830'; c.fillRect(sx * 300 - (sx > 0 ? 70 : 0), -660, 70, 10); }
  // kontusz: karmazynowy
  const kg = c.createLinearGradient(-280, 0, 280, 0); kg.addColorStop(0, '#5A0A14'); kg.addColorStop(.45, '#9A1828'); kg.addColorStop(1, '#4A0810'); c.fillStyle = kg;
  c.beginPath(); c.moveTo(-200, -1500); c.quadraticCurveTo(-250, -800, -290, -130); c.lineTo(290, -130); c.quadraticCurveTo(250, -800, 200, -1500); c.quadraticCurveTo(0, -1560, -200, -1500); c.fill();
  c.strokeStyle = 'rgba(30,0,4,.4)'; c.lineWidth = 5; for (const xx of [-180, -110, 110, 180]) { c.beginPath(); c.moveTo(xx * .8, -900); c.quadraticCurveTo(xx * 1.05, -500, xx * 1.3, -140); c.stroke(); }
  c.strokeStyle = 'rgba(150,175,230,.3)'; c.lineWidth = 10; c.beginPath(); c.moveTo(200, -1500); c.quadraticCurveTo(250, -800, 290, -130); c.stroke();
  // żupan: złoty pas z przodu z guzikami
  const zg = c.createLinearGradient(-70, 0, 70, 0); zg.addColorStop(0, '#9A7020'); zg.addColorStop(.5, '#E8C060'); zg.addColorStop(1, '#8A6018'); c.fillStyle = zg;
  c.beginPath(); c.moveTo(-60, -1500); c.lineTo(-90, -130); c.lineTo(90, -130); c.lineTo(60, -1500); c.closePath(); c.fill();
  for (let k = 0; k < 14; k++) { const yy = -1440 + k * 32; if (yy > -1060 && yy < -930) continue; circ(c, 0, yy, 8, '#5A3A08'); circ(c, -2, yy - 2, 3, '#FFE8A0'); }
  // pas kontuszowy w pasy
  const py = -1000; for (let k = 0; k < 6; k++) { c.fillStyle = k % 2 ? '#D8A830' : (k % 3 ? '#1E5A3A' : '#7A0E1A'); c.fillRect(-232 - k * .6, py - 60 + k * 20, 464 + k * 1.2, 20); }
  c.save(); c.translate(-60, py + 60); for (let k = 0; k < 3; k++) { c.fillStyle = k % 2 ? '#D8A830' : '#7A0E1A'; c.fillRect(-30, k * 40, 60, 40); } for (let k = 0; k < 8; k++) { c.strokeStyle = '#D8A830'; c.lineWidth = 3; c.beginPath(); c.moveTo(-28 + k * 8, 120); c.lineTo(-30 + k * 8 + Math.sin(t * 2 + k) * 3, 160); c.stroke(); } c.restore();
  // szabla na lewym boku
  c.save(); c.translate(-210, py - 10); c.rotate(.42); const sg = c.createLinearGradient(-20, 0, 20, 0); sg.addColorStop(0, '#1A1012'); sg.addColorStop(1, '#3A2228'); c.fillStyle = sg; c.beginPath(); c.moveTo(-14, 30); c.quadraticCurveTo(-30, 300, -80, 560); c.lineTo(-56, 566); c.quadraticCurveTo(-6, 300, 14, 30); c.closePath(); c.fill();
  for (const yy of [90, 260, 430]) { c.fillStyle = '#C8A040'; c.fillRect(-26 - yy * .08, yy, 40, 12); }
  c.fillStyle = '#D8A830'; fillRR(c, -40, 10, 80, 20, 8, '#D8A830'); c.strokeStyle = '#D8A830'; c.lineWidth = 8; c.beginPath(); c.moveTo(-34, 20); c.quadraticCurveTo(-70, -40, -10, -90); c.stroke(); fillRR(c, -10, -100, 22, 110, 8, '#2A1810'); c.restore();
  // kołnierz żupana
  fillRR(c, -80, -1560, 160, 70, 18, '#C89A38');
  c.restore();
  // ręce: lewa na szabli, prawa wolna lub z dukatem
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 196, -1460 + breath * .3); const up = sx > 0 && o.coin; c.rotate(sx > 0 ? -.16 : .1);
    const ag = c.createLinearGradient(-40, 0, 40, 0); ag.addColorStop(0, '#7A0E1A'); ag.addColorStop(1, '#4A0810'); c.fillStyle = ag; fillRR(c, -44, 0, 88, 470, 40, ag);
    fillRR(c, -48, 420, 96, 50, 16, '#D8A830');
    // dłoń: szara, długie palce ze szponami
    c.save(); c.translate(0, 470); c.fillStyle = '#A8927C'; fillRR(c, -32, 0, 64, 70, 24, '#A8927C'); for (let k = 0; k < 4; k++) { c.save(); c.translate(-24 + k * 16, 60); c.rotate((k - 1.5) * .1); fillRR(c, -6, 0, 12, 70 + (k === 1 || k === 2 ? 14 : 0), 6, '#A8927C'); c.fillStyle = '#1A0E0A'; c.beginPath(); c.moveTo(-6, 66 + (k === 1 || k === 2 ? 14 : 0)); c.lineTo(0, 92 + (k === 1 || k === 2 ? 14 : 0)); c.lineTo(6, 66 + (k === 1 || k === 2 ? 14 : 0)); c.fill(); c.restore(); }
    if (up) dukat(c, 0, 150, .9, t, 1);
    c.restore(); c.restore(); }
  // ogon z chwostem
  c.save(); c.strokeStyle = '#2A0C0C'; c.lineWidth = 16; c.lineCap = 'round'; const tw = Math.sin(t * 1.8) * 30;
  c.beginPath(); c.moveTo(240, -420); c.bezierCurveTo(360, -400, 400 + tw, -260, 330 + tw, -110); c.stroke();
  c.fillStyle = '#1A0606'; c.save(); c.translate(330 + tw, -110); c.rotate(.6); c.beginPath(); c.moveTo(0, -10); c.lineTo(40, 40); c.lineTo(0, 70); c.lineTo(-40, 40); c.closePath(); c.fill(); c.restore(); c.restore();
  // głowa
  c.save(); c.translate(0, -1770 + breath * .5); c.scale(1.05, 1.05); borutaHead(c, t, Object.assign({}, o.head || {})); c.restore();
  c.restore(); }

// ================= ŚWIĄTECZNE UBRANIA =================
// o.xmas: sweter świąteczny (zygzaki, śnieżynki, renifer na piersi u Kuby), o.santa: czapka Mikołaja, o.antlers: opaska z rogami renifera
const _toonX = toon, _toonHeadX = toonHead;
function santaHat(c, t) { c.save(); c.translate(0, -118); const sw = Math.sin(t * 1.6) * 10;
  c.fillStyle = '#C8202E'; c.beginPath(); c.moveTo(-150, 0); c.quadraticCurveTo(-110, -190, 40, -230); c.quadraticCurveTo(150 + sw, -230, 190 + sw, -120); c.quadraticCurveTo(110, -170, 150, 0); c.closePath(); c.fill();
  c.fillStyle = 'rgba(0,0,0,.15)'; c.beginPath(); c.moveTo(40, -230); c.quadraticCurveTo(150 + sw, -230, 190 + sw, -120); c.quadraticCurveTo(120, -180, 60, -200); c.fill();
  fillRR(c, -166, -30, 332, 66, 33, '#F4F1EA'); for (let k = 0; k < 14; k++) circ(c, -150 + k * 23, -30 + hash(k + 70) * 66, 6, 'rgba(210,205,195,.8)');
  circ(c, 190 + sw, -116, 34, '#F4F1EA'); circ(c, 182 + sw, -124, 10, 'rgba(255,255,255,.9)'); c.restore(); }
function antlers(c) { c.save(); c.translate(0, -130); c.strokeStyle = '#3A2A20'; c.lineWidth = 12; c.beginPath(); c.arc(0, 60, 160, Math.PI * 1.08, Math.PI * 1.92); c.stroke();
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 96, -40); c.scale(sx, 1); c.strokeStyle = '#A8743A'; c.lineCap = 'round'; c.lineWidth = 18; c.beginPath(); c.moveTo(0, 0); c.lineTo(30, -110); c.stroke(); c.lineWidth = 13; c.beginPath(); c.moveTo(14, -50); c.lineTo(60, -76); c.moveTo(24, -88); c.lineTo(-8, -130); c.stroke(); c.restore(); }
  c.restore(); }
toonHead = function (c, o, P) { _toonHeadX(c, o, P); if (o.antlers) antlers(c); if (o.santa) santaHat(c, o.t || 0); };
toon = function (c, x, y, s, o = {}) { _toonX(c, x, y, s, o); if (!o.xmas) return; const kd = o.kind, t = o.t || 0, br = 1 + Math.sin(t * 2.4) * .008;
  c.save(); c.translate(x, y); c.scale(s, s * br); if (kd === 'zosia') c.scale(.78, .78); const bob = o.walk != null ? Math.abs(Math.cos(o.walk)) * 10 : Math.sin(t * 2.2) * 3; c.translate(0, -bob);
  const ty = -640, bw = kd === 'mama' || kd === 'zosia' || kd === 'babcia' ? 210 : 175;
  c.beginPath(); c.moveTo(-130, ty); c.quadraticCurveTo(-178, ty + 8, -178, ty + 90); c.lineTo(-bw, -230); c.quadraticCurveTo(0, -205, bw, -230); c.lineTo(178, ty + 90); c.quadraticCurveTo(178, ty + 8, 130, ty); c.closePath(); c.save(); c.clip();
  const wcol = '#F4F1EA'; for (const yy of [ty + 70, ty + 330]) { c.fillStyle = wcol; c.fillRect(-220, yy, 440, 12); c.beginPath(); for (let k = 0; k <= 16; k++) c.lineTo(-220 + k * 28, yy + 12 + (k % 2 ? 22 : 0)); c.lineTo(220, yy + 12); c.fill(); }
  for (let k = 0; k < 6; k++) { const sx = -150 + k * 60, sy = ty + 400 + (k % 2) * 40; c.strokeStyle = wcol; c.lineWidth = 4; for (let a = 0; a < 3; a++) { c.beginPath(); c.moveTo(sx - 14 * Math.cos(a * 1.05), sy - 14 * Math.sin(a * 1.05)); c.lineTo(sx + 14 * Math.cos(a * 1.05), sy + 14 * Math.sin(a * 1.05)); c.stroke(); } }
  if (o.xmas === 'renifer') { c.save(); c.translate(0, ty + 205); c.strokeStyle = '#8A5A2A'; c.lineWidth = 9; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 30, -40); c.lineTo(sx * 60, -100); c.moveTo(sx * 46, -70); c.lineTo(sx * 80, -76); c.stroke(); }
    ell(c, 0, 0, 52, 62, '#8A5A2A'); ell(c, 0, 26, 30, 24, '#C8A070'); circ(c, -18, -12, 7, '#14161B'); circ(c, 18, -12, 7, '#14161B'); circ(c, 0, 40, 15, '#E8202E'); circ(c, -4, 36, 4, 'rgba(255,255,255,.8)'); c.restore(); }
  else { for (let k = 0; k < 3; k++) { const tx = -90 + k * 90, tyy = ty + 230; c.fillStyle = wcol; c.beginPath(); c.moveTo(tx, tyy - 50); c.lineTo(tx + 34, tyy + 30); c.lineTo(tx - 34, tyy + 30); c.fill(); } }
  c.restore(); c.restore(); };
const KUBAX = { kind: 'kuba', home: true, cloth: '#C8202E', xmas: 'renifer' }, OLAX = { kind: 'zosia', cloth: '#2E7A4A', xmas: 1, antlers: true }, MAMAX = { kind: 'mama', cloth: '#7A1A2E', xmas: 1 }, TATAX = { kind: 'wujek', cloth: '#1E3A6A', xmas: 1, knit: false };
const KUBAOUT = { kind: 'kuba', home: false, cloth: '#2E4A7A', santa: true };

// ================= TŁA: ŁĘCZYCA =================
function duskSky(c, y0, y1, o = {}) { const g = c.createLinearGradient(0, y0, 0, y1); if (o.day) { g.addColorStop(0, '#8AA6C8'); g.addColorStop(1, '#E8D8C8'); } else { g.addColorStop(0, '#0A1022'); g.addColorStop(.6, '#2A2A4A'); g.addColorStop(1, '#6A4A5A'); } c.fillStyle = g; c.fillRect(0, y0, W, y1 - y0); }
function brickBlock(c, x, y, w, h, o = {}) { bricks(c, x, y, w, h); if (o.snowTop) { c.fillStyle = '#EEF2F8'; c.beginPath(); c.moveTo(x - 6, y + 6); for (let k = 0; k <= 10; k++) c.lineTo(x + k * w / 10, y - 8 - hash(k + x) * 10); c.lineTo(x + w + 6, y + 6); c.closePath(); c.fill(); } c.fillStyle = `rgba(10,14,30,${o.shade ?? .25})`; c.fillRect(x, y, w, h); }
function battlements(c, x, y, w, n) { const mw = w / (n * 2 - 1); for (let k = 0; k < n; k++) { brickBlock(c, x + k * mw * 2, y - 60, mw, 64, { snowTop: 1 }); } }
function zamek(c, lt, o = {}) { const day = o.day ?? 1; duskSky(c, 0, 1300, { day: 0 });
  // księżyc i chmury
  circ(c, 820, 230, 60, '#F4EEDC'); c.save(); c.globalCompositeOperation = 'lighter'; const mg = c.createRadialGradient(820, 230, 40, 820, 230, 260); mg.addColorStop(0, 'rgba(255,240,200,.25)'); mg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = mg; c.fillRect(560, 0, 520, 500); c.restore();
  for (let k = 0; k < 4; k++) { c.fillStyle = 'rgba(40,40,70,.5)'; ell(c, (k * 330 + lt * 12) % 1400 - 160, 140 + k * 70, 220, 40, 'rgba(40,40,70,.45)'); }
  // wieża (kwadratowa, ceglana, z hełmem)
  brickBlock(c, 140, 420, 300, 900, { shade: .35 }); c.fillStyle = '#2A1A16'; c.beginPath(); c.moveTo(120, 430); c.lineTo(290, 250); c.lineTo(460, 430); c.closePath(); c.fill(); c.fillStyle = '#EEF2F8'; c.beginPath(); c.moveTo(150, 430); c.lineTo(290, 280); c.lineTo(310, 300); c.lineTo(190, 430); c.fill();
  for (const [wx, wy] of [[250, 560], [250, 760], [330, 960]]) { fillRR(c, wx, wy, 44, 80, 20, '#0A0A12'); if (o.lit) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,190,90,.6)'; fillRR(c, wx + 4, wy + 8, 36, 68, 18, 'rgba(255,190,90,.55)'); c.restore(); } }
  // mury z blankami i brama
  brickBlock(c, 0, 900, W, 420, { shade: .3 }); battlements(c, 440, 900, 640, 6); battlements(c, -20, 900, 160, 2);
  c.fillStyle = '#0A0806'; c.beginPath(); c.moveTo(560, 1320); c.lineTo(560, 1120); c.arc(680, 1120, 120, Math.PI, 0); c.lineTo(800, 1320); c.closePath(); c.fill();
  c.save(); c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(680, 1260, 10, 680, 1260, 220); gg.addColorStop(0, 'rgba(255,170,70,.5)'); gg.addColorStop(1, 'rgba(255,120,40,0)'); c.fillStyle = gg; c.fillRect(440, 1040, 480, 300); c.restore();
  c.strokeStyle = '#2A2420'; c.lineWidth = 8; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(580 + k * 40, 1020 + Math.abs(k - 2.5) * 16); c.lineTo(580 + k * 40, 1110); c.stroke(); }
  // tablica
  fillRR(c, 840, 1150, 200, 90, 6, '#1E3A2A'); txt(c, 'ZAMEK', 940, 1188, 26, '#F4F1EA', 900); txt(c, 'KRÓLEWSKI', 940, 1222, 22, '#F4F1EA', 800);
  // śnieg, drzewa, latarnie
  c.fillStyle = '#DDE4EE'; c.fillRect(0, 1320, W, 600); c.fillStyle = 'rgba(120,140,180,.35)'; c.beginPath(); c.moveTo(560, 1320); c.lineTo(800, 1320); c.lineTo(1000, 1920); c.lineTo(360, 1920); c.fill();
  for (const [tx, th] of [[60, 380], [990, 420]]) { c.strokeStyle = '#1A1410'; c.lineWidth = 16; c.beginPath(); c.moveTo(tx, 1340); c.lineTo(tx, 1340 - th); c.stroke(); c.lineWidth = 6; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(tx, 1340 - th * .4 - k * 40); c.lineTo(tx + (k % 2 ? 70 : -70), 1340 - th * .6 - k * 46); c.stroke(); } }
  // autokar szkolny
  if (o.bus) { c.save(); c.translate(780, 1560); fillRR(c, -260, -260, 520, 230, 30, '#E8C23A'); for (let k = 0; k < 5; k++) fillRR(c, -230 + k * 92, -230, 76, 80, 10, '#2A3A54'); fillRR(c, -270, -40, 540, 24, 8, '#3A3A40'); txt(c, 'WYCIECZKA', 0, -110, 34, '#14161B', 900); circ(c, -160, -20, 44, '#14161B'); circ(c, 160, -20, 44, '#14161B'); circ(c, -160, -20, 18, '#8A8E96'); circ(c, 160, -20, 18, '#8A8E96'); fillRR(c, 230, -140, 30, 30, 6, '#FFF2B0'); c.restore(); }
  if (o.kids) for (let k = 0; k < 5; k++) { const kx = 160 + k * 90 + Math.sin(lt * 2 + k) * 4; toon(c, kx, 1640 + (k % 2) * 30, .2, { kind: 'kuba', home: false, cloth: ['#D7263D', '#2E7A4A', '#3E6FB0', '#E8B13A', '#7A3AA8'][k], hair: ['#2A1A10', '#C8902A', '#5A3A20', '#1A1A1A', '#8A4A2A'][k], t: lt + k, walk: lt * 4 + k, santa: k === 2 }); }
  snowfall(c, lt, 80, .8); NIGHT(c, .35, 680, 1200, 700); }
// lochy: ceglane sklepienia w perspektywie, lampy, uczniowie; o.eyes (oczy w głębi), o.crack (szczelina świeci), o.kids, o.kuba
function lochy(c, lt, o = {}) { c.fillStyle = '#0A0806'; c.fillRect(0, 0, W, H);
  const vx = 540, vy = 860; for (let k = 6; k >= 0; k--) { const s = Math.pow(.72, k), w = 1000 * s, h = 1500 * s, x = vx - w / 2, y = vy - h * .55;
    c.save(); c.beginPath(); c.moveTo(x, y + h); c.lineTo(x, y + w / 2); c.arc(vx, y + w / 2, w / 2, Math.PI, 0); c.lineTo(x + w, y + h); c.lineTo(x + w + 80 * s, y + h); c.lineTo(x + w + 80 * s, y + w / 2 - 40 * s); c.arc(vx, y + w / 2, w / 2 + 80 * s, 0, Math.PI, true); c.lineTo(x - 80 * s, y + h); c.closePath(); c.clip(); bricks(c, x - 90 * s, y - 60 * s, w + 180 * s, h + 80 * s); c.fillStyle = `rgba(0,0,0,${.2 + k * .1})`; c.fillRect(0, 0, W, H); c.restore(); }
  // podłoga z kamieni
  c.fillStyle = '#2A2420'; c.beginPath(); c.moveTo(40, 1920); c.lineTo(500, 1000); c.lineTo(580, 1000); c.lineTo(1040, 1920); c.fill(); for (let k = 0; k < 40; k++) { const u = hash(k + 50), v = hash(k + 51); const py = 1000 + v * v * 920, half = 40 + (py - 1000) * .55; ell(c, 540 + (u - .5) * 2 * half, py, 20 + v * 40, 8 + v * 14, 'rgba(70,60,50,.6)'); }
  // lampy na ścianach
  const lamps = [[150, 900, 1], [930, 900, 1], [370, 820, .55], [710, 820, .55]]; for (const [lx, ly, s] of lamps) { fillRR(c, lx - 18 * s, ly - 30 * s, 36 * s, 56 * s, 6, '#2A2420'); circ(c, lx, ly, 14 * s, '#FFD27A'); }
  if (o.crack) { c.save(); c.globalCompositeOperation = 'lighter'; const cg = c.createRadialGradient(860, 1180, 4, 860, 1180, 120); cg.addColorStop(0, `rgba(255,200,60,${.6 + .3 * Math.sin(lt * 4)})`); cg.addColorStop(1, 'rgba(255,150,20,0)'); c.fillStyle = cg; c.fillRect(700, 1040, 320, 300); c.restore(); }
  if (o.kids) for (let k = 0; k < 4; k++) toon(c, 420 + k * 70, 1180 - k * 8, .16, { kind: 'kuba', home: false, cloth: ['#D7263D', '#2E7A4A', '#E8B13A', '#7A3AA8'][k], hair: ['#2A1A10', '#C8902A', '#1A1A1A', '#8A4A2A'][k], t: lt + k, walk: lt * 3 + k, look: -1 });
  if (o.guide) toon(c, 330, 1250, .22, { kind: 'sasiad', cloth: '#2E4A3A', t: lt, arms: 'point', talk: true });
  if (o.kuba) toon(c, o.kuba.x ?? 760, o.kuba.y ?? 1620, o.kuba.s ?? .42, Object.assign({}, KUBAOUT, { t: lt, look: 1 }, o.kuba));
  if (o.eyes) { const a = clamp(o.eyes); c.save(); c.globalAlpha = a; c.translate(540, 760); c.scale(.22, .22); borutaHead(c, lt, { grin: .9, glow: 1.4, hat: true }); c.restore(); }
  night(c, o.dark ?? .55, lamps.map(([x, y, s]) => ({ x, y, r: 380 * s, a: .9 })).concat(o.crack ? [{ x: 860, y: 1180, r: 220, a: .9 }] : []).concat(o.kuba ? [{ x: o.kuba.x ?? 760, y: 1300, r: 520, a: .6 }] : [])); }
// zbliżenie szczeliny w murze z dukatem; o.hand 0..1 (dłoń sięga), o.gone
function szczelina(c, lt, o = {}) { bricks(c, 0, 0, W, H); c.fillStyle = 'rgba(0,0,0,.45)'; c.fillRect(0, 0, W, H);
  c.fillStyle = '#050302'; c.beginPath(); c.moveTo(380, 760); c.lineTo(520, 820); c.lineTo(700, 790); c.lineTo(760, 900); c.lineTo(640, 1010); c.lineTo(450, 990); c.lineTo(340, 900); c.closePath(); c.fill();
  if (!o.gone) dukat(c, 560, 900, 1.3, lt, 1);
  if (o.hand) { const h = eout(clamp(o.hand)); c.save(); c.translate(1150 - h * 480, 1300 - h * 330); c.rotate(-.6); fillRR(c, 0, -60, 520, 130, 60, '#2E4A7A'); circ(c, 0, 0, 80, '#F1C9A5'); for (let k = 0; k < 4; k++) fillRR(c, -120, -60 + k * 34, 110, 30, 15, '#F1C9A5'); c.restore(); }
  night(c, .5, [{ x: 560, y: 900, r: 420, a: .95 }]); }

// ================= TŁA: ŁÓDŹ =================
function kamienicaFacade(c, x, y, w, h, o = {}) { const col = o.col || '#B89A7A'; fillRR(c, x, y, w, h, 0, col); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < h; k += 60) c.fillRect(x, y + k, w, 2);
  fillRR(c, x - 10, y - 30, w + 20, 34, 4, shade(col, -.25)); for (let k = 0; k < Math.floor(w / 40); k++) fillRR(c, x + 10 + k * 40, y - 60, 20, 30, 4, shade(col, -.15));
  const cols = Math.max(2, Math.floor(w / 140)), rows = Math.max(2, Math.floor(h / 230)); for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) { const wx = x + 30 + q * (w - 60) / cols + ((w - 60) / cols - 70) / 2, wy = y + 50 + r * (h - 80) / rows; const lit = hash(r * 13 + q * 7 + (o.seed || 0)) > (o.dark ?? .35);
    fillRR(c, wx - 10, wy - 16, 90, 20, 4, shade(col, -.2)); fillRR(c, wx, wy, 70, 130, 4, lit ? '#FFD890' : '#1A2030'); c.fillStyle = shade(col, -.35); c.fillRect(wx + 33, wy, 4, 130); c.fillRect(wx, wy + 50, 70, 4);
    if (lit && hash(r + q * 3 + (o.seed || 0)) > .6) { for (let k = 0; k < 6; k++) circ(c, wx + 6 + k * 12, wy + 8 + Math.sin(k) * 3, 4, ['#FF4A4A', '#4AD04A', '#FFD24A', '#4AA0FF'][k % 4]); }
    if (r > 0 && q % 2 === 0 && o.balcony !== false) { fillRR(c, wx - 20, wy + 136, 110, 14, 2, shade(col, -.3)); c.strokeStyle = '#1A1A1E'; c.lineWidth = 3; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(wx - 16 + k * 14, wy + 100); c.lineTo(wx - 16 + k * 14, wy + 136); c.stroke(); } c.fillStyle = '#EEF2F8'; c.fillRect(wx - 20, wy + 132, 110, 6); } } }
function lightString(c, x1, y1, x2, y2, sag, lt, seed = 0) { c.strokeStyle = '#1A1A1E'; c.lineWidth = 2; c.beginPath(); c.moveTo(x1, y1); c.quadraticCurveTo((x1 + x2) / 2, (y1 + y2) / 2 + sag, x2, y2); c.stroke();
  for (let k = 1; k < 20; k++) { const u = k / 20, x = (1 - u) * (1 - u) * x1 + 2 * u * (1 - u) * (x1 + x2) / 2 + u * u * x2, y = (1 - u) * (1 - u) * y1 + 2 * u * (1 - u) * ((y1 + y2) / 2 + sag) + u * u * y2; const on = .6 + .4 * Math.sin(lt * 3 + k + seed);
    c.save(); c.globalCompositeOperation = 'lighter'; const col = ['255,210,120', '255,120,120', '140,220,255'][(k + seed) % 3]; const g = c.createRadialGradient(x, y + 6, 1, x, y + 6, 22); g.addColorStop(0, `rgba(${col},${on})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(x - 22, y - 16, 44, 44); c.restore(); circ(c, x, y + 6, 5, `rgba(${col},1)`); } }
function tram(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -420, -330, 840, 300, 40, '#F2E8C8'); fillRR(c, -420, -120, 840, 70, 0, '#E8B13A'); fillRR(c, -430, -60, 860, 30, 10, '#3A3A40');
  for (let k = 0; k < 6; k++) { fillRR(c, -380 + k * 128, -300, 110, 150, 10, '#1A2A3A'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,230,160,.35)'; c.fillRect(-376 + k * 128, -296, 102, 142); c.restore(); }
  fillRR(c, -60, -360, 120, 30, 6, '#1A1A1E'); fillRR(c, 340, -300, 60, 40, 6, '#14161B'); txt(c, o.nr || '10', 370, -272, 26, '#FFB020', 900); c.strokeStyle = '#2A2A30'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, -360); c.lineTo(-80, -520); c.lineTo(200, -560); c.stroke();
  for (const wx of [-280, 280]) { circ(c, wx, -20, 36, '#14161B'); } c.restore(); }
function piotrkowska(c, lt, o = {}) { duskSky(c, 0, 900, {}); 
  // kamienice w perspektywie po obu stronach
  for (let k = 5; k >= 0; k--) { const s = Math.pow(.72, k), fw = 440 * s, fh = 1100 * s, base = 1500 - (1 - s) * 560;
    kamienicaFacade(c, 540 - 70 - fw - (1 - s) * 10 - 470 * s + 70, base - fh, fw, fh, { col: ['#B89A7A', '#C8A888', '#A88A6A', '#D0B898', '#B0907A', '#C09878'][k], seed: k * 3, dark: .25 });
    kamienicaFacade(c, 540 + 70 + (470 * s - 70) - 0, base - fh, fw, fh, { col: ['#C8B090', '#A8886A', '#D0B898', '#B89A7A', '#C0A080', '#A89070'][k], seed: k * 5 + 1, dark: .25 }); }
  // girlandy świateł nad ulicą
  for (let k = 0; k < 5; k++) { const s = Math.pow(.78, k), y = 560 + (1 - s) * 260; lightString(c, 540 - 520 * s, y, 540 + 520 * s, y, 90 * s, lt, k); }
  // ulica, tory, śnieg
  c.fillStyle = '#3A3E48'; c.beginPath(); c.moveTo(0, 1920); c.lineTo(470, 1060); c.lineTo(610, 1060); c.lineTo(W, 1920); c.fill(); c.fillStyle = '#DDE4EE'; c.beginPath(); c.moveTo(0, 1920); c.lineTo(0, 1500); c.lineTo(470, 1060); c.lineTo(500, 1060); c.lineTo(180, 1920); c.fill(); c.beginPath(); c.moveTo(W, 1920); c.lineTo(W, 1500); c.lineTo(610, 1060); c.lineTo(580, 1060); c.lineTo(900, 1920); c.fill();
  c.strokeStyle = 'rgba(200,210,230,.5)'; c.lineWidth = 4; for (const d of [-60, 60]) { c.beginPath(); c.moveTo(540 + d * .2, 1060); c.lineTo(540 + d * 4, 1920); c.stroke(); }
  // choinka w głębi
  c.save(); c.translate(540, 1050); for (let k = 0; k < 4; k++) { c.fillStyle = '#1E4A2E'; c.beginPath(); c.moveTo(0, -260 + k * 50); c.lineTo(80 + k * 18, -150 + k * 60); c.lineTo(-80 - k * 18, -150 + k * 60); c.fill(); } for (let k = 0; k < 22; k++) circ(c, (hash(k + 5) - .5) * 160, -220 + hash(k + 6) * 220, 5, ['#FFD24A', '#FF5A5A', '#8AD0FF'][k % 3]); txt(c, '★', 0, -270, 40, '#FFD24A', 900); c.restore();
  // latarnie
  for (const [lx, ls] of [[120, 1], [960, 1], [330, .6], [750, .6]]) { c.strokeStyle = '#14161B'; c.lineWidth = 12 * ls; c.beginPath(); c.moveTo(lx, 1700 - (1 - ls) * 500); c.lineTo(lx, 1100 - (1 - ls) * 300); c.stroke(); circ(c, lx, 1090 - (1 - ls) * 300, 22 * ls, '#FFE0A0'); }
  // przechodnie
  for (let k = 0; k < 6; k++) { const px = (k * 190 + lt * (k % 2 ? 30 : -24) + 1200) % 1200 - 60, py = 1700 + (k % 3) * 40; toon(c, px, py, .17, { kind: k % 2 ? 'sasiad' : 'mama', cloth: ['#3A3A4A', '#7A2A2A', '#2A4A6A'][k % 3], t: lt + k, walk: lt * 4 + k, santa: k === 4 }); }
  if (o.tram) tram(c, 540 + (1 - clamp(o.tram)) * 900 - 300, 1560, .9, lt, {});
  snowfall(c, lt, 90, .8); night(c, .45, [{ x: 540, y: 700, r: 700, a: .7 }, { x: 120, y: 1100, r: 300, a: .8 }, { x: 960, y: 1100, r: 300, a: .8 }, { x: 540, y: 1000, r: 260, a: .8 }]); }
// wnętrze tramwaju; o.boruta (siedzi naprzeciwko), o.soot (sadza na siedzeniu), o.kuba
function tramIn(c, lt, o = {}) { c.fillStyle = '#C8C4B8'; c.fillRect(0, 0, W, H); fillRR(c, 0, 0, W, 180, 0, '#E8E4DA'); for (const lx of [200, 540, 880]) { fillRR(c, lx - 90, 60, 180, 40, 14, '#FFFBEA'); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(lx, 80, 10, lx, 80, 260); g.addColorStop(0, 'rgba(255,250,220,.4)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(lx - 260, 0, 520, 360); c.restore(); }
  // okna z przesuwającymi się światłami
  for (const [wx, ww] of [[0, 300], [780, 300]]) { c.save(); c.beginPath(); c.rect(wx, 240, ww, 620); c.clip(); c.fillStyle = '#0A1222'; c.fillRect(wx, 240, ww, 620); for (let k = 0; k < 14; k++) { const px = wx + ((hash(k + 20) * 900 - lt * 260 * (wx ? -1 : 1)) % 900 + 900) % 900 - 300; circ(c, px, 300 + hash(k + 21) * 500, 6 + hash(k) * 10, ['rgba(255,210,120,.9)', 'rgba(255,110,110,.9)', 'rgba(140,220,255,.9)'][k % 3]); } c.restore(); fillRR(c, wx, 230, ww, 14, 0, '#3A3A40'); fillRR(c, wx, 856, ww, 14, 0, '#3A3A40'); }
  // drążki
  for (const px of [300, 780]) { c.fillStyle = '#E8B13A'; c.fillRect(px - 10, 180, 20, 1500); }
  c.fillStyle = '#5A5A62'; c.fillRect(0, 1640, W, 280); for (let k = 0; k < 8; k++) c.fillRect(0, 1650 + k * 34, W, 3);
  // siedzenia
  for (const [sx, flip] of [[150, 1], [930, -1]]) { fillRR(c, sx - 140, 980, 280, 330, 30, '#2E4A7A'); fillRR(c, sx - 150, 1280, 300, 110, 24, '#3E5A8A'); for (let k = 0; k < 6; k++) { c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(sx - 120 + k * 44, 1000, 8, 280); } }
  if (o.kuba) toon(c, 230, 1880, .56, Object.assign({}, KUBAOUT, { t: lt, look: 1 }, o.kuba));
  if (o.boruta) { c.save(); c.globalAlpha = clamp(o.boruta); boruta(c, 900, 1620, .52, lt, { head: { grin: o.grin ?? .2, look: -1 } }); c.restore(); }
  if (o.soot) { c.fillStyle = 'rgba(10,8,6,.75)'; ell(c, 930, 1300, 120, 30, 'rgba(10,8,6,.7)'); for (let k = 0; k < 14; k++) circ(c, 860 + hash(k) * 150, 1240 + hash(k + 1) * 60, 6 + hash(k + 2) * 8, 'rgba(10,8,6,.7)'); for (const [hx, hy] of [[860, 1720], [990, 1760], [900, 1840]]) { ell(c, hx - 10, hy, 12, 20, 'rgba(10,8,6,.7)'); ell(c, hx + 10, hy, 12, 20, 'rgba(10,8,6,.7)'); } }
  c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 0, W, H); }
// zbliżenie szyby tramwaju z odbiciem; o.ref (0..1 odbicie Boruty), o.kuba (twarz Kuby w odbiciu)
function tramSzyba(c, lt, o = {}) { c.fillStyle = '#0A1222'; c.fillRect(0, 0, W, H); for (let k = 0; k < 26; k++) { const px = ((hash(k + 20) * 1600 + lt * 420) % 1600) - 260; const py = 300 + hash(k + 21) * 1300; c.save(); c.globalCompositeOperation = 'lighter'; const col = ['255,210,120', '255,110,110', '140,220,255'][k % 3]; const g = c.createLinearGradient(px - 120, 0, px + 20, 0); g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},.9)`); c.fillStyle = g; fillRR(c, px - 120, py, 140, 14 + hash(k) * 12, 8, g); c.restore(); }
  for (let k = 0; k < 6; k++) kamienicaFacade(c, ((k * 420 + lt * 300) % 2520) - 420, 1250, 380, 700, { seed: k, dark: .3, balcony: false });
  if (o.kuba) { c.save(); c.globalAlpha = .4; c.translate(330, 980); c.scale(1.3, 1.3); toonHead(c, Object.assign({}, KUBAOUT, { t: lt, expr: o.kexpr || 'neutral', look: 1 }), toonPal(KUBAOUT)); c.restore(); }
  if (o.ref) { c.save(); c.globalAlpha = .55 * clamp(o.ref); c.translate(760, 900); c.scale(1.05, 1.05); borutaHead(c, lt, { grin: o.grin ?? .7, glow: 1.2, look: -1 }); c.restore(); }
  c.fillStyle = 'rgba(180,210,255,.08)'; c.beginPath(); c.moveTo(0, 0); c.lineTo(300, 0); c.lineTo(0, 700); c.fill(); fillRR(c, 0, 0, W, 60, 0, '#3A3A40'); fillRR(c, 0, 1860, W, 60, 0, '#3A3A40'); c.fillStyle = 'rgba(255,255,255,.1)'; for (let k = 0; k < 12; k++) circ(c, hash(k + 70) * W, hash(k + 71) * H, 3 + hash(k) * 6, 'rgba(255,255,255,.15)'); }
// kamienica z zewnątrz (noc, śnieg, brama, lampki); o.win (okno Kuby świeci)
function kamienicaNoc(c, lt, o = {}) { duskSky(c, 0, 900, {}); kamienicaFacade(c, -40, 300, 1160, 1300, { col: '#A88A6A', seed: 11, dark: .3 });
  c.fillStyle = '#1A1210'; c.beginPath(); c.moveTo(420, 1600); c.lineTo(420, 1380); c.arc(540, 1380, 120, Math.PI, 0); c.lineTo(660, 1600); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,190,100,.25)'; c.fillRect(440, 1300, 200, 300); c.restore();
  fillRR(c, 700, 1450, 180, 60, 6, '#E8E4DA'); txt(c, 'ul. Księży Młyn', 790, 1488, 22, '#1E3A6A', 900);
  c.fillStyle = '#DDE4EE'; c.fillRect(0, 1600, W, 320); spruce(c, 140, 1620, 380, '#1E3A2A', '#EEF2F8'); for (let k = 0; k < 14; k++) circ(c, 70 + hash(k + 3) * 140, 1320 + hash(k + 4) * 280, 6, ['#FFD24A', '#FF5A5A', '#8AD0FF'][k % 3]);
  c.strokeStyle = '#14161B'; c.lineWidth = 12; c.beginPath(); c.moveTo(940, 1660); c.lineTo(940, 1200); c.stroke(); circ(c, 940, 1190, 24, '#FFE0A0');
  snowfall(c, lt, 80, .8); night(c, .4, [{ x: 940, y: 1250, r: 360, a: .85 }, { x: 540, y: 1460, r: 260, a: .8 }, { x: 540, y: 600, r: 900, a: .35 }]); }
// salon w kamienicy: piec kaflowy, choinka, wysokie okno, meblościanka, dywan, TV ze stroną; o.day, o.fam (rodzina), o.presents
function choinka(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -40, -40, 80, 60, 10, '#5A3A22'); fillRR(c, -70, 0, 140, 40, 8, '#8A2A2A');
  for (let k = 0; k < 5; k++) { const w = 330 - k * 58, yy = -80 - k * 150; c.fillStyle = k % 2 ? '#1E5A34' : '#1A4A2C'; c.beginPath(); c.moveTo(0, yy - 230); c.quadraticCurveTo(w * .4, yy - 80, w, yy); c.quadraticCurveTo(0, yy + 30, -w, yy); c.quadraticCurveTo(-w * .4, yy - 80, 0, yy - 230); c.fill(); }
  c.strokeStyle = '#E8C060'; c.lineWidth = 6; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-250 + k * 50, -120 - k * 150); c.quadraticCurveTo(0, -60 - k * 150, 250 - k * 50, -170 - k * 150); c.stroke(); }
  for (let k = 0; k < 18; k++) { const yy = -140 - hash(k + 11) * 640, half = 300 * (1 - (-yy - 80) / 900), bx = (hash(k + 12) - .5) * 1.6 * half; circ(c, bx, yy, 22, ['#D7263D', '#E8B13A', '#3E6FB0', '#C0C8D0'][k % 4]); circ(c, bx - 7, yy - 7, 6, 'rgba(255,255,255,.7)'); }
  for (let k = 0; k < 40; k++) { const yy = -120 - hash(k + 31) * 700, half = 300 * (1 - (-yy - 80) / 900), bx = (hash(k + 32) - .5) * 1.8 * half; const on = o.blink ? (Math.sin(lt * o.blink + k) > 0 ? 1 : .2) : .7 + .3 * Math.sin(lt * 2 + k); c.save(); c.globalCompositeOperation = 'lighter'; const col = ['255,210,120', '255,110,110', '140,220,255', '160,255,160'][k % 4]; const g = c.createRadialGradient(bx, yy, 1, bx, yy, 26); g.addColorStop(0, `rgba(${col},${on})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(bx - 26, yy - 26, 52, 52); c.restore(); }
  c.save(); c.translate(0, -1000); c.fillStyle = '#FFD24A'; c.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? 26 : 62; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.fill(); c.restore();
  if (o.presents) for (const [px, pw, ph, col] of [[-200, 140, 110, '#D7263D'], [-40, 120, 90, '#3E6FB0'], [130, 160, 120, '#2E7A4A']]) { fillRR(c, px, 40 - ph, pw, ph, 6, col); c.fillStyle = '#E8C060'; c.fillRect(px + pw / 2 - 8, 40 - ph, 16, ph); c.fillRect(px, 40 - ph / 2 - 8, pw, 16); }
  c.restore(); }
function piecKaflowy(c, x, y, w, h) { fillRR(c, x, y, w, h, 6, '#E8E4D8'); for (let r = 0; r < h / 80; r++) for (let q = 0; q < w / 80; q++) { fillRR(c, x + 6 + q * 80, y + 6 + r * 80, 70, 70, 6, (r + q) % 2 ? '#DCD6C6' : '#E8E2D2'); c.strokeStyle = 'rgba(46,90,74,.5)'; c.lineWidth = 3; c.beginPath(); c.arc(x + 41 + q * 80, y + 41 + r * 80, 18, 0, 7); c.stroke(); } fillRR(c, x - 16, y - 30, w + 32, 34, 6, '#C8C0AE'); fillRR(c, x + w / 2 - 60, y + h - 200, 120, 90, 6, '#3A3A40'); }
function salon(c, lt, o = {}) { const day = o.day; c.fillStyle = day ? '#E8D8B8' : '#C8A878'; c.fillRect(0, 0, W, 1500); c.fillStyle = 'rgba(120,60,40,.1)'; for (let k = 0; k < 14; k++) for (let r = 0; r < 18; r++) if ((k + r) % 2) txt(c, '❦', 40 + k * 80, 60 + r * 84, 26, 'rgba(120,60,40,.12)', 400);
  // sztukateria
  fillRR(c, 0, 0, W, 60, 0, '#F2EAD8'); fillRR(c, 0, 60, W, 12, 0, '#D8CCB0');
  // wysokie okno
  fillRR(c, 380, 180, 360, 760, 6, '#F2EEE4'); const g = c.createLinearGradient(0, 200, 0, 920); if (day) { g.addColorStop(0, '#B8CCE4'); g.addColorStop(1, '#F2F4F8'); } else { g.addColorStop(0, '#0A1022'); g.addColorStop(1, '#2A2A4A'); } c.fillStyle = g; c.fillRect(400, 200, 320, 720); c.save(); c.beginPath(); c.rect(400, 200, 320, 720); c.clip(); kamienicaFacade(c, 380, 520, 400, 700, { col: '#8A7A6A', seed: 21, dark: day ? 2 : .3, balcony: false }); snowfallBox(c, lt, 400, 200, 320, 720, 26); c.restore(); c.fillStyle = '#F2EEE4'; c.fillRect(554, 200, 12, 720); c.fillRect(400, 520, 320, 12);
  lightString(c, 400, 210, 720, 210, 40, lt, 2); fillRR(c, 360, 930, 400, 30, 4, '#F2EEE4');
  for (const sx of [330, 740]) { c.fillStyle = '#8A2A3A'; c.beginPath(); c.moveTo(sx, 160); c.quadraticCurveTo(sx + (sx < 500 ? 40 : -40), 600, sx + (sx < 500 ? -10 : 10), 980); c.lineTo(sx + (sx < 500 ? 60 : -60), 980); c.quadraticCurveTo(sx + (sx < 500 ? 80 : -80), 560, sx + (sx < 500 ? 60 : -60), 160); c.fill(); }
  // piec kaflowy z lewej
  piecKaflowy(c, 30, 520, 260, 980);
  // meblościanka z TV po prawej
  fillRR(c, 790, 420, 290, 1080, 6, '#6A4428'); for (let k = 0; k < 3; k++) fillRR(c, 806, 440 + k * 200, 258, 180, 4, k === 1 ? '#3A2418' : '#5A3820'); fillRR(c, 820, 880, 230, 150, 6, '#14161B'); siteScreen(c, 830, 890, 210, 130, lt);
  for (let k = 0; k < 6; k++) fillRR(c, 820 + k * 38, 470, 28, 120 - (k % 3) * 20, 3, ['#8A2A2A', '#2A4A6A', '#C8A040', '#3A6A3A'][k % 4]); circ(c, 930, 700, 40, '#E8E0C8'); circ(c, 930, 700, 34, '#C8C0A8');
  // kalendarz adwentowy
  fillRR(c, 820, 1080, 230, 160, 6, '#8A1A2A'); for (let k = 0; k < 12; k++) fillRR(c, 832 + (k % 4) * 54, 1092 + Math.floor(k / 4) * 48, 46, 40, 4, k < 6 ? '#E8C060' : '#C8303E'); 
  // podłoga, dywan
  c.fillStyle = day ? '#9A6A40' : '#7A5232'; c.fillRect(0, 1500, W, 420); for (let k = 0; k < 24; k++) { c.fillStyle = k % 2 ? 'rgba(0,0,0,.08)' : 'rgba(255,255,255,.05)'; c.fillRect(k * 46, 1500, 4, 420); }
  c.save(); c.translate(540, 1720); c.scale(1, .32); circ(c, 0, 0, 480, '#8A1E2A'); circ(c, 0, 0, 420, '#C8A060'); circ(c, 0, 0, 360, '#8A1E2A'); for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; circ(c, Math.cos(a) * 250, Math.sin(a) * 250, 30, '#E8D8B0'); } c.restore();
  choinka(c, 560, 1560, .62, lt, { presents: o.presents, blink: o.blink });
  if (o.fam) { toon(c, 300, 1800, .42, Object.assign({}, MAMAX, { t: lt, look: 1, arms: o.fam.mamaArms || 'down', talk: o.fam.talk === 'mama' })); toon(c, 820, 1830, .42, Object.assign({}, TATAX, { t: lt, look: -1, santa: true, arms: 'up', talk: o.fam.talk === 'tata' })); toon(c, 680, 1880, .32, Object.assign({}, OLAX, { t: lt, look: -1, expr: o.fam.ola || 'smile' })); if (o.fam.kuba !== false) toon(c, 180, 1880, .4, Object.assign({}, KUBAX, { t: lt, look: 1, expr: o.fam.kuba || 'smile', arms: o.fam.kubaArms })); }
  if (!day) night(c, o.dark ?? .3, [{ x: 560, y: 1200, r: 600, a: .9 }, { x: 160, y: 1000, r: 400, a: .5 }, { x: 930, y: 950, r: 220, a: .7 }]); }
// lodówka z listem do Mikołaja; o.dop 0..1 (dopisek pojawia się)
function lodowka(c, lt, o = {}) { c.fillStyle = '#E8DCC0'; c.fillRect(0, 0, W, H); for (let r = 0; r < 20; r++) for (let q = 0; q < 12; q++) fillRR(c, q * 92 + (r % 2) * 46, r * 100, 88, 96, 4, (r + q) % 3 ? '#F2EEE4' : '#E8E0D0');
  fillRR(c, 120, 80, 840, 1840, 40, '#F4F4F2'); c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(900, 80, 60, 1840); fillRR(c, 880, 300, 30, 400, 12, '#C8CCD2');
  // magnesy
  for (const [mx, my, col, t] of [[220, 180, '#D7263D', '★'], [760, 220, '#2E7A4A', '❄'], [250, 1500, '#E8B13A', '♥'], [780, 1560, '#3E6FB0', 'Ł']]) { circ(c, mx, my, 40, col); txt(c, t, mx, my + 2, 40, '#FFFFFF', 900); }
  // rysunek dziecka
  c.save(); c.translate(640, 1380); c.rotate(.06); fillRR(c, -150, -120, 300, 240, 4, '#FFFFFF'); circ(c, 0, -30, 40, '#FFD24A'); for (let k = 0; k < 3; k++) toon(c, -80 + k * 80, 100, .12, { kind: k === 1 ? 'mama' : 'kuba', t: 0 }); c.restore();
  // list
  c.save(); c.translate(500, 760); c.rotate(-.03); fillRR(c, -330, -460, 660, 920, 6, '#FFFDF4'); c.strokeStyle = 'rgba(80,120,200,.3)'; c.lineWidth = 2; for (let k = 0; k < 18; k++) { c.beginPath(); c.moveTo(-300, -380 + k * 48); c.lineTo(300, -380 + k * 48); c.stroke(); }
  c.font = 'italic 700 40px "Comic Sans MS", cursive'; c.textAlign = 'left'; c.fillStyle = '#2A4A9A'; ['Kochany Mikołaju!', 'Byłem grzeczny.', 'Proszę o:', '– nowy telefon', '– klocki dla Oli', 'Kuba'].forEach((l, i) => c.fillText(l, -280, -330 + i * 72 + (i === 5 ? 60 : 0)));
  const d = clamp(o.dop || 0); if (d > 0) { c.save(); c.globalAlpha = 1; c.font = 'italic 800 46px Georgia, serif'; c.fillStyle = '#7A0A0A'; const lines = ['Dukat za duszę.', 'Umowa stoi.', '– B.']; let n = Math.floor(d * 32); lines.forEach((l, i) => { const k = Math.max(0, Math.min(l.length, n)); n -= l.length; c.fillText(l.slice(0, k), -280, 200 + i * 76); }); c.restore(); }
  dukat(c, -250, -470, .55, lt, 0); c.restore(); }
// pokój Kuby nocą, okno na podwórko-studnię
function pokojKuby(c, lt, o = {}) { c.fillStyle = '#2E3A5A'; c.fillRect(0, 0, W, 1500); fillRR(c, 0, 0, W, 50, 0, '#3A4668');
  fillRR(c, 560, 220, 420, 700, 6, '#E8E4DA'); c.save(); c.beginPath(); c.rect(580, 240, 380, 660); c.clip(); podworko(c, lt, { mini: true, off: o.off, bor: o.bor }); c.restore(); c.fillStyle = '#E8E4DA'; c.fillRect(764, 240, 12, 660);
  // plakat, półka, biurko z lampką
  fillRR(c, 120, 260, 280, 380, 4, '#14161D'); tram(c, 260, 470, .28, lt, {}); txt(c, 'ŁÓDŹ', 260, 340, 64, '#FFD24A', 900);
  fillRR(c, 80, 900, 420, 30, 4, '#6A4428'); for (let k = 0; k < 7; k++) fillRR(c, 100 + k * 50, 790 + (k % 2) * 20, 36, 110 - (k % 2) * 20, 3, ['#3E6FB0', '#D7263D', '#E8B13A', '#2E7A4A'][k % 4]);
  // łóżko
  fillRR(c, 40, 1180, 640, 300, 30, '#5A3A22'); fillRR(c, 60, 1120, 600, 220, 40, '#3E6FB0'); fillRR(c, 80, 1090, 200, 110, 40, '#F2EEE4');
  if (o.kuba) { c.save(); c.translate(200, 1130); c.scale(.42, .42); toonHead(c, Object.assign({}, KUBAX, { t: lt, expr: o.kuba, look: 1 }), toonPal(KUBAX)); c.restore(); }
  // zegar
  fillRR(c, 820, 1100, 200, 90, 14, '#14161B'); txt(c, o.time || '23:59', 920, 1148, 48, '#FF3B47', 900);
  c.fillStyle = '#5A4A3A'; c.fillRect(0, 1500, W, 420); night(c, .55, [{ x: 770, y: 560, r: 420, a: .6 }, { x: 920, y: 1150, r: 160, a: .7 }]); }
// podwórko-studnia: cztery ściany okien w perspektywie, latarnia, Boruta; o.off 0..1 (gasną okna), o.bor 0..1
function podworko(c, lt, o = {}) { c.fillStyle = '#0A0E1A'; c.fillRect(0, 0, W, H); const off = clamp(o.off || 0);
  const walls = [[[0, 0], [300, 400], [300, 1500], [0, 1920]], [[W, 0], [780, 400], [780, 1500], [W, 1920]]];
  for (const pts of walls) { c.save(); c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.clip(); bricks(c, 0, 0, W, H); c.fillStyle = 'rgba(10,12,24,.45)'; c.fillRect(0, 0, W, H); c.restore(); }
  bricks(c, 300, 400, 480, 1100); c.fillStyle = 'rgba(10,12,24,.4)'; c.fillRect(300, 400, 480, 1100);
  let idx = 0; const win = (x, y, w, h) => { const on = hash(idx * 7 + 3) > .25 && hash(idx * 3 + 1) > off; idx++; fillRR(c, x, y, w, h, 3, on ? '#FFD890' : '#141826'); if (on) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,200,120,.25)'; c.fillRect(x - 10, y - 10, w + 20, h + 20); c.restore(); } };
  for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) win(340 + q * 150, 450 + r * 250, 80, 140);
  for (let r = 0; r < 5; r++) for (const side of [-1, 1]) for (let q = 0; q < 2; q++) { const u = (q + .5) / 2.2, x = side < 0 ? 30 + u * 240 : 1050 - u * 240 - 60, y0 = 40 * (1 - u) + 420 * u + r * (360 - u * 100) * (1 - u * .1); win(x, y0, 60 - u * 10, 160 - u * 50); }
  // podwórko: śnieg, trzepak, latarnia
  c.fillStyle = '#C8D0DC'; c.beginPath(); c.moveTo(0, 1920); c.lineTo(300, 1500); c.lineTo(780, 1500); c.lineTo(W, 1920); c.fill();
  c.strokeStyle = '#2A2E38'; c.lineWidth = 10; c.beginPath(); c.moveTo(380, 1640); c.lineTo(380, 1500); c.lineTo(600, 1500); c.lineTo(600, 1640); c.stroke();
  c.strokeStyle = '#14161B'; c.lineWidth = 12; c.beginPath(); c.moveTo(700, 1760); c.lineTo(700, 1420); c.stroke(); circ(c, 700, 1410, 22, '#FFE0A0');
  if (o.bor) { c.save(); c.globalAlpha = clamp(o.bor); boruta(c, 700, 1790, .18, lt, { head: { grin: .8, look: 0 } }); c.restore(); }
  if (o.coinFall != null) { const p = clamp(o.coinFall); dukat(c, 560 + p * 40, 600 + p * p * 1150, .5, lt, 1); }
  if (!o.mini) snowfall(c, lt, 70, .7); night(c, .35 + off * .3, [{ x: 700, y: 1500, r: 380, a: .9 }]); }
// klatka schodowa w kamienicy: drewniana poręcz, lamperia, kafle, okno; o.shadow 0..1 (cień z rogami), o.prints
function klatkaK(c, lt, o = {}) { c.fillStyle = '#D8CCA8'; c.fillRect(0, 0, W, H); fillRR(c, 0, 900, W, 1020, 0, '#2E5A4A'); fillRR(c, 0, 890, W, 14, 0, '#1E3A30');
  // okno na półpiętrze
  fillRR(c, 380, 160, 320, 520, 6, '#E8E4DA'); c.fillStyle = '#0A1022'; c.fillRect(400, 180, 280, 480); snowfallBox(c, lt, 400, 180, 280, 480, 14); c.fillStyle = '#E8E4DA'; c.fillRect(534, 180, 12, 480);
  // schody w górę z poręczą
  for (let k = 0; k < 10; k++) { const sx = 60 + k * 90, sy = 1820 - k * 80; fillRR(c, sx, sy, 300, 26, 2, '#8A7A6A'); fillRR(c, sx, sy + 26, 300, 54, 2, '#6A5A4A'); }
  c.strokeStyle = '#4A2E1A'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(120, 1660); c.lineTo(1000, 900); c.stroke(); c.lineWidth = 8; for (let k = 0; k < 10; k++) { const bx = 160 + k * 88, by = 1625 - k * 76; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx, by + 120); c.stroke(); }
  // lampa
  c.strokeStyle = '#1A1A1A'; c.lineWidth = 3; c.beginPath(); c.moveTo(860, 0); c.lineTo(860, 300); c.stroke(); fillRR(c, 820, 300, 80, 60, 20, '#E8E4DA'); const fl = o.flicker ? (Math.sin(lt * 37) > .3 ? 1 : .3) : 1; circ(c, 860, 350, 18, `rgba(255,230,160,${fl})`);
  // drzwi mieszkania z numerem
  fillRR(c, 40, 700, 280, 560, 6, '#5A3A22'); fillRR(c, 60, 720, 240, 520, 4, '#6A4428'); circ(c, 270, 1000, 12, '#C8A040'); fillRR(c, 150, 770, 60, 40, 4, '#C8A040'); txt(c, '7', 180, 792, 30, '#3A2414', 900);
  if (o.prints) for (let k = 0; k < 6; k++) { const px = 380 + k * 100, py = 1760 - k * 80; ell(c, px - 10, py, 12, 18, 'rgba(20,14,10,.7)'); ell(c, px + 10, py, 12, 18, 'rgba(20,14,10,.7)'); }
  if (o.shadow) { c.save(); c.globalAlpha = .7 * clamp(o.shadow); c.fillStyle = '#0A0806'; c.translate(700 - clamp(o.shadow) * 200, 760); c.scale(1.4, 1.4); c.beginPath(); c.ellipse(0, 0, 90, 110, 0, 0, 7); c.fill(); for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 50, -80); c.quadraticCurveTo(sx * 120, -150, sx * 110, -230); c.quadraticCurveTo(sx * 90, -150, sx * 30, -100); c.fill(); } c.beginPath(); c.moveTo(-100, 80); c.lineTo(-200, 600); c.lineTo(200, 600); c.lineTo(100, 80); c.fill(); c.restore(); }
  night(c, o.dark ?? .4, [{ x: 860, y: 360, r: 520 * fl, a: .85 }, { x: 540, y: 420, r: 300, a: .4 }]); }
// przedpokój od środka: drzwi z wizjerem i łańcuchem, wieszak z kurtkami i czapką Mikołaja; o.knock, o.bub
function przedpokojK(c, lt, o = {}) { const kn = o.knock ? Math.sin(lt * 60) * o.knock * 5 : 0; c.fillStyle = '#B89A7A'; c.fillRect(0, 0, W, H); for (let k = 0; k < 30; k++) c.fillStyle = 'rgba(0,0,0,.03)';
  c.fillStyle = '#7A5232'; c.fillRect(0, 1560, W, 360);
  fillRR(c, 290, 330, 500, 1240, 6, '#3A2414'); c.save(); c.translate(kn, 0); fillRR(c, 310, 350, 460, 1210, 4, '#6A4428'); for (const [py, ph] of [[400, 460], [900, 600]]) { c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 6; rr(c, 360, py, 360, ph, 6); c.stroke(); }
  circ(c, 540, 640, 16, '#C8A040'); circ(c, 540, 640, 7, '#14161B'); fillRR(c, 680, 960, 60, 140, 10, '#C8A040'); fillRR(c, 620, 1010, 110, 24, 10, '#D8B050'); kChain(c, 700, 860, 800, 870, 20, lt); c.restore();
  // wieszak
  fillRR(c, 860, 400, 180, 26, 4, '#5A3A22'); for (const [hx, col] of [[890, '#2E4A7A'], [960, '#7A1A2E'], [1020, '#3A3A40']]) { c.fillStyle = col; c.beginPath(); c.moveTo(hx, 426); c.quadraticCurveTo(hx - 50, 520, hx - 40, 860); c.lineTo(hx + 40, 860); c.quadraticCurveTo(hx + 50, 520, hx, 426); c.fill(); }
  c.save(); c.translate(150, 520); c.scale(.4, .4); santaHat(c, lt); c.restore(); fillRR(c, 80, 560, 140, 20, 4, '#5A3A22');
  // buty i wycieraczka
  for (const [bx, col] of [[120, '#14161B'], [210, '#7A2A2A'], [880, '#3A2A20']]) { c.fillStyle = col; c.beginPath(); c.ellipse(bx, 1640, 50, 20, 0, 0, 7); c.fill(); }
  c.save(); c.globalCompositeOperation = 'lighter'; const ug = c.createLinearGradient(0, 1560, 0, 1700); ug.addColorStop(0, 'rgba(255,220,150,.5)'); ug.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = ug; c.fillRect(310, 1560, 460, 140); c.restore();
  if (o.feet) { c.fillStyle = 'rgba(0,0,0,.85)'; for (const fx of [450, 620]) fillRR(c, fx, 1560, 70, 24, 6, 'rgba(0,0,0,.85)'); }
  if (o.kuba) toon(c, o.kuba.x ?? 900, 1860, .55, Object.assign({}, KUBAX, { t: lt, look: -1 }, o.kuba));
  night(c, o.dark ?? .5, [{ x: 540, y: 1600, r: 420, a: .7 }, { x: 540, y: 640, r: 160, a: .5 }]); }
// widok przez wizjer: rybie oko z Borutą
function wizjerB(c, lt, o = {}) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.save(); c.beginPath(); c.arc(540, 960, 470, 0, 7); c.clip(); c.translate(540, 960); c.scale(1.1, 1.1); c.translate(-540, -960); klatkaK(c, lt, { dark: .35, flicker: 1 });
  const k = clamp(o.k ?? 1); c.save(); c.translate(540, 1000 - (1 - k) * 100); c.scale(1.4 + k * .9, 1.4 + k * .9); borutaHead(c, lt, { grin: o.grin ?? .8, glow: 1.4, look: 0 }); c.restore(); c.restore();
  const vg = c.createRadialGradient(540, 960, 200, 540, 960, 480); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.95)'); c.fillStyle = vg; c.fillRect(0, 0, W, H); c.strokeStyle = '#1A1A1A'; c.lineWidth = 30; c.beginPath(); c.arc(540, 960, 480, 0, 7); c.stroke(); }
// prezent: pudełko z dukatem i kartką; o.open 0..1
function prezentClose(c, lt, o = {}) { c.fillStyle = '#7A5232'; c.fillRect(0, 0, W, H); for (let k = 0; k < 24; k++) { c.fillStyle = k % 2 ? 'rgba(0,0,0,.08)' : 'rgba(255,255,255,.05)'; c.fillRect(k * 46, 0, 4, H); }
  const op = eout(clamp(o.open || 0)); fillRR(c, 190, 900, 700, 560, 14, '#D7263D'); c.fillStyle = '#E8C060'; c.fillRect(510, 900, 60, 560); fillRR(c, 210, 920, 660, 120, 10, 'rgba(0,0,0,.2)');
  if (op > .3) { fillRR(c, 240, 940, 600, 300, 6, '#F2EAD8'); dukat(c, 420, 1060, 1.3, lt, 1); c.save(); c.translate(680, 1080); c.rotate(.05); fillRR(c, -140, -110, 280, 220, 4, '#FFFDF4'); c.font = 'italic 800 34px Georgia, serif'; c.textAlign = 'center'; c.fillStyle = '#7A0A0A'; c.fillText('Odsetki', 0, -40); c.fillText('odbiorę', 0, 6); c.fillText('w Wigilię.', 0, 52); c.restore(); }
  c.save(); c.translate(190 - op * 120, 820 - op * 500); c.rotate(-op * .7); fillRR(c, 0, 0, 720, 120, 14, '#C01E30'); c.fillStyle = '#E8C060'; c.fillRect(330, 0, 60, 120); c.beginPath(); c.ellipse(320, -10, 90, 50, -.3, 0, 7); c.ellipse(400, -10, 90, 50, .3, 0, 7); c.fill(); c.restore();
  if (op < .3) { fillRR(c, 380, 1300, 320, 90, 8, '#FFFDF4'); txt(c, 'Od Mikołaja', 540, 1348, 36, '#7A0A0A', 900); }
  const g = c.createRadialGradient(540, 1100, 100, 540, 1100, 900); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
// bombka: zbliżenie z odbiciem pokoju (Kuba i Boruta za nim)
function bombka(c, lt, o = {}) { c.fillStyle = '#0E2A1A'; c.fillRect(0, 0, W, H); for (let k = 0; k < 40; k++) { c.strokeStyle = '#1E5A34'; c.lineWidth = 10; c.beginPath(); const x = hash(k + 3) * W, y = hash(k + 4) * H; c.moveTo(x, y); c.lineTo(x + 120, y + 60); c.stroke(); }
  for (let k = 0; k < 18; k++) { const x = hash(k + 13) * W, y = hash(k + 14) * H; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y, 2, x, y, 60); g.addColorStop(0, 'rgba(255,210,120,.8)'); g.addColorStop(1, 'rgba(255,210,120,0)'); c.fillStyle = g; c.fillRect(x - 60, y - 60, 120, 120); c.restore(); }
  fillRR(c, 500, 380, 80, 70, 10, '#C8A040'); c.strokeStyle = '#C8A040'; c.lineWidth = 6; c.beginPath(); c.arc(540, 360, 26, Math.PI, 0); c.stroke();
  c.save(); c.beginPath(); c.arc(540, 900, 460, 0, 7); c.clip(); const bg = c.createRadialGradient(400, 760, 40, 540, 900, 480); bg.addColorStop(0, '#E8506A'); bg.addColorStop(.5, '#B01A30'); bg.addColorStop(1, '#3A0610'); c.fillStyle = bg; c.fillRect(0, 0, W, H);
  // odbicie: zniekształcony pokój
  c.save(); c.globalAlpha = .55; c.translate(540, 900); c.scale(.55, .55); c.translate(-540, -1000); salon(c, lt, { dark: .2 }); c.restore();
  c.save(); c.globalAlpha = .8; c.translate(480, 1060); c.scale(.5, .5); toonHead(c, Object.assign({}, KUBAX, { t: lt, expr: 'fear', look: 0 }), toonPal(KUBAX)); c.restore();
  const b = clamp(o.bor || 0); if (b > 0) { c.save(); c.globalAlpha = .85 * b; c.translate(690, 820); c.scale(.46 + b * .1, .46 + b * .1); borutaHead(c, lt, { grin: 1, glow: 1.6 }); c.restore(); }
  c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(380, 720, 90, 160, -.6, 0, 7); c.fill(); c.restore(); }
// karta postaci
function kartaBor(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A3A'; c.shadowBlur = 26; txt(c, 'BORUTA', 540, 330, 120, '#FFFFFF', 900); c.restore(); txt(c, 'diabeł z zamku w Łęczycy', 540, 418, 32, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(540, 900); c.scale(.7, .7); c.translate(-540, -960); zamek(c, lt, { lit: 1 }); c.restore();
  c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); boruta(c, 560, 1900, .62, lt, { head: { grin: .55 } }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'GDZIE MIESZKA: lochy zamku', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'CZEGO NIE ZNOSI: gdy ktoś rusza jego skarb', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }

// ===================== POŁUDNICA =====================
function sierp(c, x, y, s = 1, rot = 0) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  fillRR(c, -14, 0, 28, 150, 10, '#6A4A2A'); c.strokeStyle = 'rgba(30,16,6,.5)'; c.lineWidth = 3; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-10, 20 + k * 26); c.lineTo(10, 30 + k * 26); c.stroke(); }
  fillRR(c, -18, -12, 36, 20, 6, '#3A3A3E');
  const bg = c.createLinearGradient(0, -260, 160, 0); bg.addColorStop(0, '#E8ECF0'); bg.addColorStop(.5, '#9AA2AA'); bg.addColorStop(1, '#4A4E56'); c.fillStyle = bg;
  c.beginPath(); c.moveTo(-6, -4); c.quadraticCurveTo(-30, -150, 60, -250); c.quadraticCurveTo(170, -330, 250, -230); c.quadraticCurveTo(160, -290, 90, -220); c.quadraticCurveTo(20, -150, 12, -4); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 3; c.beginPath(); c.moveTo(90, -224); c.quadraticCurveTo(160, -286, 240, -234); c.stroke();
  c.fillStyle = 'rgba(120,30,20,.55)'; for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(30 + k * 40, -190 - k * 18, 6 + k, 0, 7); c.fill(); } c.restore(); }

function klos(c, x, y, s, rot, col = '#E2B850') { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.strokeStyle = '#B8902E'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 60); c.stroke();
  c.fillStyle = col; for (let k = 0; k < 6; k++) { for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 6, -k * 12, 5, 9, sx * .4, 0, 7); c.fill(); } } c.strokeStyle = col; c.lineWidth = 1.5; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(0, -k * 12 - 6); c.lineTo((k % 2 ? 12 : -12), -k * 12 - 40); c.stroke(); } c.restore(); }

function chaber(c, x, y, r = 14) { c.fillStyle = '#3A6AE0'; for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283; c.beginPath(); c.ellipse(x + Math.cos(a) * r * .6, y + Math.sin(a) * r * .6, r * .5, r * .25, a, 0, 7); c.fill(); } circ(c, x, y, r * .3, '#1A2A80'); }
function mak(c, x, y, r = 16) { c.fillStyle = '#D8202A'; for (let k = 0; k < 4; k++) { const a = k / 4 * 6.283 + .4; c.beginPath(); c.arc(x + Math.cos(a) * r * .4, y + Math.sin(a) * r * .4, r * .7, 0, 7); c.fill(); } circ(c, x, y, r * .3, '#1A0A0A'); }

function poludnicaHead(c, t, o = {}) { const sm = o.smile ?? .4, gl = o.glow ?? 1, lk = o.look || 0, op = o.open || 0, wind = Math.sin(t * 1.3);
  if (!o.noHair) poludnicaHair(c, t, wind); if (o.hairOnly) return;
  function poludnicaHair(c, t, wind) { for (let k = 0; k < 26; k++) { const u = k / 25 - .5, ph = t * 2 + k * .7; const hg = c.createLinearGradient(0, -150, 0, 700); hg.addColorStop(0, '#F2EAD0'); hg.addColorStop(1, 'rgba(220,206,170,0)'); c.strokeStyle = hg; c.lineWidth = 16 - Math.abs(u) * 8;
    c.beginPath(); c.moveTo(u * 200, -120); c.bezierCurveTo(u * 300 + Math.sin(ph) * 30, 160, u * 380 + Math.sin(ph + 1) * 50 + wind * 30, 420, u * 420 + Math.sin(ph + 2) * 70 + wind * 50, 700); c.stroke(); } }
  // szyja
  fillRR(c, -40, 150, 80, 120, 20, '#C8C2B2');
  // twarz: pociągła, trupio blada
  const fg = c.createRadialGradient(-20, -40, 20, 0, 20, 220); fg.addColorStop(0, '#F4F0E6'); fg.addColorStop(.6, '#D2CCBE'); fg.addColorStop(1, '#8E887A'); c.fillStyle = fg;
  c.beginPath(); c.moveTo(-96, -110); c.quadraticCurveTo(-112, 30, -80, 120); c.quadraticCurveTo(-40, 196, 0, 204); c.quadraticCurveTo(40, 196, 80, 120); c.quadraticCurveTo(112, 30, 96, -110); c.quadraticCurveTo(0, -150, -96, -110); c.fill(); c.strokeStyle = 'rgba(70,64,54,.7)'; c.lineWidth = 5; c.stroke();
  // zapadnięte policzki, cienie
  for (const sx of [-1, 1]) { const g2 = c.createRadialGradient(sx * 58, 70, 4, sx * 58, 70, 60); g2.addColorStop(0, 'rgba(70,70,60,.4)'); g2.addColorStop(1, 'rgba(70,70,60,0)'); c.fillStyle = g2; c.fillRect(sx * 58 - 60, 10, 120, 120); }
  // grzywka / włosy z przodu
  c.fillStyle = '#EDE4C8'; c.beginPath(); c.moveTo(-110, -60); c.quadraticCurveTo(-120, -170, 0, -168); c.quadraticCurveTo(120, -170, 110, -60); c.quadraticCurveTo(70, -120, 0, -118); c.quadraticCurveTo(-70, -120, -110, -60); c.fill();
  for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 96, -90); c.quadraticCurveTo(sx * 130, 60, sx * 112, 260); c.lineTo(sx * 88, 250); c.quadraticCurveTo(sx * 104, 60, sx * 84, -70); c.closePath(); c.fill(); }
  // oczodoły i białe, świecące oczy bez źrenic
  for (const sx of [-1, 1]) { const ex = sx * 42, ey = -18;
    const sg = c.createRadialGradient(ex, ey, 4, ex, ey, 52); sg.addColorStop(0, 'rgba(30,30,26,.9)'); sg.addColorStop(1, 'rgba(60,60,50,0)'); c.fillStyle = sg; c.beginPath(); c.ellipse(ex, ey, 52, 40, 0, 0, 7); c.fill();
    c.fillStyle = '#FFFFF4'; c.beginPath(); c.ellipse(ex + lk * 3, ey, 22, 14 + op * 4, 0, 0, 7); c.fill();
    if (o.pupil) circ(c, ex + lk * 8, ey, 3, '#202020');
    c.save(); c.globalCompositeOperation = 'lighter'; const hg = c.createRadialGradient(ex, ey, 2, ex, ey, 70); hg.addColorStop(0, `rgba(255,250,200,${.3 * gl})`); hg.addColorStop(1, 'rgba(255,240,180,0)'); c.fillStyle = hg; c.fillRect(ex - 70, ey - 70, 140, 140); c.restore(); }
  // wąski nos
  c.strokeStyle = 'rgba(90,86,76,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-4, -10); c.quadraticCurveTo(-10, 40, -14, 56); c.quadraticCurveTo(0, 64, 12, 56); c.stroke();
  // usta: wąski, za szeroki uśmiech / otwarte
  c.save(); c.translate(0, 112);
  if (op > .3) { c.fillStyle = '#1A1010'; c.beginPath(); c.ellipse(0, 6, 26 + op * 10, 20 + op * 46, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.08)'; c.beginPath(); c.ellipse(0, -6, 16, 8, 0, 0, 7); c.fill(); }
  else { const mw = 40 + sm * 50; c.fillStyle = '#2A1414'; c.beginPath(); c.moveTo(-mw, -6 - sm * 14); c.quadraticCurveTo(0, 18 + sm * 22, mw, -6 - sm * 14); c.quadraticCurveTo(0, 4 + sm * 6, -mw, -6 - sm * 14); c.fill();
    if (sm > .5) { c.fillStyle = '#E8E2CC'; for (let k = -5; k <= 5; k++) { const x = k * mw / 6.5; c.fillRect(x - 4, 2 + (1 - (k / 6) ** 2) * 6, 8, 6 + sm * 4); } }
    c.strokeStyle = 'rgba(60,50,40,.5)'; c.lineWidth = 2; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * mw, -6 - sm * 14); c.lineTo(sx * (mw + 10), -16 - sm * 16); c.stroke(); } }
  c.restore();
  // pęknięcia skóry
  c.strokeStyle = 'rgba(80,76,66,.45)'; c.lineWidth = 2; c.beginPath(); c.moveTo(60, -70); c.lineTo(74, -40); c.lineTo(66, -20); c.moveTo(-70, 60); c.lineTo(-60, 90); c.stroke();
  // wianek: kłosy, chabry, maki
  for (let k = 0; k < 13; k++) { const a = Math.PI + k / 12 * Math.PI, x = Math.cos(a) * 128, y = -112 + Math.sin(a) * 52; klos(c, x, y, 1.1, (a - Math.PI * 1.5) * .9); }
  for (let k = 0; k < 7; k++) { const a = Math.PI + (k + .5) / 7 * Math.PI, x = Math.cos(a) * 124, y = -110 + Math.sin(a) * 50; if (k % 2) mak(c, x, y, 20); else chaber(c, x, y, 20); }
}

function poludnica(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); const fl = Math.sin(t * 1.6) * 14, sw = Math.sin(t * 1.1);
  // poświata upału
  c.save(); c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(0, -900, 60, 0, -900, 900); gg.addColorStop(0, 'rgba(255,250,210,.22)'); gg.addColorStop(1, 'rgba(255,240,180,0)'); c.fillStyle = gg; c.fillRect(-900, -1900, 1800, 1900); c.restore();
  ell(c, 0, 0, 200, 22, 'rgba(0,0,0,.25)');
  c.translate(0, -40 - fl);
  c.save(); c.translate(0, -1770); c.scale(1.05, 1.05); poludnicaHead(c, t, { hairOnly: true }); c.restore();
  // suknia: długa lniana koszula, postrzępiony dół
  const dg = c.createLinearGradient(-300, 0, 300, 0); dg.addColorStop(0, '#CFC9B8'); dg.addColorStop(.45, '#F6F2E8'); dg.addColorStop(1, '#BDB6A2'); c.fillStyle = dg;
  c.beginPath(); c.moveTo(-120, -1500); c.quadraticCurveTo(-200, -900, -300 + sw * 20, -30);
  for (let k = 0; k <= 12; k++) { const xx = -300 + k * 50 + sw * 20, yy = (k % 2 ? 40 : -10) + Math.sin(t * 3 + k) * 12; c.lineTo(xx, yy); }
  c.quadraticCurveTo(200, -900, 120, -1500); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(120,110,90,.3)'; c.lineWidth = 5; for (let k = -3; k <= 3; k++) { c.beginPath(); c.moveTo(k * 26, -1400); c.quadraticCurveTo(k * 60 + sw * 10, -700, k * 90 + sw * 20, -20); c.stroke(); }
  // czerwony haft u dołu i pasek
  c.fillStyle = '#B81E28'; for (let k = 0; k < 12; k++) { const xx = -260 + k * 46 + sw * 18; c.beginPath(); c.moveTo(xx, -110); c.lineTo(xx + 14, -136); c.lineTo(xx + 28, -110); c.lineTo(xx + 14, -84); c.closePath(); c.fill(); }
  fillRR(c, -140, -1080, 280, 30, 10, '#B81E28'); for (let k = 0; k < 7; k++) circ(c, -120 + k * 40, -1065, 6, '#E8C040');
  // rękawy i ręce
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 140, -1440); c.rotate(sx > 0 ? (o.raise ? -1.9 : -.25) : .3);
    c.fillStyle = '#ECE6D6'; c.beginPath(); c.moveTo(-50, 0); c.quadraticCurveTo(-110, 300, -90, 560); c.lineTo(90, 560); c.quadraticCurveTo(80, 300, 50, 0); c.closePath(); c.fill();
    c.fillStyle = '#B81E28'; c.fillRect(-90, 520, 180, 24);
    // dłoń: długie, chude palce
    c.save(); c.translate(0, 560); fillRR(c, -30, 0, 60, 60, 20, '#C8C2B2'); c.fillStyle = '#C8C2B2'; for (let k = 0; k < 4; k++) { c.save(); c.translate(-22 + k * 15, 50); c.rotate((k - 1.5) * .08); fillRR(c, -5, 0, 10, 110 + (k === 1 || k === 2 ? 20 : 0), 5, '#C8C2B2'); c.fillStyle = '#5A5448'; c.beginPath(); c.moveTo(-5, 106 + (k === 1 || k === 2 ? 20 : 0)); c.lineTo(0, 124 + (k === 1 || k === 2 ? 20 : 0)); c.lineTo(5, 106 + (k === 1 || k === 2 ? 20 : 0)); c.fill(); c.restore(); }
    if (sx > 0 && o.sickle !== false) sierp(c, 0, 100, 1.4, o.raise ? 2.6 : .25);
    c.restore(); c.restore(); }
  // tułów, dekolt z haftem
  const tg = c.createLinearGradient(-160, 0, 160, 0); tg.addColorStop(0, '#D8D2C0'); tg.addColorStop(.5, '#FAF6EC'); tg.addColorStop(1, '#C6BFAC'); c.fillStyle = tg;
  c.beginPath(); c.moveTo(-170, -1500); c.quadraticCurveTo(-150, -1200, -130, -1060); c.lineTo(130, -1060); c.quadraticCurveTo(150, -1200, 170, -1500); c.quadraticCurveTo(0, -1560, -170, -1500); c.fill();
  c.strokeStyle = '#B81E28'; c.lineWidth = 8; c.beginPath(); c.moveTo(-70, -1540); c.lineTo(0, -1440); c.lineTo(70, -1540); c.stroke(); for (let k = 0; k < 5; k++) { circ(c, -50 + k * 25, -1500 + Math.abs(k - 2) * -20, 5, '#2A5AC8'); }
  c.save(); c.translate(0, -1770); c.scale(1.05, 1.05); poludnicaHead(c, t, Object.assign({ noHair: true }, o.head || {})); c.restore();
  c.restore(); }

function poleZboza(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#8EC4F0'); sky.addColorStop(1, '#F6EAC0'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createRadialGradient(o.sx ?? 540, 120, 20, o.sx ?? 540, 120, 520); sg.addColorStop(0, 'rgba(255,255,230,1)'); sg.addColorStop(.2, 'rgba(255,250,200,.6)'); sg.addColorStop(1, 'rgba(255,240,180,0)'); c.fillStyle = sg; c.fillRect(0, 0, W, 900); c.restore();
  const hy = o.hy ?? 820; c.fillStyle = '#7A8A5A'; c.beginPath(); c.moveTo(0, hy); for (let k = 0; k <= 12; k++) c.lineTo(k * 90, hy - 30 - hash(k + 4) * 40); c.lineTo(W, hy + 40); c.lineTo(0, hy + 40); c.fill();
  const fg = c.createLinearGradient(0, hy, 0, H); fg.addColorStop(0, '#E8C870'); fg.addColorStop(1, '#B88A30'); c.fillStyle = fg; c.fillRect(0, hy, W, H - hy);
  for (let r = 0; r < 22; r++) { const yy = hy + 20 + r * r * 2.4, sc = .4 + r * .09; for (let k = 0; k < 24; k++) { const xx = (k * 47 + r * 23) % (W + 60) - 30; klos(c, xx, yy, sc, Math.sin(lt * 1.5 + k * .4 + r) * .18 * (1 - (o.still || 0)), r % 3 ? '#E2B850' : '#D8A840'); } }
}

// ================= POŁUDNICA: tła i rekwizyty =================
const KUBAL = { kind: 'kuba', home: false, cloth: '#2E8AC8' }, BABCIA = { kind: 'babcia' };
function pilka(c, x, y, r, rot = 0) { c.save(); c.translate(x, y); c.rotate(rot); circ(c, 0, 0, r, '#F6F4EE'); c.fillStyle = '#1A1A1E'; for (let k = 0; k < 5; k++) { const a = k / 5 * 6.283; c.beginPath(); for (let q = 0; q < 5; q++) { const b = q / 5 * 6.283; c.lineTo(Math.cos(a) * r * .62 + Math.cos(b) * r * .2, Math.sin(a) * r * .62 + Math.sin(b) * r * .2); } c.fill(); } c.beginPath(); for (let q = 0; q < 5; q++) { const b = q / 5 * 6.283 + .6; c.lineTo(Math.cos(b) * r * .24, Math.sin(b) * r * .24); } c.fill(); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 2; c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke(); c.restore(); }
function slonecznik(c, x, y, h, lt, k = 0) { c.strokeStyle = '#4E7A2E'; c.lineWidth = 10; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 10, y - h / 2, x + Math.sin(lt + k) * 6, y - h); c.stroke(); ell(c, x - 24, y - h * .5, 28, 12, '#5E8A3A'); ell(c, x + 26, y - h * .35, 28, 12, '#5E8A3A'); const fx = x + Math.sin(lt + k) * 6, fy = y - h; c.fillStyle = '#F2C21E'; for (let q = 0; q < 14; q++) { const a = q / 14 * 6.283; c.beginPath(); c.ellipse(fx + Math.cos(a) * 34, fy + Math.sin(a) * 34, 22, 9, a, 0, 7); c.fill(); } circ(c, fx, fy, 26, '#5A3A1A'); }
function wiesLato(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#6EAEE8'); sky.addColorStop(1, '#EEF0D6'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createRadialGradient(860, 180, 20, 860, 180, 440); sg.addColorStop(0, 'rgba(255,255,235,1)'); sg.addColorStop(.18, 'rgba(255,250,200,.6)'); sg.addColorStop(1, 'rgba(255,240,180,0)'); c.fillStyle = sg; c.fillRect(0, 0, W, 900); c.restore();
  for (let k = 0; k < 4; k++) { c.save(); c.globalAlpha = .8; ell(c, 120 + k * 260 + lt * 6, 140 + hash(k) * 120, 90, 26, '#FFFFFF'); ell(c, 170 + k * 260 + lt * 6, 126 + hash(k) * 120, 60, 26, '#FFFFFF'); c.restore(); }
  for (let k = 0; k < 16; k++) ell(c, k * 74, 770 - hash(k + 9) * 30, 70, 50 + hash(k) * 30, k % 2 ? '#4E6E3A' : '#5A7A42');
  const fg = c.createLinearGradient(0, 780, 0, 1250); fg.addColorStop(0, '#E8CC72'); fg.addColorStop(1, '#C89A3A'); c.fillStyle = fg; c.fillRect(0, 780, W, 470);
  for (let r = 0; r < 9; r++) { const yy = 820 + r * r * 5.4, sc = .22 + r * .05; for (let k = 0; k < 30; k++) klos(c, (k * 38 + r * 19) % (W + 40) - 20, yy, sc, Math.sin(lt * 1.5 + k * .4 + r) * .16 * (1 - (o.still || 0)), r % 2 ? '#E2B850' : '#D8A840'); }
  // dom babci
  c.fillStyle = '#EDE6D6'; c.fillRect(40, 780, 480, 470); c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(380, 780, 140, 470);
  c.fillStyle = '#A8402E'; c.beginPath(); c.moveTo(10, 800); c.lineTo(280, 560); c.lineTo(550, 800); c.closePath(); c.fill(); c.strokeStyle = 'rgba(60,20,10,.35)'; c.lineWidth = 3; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(40 + k * 27, 773 - k * 24 + 24); c.lineTo(520 - k * 27, 773 - k * 24 + 24); c.stroke(); }
  fillRR(c, 380, 560, 50, 120, 4, '#8A3A2A'); for (let k = 0; k < 3; k++) { c.save(); c.globalAlpha = .3 - k * .08; circ(c, 405 + k * 14 + Math.sin(lt + k) * 6, 530 - k * 40 - (lt * 20 % 40), 18 + k * 6, '#E8E8E8'); c.restore(); }
  for (const wx of [90, 250]) { fillRR(c, wx, 880, 120, 150, 4, '#3A6AB0'); fillRR(c, wx + 10, 890, 100, 130, 2, '#2A3A4A'); c.fillStyle = 'rgba(255,255,255,.75)'; c.beginPath(); c.moveTo(wx + 10, 890); for (let q = 0; q <= 5; q++) c.lineTo(wx + 10 + q * 20, 930 + (q % 2) * 10); c.lineTo(wx + 110, 890); c.fill(); fillRR(c, wx + 56, 890, 8, 130, 0, '#3A6AB0'); fillRR(c, wx - 6, 1030, 132, 26, 4, '#6A4A2A'); for (let q = 0; q < 5; q++) { circ(c, wx + 10 + q * 25, 1026, 12, '#D8202A'); circ(c, wx + 18 + q * 25, 1036, 9, '#4E7A2E'); } }
  fillRR(c, 410, 1060, 92, 190, 4, '#6A4A2A'); circ(c, 488, 1160, 6, '#D8B848'); fillRR(c, 400, 1240, 112, 12, 2, '#9A9A8A');
  // bocian na słupie
  fillRR(c, 950, 560, 16, 760, 4, '#6A5A4A'); ell(c, 958, 560, 70, 22, '#6A4A2A'); for (let k = 0; k < 10; k++) { c.strokeStyle = '#4A3A2A'; c.lineWidth = 3; c.beginPath(); c.moveTo(900 + k * 12, 556 + (k % 3) * 4); c.lineTo(916 + k * 12, 566); c.stroke(); }
  c.save(); c.translate(960, 520); ell(c, 0, 0, 36, 22, '#F6F4EE'); fillRR(c, 10, -6, 34, 16, 6, '#1A1A1E'); circ(c, -26, -26, 14, '#F6F4EE'); c.fillStyle = '#D8402A'; c.beginPath(); c.moveTo(-36, -28); c.lineTo(-72, -20); c.lineTo(-36, -22); c.fill(); fillRR(c, -14, -26, 10, 26, 4, '#F6F4EE'); c.restore();
  // płot sztachetowy z furtką
  fillRR(c, 0, 1200, W, 14, 4, '#7A5A3A'); fillRR(c, 0, 1280, W, 14, 4, '#7A5A3A');
  for (let x = 6; x < W; x += 52) { if (x > 590 && x < 760) continue; c.fillStyle = '#8A6A44'; c.beginPath(); c.moveTo(x, 1340); c.lineTo(x, 1180); c.lineTo(x + 15, 1160); c.lineTo(x + 30, 1180); c.lineTo(x + 30, 1340); c.fill(); }
  const go = clamp(o.gate || 0); c.save(); c.translate(600, 1340); c.scale(1 - go * .7, 1); for (let x = 0; x < 160; x += 40) { c.fillStyle = '#9A7A50'; c.fillRect(x, -170, 28, 170); } fillRR(c, 0, -140, 160, 12, 2, '#7A5A3A'); fillRR(c, 0, -60, 160, 12, 2, '#7A5A3A'); c.restore();
  slonecznik(c, 820, 1330, 300, lt, 1); slonecznik(c, 880, 1330, 260, lt, 2); slonecznik(c, 60, 1330, 280, lt, 3);
  // trawa
  const gg = c.createLinearGradient(0, 1330, 0, H); gg.addColorStop(0, '#86B050'); gg.addColorStop(1, '#4E7A2E'); c.fillStyle = gg; c.fillRect(0, 1330, W, H - 1330);
  c.fillStyle = '#C8A878'; c.beginPath(); c.moveTo(600, 1340); c.lineTo(760, 1340); c.lineTo(900, H); c.lineTo(420, H); c.fill();
  for (let k = 0; k < 60; k++) { const x = hash(k + 30) * W, y = 1360 + hash(k + 31) * 540; if (x > 480 && x < 820 && y > 1400) continue; c.strokeStyle = '#3E6A24'; c.lineWidth = 3; for (let q = -1; q <= 1; q++) { c.beginPath(); c.moveTo(x, y); c.lineTo(x + q * 8 + Math.sin(lt * 2 + k) * 3, y - 22); c.stroke(); } }
  // studnia
  c.save(); c.translate(150, 1500); fillRR(c, -80, -40, 160, 120, 10, '#8A8A80'); for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) fillRR(c, -78 + q * 40 + (r % 2) * 20, -38 + r * 40, 36, 36, 4, r % 2 ? '#9A9A90' : '#7A7A70'); fillRR(c, -70, -200, 12, 170, 2, '#6A4A2A'); fillRR(c, 58, -200, 12, 170, 2, '#6A4A2A'); c.fillStyle = '#8A3A2A'; c.beginPath(); c.moveTo(-100, -190); c.lineTo(0, -260); c.lineTo(100, -190); c.fill(); fillRR(c, -60, -130, 120, 14, 6, '#5A3A2A'); c.restore();
  if (o.babcia) toon(c, o.babcia.x ?? 300, o.babcia.y ?? 1560, o.babcia.s ?? .4, Object.assign({ kind: 'babcia', t: lt }, o.babcia));
  if (o.kuba) toon(c, o.kuba.x ?? 640, o.kuba.y ?? 1700, o.kuba.s ?? .45, Object.assign({}, KUBAL, { t: lt }, o.kuba));
  if (o.ball) pilka(c, o.ball.x, o.ball.y, o.ball.r || 34, o.ball.rot || 0);
}
function frontWheat(c, lt, y0, sc, still = 0, n = 18) { for (let r = 0; r < 3; r++) for (let k = 0; k < n; k++) { const x = (k * (W / (n - 2)) + r * 30) - 20; klos(c, x, y0 + r * 70 + hash(k + r * 7) * 40, sc + r * .25, Math.sin(lt * 1.6 + k * .7 + r) * .14 * (1 - still), (k + r) % 3 ? '#E2B850' : '#D0A040'); c.strokeStyle = '#B8902E'; c.lineWidth = 4 + r * 2; c.beginPath(); c.moveTo(x, y0 + r * 70 + 40); c.lineTo(x, H); c.stroke(); } }
function grabie(c, x, y, s, rot) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); fillRR(c, -10, -600, 20, 640, 8, '#A87A4A'); c.strokeStyle = 'rgba(60,40,20,.4)'; c.lineWidth = 2; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(-6, -560 + k * 70); c.lineTo(6, -540 + k * 70); c.stroke(); } fillRR(c, -200, 30, 400, 34, 8, '#8A5A2A'); for (let k = 0; k < 11; k++) { fillRR(c, -186 + k * 36, 56, 14, 70, 5, '#9A6A3A'); } c.restore(); }
function wianekFlat(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s * .45); for (let k = 0; k < 18; k++) { const a = k / 18 * 6.283; klos(c, Math.cos(a) * 130, Math.sin(a) * 130, 1, a + 1.57); } for (let k = 0; k < 9; k++) { const a = (k + .5) / 9 * 6.283; if (k % 2) mak(c, Math.cos(a) * 128, Math.sin(a) * 128, 22); else chaber(c, Math.cos(a) * 128, Math.sin(a) * 128, 22); } c.restore(); }
function wianekHead(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); for (let k = 0; k < 13; k++) { const a = Math.PI + k / 12 * Math.PI; klos(c, Math.cos(a) * 128, Math.sin(a) * 52, 1.1, (a - Math.PI * 1.5) * .9); } for (let k = 0; k < 7; k++) { const a = Math.PI + (k + .5) / 7 * Math.PI; if (k % 2) mak(c, Math.cos(a) * 124, Math.sin(a) * 50, 20); else chaber(c, Math.cos(a) * 124, Math.sin(a) * 50, 20); } c.restore(); }
function kuchniaBabci(c, lt, o = {}) { const dk = o.dark ? 1 : 0;
  c.fillStyle = '#E6DDB8'; c.fillRect(0, 0, W, 1060); for (let r = 0; r < 14; r++) for (let k = 0; k < 10; k++) txt(c, '✿', 50 + k * 110 + (r % 2) * 55, 60 + r * 76, 30, 'rgba(120,140,90,.2)', 400);
  c.fillStyle = '#6E9A7A'; c.fillRect(0, 1060, W, 440); fillRR(c, 0, 1052, W, 12, 0, '#4E7A5A');
  for (let r = 0; r < 6; r++) for (let k = 0; k < 9; k++) { c.fillStyle = (r + k) % 2 ? '#B8A080' : '#8A6A4A'; c.beginPath(); const y0 = 1500 + r * r * 14 + r * 20, y1 = 1500 + (r + 1) * (r + 1) * 14 + (r + 1) * 20; c.moveTo(540 + (k - 4.5) * (120 + r * 30), y0); c.lineTo(540 + (k - 3.5) * (120 + r * 30), y0); c.lineTo(540 + (k - 3.5) * (120 + (r + 1) * 30), y1); c.lineTo(540 + (k - 4.5) * (120 + (r + 1) * 30), y1); c.fill(); }
  // okno z widokiem na pole
  fillRR(c, 100, 360, 440, 540, 6, '#F2EEE4'); c.save(); c.beginPath(); c.rect(120, 380, 400, 500); c.clip();
  if (!dk) { c.save(); c.translate(120, 380); c.scale(400 / 1080, 500 / 1080); poleZboza(c, lt, { hy: 620, still: o.still, sx: 800 }); c.restore(); }
  else { c.fillStyle = '#0E1424'; c.fillRect(120, 380, 400, 500); circ(c, 440, 450, 30, '#F2F0E4'); c.fillStyle = '#2A2A1E'; c.fillRect(120, 700, 400, 180); for (let k = 0; k < 40; k++) { c.strokeStyle = 'rgba(200,190,140,.25)'; c.lineWidth = 2; c.beginPath(); c.moveTo(125 + k * 10, 880); c.lineTo(125 + k * 10 + Math.sin(lt + k) * 3, 700 + hash(k) * 30); c.stroke(); } if (o.fig) { c.save(); c.globalAlpha = o.fig; poludnica(c, 300, 760, .07, lt, { sickle: false, head: { glow: 1.6 } }); c.restore(); } }
  c.restore(); fillRR(c, 316, 380, 8, 500, 0, '#F2EEE4'); fillRR(c, 120, 620, 400, 8, 0, '#F2EEE4');
  if (o.closed) { for (const sx of [0, 1]) { const cg = c.createLinearGradient(110 + sx * 210, 0, 330 + sx * 210, 0); cg.addColorStop(0, '#B83A3A'); cg.addColorStop(1, '#8A2A2A'); c.fillStyle = cg; c.fillRect(100 + sx * 220, 350, 220, 560); for (let k = 0; k < 12; k++) txt(c, '❀', 140 + sx * 220 + (k % 3) * 60, 420 + Math.floor(k / 3) * 130, 34, 'rgba(255,220,200,.5)', 400); } }
  else { c.fillStyle = 'rgba(255,255,255,.8)'; c.beginPath(); c.moveTo(100, 350); for (let q = 0; q <= 11; q++) c.lineTo(100 + q * 40, 420 + (q % 2) * 22); c.lineTo(540, 350); c.fill(); }
  fillRR(c, 80, 340, 480, 18, 6, '#8A6A44'); fillRR(c, 90, 900, 460, 24, 4, '#D8D0C0');
  // zegar z wahadłem
  c.save(); fillRR(c, 680, 150, 180, 520, 16, '#6A4226'); fillRR(c, 700, 420, 140, 230, 10, '#3A2412'); const sw = o.stopClock ? 0 : Math.sin(lt * 3.2) * .3; c.save(); c.translate(770, 430); c.rotate(sw); c.strokeStyle = '#C8A030'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 170); c.stroke(); circ(c, 0, 180, 34, '#D8B040'); circ(c, -8, 172, 10, 'rgba(255,255,255,.5)'); c.restore();
  wallClock(c, 770, 280, 80, o.hh ?? 11, o.mm ?? 50); c.restore();
  // kalendarz
  fillRR(c, 900, 200, 130, 170, 4, '#F2EEE4'); fillRR(c, 900, 200, 130, 44, 4, '#C8202A'); txt(c, 'LIPIEC', 965, 230, 24, '#FFFFFF', 900); txt(c, o.day || '15', 965, 316, 70, '#14161B', 900);
  // kredens z telewizorkiem
  fillRR(c, 600, 720, 460, 780, 8, '#8A5A34'); fillRR(c, 620, 740, 420, 300, 6, '#5A3A22'); for (const px of [620, 830]) { fillRR(c, px + 10, 750, 190, 280, 4, 'rgba(180,210,220,.25)'); for (let k = 0; k < 3; k++) { circ(c, px + 60 + k * 40, 830, 26, '#F2EEE4'); circ(c, px + 60 + k * 40, 830, 14, '#5A8AC8'); } fillRR(c, px + 20, 880, 170, 6, 2, '#3A2412'); for (let k = 0; k < 4; k++) fillRR(c, px + 30 + k * 40, 920, 30, 50, 6, k % 2 ? '#E8E0D0' : '#C8D8E0'); }
  fillRR(c, 600, 1060, 460, 24, 4, '#6A4226'); fillRR(c, 700, 920, 0, 0, 0, '#000');
  fillRR(c, 680, 1100, 300, 200, 16, '#2A2A2E'); siteScreen(c, 700, 1116, 220, 168, lt); fillRR(c, 940, 1130, 24, 24, 12, '#555'); fillRR(c, 940, 1170, 24, 24, 12, '#555');
  for (let k = 0; k < 2; k++) fillRR(c, 620 + k * 220, 1320, 200, 160, 6, '#7A4A2A'), circ(c, 720 + k * 220, 1400, 8, '#D8B848');
  // stół z ceratą
  fillRR(c, 150, 1540, 22, 300, 4, '#5A3A22'); fillRR(c, 880, 1540, 22, 300, 4, '#5A3A22');
  c.save(); c.beginPath(); c.moveTo(130, 1400); c.lineTo(920, 1400); c.lineTo(960, 1560); c.lineTo(90, 1560); c.closePath(); c.clip(); for (let r = 0; r < 6; r++) for (let k = 0; k < 20; k++) { c.fillStyle = (r + k) % 2 ? '#F2EEE4' : '#C8202A'; c.fillRect(80 + k * 46, 1400 + r * 28, 46, 28); } c.restore();
  if (o.wianek) wianekFlat(c, 540, 1440, 1.2);
  else { fillRR(c, 600, 1420, 120, 70, 30, '#D8A060'); c.fillStyle = '#F2EEE4'; fillRR(c, 300, 1430, 90, 70, 10, '#F2EEE4'); }
  // lampa z kloszem
  c.strokeStyle = '#2A2A2A'; c.lineWidth = 4; c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 170); c.stroke(); c.fillStyle = '#E8D8A0'; c.beginPath(); c.moveTo(450, 250); c.quadraticCurveTo(540, 140, 630, 250); c.closePath(); c.fill();
  if (o.babcia) toon(c, o.babcia.x ?? 300, o.babcia.y ?? 1800, o.babcia.s ?? .6, Object.assign({ kind: 'babcia', t: lt }, o.babcia));
  if (o.kuba) toon(c, o.kuba.x ?? 760, o.kuba.y ?? 1840, o.kuba.s ?? .6, Object.assign({}, KUBAL, { t: lt }, o.kuba));
  if (dk) night(c, .55, [{ x: 540, y: 300, r: 760, a: .95 }, { x: 320, y: 600, r: 260, a: .3 }]);
}
function pokojNoc(c, lt, o = {}) { c.fillStyle = '#2A2E40'; c.fillRect(0, 0, W, H); for (let r = 0; r < 24; r++) for (let k = 0; k < 9; k++) txt(c, '❦', 60 + k * 120 + (r % 2) * 60, 40 + r * 80, 26, 'rgba(255,255,255,.05)', 400);
  fillRR(c, 220, 280, 640, 760, 6, '#D8D0C0'); c.save(); c.beginPath(); c.rect(240, 300, 600, 720); c.clip(); const sky = c.createLinearGradient(0, 300, 0, 1020); sky.addColorStop(0, '#0A1022'); sky.addColorStop(1, '#2A3450'); c.fillStyle = sky; c.fillRect(240, 300, 600, 720);
  for (let k = 0; k < 40; k++) circ(c, 240 + hash(k) * 600, 300 + hash(k + 1) * 360, 1.5, 'rgba(255,255,255,.6)'); circ(c, 720, 400, 46, '#F2F0E4'); c.save(); c.globalCompositeOperation = 'lighter'; const mg = c.createRadialGradient(720, 400, 40, 720, 400, 300); mg.addColorStop(0, 'rgba(200,215,255,.3)'); mg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = mg; c.fillRect(240, 300, 600, 720); c.restore();
  c.fillStyle = '#3A3A2A'; c.fillRect(240, 760, 600, 260); for (let k = 0; k < 60; k++) { c.strokeStyle = 'rgba(220,210,160,.3)'; c.lineWidth = 2; c.beginPath(); c.moveTo(244 + k * 10, 1020); c.lineTo(244 + k * 10 + Math.sin(lt * 1.4 + k) * 4 * (1 - (o.still || 0)), 760 + hash(k) * 40); c.stroke(); }
  if (o.fig) { c.save(); c.globalAlpha = o.fig; poludnica(c, o.fx ?? 560, 880, .16, lt, { sickle: true, head: { glow: 1.6, smile: .7 } }); c.restore(); }
  c.restore(); fillRR(c, 536, 300, 10, 720, 0, '#D8D0C0'); fillRR(c, 240, 640, 600, 10, 0, '#D8D0C0');
  for (const sx of [0, 1]) { c.fillStyle = 'rgba(240,240,235,.5)'; c.beginPath(); c.moveTo(200 + sx * 680, 260); c.quadraticCurveTo(300 + sx * 480, 640, 220 + sx * 640, 1060); c.lineTo(200 + sx * 680 + (sx ? 30 : -30), 1060); c.lineTo(200 + sx * 680 + (sx ? 30 : -30), 260); c.fill(); }
  fillRR(c, 180, 250, 720, 20, 6, '#6A4A2A');
  // łóżko z pierzyną
  fillRR(c, -40, 1380, 900, 560, 30, '#6A4226'); fillRR(c, -20, 1300, 520, 200, 60, '#F2EEE4'); const bg = c.createLinearGradient(0, 1420, 0, H); bg.addColorStop(0, '#C84A5A'); bg.addColorStop(1, '#8A2A3A'); c.fillStyle = bg; c.beginPath(); c.moveTo(-40, 1520); c.quadraticCurveTo(400, 1440, 860, 1500); c.lineTo(860, H); c.lineTo(-40, H); c.fill(); for (let k = 0; k < 14; k++) txt(c, '✿', 40 + (k % 7) * 120, 1600 + Math.floor(k / 7) * 140, 40, 'rgba(255,230,230,.35)', 400);
  c.save(); c.translate(300, 1410); c.scale(.85, .85); c.rotate(-.15); toonHead(c, Object.assign({}, KUBAL, { expr: o.kexpr || 'fear', t: lt, look: 1, lookY: -1 }), toonPal(KUBAL)); c.restore();
  fillRR(c, 900, 1300, 180, 400, 6, '#5A3A22'); fillRR(c, 930, 1250, 60, 110, 8, '#14161B'); fillRR(c, 936, 1258, 48, 94, 5, '#20283A'); txt(c, o.time || '00:00', 960, 1300, 16, '#FFFFFF', 900);
  night(c, .5, [{ x: 540, y: 660, r: 600, a: .8 }]);
}
function drzwiKuchnia(c, lt, o = {}) { const op = clamp(o.open || 0); c.fillStyle = '#6E9A7A'; c.fillRect(0, 0, W, H); c.fillStyle = '#E6DDB8'; c.fillRect(0, 0, W, 760); fillRR(c, 0, 752, W, 12, 0, '#4E7A5A');
  for (let r = 0; r < 4; r++) for (let k = 0; k < 9; k++) { c.fillStyle = (r + k) % 2 ? '#B8A080' : '#8A6A4A'; c.fillRect(k * 130 - (r % 2) * 60, 1560 + r * 90, 130, 90); }
  fillRR(c, 260, 300, 560, 1270, 6, '#5A3A22');
  c.save(); c.beginPath(); c.rect(290, 330, 500, 1240); c.clip(); const lg = c.createLinearGradient(0, 330, 0, 1570); lg.addColorStop(0, '#FFFDF0'); lg.addColorStop(1, '#F2D890'); c.fillStyle = lg; c.fillRect(290, 330, 500, 1240);
  if (o.fig) { c.save(); c.globalAlpha = o.fig; c.translate(540, 1570); c.fillStyle = 'rgba(40,36,30,.92)'; c.beginPath(); c.moveTo(-150, 0); c.quadraticCurveTo(-170, -500, -110, -900); c.lineTo(110, -900); c.quadraticCurveTo(170, -500, 150, 0); c.fill(); circ(c, 0, -1010, 110, 'rgba(40,36,30,.95)'); c.restore(); c.save(); c.globalAlpha = o.fig; wianekHead(c, 540, 470, .95); for (const sx of [-1, 1]) { c.save(); c.globalCompositeOperation = 'lighter'; const eg = c.createRadialGradient(540 + sx * 40, 560, 2, 540 + sx * 40, 560, 40); eg.addColorStop(0, 'rgba(255,255,230,1)'); eg.addColorStop(1, 'rgba(255,255,230,0)'); c.fillStyle = eg; c.fillRect(540 + sx * 40 - 40, 520, 80, 80); c.restore(); ell(c, 540 + sx * 40, 560, 12, 7, '#FFFFF4'); } c.restore(); }
  c.restore();
  c.save(); c.translate(290, 330); c.scale(1 - op * .85, 1); fillRR(c, 0, 0, 500, 1240, 4, '#8A5A34'); for (const [yy, hh] of [[60, 480], [620, 560]]) fillRR(c, 50, yy, 400, hh, 6, '#7A4A2A'); circ(c, 440, 640, 18, '#D8B848'); c.restore();
  c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = op; const rg = c.createLinearGradient(0, 1570, 0, H); rg.addColorStop(0, 'rgba(255,240,180,.6)'); rg.addColorStop(1, 'rgba(255,240,180,0)'); c.fillStyle = rg; c.beginPath(); c.moveTo(290, 1570); c.lineTo(790, 1570); c.lineTo(1000, H); c.lineTo(80, H); c.fill(); c.restore();
  wallClock(c, 920, 220, 60, 12, 0);
  if (o.kuba) toon(c, 900, 1900, .55, Object.assign({}, KUBAL, { t: lt }, o.kuba));
  night(c, .45, [{ x: 540, y: 950, r: 800, a: 1 }]);
}
function telefonPol(c, lt, o = {}) { c.save(); c.translate(540, 960); c.scale(2.2, 2.2); c.translate(-540, -960); poleZboza(c, lt, { hy: 900, still: o.still }); c.restore(); c.fillStyle = 'rgba(255,250,220,.25)'; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 1040); c.rotate(-.05); circ(c, -150, 380, 160, '#F1C9A5'); fillRR(c, -230, -440, 460, 880, 52, '#14161B'); fillRR(c, -210, -420, 420, 840, 40, '#1E3A5A'); const g = c.createLinearGradient(0, -420, 0, 420); g.addColorStop(0, '#E8B860'); g.addColorStop(1, '#4A6A3A'); c.fillStyle = g; c.save(); c.beginPath(); rr(c, -210, -420, 420, 840, 40); c.clip(); c.fillRect(-210, -420, 420, 840); c.restore();
  const tm = o.time || '11:59'; txt(c, tm, 0, -230, 130, '#FFFFFF', 900); txt(c, 'piątek, 15 lipca', 0, -140, 30, '#FFFFFF', 700); if (o.note) { fillRR(c, -180, -60, 360, 110, 22, 'rgba(255,255,255,.85)'); txt(c, 'Alarm', -60, -20, 24, '#14161B', 900); txt(c, o.note, 0, 22, 28, '#C8202A', 900); }
  for (let k = 0; k < 4; k++) fillRR(c, -170 + k * 92 + 10, 330, 70, 70, 18, ['#3A8AE0', '#2EB872', '#E8B13A', '#D7263D'][k]);
  for (const sx of [-1, 1]) for (let k = 0; k < 4; k++) fillRR(c, sx * 210 - 30 + (sx > 0 ? 0 : 0), 100 + k * 60, 60, 46, 23, '#F1C9A5');
  c.restore(); }
function hudCount(c, lt, n, t0 = 0) { if (lt < t0) return; const p = eout(clamp((lt - t0) / .25)); c.save(); c.globalAlpha = p; fillRR(c, 380, 150, 320, 130, 16, 'rgba(14,2,2,.88)'); c.strokeStyle = '#FF2A35'; c.lineWidth = 4; rr(c, 380, 150, 320, 130, 16); c.stroke(); txt(c, 'ZOSTAŁO', 540, 184, 26, '#FF8A8A', 900); c.save(); c.shadowColor = '#FF2A35'; c.shadowBlur = 20; c.font = "900 76px 'DejaVu Sans Mono', monospace"; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#FF3A40'; c.fillText(n, 540, 240); c.restore(); c.restore(); }
function kartaPol(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FFE8A0'; c.shadowBlur = 26; txt(c, 'POŁUDNICA', 540, 330, 116, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z pola', 540, 418, 32, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(160, 480); c.scale(760 / 1080, 750 / 1080); poleZboza(c, lt, { hy: 700 }); c.restore();
  c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); poludnica(c, 540, 1980, .58, lt, { head: { smile: .5 } }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2 && k < 4; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: w zbożu, w samo południe', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'CZEGO NIE ZNOSI: gdy ktoś wchodzi w pole', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
function babciaPol(c, lt, o = {}) { toonClose(c, lt, 'babcia', o.expr || 'smile', Object.assign({}, BABCIA, { talk: o.talk, look: o.look || 0, bg: '#2A2418', scene: o.scene, n: o.n ?? .25, t: lt, noBlink: o.white }));
  if (o.white) { for (const sx of [-1, 1]) { const ex = 540 + sx * 120, ey = 884; c.save(); c.globalCompositeOperation = 'lighter'; const eg = c.createRadialGradient(ex, ey, 4, ex, ey, 110); eg.addColorStop(0, `rgba(255,255,225,${.7 * o.white})`); eg.addColorStop(1, 'rgba(255,255,225,0)'); c.fillStyle = eg; c.fillRect(ex - 110, ey - 110, 220, 220); c.restore(); c.save(); c.globalAlpha = o.white; ell(c, ex, ey, 52, 50, '#FFFFF4'); c.restore(); } }
  if (o.wreath) { c.save(); c.globalAlpha = o.wreath; wianekHead(c, 540, 600, 1.9); c.restore(); } }


// ===================== TEKE TEKE (własny wygląd) =====================
function tekeHead(c, t, o = {}) { const op = o.open || 0, gr = o.grin ?? .5, lk = o.look || 0, tw = Math.sin(t * 9) * (o.twitch || 0) * .06;
  c.save(); c.rotate(tw + (o.tilt || 0));
  // włosy z tyłu: długie, czarne, mokre pasma
  if (!o.noBack) { c.fillStyle = '#07080B'; c.beginPath(); c.moveTo(-130, -60); c.quadraticCurveTo(-150, -170, 0, -175); c.quadraticCurveTo(150, -170, 130, -60); c.lineTo(150, 150); c.quadraticCurveTo(0, 180, -150, 150); c.closePath(); c.fill(); }
  if (o.backOnly) { c.restore(); return; }
  // twarz: sinobiała
  const fg = c.createRadialGradient(-20, -30, 10, 0, 10, 170); fg.addColorStop(0, '#E4E8EC'); fg.addColorStop(.7, '#B4BCC6'); fg.addColorStop(1, '#7A8290'); c.fillStyle = fg;
  c.beginPath(); c.moveTo(-100, -80); c.quadraticCurveTo(-108, 60, -60, 130); c.quadraticCurveTo(0, 172, 60, 130); c.quadraticCurveTo(108, 60, 100, -80); c.quadraticCurveTo(0, -120, -100, -80); c.fill();
  // cienie pod oczami
  for (const sx of [-1, 1]) { const g = c.createRadialGradient(sx * 40, 0, 4, sx * 40, 0, 60); g.addColorStop(0, 'rgba(40,30,50,.65)'); g.addColorStop(1, 'rgba(40,30,50,0)'); c.fillStyle = g; c.fillRect(sx * 40 - 60, -60, 120, 120); }
  // oczy: wielkie, czarne, z maleńką białą źrenicą
  for (const sx of [-1, 1]) { const ex = sx * 40, ey = -6; c.fillStyle = '#020203'; c.beginPath(); c.ellipse(ex, ey, 30, 34 + op * 4, 0, 0, 7); c.fill(); circ(c, ex + lk * 6, ey - 2, 4, '#F4F4F0'); }
  // usta
  c.save(); c.translate(0, 92);
  if (op > .3) { c.fillStyle = '#120608'; c.beginPath(); c.ellipse(0, 10, 30 + op * 14, 22 + op * 44, 0, 0, 7); c.fill(); c.fillStyle = '#E8E4DA'; for (let k = -3; k <= 3; k++) { c.beginPath(); c.moveTo(k * 9 - 4, -10 - op * 30); c.lineTo(k * 9, 2 - op * 26); c.lineTo(k * 9 + 4, -10 - op * 30); c.fill(); } }
  else { const mw = 26 + gr * 44; c.fillStyle = '#1A0A0C'; c.beginPath(); c.moveTo(-mw, -4 - gr * 10); c.quadraticCurveTo(0, 18 + gr * 20, mw, -4 - gr * 10); c.quadraticCurveTo(0, 4, -mw, -4 - gr * 10); c.fill(); if (gr > .5) { c.fillStyle = '#E8E4DA'; for (let k = -4; k <= 4; k++) c.fillRect(k * mw / 5.2 - 3, 1, 6, 7); } }
  c.restore();
  // grzywka i pasma przed twarzą
  c.fillStyle = '#0A0B0F'; c.beginPath(); c.moveTo(-112, -50); c.quadraticCurveTo(-118, -160, 0, -158); c.quadraticCurveTo(118, -160, 112, -50); for (let k = 8; k >= 0; k--) c.lineTo(-112 + k * 28, -44 + (k % 2) * 18 + Math.sin(t * 2 + k) * 3); c.closePath(); c.fill();
  c.strokeStyle = '#07080B'; c.lineCap = 'round'; for (const [x0, w] of [[-92, 12], [-74, 6], [80, 8], [96, 12]]) { c.lineWidth = w; c.beginPath(); c.moveTo(x0, -60); c.quadraticCurveTo(x0 + Math.sin(t * 1.5 + x0) * 8, 60, x0 * 1.1 + Math.sin(t + x0) * 10, 200); c.stroke(); }
  
  c.restore(); }

// postać od przodu: tułów bez nóg, wsparta na długich rękach jak pająk; y = ziemia
function teke(c, x, y, s, t, o = {}) { c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); c.scale(s, s); const cr = o.crawl != null ? Math.sin(o.crawl) : 0;
  ell(c, 0, 10, 340, 46, 'rgba(0,0,0,.55)');
  // smugi szybkości
  if (o.speed) { c.save(); c.globalAlpha *= o.speed; c.strokeStyle = 'rgba(200,210,230,.35)'; c.lineWidth = 6; for (let k = 0; k < 14; k++) { const yy = -520 + k * 40; c.beginPath(); c.moveTo(-200 + hash(k) * 100, yy); c.lineTo(-200 + hash(k) * 100, yy - 300 - hash(k + 3) * 200); c.stroke(); } c.restore(); }
  c.save(); c.translate(0, -620 + Math.abs(cr) * 12); c.fillStyle = '#07080B'; c.beginPath(); c.moveTo(-150, -40); c.quadraticCurveTo(-170, -180, 0, -185); c.quadraticCurveTo(170, -180, 150, -40); for (let k = 0; k <= 12; k++) c.lineTo(170 - k * 28, 330 + (k % 2) * 40 + Math.sin(t * 2 + k) * 8); c.closePath(); c.fill(); c.restore();
  // tułów: granatowy sweter szkolny z białym kołnierzykiem, kończy się w cieniu
  c.save(); c.translate(0, -120 + Math.abs(cr) * 10);
  const tg = c.createLinearGradient(0, -330, 0, 40); tg.addColorStop(0, '#1E2A48'); tg.addColorStop(.8, '#141C30'); tg.addColorStop(1, 'rgba(10,12,20,0)'); c.fillStyle = tg;
  c.beginPath(); c.moveTo(-120, -330); c.quadraticCurveTo(-150, -150, -110, 20); for (let k = 0; k <= 10; k++) c.lineTo(-110 + k * 22, 20 + (k % 2 ? 26 : -4) + Math.sin(t * 4 + k) * 6); c.quadraticCurveTo(150, -150, 120, -330); c.closePath(); c.fill();
  c.fillStyle = '#E8ECF0'; c.beginPath(); c.moveTo(-70, -336); c.lineTo(0, -270); c.lineTo(70, -336); c.lineTo(36, -336); c.lineTo(0, -300); c.lineTo(-36, -336); c.fill(); fillRR(c, -10, -300, 20, 70, 6, '#9A1A24');
  c.strokeStyle = 'rgba(255,255,255,.08)'; c.lineWidth = 4; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-90 + k * 36, -280); c.lineTo(-90 + k * 36, -20); c.stroke(); }
  c.restore();
  // ręce: długie, chude, łokcie wysoko na boki, dłonie płasko na ziemi
  for (const sx of [-1, 1]) { const ph = sx * cr; const sh = [sx * 112, -430], el = [sx * (400 + ph * 20), -380 - ph * 50], hd = [sx * (270 + ph * 30), -30 - Math.max(0, ph) * 50];
    c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = '#141C30'; c.lineWidth = 70; c.beginPath(); c.moveTo(sh[0], sh[1]); c.lineTo(sh[0] + (el[0] - sh[0]) * .6, sh[1] + (el[1] - sh[1]) * .6); c.stroke();
    c.strokeStyle = '#1E2A48'; c.lineWidth = 58; c.stroke();
    c.strokeStyle = '#5A6270'; c.lineWidth = 44; c.beginPath(); c.moveTo(sh[0] + (el[0] - sh[0]) * .55, sh[1] + (el[1] - sh[1]) * .55); c.lineTo(el[0], el[1]); c.lineTo(hd[0], hd[1] - 20); c.stroke();
    c.strokeStyle = '#B4BCC6'; c.lineWidth = 36; c.stroke(); circ(c, el[0], el[1], 22, '#9AA2AE');
    c.save(); c.translate(hd[0], hd[1]); c.scale(sx, 1); fillRR(c, -40, -36, 80, 46, 20, '#B4BCC6'); for (let k = 0; k < 4; k++) { c.save(); c.translate(-28 + k * 18, 0); c.rotate(.35 - k * .1); fillRR(c, -6, -4, 12, 58, 6, '#B4BCC6'); c.fillStyle = '#20242C'; c.beginPath(); c.moveTo(-6, 50); c.lineTo(0, 70); c.lineTo(6, 50); c.fill(); c.restore(); } c.restore(); }
  c.save(); c.translate(0, -620 + Math.abs(cr) * 12); tekeHead(c, t, Object.assign({ noBack: true }, o.head || {})); c.restore();
  c.restore(); }

// przystanek tramwajowy nocą, widok z boku: kamienice z cegły, trakcja, tory w jezdni, peron z wiatą
const PRZ = { lamps: [[300, 1010, .55], [820, 1010, .55], [610, 1440, 1], [1010, 1440, 1]], tr1: 1196, tr2: 1318 };
function kamienica(c, x, y0, w, col, seed, lt) { const top = y0; fillRR(c, x, top, w, 1060 - top, 0, col);
  // cegła
  c.fillStyle = 'rgba(0,0,0,.12)'; for (let r = 0; r * 18 < 1060 - top; r++) for (let q = 0; q < w / 36; q++) if (hash(seed + r * 13 + q) > .55) c.fillRect(x + q * 36 + (r % 2) * 18, top + r * 18, 32, 2);
  fillRR(c, x - 10, top - 18, w + 20, 26, 2, shade(col, .15)); fillRR(c, x - 10, top - 18, w + 20, 8, 2, 'rgba(235,240,255,.85)');
  const cols = Math.floor(w / 92), rows = Math.floor((960 - top) / 120);
  for (let r = 0; r < rows; r++) { const yy = top + 50 + r * 120; fillRR(c, x - 4, yy + 96, w + 8, 8, 1, shade(col, .12)); c.fillStyle = 'rgba(235,240,255,.75)'; c.fillRect(x - 4, yy + 94, w + 8, 3);
    for (let q = 0; q < cols; q++) { const wx = x + 22 + q * (w - 30) / cols, ww = 50, h = 74, hv = hash(seed * 7 + r * 11 + q), lit = hv > .55, tv = hv > .5 && hv <= .55;
      fillRR(c, wx - 5, yy - 5, ww + 10, h + 10, 3, shade(col, .25)); fillRR(c, wx, yy, ww, h, 2, lit ? (hv > .8 ? '#FFD98A' : '#F0B860') : tv ? `rgba(110,150,255,${.6 + .3 * Math.sin(lt * 9 + q)})` : '#0C1220');
      if (lit) { c.fillStyle = 'rgba(160,60,40,.55)'; c.fillRect(wx, yy, 12, h); c.fillRect(wx + ww - 12, yy, 12, h); if (hv > .9) { c.fillStyle = 'rgba(40,20,10,.7)'; c.beginPath(); c.ellipse(wx + 26, yy + 50, 10, 24, 0, 0, 7); c.fill(); circ(c, wx + 26, yy + 22, 9, 'rgba(40,20,10,.7)'); } }
      c.fillStyle = shade(col, .25); c.fillRect(wx + ww / 2 - 2, yy, 4, h); c.fillRect(wx, yy + 26, ww, 4);
      if (hash(seed + r * 3 + q * 5) > .86 && r < rows - 1) { fillRR(c, wx - 14, yy + h + 4, ww + 28, 8, 2, '#2A2A30'); c.strokeStyle = '#2A2A30'; c.lineWidth = 3; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(wx - 12 + k * 13, yy + h + 4); c.lineTo(wx - 12 + k * 13, yy + h - 26); c.stroke(); } fillRR(c, wx - 14, yy + h - 30, ww + 28, 5, 2, '#2A2A30'); }
    } }
  fillRR(c, x + w - 14, top, 8, 1060 - top, 3, '#3A3E46'); }
function przystanekNoc(c, lt, o = {}) { const L = o.lamps || PRZ.lamps.map((l) => l[2] * (o.lamp ?? .45) / .45);
  const sky = c.createLinearGradient(0, 0, 0, 1000); sky.addColorStop(0, '#04060C'); sky.addColorStop(1, '#1C2440'); c.fillStyle = sky; c.fillRect(0, 0, W, 1100);
  for (let k = 0; k < 40; k++) circ(c, hash(k + 70) * W, hash(k + 90) * 420, 1.4, `rgba(255,255,255,${.3 + .3 * Math.sin(lt * 2 + k)})`);
  const mg = c.createRadialGradient(860, 150, 10, 860, 150, 160); mg.addColorStop(0, 'rgba(220,230,255,.35)'); mg.addColorStop(1, 'rgba(220,230,255,0)'); c.fillStyle = mg; c.fillRect(680, 0, 360, 320); circ(c, 860, 150, 46, '#E8ECF4'); circ(c, 876, 140, 40, 'rgba(28,36,64,.35)');
  // fabryczny komin w tle (Łódź)
  fillRR(c, 600, 160, 60, 300, 4, '#3A2520'); fillRR(c, 590, 150, 80, 22, 4, '#4A2E26'); for (let k = 0; k < 6; k++) { c.fillStyle = `rgba(120,130,150,${.12 - k * .015})`; c.beginPath(); c.ellipse(640 + k * 40 + Math.sin(lt + k) * 8, 120 - k * 26, 40 + k * 10, 20 + k * 5, 0, 0, 7); c.fill(); }
  kamienica(c, -20, 360, 380, '#5A3026', 3, lt); kamienica(c, 370, 470, 330, '#4A4C58', 11, lt); kamienica(c, 710, 330, 390, '#6A3A2A', 23, lt);
  // parter: sklepy
  fillRR(c, 40, 900, 220, 150, 6, '#0E1016'); fillRR(c, 48, 908, 204, 134, 4, 'rgba(255,220,150,.35)'); c.save(); c.shadowColor = '#40FF90'; c.shadowBlur = 16; txt(c, 'SKLEP 24h', 150, 880, 30, '#7CFFB0', 900); c.restore();
  fillRR(c, 800, 920, 190, 130, 6, '#0E1016'); c.save(); c.shadowColor = '#40FF60'; c.shadowBlur = 20; fillRR(c, 870, 846, 44, 14, 2, '#5CFF7A'); fillRR(c, 885, 831, 14, 44, 2, '#5CFF7A'); c.restore(); txt(c, 'APTEKA', 895, 905, 24, '#BFEFC8', 900);
  // drugi chodnik, drzewa, auta
  c.fillStyle = '#3A3E48'; c.fillRect(0, 1050, W, 40); c.fillStyle = 'rgba(235,240,255,.7)'; c.fillRect(0, 1046, W, 6);
  for (const tx of [470, 1050]) { c.strokeStyle = '#1A1512'; c.lineCap = 'round'; c.lineWidth = 16; c.beginPath(); c.moveTo(tx, 1060); c.lineTo(tx, 800); c.stroke(); c.lineWidth = 6; for (let k = 0; k < 7; k++) { const a = -1.57 + (hash(k + tx) - .5) * 1.8, l = 80 + hash(k + 3) * 90, sy = 820 + k * 24; c.beginPath(); c.moveTo(tx, sy); c.lineTo(tx + Math.cos(a) * l, sy + Math.sin(a) * l); c.stroke(); circ(c, tx + Math.cos(a) * l, sy + Math.sin(a) * l, 5, 'rgba(235,240,255,.8)'); } }
  for (const [cx, col] of [[150, '#3A4A6A'], [660, '#6A2A2A']]) { fillRR(c, cx - 110, 1010, 220, 48, 14, col); fillRR(c, cx - 70, 976, 130, 42, 14, shade(col, -.2)); fillRR(c, cx - 62, 982, 54, 30, 6, '#121826'); fillRR(c, cx + 2, 982, 50, 30, 6, '#121826'); fillRR(c, cx - 72, 970, 134, 10, 5, 'rgba(240,244,255,.9)'); circ(c, cx - 70, 1058, 18, '#0A0A0C'); circ(c, cx + 70, 1058, 18, '#0A0A0C'); fillRR(c, cx + 96, 1022, 14, 10, 3, '#C04030'); }
  // dalekie latarnie
  for (let i = 0; i < 2; i++) { const [lx, ly] = PRZ.lamps[i]; fillRR(c, lx - 5, ly - 300, 10, 300, 3, '#22252C'); fillRR(c, lx - 30, ly - 312, 44, 14, 5, '#22252C'); circ(c, lx - 22, ly - 298, 9, L[i] > .05 ? '#FFE2A0' : '#2A2A30'); }
  // jezdnia z torami
  c.fillStyle = '#23262E'; c.fillRect(0, 1090, W, 360); c.fillStyle = 'rgba(255,255,255,.035)'; for (let r = 0; r < 18; r++) for (let q = 0; q < 30; q++) if (hash(r * 31 + q) > .4) fillRR(c, q * 38 + (r % 2) * 19, 1095 + r * 20, 32, 14, 4, 'rgba(255,255,255,.035)');
  for (const [ty, sp, th] of [[PRZ.tr1, 30, 5], [PRZ.tr2, 44, 7]]) { fillRR(c, 0, ty - sp - 14, W, sp + 30, 0, 'rgba(10,10,14,.35)'); for (const ry of [ty - sp, ty]) { c.fillStyle = '#0A0A0E'; c.fillRect(0, ry + th, W, 4); c.fillStyle = '#9AA2B2'; c.fillRect(0, ry, W, th); c.fillStyle = 'rgba(255,230,180,.35)'; c.fillRect(0, ry, W, 2); } }
  c.fillStyle = 'rgba(235,240,255,.55)'; for (let k = 0; k < 16; k++) ell(c, hash(k + 5) * W, 1100 + hash(k + 8) * 330, 30 + hash(k) * 40, 5, 'rgba(235,240,255,.35)');
  if (o.scratch) { c.strokeStyle = 'rgba(220,220,230,.6)'; c.lineWidth = 3; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(380 + k * 40, PRZ.tr2 + 6); c.lineTo(400 + k * 40, PRZ.tr2 + 60 + hash(k) * 40); c.stroke(); } }
  // trakcja
  for (const px of [330, 1040]) { fillRR(c, px - 8, 620, 16, 830, 3, '#2E3238'); fillRR(c, px - 8, 650, 120 * (px < 500 ? 1 : -1) + 8, 8, 2, '#2E3238'); }
  c.strokeStyle = 'rgba(30,32,38,.95)'; c.lineWidth = 3; for (const wy of [655, 700]) { c.beginPath(); c.moveTo(0, wy); c.quadraticCurveTo(540, wy + 30, W, wy); c.stroke(); }
  if (o.teke && !o.teke.front) teke(c, o.teke.x ?? 540, o.teke.y ?? PRZ.tr2, o.teke.s ?? .3, lt, o.teke);
  // peron
  c.fillStyle = '#8A8C90'; c.fillRect(0, 1440, W, 30); c.fillStyle = '#E8C020'; c.fillRect(0, 1470, W, 22); c.fillStyle = 'rgba(0,0,0,.25)'; for (let k = 0; k < 40; k++) circ(c, k * 28 + 14, 1481, 4, 'rgba(0,0,0,.25)');
  c.fillStyle = '#4A4C52'; c.fillRect(0, 1492, W, 430); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; for (let r = 0; r < 9; r++) { c.beginPath(); c.moveTo(0, 1540 + r * 50); c.lineTo(W, 1540 + r * 50); c.stroke(); } for (let q = 0; q < 14; q++) { c.beginPath(); c.moveTo(q * 90, 1492); c.lineTo(q * 90 - 40, H); c.stroke(); }
  for (let k = 0; k < 9; k++) ell(c, hash(k + 40) * W, 1520 + hash(k + 41) * 380, 50 + hash(k) * 60, 9, 'rgba(235,240,255,.55)');
  for (let k = 0; k < 8; k++) ell(c, 560 + k * 46, 1820 - k * 36 + (k % 2) * 16, 9, 15, 'rgba(20,22,28,.45)'); // ślady butów w śniegu
  // wiata
  fillRR(c, 20, 1150, 540, 30, 4, '#2E3440'); fillRR(c, 20, 1146, 540, 8, 3, 'rgba(240,244,255,.9)'); for (const px of [30, 540]) fillRR(c, px, 1180, 14, 590, 3, '#2E3440');
  c.fillStyle = 'rgba(150,180,210,.14)'; c.fillRect(44, 1180, 496, 470); c.strokeStyle = 'rgba(200,220,240,.25)'; c.lineWidth = 3; c.strokeRect(44, 1180, 496, 470); c.beginPath(); c.moveTo(100, 1200); c.lineTo(160, 1300); c.moveTo(380, 1220); c.lineTo(430, 1300); c.stroke();
  // citylight z naszą stroną
  fillRR(c, 52, 1300, 170, 300, 8, '#14161D'); siteScreen(c, 60, 1308, 154, 284, lt); c.fillStyle = 'rgba(255,255,255,.06)'; c.fillRect(60, 1308, 154, 284);
  // tablica LED pod daszkiem
  fillRR(c, 250, 1186, 270, 96, 8, '#0A0A0C'); fillRR(c, 258, 1194, 254, 80, 4, '#050506'); txt(c, '8  ▸ PĘTLA', 270, 1222, 24, '#FFB020', 900, 'left'); txt(c, o.mins || '3 min', 386, 1262, 30, (o.mins || '').includes('∞') ? '#FF4A30' : '#FFB020', 900);
  // ławka, kosz, słupek przystanku
  fillRR(c, 250, 1600, 270, 18, 6, '#6A4A30'); fillRR(c, 250, 1560, 270, 14, 6, '#6A4A30'); fillRR(c, 270, 1618, 10, 60, 2, '#2E3440'); fillRR(c, 490, 1618, 10, 60, 2, '#2E3440'); fillRR(c, 250, 1594, 270, 8, 3, 'rgba(240,244,255,.85)');
  fillRR(c, 930, 1600, 64, 100, 10, '#2C4A3A'); fillRR(c, 924, 1592, 76, 14, 6, '#1E3428'); fillRR(c, 924, 1588, 76, 6, 3, 'rgba(240,244,255,.85)');
  fillRR(c, 752, 1180, 10, 560, 3, '#9A9EA6'); fillRR(c, 710, 1170, 94, 94, 8, '#F2F2F2'); fillRR(c, 718, 1178, 78, 78, 6, '#1F8A4C'); txt(c, 'Z', 757, 1232, 56, '#F2F2F2', 900); fillRR(c, 716, 1272, 82, 120, 4, '#F2F2EE'); for (let k = 0; k < 7; k++) fillRR(c, 724, 1284 + k * 14, 66 - hash(k) * 20, 5, 2, '#5A5E66');
  // latarnie na peronie
  for (let i = 2; i < 4; i++) { const [lx, ly] = PRZ.lamps[i], on = L[i]; fillRR(c, lx - 9, ly - 720, 18, 760, 4, '#25282E'); fillRR(c, lx - 9, ly - 730, 90, 14, 6, '#25282E'); fillRR(c, lx + 50, ly - 724, 60, 24, 10, '#25282E'); ell(c, lx + 80, ly - 698, 26, 7, on > .05 ? '#FFE6A8' : '#2A2C32');
    if (on > .02) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createLinearGradient(0, ly - 700, 0, ly + 300); g.addColorStop(0, `rgba(255,200,120,${.32 * on})`); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(lx + 56, ly - 698); c.lineTo(lx - 180, ly + 340); c.lineTo(lx + 340, ly + 340); c.lineTo(lx + 104, ly - 698); c.fill(); c.restore(); } }
  if (o.snow !== false) snowfall(c, lt, 70, .65);
  if (o.kuba) toon(c, o.kuba.x ?? 400, o.kuba.y ?? 1760, o.kuba.s ?? .42, Object.assign({}, KUBAW, { t: lt }, o.kuba));
  if (o.teke && o.teke.front) teke(c, o.teke.x ?? 540, o.teke.y ?? 1600, o.teke.s ?? .5, lt, o.teke);
  const lights = PRZ.lamps.map(([lx, ly], i) => ({ x: lx + (i > 1 ? 80 : -22), y: i > 1 ? ly - 200 : ly - 240, r: (i > 1 ? 620 : 300) * clamp(L[i]), a: .75 })).filter((l) => l.r > 5);
  lights.push({ x: 150, y: 960, r: 180, a: .5 }, { x: 890, y: 960, r: 170, a: .5 }, { x: 137, y: 1450, r: 200, a: .4 }, { x: 385, y: 1234, r: 160, a: .4 });
  night(c, .3 + (o.dark || 0) * .55, lights);
}
const KUBAW = { kind: 'kuba', home: false, hat: '#C8202E' };
function phoneBig(c, lt, fn, o = {}) { c.save(); c.translate(540, o.y || 1000); c.rotate(o.rot ?? -.04); circ(c, -150, 400, 170, '#F1C9A5'); fillRR(c, -240, -460, 480, 920, 54, '#0E0F12'); fillRR(c, -222, -442, 444, 884, 42, '#0B0C10'); c.save(); c.beginPath(); rr(c, -222, -442, 444, 884, 42); c.clip(); fn(c); c.restore(); fillRR(c, -60, -430, 120, 28, 14, '#0E0F12'); for (let k = 0; k < 4; k++) fillRR(c, 210, 80 + k * 64, 64, 50, 25, '#F1C9A5'); c.restore(); }
function bubbleChat(c, x, y, w, text, me, a = 1) { c.save(); c.globalAlpha *= a; c.font = '700 30px Inter, sans-serif'; const lines = []; let cur = ''; for (const wd of text.split(' ')) { if (c.measureText(cur + ' ' + wd).width > w - 40 && cur) { lines.push(cur); cur = wd; } else cur = cur ? cur + ' ' + wd : wd; } lines.push(cur); const h = 30 + lines.length * 40; fillRR(c, me ? x - w : x, y, w, h, 24, me ? '#2F7BF6' : '#2A2C34'); lines.forEach((l, i) => txt(c, l, (me ? x - w : x) + 22, y + 36 + i * 40, 30, '#FFFFFF', 700, 'left')); c.restore(); return h; }
function smsScreen(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(-222, -442, 444, 884); fillRR(c, -222, -442, 444, 110, 0, '#16181E'); circ(c, -150, -380, 28, '#D98CA8'); txt(c, 'M', -150, -378, 28, '#FFFFFF', 900); txt(c, 'Mama', -100, -380, 32, '#FFFFFF', 900, 'left');
  let y = -290; if (lt > .3) y += bubbleChat(c, -200, y, 360, 'Nie czekaj sam na ostatni tramwaj. Zadzwoń, przyjadę po ciebie.', false, clamp((lt - .3) / .3)) + 20;
  if (lt > 2.2) { const typed = 'Dam radę 👍'.slice(0, Math.floor((lt - 2.2) * 8)); bubbleChat(c, 200, y, 260, typed || ' ', true, 1); }
  txt(c, '22:51', 0, 400, 24, '#6A6E78', 700); }
function callScreen(c, lt) { const g = c.createLinearGradient(0, -442, 0, 442); g.addColorStop(0, '#1A2030'); g.addColorStop(1, '#0A0C12'); c.fillStyle = g; c.fillRect(-222, -442, 444, 884); circ(c, 0, -220, 80, '#D98CA8'); txt(c, 'M', 0, -216, 80, '#FFFFFF', 900); txt(c, 'Mama', 0, -90, 48, '#FFFFFF', 900);
  if (lt < 1.8) txt(c, 'łączenie' + '.'.repeat(1 + Math.floor(lt * 3) % 3), 0, -30, 30, '#9AA0AA', 700); else { fillRR(c, -200, -60, 400, 110, 20, 'rgba(215,38,61,.2)'); txt(c, 'Abonent czasowo', 0, -24, 30, '#FF6A70', 800); txt(c, 'niedostępny', 0, 16, 30, '#FF6A70', 800); }
  circ(c, 0, 300, 56, '#D7263D'); txt(c, '✆', 0, 304, 50, '#FFFFFF', 900); }
function tablicaClose(c, lt, mins, o = {}) { c.fillStyle = '#05070E'; c.fillRect(0, 0, W, H); snowfall(c, lt, 50, .6); fillRR(c, 90, 620, 900, 560, 30, '#2A2E36'); fillRR(c, 120, 650, 840, 500, 20, '#050506');
  for (let r = 0; r < 25; r++) for (let k = 0; k < 42; k++) circ(c, 140 + k * 19.6, 670 + r * 19.6, 3, 'rgba(255,176,32,.05)');
  c.save(); c.shadowColor = '#FFB020'; c.shadowBlur = 20; txt(c, '8', 220, 780, 110, '#FFB020', 900); txt(c, '▸ PĘTLA', 580, 780, 90, '#FFB020', 900); c.shadowColor = o.red ? '#FF3020' : '#FFB020'; txt(c, mins, 540, 1000, 170, o.red ? '#FF3A30' : '#FFB020', 900); c.restore();
  night(c, .2, [{ x: 540, y: 900, r: 700, a: .9 }]); }
function handprints(c, pts, a = 1) { c.save(); c.globalAlpha = a; for (const [x, y, r, s] of pts) { c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s * .55); c.fillStyle = 'rgba(30,26,24,.75)'; c.beginPath(); c.ellipse(0, 0, 26, 30, 0, 0, 7); c.fill(); for (let k = 0; k < 4; k++) { c.save(); c.rotate(-.5 + k * .33); fillRR(c, -6, -80, 12, 52, 6, 'rgba(30,26,24,.75)'); c.restore(); } c.save(); c.rotate(1.2); fillRR(c, -6, -60, 12, 36, 6, 'rgba(30,26,24,.75)'); c.restore(); c.restore(); } c.restore(); }
function podLozkiem(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); fillRR(c, 0, 0, W, 760, 0, '#2A3A6A'); fillRR(c, 0, 720, W, 70, 0, '#5A3A22'); c.fillStyle = '#3E6FB0'; for (let k = 0; k < 18; k++) { c.beginPath(); c.moveTo(k * 64, 760); c.quadraticCurveTo(k * 64 + 32, 820 + (k % 2) * 20, k * 64 + 64, 760); c.fill(); }
  fillRR(c, 0, 1300, W, 620, 0, '#4A3A2E'); for (let k = 0; k < 9; k++) fillRR(c, 0, 1320 + k * 70, W, 4, 0, 'rgba(0,0,0,.25)');
  const e = clamp(o.eyes || 0); if (e > 0) { c.save(); c.globalAlpha = e; c.translate(540, 1080); c.scale(1.15, 1.15); c.rotate(.15); tekeHead(c, lt, { grin: o.grin ?? .9, noBack: false }); c.restore(); }
  const hd = clamp(o.hand || 0); if (hd > 0) { c.save(); c.translate(820, 1300 + (1 - hd) * 60); c.rotate(-.3); fillRR(c, -20, -200 * hd, 40, 220 * hd, 18, '#B4BCC6'); fillRR(c, -44, 0, 88, 54, 22, '#B4BCC6'); for (let k = 0; k < 4; k++) { fillRR(c, -34 + k * 22, 40, 13, 70, 6, '#B4BCC6'); c.fillStyle = '#20242C'; c.beginPath(); c.moveTo(-34 + k * 22, 104); c.lineTo(-27 + k * 22, 126); c.lineTo(-21 + k * 22, 104); c.fill(); } c.restore(); }
  night(c, .5, [{ x: 540, y: 1100, r: 600, a: .5 }]); }
function oknoNaPrzystanek(c, lt, o = {}) { c.save(); c.translate(540, 980); c.scale(.82, .82); c.translate(-540, -960); przystanekNoc(c, lt, { mins: o.mins || '∞ min', lamp: .3, snow: true }); c.restore(); c.fillStyle = 'rgba(160,190,220,.08)'; c.fillRect(0, 0, W, H);
  c.fillStyle = '#E8E4DA'; c.fillRect(0, 0, W, 120); c.fillRect(0, 1780, W, 140); c.fillRect(0, 0, 90, H); c.fillRect(990, 0, 90, H); c.fillRect(530, 0, 20, H); c.fillRect(0, 900, W, 20);
  for (const sx of [0, 1]) { c.fillStyle = 'rgba(200,60,60,.85)'; c.beginPath(); c.moveTo(sx * 1080, 0); c.quadraticCurveTo(sx ? 900 : 180, 900, sx * 1080, 1920); c.lineTo(sx ? 1080 : 0, 1920); c.fill(); }
  if (o.slap) { handprints(c, [[760, 600, -.2, 1.6 * clamp(o.slap)]], clamp(o.slap)); }
  night(c, .35, [{ x: 540, y: 900, r: 700, a: .7 }]); }
function kartaTeke(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#7AA0FF'; c.shadowBlur = 26; txt(c, 'TEKE TEKE', 540, 330, 116, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z torów', 540, 418, 32, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(160, 480); c.scale(760 / 1080, 750 / 1080); c.translate(0, -720); przystanekNoc(c, lt, { lamps: [.55, .55, 1, 0], teke: { front: true, x: 520, y: 1740, s: .72, head: { grin: .7 } }, snow: true }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: nocą na torach', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'CZEGO NIE ZNOSI: gdy ktoś czeka sam', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
function tekeTxt(c, lt, t0, x, y, size = 80, rot = -.05) { if (lt < t0) return; const p = eout(clamp((lt - t0) / .2)); c.save(); c.globalAlpha = p * (.75 + .25 * Math.sin(lt * 14)); c.translate(x + Math.sin(lt * 40) * 3, y); c.rotate(rot); c.font = `italic 900 ${size}px Inter, sans-serif`; c.textAlign = 'center'; c.lineWidth = 10; c.strokeStyle = '#000'; c.strokeText('teke… teke…', 0, 0); c.fillStyle = '#D8E0EC'; c.fillText('teke… teke…', 0, 0); c.restore(); }


// ===================== ŁOWCA SKÓR: rysunki =====================
function karetka(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s);
  ell(c, 0, 8, 420, 26, 'rgba(0,0,0,.45)');
  fillRR(c, -400, -330, 640, 300, 26, '#F2F2EE'); c.fillStyle = '#F2F2EE'; c.beginPath(); c.moveTo(240, -330); c.lineTo(330, -330); c.quadraticCurveTo(400, -240, 410, -150); c.lineTo(410, -30); c.lineTo(240, -30); c.fill();
  c.fillStyle = '#1A2432'; c.beginPath(); c.moveTo(262, -310); c.lineTo(322, -310); c.quadraticCurveTo(372, -240, 380, -170); c.lineTo(262, -170); c.fill();
  fillRR(c, -400, -150, 810, 34, 0, '#D7263D'); for (let k = 0; k < 16; k++) fillRR(c, -400 + k * 50, -112, 25, 22, 0, k % 2 ? '#F2C020' : '#2A60C8');
  fillRR(c, -360, -300, 140, 100, 10, '#1A2432'); fillRR(c, -200, -300, 140, 100, 10, '#1A2432'); c.strokeStyle = '#C8CCD2'; c.lineWidth = 4; c.strokeRect(-130, -310, 4, 280);
  txt(c, 'AMBULANS', -40, -168, 44, '#D7263D', 900); fillRR(c, 90, -280, 70, 70, 6, '#2A60C8'); fillRR(c, 116, -270, 18, 50, 2, '#FFF'); fillRR(c, 100, -254, 50, 18, 2, '#FFF');
  txt(c, '999', 180, -180, 40, '#D7263D', 900);
  for (const wx of [-250, 270]) { circ(c, wx, -30, 62, '#121418'); circ(c, wx, -30, 30, '#8A8E96'); }
  fillRR(c, 390, -110, 26, 30, 6, '#FFE6A8');
  const on = o.lights !== false; const ph = Math.floor(lt * 8) % 2; fillRR(c, -140, -360, 220, 30, 10, '#2A2E36'); fillRR(c, -130, -356, 90, 22, 8, on && ph ? '#4A90FF' : '#1A3A7A'); fillRR(c, -30, -356, 90, 22, 8, on && !ph ? '#4A90FF' : '#1A3A7A');
  if (on) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(ph ? -85 : 15, -345, 5, ph ? -85 : 15, -345, 380); g.addColorStop(0, 'rgba(80,140,255,.55)'); g.addColorStop(1, 'rgba(80,140,255,0)'); c.fillStyle = g; c.fillRect(-500, -720, 1000, 800); c.restore(); }
  c.restore(); }
function karawan(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s);
  ell(c, 0, 8, 440, 24, 'rgba(0,0,0,.5)');
  fillRR(c, -430, -250, 620, 220, 22, '#0C0D10'); c.fillStyle = '#0C0D10'; c.beginPath(); c.moveTo(190, -250); c.lineTo(280, -250); c.quadraticCurveTo(360, -170, 430, -140); c.lineTo(430, -30); c.lineTo(190, -30); c.fill();
  c.fillStyle = '#1A2230'; c.beginPath(); c.moveTo(212, -232); c.lineTo(272, -232); c.quadraticCurveTo(320, -180, 340, -150); c.lineTo(212, -150); c.fill();
  fillRR(c, -400, -232, 560, 110, 8, '#1C1A16'); c.fillStyle = '#E8E4D8'; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-400 + k * 62, -232); c.quadraticCurveTo(-370 + k * 62, -180, -400 + k * 62 + 62, -232); c.fill(); } c.fillStyle = 'rgba(230,226,216,.35)'; c.fillRect(-400, -232, 560, 110);
  txt(c, 'ZAKŁAD POGRZEBOWY', -110, -94, 30, '#C9A54A', 900); c.strokeStyle = '#C9A54A'; c.lineWidth = 6; c.beginPath(); c.moveTo(130, -100); c.lineTo(130, -50); c.moveTo(112, -86); c.lineTo(148, -86); c.stroke();
  for (const wx of [-280, 290]) { circ(c, wx, -30, 58, '#060608'); circ(c, wx, -30, 26, '#5A5E66'); }
  fillRR(c, 412, -110, 22, 24, 6, o.lights ? '#FFE6A8' : '#3A3A30');
  if (o.driver) { c.save(); c.translate(270, -190); c.scale(.28, .28); toonHead(c, { kind: 'zly', expr: 'grin', t: lt, look: -1 }, toonPal({ kind: 'zly' })); c.restore(); }
  c.restore(); }
// ratownik – własny rysunek (stopy w 0,0; wysokość ok. 1250 j.)
function ratHead(c, lt, o = {}) { const t = lt, ex = o.expr || 'grin';
  // włosy z tyłu i boki
  fillRR(c, -160, -190, 320, 230, 110, '#3A3430');
  toonHead(c, { kind: 'zly', expr: ex, t, look: o.look || 0, talk: o.talk, noBlink: o.noBlink }, Object.assign({}, toonPal({ kind: 'zly' }), { skin: '#E2C2A4' }));
  // fryzura: krótko, zakola, siwe skronie
  c.fillStyle = '#3A3430'; c.beginPath(); c.moveTo(-150, -60); c.quadraticCurveTo(-170, -200, -40, -190); c.quadraticCurveTo(-10, -150, 20, -176); c.quadraticCurveTo(150, -210, 152, -60); c.quadraticCurveTo(130, -150, 60, -150); c.quadraticCurveTo(0, -130, -40, -150); c.quadraticCurveTo(-120, -150, -150, -60); c.fill();
  c.fillStyle = 'rgba(200,200,200,.6)'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 150, -60); c.quadraticCurveTo(sx * 156, -110, sx * 140, -130); c.lineTo(sx * 132, -60); c.fill(); }
  // okulary w cienkiej oprawce z odblaskiem
  c.strokeStyle = '#1A1A1E'; c.lineWidth = 5; for (const sx of [-1, 1]) { c.beginPath(); rr(c, sx * 60 - 46, -42, 92, 72, 18); c.stroke(); } c.beginPath(); c.moveTo(-14, -14); c.quadraticCurveTo(0, -24, 14, -14); c.stroke();
  const gl = o.glint ?? (.5 + .5 * Math.sin(t * 1.3)); c.fillStyle = `rgba(200,230,255,${.18 + .5 * gl})`; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 60 - 30, -36); c.lineTo(sx * 60 - 6, -36); c.lineTo(sx * 60 - 34, 20); c.lineTo(sx * 60 - 42, 6); c.fill(); }
  if (o.phone) { c.save(); c.translate(160, 10); c.rotate(.15); fillRR(c, -30, -90, 60, 160, 12, '#14161D'); fillRR(c, -24, -80, 48, 136, 8, '#2A60C8'); c.restore(); fillRR(c, 120, 60, 70, 50, 20, '#7FB2E6'); }
  // maseczka zsunięta pod brodę
  if (o.mask !== false) { c.fillStyle = '#8FC6D8'; c.beginPath(); c.moveTo(-110, 150); c.quadraticCurveTo(0, 210, 110, 150); c.lineTo(100, 186); c.quadraticCurveTo(0, 236, -100, 186); c.fill(); c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-100, 168); c.quadraticCurveTo(0, 214, 100, 168); c.stroke(); }
}
function ratownik(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s); const t = lt, br = Math.sin(t * 2) * 4, wk = o.walk != null ? Math.sin(o.walk) : 0;
  ell(c, 0, 0, 200, 24, 'rgba(0,0,0,.4)');
  // nogi: granatowe spodnie z odblaskiem, czarne buty
  for (const sx of [-1, 1]) { c.save(); c.translate(sx * 66, -380); c.rotate(sx * wk * .12); fillRR(c, -58, 0, 116, 350, 30, '#1E2A44'); fillRR(c, -58, 220, 116, 26, 4, '#C8CCB4'); fillRR(c, -58, 226, 116, 8, 2, 'rgba(255,255,255,.7)'); fillRR(c, -64, 330, 150 * (sx > 0 ? 1 : 1), 60, 26, '#0E0F12'); fillRR(c, -60, 374, 146, 14, 6, '#2A2C30'); c.restore(); }
  // tułów: czerwona kurtka
  c.save(); c.translate(0, 90 + br); c.scale(1.14, 1); fillRR(c, -190, -930, 380, 500, 70, '#C42A26'); fillRR(c, -190, -560, 380, 120, 40, '#A82220');
  // odblaski (pas poziomy + szelki)
  fillRR(c, -190, -640, 380, 40, 4, '#C8CCB4'); fillRR(c, -190, -628, 380, 12, 2, 'rgba(255,255,255,.8)'); txt(c, 'RATOWNIK MEDYCZNY', 0, -611, 26, '#8A1A1A', 900); for (const sx of [-1, 1]) { fillRR(c, sx * 110 - 20, -920, 40, 290, 4, '#C8CCB4'); fillRR(c, sx * 110 - 6, -920, 12, 290, 2, 'rgba(255,255,255,.8)'); }
  // zamek, kołnierz, naszywki
  c.strokeStyle = '#6A1414'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, -900); c.lineTo(0, -440); c.stroke(); for (let k = 0; k < 20; k++) fillRR(c, -6, -890 + k * 22, 12, 6, 2, '#8A1A1A');
  for (const sx of [-1, 1]) { c.fillStyle = '#A82220'; c.beginPath(); c.moveTo(sx * 4, -930); c.lineTo(sx * 120, -950); c.lineTo(sx * 80, -860); c.fill(); }
  
  fillRR(c, 70, -820, 46, 46, 6, '#F2F2EE'); fillRR(c, 87, -814, 12, 34, 2, '#2A60C8'); fillRR(c, 76, -803, 34, 12, 2, '#2A60C8');
  // identyfikator na smyczy
  c.strokeStyle = '#2A60C8'; c.lineWidth = 6; c.beginPath(); c.moveTo(-60, -920); c.quadraticCurveTo(-40, -780, -20, -720); c.stroke(); fillRR(c, -60, -722, 80, 106, 8, '#F2F2EE'); fillRR(c, -50, -712, 32, 40, 3, '#9AA2AE'); fillRR(c, -12, -708, 24, 6, 2, '#5A5E66'); fillRR(c, -12, -696, 24, 6, 2, '#5A5E66'); fillRR(c, -50, -660, 60, 8, 2, '#5A5E66'); fillRR(c, -50, -644, 46, 8, 2, '#5A5E66');
  // radiotelefon na piersi
  fillRR(c, 96, -770, 50, 96, 10, '#15161A'); fillRR(c, 112, -810, 10, 44, 4, '#15161A'); circ(c, 140, -756, 6, Math.floor(t * 3) % 2 ? '#40FF60' : '#1A5A2A'); for (let k = 0; k < 4; k++) fillRR(c, 104, -740 + k * 12, 34, 4, 2, '#3A3C44');
  // stetoskop na szyi
  c.strokeStyle = '#1A1A1E'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(-90, -935); c.quadraticCurveTo(-120, -820, -60, -800); c.moveTo(90, -935); c.quadraticCurveTo(110, -850, 50, -880); c.stroke(); circ(c, -60, -800, 18, '#B4B8C0'); circ(c, -60, -800, 10, '#6A6E78');
  // ręce: rękawy z odblaskiem, niebieskie rękawiczki
  const handR = o.syringe ? [190, -560] : [206, -470], handL = o.bag ? [-210, -470] : [-206, -470];
  for (const [sx, hx, hy] of [[-1, ...handL], [1, ...handR]]) { c.strokeStyle = '#C42A26'; c.lineWidth = 100; c.beginPath(); c.moveTo(sx * 170, -880); c.quadraticCurveTo(sx * 230, -700, hx, hy - 30); c.stroke(); c.strokeStyle = '#C8CCB4'; c.lineWidth = 102; c.save(); c.setLineDash([24, 400]); c.lineDashOffset = -260; c.beginPath(); c.moveTo(sx * 170, -880); c.quadraticCurveTo(sx * 230, -700, hx, hy - 30); c.stroke(); c.restore(); circ(c, hx, hy, 50, '#7FB2E6'); fillRR(c, hx - 52, hy - 46, 104, 24, 8, '#6A9ED4'); for (let k = 0; k < 3; k++) fillRR(c, hx - 30 + k * 22, hy + 30, 16, 34, 8, '#7FB2E6'); }
  c.lineCap = 'butt';
  if (o.syringe) { c.save(); c.translate(handR[0] + 10, handR[1] - 20); c.rotate(-.25); fillRR(c, -14, -170, 28, 150, 5, 'rgba(230,240,255,.9)'); c.fillStyle = 'rgba(240,200,60,.9)'; c.fillRect(-10, -120, 20, 96); for (let k = 0; k < 6; k++) c.fillRect(-14, -160 + k * 22, 10, 3); fillRR(c, -5, -240, 10, 80, 2, '#8A8E96'); fillRR(c, -26, -250, 52, 14, 4, '#8A8E96'); c.fillStyle = '#C8CCD2'; c.fillRect(-1.5, -24, 3, 80); c.restore(); }
  if (o.bag) { fillRR(c, -330, -470, 220, 160, 20, '#E06A1A'); fillRR(c, -330, -470, 220, 30, 10, '#B4520E'); fillRR(c, -244, -440, 48, 48, 6, '#F2F2EE'); fillRR(c, -228, -432, 16, 32, 2, '#D7263D'); fillRR(c, -236, -424, 32, 16, 2, '#D7263D'); c.strokeStyle = '#3A2A1A'; c.lineWidth = 10; c.beginPath(); c.moveTo(-290, -470); c.quadraticCurveTo(-220, -540, -150, -470); c.stroke(); }
  // szyja i głowa
  c.scale(1 / 1.14, 1); fillRR(c, -56, -990, 112, 80, 20, '#D8B698'); c.save(); c.translate(0, -1120); c.scale(.92, .92); c.rotate((o.tilt || 0) + Math.sin(t * .9) * .02); ratHead(c, t, o); c.restore();
  c.restore(); c.restore(); }

// ---------- dziadek ----------
const DZIADEK = { kind: 'sasiad', hair: '#D8D8D8', cloth: '#7A5A3A' };
function dziadekFace(c, o = {}) { // w układzie głowy toonHead
  c.fillStyle = '#E8E8E8'; c.beginPath(); c.moveTo(-70, 58); c.quadraticCurveTo(-40, 40, 0, 56); c.quadraticCurveTo(40, 40, 70, 58); c.quadraticCurveTo(60, 86, 30, 76); c.quadraticCurveTo(0, 70, -30, 76); c.quadraticCurveTo(-60, 86, -70, 58); c.fill();
  c.strokeStyle = '#6A5A4A'; c.lineWidth = 5; for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 60, 4, 40, 34, 0, 0, 7); c.stroke(); } c.beginPath(); c.moveTo(-20, 0); c.lineTo(20, 0); c.stroke();
  c.strokeStyle = 'rgba(120,80,60,.35)'; c.lineWidth = 3; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(-70, -96 - k * 12); c.quadraticCurveTo(0, -104 - k * 12, 70, -96 - k * 12); c.stroke(); }
  c.fillStyle = '#E8E8E8'; c.beginPath(); c.ellipse(0, -150, 120, 30, 0, Math.PI, 0); c.fill(); }
function dziadek(c, x, y, s, lt, o = {}) { toon(c, x, y, s, Object.assign({}, DZIADEK, { t: lt, noBlush: true }, o)); c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, -780 + Math.sin(lt * 2.2) * 3); dziadekFace(c, o); c.restore(); }
function dziadekLezy(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s);
  c.save(); c.translate(-250, -40); c.rotate(-.25); fillRR(c, -120, -70, 240, 130, 50, '#F2EEE4'); c.restore();
  c.save(); c.translate(-230, -110); c.rotate(-.35); c.scale(.62, .62); toonHead(c, Object.assign({ kind: 'sasiad', expr: o.expr || 'tired', t: lt, noBlush: true }, o), toonPal(DZIADEK)); dziadekFace(c, o); c.restore();
  // kołdra w kratę
  const br = Math.sin(lt * (o.fast ? 5 : 1.6)) * (o.breath ?? 6); c.save(); c.beginPath(); c.moveTo(-140, 40); c.quadraticCurveTo(-120, -60 - br, 60, -60 - br); c.quadraticCurveTo(300, -50, 330, 40); c.closePath(); c.clip(); c.fillStyle = '#8A2A2A'; c.fillRect(-160, -140, 520, 200); c.strokeStyle = 'rgba(240,220,160,.4)'; c.lineWidth = 8; for (let k = -6; k < 12; k++) { c.beginPath(); c.moveTo(-160 + k * 40, -140); c.lineTo(-160 + k * 40, 60); c.stroke(); c.beginPath(); c.moveTo(-160, -140 + k * 30); c.lineTo(360, -140 + k * 30); c.stroke(); } c.restore();
  if (o.hand) { fillRR(c, -60, -70 - br, 70, 40, 18, '#E0AE88'); }
  c.restore(); }
// ---------- ŁÓDŹ: ulica przed kamienicą ----------
function maluch(c, x, y, s, col = '#B8302A') { c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 6, 200, 16, 'rgba(0,0,0,.4)'); fillRR(c, -190, -110, 380, 90, 40, col); c.fillStyle = col; c.beginPath(); c.moveTo(-120, -106); c.quadraticCurveTo(-90, -200, 0, -200); c.quadraticCurveTo(90, -200, 120, -106); c.fill(); fillRR(c, -96, -186, 84, 70, 14, '#1A2232'); fillRR(c, 4, -186, 84, 70, 14, '#1A2232'); c.fillStyle = 'rgba(240,244,255,.95)'; c.beginPath(); c.ellipse(0, -198, 110, 22, 0, Math.PI, 0); c.fill(); fillRR(c, -190, -112, 380, 12, 6, 'rgba(240,244,255,.9)'); for (const wx of [-120, 120]) { circ(c, wx, -20, 40, '#101114'); circ(c, wx, -20, 18, '#8A8E96'); } fillRR(c, 176, -80, 18, 18, 4, '#FFE6A8'); c.restore(); }
function ulicaLodz(c, lt, o = {}) {
  const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#03050B'); sky.addColorStop(1, '#1A2038'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 40; k++) circ(c, hash(k + 3) * W, hash(k + 8) * 300, 1.4, 'rgba(255,255,255,.5)');
  circ(c, 180, 130, 40, '#E8ECF4'); circ(c, 196, 120, 36, 'rgba(26,32,56,.4)');
  // dachy w tle z kominami i antenami
  c.fillStyle = '#0C0F18'; for (let k = 0; k < 8; k++) { const x0 = k * 150 - 20, h0 = 200 + hash(k + 40) * 80; c.fillRect(x0, h0, 150, 120); fillRR(c, x0 + 30, h0 - 50, 26, 60, 2, '#0C0F18'); c.strokeStyle = '#0C0F18'; c.lineWidth = 3; c.beginPath(); c.moveTo(x0 + 100, h0); c.lineTo(x0 + 100, h0 - 70); c.moveTo(x0 + 80, h0 - 60); c.lineTo(x0 + 120, h0 - 60); c.moveTo(x0 + 85, h0 - 45); c.lineTo(x0 + 115, h0 - 45); c.stroke(); }
  kamienica(c, -30, 330, 600, '#6A3A2A', 5, lt); kamienica(c, 560, 290, 560, '#5A4E48', 17, lt);
  // parter: brama, sklep, graffiti
  fillRR(c, -30, 900, 1130, 160, 0, '#3A2E28'); c.fillStyle = 'rgba(0,0,0,.2)'; for (let k = 0; k < 40; k++) c.fillRect(k * 30, 900, 2, 160);
  c.fillStyle = '#0E0A08'; c.beginPath(); c.moveTo(330, 1060); c.lineTo(330, 960); c.arc(410, 960, 80, Math.PI, 0); c.lineTo(490, 1060); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,190,110,.22)'; c.fillRect(345, 930, 130, 130); c.restore(); c.strokeStyle = '#2A2A2E'; c.lineWidth = 5; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(340 + k * 28, 900); c.lineTo(340 + k * 28, 1060); c.stroke(); }
  fillRR(c, 600, 930, 300, 130, 4, '#14161C'); fillRR(c, 610, 940, 280, 110, 3, 'rgba(255,220,150,.25)'); for (let r = 0; r < 3; r++) { fillRR(c, 616, 975 + r * 30, 268, 5, 1, '#5A4A3A'); for (let k = 0; k < 12; k++) fillRR(c, 622 + k * 22, 955 + r * 30, 14, 20, 3, ['#C8302A', '#E8C040', '#3A8A4A', '#E8E4D8', '#2A5AA8'][(k + r) % 5]); } fillRR(c, 600, 880, 300, 50, 4, '#2A4A2A'); txt(c, 'SPOŻYWCZY', 750, 914, 30, '#E8E0B0', 900);
  c.save(); c.translate(140, 950); c.rotate(-.06); txt(c, 'ŁKS', -40, 0, 54, 'rgba(220,40,50,.7)', 900); txt(c, 'WIDZEW', 70, 34, 36, 'rgba(240,240,240,.55)', 900); c.restore();
  fillRR(c, 500, 860, 120, 40, 6, '#2A5AA8'); txt(c, 'BAŁUTY', 560, 888, 22, '#FFFFFF', 900); txt(c, '12', 410, 870, 30, '#E8E0B0', 900);
  // chodnik
  c.fillStyle = '#4A4C52'; c.fillRect(0, 1060, W, 120); c.fillStyle = 'rgba(235,240,255,.8)'; c.fillRect(0, 1056, W, 10); c.fillStyle = '#7A7C80'; c.fillRect(0, 1176, W, 18); for (let k = 0; k < 14; k++) ell(c, hash(k + 7) * W, 1100 + hash(k) * 70, 40 + hash(k + 2) * 40, 7, 'rgba(235,240,255,.6)');
  // latarnia stylowa
  const lampOn = o.lamp ?? 1; fillRR(c, 960, 560, 16, 600, 4, '#1A1C20'); fillRR(c, 944, 1120, 48, 50, 8, '#1A1C20'); c.fillStyle = '#1A1C20'; c.beginPath(); c.moveTo(930, 540); c.lineTo(1006, 540); c.lineTo(992, 470); c.lineTo(944, 470); c.fill(); fillRR(c, 944, 480, 48, 56, 4, lampOn ? '#FFE0A0' : '#2A2C32');
  if (lampOn) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(968, 510, 10, 968, 700, 520); g.addColorStop(0, 'rgba(255,200,120,.32)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(440, 300, 640, 1000); c.restore(); }
  // kontener i drzewo
  fillRR(c, 60, 1000, 150, 110, 10, '#2A4A3A'); fillRR(c, 54, 990, 162, 18, 6, '#1E3428'); fillRR(c, 54, 986, 162, 8, 4, 'rgba(240,244,255,.85)');
  // jezdnia z kocimi łbami
  c.fillStyle = '#22242A'; c.fillRect(0, 1194, W, H - 1194); for (let r = 0; r < 26; r++) for (let q = 0; q < 26; q++) fillRR(c, q * 44 + (r % 2) * 22, 1200 + r * 28, 38, 22, 8, `rgba(255,255,255,${.03 + hash(r * 26 + q) * .03})`);
  c.fillStyle = '#7A7E88'; c.fillRect(0, 1560, W, 6); c.fillRect(0, 1620, W, 6); for (let k = 0; k < 18; k++) { c.fillStyle = 'rgba(235,240,255,.85)'; c.beginPath(); c.ellipse(k * 64 + hash(k) * 20, 1198, 40 + hash(k + 1) * 30, 16 + hash(k + 2) * 14, 0, Math.PI, 0); c.fill(); } ell(c, 900, 1760, 90, 26, '#18191C'); c.strokeStyle = '#3A3C42'; c.lineWidth = 4; for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(830, 1760 + k * 9); c.lineTo(970, 1760 + k * 9); c.stroke(); } c.strokeStyle = 'rgba(10,10,14,.55)'; c.lineWidth = 26; for (const ty of [1700, 1860]) { c.beginPath(); c.moveTo(0, ty); c.quadraticCurveTo(540, ty - 20, W, ty + 10); c.stroke(); } for (let k = 0; k < 8; k++) { const px = 80 + k * 130; c.fillStyle = `rgba(255,${190 + hash(k) * 40},110,.10)`; c.fillRect(px, 1230 + hash(k + 4) * 60, 24, 120); }
  for (let k = 0; k < 10; k++) ell(c, hash(k + 33) * W, 1240 + hash(k + 34) * 600, 60 + hash(k) * 60, 9, 'rgba(235,240,255,.45)');
  if (o.maluch !== false) maluch(c, 180, 1300, .9);
  if (o.karawan) karawan(c, o.karawan.x ?? 760, o.karawan.y ?? 1350, o.karawan.s ?? .85, lt, o.karawan);
  if (o.karetka) karetka(c, o.karetka.x ?? 560, o.karetka.y ?? 1560, o.karetka.s ?? .95, lt, o.karetka);
  if (o.snow !== false) snowfall(c, lt, 70, .65);
  const L = [{ x: 968, y: 620, r: 520 * lampOn, a: .7 }, { x: 410, y: 990, r: 200, a: .5 }, { x: 750, y: 990, r: 220, a: .5 }];
  if (o.karetka && o.karetka.lights !== false) L.push({ x: (o.karetka.x ?? 560) - 40, y: (o.karetka.y ?? 1560) - 320, r: 600, a: .55, tint: Math.floor(lt * 8) % 2 ? 'rgba(60,120,255,.25)' : 'rgba(60,120,255,.08)' });
  night(c, o.dark ?? .38, L.filter((l) => l.r > 5));
}
// ---------- pokój dziadka (PRL) ----------
function rotaryPhone(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const rg = o.ring ? Math.sin(lt * 60) * 4 : 0; c.translate(rg, 0); fillRR(c, -90, -60, 180, 70, 24, '#2E6A4A'); c.fillStyle = '#2E6A4A'; c.beginPath(); c.moveTo(-70, -60); c.lineTo(-50, -100); c.lineTo(50, -100); c.lineTo(70, -60); c.fill(); circ(c, 0, -40, 38, '#F2EEE4'); for (let k = 0; k < 10; k++) { const a = -2.2 + k * .48; circ(c, Math.cos(a) * 26, -40 + Math.sin(a) * 26, 6, '#2E6A4A'); } circ(c, 0, -40, 10, '#2E6A4A'); if (!o.off) { fillRR(c, -110, -140, 220, 44, 22, '#245A3C'); fillRR(c, -120, -150, 60, 60, 24, '#245A3C'); fillRR(c, 60, -150, 60, 60, 24, '#245A3C'); } c.restore(); }
function teaGlass(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -30, -90, 60, 90, 6, 'rgba(190,110,40,.75)'); c.strokeStyle = '#B8902A'; c.lineWidth = 6; c.strokeRect(-34, -70, 68, 72); c.beginPath(); c.arc(42, -36, 22, -1.4, 1.4); c.stroke(); for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-34 + k * 17, -70); c.lineTo(-34 + k * 17, 2); c.stroke(); } fillRR(c, -4, -130, 6, 60, 2, '#C8CCD2'); c.restore(); }
function pokojDziadka(c, lt, o = {}) { const dark = o.dark ?? 0;
  c.fillStyle = '#C9B48A'; c.fillRect(0, 0, W, 1200); for (let r = 0; r < 16; r++) for (let k = 0; k < 12; k++) { const x = k * 96 + (r % 2) * 48, y = r * 80 + 20; c.fillStyle = 'rgba(110,70,30,.14)'; c.beginPath(); c.ellipse(x, y, 12, 24, 0, 0, 7); c.fill(); circ(c, x, y + 30, 5, 'rgba(110,70,30,.14)'); }
  fillRR(c, 0, 0, W, 30, 0, '#E8DCC0');
  // okno z firanką i zasłonami
  fillRR(c, 50, 250, 380, 640, 6, '#EDE8DA'); c.save(); c.beginPath(); c.rect(68, 268, 344, 604); c.clip(); c.fillStyle = '#0A0E1C'; c.fillRect(68, 268, 344, 604); kamienica(c, 40, 420, 400, '#3A2A24', 31, lt); snowfallBox(c, lt, 68, 268, 344, 604, 18);
  if (o.okno) o.okno(c, lt); c.fillStyle = 'rgba(245,245,240,.28)'; c.fillRect(68, 268, 344, 604); c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 2; for (let k = 0; k < 18; k++) { c.beginPath(); c.arc(80 + k * 20, 300, 10, 0, 3.14); c.stroke(); } for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(68 + k * 40, 268); c.quadraticCurveTo(88 + k * 40, 560, 68 + k * 40, 872); c.stroke(); } c.restore();
  c.fillStyle = '#EDE8DA'; c.fillRect(234, 268, 12, 604); c.fillRect(68, 470, 344, 10);
  for (const sx of [0, 1]) { c.fillStyle = '#7A3A22'; c.beginPath(); const bx = sx ? 430 : 50; c.moveTo(bx - 40, 220); c.lineTo(bx + 40, 220); c.quadraticCurveTo(bx + (sx ? -10 : 70), 600, bx + 30, 920); c.lineTo(bx - 40, 920); c.fill(); }
  fillRR(c, 20, 210, 460, 18, 6, '#5A3A22'); fillRR(c, 30, 900, 440, 20, 4, '#E8E4D8');
  // kaloryfer
  fillRR(c, 80, 940, 340, 170, 8, '#E8E4DA'); for (let k = 0; k < 11; k++) fillRR(c, 92 + k * 30, 950, 20, 150, 8, '#D8D2C2');
  wallClock(c, 250, 130, 62, o.hh ?? 2, o.mm ?? 13);
  // meblościanka
  fillRR(c, 500, 200, 570, 990, 6, '#4A2C18'); c.fillStyle = 'rgba(0,0,0,.18)'; for (let k = 0; k < 12; k++) c.fillRect(500, 200 + k * 82, 570, 2);
  fillRR(c, 520, 220, 250, 330, 4, '#2A1A10'); c.fillStyle = 'rgba(180,210,230,.18)'; c.fillRect(526, 226, 238, 318); for (let r = 0; r < 2; r++) for (let k = 0; k < 4; k++) { const gx = 560 + k * 56, gy = 340 + r * 150; c.fillStyle = 'rgba(220,235,255,.55)'; c.beginPath(); c.moveTo(gx - 18, gy - 60); c.lineTo(gx + 18, gy - 60); c.lineTo(gx + 6, gy - 20); c.lineTo(gx + 6, gy); c.lineTo(gx + 16, gy + 6); c.lineTo(gx - 16, gy + 6); c.lineTo(gx - 6, gy); c.lineTo(gx - 6, gy - 20); c.fill(); }
  fillRR(c, 790, 220, 260, 150, 4, '#2A1A10'); const bc = ['#8A2A2A', '#2A4A7A', '#C8A040', '#3A6A3A', '#6A3A6A', '#AA6A2A', '#2A2A2A', '#8A6A4A']; for (let k = 0; k < 14; k++) fillRR(c, 800 + k * 17, 250 + hash(k) * 30, 14, 110 - hash(k) * 30, 2, bc[k % 8]);
  fillRR(c, 790, 390, 260, 160, 4, '#2A1A10'); for (let k = 0; k < 3; k++) { circ(c, 840 + k * 80, 470, 34, '#F2EEE4'); circ(c, 840 + k * 80, 470, 22, ['#2A5AA8', '#B8302A', '#2A7A4A'][k]); }
  // telewizor kineskopowy z naszą stroną
  fillRR(c, 560, 600, 330, 270, 22, '#2A2622'); fillRR(c, 580, 620, 250, 200, 26, '#0A0C10'); if (o.tv !== false) { siteScreen(c, 590, 630, 230, 180, lt); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(590, 630, 230, 180); } for (let k = 0; k < 3; k++) circ(c, 860, 660 + k * 40, 9, '#6A6560'); fillRR(c, 640, 560, 6, 44, 2, '#8A8E96'); fillRR(c, 700, 548, 6, 56, 2, '#8A8E96');
  fillRR(c, 520, 900, 530, 270, 4, '#3A2414'); for (let k = 0; k < 3; k++) { fillRR(c, 540 + k * 172, 920, 156, 230, 4, '#5A3420'); circ(c, 610 + k * 172, 1030, 7, '#C8A040'); }
  holyPic(c, 980, 120, lt);
  // podłoga: klepka w jodełkę + dywan
  c.fillStyle = '#6A4426'; c.fillRect(0, 1190, W, H - 1190); for (let r = 0; r < 20; r++) for (let k = 0; k < 16; k++) { c.save(); c.translate(k * 70 + (r % 2) * 35, 1200 + r * 38); c.rotate(r % 2 ? .5 : -.5); fillRR(c, -30, -8, 60, 16, 2, `rgba(${120 + hash(r * 16 + k) * 40},80,40,.35)`); c.restore(); }
  c.save(); c.translate(560, 1600); fillRR(c, -440, -200, 880, 400, 10, '#7A1E22'); c.strokeStyle = '#E8C060'; c.lineWidth = 8; rr(c, -410, -170, 820, 340, 8); c.stroke(); c.strokeStyle = '#2A3A6A'; c.lineWidth = 14; rr(c, -360, -130, 720, 260, 8); c.stroke(); for (let k = 0; k < 8; k++) { c.save(); c.rotate(k * .785); fillRR(c, -10, -110, 20, 90, 10, '#E8C060'); c.restore(); } circ(c, 0, 0, 40, '#2A3A6A'); c.restore();
  // wersalka
  if (o.wersalka !== false) { fillRR(c, 20, 1180, 640, 120, 20, '#5A6A3A'); fillRR(c, 20, 1120, 640, 80, 30, '#6A7A44'); fillRR(c, 0, 1110, 50, 220, 20, '#4A5A30'); fillRR(c, 630, 1110, 50, 220, 20, '#4A5A30'); c.fillStyle = 'rgba(0,0,0,.12)'; for (let k = 0; k < 8; k++) c.fillRect(40 + k * 78, 1130, 3, 160); }
  if (o.dziadekLezy) dziadekLezy(c, 340, 1200, 1, lt, o.dziadekLezy);
  // stolik
  fillRR(c, 700, 1300, 300, 24, 6, '#4A2C18'); fillRR(c, 720, 1324, 14, 120, 3, '#3A2414'); fillRR(c, 966, 1324, 14, 120, 3, '#3A2414'); c.save(); c.beginPath(); c.ellipse(850, 1298, 140, 14, 0, 0, 7); c.fillStyle = 'rgba(255,255,255,.8)'; c.fill(); c.restore();
  teaGlass(c, 760, 1296, .8); rotaryPhone(c, 880, 1296, .62, lt, o.phone || {}); fillRR(c, 945, 1270, 40, 24, 4, '#F2F2EE'); circ(c, 955, 1282, 4, '#D7263D'); circ(c, 972, 1282, 4, '#D7263D');
  // lampa stojąca
  const lamp = o.lamp ?? 1; fillRR(c, 1010, 820, 10, 480, 3, '#2A2A2A'); ell(c, 1015, 1300, 40, 10, '#2A2A2A'); c.fillStyle = lamp ? '#F2D89A' : '#8A7A5A'; c.beginPath(); c.moveTo(950, 820); c.lineTo(1080, 820); c.lineTo(1050, 720); c.lineTo(980, 720); c.fill();
  // paprotka
  fillRR(c, 440, 1040, 60, 60, 8, '#8A4A2A'); c.strokeStyle = '#3A7A3A'; c.lineWidth = 6; for (let k = 0; k < 9; k++) { const a = -2.8 + k * .32; c.beginPath(); c.moveTo(470, 1040); c.quadraticCurveTo(470 + Math.cos(a) * 60, 1000 + Math.sin(a) * 40, 470 + Math.cos(a) * 110, 1040 + Math.sin(a) * 90 + 60); c.stroke(); }
  if (o.after) o.after(c, lt);
  const lights = []; if (lamp) lights.push({ x: 1015, y: 820, r: 520, a: .8 }); if (o.top) lights.push({ x: 540, y: 600, r: 1400, a: 1 }); lights.push({ x: 240, y: 560, r: 300, a: .35 }); if (o.tv !== false) lights.push({ x: 705, y: 720, r: 260, a: .6 });
  if (o.blue) lights.push({ x: 240, y: 560, r: 420, a: .5, tint: Math.floor(lt * 8) % 2 ? 'rgba(60,120,255,.3)' : 'rgba(60,120,255,.05)' });
  night(c, o.top ? .05 : .35 + dark * .5, lights);
}
// ---------- klatka w łódzkiej kamienicy ----------
function klatkaLodz(c, lt, o = {}) { const fl = o.flicker ? (hash(Math.floor(lt * 12)) > .85 ? .3 : 1) : 1;
  c.fillStyle = '#D9D0B4'; c.fillRect(0, 0, W, H); c.fillStyle = '#3E6A54'; c.fillRect(0, 900, W, 1020); fillRR(c, 0, 890, W, 12, 0, '#2A4A3A');
  c.fillStyle = 'rgba(120,100,70,.25)'; for (let k = 0; k < 12; k++) { const x = hash(k + 5) * W, y = 80 + hash(k + 6) * 760; c.beginPath(); c.ellipse(x, y, 30 + hash(k) * 50, 14 + hash(k + 1) * 20, hash(k + 2), 0, 7); c.fill(); } c.strokeStyle = 'rgba(80,60,40,.4)'; c.lineWidth = 2; for (let k = 0; k < 6; k++) { c.beginPath(); let x = 100 + k * 170, y = 120 + hash(k) * 300; c.moveTo(x, y); for (let j = 0; j < 5; j++) { x += 20 + hash(k * 5 + j) * 30; y += (hash(k + j) - .5) * 40 + 20; c.lineTo(x, y); } c.stroke(); }
  // okno klatki z widokiem na podwórko-studnię
  fillRR(c, 620, 120, 300, 480, 6, '#E8E4DA'); c.save(); c.beginPath(); c.rect(638, 138, 264, 444); c.clip(); c.fillStyle = '#0A0E1A'; c.fillRect(638, 138, 264, 444); kamienica(c, 600, 260, 360, '#3A2A24', 41, lt); snowfallBox(c, lt, 638, 138, 264, 444, 12); if (o.blue) { c.fillStyle = Math.floor(lt * 8) % 2 ? 'rgba(60,120,255,.35)' : 'rgba(60,120,255,.08)'; c.fillRect(638, 138, 264, 444); } c.restore(); c.fillStyle = '#E8E4DA'; c.fillRect(764, 138, 12, 444); c.fillRect(638, 330, 264, 10);
  // drzwi obite skajem
  fillRR(c, 60, 560, 340, 1000, 6, '#2A1A10'); fillRR(c, 76, 576, 308, 970, 4, '#6A3A24'); for (let r = 0; r < 9; r++) for (let k = 0; k < 4; k++) circ(c, 110 + k * 80 + (r % 2) * 40, 640 + r * 100, 7, '#C8A040'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 2; for (let r = 0; r < 9; r++) for (let k = 0; k < 4; k++) { const cx = 110 + k * 80 + (r % 2) * 40, cy = 640 + r * 100; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + 40, cy + 50); c.moveTo(cx, cy); c.lineTo(cx - 40, cy + 50); c.stroke(); }
  fillRR(c, 300, 1040, 60, 22, 8, '#C8A040'); fillRR(c, 320, 1070, 20, 40, 4, '#8A7A40'); circ(c, 230, 760, 10, '#14161B'); circ(c, 230, 760, 5, '#6A7A9A'); fillRR(c, 190, 640, 80, 50, 6, '#E8E0C8'); txt(c, '12', 230, 676, 34, '#2A1A10', 900); fillRR(c, 420, 980, 30, 44, 6, '#E8E0C8'); circ(c, 435, 1002, 9, '#B8302A');
  fillRR(c, 80, 1556, 300, 50, 6, '#5A4A3A'); txt(c, 'WITAMY', 230, 1592, 28, '#C8B890', 900);
  // skrzynki pocztowe i licznik
  fillRR(c, 470, 1000, 220, 200, 6, '#5A6A5A'); for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) { fillRR(c, 480 + k * 70, 1010 + r * 62, 62, 54, 4, '#7A8A7A'); fillRR(c, 490 + k * 70, 1020 + r * 62, 42, 6, 2, '#2A2E2A'); txt(c, String(r * 3 + k + 7), 511 + k * 70, 1056 + r * 62, 16, '#F2EEE4', 900); }
  fillRR(c, 470, 720, 170, 220, 6, '#8A8A80'); txt(c, 'LICZNIKI', 555, 760, 22, '#2A2A2A', 900); c.strokeStyle = '#2A2A2A'; c.lineWidth = 3; c.beginPath(); c.moveTo(555, 720); c.lineTo(555, 600); c.lineTo(600, 560); c.stroke();
  // schody w górę z balustradą
  for (let k = 0; k < 11; k++) { const x = 720 + k * 34, y = 1900 - k * 74; fillRR(c, x, y - 74, 1080 - x, 74, 0, '#7A5A3A'); fillRR(c, x, y - 74, 1080 - x, 14, 0, '#9A7A5A'); }
  c.strokeStyle = '#1A1A1A'; c.lineWidth = 6; for (let k = 0; k < 11; k++) { const x = 740 + k * 34, y = 1830 - k * 74; c.beginPath(); c.moveTo(x, y); c.lineTo(x, y - 200); c.stroke(); c.beginPath(); c.arc(x, y - 120, 12, 0, 7); c.stroke(); }
  c.strokeStyle = '#5A3A22'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(720, 1640); c.lineTo(1100, 820); c.stroke(); c.lineCap = 'butt';
  // lastryko
  c.fillStyle = '#8A8478'; c.fillRect(0, 1620, 720, 300); for (let k = 0; k < 160; k++) circ(c, hash(k + 9) * 720, 1630 + hash(k + 10) * 290, 2 + hash(k) * 4, ['#5A544A', '#B4AC9A', '#6A3A2A'][k % 3]);
  // żarówka w koszyczku
  c.strokeStyle = '#1A1A1A'; c.lineWidth = 3; c.beginPath(); c.moveTo(420, 0); c.lineTo(420, 160); c.stroke(); circ(c, 420, 190, 30, fl > .5 ? '#FFF2C0' : '#6A6450'); c.strokeStyle = '#2A2A2A'; for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(420 + k * 12, 160); c.lineTo(420 + k * 16, 222); c.stroke(); }
  if (o.after) o.after(c, lt);
  night(c, .2 + (1 - fl) * .45 + (o.dark || 0), [{ x: 420, y: 200, r: 900 * fl, a: .9 }]);
}
function oknoUlica(c, lt, o = {}) { c.save(); c.translate(540, 980); c.scale(o.z || .86, o.z || .86); c.translate(-540, -960); ulicaLodz(c, lt, o); c.restore();
  c.fillStyle = 'rgba(160,190,220,.06)'; c.fillRect(0, 0, W, H); c.save(); c.globalAlpha = .22; c.strokeStyle = '#FFFFFF'; c.lineWidth = 2; for (let k = 0; k < 28; k++) { c.beginPath(); c.arc(40 + k * 38, 150, 18, 0, 3.14); c.stroke(); } for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(k * 80, 120); c.quadraticCurveTo(k * 80 + 30, 900, k * 80, 1780); c.stroke(); } c.restore();
  c.fillStyle = '#EDE8DA'; c.fillRect(0, 0, W, 110); c.fillRect(0, 1780, W, 140); c.fillRect(0, 0, 80, H); c.fillRect(1000, 0, 80, H); c.fillRect(532, 0, 16, H); c.fillRect(0, 640, W, 16);
  for (const sx of [0, 1]) { c.fillStyle = '#7A3A22'; c.beginPath(); c.moveTo(sx * 1080, 0); c.quadraticCurveTo(sx ? 920 : 160, 900, sx * 1080, 1920); c.lineTo(sx ? 1080 : 0, 1920); c.fill(); }
  fillRR(c, 0, 1760, W, 40, 4, '#E8E4D8'); for (let k = 0; k < 11; k++) fillRR(c, 100 + k * 80, 1810, 50, 110, 8, '#E8E4DA');
  if (o.blue) { c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = Math.floor(lt * 8) % 2 ? 'rgba(60,120,255,.18)' : 'rgba(60,120,255,.04)'; c.fillRect(0, 0, W, H); c.restore(); }
  night(c, .3, [{ x: 540, y: 1000, r: 800, a: .6 }]); }
function kartaLowca(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 220, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4A4A'; c.shadowBlur = 26; txt(c, 'ŁOWCA SKÓR', 540, 330, 112, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z Łodzi', 540, 418, 32, '#E8B13A', 800);
  fillRR(c, 150, 470, 780, 770, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 470, 780, 770, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 480, 760, 750, 16); c.clip(); c.translate(160, 480); c.scale(760 / 1080, 750 / 1080); c.translate(0, -520);
  ulicaLodz(c, lt, { karetka: { x: 300, y: 1560, s: .8 }, karawan: { x: 860, y: 1330, s: .55 }, maluch: false }); ratownik(c, 640, 1980, .62, lt, { syringe: 1 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1300, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1336, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: gdy dzwonisz po karetkę', 540, 1430, 30, '#FFFFFF', 800); txt(c, 'CZEGO NIE ZNOSI: gdy ktoś zostaje przy chorym', 540, 1478, 30, '#FFFFFF', 800); c.restore(); }
function bigRotary(c, lt, digits) { pokojDziadka(c, lt, { lamp: 0, dark: .4 }); c.fillStyle = 'rgba(0,0,0,.55)'; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 1150); c.scale(4.2, 4.2); fillRR(c, -90, -60, 180, 70, 24, '#2E6A4A'); c.fillStyle = '#2E6A4A'; c.beginPath(); c.moveTo(-70, -60); c.lineTo(-50, -100); c.lineTo(50, -100); c.lineTo(70, -60); c.fill(); circ(c, 0, -40, 38, '#F2EEE4'); const rot = Math.max(0, Math.sin(lt * 3)) * 1.2; c.save(); c.translate(0, -40); c.rotate(rot); for (let k = 0; k < 10; k++) { const a = -2.2 + k * .48; circ(c, Math.cos(a) * 26, Math.sin(a) * 26, 6, '#1E4A34'); txt(c, String((k + 1) % 10), Math.cos(a) * 26, Math.sin(a) * 26 + 2, 6, '#F2EEE4', 900); } c.restore(); circ(c, 0, -40, 10, '#2E6A4A'); c.restore();
  c.save(); c.translate(700 - Math.sin(lt * 3) * 60, 1040); fillRR(c, -40, -30, 80, 220, 36, '#F1C9A5'); fillRR(c, -50, 150, 130, 160, 50, '#F1C9A5'); fillRR(c, -50, 230, 160, 120, 40, '#C8202E'); c.restore();
  const n = Math.min(3, Math.floor(lt / 1.1) + 1); for (let k = 0; k < n; k++) { c.save(); c.shadowColor = '#FF3020'; c.shadowBlur = 24; txt(c, '9', 380 + k * 160, 520, 200, '#FF3A30', 900); c.restore(); }
  night(c, .2, [{ x: 540, y: 900, r: 800, a: .8 }]); }
function sluchawka(c, lt) { toonClose(c, lt, 'kuba', 'shock', Object.assign({}, KUBAX, { look: 1, bg: '#1A1410', scene: (cc, l) => pokojDziadka(cc, l, { lamp: 0, dark: .5 }), n: .45, t: lt, sweat: true }));
  c.save(); c.translate(820, 900); c.rotate(.2); fillRR(c, -60, -260, 120, 520, 60, '#245A3C'); fillRR(c, -90, -300, 180, 150, 60, '#2E6A4A'); fillRR(c, -90, 150, 180, 150, 60, '#2E6A4A'); fillRR(c, -60, 180, 120, 230, 50, '#F1C9A5'); c.restore();
  c.strokeStyle = '#1E3A2A'; c.lineWidth = 10; c.beginPath(); c.moveTo(880, 1180); for (let k = 0; k < 10; k++) c.quadraticCurveTo(900 + (k % 2 ? 40 : -40), 1220 + k * 60, 890, 1250 + k * 60); c.stroke(); }

// ===================== LESZY: rysunki =====================
function leszyHead(c, lt, o = {}) { const t = lt, gr = o.grin ?? .5, gl = o.glow ?? 1;
  // korona z poskręcanych gałązek
  c.strokeStyle = '#2A1E16'; c.lineCap = 'round'; for (let k = 0; k < 9; k++) { const a = -2.6 + k * .14 + Math.sin(t * .7 + k) * .03, L = 150 + hash(k + 3) * 140; let x = Math.cos(a) * 110, y = -200 + Math.sin(a) * 40; c.lineWidth = 16 - k % 3 * 3; c.beginPath(); c.moveTo(x * .6, -170); let px = x, py = y; for (let j = 0; j < 4; j++) { px += Math.cos(a + (hash(k * 4 + j) - .5) * 1.2) * L / 4; py += Math.sin(a + (hash(k * 4 + j + 1) - .5) * .8) * L / 4 - 10; c.lineTo(px, py); } c.stroke(); circ(c, px, py, 6, 'rgba(235,240,255,.9)'); }
  // tył: mech i porosty jak włosy
  for (let k = 0; k < 18; k++) { const a = -3.0 + k * .19; c.strokeStyle = k % 2 ? '#2E3A26' : '#3E4E30'; c.lineWidth = 26; c.lineCap = 'round'; c.beginPath(); c.moveTo(Math.cos(a) * 100, -60 + Math.sin(a) * 140); c.quadraticCurveTo(Math.cos(a) * 170, Math.sin(a) * 120 + 40, Math.cos(a) * 150 + Math.sin(lt + k) * 8, 160 + hash(k) * 120); c.stroke(); }
  // twarz z kory (wydłużona)
  const g = c.createLinearGradient(-150, 0, 150, 0); g.addColorStop(0, '#4A3626'); g.addColorStop(.5, '#6A4E36'); g.addColorStop(1, '#3A2A1E'); c.fillStyle = g; c.beginPath(); c.moveTo(-130, -170); c.quadraticCurveTo(0, -230, 130, -170); c.quadraticCurveTo(160, 40, 90, 200); c.quadraticCurveTo(0, 250, -90, 200); c.quadraticCurveTo(-160, 40, -130, -170); c.fill();
  c.strokeStyle = 'rgba(20,12,8,.55)'; c.lineWidth = 4; for (let k = 0; k < 9; k++) { const x0 = -110 + k * 27; c.beginPath(); c.moveTo(x0, -190); c.bezierCurveTo(x0 + 10, -60, x0 - 12, 60, x0 + 4, 210); c.stroke(); }
  // porosty
  for (let k = 0; k < 7; k++) circ(c, -110 + hash(k + 20) * 220, -150 + hash(k + 21) * 320, 10 + hash(k) * 12, 'rgba(150,170,110,.55)');
  // oczodoły-sęki i świecące oczy
  for (const sx of [-1, 1]) { c.fillStyle = '#120A06'; c.beginPath(); c.ellipse(sx * 55, -40, 40, 30, sx * .25, 0, 7); c.fill(); c.strokeStyle = '#2A1A10'; c.lineWidth = 8; c.beginPath(); c.ellipse(sx * 55, -40, 48, 38, sx * .25, 0, 7); c.stroke();
    if (gl > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const eg = c.createRadialGradient(sx * 55, -40, 2, sx * 55, -40, 60); eg.addColorStop(0, `rgba(200,255,120,${.9 * gl})`); eg.addColorStop(1, 'rgba(120,200,60,0)'); c.fillStyle = eg; c.fillRect(sx * 55 - 60, -100, 120, 120); c.restore(); circ(c, sx * 55 + (o.look || 0) * 8, -40, 9, `rgba(230,255,170,${gl})`); } }
  // nos-gałąź
  c.fillStyle = '#3A2A1E'; c.beginPath(); c.moveTo(-14, -10); c.lineTo(14, -10); c.lineTo(6, 70); c.lineTo(-4, 74); c.fill();
  // pęknięcie-usta (uśmiech)
  c.fillStyle = '#0A0604'; c.beginPath(); c.moveTo(-80, 100); c.quadraticCurveTo(0, 100 + 70 * gr, 80, 100); c.quadraticCurveTo(0, 120 + 20 * gr, -80, 100); c.fill(); if (gr > .4) { c.fillStyle = '#C8B890'; for (let k = 0; k < 9; k++) { const x0 = -64 + k * 16; c.beginPath(); c.moveTo(x0, 104 + gr * 8); c.lineTo(x0 + 6, 118 + gr * 26 - Math.abs(k - 4) * 4); c.lineTo(x0 + 12, 104 + gr * 8); c.fill(); } }
  // broda z mchu
  for (let k = 0; k < 16; k++) { const x0 = -90 + k * 12, l = 140 + hash(k + 50) * 160; c.strokeStyle = k % 3 ? '#4A5A36' : '#7A8A5A'; c.lineWidth = 10; c.beginPath(); c.moveTo(x0, 170); c.quadraticCurveTo(x0 + Math.sin(t * 1.2 + k) * 14, 170 + l / 2, x0 + Math.sin(t + k) * 20, 170 + l); c.stroke(); }
  c.lineCap = 'butt'; }
function leszy(c, x, y, s, lt, o = {}) { c.save(); c.globalAlpha *= o.a ?? 1; c.translate(x, y); c.scale(s, s); const t = lt, sw = Math.sin(t * .8) * .03;
  ell(c, 0, 0, 260, 30, 'rgba(0,0,0,.45)');
  // nogi-korzenie
  c.strokeStyle = '#3A2A1E'; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.lineWidth = 60; c.beginPath(); c.moveTo(sx * 50, -700); c.quadraticCurveTo(sx * 80, -300, sx * 70, -30); c.stroke(); c.lineWidth = 16; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(sx * 70, -30); c.quadraticCurveTo(sx * (90 + k * 30), -10, sx * (100 + k * 45), 6); c.stroke(); } }
  // tułów-pień
  c.save(); c.rotate(sw); const tg = c.createLinearGradient(-130, 0, 130, 0); tg.addColorStop(0, '#3A2A1E'); tg.addColorStop(.5, '#5A4230'); tg.addColorStop(1, '#2A1E14'); c.fillStyle = tg; c.beginPath(); c.moveTo(-100, -720); c.quadraticCurveTo(-140, -1050, -90, -1300); c.lineTo(90, -1300); c.quadraticCurveTo(140, -1050, 100, -720); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(15,10,6,.55)'; c.lineWidth = 5; for (let k = 0; k < 8; k++) { const x0 = -90 + k * 26; c.beginPath(); c.moveTo(x0, -1290); c.bezierCurveTo(x0 + 14, -1100, x0 - 14, -900, x0 + 4, -720); c.stroke(); }
  // mech na barkach, huby
  c.fillStyle = '#3E4E2E'; c.beginPath(); c.ellipse(0, -1290, 170, 60, 0, 0, 7); c.fill(); for (const [hx, hy] of [[-110, -1150], [-120, -1080], [108, -980]]) { c.fillStyle = '#C8A060'; c.beginPath(); c.ellipse(hx, hy, 44, 16, 0, Math.PI, 0); c.fill(); c.fillStyle = '#8A6A3A'; c.fillRect(hx - 44, hy - 2, 88, 6); }
  fillRR(c, -170, -1300, 340, 14, 7, 'rgba(235,240,255,.85)');
  // ręce-gałęzie z długimi palcami
  const reach = o.reach || 0; for (const sx of [-1, 1]) { const ex = sx * (260 + reach * 180), ey = -900 + reach * -120, hx = sx * (300 + reach * 300), hy = -600 - reach * 260; c.strokeStyle = '#3A2A1E'; c.lineWidth = 36; c.beginPath(); c.moveTo(sx * 120, -1250); c.quadraticCurveTo(ex, ey - 200, ex, ey); c.quadraticCurveTo(ex + sx * 20, ey + 150, hx, hy); c.stroke();
    c.lineWidth = 10; for (let k = 0; k < 5; k++) { const a = (sx > 0 ? 1.2 : 1.94) + (k - 2) * .28 + Math.sin(t * 2 + k) * .05; c.beginPath(); c.moveTo(hx, hy); const mx = hx + Math.cos(a) * 90, my = hy + Math.sin(a) * 90; c.quadraticCurveTo(mx + sx * 10, my, hx + Math.cos(a) * 170, hy + Math.sin(a) * 170); c.stroke(); } }
  c.lineCap = 'butt';
  c.save(); c.translate(0, -1440); c.scale(.95, .95); leszyHead(c, t, o.head || {}); c.restore(); c.restore();
  c.restore(); }
function swierk(c, x, y, h, col = '#0E1A16', sn = .55) { fillRR(c, x - h * .02, y - h * .3, h * .04, h * .3, 2, '#1A120C'); const n = 9;
  for (let k = 0; k < n; k++) { const f = k / (n - 1), w = h * (.05 + f * .3), yy = y - h * (1 - f * .82) , dh = h * .09; c.fillStyle = shade(col, -.1 + (k % 2) * .08); c.beginPath(); c.moveTo(x, yy - dh * .9); c.quadraticCurveTo(x - w * .5, yy - dh * .2, x - w, yy + dh * .55); c.lineTo(x - w * .55, yy + dh * .35); c.lineTo(x - w * .3, yy + dh * .6); c.lineTo(x, yy + dh * .4); c.lineTo(x + w * .3, yy + dh * .6); c.lineTo(x + w * .55, yy + dh * .35); c.lineTo(x + w, yy + dh * .55); c.quadraticCurveTo(x + w * .5, yy - dh * .2, x, yy - dh * .9); c.fill();
    c.strokeStyle = `rgba(225,232,245,${sn})`; c.lineWidth = Math.max(2, h * .012); c.lineCap = 'round'; c.beginPath(); c.moveTo(x - w * .85, yy + dh * .38); c.quadraticCurveTo(x - w * .45, yy - dh * .35, x, yy - dh * .78); c.quadraticCurveTo(x + w * .45, yy - dh * .35, x + w * .85, yy + dh * .38); c.stroke(); c.lineCap = 'butt'; } }
function lasZima(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, '#03050C'); sky.addColorStop(1, '#1A2440'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 50; k++) circ(c, hash(k + 1) * W, hash(k + 2) * 500, 1.3, `rgba(255,255,255,${.3 + .3 * Math.sin(lt * 2 + k)})`);
  const mx = o.moonX ?? 780; const mg = c.createRadialGradient(mx, 220, 10, mx, 220, 260); mg.addColorStop(0, 'rgba(220,230,255,.35)'); mg.addColorStop(1, 'rgba(220,230,255,0)'); c.fillStyle = mg; c.fillRect(mx - 260, 0, 520, 480); circ(c, mx, 220, 56, '#E8ECF4');
  // warstwy świerków
  for (let k = 0; k < 16; k++) swierk(c, -40 + k * 74 + hash(k) * 30, 1000 + hash(k + 4) * 40, 520 + hash(k + 7) * 200, '#0A1622', .25);
  c.fillStyle = 'rgba(150,170,200,.12)'; c.fillRect(0, 700, W, 400);
  for (let k = 0; k < 9; k++) swierk(c, -60 + k * 140 + hash(k + 20) * 50, 1200 + hash(k + 24) * 40, 820 + hash(k + 27) * 300, '#102A20', .55);
  // śnieg
  const sg = c.createLinearGradient(0, 1150, 0, H); sg.addColorStop(0, '#9AA8C0'); sg.addColorStop(1, '#D8E0EC'); c.fillStyle = sg; c.fillRect(0, 1150, W, H - 1150); for (let k = 0; k < 14; k++) ell(c, hash(k + 60) * W, 1200 + hash(k + 61) * 600, 120 + hash(k) * 100, 16, 'rgba(255,255,255,.35)');
  // brzozy i pnie na pierwszym planie
  for (const [bx, bw] of o.birches || [[90, 46], [960, 54]]) { fillRR(c, bx - bw / 2, -20, bw, 1700, 6, '#E8E4DA'); for (let k = 0; k < 16; k++) fillRR(c, bx - bw / 2 + hash(k + bx) * bw * .4, 60 + k * 100 + hash(k) * 40, bw * (.3 + hash(k + 3) * .5), 12, 4, '#1A1A1A'); }
  if (o.path) { c.fillStyle = 'rgba(120,135,160,.35)'; c.beginPath(); c.moveTo(380, 1160); c.quadraticCurveTo(300, 1500, 160, H); c.lineTo(900, H); c.quadraticCurveTo(700, 1500, 640, 1160); c.fill(); }
  if (o.tracks) { const n = o.tracks; for (let k = 0; k < n; k++) { const a = k / 14 * 6.283 + (o.trackRot || 0), rx = 300 + 40 * Math.sin(k), px = 540 + Math.cos(a) * rx, py = 1560 + Math.sin(a) * 200; ell(c, px + (k % 2 ? 14 : -14), py, 14, 24, 'rgba(60,70,90,.55)'); } }
  if (o.before) o.before(c, lt);
  if (o.leszy) leszy(c, o.leszy.x ?? 540, o.leszy.y ?? 1250, o.leszy.s ?? .4, lt, o.leszy);
  if (o.after) o.after(c, lt);
  if (o.fog !== false) { for (let k = 0; k < 6; k++) { const fx = ((hash(k) * W + lt * (20 + k * 6)) % (W + 600)) - 300; c.fillStyle = 'rgba(200,210,230,.07)'; c.beginPath(); c.ellipse(fx, 1150 + k * 60, 420, 70, 0, 0, 7); c.fill(); } }
  if (o.snow !== false) snowfall(c, lt, 80, .7);
  night(c, o.dark ?? .4, [{ x: mx, y: 400, r: 900, a: .55 }].concat(o.lights || []));
}
// ---------- PUSTY TALERZ ----------
const KUBAW2 = { kind: 'kuba', home: true, cloth: '#2E5A8A', xmas: 'renifer' }, MAMAW = { kind: 'mama', cloth: '#7A1A2E', xmas: 1 }, TATAW = { kind: 'wujek', cloth: '#1E3A6A', xmas: 1, knit: false }, BABCIAW = { kind: 'babcia' };
// ===== WĘDROWIEC: głowa (układ jak strangerHead: twarz ok. ±170, od -240 do 250) =====
// o.grin 0..1, o.black (czarne oczy 0..1), o.look, o.tilt (pochylenie, ukrycie twarzy pod rondem), o.lamp (światło latarni od dołu)
function wedrHead(c, lt, o = {}) { const gr = o.grin ?? .2, bl = clamp(o.black ?? 0), lk = (o.look || 0) * 8, t = lt; c.save(); c.rotate(Math.sin(t * .9) * .015 + (o.rot || 0));
  // kołnierz płaszcza i szalik
  c.fillStyle = '#1C1A1E'; c.beginPath(); c.moveTo(-300, 520); c.lineTo(-250, 170); c.quadraticCurveTo(-150, 120, -120, 200); c.lineTo(-60, 520); c.fill(); c.beginPath(); c.moveTo(300, 520); c.lineTo(250, 170); c.quadraticCurveTo(150, 120, 120, 200); c.lineTo(60, 520); c.fill();
  c.fillStyle = '#5A1E22'; c.beginPath(); c.moveTo(-150, 190); c.quadraticCurveTo(0, 290, 150, 190); c.lineTo(160, 280); c.quadraticCurveTo(0, 360, -160, 280); c.fill(); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 4; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-130 + k * 52, 220 + Math.abs(k - 2.5) * 8); c.lineTo(-136 + k * 52, 300 + Math.abs(k - 2.5) * 6); c.stroke(); }
  fillRR(c, 70, 270, 70, 200, 12, '#4A1A1E'); for (let k = 0; k < 6; k++) { c.strokeStyle = '#3A1418'; c.lineWidth = 4; c.beginPath(); c.moveTo(78 + k * 11, 470); c.lineTo(78 + k * 11, 500); c.stroke(); }
  c.fillStyle = 'rgba(235,242,255,.9)'; for (const [sx, w] of [[-250, 60], [200, 70]]) { c.beginPath(); c.ellipse(sx + w / 2, 176, w, 16, 0, Math.PI, 0); c.fill(); }
  // twarz: długa, blada, zmrożona
  const face = () => { c.beginPath(); c.moveTo(0, -230); c.bezierCurveTo(140, -230, 160, -40, 148, 80); c.bezierCurveTo(138, 200, 70, 262, 0, 264); c.bezierCurveTo(-70, 262, -138, 200, -148, 80); c.bezierCurveTo(-160, -40, -140, -230, 0, -230); };
  const fg = c.createLinearGradient(0, -230, 0, 264); fg.addColorStop(0, '#6E7886'); fg.addColorStop(.5, '#B4BECA'); fg.addColorStop(1, '#D2DAE4'); c.fillStyle = fg; face(); c.fill();
  c.save(); face(); c.clip();
  for (const sx of [-1, 1]) { const cg = c.createRadialGradient(sx * 96, 100, 5, sx * 96, 100, 66); cg.addColorStop(0, 'rgba(60,70,96,.5)'); cg.addColorStop(1, 'rgba(60,70,96,0)'); c.fillStyle = cg; c.fillRect(sx * 96 - 70, 30, 140, 140); }
  // siwy, oszroniony zarost
  c.fillStyle = 'rgba(220,228,240,.55)'; for (let k = 0; k < 140; k++) { const a = hash(k + 900) * Math.PI, r = 90 + hash(k + 901) * 60; const x = Math.cos(a) * r * 1.1, y = 120 + Math.sin(a) * r * .9; if (y > 120) c.fillRect(x, y, 3, 7); }
  // cień ronda kapelusza
  c.fillStyle = `rgba(6,8,14,${.78 + (o.tilt || 0) * .2})`; c.beginPath(); c.moveTo(-170, -60 + (o.tilt || 0) * 200); c.quadraticCurveTo(0, 10 + (o.tilt || 0) * 220, 170, -60 + (o.tilt || 0) * 200); c.lineTo(170, -260); c.lineTo(-170, -260); c.fill();
  // zmarszczki
  c.strokeStyle = 'rgba(50,58,74,.45)'; c.lineWidth = 3; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 50, 60); c.quadraticCurveTo(sx * 90, 120, sx * 82, 176); c.stroke(); c.beginPath(); c.moveTo(sx * 104, -10); c.lineTo(sx * 124, 4); c.stroke(); c.beginPath(); c.moveTo(sx * 104, 4); c.lineTo(sx * 126, 22); c.stroke(); }
  c.restore();
  // oczy: w cieniu ronda, blade tęczówki → całe czarne
  if ((o.tilt || 0) < .6) for (const sx of [-1, 1]) { const ex = sx * 58, ey = -26; { const sg = c.createRadialGradient(ex, ey, 18, ex, ey, 58); sg.addColorStop(0, 'rgba(4,6,10,.85)'); sg.addColorStop(1, 'rgba(4,6,10,0)'); c.fillStyle = sg; c.fillRect(ex - 60, ey - 60, 120, 120); }
    c.fillStyle = bl > .5 ? '#020203' : '#C8D2DA'; c.beginPath(); c.ellipse(ex, ey, 30, 18 + gr * 3, 0, 0, 7); c.fill();
    if (bl <= .5) { circ(c, ex + lk, ey, 12, '#7A8E9A'); circ(c, ex + lk, ey, 5, '#05060A'); }
    else { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(ex + lk, ey, 1, ex + lk, ey, 26); g.addColorStop(0, 'rgba(200,220,255,.9)'); g.addColorStop(.25, 'rgba(160,190,255,.25)'); g.addColorStop(1, 'rgba(160,190,255,0)'); c.fillStyle = g; c.fillRect(ex - 30 + lk, ey - 30, 60, 60); c.restore(); circ(c, ex + lk, ey, 4, '#FFFFFF'); }
    fillRR(c, ex - 4 + lk, ey - 9, 7, 5, 1, 'rgba(230,240,255,.9)');
    c.strokeStyle = '#E6EEF8'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(ex - sx * 40, ey - 46 + sx * 0); c.quadraticCurveTo(ex, ey - 62 - gr * 6, ex + sx * 44, ey - 40); c.stroke(); c.lineCap = 'butt';
    c.fillStyle = 'rgba(240,246,255,.9)'; for (let k = 0; k < 5; k++) circ(c, ex - sx * 30 + sx * k * 16, ey - 54 - Math.sin(k) * 4, 3, '#F4F8FF'); }
  // nos długi, zaczerwieniony od mrozu na czubku
  c.strokeStyle = 'rgba(60,66,80,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-6, -6); c.quadraticCurveTo(-24, 66, -18, 86); c.quadraticCurveTo(0, 98, 18, 86); c.stroke(); circ(c, 0, 84, 16, 'rgba(160,90,110,.35)');
  // usta: wąskie sine → za szeroki uśmiech z drobnymi zębami
  const mw = 70 + 90 * gr, md = 6 + 80 * gr; c.fillStyle = '#2A1820'; c.beginPath(); c.moveTo(-mw, 146); c.quadraticCurveTo(0, 146 + md * 1.3, mw, 146); c.quadraticCurveTo(0, 150 + md * .25, -mw, 146); c.fill();
  if (gr > .35) { c.fillStyle = '#E2E0D6'; const n = 20; const up = (q) => 146 + 2 * q * (1 - q) * md * .25, lo = (q) => 146 + 2 * q * (1 - q) * md * 1.3; for (let k = 1; k < n - 1; k++) { const q0 = k / n, q1 = (k + 1) / n, xa = -mw + 2 * mw * q0, xb = -mw + 2 * mw * q1; c.beginPath(); c.moveTo(xa, up(q0) + 2); c.lineTo((xa + xb) / 2, up((q0 + q1) / 2) + 12 + 8 * gr); c.lineTo(xb, up(q1) + 2); c.fill(); c.beginPath(); c.moveTo(xa, lo(q0) - 1); c.lineTo((xa + xb) / 2, lo((q0 + q1) / 2) - 10 - 6 * gr); c.lineTo(xb, lo(q1) - 1); c.fill(); } }
  c.strokeStyle = '#4A5A7A'; c.lineWidth = 5; c.beginPath(); c.moveTo(-mw, 146); c.quadraticCurveTo(0, 146 + md * .25 + 4, mw, 146); c.stroke(); c.strokeStyle = 'rgba(40,40,56,.6)'; c.lineWidth = 3; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * mw, 146); c.quadraticCurveTo(sx * (mw + 14), 132, sx * (mw + 8), 110); c.stroke(); }
  // kapelusz z szerokim rondem i śniegiem
  c.save(); c.translate(0, -186 + (o.tilt || 0) * 40); c.rotate(-.04); const hg = c.createLinearGradient(-340, 0, 340, 0); hg.addColorStop(0, '#0C0B0E'); hg.addColorStop(.5, '#25222A'); hg.addColorStop(1, '#0C0B0E'); c.fillStyle = hg;
  c.beginPath(); c.ellipse(0, 20, 340, 70, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-170, 20); c.quadraticCurveTo(-190, -230, -120, -270); c.quadraticCurveTo(0, -300, 120, -270); c.quadraticCurveTo(190, -230, 170, 20); c.fill();
  c.fillStyle = '#3A1A1E'; c.fillRect(-174, -34, 348, 40); c.strokeStyle = 'rgba(160,170,190,.25)'; c.lineWidth = 4; c.beginPath(); c.ellipse(0, 20, 336, 66, 0, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); c.beginPath(); c.moveTo(-20, -226); c.quadraticCurveTo(0, -200, 20, -226); c.stroke();
  c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-150, -258); c.quadraticCurveTo(0, -320, 150, -258); c.quadraticCurveTo(0, -282, -150, -258); c.fill(); c.beginPath(); c.ellipse(-180, -2, 130, 26, -.04, Math.PI, 0); c.fill(); c.beginPath(); c.ellipse(200, 0, 110, 22, .04, Math.PI, 0); c.fill();
  c.restore();
  if (o.lamp) { c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(0, 420, 10, 0, 420, 520); lg.addColorStop(0, `rgba(255,190,110,${.35 * o.lamp})`); lg.addColorStop(1, 'rgba(255,190,110,0)'); c.fillStyle = lg; c.fillRect(-520, -120, 1040, 1000); c.restore(); }
  c.restore(); }
// latarnia (stara, przydymiona)
function lantern(c, x, y, s, lt, on = 1) { c.save(); c.translate(x, y + Math.sin(lt * 1.7) * 4 * s); c.scale(s, s); c.strokeStyle = '#2A2620'; c.lineWidth = 6; c.beginPath(); c.arc(0, -96, 26, Math.PI, 0); c.stroke(); fillRR(c, -44, -76, 88, 18, 4, '#2A2620'); fillRR(c, -40, 40, 80, 20, 4, '#2A2620');
  if (on) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, -10, 5, 0, -10, 260); g.addColorStop(0, `rgba(255,190,100,${.55 * on})`); g.addColorStop(1, 'rgba(255,190,100,0)'); c.fillStyle = g; c.fillRect(-260, -270, 520, 520); c.restore(); }
  c.fillStyle = on ? '#E8B060' : '#3A3830'; c.fillRect(-34, -58, 68, 98); if (on) { const f = 1 + Math.sin(lt * 17) * .12; c.fillStyle = '#FFF2C8'; c.beginPath(); c.ellipse(0, 4, 10 * f, 22 * f, 0, 0, 7); c.fill(); } c.strokeStyle = '#2A2620'; c.lineWidth = 5; for (const k of [-1, 0, 1]) { c.beginPath(); c.moveTo(k * 22, -58); c.lineTo(k * 22, 40); c.stroke(); } c.restore(); }
// cała postać: długi płaszcz do kostek, śnieg na ramionach, latarnia, kij. y = ziemia. o.back (od tyłu), o.seated (siedzi przy stole – rysowany do pasa)
function wedrowiec(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const sw = Math.sin(lt * 1.1) * 4;
  if (!o.seated) { c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(0, 6, 200, 30, 0, 0, 7); c.fill(); for (const sx of [-1, 1]) { fillRR(c, sx * 60 - 40, -40, 80, 46, 18, '#151316'); } }
  const cg = c.createLinearGradient(-230, 0, 230, 0); cg.addColorStop(0, '#141216'); cg.addColorStop(.5, '#2C2830'); cg.addColorStop(1, '#141216'); c.fillStyle = cg;
  c.beginPath(); c.moveTo(-230, -30); c.quadraticCurveTo(-210, -500, -170, -760); c.quadraticCurveTo(0, -820, 170, -760); c.quadraticCurveTo(210, -500, 230, -30); c.quadraticCurveTo(0, -10 + sw, -230, -30); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.45)'; c.lineWidth = 6; for (const fx of [-120, -40, 60, 140]) { c.beginPath(); c.moveTo(fx * .6, -500); c.quadraticCurveTo(fx, -260, fx * 1.1, -40); c.stroke(); }
  if (!o.back) { c.strokeStyle = 'rgba(0,0,0,.6)'; c.lineWidth = 5; c.beginPath(); c.moveTo(10, -740); c.lineTo(30, -40); c.stroke(); for (let k = 0; k < 5; k++) circ(c, -16, -680 + k * 110, 10, '#4A4036'); c.strokeStyle = '#5A4A34'; c.lineWidth = 12; c.beginPath(); c.moveTo(-200, -430); c.quadraticCurveTo(0, -400, 200, -430); c.stroke(); }
  // śnieg na ramionach
  c.fillStyle = '#EEF3FA'; c.beginPath(); c.ellipse(-140, -770, 70, 18, -.3, Math.PI, 0); c.fill(); c.beginPath(); c.ellipse(140, -770, 70, 18, .3, Math.PI, 0); c.fill();
  // ręce: długie blade palce
  const hand = (hx, hy, rot) => { c.save(); c.translate(hx, hy); c.rotate(rot); fillRR(c, -24, -20, 48, 56, 18, '#8E98A8'); for (let k = 0; k < 4; k++) fillRR(c, -20 + k * 12, 28, 8, 70 + (k === 1 || k === 2 ? 18 : 0), 4, '#848EA0'); c.fillStyle = 'rgba(40,46,60,.6)'; for (let k = 0; k < 4; k++) c.fillRect(-20 + k * 12, 64, 8, 3); c.restore(); };
  for (const sx of [-1, 1]) { c.strokeStyle = '#1C1A1E'; c.lineWidth = 76; c.lineCap = 'round'; c.beginPath(); c.moveTo(sx * 170, -730); c.quadraticCurveTo(sx * 250, -500, sx * 220, -320 + (o.seated && !o.back ? -60 : 0)); c.stroke(); c.lineCap = 'butt'; }
  if (!o.back) { hand(-220, -320 + (o.seated ? -60 : 0), 0); hand(220, -320 + (o.seated ? -60 : 0), 0); }
  if (o.lantern !== false && !o.seated) { c.strokeStyle = '#2A2620'; c.lineWidth = 4; c.beginPath(); c.moveTo(-220, -270); c.lineTo(-220, -230); c.stroke(); lantern(c, -220, -130, .9, lt, o.lampOn ?? 1); }
  if (o.stick && !o.seated) { c.strokeStyle = '#3A2A1A'; c.lineWidth = 16; c.beginPath(); c.moveTo(232, -360); c.lineTo(260, 0); c.stroke(); }
  // głowa
  c.save(); c.translate(0, -900 + sw * .5); c.scale(.42, .42); if (o.back) wedrBack(c, lt); else wedrHead(c, lt, o); c.restore();
  c.restore(); }
// głowa od tyłu: kapelusz, siwe włosy, kołnierz
function wedrBack(c, lt) { c.fillStyle = '#1C1A1E'; c.beginPath(); c.moveTo(-300, 520); c.lineTo(-250, 170); c.quadraticCurveTo(0, 120, 250, 170); c.lineTo(300, 520); c.fill(); c.fillStyle = '#8A929E'; c.beginPath(); c.ellipse(0, 20, 150, 220, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(220,228,240,.6)'; c.lineWidth = 4; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(-120 + k * 18, -100); c.quadraticCurveTo(-130 + k * 19, 100, -110 + k * 17, 220); c.stroke(); }
  c.save(); c.translate(0, -186); const hg = c.createLinearGradient(-340, 0, 340, 0); hg.addColorStop(0, '#0C0B0E'); hg.addColorStop(.5, '#25222A'); hg.addColorStop(1, '#0C0B0E'); c.fillStyle = hg; c.beginPath(); c.ellipse(0, 20, 340, 70, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-170, 20); c.quadraticCurveTo(-180, -170, -120, -200); c.quadraticCurveTo(0, -240, 120, -200); c.quadraticCurveTo(180, -170, 170, 20); c.fill(); c.fillStyle = '#3A1A1E'; c.fillRect(-174, -34, 348, 40); c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-150, -190); c.quadraticCurveTo(0, -260, 150, -190); c.quadraticCurveTo(0, -214, -150, -190); c.fill(); c.restore(); }
// widok za oknem: niebo z pierwszą gwiazdką, las, śnieg
function viewStar(c, lt, x, y, w, h) { const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#0A1430'); g.addColorStop(1, '#2A3A66'); c.fillStyle = g; c.fillRect(x, y, w, h); for (let k = 0; k < 14; k++) circ(c, x + hash(k + 70) * w, y + hash(k + 71) * h * .5, 1.5, 'rgba(255,255,255,.7)');
  const sx = x + w * .68, sy = y + h * .22; c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createRadialGradient(sx, sy, 1, sx, sy, 60); sg.addColorStop(0, 'rgba(255,240,200,.9)'); sg.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = sg; c.fillRect(sx - 60, sy - 60, 120, 120); c.restore(); c.fillStyle = '#FFF6DA'; c.beginPath(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, r = k % 2 ? 4 : 16 + Math.sin(lt * 3) * 2; c.lineTo(sx + Math.cos(a) * r, sy + Math.sin(a) * r); } c.fill();
  for (let k = 0; k < 7; k++) spruce(c, x + 10 + k * w / 6, y + h - 40, 90 + hash(k + 3) * 50, '#0A1410', '#9AA8C0'); c.fillStyle = '#9AA8C4'; c.fillRect(x, y + h - 44, w, 44); snowfallBox(c, lt, x, y, w, h, 14); }
// ===== izba wigilijna ze stołem =====
// o.fam: [{x, ...toon}], o.guest: {grin, tilt, black, back}, o.time, o.dark, o.lean (płomienie w stronę stołu), o.lampOff, o.chairOut, o.plate: 'empty'|'used', o.puddle
function izbaWig(c, lt, o = {}) { pokojBabci2(c, lt, o);
  // ludzie za stołem
  const fam = o.fam || []; for (const p of fam) toon(c, p.x, p.y || 1570, p.s || .6, Object.assign({ t: lt }, p));
  // puste krzesło (oparcie) na środku
  const ex = o.emptyX || 540; c.fillStyle = '#5A3A22'; fillRR(c, ex - 90, 1000, 22, 300, 6, '#5A3A22'); fillRR(c, ex + 68, 1000, 22, 300, 6, '#5A3A22'); fillRR(c, ex - 96, 990, 192, 36, 10, '#6A4428'); fillRR(c, ex - 80, 1060, 160, 24, 8, '#6A4428'); c.strokeStyle = '#3A2414'; c.lineWidth = 3; c.beginPath(); c.arc(ex, 1100, 30, 0, 7); c.stroke();
  if (o.guest) { const gq = o.guest; wedrowiec(c, ex, 1640, .7, lt, Object.assign({ seated: true }, gq)); }
  // stół z obrusem
  c.fillStyle = '#3A2414'; c.beginPath(); c.moveTo(70, 1290); c.lineTo(1010, 1290); c.lineTo(1080, 1470); c.lineTo(0, 1470); c.fill();
  const tg = c.createLinearGradient(0, 1280, 0, 1480); tg.addColorStop(0, '#E4E0D6'); tg.addColorStop(1, '#FAF8F2'); c.fillStyle = tg; c.beginPath(); c.moveTo(60, 1280); c.lineTo(1020, 1280); c.lineTo(1090, 1460); c.lineTo(-10, 1460); c.fill();
  c.fillStyle = '#F6F4EE'; c.fillRect(-10, 1460, 1100, 170); c.fillStyle = '#B8302C'; c.fillRect(-10, 1590, 1100, 14); for (let k = 0; k < 24; k++) { const fx = 20 + k * 46; c.fillStyle = k % 2 ? '#2E6A4A' : '#B8302C'; c.beginPath(); c.moveTo(fx, 1560); c.lineTo(fx + 14, 1540); c.lineTo(fx + 28, 1560); c.lineTo(fx + 14, 1580); c.fill(); }
  c.strokeStyle = 'rgba(0,0,0,.07)'; c.lineWidth = 3; for (let k = 1; k < 8; k++) { c.beginPath(); c.moveTo(k * 135, 1460); c.lineTo(k * 135 + 6, 1630); c.stroke(); }
  // sianko spod obrusa
  c.strokeStyle = '#D8B860'; c.lineWidth = 3; for (let k = 0; k < 26; k++) { const hx = 30 + hash(k + 600) * 1020; c.beginPath(); c.moveTo(hx, 1630); c.lineTo(hx + (hash(k + 601) - .5) * 50, 1630 + 20 + hash(k + 602) * 40); c.stroke(); }
  // potrawy (tylny rząd mniejsze)
  const bowl = (bx, by, s, col) => { ell(c, bx, by + 14 * s, 62 * s, 16 * s, 'rgba(0,0,0,.15)'); c.fillStyle = '#F2EEE4'; c.beginPath(); c.ellipse(bx, by, 60 * s, 20 * s, 0, 0, Math.PI); c.lineTo(bx - 60 * s, by); c.fill(); ell(c, bx, by, 60 * s, 18 * s, '#E8E2D2'); ell(c, bx, by, 50 * s, 14 * s, col); c.strokeStyle = '#2E4A8A'; c.lineWidth = 3 * s; c.beginPath(); c.ellipse(bx, by, 60 * s, 18 * s, 0, 0, 7); c.stroke(); };
  const plate = (px, py, s) => { ell(c, px, py + 8 * s, 74 * s, 20 * s, 'rgba(0,0,0,.12)'); ell(c, px, py, 74 * s, 22 * s, '#FAF8F4'); c.strokeStyle = '#2E4A8A'; c.lineWidth = 3 * s; c.beginPath(); c.ellipse(px, py, 64 * s, 18 * s, 0, 0, 7); c.stroke(); ell(c, px, py, 44 * s, 12 * s, '#F2EFE8'); };
  // talerze przed rodziną
  for (const p of fam) { plate(p.x, 1312, .9); if (!p.noFood) { ell(c, p.x - 14, 1306, 18, 8, '#E8D8A8'); ell(c, p.x + 16, 1308, 18, 8, '#E8D8A8'); } c.strokeStyle = '#A8A8B0'; c.lineWidth = 4; c.beginPath(); c.moveTo(p.x + 84, 1296); c.lineTo(p.x + 90, 1330); c.stroke(); }
  // pusty talerz gościa
  plate(ex, 1316, 1.0); if (o.plate === 'used') { for (let k = 0; k < 9; k++) circ(c, ex - 30 + hash(k + 66) * 60, 1312 + hash(k + 67) * 10, 3 + hash(k) * 3, '#E8DCC0'); c.strokeStyle = 'rgba(160,40,40,.6)'; c.lineWidth = 5; c.beginPath(); c.moveTo(ex - 34, 1318); c.quadraticCurveTo(ex, 1330, ex + 30, 1312); c.stroke(); }
  // środkowy rząd potraw
  bowl(300, 1390, 1.1, '#8A1424'); bowl(780, 1390, 1.1, '#8A1424');
  // karp na półmisku
  ell(c, 540, 1420, 130, 34, '#FAF8F4'); c.strokeStyle = '#2E4A8A'; c.lineWidth = 3; c.beginPath(); c.ellipse(540, 1420, 120, 30, 0, 0, 7); c.stroke(); c.fillStyle = '#C89A50'; c.beginPath(); c.ellipse(530, 1414, 80, 18, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(606, 1414); c.lineTo(640, 1396); c.lineTo(640, 1432); c.fill(); c.fillStyle = 'rgba(255,255,255,.35)'; for (let k = 0; k < 5; k++) c.fillRect(480 + k * 20, 1408, 10, 4); circ(c, 470, 1410, 4, '#1A1A1A'); ell(c, 520, 1430, 30, 6, '#5A8A3A');
  // pierogi, opłatek, kompot, makowiec
  ell(c, 150, 1440, 80, 22, '#FAF8F4'); for (let k = 0; k < 5; k++) { c.fillStyle = '#F0E0B0'; c.beginPath(); c.ellipse(110 + k * 20, 1434 - (k % 2) * 6, 26, 12, 0, Math.PI, 0); c.fill(); }
  fillRR(c, 900, 1430, 120, 40, 6, '#F6F2E8'); c.fillStyle = '#FFFFFF'; fillRR(c, 912, 1420, 96, 50, 2, '#FBFAF6'); c.strokeStyle = 'rgba(180,170,140,.6)'; c.lineWidth = 2; c.strokeRect(920, 1426, 80, 38); circ(c, 960, 1444, 10, 'rgba(180,170,140,.5)');
  fillRR(c, 680, 1330, 56, 80, 10, 'rgba(200,220,230,.5)'); fillRR(c, 684, 1350, 48, 56, 8, '#7A4A2A');
  c.fillStyle = '#4A2A1A'; c.beginPath(); c.ellipse(390, 1460, 70, 20, 0, 0, 7); c.fill(); for (let k = 0; k < 4; k++) { fillRR(c, 340 + k * 26, 1430, 22, 30, 4, '#3A2214'); c.strokeStyle = '#E8D8B0'; c.lineWidth = 3; c.beginPath(); c.arc(351 + k * 26, 1445, 6, 0, 7); c.stroke(); }
  // świeca i płomień (o.lean: pochylenie w stronę gościa)
  const lean = o.lean || 0; for (const [cx, ch] of [[440, 120], [640, 120]]) { fillRR(c, cx - 12, 1300 - ch, 24, ch, 4, '#F2EEE4'); fillRR(c, cx - 30, 1296, 60, 14, 4, '#C8A040'); const f = 1 + Math.sin(lt * 13 + cx) * .1; c.save(); c.translate(cx, 1300 - ch - 6); c.rotate(lean * (cx < ex ? .7 : -.7)); c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, -20, 2, 0, -20, 120); g.addColorStop(0, 'rgba(255,200,120,.55)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(-120, -140, 240, 240); c.restore(); c.fillStyle = '#FFD27A'; c.beginPath(); c.ellipse(0, -22 * f, 10, 24 * f, 0, 0, 7); c.fill(); c.fillStyle = '#FFF6DA'; c.beginPath(); c.ellipse(0, -16 * f, 5, 12 * f, 0, 0, 7); c.fill(); c.restore(); }
  if (o.puddle) { c.fillStyle = 'rgba(160,190,220,.45)'; c.beginPath(); c.ellipse(ex + 20, 1660, 120, 22, 0, 0, 7); c.fill(); }
  const lights = [{ x: 440, y: 1170, r: 360, a: .9 }, { x: 640, y: 1170, r: 360, a: .9 }, { x: 750, y: 470, r: 260, a: .5 }]; if (!o.lampOff) lights.push({ x: 540, y: 500, r: 600, a: .8 }); if (o.tree !== false) lights.push({ x: 130, y: 900, r: 320, a: .6 });
  night(c, o.dark ?? .3, lights); }
// ===== podwórze przed chatą (widok z okna izby) =====
// o.fig (0..1), o.grin, o.prints: 'none'|'in', o.family (ślady rodziny do furtki), o.lamp
function podworkoWig(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#04060E'); sky.addColorStop(1, '#1A2440'); c.fillStyle = sky; c.fillRect(0, 0, W, H);
  circ(c, 200, 220, 60, '#E8E6D6'); for (let k = 0; k < 40; k++) circ(c, hash(k + 3) * W, hash(k + 4) * 600, 1.5, 'rgba(255,255,255,.6)');
  for (let k = 0; k < 14; k++) spruce(c, -40 + k * 86, 820 + hash(k + 9) * 40, 260 + hash(k + 8) * 160, '#060C0A', '#7A88A4');
  c.fillStyle = '#8A98B6'; c.fillRect(0, 860, W, 1060); const sg = c.createLinearGradient(0, 860, 0, 1920); sg.addColorStop(0, 'rgba(10,16,34,.5)'); sg.addColorStop(1, 'rgba(10,16,34,0)'); c.fillStyle = sg; c.fillRect(0, 860, W, 1060);
  // płot z furtką
  for (let k = 0; k < 16; k++) { const fx = k * 72; if (k === 3 || k === 4) continue; fillRR(c, fx, 830, 18, 110, 3, '#2A1E16'); c.fillStyle = '#E8EEF6'; c.fillRect(fx - 2, 826, 22, 8); } c.fillStyle = '#2A1E16'; c.fillRect(0, 860, 210, 10); c.fillRect(350, 860, 800, 10); c.fillRect(0, 900, 210, 10); c.fillRect(350, 900, 800, 10);
  domFront(c, lt, 620, 1500, 1.0, { door: true, lit: 1 });
  c.fillStyle = '#D4DCEA'; c.beginPath(); c.moveTo(560, 1500); c.lineTo(1080, 1500); c.lineTo(1080, 1920); c.lineTo(400, 1920); c.fill();
  // ślady rodziny: od ganku do furtki (wyraźne, podwójne)
  if (o.family !== false) for (let i = 0; i < 16; i++) { const q = i / 15, px = 760 - q * 480 + Math.sin(i * 1.7) * 18, py = 1560 - q * 640; const sc = 1 - q * .6; for (const d of [-14, 14]) { c.fillStyle = 'rgba(40,50,80,.55)'; c.beginPath(); c.ellipse(px + d * sc + (i % 2) * 8, py, 10 * sc, 18 * sc, .4, 0, 7); c.fill(); } }
  // ślady wędrowca: z lasu prosto do drzwi (tylko w zwrocie)
  if (o.prints === 'in') { const n = Math.floor(clamp(o.printsP ?? 1) * 22); for (let i = 0; i < n; i++) { const q = i / 21, px = 120 + q * 660, py = 900 + q * 600; const sc = .6 + q * .9; c.fillStyle = 'rgba(6,8,16,.95)'; c.beginPath(); c.ellipse(px + (i % 2 ? 16 : -16) * sc, py, 15 * sc, 26 * sc, -.6, 0, 7); c.fill(); } }
  snowfall(c, lt, 70, .8);
  if (o.fig) { c.save(); c.globalAlpha = o.fig; wedrowiec(c, 820, 1520, .5, lt, { grin: o.grin ?? .2, look: o.look ?? 0, lampOn: 1 }); c.restore(); }
  night(c, o.dark ?? .3, [{ x: 950, y: 1060, r: 520, a: .9 }, { x: 200, y: 220, r: 300, a: .4 }]); }
// okno izby od środka (ramka) z widokiem na podwórze — kadr "przez okno"
function zaOknem(c, lt, o = {}) { podworkoWig(c, lt, o); c.fillStyle = '#3A2414'; c.fillRect(0, 0, W, 120); c.fillRect(0, 1720, W, 200); c.fillRect(0, 0, 70, H); c.fillRect(W - 70, 0, 70, H); c.fillRect(W / 2 - 14, 0, 28, H); c.fillRect(0, 900, W, 26); for (const [cx, cy] of [[70, 120], [W - 70, 120], [70, 1720], [W - 70, 1720]]) { const g = c.createRadialGradient(cx, cy, 4, cx, cy, 320); g.addColorStop(0, 'rgba(230,240,255,.5)'); g.addColorStop(1, 'rgba(230,240,255,0)'); c.fillStyle = g; c.fillRect(cx - 320, cy - 320, 640, 640); } c.fillStyle = '#F4F6FA'; c.beginPath(); c.moveTo(60, 1724); c.quadraticCurveTo(540, 1690, W - 60, 1724); c.fill(); }
// kadr przez szybkę w drzwiach: Wędrowiec z bliska, latarnia, szron
function szybka(c, lt, o = {}) { c.fillStyle = '#06080F'; c.fillRect(0, 0, W, H); const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0A1022'); g.addColorStop(1, '#2A3450'); c.fillStyle = g; c.fillRect(0, 0, W, H); snowfall(c, lt, 60, .9);
  c.save(); c.translate(540 + Math.sin(lt * .7) * 6, 1100); c.scale(1.25, 1.25); wedrHead(c, lt, { grin: o.grin ?? .15, look: o.look ?? 0, black: o.black || 0, lamp: 1 }); c.restore();
  lantern(c, 260, 1560, 1.6, lt, 1);
  for (const [cx, cy] of [[0, 0], [W, 0], [0, H], [W, H]]) { const fg = c.createRadialGradient(cx, cy, 10, cx, cy, 520); fg.addColorStop(0, 'rgba(225,235,250,.75)'); fg.addColorStop(1, 'rgba(225,235,250,0)'); c.fillStyle = fg; c.fillRect(cx - 520, cy - 520, 1040, 1040); }
  if (o.fog) { c.fillStyle = `rgba(220,230,245,${o.fog})`; c.beginPath(); c.ellipse(540, 1700, 420, 200, 0, 0, 7); c.fill(); }
  c.fillStyle = '#2A1A10'; c.fillRect(0, 0, W, 60); c.fillRect(0, H - 60, W, 60); c.fillRect(0, 0, 60, H); c.fillRect(W - 60, 0, 60, H); c.fillRect(W / 2 - 16, 0, 32, 360); c.fillRect(W / 2 - 16, 1640, 32, 280); }
// koc na ramionach (chory Kuba)
function kocKuba(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#8A2A2A'; c.beginPath(); c.moveTo(-170, -560); c.quadraticCurveTo(0, -620, 170, -560); c.lineTo(190, -200); c.lineTo(-190, -200); c.fill(); c.strokeStyle = 'rgba(240,220,180,.55)'; c.lineWidth = 8; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-180, -520 + k * 90); c.lineTo(180, -520 + k * 90); c.stroke(); } for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-150 + k * 75, -580); c.lineTo(-160 + k * 80, -210); c.stroke(); } c.restore(); }
function kartaWedr(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#E8B13A'; c.shadowBlur = 26; txt(c, 'WĘDROWIEC', 540, 310, 116, '#FFFFFF', 900); c.restore(); txt(c, 'legenda wigilijna', 540, 400, 34, '#E8B13A', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); const bg = c.createLinearGradient(0, 460, 0, 1220); bg.addColorStop(0, '#0A1022'); bg.addColorStop(1, '#2A3450'); c.fillStyle = bg; c.fillRect(160, 460, 760, 760); snowfallBox(c, lt, 160, 460, 760, 760, 30); c.translate(540, 900); c.scale(1.05, 1.05); wedrHead(c, lt, { grin: .2 + .6 * clamp((lt - 1.6) / .6), black: lt > 1.6 ? 1 : 0, lamp: 1 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'PRZYCHODZI: w Wigilię o północy', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'SZUKA: pustego talerza', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
const Zm = (a, b) => (lt) => ({ z: a + lt * b });
const FAM = [Object.assign({ x: 200, expr: 'smile', look: 1 }, BABCIAW), Object.assign({ x: 370 }, TATAW, { expr: 'smile', look: 1 }), Object.assign({ x: 710 }, MAMAW, { expr: 'smile', look: -1 }), Object.assign({ x: 880, s: .5 }, KUBAW2, { expr: 'smile', look: -1 })];
const famE = (ex) => FAM.map((p) => Object.assign({}, p, ex(p)));
// ===== v2: dom babci na wsi (tynk, makatka, kredens) – nadpisuje wygląd izby, sieni, podwórza i wsi =====
function plaster(c, x, y, w, h, base = '#E6DAC0', pat = 'rgba(110,130,90,.16)') { c.fillStyle = base; c.fillRect(x, y, w, h); for (let r = 0; r * 70 < h; r++) for (let q = 0; q * 70 < w + 70; q++) { const px = x + q * 70 + (r % 2) * 35, py = y + r * 70 + 30; c.fillStyle = pat; c.beginPath(); c.moveTo(px, py - 12); c.lineTo(px + 8, py); c.lineTo(px, py + 12); c.lineTo(px - 8, py); c.fill(); circ(c, px - 18, py - 18, 3, pat); } const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, 'rgba(0,0,0,.12)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x, y, w, h); }
function makatka(c, x, y, w, h, lt) { c.save(); c.translate(x, y); c.rotate(Math.sin(lt * .6) * .004); c.strokeStyle = '#6A5A40'; c.lineWidth = 6; c.beginPath(); c.moveTo(-10, 0); c.lineTo(w + 10, 0); c.stroke(); fillRR(c, 0, 0, w, h, 6, '#F4F0E6'); c.strokeStyle = '#2E4A8A'; c.lineWidth = 3; c.strokeRect(10, 10, w - 20, h - 20); c.font = "italic 800 30px Georgia, serif"; c.textAlign = 'center'; c.fillStyle = '#2E4A8A'; c.fillText('Gość w dom,', w / 2, h * .42); c.fillText('Bóg w dom.', w / 2, h * .74);
  for (const fx of [34, w - 34]) for (let k = 0; k < 3; k++) { const fy = 34 + k * (h - 68) / 2; for (let q = 0; q < 5; q++) circ(c, fx + Math.cos(q * 1.256) * 8, fy + Math.sin(q * 1.256) * 8, 6, '#C8302C'); circ(c, fx, fy, 4, '#E8C050'); } c.restore(); }
function wycinanka(c, x, y, r, col = '#C8302C') { const cols = [col, '#2E6A4A', '#E8C050', '#2E4A8A', '#F4F0E6']; for (let k = 0; k < 5; k++) { c.fillStyle = cols[k]; c.beginPath(); for (let a = 0; a < 24; a++) { const ang = a / 24 * Math.PI * 2, rr2 = r * (1 - k * .18) * (a % 2 ? .82 : 1); c.lineTo(x + Math.cos(ang) * rr2, y + Math.sin(ang) * rr2); } c.fill(); } }
function pendClock(c, x, y, lt, time) { fillRR(c, x - 70, y - 110, 140, 380, 14, '#4A2A16'); fillRR(c, x - 60, y - 100, 120, 360, 10, '#6A3E20'); c.fillStyle = '#4A2A16'; c.beginPath(); c.moveTo(x - 80, y - 110); c.quadraticCurveTo(x, y - 170, x + 80, y - 110); c.fill(); const [hh, mm] = (time || '18:10').split(':').map(Number); circ(c, x, y - 30, 52, '#F4EEDC'); c.strokeStyle = '#2A1A10'; c.lineWidth = 3; c.beginPath(); c.arc(x, y - 30, 52, 0, 7); c.stroke(); for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; c.fillStyle = '#2A1A10'; c.fillRect(x + Math.sin(a) * 42 - 2, y - 30 - Math.cos(a) * 42 - 2, 4, 4); } const ha = ((hh % 12) + mm / 60) / 12 * 6.283, ma = mm / 60 * 6.283; c.lineWidth = 5; c.beginPath(); c.moveTo(x, y - 30); c.lineTo(x + Math.sin(ha) * 26, y - 30 - Math.cos(ha) * 26); c.stroke(); c.lineWidth = 3; c.beginPath(); c.moveTo(x, y - 30); c.lineTo(x + Math.sin(ma) * 40, y - 30 - Math.cos(ma) * 40); c.stroke();
  fillRR(c, x - 40, y + 40, 80, 200, 8, 'rgba(20,12,6,.6)'); const sw = Math.sin(lt * 3.2) * .25; c.save(); c.translate(x, y + 44); c.rotate(sw); c.strokeStyle = '#C8A040'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 150); c.stroke(); circ(c, 0, 160, 18, '#E8C050'); c.restore(); }
function kredens(c, x, y, w, h, lt) { fillRR(c, x, y, w, h, 6, '#5A3418'); fillRR(c, x + 12, y + 12, w - 24, h * .55, 4, '#2A1A10'); for (const sx of [0, 1]) { const dx = x + 16 + sx * (w - 32) / 2; c.fillStyle = 'rgba(170,200,220,.18)'; c.fillRect(dx, y + 16, (w - 40) / 2, h * .55 - 8); c.strokeStyle = '#7A4A26'; c.lineWidth = 6; c.strokeRect(dx, y + 16, (w - 40) / 2, h * .55 - 8); }
  for (let r = 0; r < 2; r++) { fillRR(c, x + 16, y + 16 + (r + 1) * h * .18, w - 32, 8, 2, '#7A4A26'); for (let k = 0; k < 4; k++) { const px = x + 40 + k * (w - 80) / 3, py = y + (r + 1) * h * .18 + 4; if (r === 0) { circ(c, px, py - 30, 26, '#F2EEE4'); c.strokeStyle = '#2E4A8A'; c.lineWidth = 3; c.beginPath(); c.arc(px, py - 30, 20, 0, 7); c.stroke(); } else { c.fillStyle = 'rgba(220,235,245,.7)'; c.beginPath(); c.moveTo(px - 14, py - 60); c.lineTo(px + 14, py - 60); c.lineTo(px + 6, py - 20); c.lineTo(px + 10, py); c.lineTo(px - 10, py); c.lineTo(px - 6, py - 20); c.fill(); } } }
  for (let k = 0; k < 2; k++) { fillRR(c, x + 16 + k * (w - 32) / 2, y + h * .62, (w - 40) / 2, h * .34, 4, '#6A3E20'); circ(c, x + 16 + k * (w - 32) / 2 + (w - 40) / 4, y + h * .79, 7, '#C8A040'); }
  fillRR(c, x - 10, y - 16, w + 20, 18, 4, '#4A2A16'); // na górze: serwetka, figurka, radio
  fillRR(c, x + 20, y - 22, 120, 8, 2, '#F4F0E6'); fillRR(c, x + w - 170, y - 96, 150, 80, 10, '#7A5A3A'); fillRR(c, x + w - 160, y - 86, 70, 60, 6, '#C8B890'); for (let k = 0; k < 5; k++) c.fillRect(x + w - 156, y - 80 + k * 11, 62, 3); circ(c, x + w - 54, y - 66, 12, '#2A1A10'); circ(c, x + w - 54, y - 36, 9, '#2A1A10'); c.fillStyle = '#E8E4DA'; c.beginPath(); c.ellipse(x + 80, y - 60, 22, 40, 0, 0, 7); c.fill(); circ(c, x + 80, y - 110, 16, '#E8E4DA'); }
function szopka(c, x, y, s, lt) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#6A4426'; c.beginPath(); c.moveTo(-110, 0); c.lineTo(-110, -110); c.lineTo(0, -170); c.lineTo(110, -110); c.lineTo(110, 0); c.fill(); c.fillStyle = '#3A2414'; c.fillRect(-90, -100, 180, 100); c.strokeStyle = '#D8B860'; c.lineWidth = 3; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(-80 + k * 14, 0); c.lineTo(-84 + k * 14, -16); c.stroke(); } fillRR(c, -30, -34, 60, 26, 6, '#C8A060'); circ(c, 0, -40, 10, '#F1C9A5'); circ(c, -56, -60, 14, '#2E4A8A'); circ(c, -56, -82, 9, '#F1C9A5'); circ(c, 56, -60, 14, '#8A5A2A'); circ(c, 56, -82, 9, '#F1C9A5'); c.fillStyle = '#FFD24A'; c.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? 6 : 16; c.lineTo(Math.cos(a) * r, -190 + Math.sin(a) * r); } c.fill(); c.restore(); }
function poinsettia(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -30, -10, 60, 50, 8, '#B8702A'); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283; c.save(); c.translate(0, -30); c.rotate(a); c.fillStyle = k % 2 ? '#C8202E' : '#A8182A'; c.beginPath(); c.ellipse(0, -34, 12, 30, 0, 0, 7); c.fill(); c.restore(); } circ(c, 0, -30, 8, '#E8C050'); c.restore(); }
// tło pokoju babci (Wigilia): tynk z wzorem z wałka, lamperia, belka, okno z firanką, makatka, wycinanki, zegar wahadłowy, kredens, choinka z szopką
function pokojBabci2(c, lt, o = {}) { plaster(c, 0, 0, W, 1380); c.fillStyle = '#6E7E5E'; c.fillRect(0, 980, W, 400); c.fillStyle = '#4E5E40'; c.fillRect(0, 974, W, 10); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < 30; k++) c.fillRect(hash(k + 500) * W, 990 + hash(k + 501) * 380, 40, 2);
  fillRR(c, 0, 0, W, 54, 0, '#4A2E18'); c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(0, 50, W, 6);
  planks(c, 0, 1380, W, 540, '#5A3A20'); folkRug(c, 120, 1700, 840, 160);
  snowWin(c, 600, 300, 300, 340, lt, { view: (cc, l) => viewStar(cc, l, 600, 300, 300, 340) }); poinsettia(c, 690, 660, .8); fillRR(c, 790, 640, 40, 28, 6, '#E8E4DA');
  holyPic(c, 450, 240, lt); wycinanka(c, 300, 180, 54); wycinanka(c, 300, 330, 40, '#2E6A4A');
  makatka(c, 250, 600, 300, 170, lt);
  pendClock(c, 990, 330, lt, o.time || '18:10');
  kredens(c, 880, 700, 210, 600, lt);
  // opłatek/pająk ze słomy pod sufitem
  c.strokeStyle = '#D8B860'; c.lineWidth = 3; c.beginPath(); c.moveTo(760, 54); c.lineTo(760, 150); c.stroke(); c.save(); c.translate(760, 200); c.rotate(Math.sin(lt * .8) * .06); c.strokeStyle = '#E8C870'; c.lineWidth = 4; for (const [a, b] of [[[-44, 0], [0, -52]], [[0, -52], [44, 0]], [[44, 0], [0, 52]], [[0, 52], [-44, 0]], [[-44, 0], [44, 0]], [[0, -52], [0, 52]]]) { c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); } for (const [px, py] of [[-44, 0], [44, 0], [0, -52], [0, 52]]) circ(c, px, py, 7, '#C8302C'); c.restore();
  choinka(c, 130, 1330, .62, lt, { presents: true }); szopka(c, 140, 1330, .5, lt);
  lampaAbazur(c, 540, 250, lt, o.lampOff ? 0 : 1); }
// sień: tynk, wieszak z kożuchami, lustro, szafka z butami, drzwi z szybką i wieńcem
function sienWig(c, lt, o = {}) { const kn = o.knock ? Math.sin(lt * 60) * o.knock * 5 : 0, op = clamp(o.open || 0);
  plaster(c, 0, 0, W, 1420, '#DCD2BC', 'rgba(120,90,60,.14)'); c.fillStyle = '#5E6A7A'; c.fillRect(0, 1000, W, 420); c.fillStyle = '#3E4A5A'; c.fillRect(0, 994, W, 10);
  for (let r = 0; r < 12; r++) for (let q = 0; q < 12; q++) { fillRR(c, q * 92 - (r % 2) * 46, 1420 + r * 44, 90, 42, 2, (r + q) % 2 ? '#8A4A2A' : '#C89A6A'); }
  // drzwi
  c.fillStyle = '#0E0A08'; c.fillRect(310, 400, 460, 1030);
  if (op > 0) { const g = c.createLinearGradient(0, 420, 0, 1420); g.addColorStop(0, '#0A1430'); g.addColorStop(1, '#2A3A66'); c.fillStyle = g; c.fillRect(330, 420, 420, 1000); for (let k = 0; k < 5; k++) spruce(c, 360 + k * 90, 1080, 200, '#0A1410', '#9AA8C0'); c.fillStyle = '#A8B4CC'; c.fillRect(330, 1080, 420, 340); snowfallBox(c, lt, 330, 420, 420, 1000, 16); }
  c.save(); c.translate(330 + kn, 420); c.scale(1 - op * .85, 1); const dg = c.createLinearGradient(0, 0, 420, 0); dg.addColorStop(0, '#6A3E20'); dg.addColorStop(1, '#4A2A16'); c.fillStyle = dg; c.fillRect(0, 0, 420, 1000);
  for (const [px, py, pw, ph] of [[40, 300, 150, 300], [230, 300, 150, 300], [40, 650, 150, 300], [230, 650, 150, 300]]) { c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 6; c.strokeRect(px, py, pw, ph); c.strokeStyle = 'rgba(255,220,180,.12)'; c.lineWidth = 3; c.strokeRect(px + 8, py + 8, pw - 16, ph - 16); }
  // szybka (widok na zewnątrz)
  c.save(); c.beginPath(); c.rect(110, 60, 200, 190); c.clip(); c.translate(-330, -420); if (o.out) o.out(c, lt); else { c.fillStyle = '#0A1022'; c.fillRect(440, 480, 200, 190); snowfallBox(c, lt, 440, 480, 200, 190, 8); } c.restore(); c.strokeStyle = '#3A2010'; c.lineWidth = 12; c.strokeRect(110, 60, 200, 190); c.beginPath(); c.moveTo(210, 60); c.lineTo(210, 250); c.moveTo(110, 155); c.lineTo(310, 155); c.stroke();
  // wieniec z jedliny i czerwoną kokardą
  c.save(); c.translate(210, 470); for (let k = 0; k < 28; k++) { const a = k / 28 * 6.283; c.fillStyle = k % 2 ? '#1E4A2A' : '#2E6A3A'; c.beginPath(); c.ellipse(Math.cos(a) * 64, Math.sin(a) * 64, 26, 12, a + 1.6, 0, 7); c.fill(); } for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283; circ(c, Math.cos(a) * 64, Math.sin(a) * 64, 9, '#C8202E'); } c.fillStyle = '#C8202E'; c.beginPath(); c.moveTo(0, 60); c.lineTo(-40, 40); c.lineTo(-40, 84); c.fill(); c.beginPath(); c.moveTo(0, 60); c.lineTo(40, 40); c.lineTo(40, 84); c.fill(); c.restore();
  fillRR(c, 20, 520, 50, 110, 8, '#2A2A2E'); fillRR(c, 26, 556, 110, 22, 10, '#C8A040'); circ(c, 44, 600, 9, '#14141A'); fillRR(c, 30, 650, 36, 40, 6, '#3A3A40');
  c.restore();
  if (op < .2) { fillRR(c, 700 + kn, 640, 60, 18, 6, '#8A8A90'); c.strokeStyle = '#8A8A90'; c.lineWidth = 6; c.beginPath(); c.moveTo(760 + kn, 649); c.quadraticCurveTo(780, 680, 800, 652); c.stroke(); fillRR(c, 790, 630, 26, 50, 6, '#5A5A60'); }
  c.fillStyle = '#2A1A10'; c.fillRect(290, 380, 20, 1050); c.fillRect(770, 380, 20, 1050); c.fillRect(290, 380, 500, 26);
  if (op === 0) { c.save(); c.globalCompositeOperation = 'lighter'; const ug = c.createLinearGradient(0, 1420, 0, 1600); ug.addColorStop(0, 'rgba(170,195,255,.35)'); ug.addColorStop(1, 'rgba(170,195,255,0)'); c.fillStyle = ug; c.beginPath(); c.moveTo(330, 1420); c.lineTo(750, 1420); c.lineTo(820, 1600); c.lineTo(260, 1600); c.fill(); c.restore(); } else { c.fillStyle = '#E8EEF6'; c.beginPath(); c.moveTo(330, 1420); c.quadraticCurveTo(540, 1520, 760, 1420); c.lineTo(880, 1640); c.quadraticCurveTo(540, 1590, 220, 1640); c.fill(); }
  // wycieraczka
  fillRR(c, 360, 1470, 360, 90, 8, '#6A5A3A'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 3; for (let k = 0; k < 18; k++) { c.beginPath(); c.moveTo(370 + k * 20, 1476); c.lineTo(370 + k * 20, 1554); c.stroke(); }
  // wieszak z kożuchem, kurtką, czapką i szalikiem
  fillRR(c, 20, 470, 250, 24, 6, '#5A3418'); for (let k = 0; k < 4; k++) fillRR(c, 40 + k * 60, 490, 14, 34, 6, '#C8A040');
  c.fillStyle = '#B8905A'; c.beginPath(); c.moveTo(50, 520); c.quadraticCurveTo(10, 600, 20, 1000); c.lineTo(150, 1000); c.quadraticCurveTo(140, 600, 90, 520); c.fill(); c.fillStyle = '#F2EAD8'; c.fillRect(20, 980, 130, 24); c.fillRect(60, 530, 18, 450);
  c.fillStyle = '#2E4A6A'; c.beginPath(); c.moveTo(170, 520); c.quadraticCurveTo(140, 600, 150, 900); c.lineTo(260, 900); c.quadraticCurveTo(260, 600, 210, 520); c.fill(); c.strokeStyle = '#1E2A3A'; c.lineWidth = 4; c.beginPath(); c.moveTo(205, 540); c.lineTo(205, 890); c.stroke();
  c.fillStyle = '#C8202E'; c.beginPath(); c.ellipse(100, 450, 50, 34, 0, Math.PI, 0); c.fill(); circ(c, 100, 410, 16, '#F2EEE4'); c.fillStyle = '#E8B13A'; c.fillRect(220, 520, 26, 260); for (let k = 0; k < 5; k++) c.fillRect(216 + k * 6, 780, 4, 26);
  // lustro owalne
  c.fillStyle = '#7A5A30'; c.beginPath(); c.ellipse(930, 620, 110, 160, 0, 0, 7); c.fill(); const mg = c.createLinearGradient(830, 470, 1030, 780); mg.addColorStop(0, '#5A6A7A'); mg.addColorStop(1, '#1A2230'); c.fillStyle = mg; c.beginPath(); c.ellipse(930, 620, 92, 142, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 6; c.beginPath(); c.moveTo(880, 540); c.lineTo(910, 500); c.stroke();
  // szafka na buty, kalosze, walonki, parasol
  fillRR(c, 820, 1180, 240, 240, 6, '#6A3E20'); fillRR(c, 832, 1196, 216, 100, 4, '#5A3418'); fillRR(c, 832, 1306, 216, 100, 4, '#5A3418'); fillRR(c, 820, 1170, 240, 14, 4, '#4A2A16');
  for (const [bx, col] of [[860, '#2A3A2A'], [920, '#2A3A2A'], [990, '#4A4A50']]) { fillRR(c, bx, 1440, 50, 100, 10, col); fillRR(c, bx - 6, 1530, 66, 24, 8, col); }
  c.strokeStyle = '#1A1A1E'; c.lineWidth = 8; c.beginPath(); c.moveTo(800, 1100); c.lineTo(800, 1420); c.stroke(); c.fillStyle = '#1A1A1E'; c.beginPath(); c.moveTo(770, 1260); c.lineTo(800, 1080); c.lineTo(830, 1260); c.fill(); c.beginPath(); c.arc(810, 1100, 14, Math.PI, 0); c.stroke();
  // kinkiet
  fillRR(c, 900, 360, 60, 20, 6, '#C8A040'); c.fillStyle = '#F2E2C0'; c.beginPath(); c.moveTo(890, 300); c.lineTo(970, 300); c.lineTo(950, 360); c.lineTo(910, 360); c.fill();
  night(c, o.dark ?? .45, [{ x: 930, y: 330, r: 480, a: .85 }, { x: 540, y: 1460, r: 380, a: .5 }]); }
// front domu babci: x = lewa krawędź, yG = ziemia
function domFront(c, lt, x, yG, s, o = {}) { c.save(); c.translate(x, yG); c.scale(s, s); const w = 560, h = 640;
  // dach z dachówki ze śniegiem i komin z dymem
  c.fillStyle = '#6A2A20'; c.beginPath(); c.moveTo(-60, -h); c.lineTo(w * .45, -h - 300); c.lineTo(w + 120, -h); c.fill(); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(-60 + k * 30, -h - k * 36); c.lineTo(w + 120 - k * 30, -h - k * 36); c.stroke(); }
  c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-70, -h + 6); c.lineTo(w * .45, -h - 310); c.lineTo(w + 130, -h + 6); c.lineTo(w + 100, -h - 10); c.lineTo(w * .45, -h - 270); c.lineTo(-40, -h - 10); c.fill();
  fillRR(c, w * .7, -h - 330, 70, 180, 4, '#8A4A3A'); fillRR(c, w * .7 - 8, -h - 340, 86, 20, 4, '#EEF3FA'); for (let k = 0; k < 4; k++) { const q = (lt * .25 + k / 4) % 1; c.fillStyle = `rgba(200,206,220,${.35 * (1 - q)})`; c.beginPath(); c.arc(w * .7 + 35 + Math.sin(q * 5 + k) * 30, -h - 360 - q * 260, 26 + q * 50, 0, 7); c.fill(); }
  // ściana: tynk, cokół z kamienia
  c.fillStyle = '#D8D0BE'; c.fillRect(0, -h, w + 60, h); for (let k = 0; k < 30; k++) { c.fillStyle = 'rgba(120,110,90,.12)'; c.fillRect(hash(k + 700) * w, -h + hash(k + 701) * h, 30 + hash(k) * 50, 3); }
  for (let k = 0; k < 9; k++) fillRR(c, k * 70, -110, 66, 110, 6, k % 2 ? '#7A7A80' : '#8A8A90');
  // okno z firanką i światełkami choinki, zielone okiennice
  const win = (wx, wy) => { fillRR(c, wx - 60, wy, 50, 220, 4, '#2E5A3A'); fillRR(c, wx + 190, wy, 50, 220, 4, '#2E5A3A'); for (const sx of [wx - 60, wx + 190]) { c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 3; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(sx + 6, wy + 20 + k * 34); c.lineTo(sx + 44, wy + 20 + k * 34); c.stroke(); } }
    fillRR(c, wx - 10, wy - 10, 200, 240, 4, '#F2EEE4'); const lg = c.createLinearGradient(0, wy, 0, wy + 220); lg.addColorStop(0, o.lit ? '#FFD890' : '#2A2A30'); lg.addColorStop(1, o.lit ? '#E8A050' : '#1A1A20'); c.fillStyle = lg; c.fillRect(wx, wy, 180, 220);
    c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.moveTo(wx, wy); c.quadraticCurveTo(wx + 60, wy + 110, wx + 20, wy + 220); c.lineTo(wx, wy + 220); c.fill(); c.beginPath(); c.moveTo(wx + 180, wy); c.quadraticCurveTo(wx + 120, wy + 110, wx + 160, wy + 220); c.lineTo(wx + 180, wy + 220); c.fill();
    if (o.lit) for (let k = 0; k < 10; k++) circ(c, wx + 40 + hash(k + 80) * 100, wy + 60 + hash(k + 81) * 140, 4, ['#FF6A6A', '#6AC8FF', '#FFE06A', '#8AFF8A'][k % 4]);
    c.fillStyle = '#F2EEE4'; c.fillRect(wx + 86, wy, 8, 220); c.fillRect(wx, wy + 90, 180, 8); c.fillStyle = '#EEF3FA'; c.beginPath(); c.ellipse(wx + 90, wy + 228, 110, 14, 0, Math.PI, 0); c.fill(); };
  win(60, -h + 140);
  if (o.door) { fillRR(c, 340, -480, 200, 480, 6, '#2A1A10'); fillRR(c, 352, -468, 176, 468, 4, '#6A3E20'); fillRR(c, 380, -440, 120, 110, 4, '#E8C070'); for (let k = 0; k < 20; k++) { const a = k / 20 * 6.283; c.fillStyle = '#2E6A3A'; c.beginPath(); c.ellipse(440 + Math.cos(a) * 46, -270 + Math.sin(a) * 46, 18, 9, a + 1.6, 0, 7); c.fill(); } circ(c, 440, -230, 10, '#C8202E'); fillRR(c, 500, -240, 30, 12, 5, '#C8A040');
    c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(560, -520, 10, 560, -520, 380); g.addColorStop(0, 'rgba(255,200,120,.55)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(180, -900, 760, 760); c.restore(); fillRR(c, 548, -540, 30, 44, 8, '#FFE2A0'); fillRR(c, 540, -500, 46, 10, 4, '#2A2A2E');
    fillRR(c, 320, 0, 240, 30, 4, '#9A9AA0'); fillRR(c, 300, 30, 280, 30, 4, '#8A8A90'); c.fillStyle = '#EEF3FA'; c.fillRect(300, 26, 280, 8); }
  c.restore(); }
// wieś w Wigilię: kościół z oświetlonymi oknami, domy, stodoła, studnia z żurawiem, kapliczka, latarnia, maluch w śniegu, dom babci z przodu
function wiesWig(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1100); sky.addColorStop(0, '#03060F'); sky.addColorStop(1, '#1E2A4A'); c.fillStyle = sky; c.fillRect(0, 0, W, H); for (let k = 0; k < 70; k++) circ(c, hash(k + 1) * W, hash(k + 2) * 700, 1 + hash(k + 3) * 1.4, `rgba(255,255,255,${.4 + .4 * Math.sin(lt * 2 + k)})`);
  { const sx = 830, sy = 190; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(sx, sy, 2, sx, sy, 110); g.addColorStop(0, 'rgba(255,240,200,.9)'); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.fillRect(sx - 110, sy - 110, 220, 220); c.restore(); c.fillStyle = '#FFF6DA'; c.beginPath(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, r = k % 2 ? 6 : 26 + Math.sin(lt * 3) * 3; c.lineTo(sx + Math.cos(a) * r, sy + Math.sin(a) * r); } c.fill(); }
  c.fillStyle = '#121A2E'; c.beginPath(); c.moveTo(0, 820); c.quadraticCurveTo(300, 700, 560, 790); c.quadraticCurveTo(800, 720, W, 800); c.lineTo(W, 1000); c.lineTo(0, 1000); c.fill();
  for (let k = 0; k < 18; k++) spruce(c, k * 64, 860 + hash(k + 30) * 30, 120 + hash(k + 31) * 80, '#08100E', '#5A6884');
  // kościół z wieżą
  c.save(); c.translate(250, 940); c.fillStyle = '#C8C0B0'; c.fillRect(-120, -200, 240, 200); c.fillStyle = '#5A2A20'; c.beginPath(); c.moveTo(-136, -200); c.lineTo(0, -290); c.lineTo(136, -200); c.fill(); c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-136, -200); c.lineTo(0, -290); c.lineTo(136, -200); c.lineTo(116, -210); c.lineTo(0, -272); c.lineTo(-116, -210); c.fill(); c.fillStyle = '#C8C0B0'; c.fillRect(-190, -400, 90, 400); c.fillStyle = '#3A4A3A'; c.beginPath(); c.moveTo(-200, -400); c.quadraticCurveTo(-145, -470, -145, -540); c.quadraticCurveTo(-145, -470, -90, -400); c.fill(); fillRR(c, -149, -600, 8, 70, 2, '#E8C050'); fillRR(c, -165, -580, 40, 8, 2, '#E8C050');
  for (const [wx, wy] of [[-70, -150], [0, -150], [70, -150], [-145, -330]]) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(wx, wy, 2, wx, wy, 80); g.addColorStop(0, 'rgba(255,200,120,.6)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(wx - 80, wy - 80, 160, 160); c.restore(); c.fillStyle = '#FFD27A'; c.beginPath(); c.moveTo(wx - 16, wy + 40); c.lineTo(wx - 16, wy - 20); c.quadraticCurveTo(wx, wy - 40, wx + 16, wy - 20); c.lineTo(wx + 16, wy + 40); c.fill(); }
  c.restore();
  // dalsze domy
  for (const [hx, hy, hs, col] of [[470, 990, .5, '#B8B0A0'], [640, 1000, .44, '#C8B898'], [760, 980, .38, '#A8A8A8']]) { c.save(); c.translate(hx, hy); c.scale(hs, hs); c.fillStyle = col; c.fillRect(0, -300, 360, 300); c.fillStyle = '#4A2420'; c.beginPath(); c.moveTo(-30, -300); c.lineTo(180, -460); c.lineTo(390, -300); c.fill(); c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-34, -296); c.lineTo(180, -466); c.lineTo(394, -296); c.lineTo(370, -310); c.lineTo(180, -440); c.lineTo(-10, -310); c.fill(); for (const wx of [50, 220]) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(wx + 45, -170, 4, wx + 45, -170, 140); g.addColorStop(0, 'rgba(255,200,120,.5)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(wx - 100, -310, 290, 290); c.restore(); fillRR(c, wx, -230, 90, 110, 4, '#FFD27A'); c.fillStyle = '#C89040'; c.fillRect(wx + 42, -230, 6, 110); c.fillRect(wx, -180, 90, 6); } fillRR(c, 260, -520, 40, 120, 2, '#7A3A2A'); c.restore(); }
  // stodoła
  c.save(); c.translate(860, 1060); c.fillStyle = '#5A3A26'; c.fillRect(0, -260, 280, 260); for (let k = 0; k < 9; k++) { c.fillStyle = k % 2 ? 'rgba(0,0,0,.18)' : 'rgba(255,255,255,.04)'; c.fillRect(k * 32, -260, 30, 260); } c.fillStyle = '#2A1A10'; c.beginPath(); c.moveTo(-20, -260); c.lineTo(140, -380); c.lineTo(300, -260); c.fill(); c.fillStyle = '#EEF3FA'; c.beginPath(); c.moveTo(-24, -256); c.lineTo(140, -386); c.lineTo(304, -256); c.lineTo(280, -270); c.lineTo(140, -360); c.lineTo(0, -270); c.fill(); c.strokeStyle = '#E8DCC0'; c.lineWidth = 6; c.strokeRect(70, -180, 140, 180); c.beginPath(); c.moveTo(70, -180); c.lineTo(210, 0); c.moveTo(210, -180); c.lineTo(70, 0); c.stroke(); c.restore();
  // śnieg na ziemi
  c.fillStyle = '#AEB8CE'; c.beginPath(); c.moveTo(0, 1040); c.quadraticCurveTo(540, 1000, W, 1050); c.lineTo(W, H); c.lineTo(0, H); c.fill(); const sg = c.createLinearGradient(0, 1040, 0, H); sg.addColorStop(0, 'rgba(10,16,34,.45)'); sg.addColorStop(1, 'rgba(10,16,34,0)'); c.fillStyle = sg; c.fillRect(0, 1040, W, 880);
  // droga z koleinami do kościoła
  c.fillStyle = '#98A2BA'; c.beginPath(); c.moveTo(380, 1920); c.quadraticCurveTo(300, 1300, 250, 1040); c.lineTo(300, 1040); c.quadraticCurveTo(420, 1300, 640, 1920); c.fill(); c.strokeStyle = 'rgba(60,70,100,.4)'; c.lineWidth = 6; for (const d of [60, 160]) { c.beginPath(); c.moveTo(390 + d, 1920); c.quadraticCurveTo(320 + d * .4, 1300, 270 + d * .1, 1040); c.stroke(); }
  // latarnia uliczna
  c.strokeStyle = '#2A2A30'; c.lineWidth = 12; c.beginPath(); c.moveTo(150, 1700); c.lineTo(150, 1180); c.quadraticCurveTo(150, 1140, 200, 1140); c.stroke(); fillRR(c, 180, 1140, 60, 24, 6, '#2A2A30'); c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(210, 1170, 4, 210, 1400, 420); lg.addColorStop(0, 'rgba(255,190,100,.5)'); lg.addColorStop(1, 'rgba(255,190,100,0)'); c.fillStyle = lg; c.fillRect(-200, 1100, 820, 700); c.restore(); fillRR(c, 190, 1162, 40, 12, 4, '#FFE2A0');
  // studnia z żurawiem
  c.save(); c.translate(560, 1330); fillRR(c, -70, -90, 140, 90, 8, '#7A7A80'); for (let k = 0; k < 3; k++) c.fillRect(-70, -90 + k * 30, 140, 3); fillRR(c, -76, -100, 152, 18, 6, '#EEF3FA'); c.strokeStyle = '#3A2414'; c.lineWidth = 14; c.beginPath(); c.moveTo(120, 0); c.lineTo(120, -280); c.stroke(); c.lineWidth = 10; c.beginPath(); c.moveTo(-40, -360); c.lineTo(260, -200); c.stroke(); c.lineWidth = 3; c.beginPath(); c.moveTo(-40, -360); c.lineTo(-40, -110); c.stroke(); fillRR(c, -56, -110, 32, 30, 4, '#5A5A60'); c.restore();
  // kapliczka przydrożna ze zniczem
  kapliczka(c, 70, 1460, 1.0, lt); circ(c, 70, 1388, 8 + Math.sin(lt * 12) * 1.5, '#FF6A3A');
  // maluch zasypany śniegiem
  c.save(); c.translate(340, 1520); c.scale(.8, .8); fillRR(c, -120, -90, 240, 90, 30, '#B8302C'); c.fillStyle = '#B8302C'; c.beginPath(); c.moveTo(-80, -90); c.quadraticCurveTo(-60, -160, 0, -160); c.quadraticCurveTo(70, -160, 90, -90); c.fill(); fillRR(c, -60, -148, 60, 50, 8, '#2A3450'); fillRR(c, 10, -148, 60, 50, 8, '#2A3450'); c.fillStyle = '#EEF3FA'; c.beginPath(); c.ellipse(0, -158, 90, 22, 0, Math.PI, 0); c.fill(); c.fillRect(-124, -98, 248, 10); circ(c, -70, 0, 26, '#1A1A1E'); circ(c, 70, 0, 26, '#1A1A1E'); c.restore();
  // płot sztachetowy
  for (let k = 0; k < 18; k++) { const fx = 380 + k * 40; fillRR(c, fx, 1560, 16, 120, 3, '#4A3020'); c.fillStyle = '#EEF3FA'; c.fillRect(fx - 2, 1556, 20, 8); } c.fillStyle = '#4A3020'; c.fillRect(380, 1590, 720, 10); c.fillRect(380, 1640, 720, 10);
  // dom babci z przodu po prawej
  domFront(c, lt, 640, 1780, .72, { door: true, lit: 1 });
  // brzozy
  for (const [bx, bh] of [[40, 900], [1040, 700]]) { c.fillStyle = '#E8E4DA'; c.fillRect(bx - 14, 1920 - bh, 28, bh); c.fillStyle = '#1A1A1E'; for (let k = 0; k < 10; k++) c.fillRect(bx - 14 + (k % 2) * 12, 1920 - bh + k * bh / 10, 14, 6); c.strokeStyle = '#2A2A2E'; c.lineWidth = 4; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(bx, 1920 - bh + 60 + k * 60); c.lineTo(bx + (k % 2 ? 90 : -90), 1920 - bh + k * 60); c.stroke(); } }
  snowfall(c, lt, 90, .8);
  night(c, o.dark ?? .25, [{ x: 210, y: 1300, r: 460, a: .8 }, { x: 250, y: 800, r: 300, a: .6 }, { x: 900, y: 1300, r: 520, a: .8 }, { x: 830, y: 190, r: 260, a: .5 }]); }
function lampaAbazur(c, x, y, lt, on = 1) { const sw = Math.sin(lt * .9) * 3; c.strokeStyle = '#1A1A1A'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, 54); c.lineTo(x + sw, y); c.stroke(); c.save(); c.translate(x + sw, y);
  if (on) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, 80, 10, 0, 200, 600); g.addColorStop(0, 'rgba(255,200,130,.45)'); g.addColorStop(1, 'rgba(255,200,130,0)'); c.fillStyle = g; c.fillRect(-600, -100, 1200, 1100); c.restore(); }
  const g2 = c.createLinearGradient(-110, 0, 110, 0); g2.addColorStop(0, on ? '#B8602A' : '#5A3018'); g2.addColorStop(.5, on ? '#F0A050' : '#7A4420'); g2.addColorStop(1, on ? '#B8602A' : '#5A3018'); c.fillStyle = g2; c.beginPath(); c.moveTo(-50, 0); c.lineTo(50, 0); c.lineTo(120, 100); c.lineTo(-120, 100); c.fill(); c.fillStyle = '#7A2A1A'; c.fillRect(-122, 96, 244, 10); c.strokeStyle = '#C8A040'; c.lineWidth = 3; for (let k = 0; k < 24; k++) { const fx = -116 + k * 10; c.beginPath(); c.moveTo(fx, 106); c.lineTo(fx + Math.sin(lt * 2 + k) * 2, 126); c.stroke(); } if (on) ell(c, 0, 102, 60, 8, '#FFF0C8'); c.restore(); }
// ---------- PAPA FRITA (legenda z kuchni, śmieszno-straszna) ----------
const KUBAP = { kind: 'kuba', home: true, cloth: '#3A5A8A' }, MAMAK = { kind: 'mama', cloth: '#7A1A2E' };
const FRY = '#F4C24A', FRY2 = '#DDA232', FRY3 = '#B9801E';
function fry(c, x, y, len, ang, w = 30) { c.save(); c.translate(x, y); c.rotate(ang); fillRR(c, -w / 2, -len, w, len, 6, FRY); c.fillStyle = FRY2; c.fillRect(w / 2 - 8, -len + 6, 6, len - 10); fillRR(c, -w / 2, -len, w, 14, 6, FRY3); c.restore(); }
function papaHead(c, lt, o = {}) { const g = o.grin ?? .6, dn = o.dance ? Math.sin(lt * 9) : 0;
  for (let k = 0; k < 15; k++) { const a = -.7 + k * .1 + Math.sin(lt * 3 + k) * .04 + dn * .05; fry(c, -150 + k * 21, -170, 170 + hash(k + 3) * 90, a, 34); }
  const cg = c.createLinearGradient(0, -210, 0, 230); cg.addColorStop(0, '#E8333E'); cg.addColorStop(1, '#A81C28'); c.fillStyle = cg; c.beginPath(); c.moveTo(-195, -200); c.lineTo(195, -200); c.lineTo(150, 230); c.lineTo(-150, 230); c.closePath(); c.fill();
  c.fillStyle = '#FFF1D6'; c.beginPath(); c.moveTo(-170, 140); for (let k = 0; k <= 12; k++) c.lineTo(-170 + k * 28.3, 140 + (k % 2 ? -14 : 0)); c.lineTo(160, 182); c.lineTo(-160, 182); c.closePath(); c.fill(); for (let k = 0; k < 6; k++) circ(c, -120 + k * 48, 164, 6, '#F4C24A');
  const lk = (o.look || 0) * 14, tw = o.twitch ? Math.sin(lt * 40) * 4 : 0;
  for (const sx of [-1, 1]) { const ex = sx * 78, ey = -40; ell(c, ex, ey, 60, 70, '#FFFFFF'); c.strokeStyle = '#5A0E16'; c.lineWidth = 5; c.beginPath(); c.ellipse(ex, ey, 60, 70, 0, 0, 7); c.stroke();
    if (o.black) { ell(c, ex, ey, 52, 62, '#050306'); circ(c, ex - 14, ey - 20, 8, 'rgba(255,255,255,.8)'); } else { circ(c, ex + lk + tw, ey + 8, 24, '#14080A'); circ(c, ex + lk + tw - 8, ey, 7, '#FFFFFF'); }
    if (o.angry) { c.save(); c.translate(ex, ey - 86); c.rotate(sx * .45); fillRR(c, -54, -12, 108, 24, 12, '#4A0A10'); c.restore(); } else { c.save(); c.translate(ex, ey - 92); c.rotate(-sx * .15); fillRR(c, -44, -8, 88, 16, 8, '#4A0A10'); c.restore(); } }
  circ(c, -128, 52, 22, 'rgba(255,140,150,.55)'); circ(c, 128, 52, 22, 'rgba(255,140,150,.55)');
  const mw = 120 + 110 * g, mh = 20 + 70 * g; c.fillStyle = '#2A0408'; c.beginPath(); c.moveTo(-mw, 60); c.quadraticCurveTo(0, 60 + mh * 2, mw, 60); c.quadraticCurveTo(0, 60 + mh * .5, -mw, 60); c.fill();
  c.save(); c.beginPath(); c.moveTo(-mw, 60); c.quadraticCurveTo(0, 60 + mh * 2, mw, 60); c.quadraticCurveTo(0, 60 + mh * .5, -mw, 60); c.clip(); for (let k = -6; k <= 6; k++) fillRR(c, k * mw / 6.5 - 9, 60 + mh * .2 + Math.abs(k) * -2, 18, 26, 4, '#FFFDF4'); c.restore();
  if (o.drip) for (let k = 0; k < 3; k++) { const p = ((lt * .5 + k * .33) % 1); fillRR(c, -mw * .6 + k * mw * .6 - 6, 70 + mh * .9, 12, 20 + p * 60, 6, '#C81E1E'); circ(c, -mw * .6 + k * mw * .6, 90 + mh * .9 + p * 60, 9, '#C81E1E'); } }
function papaFrita(c, x, y, s, lt, o = {}) { const d = o.dance ? 1 : 0, b = d * Math.abs(Math.sin(lt * 9)) * 30; c.save(); c.translate(x, y - b); c.scale(s, s);
  for (const sx of [-1, 1]) { const sw = d * Math.sin(lt * 9 + (sx > 0 ? 3.14 : 0)) * .25; fry(c, sx * 60, 520 + b / s, 320, sx * .08 + sw * .3, 40); fillRR(c, sx * 60 - 50 + sw * 60, 500 + b / s, 100, 46, 22, '#D7263D'); fillRR(c, sx * 60 - 50 + sw * 60, 530 + b / s, 100, 14, 6, '#FFFFFF'); }
  for (const sx of [-1, 1]) { const a = sx * (1.9 + d * Math.sin(lt * 9 + (sx > 0 ? 0 : 3.14)) * .5) + (o.armsUp ? -sx * .9 : 0); fry(c, sx * 170, 60, 230, a, 36); const hx = sx * 170 + Math.sin(a) * 230, hy = 60 - Math.cos(a) * 230; circ(c, hx, hy, 40, '#FFFFFF'); c.strokeStyle = '#C8C8C8'; c.lineWidth = 4; c.beginPath(); c.arc(hx, hy, 40, 0, 7); c.stroke(); }
  papaHead(c, lt, o); c.restore(); }
function smallFry(c, x, y, s, lt, ph = 0) { const h = Math.abs(Math.sin(lt * 10 + ph)) * 40; c.save(); c.translate(x, y - h * s); c.scale(s, s); c.rotate(Math.sin(lt * 10 + ph) * .15); fillRR(c, -22, -160, 44, 160, 8, FRY); fillRR(c, -22, -160, 44, 16, 8, FRY3); for (const sx of [-1, 1]) { circ(c, sx * 9, -110, 9, '#FFFFFF'); circ(c, sx * 9 + 2, -108, 4, '#14080A'); } c.strokeStyle = '#4A1A08'; c.lineWidth = 3; c.beginPath(); c.arc(0, -90, 8, .2, 2.9); c.stroke(); c.restore(); }
function bottle(c, x, y, s, col, cap, lab) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -50, -200, 100, 200, 28, col); fillRR(c, -26, -250, 52, 60, 10, cap); fillRR(c, -10, -280, 20, 36, 6, cap); fillRR(c, -42, -140, 84, 70, 8, '#FFFFFF'); txt(c, lab, 0, -104, 15, '#2A2D36', 900); c.restore(); }
function frytkownica(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = 'rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(0, 6, 150, 20, 0, 0, 7); c.fill();
  fillRR(c, -130, -280, 260, 286, 60, '#1E2026'); fillRR(c, -100, -270, 200, 30, 14, '#2C2F38'); for (let k = 0; k < 6; k++) fillRR(c, -80 + k * 30, -264, 14, 18, 4, '#14161A');
  fillRR(c, -70, -225, 140, 60, 12, '#07080B'); if (o.disp) { c.save(); c.shadowColor = '#FF4A2A'; c.shadowBlur = 18; txt(c, o.disp, 0, -194, 36, '#FF5A3A', 900); c.restore(); }
  const op = o.open || 0; fillRR(c, -118, -140 + op * 30, 236, 136, 34, '#26282F'); fillRR(c, -50, -96 + op * 30, 100, 26, 10, '#3A3D46');
  if (op > 0) { fillRR(c, -110, -40 + op * 40, 220, 70, 16, '#1A1C22'); for (let k = 0; k < 12; k++) fry(c, -90 + k * 16, -10 + op * 40, 50 + hash(k) * 30, -.5 + hash(k + 9), 16); }
  if (o.hot) for (let k = 0; k < 4; k++) { const p = (lt * .6 + k / 4) % 1; c.fillStyle = `rgba(255,255,255,${.25 * (1 - p)})`; c.beginPath(); c.arc(-40 + k * 26 + Math.sin(p * 6) * 10, -300 - p * 160, 12 + p * 26, 0, 7); c.fill(); }
  c.restore(); }
function kuchniaPF(c, lt, o = {}) { kuchniaBlok(c, lt, { clock: o.clock || [21, 30] }); frytkownica(c, 700, 1000, .62, lt, { disp: o.disp, hot: o.hot, open: o.open }); if (o.dark) { night(c, o.dark, o.lights || [{ x: 700, y: 900, r: 260, a: .6 }]); } }
function kartaPapa(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#F4C24A'; c.shadowBlur = 30; txt(c, 'PAPA FRITA', 540, 310, 116, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z kuchni', 540, 400, 34, '#F4C24A', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); const bg = c.createRadialGradient(540, 840, 40, 540, 840, 520); bg.addColorStop(0, '#5A2A10'); bg.addColorStop(1, '#120806'); c.fillStyle = bg; c.fillRect(160, 460, 760, 760);
  c.translate(540, 900); c.scale(.95, .95); papaHead(c, lt, { grin: .3 + .7 * clamp((lt - 1.4) / .5), dance: lt > 1.4, drip: lt > 2.2 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: po północy przy frytkownicy', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'NIE ZNOSI: majonezu', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
// ===== v2: PAPA FRITAS = ziemniak (oczy, kiełki, patykowate rączki) + nocny fast food „FRYTKI 24H” =====
const SKIN = '#E2BE68', SKIN2 = '#C99A48', SPOT = 'rgba(150,100,40,.35)';
function papaHead(c, lt, o = {}) { const g = o.grin ?? 0, op = o.open ?? .6, dn = o.dance ? Math.sin(lt * 9) : 0, tw = o.twitch ? Math.sin(lt * 40) * 4 : 0;
  // kiełki
  for (let k = 0; k < 3; k++) { c.save(); c.translate(-30 + k * 30, -238); c.rotate(-.5 + k * .5 + dn * .1); c.fillStyle = '#4E9A3A'; c.beginPath(); c.ellipse(0, -36, 16, 40, 0, 0, 7); c.fill(); c.fillStyle = '#6CBE4E'; c.beginPath(); c.ellipse(-4, -40, 7, 28, 0, 0, 7); c.fill(); c.restore(); }
  const bg = c.createRadialGradient(-60, -90, 30, 0, 0, 290); bg.addColorStop(0, '#F2D58A'); bg.addColorStop(.6, SKIN); bg.addColorStop(1, SKIN2); c.fillStyle = bg; c.beginPath(); c.ellipse(0, 0, 205, 250, dn * .03, 0, 7); c.fill(); c.strokeStyle = 'rgba(90,55,20,.6)'; c.lineWidth = 7; c.stroke(); c.save(); c.globalAlpha = .35; c.strokeStyle = '#FFF2C8'; c.lineWidth = 14; c.beginPath(); c.ellipse(0, 0, 180, 228, 0, 3.6, 4.5); c.stroke(); c.restore();
  for (const [sx, sy, r] of [[-120, -150, 10], [130, -100, 8], [-150, 60, 12], [140, 120, 9], [60, -190, 7], [-60, 190, 9]]) circ(c, sx, sy, r, SPOT);
  // brwi z kiełków
  const ang = o.angry ? .45 : -.15; for (const sx of [-1, 1]) { c.save(); c.translate(sx * 78, -150); c.rotate(sx * ang); fillRR(c, -50, -12, 100, 24, 12, '#3E8A30'); fillRR(c, -40, -12, 40, 10, 5, '#6CBE4E'); c.restore(); }
  if (o.shades) { fillRR(c, -170, -110, 150, 70, 16, '#0A0A0E'); fillRR(c, 20, -110, 150, 70, 16, '#0A0A0E'); fillRR(c, -30, -96, 60, 14, 6, '#0A0A0E'); fillRR(c, -150, -100, 40, 12, 6, 'rgba(255,255,255,.35)'); fillRR(c, 40, -100, 40, 12, 6, 'rgba(255,255,255,.35)'); }
  else for (const sx of [-1, 1]) { const ex = sx * 80, ey = -70, sz = o.small ? .75 : 1; ell(c, ex, ey, 66 * sz, 74 * sz, '#FFFFFF'); c.strokeStyle = 'rgba(80,50,20,.5)'; c.lineWidth = 4; c.beginPath(); c.ellipse(ex, ey, 66 * sz, 74 * sz, 0, 0, 7); c.stroke();
    if (o.black) { ell(c, ex, ey, 58, 66, '#050306'); circ(c, ex - 16, ey - 22, 9, 'rgba(255,255,255,.85)'); } else { const lk = (o.look || 0) * 16; circ(c, ex + lk + tw, ey + 10, 30 * sz, '#0A0A0E'); circ(c, ex + lk + tw - 10, ey, 9, '#FFFFFF'); if (!o.noBlink && (lt + (o.ph || 0)) % 3.1 < .13) { ell(c, ex, ey, 70 * sz, 78 * sz, SKIN2); c.strokeStyle = '#5A3A14'; c.lineWidth = 6; c.beginPath(); c.moveTo(ex - 60 * sz, ey + 8); c.quadraticCurveTo(ex, ey + 30, ex + 60 * sz, ey + 8); c.stroke(); } } }
  circ(c, -140, 50, 34, 'rgba(255,120,140,.55)'); circ(c, 140, 50, 34, 'rgba(255,120,140,.55)');
  if (o.stache) { c.fillStyle = '#2A1408'; c.beginPath(); c.moveTo(0, 40); c.quadraticCurveTo(-60, 10, -110, 60); c.quadraticCurveTo(-60, 50, 0, 60); c.quadraticCurveTo(60, 50, 110, 60); c.quadraticCurveTo(60, 10, 0, 40); c.fill(); }
  if (g > .5) { const mw = 90 + 110 * g; c.fillStyle = '#2A0408'; c.beginPath(); c.moveTo(-mw, 80); c.quadraticCurveTo(0, 80 + 170 * (g - .3), mw, 80); c.quadraticCurveTo(0, 110, -mw, 80); c.fill(); c.save(); c.beginPath(); c.moveTo(-mw, 80); c.quadraticCurveTo(0, 80 + 170 * (g - .3), mw, 80); c.quadraticCurveTo(0, 110, -mw, 80); c.clip(); for (let k = -6; k <= 6; k++) fillRR(c, k * mw / 6.5 - 9, 88, 18, 26, 4, '#FFFDF4'); c.restore(); if (o.drip) for (let k = 0; k < 3; k++) { const p = (lt * .5 + k * .33) % 1; fillRR(c, -mw * .5 + k * mw * .5 - 6, 100 + 40 * g, 12, 20 + p * 60, 6, '#C81E1E'); } }
  else { const mo = .35 + op * (o.sing ? (.5 + .5 * Math.abs(Math.sin(lt * 9))) : 1); ell(c, 0, 100, 62, 60 * mo, '#E86A8A'); ell(c, 0, 104, 44, 44 * mo, '#5A0E1E'); ell(c, 0, 104 + 22 * mo, 26, 14 * mo, '#F08AA0'); } }
function papaFrita(c, x, y, s, lt, o = {}) { const d = o.dance ? 1 : 0, b = d * Math.abs(Math.sin(lt * 9)) * 30; c.save(); c.translate(x, y - b); c.scale(s, s);
  if (!o.noShadow) ell(c, 0, 540 + b / s, 300 - b * 2, 46, 'rgba(0,0,0,.35)');
  for (const sx of [-1, 1]) { const sw = d * Math.sin(lt * 9 + (sx > 0 ? 3.14 : 0)) * .3; c.strokeStyle = SKIN2; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(sx * 70, 220); c.lineTo(sx * 90 + sw * 80, 500 + b / s); c.stroke(); const fx = sx * 90 + sw * 80; ell(c, fx + sx * 20, 510 + b / s, 62, 32, sx > 0 ? '#E8508A' : '#4AA8E8'); fillRR(c, fx + sx * 20 - 55, 520 + b / s, 110, 14, 7, '#FFFFFF'); }
  for (const sx of [-1, 1]) { const a = sx * (2.3 + d * Math.sin(lt * 9 + (sx > 0 ? 0 : 3.14)) * .5) + (o.armsUp ? -sx * 1.3 : 0) + (o.point && sx < 0 ? .9 : 0); const L = 260, ax = sx * 190, ay = 0; const hx = ax + Math.sin(a) * L, hy = ay - Math.cos(a) * L; c.strokeStyle = SKIN2; c.lineWidth = 20; c.lineCap = 'round'; c.beginPath(); c.moveTo(ax, ay); c.lineTo(hx, hy); c.stroke(); circ(c, hx, hy, 34, '#FFFFFF'); c.strokeStyle = '#D0D0D0'; c.lineWidth = 3; c.beginPath(); c.arc(hx, hy, 34, 0, 7); c.stroke(); }
  const sq = d * (Math.abs(Math.sin(lt * 9)) < .3 ? .07 : -.03); c.save(); c.translate(0, 250); c.scale(1 + sq, 1 - sq); c.translate(0, -250); papaHead(c, lt, o); c.restore(); c.restore(); }
function smallFry(c, x, y, s, lt, ph = 0) { const h = Math.abs(Math.sin(lt * 10 + ph)) * 40; c.save(); c.translate(x, y - h * s - 70 * s); c.scale(s * .38, s * .38); c.rotate(Math.sin(lt * 10 + ph) * .12); for (const sx of [-1, 1]) { c.strokeStyle = SKIN2; c.lineWidth = 20; c.beginPath(); c.moveTo(sx * 60, 200); c.lineTo(sx * 70, 330); c.stroke(); ell(c, sx * 80, 340, 44, 24, sx > 0 ? '#E8508A' : '#4AA8E8'); } ell(c, 0, 360, 150, 26, 'rgba(0,0,0,.3)'); papaHead(c, lt, { open: .8, sing: true, look: (ph % 2) - .5, ph: ph * 1.3, shades: ph === 1 }); if (ph === 2) { c.fillStyle = '#E8508A'; c.beginPath(); c.moveTo(0, -250); c.lineTo(-70, -300); c.lineTo(-70, -200); c.fill(); c.beginPath(); c.moveTo(0, -250); c.lineTo(70, -300); c.lineTo(70, -200); c.fill(); circ(c, 0, -250, 20, '#C8306A'); } c.restore(); }
function kartaPapa(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#FF4FA0'; c.shadowBlur = 30; txt(c, 'PAPA FRITAS', 540, 310, 110, '#FFFFFF', 900); c.restore(); txt(c, 'legenda z fast fooda', 540, 400, 34, '#F4C24A', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); discoBg(c, lt, 160, 460, 760, 760);
  c.translate(540, 900); c.scale(.95, .95); papaHead(c, lt, { shades: lt < 2.2, stache: lt < 2.2, open: .9, sing: true, grin: lt > 2.6 ? .95 : 0, black: lt > 2.6 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: po północy, gdy ktoś je frytki', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'NIE ZNOSI: frytek z majonezem', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
function discoBg(c, lt, x, y, w, h) { const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#2A1450'); g.addColorStop(1, '#120A24'); c.fillStyle = g; c.fillRect(x, y, w, h); const cols = ['#E85AA8', '#5AC8E8', '#F4D04A', '#9A6AE8']; const ty = y + h * .62; for (let r = 0; r < 4; r++) for (let q = -2; q < 8; q++) { const on = ((r + q + Math.floor(lt * 4)) % 3) === 0; c.fillStyle = cols[(r + q + 8) % 4]; c.globalAlpha = on ? .95 : .55; c.fillRect(x + q * w / 6 + r * 20, ty + r * h * .1, w / 6 - 6, h * .1 - 6); } c.globalAlpha = 1; for (let k = 0; k < 16; k++) circ(c, x + 30 + k * (w - 60) / 15, y + 60, 6, (Math.floor(lt * 6) + k) % 2 ? '#FFF4C0' : '#8A7A50'); }
// ---------- fast food „FRYTKI 24H” ----------
function friesIcon(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); for (let k = 0; k < 7; k++) fillRR(c, -40 + k * 12, -70 - (k % 2) * 14, 10, 70, 3, '#F4C24A'); c.fillStyle = '#D7263D'; c.beginPath(); c.moveTo(-50, -20); c.lineTo(50, -20); c.lineTo(40, 40); c.lineTo(-40, 40); c.fill(); c.restore(); }
function neon(c, s, x, y, size, col, on = 1) { c.save(); c.shadowColor = col; c.shadowBlur = 30 * on; txt(c, s, x, y, size, on > .5 ? '#FFFFFF' : col, 900); c.restore(); }
function fastfood(c, lt, o = {}) { const fl = o.flicker ? (Math.sin(lt * 23) > .6 ? .35 : 1) : 1;
  const wg = c.createLinearGradient(0, 0, 0, 1150); wg.addColorStop(0, '#F6E9D2'); wg.addColorStop(1, '#E8D2AE'); c.fillStyle = wg; c.fillRect(0, 0, W, 1400);
  fillRR(c, 0, 0, W, 130, 0, '#C8202E'); for (let k = 0; k < 12; k++) fillRR(c, k * 96, 120, 48, 14, 0, '#F4C24A');
  neon(c, 'FRYTKI 24H', 540, 68, 64, '#F4C24A', fl);
  // tablice menu
  const items = [['DUŻE FRYTKI', '7,99'], ['BURGER NOCNY', '12,99'], ['NUGGETSY x9', '10,49'], ['NAPÓJ', '5,49']];
  for (let b = 0; b < 3; b++) { const bx = 110 + b * 290; fillRR(c, bx, 170, 270, 300, 12, '#16181F'); c.save(); c.globalAlpha = fl; const lg = c.createLinearGradient(bx, 170, bx, 470); lg.addColorStop(0, 'rgba(255,240,200,.16)'); lg.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = lg; c.fillRect(bx, 170, 270, 300); c.restore();
    if (b === 1) { friesIcon(c, bx + 135, 330, 1.6); txt(c, 'DUŻE FRYTKI', bx + 135, 410, 26, '#FFFFFF', 900); txt(c, '7,99 zł', bx + 135, 446, 26, '#F4C24A', 900); }
    else for (let i = 0; i < 2; i++) { const it = items[b === 0 ? i : i + 2]; txt(c, it[0], bx + 20, 230 + i * 110, 24, '#FFFFFF', 900, 'left'); txt(c, it[1] + ' zł', bx + 20, 270 + i * 110, 24, '#F4C24A', 900, 'left'); fillRR(c, bx + 190, 200 + i * 110, 60, 60, 10, i ? '#8A5A2A' : '#C8302F'); } }
  // okienko do kuchni + lampy grzewcze + drzwi
  fillRR(c, 150, 540, 600, 400, 8, '#2A2C34'); c.save(); c.beginPath(); c.rect(162, 552, 576, 376); c.clip(); c.fillStyle = o.kitchenDark ? '#07080B' : '#3A3E48'; c.fillRect(162, 552, 576, 376); for (let k = 0; k < 4; k++) { fillRR(c, 190 + k * 140, 600, 110, 160, 8, '#8A8E98'); fillRR(c, 200 + k * 140, 620, 90, 50, 6, o.kitchenDark ? '#1A1A1A' : '#C8A040'); }
  for (let k = 0; k < 3; k++) { const hx = 260 + k * 190; fillRR(c, hx - 60, 560, 120, 20, 6, '#1A1C22'); const hg = c.createRadialGradient(hx, 620, 10, hx, 760, 240); hg.addColorStop(0, `rgba(255,120,40,${.55 * fl})`); hg.addColorStop(1, 'rgba(255,120,40,0)'); c.fillStyle = hg; c.fillRect(hx - 200, 560, 400, 380); friesIcon(c, hx, 900, .9); } c.restore();
  if (o.ticket !== false) { c.strokeStyle = '#9AA0AA'; c.lineWidth = 6; c.beginPath(); c.moveTo(170, 530); c.lineTo(730, 530); c.stroke(); for (let k = 0; k < 4; k++) fillRR(c, 200 + k * 130, 530, 70, 90, 2, '#FFFFFF'); }
  const dop = o.door || 0; fillRR(c, 820, 520, 220, 480, 6, '#5A5E68'); c.save(); c.translate(822, 522); c.scale(1 - dop * .7, 1); fillRR(c, 0, 0, 216, 476, 4, '#A8ACB4'); circ(c, 108, 140, 46, '#2A2C34'); circ(c, 108, 140, 38, o.kitchenDark ? '#0A0B0E' : '#E8B060'); fillRR(c, 20, 260, 40, 12, 4, '#7A7E88'); c.restore(); if (dop > 0) { c.fillStyle = '#07080B'; c.fillRect(822 + 216 * (1 - dop * .7), 522, 216 * dop * .7, 476); }
  // lada
  fillRR(c, 0, 960, W, 50, 6, '#C9CDD2'); const cg = c.createLinearGradient(0, 1010, 0, 1400); cg.addColorStop(0, '#D7263D'); cg.addColorStop(1, '#A81C2A'); c.fillStyle = cg; c.fillRect(0, 1010, W, 390); for (let k = 0; k < 3; k++) fillRR(c, 0, 1080 + k * 90, W, 14, 0, '#F4C24A');
  fillRR(c, 130, 860, 170, 110, 10, '#2A2D36'); fillRR(c, 150, 870, 130, 60, 6, o.kitchenDark ? '#10141A' : '#3A8A6A'); fillRR(c, 380, 920, 160, 46, 8, '#8A3A2A'); fillRR(c, 600, 890, 70, 80, 8, '#C9CDD2'); for (let k = 0; k < 4; k++) fillRR(c, 610, 880 - k * 4, 50, 6, 2, '#FFFFFF');
  // lampy wiszące
  for (let k = 0; k < 4; k++) { const lx = 135 + k * 270; c.strokeStyle = '#2A2C34'; c.lineWidth = 4; c.beginPath(); c.moveTo(lx, 130); c.lineTo(lx, 480); c.stroke(); c.fillStyle = '#D7263D'; c.beginPath(); c.moveTo(lx - 40, 510); c.lineTo(lx + 40, 510); c.lineTo(lx + 20, 476); c.lineTo(lx - 20, 476); c.fill(); const lg = c.createRadialGradient(lx, 520, 4, lx, 620, 220); lg.addColorStop(0, `rgba(255,230,170,${.5 * fl})`); lg.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = lg; c.fillRect(lx - 220, 500, 440, 400); }
  // podłoga w szachownicę
  for (let r = 0; r < 9; r++) for (let q = 0; q < 12; q++) { c.fillStyle = (r + q) % 2 ? '#F2EEE6' : '#C8202E'; c.fillRect(q * 96, 1400 + r * 60, 96, 60); } c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 1400, W, 520);
  // kiosk
  fillRR(c, 30, 1000, 150, 520, 14, '#1E2026'); fillRR(c, 44, 1030, 122, 200, 8, '#0E1218'); siteScreen(c, 48, 1034, 114, 192, lt); fillRR(c, 60, 1260, 90, 14, 6, '#3A3D46');
  if (o.dark) night(c, o.dark, o.lights || [{ x: 540, y: 700, r: 500, a: .5 }]);
  if (fl < 1) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 0, W, H); } }
function fastfoodExt(c, lt, o = {}) { const sky = c.createLinearGradient(0, 0, 0, 1200); sky.addColorStop(0, '#04060E'); sky.addColorStop(1, '#1A2440'); c.fillStyle = sky; c.fillRect(0, 0, W, H); for (let k = 0; k < 40; k++) circ(c, hash(k) * W, hash(k + 5) * 500, 1.5 + hash(k + 9) * 2, 'rgba(255,255,255,.6)');
  fillRR(c, 40, 620, 1000, 760, 0, '#3A2A2A'); fillRR(c, 20, 580, 1040, 60, 6, '#C8202E'); const fl = (Math.sin(lt * 17) > .85) ? .3 : 1; fillRR(c, 220, 420, 640, 150, 20, '#16181F'); neon(c, 'FRYTKI 24H', 540, 500, 92, '#F4C24A', fl); friesIcon(c, 170, 540, 1.0);
  for (let k = 0; k < 3; k++) { const wx = 80 + k * 320; c.fillStyle = '#F4D8A0'; c.fillRect(wx, 700, 280, 380); const ig = c.createLinearGradient(0, 700, 0, 1080); ig.addColorStop(0, 'rgba(255,255,255,.2)'); ig.addColorStop(1, 'rgba(200,120,60,.25)'); c.fillStyle = ig; c.fillRect(wx, 700, 280, 380); c.fillStyle = '#C8202E'; for (let q = 0; q < 6; q++) c.fillRect(wx + q * 48, 1000, 24, 80); c.strokeStyle = '#2A2C34'; c.lineWidth = 10; c.strokeRect(wx, 700, 280, 380); }
  fillRR(c, 430, 1100, 220, 280, 4, '#2A2C34'); fillRR(c, 444, 1114, 92, 266, 2, '#F4D8A0'); fillRR(c, 544, 1114, 92, 266, 2, '#F4D8A0'); txt(c, 'OTWARTE', 540, 1160, 26, '#3AE06A', 900);
  c.fillStyle = '#D8E0EC'; c.fillRect(0, 1380, W, 540); c.fillStyle = '#2A2E38'; c.fillRect(0, 1560, W, 200); for (let k = 0; k < 6; k++) fillRR(c, 40 + k * 190, 1650, 100, 14, 4, '#E8E4D8');
  c.fillStyle = '#1E2330'; c.fillRect(980, 900, 14, 500); const lg = c.createRadialGradient(986, 910, 4, 986, 1300, 360); lg.addColorStop(0, 'rgba(255,210,140,.5)'); lg.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = lg; c.fillRect(620, 880, 460, 700);
  const gg = c.createRadialGradient(540, 500, 20, 540, 500, 600); gg.addColorStop(0, `rgba(255,200,80,${.25 * fl})`); gg.addColorStop(1, 'rgba(255,200,80,0)'); c.fillStyle = gg; c.fillRect(0, 0, W, 1200); snow(c, lt, 70, 1); }
function kioskBig(c, lt, o = {}) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); fastfood(c, lt, { dark: .5 }); c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(0, 0, W, H); fillRR(c, 150, 240, 780, 1300, 40, '#1E2026'); fillRR(c, 180, 280, 720, 1150, 20, '#F6F2EA');
  fillRR(c, 180, 280, 720, 120, 20, '#C8202E'); txt(c, 'FRYTKI 24H · ZAMÓW', 540, 342, 40, '#FFFFFF', 900);
  const sel = lt > 1.4; fillRR(c, 220, 440, 640, 360, 24, sel ? '#FFF1C8' : '#FFFFFF'); c.strokeStyle = sel ? '#F4C24A' : '#E0D8C8'; c.lineWidth = 8; rr(c, 220, 440, 640, 360, 24); c.stroke(); friesIcon(c, 540, 640, 2.2); txt(c, 'DUŻE FRYTKI', 540, 730, 44, '#2A2D36', 900); txt(c, '7,99 zł', 540, 776, 36, '#C8202E', 900);
  for (let k = 0; k < 2; k++) { fillRR(c, 220 + k * 330, 830, 310, 200, 20, '#FFFFFF'); txt(c, k ? 'NAPÓJ' : 'BURGER', 375 + k * 330, 930, 32, '#2A2D36', 900); }
  const pay = lt > 2.6; fillRR(c, 220, 1080, 640, 130, 65, pay ? '#3AA06A' : '#2A2D36'); txt(c, pay ? 'ZAMÓWIENIE #0013 ✓' : 'ZAPŁAĆ', 540, 1148, 42, '#FFFFFF', 900); siteScreen(c, 300, 1250, 480, 150, lt);
  const fx = sel ? (pay ? 860 : 540) : 700, fy = sel ? (pay ? 1300 : 640) : 1000; c.save(); c.translate(fx + 40, fy + 60); circ(c, 0, 0, 46, '#F1C9A5'); fillRR(c, -20, -120, 40, 130, 20, '#F1C9A5'); c.restore(); }
function kuchniaFF(c, lt, o = {}) { c.fillStyle = '#C8CDD4'; c.fillRect(0, 0, W, 1300); for (let r = 0; r < 13; r++) for (let q = 0; q < 12; q++) fillRR(c, q * 92 + 2, r * 100 + 2, 88, 96, 3, (r + q) % 2 ? '#D8DCE2' : '#CFD4DA');
  fillRR(c, 80, 120, 920, 220, 10, '#9AA0AA'); c.fillStyle = '#7A808A'; c.beginPath(); c.moveTo(80, 340); c.lineTo(1000, 340); c.lineTo(940, 420); c.lineTo(140, 420); c.fill();
  for (let k = 0; k < 3; k++) { const fx = 150 + k * 280; fillRR(c, fx, 760, 240, 560, 10, '#A8ACB4'); fillRR(c, fx + 10, 770, 220, 160, 8, '#6A6E78'); const on = o.on ? clamp((lt - (o.onAt || 0) - k * .25) / .3) : 0; const og = c.createLinearGradient(0, 780, 0, 920); og.addColorStop(0, on ? '#F4C04A' : '#8A7A40'); og.addColorStop(1, on ? '#C88A20' : '#5A4A20'); c.fillStyle = og; c.fillRect(fx + 20, 800, 200, 120); if (on) for (let b = 0; b < 8; b++) { const q = (lt * 2 + b / 8 + k * .3) % 1; circ(c, fx + 40 + hash(b + k * 9) * 160, 910 - q * 100, 6 + q * 6, `rgba(255,240,180,${.8 * (1 - q)})`); }
    fillRR(c, fx + 40, 720, 160, 100, 8, '#4A4E58'); c.strokeStyle = '#4A4E58'; c.lineWidth = 10; c.beginPath(); c.moveTo(fx + 120, 720); c.lineTo(fx + 120, 640); c.stroke(); circ(c, fx + 200, 980, 14, on ? '#FF3A2A' : '#3A1A1A'); if (on) { c.save(); c.shadowColor = '#FF3A2A'; c.shadowBlur = 20; circ(c, fx + 200, 980, 12, '#FF5A3A'); c.restore(); } txt(c, 'FRYTOWNICA ' + (k + 1), fx + 120, 1060, 20, '#2A2D36', 900); }
  for (let k = 0; k < 3; k++) { const sx = 60 + k * 130, sy = 1420; c.fillStyle = '#B89A6A'; c.beginPath(); c.moveTo(sx - 60, sy); c.quadraticCurveTo(sx, sy - 200, sx + 60, sy); c.fill(); txt(c, 'ZIEMNIAKI', sx, sy - 60, 16, '#5A3A1A', 900); }
  c.fillStyle = '#8A8E96'; c.fillRect(0, 1300, W, 620); for (let k = 0; k < 10; k++) c.fillRect(k * 120, 1300, 3, 620);
  if (o.dark) night(c, o.dark, o.lights || [{ x: 540, y: 900, r: 600, a: .7 }]); }
function potatoPlain(c, s = 1) { c.save(); c.scale(s, s); const bg = c.createRadialGradient(-60, -90, 30, 0, 0, 290); bg.addColorStop(0, '#F2D58A'); bg.addColorStop(.6, SKIN); bg.addColorStop(1, SKIN2); c.fillStyle = bg; c.beginPath(); c.ellipse(0, 0, 205, 250, 0, 0, 7); c.fill(); for (const [sx, sy, r] of [[-120, -150, 10], [130, -100, 8], [-150, 60, 12], [140, 120, 9], [60, -190, 7], [-60, 190, 9], [0, 0, 8], [-40, -60, 6]]) circ(c, sx, sy, r, SPOT); c.restore(); }
function disco(c, lt, a = .25) { const cols = ['255,90,170', '90,200,232', '244,208,74', '154,106,232']; for (let k = 0; k < 4; k++) { const x = 540 + Math.sin(lt * 2 + k * 1.7) * 420, y = 900 + Math.cos(lt * 1.6 + k) * 500; const g = c.createRadialGradient(x, y, 10, x, y, 420); g.addColorStop(0, `rgba(${cols[k]},${a})`); g.addColorStop(1, `rgba(${cols[k]},0)`); c.fillStyle = g; c.fillRect(0, 0, W, H); } }
// ===== v3: lepsza animacja — sala z boksami, kula disco, oczy w workach, ucieczka ulicą =====
function salaFF(c, lt, o = {}) { const wg = c.createLinearGradient(0, 0, 0, 1300); wg.addColorStop(0, '#F3E4C8'); wg.addColorStop(1, '#E2C9A0'); c.fillStyle = wg; c.fillRect(0, 0, W, 1400);
  for (let k = 0; k < 14; k++) { c.fillStyle = k % 2 ? 'rgba(200,32,46,.06)' : 'rgba(0,0,0,0)'; c.fillRect(k * 80, 110, 40, 1290); }
  fillRR(c, 0, 0, W, 110, 0, '#C8202E'); for (let k = 0; k < 12; k++) fillRR(c, k * 96, 100, 48, 12, 0, '#F4C24A');
  for (let k = 0; k < 2; k++) { const fl = o.flicker && k === 1 ? (Math.sin(lt * 31) > .3 ? 1 : .2) : 1; fillRR(c, 150 + k * 480, 128, 300, 22, 10, fl > .5 ? '#FFFBE8' : '#6A6A60'); const g = c.createRadialGradient(300 + k * 480, 150, 10, 300 + k * 480, 300, 420); g.addColorStop(0, `rgba(255,250,220,${.35 * fl})`); g.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = g; c.fillRect(k * 480 - 100, 120, 700, 600); }
  // okno na ulicę
  fillRR(c, 24, 220, 300, 600, 8, '#2A2C34'); c.save(); c.beginPath(); c.rect(36, 232, 276, 576); c.clip(); const sg = c.createLinearGradient(0, 232, 0, 808); sg.addColorStop(0, '#05070F'); sg.addColorStop(1, '#1A2234'); c.fillStyle = sg; c.fillRect(36, 232, 276, 576);
    fillRR(c, 50, 360, 170, 460, 0, '#2A2F3C'); for (let r = 0; r < 6; r++) for (let q = 0; q < 3; q++) { const on = hash(r * 7 + q) > .72; fillRR(c, 64 + q * 52, 380 + r * 64, 34, 40, 2, on ? '#F4D08A' : '#141824'); }
    c.fillStyle = '#1E2330'; c.fillRect(262, 430, 8, 380); circ(c, 266, 430, 12, '#FFE4A0'); const lg = c.createRadialGradient(266, 440, 4, 266, 620, 240); lg.addColorStop(0, 'rgba(255,220,150,.45)'); lg.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = lg; c.fillRect(36, 300, 276, 508);
    c.fillStyle = '#D8E0EC'; c.fillRect(36, 760, 276, 48); snowfallBox(c, lt, 36, 232, 276, 576, 22);
    c.save(); c.translate(174, 290); c.scale(-1, 1); c.globalAlpha = .25; neon(c, 'FRYTKI 24H', 0, 0, 40, '#F4C24A', 1); c.restore(); c.restore();
  c.strokeStyle = '#2A2C34'; c.lineWidth = 8; c.beginPath(); c.moveTo(174, 232); c.lineTo(174, 808); c.stroke();
  // plakat z maskotką-ziemniakiem
  fillRR(c, 770, 250, 280, 400, 6, '#FFF4D8'); c.strokeStyle = '#C8202E'; c.lineWidth = 8; rr(c, 770, 250, 280, 400, 6); c.stroke(); txt(c, 'NOWOŚĆ!', 910, 298, 34, '#C8202E', 900);
  c.save(); c.translate(910, 450); c.scale(.3, .3); papaHead(c, lt, { open: .5, look: o.posterLook ?? .3, noBlink: true, grin: o.posterGrin ? .8 : 0 }); c.restore(); txt(c, 'FRYTKI', 910, 568, 26, '#2A2D36', 900); txt(c, 'Z MAJONEZEM', 910, 600, 26, '#2A2D36', 900); txt(c, 'smacznego :)', 910, 632, 20, '#C8202E', 800);
  wallClock(c, 640, 210, 46, o.clock ? o.clock[0] : 0, o.clock ? o.clock[1] : 3);
  // boksy i stolik
  fillRR(c, 0, 830, W, 40, 0, '#B81C2A'); for (const bx of [-60, 620]) { fillRR(c, bx, 870, 520, 420, 30, '#C8202E'); for (let k = 0; k < 4; k++) fillRR(c, bx + 20 + k * 125, 890, 110, 380, 24, '#D7303D'); }
  fillRR(c, 140, 1180, 800, 40, 10, '#E8E2D4'); fillRR(c, 140, 1220, 800, 16, 6, '#B8B0A0'); fillRR(c, 520, 1236, 40, 300, 6, '#8A8E96');
  c.fillStyle = '#6A1218'; c.fillRect(0, 1290, W, 110); for (let r = 0; r < 9; r++) for (let q = 0; q < 12; q++) { c.fillStyle = (r + q) % 2 ? '#F2EEE6' : '#C8202E'; c.fillRect(q * 96, 1400 + r * 60, 96, 60); } c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(0, 1400, W, 520);
  if (o.dark) night(c, o.dark, o.lights || [{ x: 540, y: 800, r: 640, a: .6 }]); }
function discoBall(c, lt, x, y, r) { c.strokeStyle = '#888'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, y - r); c.stroke();
  c.save(); c.globalCompositeOperation = 'lighter'; const cols = ['255,90,170', '90,200,232', '244,208,74', '154,106,232']; for (let k = 0; k < 6; k++) { const a = lt * 1.3 + k * 1.05; const ex = x + Math.cos(a) * 900, ey = y + 900 + Math.sin(a * 1.3) * 400; c.fillStyle = `rgba(${cols[k % 4]},.11)`; c.beginPath(); c.moveTo(x, y); c.lineTo(ex - 90, ey); c.lineTo(ex + 90, ey); c.fill(); } c.restore();
  c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.clip(); c.fillStyle = '#7A8090'; c.fillRect(x - r, y - r, 2 * r, 2 * r); const st = r / 5, off = (lt * 40) % st; for (let i = -6; i < 6; i++) for (let j = -6; j < 6; j++) { const v = hash(i * 13 + j * 7 + Math.floor(lt * 8)); c.fillStyle = v > .8 ? '#FFFFFF' : v > .5 ? '#C8D0E0' : '#5A6070'; c.fillRect(x + i * st + off, y + j * st, st - 2, st - 2); } c.restore();
  for (let k = 0; k < 5; k++) { const q = hash(k + Math.floor(lt * 6)); if (q > .5) { c.save(); c.translate(x - r + hash(k * 3 + Math.floor(lt * 6)) * 2 * r, y - r + q * 2 * r); c.fillStyle = '#FFFFFF'; c.rotate(.78); c.fillRect(-2, -16, 4, 32); c.fillRect(-16, -2, 32, 4); c.restore(); } } }
function workiOczy(c, lt, t0) { for (let k = 0; k < 4; k++) { const sx = 150 + k * 260, sy = 1930; c.fillStyle = '#5A4A30'; c.beginPath(); c.moveTo(sx - 130, sy); c.quadraticCurveTo(sx - 150, sy - 300, sx - 80, sy - 330); c.lineTo(sx + 80, sy - 330); c.quadraticCurveTo(sx + 150, sy - 300, sx + 130, sy); c.fill(); txt(c, 'ZIEMNIAKI', sx, sy - 130, 26, '#2A2014', 900);
    for (let q = 0; q < 3; q++) { const px = sx - 70 + q * 70, py = sy - 340 - (q % 2) * 26; c.save(); c.translate(px, py); potatoPlain(c, .16); c.restore(); c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(px, py, 33, 40, 0, 0, 7); c.fill();
      const on = clamp((lt - t0 - (k * 3 + q) * .08) / .2); if (on > 0) { const bl = (lt + k + q * 1.7) % 2.6 < .1; for (const ex of [-11, 11]) { c.save(); c.shadowColor = '#FFF4C0'; c.shadowBlur = 14; ell(c, px + ex, py - 6, 9, bl ? 1 : 10 * on, '#FFFFFF'); c.restore(); if (!bl) circ(c, px + ex + Math.sin(lt * .7 + k) * 2, py - 3, 4 * on, '#0A0A0E'); } } } } }
function steamPuffs(c, lt, x, y, t0) { if (lt < t0) return; for (let i = 0; i < 6; i++) { const p = ((lt - t0) * .5 + i / 6) % 1; c.fillStyle = `rgba(240,240,240,${.28 * (1 - p)})`; c.beginPath(); c.arc(x + Math.sin(p * 6 + i) * 30, y - p * 380, 30 + p * 60, 0, 7); c.fill(); } }
let _gBlur = null; function blurFF(c, lt) { if (!_gBlur) { _gBlur = document.createElement('canvas'); _gBlur.width = 108; _gBlur.height = 192; } const b = _gBlur.getContext('2d'); b.setTransform(.1, 0, 0, .1, 0, 0); fastfood(b, lt, { dark: .7, flicker: lt > 2.2, lights: [{ x: 540, y: 600, r: 500, a: .4 }] }); c.save(); c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high'; c.drawImage(_gBlur, 0, 0, W, H); c.restore(); }
const runPath = (p) => ({ x: 560 - p * 560, y: 1400 + p * 560, s: .4 + p * .55 });
// ===================== LEGENDY GROZY · BACKROOMS (leg37) =====================
const KUBAB = { kind: 'kuba', home: false, cloth: '#3A5A8A' };
function mixc(a, b, t) { const p = (h) => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b); t = Math.max(0, Math.min(1, t)); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * t)).join(',')})`; }
function quad(c, pts, col) { c.fillStyle = col; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.closePath(); c.fill(); }
const LR = (a, b, t) => a + (b - a) * t;
// korytarz w perspektywie: style 'back' (Backrooms) albo 'school'; walk = ile segmentów przeszliśmy
function corr(c, lt, o = {}) {
  const st = o.style || 'back', N = 10, wk = o.walk || 0, f = wk % 1, fog = o.fog ?? .55, cx = 540 + (o.cx || 0), cy = o.cy || 900;
  const S = (k) => 1 / (1 + Math.max(k - f, -.6) * .5);
  const R = (s) => ({ x0: cx - 430 * s, x1: cx + 430 * s, y0: cy - 950 * s, y1: cy + 1030 * s });
  const Pl = st === 'back' ? { wall: '#CDB85C', wall2: '#BBA54C', ceil: '#DAD2A4', floor: '#8E7C40', fogc: '#16120A', lamp: '#FFFBE0' } : { wall: '#E6DEC6', wall2: '#3E7A5A', ceil: '#E4E4DC', floor: '#A8A296', fogc: '#0C0E12', lamp: '#F4FAFF' };
  const off = o.offFrom ?? 99;
  c.fillStyle = Pl.fogc; c.fillRect(0, 0, W, H);
  for (let k = N - 1; k >= -1; k--) { const a = R(S(k)), b = R(S(k + 1)), kk = k + Math.floor(wk); const d = Math.max(0, (k - f) / (N - 1)); const fo = Math.min(.97, Math.pow(d, .8) * fog + (kk >= off ? .5 : 0));
    const pt = (u, t, y) => [LR(LR(a.x0, a.x1, u), LR(b.x0, b.x1, u), t), y === 'c' ? LR(a.y0, b.y0, t) : LR(a.y1, b.y1, t)];
    // podłoga
    quad(c, [[a.x0, a.y1], [a.x1, a.y1], [b.x1, b.y1], [b.x0, b.y1]], mixc(Pl.floor, Pl.fogc, fo));
    if (st === 'back') { if (hash(kk * 5 + 1) > .55) { const p = pt(.3 + hash(kk) * .4, .5, 'f'); c.fillStyle = `rgba(60,48,16,${.45 * (1 - fo)})`; c.beginPath(); c.ellipse(p[0], p[1], 160 * S(k + .5), 40 * S(k + .5), 0, 0, 7); c.fill(); } }
    else { c.strokeStyle = `rgba(0,0,0,${.12 * (1 - fo)})`; c.lineWidth = 2; for (const u of [.25, .5, .75]) { const p1 = pt(u, 0, 'f'), p2 = pt(u, 1, 'f'); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.stroke(); } }
    // sufit
    quad(c, [[a.x0, a.y0], [a.x1, a.y0], [b.x1, b.y0], [b.x0, b.y0]], mixc(Pl.ceil, Pl.fogc, fo));
    c.strokeStyle = `rgba(80,70,40,${.35 * (1 - fo)})`; c.lineWidth = 2; for (const u of [.25, .5, .75]) { const p1 = pt(u, 0, 'c'), p2 = pt(u, 1, 'c'); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.stroke(); } { const p1 = pt(0, .5, 'c'), p2 = pt(1, .5, 'c'); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.stroke(); }
    if (st === 'back') { if (hash(kk * 13 + 2) > .6) { const p = pt(.2 + hash(kk * 3) * .2, .7, 'c'), sm = S(k + .7); c.fillStyle = `rgba(120,90,30,${.35 * (1 - fo)})`; c.beginPath(); c.ellipse(p[0], p[1], 90 * sm, 22 * sm, 0, 0, 7); c.fill(); }
      if (hash(kk * 17 + 5) > .72) quad(c, [pt(.75, .15, 'c'), pt(.95, .15, 'c'), pt(.95, .45, 'c'), pt(.75, .45, 'c')], mixc('#0A0804', Pl.fogc, fo * .5));
      if (hash(kk * 19 + 1) > .55) { const q = [pt(.08, .45, 'c'), pt(.2, .45, 'c'), pt(.2, .62, 'c'), pt(.08, .62, 'c')]; quad(c, q, mixc('#9A9480', Pl.fogc, fo)); c.strokeStyle = mixc('#5A5440', Pl.fogc, fo); c.lineWidth = Math.max(1, 2 * S(k)); for (let j = 1; j < 5; j++) { const a1 = pt(.08 + j * .024, .45, 'c'), a2 = pt(.08 + j * .024, .62, 'c'); c.beginPath(); c.moveTo(a1[0], a1[1]); c.lineTo(a2[0], a2[1]); c.stroke(); } } }
    // świetlówka
    const fl = o.flick && hash(kk * 7 + Math.floor(lt * 12)) > .78; const on = kk < off && !fl;
    quad(c, [pt(.38, .3, 'c'), pt(.62, .3, 'c'), pt(.62, .7, 'c'), pt(.38, .7, 'c')], on ? mixc(Pl.lamp, Pl.fogc, fo * .5) : mixc('#55554A', Pl.fogc, fo));
    if (on) { const p = pt(.5, .5, 'c'), sm = S(k + .5); const g = c.createRadialGradient(p[0], p[1] + 60 * sm, 10, p[0], p[1] + 200 * sm, 520 * sm); g.addColorStop(0, `rgba(255,250,210,${.32 * (1 - fo)})`); g.addColorStop(1, 'rgba(255,250,210,0)'); c.fillStyle = g; c.fillRect(p[0] - 600 * sm, p[1] - 100 * sm, 1200 * sm, 1300 * sm); const fp = pt(.5, .5, 'f'); const rg = c.createRadialGradient(fp[0], fp[1], 4, fp[0], fp[1], 380 * sm); rg.addColorStop(0, `rgba(255,250,220,${(st === 'school' ? .35 : .16) * (1 - fo)})`); rg.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = rg; c.save(); c.translate(fp[0], fp[1]); c.scale(1, .28); c.translate(-fp[0], -fp[1]); c.fillRect(fp[0] - 400 * sm, fp[1] - 400 * sm, 800 * sm, 800 * sm); c.restore(); }
    // ściany
    for (const side of [0, 1]) { const xa = side ? a.x1 : a.x0, xb = side ? b.x1 : b.x0; const wp = (t, h) => { const yc = LR(a.y0, b.y0, t), yf = LR(a.y1, b.y1, t); return [LR(xa, xb, t), LR(yf, yc, h)]; };
      const W1 = mixc(Pl.wall, Pl.fogc, fo + side * .06);
      if (st === 'school') { quad(c, [wp(0, 1), wp(1, 1), wp(1, .45), wp(0, .45)], W1); quad(c, [wp(0, .45), wp(1, .45), wp(1, 0), wp(0, 0)], mixc(Pl.wall2, Pl.fogc, fo + side * .06)); }
      else { quad(c, [wp(0, 1), wp(1, 1), wp(1, 0), wp(0, 0)], W1); c.strokeStyle = `rgba(120,98,30,${.4 * (1 - fo)})`; c.lineWidth = Math.max(1, 3 * S(k)); for (let j = 1; j < 8; j++) { const p1 = wp(j / 8, 1), p2 = wp(j / 8, 0); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.stroke(); } }
      const door = hash(kk * 3 + side * 11 + (o.seed || 0)) > (st === 'school' ? .72 : .6);
      if (door) { const q = [wp(.3, .62), wp(.7, .62), wp(.7, 0), wp(.3, 0)]; if (st === 'school') { quad(c, q, mixc('#7A4A2A', Pl.fogc, fo)); const pl = wp(.5, .5); fillRR(c, pl[0] - 20 * S(k), pl[1] - 12 * S(k), 40 * S(k), 24 * S(k), 3, mixc('#F4F0E0', Pl.fogc, fo)); } else quad(c, q, mixc('#0A0804', Pl.fogc, fo * .3)); }
      else if (st === 'school') for (let j = 0; j < 4; j++) quad(c, [wp(j / 4 + .03, .5), wp((j + 1) / 4 - .03, .5), wp((j + 1) / 4 - .03, 0), wp(j / 4 + .03, 0)], mixc(j % 2 ? '#3A5A9A' : '#33508C', Pl.fogc, fo));
      deco(c, lt, st, kk, side, door, wp, fo, Pl, S(k + .5));
      if (o.marks && kk === o.marks && side === 1) { const p = wp(.5, .55); c.save(); c.translate(p[0], p[1]); c.scale(S(k + .5) * 2.2, S(k + .5) * 2.2); c.strokeStyle = mixc('#B01818', Pl.fogc, fo); c.lineWidth = 10; c.beginPath(); c.moveTo(-90, 0); c.lineTo(80, 0); c.moveTo(40, -40); c.lineTo(80, 0); c.lineTo(40, 40); c.stroke(); txt(c, 'TĘDY', 0, -70, 44, mixc('#B01818', Pl.fogc, fo), 900); c.restore(); }
      if (o.exitAt != null && kk === o.exitAt) { const yb0 = b.y0, yb1 = b.y1; }
    }
    if (st === 'back') backJunk(c, lt, kk, pt, fo, Pl, S(k + .5));
  }
  if (o.exit) { const s = S(o.exit - f), r = R(s); const dw = 300 * s, dh = 700 * s, dx = cx - dw / 2, dy = r.y1 - dh; fillRR(c, dx - 20 * s, dy - 20 * s, dw + 40 * s, dh + 20 * s, 4, '#3A3A3A'); const op = o.exitOpen || 0; fillRR(c, dx, dy, dw, dh, 2, op > 0 ? '#FFFFFF' : '#8A6A4A'); if (op > 0) { const g = c.createRadialGradient(cx, dy + dh / 2, 10, cx, dy + dh / 2, 700 * s + op * 900); g.addColorStop(0, `rgba(255,255,255,${.8 * op})`); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); } c.save(); c.shadowColor = '#3AF07A'; c.shadowBlur = 24; fillRR(c, cx - 110 * s, dy - 110 * s, 220 * s, 70 * s, 8, '#0E7A3A'); txt(c, 'WYJŚCIE', cx, dy - 74 * s, 40 * s, '#FFFFFF', 900); c.restore(); }
  if (st === 'back') motes(c, lt, cx, 1000, 700, 34, '255,240,180', .35);
  if (o.dim) { c.fillStyle = `rgba(0,0,0,${o.dim})`; c.fillRect(0, 0, W, H); }
  if (o.flick && Math.sin(lt * 31) * Math.sin(lt * 7.3) > .55) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(0, 0, W, H); }
}
// dekoracje korytarza: tapeta we wzór, listwy, gniazdka, zacieki, krzesło (Backrooms); okna, gazetki, gaśnica, kaloryfer, zegar (szkoła)
function deco(c, lt, st, kk, side, door, wp, fo, Pl, sm) {
  const q = (t0, t1, h0, h1, col) => quad(c, [wp(t0, h1), wp(t1, h1), wp(t1, h0), wp(t0, h0)], mixc(col, Pl.fogc, fo));
  if (st === 'back') {
    q(0, 1, 0, .035, '#6E5E26');
    c.strokeStyle = `rgba(140,112,36,${.6 * (1 - fo)})`; c.lineWidth = Math.max(1.5, 5 * sm); for (let j = 0; j < 8; j++) for (let r = 0; r < 6; r++) { const t = j / 8 + .0625, h = .1 + r * .15; const a = wp(t, h), b = wp(t + .03, h + .07), d2 = wp(t, h + .14), e = wp(t - .03, h + .07); c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(d2[0], d2[1]); c.lineTo(e[0], e[1]); c.closePath(); c.stroke(); }
    if (!door && hash(kk * 7 + side * 3) > .5) { const t = .2 + hash(kk + side) * .5; q(t, t + .06, .08, .12, '#E8E0C0'); }
    if (hash(kk * 11 + side * 5 + 3) > .45) { const t = hash(kk * 2 + side) * .7 + .1, a = wp(t, .98), b = wp(t + .18, .55); const g = c.createLinearGradient(0, a[1], 0, b[1]); g.addColorStop(0, `rgba(110,80,20,${.5 * (1 - fo)})`); g.addColorStop(1, 'rgba(110,80,20,0)'); c.fillStyle = g; c.beginPath(); const p1 = wp(t, 1), p2 = wp(t + .18, 1), p3 = wp(t + .14, .5), p4 = wp(t + .04, .62); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.lineTo(p3[0], p3[1]); c.lineTo(p4[0], p4[1]); c.fill(); }
    if (!door && kk % 5 === 3 && side === 0) { const p = wp(.55, 0); c.save(); c.translate(p[0] + 220 * sm, p[1] - 10 * sm); c.scale(sm * 1.8, sm * 1.8); c.globalAlpha = 1 - fo; fillRR(c, -60, -170, 120, 120, 14, '#2A2A30'); fillRR(c, -70, -60, 140, 26, 8, '#3A3A42'); c.fillStyle = '#1A1A1E'; c.fillRect(-6, -34, 12, 50); for (const a of [-1, -.35, .35, 1]) { c.fillRect(-4 + a * 50, 16, 8, 8); circ(c, a * 55, 24, 9, '#111'); } c.restore(); }
    if (side === 1 && kk % 4 === 2) { const p = wp(.4, 0); c.fillStyle = `rgba(200,200,170,${.22 * (1 - fo)})`; c.beginPath(); c.ellipse(p[0] - 260 * sm, p[1] + 30 * sm, 170 * sm, 26 * sm, 0, 0, 7); c.fill(); }
  } else {
    q(0, 1, .44, .46, '#2A5A40'); q(0, 1, 0, .03, '#3A3A3A');
    if (!door) {
      if (side === 0 && kk % 3 === 1) { q(.12, .88, .52, .92, '#2A3240'); const a = wp(.12, .92), b = wp(.88, .52); c.save(); c.beginPath(); const z = [wp(.14, .9), wp(.86, .9), wp(.86, .54), wp(.14, .54)]; c.moveTo(...z[0]); z.slice(1).forEach(p => c.lineTo(...p)); c.closePath(); c.clip(); const g = c.createLinearGradient(0, a[1], 0, b[1]); g.addColorStop(0, '#0E1630'); g.addColorStop(1, '#3A3456'); c.fillStyle = g; c.fill(); for (let n = 0; n < 6; n++) { const p = wp(.2 + hash(n + kk) * .6, .6 + hash(n * 3 + kk) * .25); circ(c, p[0], p[1], 3 * sm, `rgba(255,220,140,${.8 * (1 - fo)})`); } c.restore(); q(.49, .51, .52, .92, '#D8D8D0'); q(.12, .88, .5, .52, '#D8D8D0'); q(.2, .8, .3, .4, '#C8CCD4'); c.strokeStyle = mixc('#8A8E96', Pl.fogc, fo); c.lineWidth = Math.max(1, 2 * sm); for (let j = 1; j < 10; j++) { const p1 = wp(.2 + j * .06, .3), p2 = wp(.2 + j * .06, .4); c.beginPath(); c.moveTo(...p1); c.lineTo(...p2); c.stroke(); } }
      else if (side === 1 && kk % 3 === 0) { q(.15, .85, .55, .85, '#B8865A'); const cols = ['#F4D04A', '#E8508A', '#5AC8E8', '#FFFFFF', '#9AE85A']; for (let n = 0; n < 5; n++) { const t = .2 + n * .12; q(t, t + .09, .6 + (n % 2) * .08, .74 + (n % 2) * .06, cols[n]); } }
      if (side === 1 && kk % 3 === 2) { q(.45, .52, .1, .3, '#C81E1E'); q(.465, .505, .3, .34, '#2A2A2A'); }
      if (side === 0 && kk % 3 === 2) { const p = wp(.5, .8), r = 60 * sm; c.globalAlpha = 1 - fo; wallClock(c, p[0], p[1], r, 17, 40); c.globalAlpha = 1; }
    }
  }
}
function vhs(c, lt, o = {}) { c.save(); c.fillStyle = 'rgba(0,0,0,.08)'; for (let y = 0; y < H; y += 6) c.fillRect(0, y, W, 2); for (let k = 0; k < 3; k++) { const y = (hash(k + Math.floor(lt * 15)) * H) | 0; c.fillStyle = `rgba(255,255,255,${.05 + hash(k * 9 + Math.floor(lt * 15)) * .08})`; c.fillRect(0, y, W, 2 + hash(k) * 6); } const by = (lt * 240) % (H + 200) - 100; const g = c.createLinearGradient(0, by - 60, 0, by + 60); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.05)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, by - 60, W, 120);
  if (o.rec !== false) { if ((lt * 2) % 2 < 1.3) circ(c, 96, 196, 14, '#FF2A2A'); txt(c, 'REC', 160, 206, 34, '#FFFFFF', 800); txt(c, o.ts || 'WT 16.12  17:43:0' + (Math.floor(lt) % 10), 930, 206, 28, '#FFFFFF', 700, 'right'); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 4; for (const [x, y, sx, sy] of [[60, 150, 1, 1], [1020, 150, -1, 1], [60, 1520, 1, -1], [1020, 1520, -1, -1]]) { c.beginPath(); c.moveTo(x, y + sy * 60); c.lineTo(x, y); c.lineTo(x + sx * 60, y); c.stroke(); } }
  c.restore(); }
function smiler(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const g = c.createRadialGradient(0, 0, 30, 0, 0, 460); g.addColorStop(0, 'rgba(0,0,0,.97)'); g.addColorStop(.6, 'rgba(0,0,0,.8)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(-460, -460, 920, 920);
  const br = .85 + .15 * Math.sin(lt * 7); c.shadowColor = '#FFFFFF'; c.shadowBlur = 34; c.fillStyle = `rgba(255,255,248,${br})`;
  for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 115, -100, 74, o.wide ? 46 : 22, sx * .18, 0, 7); c.fill(); }
  const mw = 270; c.beginPath(); c.moveTo(-mw, 30); c.quadraticCurveTo(0, 290, mw, 30); c.quadraticCurveTo(0, 140, -mw, 30); c.fill();
  c.shadowBlur = 0; c.strokeStyle = 'rgba(0,0,0,.9)'; c.lineWidth = 7; for (let k = -9; k <= 9; k++) { const u = k / 10, tx = u * mw; const top = 30 + (1 - u * u) * 55, bot = 30 + (1 - u * u) * 130; c.beginPath(); c.moveTo(tx, top + 4); c.lineTo(tx, bot - 4); c.stroke(); }
  c.beginPath(); c.moveTo(-mw + 30, 34 + 40); c.quadraticCurveTo(0, 30 + 120, mw - 30, 34 + 40); c.stroke();
  if (o.pupil) for (const sx of [-1, 1]) circ(c, sx * 115, -98, 10, '#000');
  c.restore(); }
function glitch(c, lt, amt) { if (amt <= 0) return; for (let k = 0; k < 14; k++) { const y = Math.floor(hash(k + Math.floor(lt * 20)) * H), h = 20 + hash(k * 3 + Math.floor(lt * 20)) * 90, dx = (hash(k * 7 + Math.floor(lt * 20)) - .5) * 160 * amt; c.drawImage(c.canvas, 0, y, W, h, dx, y, W, h); } c.fillStyle = `rgba(255,230,120,${.12 * amt})`; c.fillRect(0, 0, W, H); }
function kartaBR(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#E8C840'; c.shadowBlur = 30; txt(c, 'BACKROOMS', 540, 310, 116, '#FFFFFF', 900); c.restore(); txt(c, 'miejsce za ścianą', 540, 400, 34, '#F4C24A', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); c.translate(160, 460); c.scale(760 / 1080, 760 / 1080); c.translate(0, -300); corr(c, lt, { walk: lt * .25, fog: .8, flick: lt > 2.4 }); if (lt > 1.4) { c.save(); c.globalAlpha = clamp((lt - 1.4) / .8); stalker(c, 540, 1420, .6 + (lt - 1.4) * .03, lt, { wide: lt > 3 }); c.restore(); } c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: gdy gasną świetlówki', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'WPADAJĄ TAM: ci, którzy są sami', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
function kartkaClose(c, lt) { c.fillStyle = '#CDB85C'; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(120,98,30,.45)'; c.lineWidth = 8; for (let x = 0; x < W; x += 70) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(90,70,20,.12)'; c.beginPath(); c.ellipse(hash(k) * W, hash(k + 3) * H, 120, 60, hash(k + 6), 0, 7); c.fill(); }
  c.save(); c.translate(540, 900); c.rotate(-.05); c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 30; fillRR(c, -330, -420, 660, 820, 6, '#F4F0E2'); c.shadowBlur = 0; c.strokeStyle = 'rgba(80,120,200,.35)'; c.lineWidth = 3; for (let k = 0; k < 13; k++) { c.beginPath(); c.moveTo(-310, -330 + k * 60); c.lineTo(310, -330 + k * 60); c.stroke(); } fillRR(c, -80, -450, 160, 60, 4, 'rgba(230,220,180,.8)');
  const lines = ['NIE BIEGNIJ.', 'ONO SŁYSZY', 'KROKI.', '', 'WYJŚCIE JEST', 'TAM, GDZIE', 'NAJCISZEJ.']; lines.forEach((l, i) => { if (lt > .3 + i * .25) txt(c, l, 0, -300 + i * 70, 54, '#1A1A3A', 800); }); if (lt > 2.4) txt(c, '— K.', 160, 260, 60, '#B01818', 900); c.restore(); }
// Istota z Backrooms: wysoka, chuda, czarna sylwetka, długie ręce do kolan, świecący uśmiech (własny projekt)
function limb(c, pts, w0, w1, col) { c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round'; for (let i = 0; i < pts.length - 1; i++) { c.lineWidth = LR(w0, w1, i / Math.max(1, pts.length - 2)); c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); } }
function stalker(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s);
  const run = o.run || 0, ph = lt * (run ? 9 : 1.2), tw = hash(Math.floor(lt * 5) + 3) > .82 ? (hash(Math.floor(lt * 5)) - .5) * .7 : 0;
  const sway = Math.sin(lt * 1.3) * 10, hunch = o.hunch ?? 40, tilt = (o.tilt ?? .25) + tw + Math.sin(lt * .9) * .06;
  const hip = [sway * .3, -560], sh = [sway + hunch * .3, -920], nk = [sway + hunch, -990], hd = [sway + hunch * 1.4, -1080];
  const lg = (sx, k) => { const sw = run ? Math.sin(ph + k * Math.PI) * 120 : 0; return [[hip[0] + sx * 30, hip[1]], [sx * 55 + sw * .6, -280 - Math.abs(sw) * .3], [sx * 40 + sw, run ? -Math.max(0, Math.sin(ph + k * Math.PI)) * 60 : 0]]; };
  const ar = (sx, k) => { const sw = run ? Math.sin(ph + k * Math.PI + Math.PI) * 140 : Math.sin(lt * 1.1 + sx) * 14; const hand = [sh[0] + sx * 150 + sw * .4, -330 + Math.abs(sw) * .4 + (o.reach && sx > 0 ? -260 : 0)]; return [[sh[0] + sx * 70, sh[1] + 20], [sh[0] + sx * 140 + sw * .2, -640 + (o.reach && sx > 0 ? -140 : 0)], hand]; };
  const fingers = (h, sx) => { const out = []; for (let f = 0; f < 5; f++) { const a = Math.PI / 2 + sx * (-.5 + f * .22) + Math.sin(lt * 3 + f) * .08; out.push([h, [h[0] + Math.cos(a) * 95, h[1] + Math.sin(a) * 95], [h[0] + Math.cos(a + sx * .3) * 150, h[1] + Math.sin(a + sx * .3) * 150]]); } return out; };
  const body = (col, add) => {
    for (const [sx, k] of [[-1, 0], [1, 1]]) limb(c, lg(sx, k), 44 + add, 26 + add, col);
    c.fillStyle = col; c.beginPath(); c.moveTo(hip[0] - 48 - add, hip[1] + 10); c.quadraticCurveTo(sh[0] - 110 - add, -760, sh[0] - 82 - add, sh[1]); c.quadraticCurveTo(sh[0], sh[1] - 40 - add, sh[0] + 82 + add, sh[1]); c.quadraticCurveTo(sh[0] + 100 + add, -760, hip[0] + 48 + add, hip[1] + 10); c.closePath(); c.fill();
    limb(c, [sh, nk, hd], 34 + add, 30 + add, col);
    for (const [sx, k] of [[-1, 0], [1, 1]]) { const a = ar(sx, k); limb(c, a, 30 + add, 18 + add, col); for (const fg of fingers(a[2], sx)) limb(c, fg, 11 + add, 6 + add, col); }
    c.save(); c.translate(...hd); c.rotate(tilt); c.fillStyle = col; c.beginPath(); c.ellipse(0, -30, 74 + add / 2, 118 + add / 2, 0, 0, 7); c.fill(); c.restore(); };
  const rim = o.rim || 'rgba(255,226,120,.42)';
  body(rim, 8); body('#07060A', 0);
  c.strokeStyle = 'rgba(255,230,140,.10)'; c.lineWidth = 4; for (let r = 0; r < 5; r++) { c.beginPath(); c.moveTo(sh[0] - 60, -880 + r * 34); c.quadraticCurveTo(sh[0], -870 + r * 34 + 14, sh[0] + 60, -880 + r * 34); c.stroke(); }
  c.save(); c.translate(...hd); c.rotate(tilt); c.translate(0, -30);
  const br = .85 + .15 * Math.sin(lt * 7); c.shadowColor = '#FFFFF0'; c.shadowBlur = 24; c.fillStyle = `rgba(255,255,248,${br})`;
  for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 30, -36, 17, o.wide ? 13 : 6, sx * .2, 0, 7); c.fill(); }
  const mw = 62; c.beginPath(); c.moveTo(-mw, 10); c.quadraticCurveTo(0, 82, mw, 10); c.quadraticCurveTo(0, 40, -mw, 10); c.fill(); c.shadowBlur = 0;
  c.strokeStyle = 'rgba(0,0,0,.9)'; c.lineWidth = 3; for (let k = -6; k <= 6; k++) { const u = k / 7, tx = u * mw; c.beginPath(); c.moveTo(tx, 10 + (1 - u * u) * 16); c.lineTo(tx, 10 + (1 - u * u) * 34); c.stroke(); }
  if (o.pupil) for (const sx of [-1, 1]) circ(c, sx * 30, -35, 4, '#000');
  c.restore();
  if (o.shadow !== false) { c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(0, 6, 180, 26, 0, 0, 7); c.fill(); }
  c.restore(); }
// zbliżenie głowy istoty: wydłużona czaszka + palce wchodzące w kadr
function stalkerHead(c, lt, s = 1, o = {}) { c.save(); c.translate(540, 980); c.scale(s, s); const tw = hash(Math.floor(lt * 5) + 3) > .8 ? (hash(Math.floor(lt * 5)) - .5) * .25 : 0; c.rotate(.12 + tw + Math.sin(lt) * .03);
  c.fillStyle = 'rgba(255,226,120,.18)'; c.beginPath(); c.ellipse(0, -60, 330, 520, 0, 0, 7); c.fill(); c.fillStyle = '#060509'; c.beginPath(); c.ellipse(0, -60, 318, 508, 0, 0, 7); c.fill(); c.fillRect(-120, 300, 240, 600);
  c.restore(); smiler(c, 540 + Math.sin(lt * .8) * 6, 900, s * .78, lt, o);
  if (o.hands) { const p = clamp(o.hands); for (const sx of [-1, 1]) { c.save(); c.translate(sx < 0 ? -40 : W + 40, 1500 - p * 120); c.scale(sx, 1); for (let f = 0; f < 4; f++) limb(c, [[0, f * 70], [180 * p + 60, f * 60 - 40], [260 * p + 120 + f * 10, f * 50 - 90]], 34, 16, '#060509'); c.restore(); } }
}
// dodatkowe śmieci Backrooms na podłodze i pod sufitem
function backJunk(c, lt, kk, pt, fo, Pl, sm) {
  if (hash(kk * 23 + 4) > .5) { const p = pt(.25 + hash(kk * 29) * .5, .4, 'f'); c.save(); c.translate(p[0], p[1]); c.scale(sm, sm * .45); c.rotate(hash(kk) * 3); c.fillStyle = mixc('#EDE6CC', Pl.fogc, fo); c.fillRect(-40, -30, 80, 60); c.strokeStyle = mixc('#9A9070', Pl.fogc, fo); c.lineWidth = 3; for (let l = 0; l < 4; l++) { c.beginPath(); c.moveTo(-30, -18 + l * 12); c.lineTo(30, -18 + l * 12); c.stroke(); } c.restore(); }
  if (hash(kk * 31 + 7) > .7) { const p = pt(.3 + hash(kk * 37) * .4, .5, 'c'); const len = 260 * sm, sw = Math.sin(lt * 1.6 + kk) * 18 * sm; c.strokeStyle = mixc('#1A1A1A', Pl.fogc, fo); c.lineWidth = Math.max(1.5, 5 * sm); c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[0] + sw, p[1] + len * .6, p[0] + sw * 1.6, p[1] + len); c.stroke(); circ(c, p[0] + sw * 1.6, p[1] + len, 7 * sm, mixc('#3A3A3A', Pl.fogc, fo)); }
  if (hash(kk * 41 + 9) > .8) { const p = pt(.45 + hash(kk) * .1, .6, 'c'), d = ((lt * 1.3 + hash(kk)) % 1); const fp = pt(.45 + hash(kk) * .1, .6, 'f'); circ(c, p[0], LR(p[1], fp[1], d), 5 * sm, `rgba(200,210,220,${.6 * (1 - fo)})`); }
  if (hash(kk * 43 + 2) > .78) { const p = pt(.6 + hash(kk * 2) * .2, .5, 'f'); c.fillStyle = `rgba(0,0,0,${.35 * (1 - fo)})`; for (let n = 0; n < 6; n++) { c.beginPath(); c.ellipse(p[0] + (n % 2 ? 22 : -22) * sm, p[1] - n * 70 * sm * .35, 12 * sm, 24 * sm * .4, 0, 0, 7); c.fill(); } }
}
const WOZNY = { kind: 'sasiad', hair: '#C4C4C0', cloth: '#56646E', stache: '#D0D0CC' };
function keyRing(c, lt, x, y) { c.save(); c.translate(x, y); c.rotate(Math.sin(lt * 2.2) * .18); c.strokeStyle = '#B8B8B0'; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 46, 0, 7); c.stroke(); const cols = ['#D4B050', '#C0C0C0', '#B08A40', '#A8A8B0', '#D4B050']; cols.forEach((col, i) => { c.save(); c.rotate(-.9 + i * .45); c.translate(0, 46); fillRR(c, -16, 0, 32, 34, 8, col); fillRR(c, -6, 30, 12, 90, 3, col); fillRR(c, 0, 90, 18, 8, 2, col); fillRR(c, 0, 106, 14, 8, 2, col); c.restore(); }); fillRR(c, -40, -120, 80, 70, 10, '#C8202E'); txt(c, 'SALA 12', 0, -78, 20, '#FFFFFF', 900); c.restore(); }
// ===================== EL SILBÓN — nowa sceneria: wenezuelskie równiny (llanos) nocą, ranczo, palmy moriche =====================
const KUBAS = { kind: 'kuba', home: false, cloth: '#C8502A' };
const ROSA = { kind: 'babcia', scarf: false, skin: '#C08A62', hair: '#B4B0AC', cloth: '#2E6A6A' };
function skyL(c, lt, o = {}) { const hy = o.hy ?? 1050, dusk = o.dusk; const g = c.createLinearGradient(0, 0, 0, hy); if (dusk) { g.addColorStop(0, '#1A1A3E'); g.addColorStop(.55, '#6A3A5A'); g.addColorStop(.85, '#D8683A'); g.addColorStop(1, '#F4B058'); } else { g.addColorStop(0, '#05071A'); g.addColorStop(.6, '#141A3E'); g.addColorStop(1, '#2E2A4E'); } c.fillStyle = g; c.fillRect(0, 0, W, hy + 2);
  const sa = dusk ? .35 : 1; for (let k = 0; k < 140; k++) { const x = hash(k * 3.1) * W, y = hash(k * 7.7) * hy * .85, tw = .5 + .5 * Math.sin(lt * (1 + hash(k) * 3) + k); circ(c, x, y, 1 + hash(k * 2) * 2.2, `rgba(255,255,240,${(.25 + .6 * tw) * sa * (1 - y / hy * .6)})`); }
  if (!dusk) { const mx = o.mx ?? 790, my = o.my ?? 330; const hg = c.createRadialGradient(mx, my, 40, mx, my, 420); hg.addColorStop(0, 'rgba(220,225,255,.35)'); hg.addColorStop(1, 'rgba(220,225,255,0)'); c.fillStyle = hg; c.fillRect(mx - 420, my - 420, 840, 840); circ(c, mx, my, 74, '#EEF0F8'); c.fillStyle = 'rgba(180,184,205,.5)'; for (const [dx, dy, r] of [[-22, -18, 16], [18, 10, 11], [-8, 26, 9], [28, -26, 7]]) circ(c, mx + dx, my + dy, r, 'rgba(180,184,205,.5)');
    c.fillStyle = 'rgba(10,12,30,.75)'; for (let k = 0; k < 3; k++) { const cx = ((lt * 12 + k * 420) % 1500) - 200, cy = my + (k - 1) * 60 + 20; c.beginPath(); c.ellipse(cx, cy, 260, 22, 0, 0, 7); c.fill(); } }
  else { const sx = 300, sy = hy - 20; const sg = c.createRadialGradient(sx, sy, 10, sx, sy, 600); sg.addColorStop(0, 'rgba(255,200,110,.85)'); sg.addColorStop(1, 'rgba(255,160,80,0)'); c.fillStyle = sg; c.fillRect(0, 0, W, hy); circ(c, sx, sy, 80, '#FFD890'); }
  if (o.lightning) { const L = o.lightning; if (L > 0) { c.fillStyle = `rgba(200,210,255,${.55 * L})`; c.fillRect(0, 0, W, hy); c.strokeStyle = `rgba(240,245,255,${L})`; c.lineWidth = 5; c.beginPath(); let x = 200 + hash(3) * 300, y = 0; c.moveTo(x, y); while (y < hy * .7) { x += (hash(y) - .5) * 90; y += 60; c.lineTo(x, y); } c.stroke(); } } }
function palm(c, x, y, h, s, col, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const sw = Math.sin(lt * .9 + x * .01) * 10; c.strokeStyle = col; c.lineCap = 'round'; c.lineWidth = 26; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(14 + sw * .3, -h * .5, sw, -h); c.stroke(); if (o.rings) { c.strokeStyle = 'rgba(255,255,255,.06)'; c.lineWidth = 3; for (let k = 1; k < 14; k++) { const yy = -h * k / 14; c.beginPath(); c.moveTo(-13, yy); c.lineTo(13, yy - 4); c.stroke(); } }
  c.translate(sw, -h); c.fillStyle = col; for (let k = 0; k < 6; k++) { const a = Math.PI * (.62 + k * .16) + Math.sin(lt * 1.1 + k) * .04, r = 150; c.save(); c.rotate(a + Math.PI); c.beginPath(); c.moveTo(0, 0); for (let j = 0; j <= 10; j++) { const b = -.42 + j * .084; const rr2 = r * (j % 2 ? .82 : 1); c.lineTo(Math.cos(b) * rr2, Math.sin(b) * rr2 + Math.abs(j - 5) * 6); } c.closePath(); c.fill(); c.restore(); }
  c.strokeStyle = col; c.lineWidth = 6; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(-40 + k * 20, 10); c.quadraticCurveTo(-50 + k * 22, 70, -46 + k * 24, 110 + hash(k) * 40); c.stroke(); } circ(c, 0, 0, 22, col); c.restore(); }
function grassBlades(c, lt, y0, n, hmin, hmax, col, tip, seed = 0, wind = 1) { c.lineCap = 'round'; for (let k = 0; k < n; k++) { const x = hash(k * 1.7 + seed) * (W + 120) - 60, h = hmin + hash(k * 2.3 + seed) * (hmax - hmin), y = y0 + hash(k * 5.1 + seed) * 60; const bend = (Math.sin(lt * 1.6 * wind + x * .01) * 30 + 18) * wind; c.strokeStyle = col; c.lineWidth = 3 + hash(k + seed) * 5; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + bend * .3, y - h * .6, x + bend, y - h); c.stroke(); if (tip) { c.strokeStyle = tip; c.lineWidth = 2; c.beginPath(); c.moveTo(x + bend * .55, y - h * .8); c.quadraticCurveTo(x + bend * .8, y - h * .92, x + bend, y - h); c.stroke(); } } }
function fireflies(c, lt, n = 26, y0 = 900, y1 = 1700, a = 1) { for (let k = 0; k < n; k++) { const x = (hash(k * 3) * W + Math.sin(lt * .5 + k) * 60 + lt * 8) % W, y = y0 + hash(k * 9) * (y1 - y0) + Math.sin(lt * .8 + k * 2) * 40; const b = Math.max(0, Math.sin(lt * (1.5 + hash(k) * 2) + k * 4)); if (b < .1) continue; const g = c.createRadialGradient(x, y, 1, x, y, 26); g.addColorStop(0, `rgba(220,255,120,${.9 * b * a})`); g.addColorStop(1, 'rgba(220,255,120,0)'); c.fillStyle = g; c.fillRect(x - 26, y - 26, 52, 52); } }
function cowSkull(c, x, y, s, col = '#E8E0CC') { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = col; c.lineWidth = 10; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 30, -20); c.quadraticCurveTo(sx * 90, -30, sx * 100, -80); c.stroke(); } c.fillStyle = col; c.beginPath(); c.moveTo(-40, -30); c.lineTo(40, -30); c.lineTo(22, 60); c.lineTo(-22, 60); c.closePath(); c.fill(); circ(c, -18, -6, 10, '#1A1A1A'); circ(c, 18, -6, 10, '#1A1A1A'); c.fillStyle = '#1A1A1A'; c.fillRect(-8, 36, 4, 12); c.fillRect(4, 36, 4, 12); c.restore(); }
function fenceL(c, lt, hy, o = {}) { const vx = o.vx ?? 300; for (let k = 0; k < 9; k++) { const t = Math.pow(k / 8, 1.6), x = LR(o.x0 ?? 1040, vx, t), y = LR(o.y0 ?? 1800, hy + 4, t), h = LR(260, 14, t), w = LR(22, 2, t); fillRR(c, x - w / 2, y - h, w, h, 2, mixc('#3A2E22', '#141826', t)); if (k === (o.skullAt ?? 1)) cowSkull(c, x, y - h - 10 * LR(1, .1, t), LR(.9, .1, t)); } c.strokeStyle = 'rgba(140,140,150,.45)'; c.lineWidth = 2; for (const f of [.55, .8]) { c.beginPath(); for (let k = 0; k < 9; k++) { const t = Math.pow(k / 8, 1.6), x = LR(o.x0 ?? 1040, vx, t), y = LR(o.y0 ?? 1800, hy + 4, t), h = LR(260, 14, t); k ? c.lineTo(x, y - h * f) : c.moveTo(x, y - h * f); } c.stroke(); } }
// cała równina: niebo, gaj palm na horyzoncie, mgła, płot z czaszką, trawa, świetliki, światło rancza
function llanos(c, lt, o = {}) { const hy = o.hy ?? 1050; skyL(c, lt, o); const dusk = o.dusk;
  const far = dusk ? '#3A2234' : '#0A0D1E', mid = dusk ? '#1E1422' : '#070914';
  for (let k = 0; k < 14; k++) palm(c, hash(k * 4.4) * W, hy + 4, 120 + hash(k) * 90, .5 + hash(k * 2) * .3, far, lt);
  const pg = c.createLinearGradient(0, hy, 0, H); pg.addColorStop(0, dusk ? '#4A3030' : '#161A2A'); pg.addColorStop(.4, dusk ? '#2A2418' : '#10140F'); pg.addColorStop(1, dusk ? '#18140C' : '#07090A'); c.fillStyle = pg; c.fillRect(0, hy, W, H - hy);
  const fg = c.createLinearGradient(0, hy - 90, 0, hy + 120); fg.addColorStop(0, 'rgba(170,180,220,0)'); fg.addColorStop(.5, `rgba(170,180,220,${dusk ? .08 : .16})`); fg.addColorStop(1, 'rgba(170,180,220,0)'); c.fillStyle = fg; c.fillRect(0, hy - 90, W, 210);
  if (o.ranch !== false) { const rx = o.rx ?? 160; fillRR(c, rx - 60, hy - 46, 120, 46, 2, mid); c.fillStyle = mid; c.beginPath(); c.moveTo(rx - 76, hy - 44); c.lineTo(rx, hy - 84); c.lineTo(rx + 76, hy - 44); c.fill(); const lg = c.createRadialGradient(rx + 20, hy - 24, 2, rx + 20, hy - 24, 70); lg.addColorStop(0, 'rgba(255,190,90,.9)'); lg.addColorStop(1, 'rgba(255,190,90,0)'); c.fillStyle = lg; c.fillRect(rx - 60, hy - 100, 160, 150); fillRR(c, rx + 12, hy - 34, 18, 16, 2, '#FFC870'); }
  if (o.road) { c.fillStyle = dusk ? '#6A4A34' : '#24221E'; c.beginPath(); c.moveTo(560, hy); c.lineTo(600, hy); c.lineTo(1000, H); c.lineTo(160, H); c.fill(); c.fillStyle = 'rgba(0,0,0,.25)'; for (let k = 0; k < 10; k++) { const t = k / 10, y = LR(hy, H, t * t); c.fillRect(LR(580, 560, t) - 4, y, 8, 10 + t * 30); } }
  for (let k = 0; k < (o.palms ?? 4); k++) { const px = [60, 980, 330, 820, 720][k], ph = [520, 600, 380, 440, 300][k]; palm(c, px, hy + 60 + k * 20, ph, 1, mid, lt, { rings: false }); }
  if (o.fence !== false) fenceL(c, lt, hy, o);
  if (o.extra) o.extra(c, lt);
  grassBlades(c, lt, hy + 40, 140, 30, 90, dusk ? '#2A2614' : '#0E140E', null, 1, .6);
  grassBlades(c, lt, H - 330, 110, 160, 380, dusk ? '#1A160A' : '#060A07', dusk ? '#8A6A3A' : 'rgba(120,150,170,.5)', 7, 1);
  if (!dusk) fireflies(c, lt, 26, hy - 60, H - 200, o.ff ?? 1); }
function lantern(c, lt, x, y, s = 1, on = 1) { c.save(); c.translate(x, y); c.rotate(Math.sin(lt * 1.4) * .05); c.scale(s, s); c.strokeStyle = '#2A2420'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -120); c.lineTo(0, -40); c.stroke(); fillRR(c, -34, -44, 68, 14, 4, '#3A3028'); const fl = on * (.85 + .15 * Math.sin(lt * 13) * Math.sin(lt * 5.3)); fillRR(c, -26, -30, 52, 70, 10, `rgba(255,${190 + 40 * fl | 0},110,${.5 + .5 * fl})`); c.strokeStyle = '#2A2420'; c.lineWidth = 4; rr(c, -26, -30, 52, 70, 10); c.stroke(); fillRR(c, -34, 38, 68, 16, 4, '#3A3028'); c.restore(); if (on > 0) { const g = c.createRadialGradient(x, y, 10, x, y, 520 * s); g.addColorStop(0, `rgba(255,190,100,${.45 * on})`); g.addColorStop(1, 'rgba(255,170,80,0)'); c.fillStyle = g; c.fillRect(x - 520 * s, y - 520 * s, 1040 * s, 1040 * s); for (let k = 0; k < 4; k++) { const a = lt * (2 + k * .4) + k * 1.6; circ(c, x + Math.cos(a) * (50 + k * 12) * s, y + Math.sin(a * 1.3) * 40 * s, 3, 'rgba(255,240,200,.8)'); } } }
function chiliString(c, lt, x, y, n = 9) { c.strokeStyle = '#6A5A3A'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(lt) * 4, y + n * 34); c.stroke(); for (let k = 0; k < n; k++) for (const sx of [-1, 1]) { c.save(); c.translate(x + sx * 6 + Math.sin(lt + k) * 3, y + 20 + k * 34); c.rotate(sx * .5); c.fillStyle = k % 3 === 1 ? '#C8341E' : '#E03A22'; c.beginPath(); c.ellipse(sx * 12, 10, 9, 22, 0, 0, 7); c.fill(); fillRR(c, sx * 12 - 3, -14, 6, 8, 2, '#3A6A2A'); c.restore(); } }
function hammock(c, lt, x0, y0, x1, y1, sag, o = {}) { const sw = Math.sin(lt * 1.2) * 14 * (o.swing ?? 1); const mx = (x0 + x1) / 2 + sw, my = Math.max(y0, y1) + sag; if (o.before) o.before({ mx, my }); const cols = ['#C8341E', '#F2C84A', '#2E6A9A', '#F2EEE0', '#3A8A4A']; for (let k = 0; k < 5; k++) { c.strokeStyle = cols[k]; c.lineWidth = 22; c.beginPath(); c.moveTo(x0, y0 + k * 6); c.quadraticCurveTo(mx, my + k * 20, x1, y1 + k * 6); c.stroke(); } c.strokeStyle = '#E8DCC0'; c.lineWidth = 3; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(x0 - 20, y0 - 40); c.lineTo(x0 + 10 + k * 6, y0 + k * 8); c.stroke(); c.beginPath(); c.moveTo(x1 + 20, y1 - 40); c.lineTo(x1 - 10 - k * 6, y1 + k * 8); c.stroke(); } return { mx, my }; }
function dogL(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s); const sc = o.scared ? 1 : 0, sl = o.sleep ? 1 : 0; const col = '#8A5A34', dk = '#5A3A20';
  c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(0, 8, 170, 22, 0, 0, 7); c.fill();
  c.strokeStyle = col; c.lineWidth = 16; c.lineCap = 'round'; const wag = sc ? 0 : Math.sin(lt * (sl ? 1 : 14)) * .4; c.beginPath(); c.moveTo(-120, -80 + sl * 50); c.quadraticCurveTo(-170, sc ? -20 : -130 + sl * 80, -190 + wag * 30, sc ? 10 : -150 + sl * 120); c.stroke();
  if (!sl) for (const lx of [-90, -60, 70, 100]) { c.lineWidth = 18; c.beginPath(); c.moveTo(lx, -60); c.lineTo(lx + (o.bark ? Math.sin(lt * 20 + lx) * 4 : 0), 0); c.stroke(); }
  c.fillStyle = col; c.beginPath(); c.ellipse(0, sl ? -40 : -90 + sc * 20, 140, sl ? 46 : 58, 0, 0, 7); c.fill(); c.fillStyle = '#C89A6A'; c.beginPath(); c.ellipse(20, sl ? -26 : -70 + sc * 20, 80, 26, 0, 0, 7); c.fill();
  const hx = 140, hy2 = sl ? -40 : sc ? -70 : -150 - (o.bark ? Math.abs(Math.sin(lt * 9)) * 14 : 0); c.save(); c.translate(hx, hy2); c.rotate(sl ? .2 : sc ? .5 : -.1); fillRR(c, -50, -50, 110, 92, 40, col); fillRR(c, 30, -6, 70, 44, 18, '#C89A6A'); circ(c, 96, 6, 11, '#1A1210'); c.fillStyle = dk; c.beginPath(); c.ellipse(-30, -30, 22, 50, sc ? 1.3 : .5, 0, 7); c.fill();
  if (sl) { c.strokeStyle = '#1A1210'; c.lineWidth = 4; c.beginPath(); c.arc(28, -12, 10, .2, 2.9); c.stroke(); } else { circ(c, 30, -16, 10, '#1A1210'); circ(c, 33, -19, 3, '#FFFFFF'); }
  if (o.bark) { c.fillStyle = '#2A0E0E'; c.beginPath(); c.moveTo(50, 30); c.lineTo(100, 28 + Math.abs(Math.sin(lt * 18)) * 30); c.lineTo(100, 34); c.fill(); }
  c.restore(); if (o.bark) { c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 6; for (let k = 0; k < 3; k++) { const r = 40 + ((lt * 3 + k / 3) % 1) * 120; c.globalAlpha = 1 - ((lt * 3 + k / 3) % 1); c.beginPath(); c.arc(hx + 100, hy2, r, -.6, .6); c.stroke(); } c.globalAlpha = 1; }
  if (sl) txt(c, 'z', 220, -110 - (lt * 20 % 40), 34, 'rgba(255,255,255,.6)', 800); c.restore(); }
// ganek rancza nocą: dachówki, słupy, latarnia, papryczki, hamak, gliniany dzban, kapelusz na gwoździu, widok na równinę
function porch(c, lt, o = {}) { llanos(c, lt, { hy: 1120, palms: 3, fence: false, ranch: false, ff: .8, lightning: o.lightning });
  c.fillStyle = '#2A2018'; c.fillRect(0, 1680, W, 240); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 4; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(0, 1700 + k * 30); c.lineTo(W, 1700 + k * 30); c.stroke(); }
  fillRR(c, 0, 0, 220, 1700, 0, '#C8B898'); c.fillStyle = 'rgba(0,0,0,.18)'; for (let k = 0; k < 16; k++) c.fillRect(hash(k) * 200, hash(k * 3) * 1600, 30 + hash(k * 5) * 50, 6); fillRR(c, 40, 760, 140, 340, 6, '#3A2618'); fillRR(c, 52, 772, 116, 316, 4, '#5A3A22'); c.strokeStyle = '#3A2618'; c.lineWidth = 6; for (let k = 1; k < 6; k++) { c.beginPath(); c.moveTo(52, 772 + k * 52); c.lineTo(168, 772 + k * 52); c.stroke(); }
  for (const px of [240, 1000]) { fillRR(c, px - 20, 380, 40, 1310, 4, '#4A3220'); c.fillStyle = 'rgba(255,255,255,.07)'; c.fillRect(px - 16, 380, 8, 1310); }
  c.fillStyle = '#3A2418'; c.fillRect(0, 340, W, 50); for (let r = 0; r < 3; r++) for (let k = -1; k < 16; k++) { const x = k * 76 + (r % 2) * 38, y = 250 + r * 34; c.fillStyle = r === 2 ? '#8A3A22' : '#7A3220'; c.beginPath(); c.arc(x, y, 40, Math.PI, 0); c.fill(); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 3; c.stroke(); } c.fillStyle = '#2A1A10'; c.fillRect(0, 0, W, 240);
  chiliString(c, lt, 900, 390, 8);
  c.save(); c.translate(130, 600); c.fillStyle = '#2A2420'; circ(c, 0, -60, 5, '#1A1A1A'); c.fillStyle = '#9A8A5A'; c.beginPath(); c.ellipse(0, 0, 90, 22, 0, 0, 7); c.fill(); fillRR(c, -44, -46, 88, 46, 20, '#8A7A4A'); fillRR(c, -44, -16, 88, 10, 2, '#3A2A1A'); c.restore();
  c.save(); c.translate(150, 1600); c.fillStyle = '#9A4A2A'; c.beginPath(); c.ellipse(0, 0, 70, 90, 0, 0, 7); c.fill(); fillRR(c, -40, -110, 80, 30, 10, '#8A3A22'); c.strokeStyle = '#C8A060'; c.lineWidth = 5; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(-64, -30 + k * 30); c.quadraticCurveTo(0, -20 + k * 30, 64, -30 + k * 30); c.stroke(); } c.restore();
  if (o.hammock !== false) { hammock(c, lt, 260, 880, 980, 860, 340, { swing: o.swing ?? 1, before: o.inHammock }); }
  if (o.dog) o.dog(c, lt);
  lantern(c, lt, 520, 520, 1.1, o.lamp ?? 1); if (o.dim) { c.fillStyle = `rgba(0,0,0,${o.dim})`; c.fillRect(0, 0, W, H); } }
// Silbón: bardzo wysoki, chudy, kapelusz llanero, podarta koszula, sznurek zamiast paska, worek z kośćmi na plecach, długie palce (własny projekt)
function silbon(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s); const run = o.run || 0, ph = lt * (run ? 6 : 1), sway = Math.sin(lt * 1.1) * 12, tw = hash(Math.floor(lt * 4) + 7) > .85 ? (hash(Math.floor(lt * 4)) - .5) * .5 : 0; const bend = o.bend || 0;
  const hip = [sway * .2, -760], sh = [sway + bend * 120, -1240 + bend * 140], hd = [sh[0] + 30 + bend * 160, sh[1] - 150 + bend * 60];
  const skin = '#BDB09A', shirt = '#A89C80', pants = '#5A4E3A', rim = o.rim || 'rgba(170,190,255,.45)';
  const legs = (k) => { const sw = run ? Math.sin(ph + k * Math.PI) * 170 : 0; const sx = k ? 1 : -1; return [[hip[0] + sx * 26, hip[1]], [sx * 44 + sw * .55, -380 - Math.abs(sw) * .2], [sx * 34 + sw, run ? -Math.max(0, Math.sin(ph + k * Math.PI)) * 80 : 0]]; };
  const arms = (k) => { const sx = k ? 1 : -1, sw = run ? Math.sin(ph + k * Math.PI + Math.PI) * 160 : Math.sin(lt * .9 + k) * 12; const reach = o.reach && k ? 1 : 0; const el = [sh[0] + sx * 150 + sw * .3, sh[1] + 330 - reach * 200], hn = reach ? [sh[0] + 520, sh[1] + 120] : [sh[0] + sx * 170 + sw * .5, sh[1] + 720]; return [[sh[0] + sx * 66, sh[1] + 30], el, hn]; };
  const fing = (h, sx, reach) => { const out = []; for (let f = 0; f < 5; f++) { const a = (reach ? 0 : Math.PI / 2) + sx * (-.45 + f * .22) + Math.sin(lt * 2.4 + f) * .1; out.push([h, [h[0] + Math.cos(a) * 80, h[1] + Math.sin(a) * 80], [h[0] + Math.cos(a + .35 * sx) * 140, h[1] + Math.sin(a + .35 * sx) * 140]]); } return out; };
  const sackDraw = () => { if (o.noSack) return; c.save(); c.translate(sh[0] - 80, sh[1] + 60); c.rotate(-.25 + Math.sin(lt * 1.1) * .05); c.fillStyle = '#6E5A3A'; c.beginPath(); c.moveTo(-40, -120); c.quadraticCurveTo(-200, 60, -120, 300); c.quadraticCurveTo(20, 360, 90, 220); c.quadraticCurveTo(110, 40, 30, -120); c.closePath(); c.fill(); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 5; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(-140 + k * 20, 0 + k * 40); c.lineTo(70 - k * 6, -20 + k * 46); c.stroke(); }
    c.strokeStyle = '#E8E0CC'; c.lineCap = 'round'; for (const [bx, by, a, l] of [[-20, -110, -.4, 110], [10, -116, .3, 90], [-40, -100, -.9, 80]]) { c.lineWidth = 14; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx + Math.sin(a) * l, by - Math.cos(a) * l); c.stroke(); circ(c, bx + Math.sin(a) * l, by - Math.cos(a) * l, 12, '#E8E0CC'); }
    c.save(); c.translate(-90, 120); c.rotate(-.3); fillRR(c, -40, -42, 80, 70, 30, '#E2D8C0'); circ(c, -16, -12, 11, '#1A1410'); circ(c, 16, -12, 11, '#1A1410'); c.fillStyle = '#1A1410'; for (let k = -2; k <= 2; k++) c.fillRect(k * 9 - 3, 16, 5, 12); c.restore();
    c.strokeStyle = '#3A2E1E'; c.lineWidth = 10; c.beginPath(); c.moveTo(-36, -116); c.quadraticCurveTo(60, -40, 80, 40); c.stroke(); c.restore(); };
  const body = (pass) => { const R = pass === 0; const C = (col) => (R ? rim : col);
    for (const k of [0, 1]) limb(c, legs(k), R ? 50 : 42, R ? 34 : 26, C(pants)); for (const k of [0, 1]) { const L = legs(k)[2]; c.fillStyle = C(skin); c.beginPath(); c.ellipse(L[0] + 20, L[1] - 6, R ? 50 : 44, R ? 20 : 15, 0, 0, 7); c.fill(); }
    c.fillStyle = C(shirt); c.beginPath(); const e = R ? 8 : 0; c.moveTo(hip[0] - 70 - e, hip[1] + 50); for (let j = 0; j <= 8; j++) c.lineTo(hip[0] - 70 + j * 17.5, hip[1] + 50 + (j % 2 ? 26 : 0) + e); c.lineTo(hip[0] + 70 + e, hip[1] + 50); c.quadraticCurveTo(sh[0] + 96 + e, (hip[1] + sh[1]) / 2, sh[0] + 76 + e, sh[1]); c.quadraticCurveTo(sh[0], sh[1] - 30 - e, sh[0] - 76 - e, sh[1]); c.quadraticCurveTo(sh[0] - 100 - e, (hip[1] + sh[1]) / 2, hip[0] - 70 - e, hip[1] + 50); c.fill();
    if (!R) { c.strokeStyle = '#7A6A50'; c.lineWidth = 8; c.beginPath(); c.moveTo(hip[0] - 66, hip[1] + 10); c.lineTo(hip[0] + 66, hip[1] + 6); c.stroke(); c.beginPath(); c.moveTo(hip[0] + 20, hip[1] + 8); c.lineTo(hip[0] + 30, hip[1] + 70); c.stroke(); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 4; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(sh[0] - 50 + k * 22, sh[1] + 40); c.lineTo(hip[0] - 40 + k * 22, hip[1]); c.stroke(); } c.fillStyle = 'rgba(40,30,20,.45)'; c.beginPath(); c.ellipse(sh[0] + 30, sh[1] + 200, 26, 40, .3, 0, 7); c.fill(); }
    limb(c, [sh, [hd[0] - 10, hd[1] + 60]], R ? 40 : 32, R ? 36 : 28, C(skin));
    for (const k of [0, 1]) { const a = arms(k); limb(c, a, R ? 34 : 26, R ? 22 : 16, C(k === 0 ? skin : skin)); limb(c, [a[0], [LR(a[0][0], a[1][0], .6), LR(a[0][1], a[1][1], .6)]], R ? 44 : 38, R ? 40 : 34, C(shirt)); for (const fg of fing(a[2], k ? 1 : -1, o.reach && k)) limb(c, fg, R ? 14 : 9, R ? 9 : 5, C(skin)); } };
  if (o.sackBack !== false) sackDraw();
  body(0); body(1);
  c.save(); c.translate(...hd); c.rotate(.08 + tw + bend * .3 + (o.tilt || 0)); const hf = (col, e) => { c.fillStyle = col; c.beginPath(); c.moveTo(-58 - e, -60); c.quadraticCurveTo(-64 - e, 60, -30, 120 + e); c.quadraticCurveTo(0, 150 + e, 30, 120 + e); c.quadraticCurveTo(64 + e, 60, 58 + e, -60); c.closePath(); c.fill(); }; hf(rim, 7); hf(skin, 0);
  c.fillStyle = 'rgba(30,24,18,.55)'; c.beginPath(); c.moveTo(-58, -60); c.lineTo(58, -60); c.lineTo(58, 30); c.quadraticCurveTo(0, 0, -58, 30); c.fill();
  for (const sx of [-1, 1]) { c.fillStyle = '#0A0806'; c.beginPath(); c.ellipse(sx * 26, -6, 20, 26, 0, 0, 7); c.fill(); const gl = .7 + .3 * Math.sin(lt * 5); c.shadowColor = o.eyeCol || '#FFE8A0'; c.shadowBlur = 16; circ(c, sx * 26, -4, o.wide ? 8 : 5, o.eyeCol || `rgba(255,236,170,${gl})`); c.shadowBlur = 0; }
  c.strokeStyle = 'rgba(60,46,30,.6)'; c.lineWidth = 4; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 46, 30); c.quadraticCurveTo(sx * 40, 70, sx * 22, 96); c.stroke(); } c.beginPath(); c.moveTo(-6, 20); c.lineTo(0, 46); c.lineTo(6, 20); c.stroke();
  if (o.whistle) { circ(c, 0, 96, 11, '#3A2418'); circ(c, 0, 96, 6, '#0A0604'); } else if (o.grin) { c.fillStyle = '#0A0604'; c.beginPath(); c.moveTo(-40, 86); c.quadraticCurveTo(0, 122, 40, 86); c.quadraticCurveTo(0, 104, -40, 86); c.fill(); c.strokeStyle = '#D8D0B0'; c.lineWidth = 3; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(k * 8, 90 + (1 - (k / 5) ** 2) * 4); c.lineTo(k * 8, 100 + (1 - (k / 5) ** 2) * 8); c.stroke(); } } else { c.strokeStyle = '#3A2418'; c.lineWidth = 5; c.beginPath(); c.moveTo(-26, 96); c.lineTo(26, 94); c.stroke(); }
  const hat = (col, e) => { c.fillStyle = col; c.beginPath(); c.ellipse(0, -64, 190 + e, 34 + e, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(-80 - e, -66); c.quadraticCurveTo(-84 - e, -150 - e, -30, -158 - e); c.quadraticCurveTo(0, -140, 30, -158 - e); c.quadraticCurveTo(84 + e, -150 - e, 80 + e, -66); c.closePath(); c.fill(); }; hat(rim, 6); hat('#7A6A42', 0); c.fillStyle = '#3A2E1A'; c.fillRect(-80, -92, 160, 18); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; for (let k = -8; k <= 8; k++) { c.beginPath(); c.moveTo(k * 22, -50); c.lineTo(k * 24, -76); c.stroke(); } c.strokeStyle = '#7A6A42'; c.lineWidth = 3; for (let k = 0; k < 6; k++) { const a = -2.6 + k * .4; c.beginPath(); c.moveTo(Math.cos(a) * 190, -64 + Math.sin(a) * 34); c.lineTo(Math.cos(a) * 214, -60 + Math.sin(a) * 40 + hash(k) * 10); c.stroke(); }
  c.restore();
  if (o.whistle) notesL(c, lt, hd[0] + 40, hd[1] + 60, { s: 1.8 });
  if (o.shadow !== false) { c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(0, 6, 220, 30, 0, 0, 7); c.fill(); }
  c.restore(); }
// nuty gwizdu: do–re–mi… (blisko = duże i jasne, daleko = małe i blade)
function notesL(c, lt, x, y, o = {}) { const s = o.s || 1, a = o.a ?? 1; c.save(); for (let k = 0; k < 7; k++) { const p = ((lt * .7 + k / 7) % 1); const nx = x + p * 160 * s * (o.dir || 1) + Math.sin(p * 9 + k) * 20 * s, ny = y - p * 260 * s - k * 0; c.globalAlpha = a * Math.sin(p * Math.PI); c.shadowColor = o.col || '#BFE0FF'; c.shadowBlur = 18; txt(c, k % 2 ? '♪' : '♫', nx, ny, (40 + k * 4) * s, o.col || '#E8F2FF', 900); } c.restore(); }
function silbonHead(c, lt, s = 1, o = {}) { c.save(); c.translate(540, 980); c.scale(s, s); c.translate(-540, -980); silbon(c, 540 - 30, 980 + 1300, 1, lt, Object.assign({ shadow: false, noSack: true }, o)); c.restore(); }
function kartaSil(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#8AB0FF'; c.shadowBlur = 30; txt(c, 'EL SILBÓN', 540, 310, 116, '#FFFFFF', 900); c.restore(); txt(c, 'gwizdacz z wenezuelskich równin', 540, 400, 34, '#F4C24A', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); c.translate(160, 460); c.scale(760 / 1080, 760 / 1080); c.translate(0, -420); llanos(c, lt, { hy: 1250, palms: 2, ranch: false, fence: false }); c.globalAlpha = clamp((lt - 1.0) / .8); silbon(c, 560, 1900, .82, lt, { wide: lt > 3, whistle: lt > 1.6 && lt < 3.2 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'POJAWIA SIĘ: gdy gwiżdżesz w nocy', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'NIE ZNOSI: psów i ostrej papryki', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
// pokój na ranczu: ściana z gliny, okiennice, moskitiera, świeca, święty obrazek, wiatrak pod sufitem, gekon
function pokojR(c, lt, o = {}) { c.fillStyle = '#5A4430'; c.fillRect(0, 0, W, H); const wg = c.createLinearGradient(0, 0, 0, 1500); wg.addColorStop(0, '#6A5038'); wg.addColorStop(1, '#4A3626'); c.fillStyle = wg; c.fillRect(0, 0, W, 1500); c.fillStyle = 'rgba(0,0,0,.12)'; for (let k = 0; k < 30; k++) c.fillRect(hash(k) * W, hash(k * 3) * 1450, 30 + hash(k * 5) * 90, 5); for (let k = 0; k < 6; k++) fillRR(c, k * 190 - 20, 0, 40, 90, 0, '#3A2618');
  const wx = o.wx ?? 620, wy = o.wy ?? 380, ww = 360, wh = 460; c.save(); c.beginPath(); c.rect(wx, wy, ww, wh); c.clip(); c.translate(wx, wy); c.scale(ww / 1080, wh / 1080); c.translate(0, -500); llanos(c, lt, { hy: 1150, palms: 2, ranch: false, fence: false, ff: .5, lightning: o.lightning }); if (o.inWindow) o.inWindow(c, lt); c.restore(); c.strokeStyle = '#3A2618'; c.lineWidth = 18; c.strokeRect(wx, wy, ww, wh); c.lineWidth = 8; c.beginPath(); c.moveTo(wx + ww / 2, wy); c.lineTo(wx + ww / 2, wy + wh); c.moveTo(wx, wy + wh / 2); c.lineTo(wx + ww, wy + wh / 2); c.stroke(); const op = o.shutter ?? 1; for (const sx of [-1, 1]) { const x0 = sx < 0 ? wx - 170 * op : wx + ww; fillRR(c, x0, wy - 10, 170 * op, wh + 20, 4, '#2E5A4A'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 4; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(x0 + 10, wy + 20 + k * 38); c.lineTo(x0 + 170 * op - 10, wy + 20 + k * 38); c.stroke(); } }
  fillRR(c, 150, 420, 160, 210, 6, '#C8A04A'); fillRR(c, 164, 434, 132, 182, 4, '#2A4A7A'); circ(c, 230, 500, 38, '#E8C890'); c.fillStyle = 'rgba(255,240,150,.6)'; c.beginPath(); c.arc(230, 500, 54, 0, 7); c.lineWidth = 6; c.strokeStyle = 'rgba(255,220,120,.7)'; c.stroke(); fillRR(c, 196, 540, 68, 70, 10, '#7A2A3A');
  fillRR(c, 380, 300, 14, 90, 2, '#3A2618'); fillRR(c, 360, 324, 54, 12, 2, '#3A2618');
  c.save(); c.translate(540, 80); fillRR(c, -10, 0, 20, 70, 2, '#2A2A2A'); circ(c, 0, 80, 26, '#3A3A3A'); const fa = lt * (o.fanSpeed ?? 6); for (let k = 0; k < 4; k++) { c.save(); c.translate(0, 80); c.scale(1, .3); c.rotate(fa + k * Math.PI / 2); fillRR(c, 20, -22, 230, 44, 20, '#5A4A3A'); c.restore(); } c.restore();
  if (o.gecko !== false) { c.save(); c.translate(860 + Math.sin(lt * .7) * 20, 1050 + Math.sin(lt * .3) * 30); c.rotate(.6); c.fillStyle = '#8AB060'; c.beginPath(); c.ellipse(0, 0, 34, 12, 0, 0, 7); c.fill(); circ(c, 34, 0, 11, '#8AB060'); c.strokeStyle = '#8AB060'; c.lineWidth = 6; c.beginPath(); c.moveTo(-30, 0); c.quadraticCurveTo(-70, 20, -90, 0); c.stroke(); for (const [lx, ly] of [[14, -12], [14, 12], [-14, -12], [-14, 12]]) { c.beginPath(); c.moveTo(lx, 0); c.lineTo(lx + 8, ly * 1.8); c.stroke(); } c.restore(); }
  c.fillStyle = '#3A2A1C'; c.fillRect(0, 1500, W, 420); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 4; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(0, 1540 + k * 66); c.lineTo(W, 1540 + k * 66); c.stroke(); }
  fillRR(c, 60, 1180, 230, 26, 4, '#5A3A22'); fillRR(c, 80, 1206, 18, 300, 2, '#4A2E1A'); fillRR(c, 252, 1206, 18, 300, 2, '#4A2E1A'); fillRR(c, 150, 1110, 30, 70, 4, '#F2EEE0'); const cf = .85 + .15 * Math.sin(lt * 11) * Math.sin(lt * 4.1); c.fillStyle = '#FFC860'; c.beginPath(); c.ellipse(165, 1096, 8, 18 * cf, 0, 0, 7); c.fill(); if (o.candle !== false) { const g = c.createRadialGradient(165, 1100, 6, 165, 1100, 600); g.addColorStop(0, `rgba(255,190,100,${.42 * cf})`); g.addColorStop(1, 'rgba(255,170,80,0)'); c.fillStyle = g; c.fillRect(0, 500, 800, 1200); }
  fillRR(c, 200, 1150, 50, 32, 6, '#B85A2A'); fillRR(c, 210, 1136, 30, 18, 4, '#A04A22');
  if (o.bed !== false) { fillRR(c, 330, 1380, 700, 60, 8, '#4A2E1A'); fillRR(c, 340, 1300, 680, 100, 20, '#E8E0D0'); fillRR(c, 360, 1260, 180, 70, 30, '#F4F0E8'); c.fillStyle = '#7A3A5A'; c.fillRect(520, 1300, 500, 90); for (let k = 0; k < 10; k++) { c.fillStyle = k % 2 ? '#C8A040' : '#2E6A6A'; c.fillRect(520 + k * 50, 1300, 22, 90); } }
  if (o.kuba) o.kuba(c, lt);
  if (o.net !== false) { c.fillStyle = 'rgba(240,240,250,.12)'; c.beginPath(); c.moveTo(680, 200); c.lineTo(300, 1420); c.lineTo(1060, 1420); c.closePath(); c.fill(); c.strokeStyle = 'rgba(240,240,250,.18)'; c.lineWidth = 2; for (let k = 0; k < 14; k++) { const t = k / 13; c.beginPath(); c.moveTo(680, 200); c.lineTo(LR(300, 1060, t) + Math.sin(lt + k) * 6, 1420); c.stroke(); } circ(c, 680, 200, 10, '#C8C8C8'); }
  if (o.dim) { c.fillStyle = `rgba(4,6,16,${o.dim})`; c.fillRect(0, 0, W, H); } }
function pickup(c, lt, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(lt * 14) * 3; c.translate(0, b); fillRR(c, -260, -150, 520, 110, 20, '#7A3A2A'); fillRR(c, -40, -250, 220, 120, 24, '#8A4A32'); fillRR(c, -20, -232, 90, 80, 10, '#9ACAE0'); fillRR(c, 84, -232, 80, 80, 10, '#9ACAE0'); fillRR(c, -260, -170, 230, 26, 6, '#5A2A1A'); fillRR(c, 230, -120, 40, 30, 6, '#FFE8A0'); for (const wx of [-160, 160]) { circ(c, wx, -36, 52, '#1A1A1A'); circ(c, wx, -36, 24, '#8A8A8A'); } c.restore(); for (let k = 0; k < 10; k++) { const p = (lt * .9 + k / 10) % 1; c.fillStyle = `rgba(200,150,100,${.4 * (1 - p)})`; c.beginPath(); c.arc(x - 300 * s - p * 300 * s, y - 40 * s - p * 80 * s, (30 + p * 90) * s, 0, 7); c.fill(); } }
// stary pickup z boku: lakier z gradientem, rdza, chrom, szyby z odbiciem, kierowca, felgi, światła, paka z workami
function pickup2(c, lt, x, y, s, o = {}) { c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(lt * 14) * 2.5;
  c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(0, 4, 340, 24, 0, 0, 7); c.fill();
  c.save(); c.translate(0, b);
  const paint = c.createLinearGradient(0, -260, 0, -40); paint.addColorStop(0, '#B4503A'); paint.addColorStop(.45, '#8E3624'); paint.addColorStop(1, '#5A1E14');
  if (o.rider) o.rider(c);
  // paka
  c.fillStyle = paint; c.beginPath(); c.moveTo(-320, -60); c.lineTo(-320, -170); c.lineTo(-40, -170); c.lineTo(-40, -60); c.closePath(); c.fill();
  fillRR(c, -326, -178, 292, 14, 4, '#C8C8C0'); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 3; for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(-320 + k * 70, -164); c.lineTo(-320 + k * 70, -70); c.stroke(); }
  // ładunek: worki i skrzynka
  fillRR(c, -300, -230, 90, 62, 22, '#B8A070'); fillRR(c, -220, -224, 84, 56, 22, '#A88E60'); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-280, -200); c.lineTo(-230, -196); c.stroke(); fillRR(c, -130, -236, 80, 66, 4, '#7A5A34'); c.strokeStyle = '#4A3420'; c.lineWidth = 4; c.strokeRect(-130, -236, 80, 66); c.beginPath(); c.moveTo(-130, -203); c.lineTo(-50, -203); c.stroke();
  // kabina
  c.fillStyle = paint; c.beginPath(); c.moveTo(-50, -60); c.lineTo(-50, -250); c.quadraticCurveTo(-46, -290, -10, -292); c.lineTo(110, -292); c.quadraticCurveTo(140, -290, 158, -250); c.lineTo(196, -176); c.lineTo(330, -164); c.quadraticCurveTo(352, -160, 354, -130); c.lineTo(354, -60); c.closePath(); c.fill();
  // szyby
  const gl = c.createLinearGradient(0, -280, 0, -180); gl.addColorStop(0, '#5A7088'); gl.addColorStop(1, '#22303E'); c.fillStyle = gl; c.beginPath(); c.moveTo(-32, -184); c.lineTo(-32, -246); c.quadraticCurveTo(-28, -274, -4, -274); c.lineTo(52, -274); c.lineTo(52, -184); c.closePath(); c.fill(); c.beginPath(); c.moveTo(66, -184); c.lineTo(66, -274); c.lineTo(106, -274); c.quadraticCurveTo(128, -272, 140, -246); c.lineTo(170, -184); c.closePath(); c.fill();
  c.fillStyle = '#1A1412'; c.beginPath(); c.ellipse(96, -222, 22, 26, 0, 0, 7); c.fill(); c.fillRect(74, -204, 46, 24); c.beginPath(); c.ellipse(96, -246, 34, 8, 0, 0, 7); c.fill(); fillRR(c, 80, -262, 32, 18, 6, '#1A1412');
  c.strokeStyle = 'rgba(255,255,255,.28)'; c.lineWidth = 8; c.beginPath(); c.moveTo(-10, -190); c.lineTo(30, -268); c.moveTo(90, -190); c.lineTo(126, -262); c.stroke();
  fillRR(c, 52, -280, 14, 220, 3, '#5A1E14');
  // linie karoserii, klamka, lusterko, rdza, błoto
  c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-40, -176); c.lineTo(190, -176); c.moveTo(178, -176); c.lineTo(178, -66); c.moveTo(-40, -110); c.lineTo(354, -104); c.stroke(); fillRR(c, 130, -162, 34, 10, 4, '#D0D0C8');
  fillRR(c, 160, -212, 30, 22, 5, '#2A2A2A'); c.fillStyle = '#2A2A2A'; c.fillRect(150, -196, 14, 6);
  c.fillStyle = 'rgba(120,70,30,.55)'; for (const [rx, ry, rw] of [[-300, -84, 40], [210, -86, 30], [-110, -90, 24], [300, -150, 18]]) { c.beginPath(); c.ellipse(rx, ry, rw, rw * .45, .2, 0, 7); c.fill(); }
  const mud = c.createLinearGradient(0, -110, 0, -56); mud.addColorStop(0, 'rgba(110,80,50,0)'); mud.addColorStop(1, 'rgba(110,80,50,.75)'); c.fillStyle = mud; c.fillRect(-322, -110, 676, 54);
  // nadkola
  for (const wx of [-200, 230]) { c.fillStyle = '#1A0C08'; c.beginPath(); c.arc(wx, -56, 72, Math.PI, 0); c.fill(); }
  // zderzaki i światła
  fillRR(c, 336, -86, 34, 30, 6, '#D8D8D0'); fillRR(c, -336, -84, 30, 26, 6, '#B8B8B0'); fillRR(c, 334, -150, 22, 32, 6, '#FFF2C0'); fillRR(c, -326, -160, 12, 30, 3, '#E0302A');
  c.strokeStyle = '#B0B0A8'; c.lineWidth = 3; c.beginPath(); c.moveTo(150, -292); c.lineTo(170, -380); c.stroke();
  c.restore();
  // koła (obracające się)
  for (const wx of [-200, 230]) { c.save(); c.translate(wx, -56 + b * .3); circ(c, 0, 0, 62, '#141414'); c.strokeStyle = '#2A2A2A'; c.lineWidth = 6; c.rotate(lt * 9); for (let k = 0; k < 14; k++) { c.rotate(Math.PI / 7); c.beginPath(); c.moveTo(52, 0); c.lineTo(62, 0); c.stroke(); } circ(c, 0, 0, 34, '#8A8A84'); circ(c, 0, 0, 28, '#B8B8B0'); for (let k = 0; k < 5; k++) { c.rotate(Math.PI * 2 / 5); circ(c, 18, 0, 4, '#5A5A54'); } circ(c, 0, 0, 9, '#6A6A64'); c.restore(); }
  c.restore();
  if (o.lights) { c.save(); c.globalCompositeOperation = 'lighter'; const lx = x + 350 * s, ly = y - 134 * s; const g = c.createRadialGradient(lx, ly, 4, lx, ly, 700 * s); g.addColorStop(0, 'rgba(255,240,190,.55)'); g.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(lx, ly); c.lineTo(lx + 720 * s, ly - 90 * s); c.lineTo(lx + 720 * s, ly + 200 * s); c.closePath(); c.fill(); circ(c, lx, ly, 14 * s, 'rgba(255,250,220,.9)'); c.restore(); }
  for (let k = 0; k < 12; k++) { const p = (lt * .9 + k / 12) % 1; c.fillStyle = `rgba(190,140,95,${.38 * (1 - p)})`; c.beginPath(); c.arc(x - 330 * s - p * 360 * s, y - 30 * s - p * 90 * s + Math.sin(k) * 10, (26 + p * 100) * s, 0, 7); c.fill(); } }
const WUJEK = { kind: 'sasiad', hair: '#2A1E16', cloth: '#3A6A8A', stache: '#2A1E16', skin: '#D8A27C' };
// ===================== LEGENDY GROZY · LA LLORONA (leg41) =====================
function beam(c, x, y, ang, len, a = 1, spread = .32) { c.save(); c.globalCompositeOperation = 'lighter'; c.translate(x, y); c.rotate(ang); const g = c.createLinearGradient(0, 0, len, 0); g.addColorStop(0, `rgba(255,245,200,${.55 * a})`); g.addColorStop(1, 'rgba(255,245,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(0, -14); c.lineTo(len, -len * spread); c.lineTo(len, len * spread); c.lineTo(0, 14); c.closePath(); c.fill(); c.restore(); }
const KUBAM = { kind: 'kuba', home: false, cloth: '#2A7A8A' };
function papelPicado(c, lt, y, o = {}) { const cols = ['#E83A5A', '#F4C24A', '#3AB0E0', '#8A4AD8', '#3AC87A', '#F47A2A']; const n = o.n || 9, x0 = o.x0 ?? -20, x1 = o.x1 ?? 1100; c.strokeStyle = '#2A2420'; c.lineWidth = 3; c.beginPath(); for (let k = 0; k <= 40; k++) { const t = k / 40, x = LR(x0, x1, t), yy = y + Math.sin(t * Math.PI) * 60; k ? c.lineTo(x, yy) : c.moveTo(x, yy); } c.stroke();
  for (let k = 0; k < n; k++) { const t = (k + .5) / n, x = LR(x0, x1, t), yy = y + Math.sin(t * Math.PI) * 60, sw = Math.sin(lt * 2 + k) * .12; c.save(); c.translate(x, yy); c.rotate(sw); c.globalAlpha = o.a ?? .9; c.fillStyle = cols[k % cols.length]; c.beginPath(); c.moveTo(-50, 0); c.lineTo(50, 0); c.lineTo(50, 110); for (let z = 0; z < 5; z++) c.lineTo(50 - z * 20 - 10, z % 2 ? 110 : 122); c.lineTo(-50, 110); c.closePath(); c.fill(); c.globalCompositeOperation = 'destination-out'; circ(c, 0, 50, 16, '#000'); for (const [dx, dy] of [[-28, 28], [28, 28], [-28, 78], [28, 78]]) circ(c, dx, dy, 7, '#000'); c.restore(); } }
function cactus(c, x, y, s, col = '#0E1A14') { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; fillRR(c, -30, -420, 60, 420, 30, col); fillRR(c, -120, -300, 46, 160, 23, col); fillRR(c, -120, -170, 110, 40, 20, col); fillRR(c, 74, -340, 46, 180, 23, col); fillRR(c, 10, -190, 110, 40, 20, col); c.restore(); }
function agave(c, x, y, s, col = '#2A4A3A') { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; for (let k = 0; k < 9; k++) { const a = -Math.PI / 2 + (k - 4) * .32; c.save(); c.rotate(a + Math.PI / 2); c.beginPath(); c.moveTo(-16, 0); c.quadraticCurveTo(-10, -120, 0, -200 + Math.abs(k - 4) * 20); c.quadraticCurveTo(10, -120, 16, 0); c.fill(); c.restore(); } c.restore(); }
function marigold(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); fillRR(c, -60, -10, 120, 90, 16, '#B0582A'); fillRR(c, -70, -20, 140, 22, 8, '#C8683A'); for (let k = 0; k < 7; k++) { const fx = (hash(k) - .5) * 110, fy = -30 - hash(k + 3) * 60; circ(c, fx, fy, 22, k % 2 ? '#F49A1A' : '#F4B82A'); circ(c, fx, fy, 10, '#D8701A'); } c.restore(); }
function reeds(c, lt, y0, n, hmin, hmax, col, seed = 0, xs = [0, W]) { c.lineCap = 'round'; for (let k = 0; k < n; k++) { const x = LR(xs[0], xs[1], hash(k * 1.7 + seed)), h = hmin + hash(k * 2.3 + seed) * (hmax - hmin), y = y0 + hash(k * 5.1 + seed) * 120, sw = Math.sin(lt * 1.1 + k * .7) * 14; c.strokeStyle = col; c.lineWidth = 6 + hash(k) * 6; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + sw * .5, y - h * .6, x + sw, y - h); c.stroke(); if (hash(k * 9 + seed) > .55) { c.fillStyle = '#2A1A10'; c.save(); c.translate(x + sw * .95, y - h * .92); c.rotate(sw * .01); fillRR(c, -9, -50, 18, 80, 9, '#3A2614'); c.restore(); } } }
function mist(c, lt, y0, y1, a = .3, n = 7) { for (let k = 0; k < n; k++) { const x = ((lt * (18 + k * 4) + hash(k) * 1400) % 1600) - 260, y = LR(y0, y1, hash(k + 5)); c.save(); c.translate(x, y); c.scale(1, .28); const g = c.createRadialGradient(0, 0, 10, 0, 0, 380); g.addColorStop(0, `rgba(210,220,235,${a})`); g.addColorStop(1, 'rgba(210,220,235,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 380, 0, 7); c.fill(); c.restore(); } }
function rzeka(c, lt, o = {}) { kanal(c, lt, Object.assign({ ff: 0 }, o)); }
function rzekaOld(c, lt, o = {}) { const hy = 980; skyL(c, lt, { hy, mx: o.mx ?? 760, my: 300 }); 
  c.fillStyle = '#060A10'; c.beginPath(); c.moveTo(0, hy + 40); for (let x = 0; x <= W; x += 30) c.lineTo(x, hy - 60 - Math.abs(Math.sin(x * .013)) * 90 - hash(x) * 50); c.lineTo(W, hy + 40); c.fill();
  for (let k = 0; k < 4; k++) { const x = 80 + k * 300 + hash(k) * 80; c.strokeStyle = '#060A10'; c.lineWidth = 3; for (let j = 0; j < 22; j++) { const dx = (j - 11) * 9; c.beginPath(); c.moveTo(x, hy - 260); c.quadraticCurveTo(x + dx * 3, hy - 200, x + dx * 4 + Math.sin(lt + j) * 6, hy - 10); c.stroke(); } c.fillStyle = '#060A10'; c.beginPath(); c.ellipse(x, hy - 250, 120, 60, 0, 0, 7); c.fill(); }
  const ry0 = hy + 10, ry1 = 1500; const g = c.createLinearGradient(0, ry0, 0, ry1); g.addColorStop(0, '#1A2440'); g.addColorStop(1, '#0A1020'); c.fillStyle = g; c.fillRect(0, ry0, W, ry1 - ry0);
  const mx = o.mx ?? 760; for (let k = 0; k < 40; k++) { const y = ry0 + 10 + Math.pow(k / 40, 1.3) * (ry1 - ry0 - 20), w = 30 + k * 4 + Math.sin(lt * 2 + k) * 20; c.fillStyle = `rgba(230,235,255,${.5 - k / 100})`; c.fillRect(mx - w / 2 + Math.sin(lt * 1.5 + k * .8) * 14, y, w, 3 + k * .08); }
  c.strokeStyle = 'rgba(150,170,210,.18)'; c.lineWidth = 2; for (let k = 0; k < 18; k++) { const y = ry0 + 20 + hash(k) * (ry1 - ry0 - 40), x = ((hash(k + 4) * W + lt * 30) % (W + 200)) - 100; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 80 + hash(k) * 120, y); c.stroke(); }
  if (o.who) o.who(c, lt);
  mist(c, lt, ry0 + 40, ry0 + 300, o.mistA ?? .28);
  const bg = c.createLinearGradient(0, ry1 - 40, 0, H); bg.addColorStop(0, '#1A140E'); bg.addColorStop(1, '#0A0806'); c.fillStyle = bg; c.beginPath(); c.moveTo(0, ry1 + 30); for (let x = 0; x <= W; x += 40) c.lineTo(x, ry1 - 10 + Math.sin(x * .02) * 20 + hash(x) * 14); c.lineTo(W, H); c.lineTo(0, H); c.fill(); c.fillStyle = 'rgba(150,170,210,.12)'; c.beginPath(); c.ellipse(540, ry1 + 20, 420, 14, 0, 0, 7); c.fill();
  reeds(c, lt, 1460, 60, 180, 420, '#0E1A12', 3, [0, 330]); reeds(c, lt, 1460, 60, 180, 420, '#0E1A12', 7, [760, W]);
  if (o.ff) fireflies(c, lt, 18, 1100, 1700, o.ff);
  if (o.kuba) o.kuba(c, lt);
  reeds(c, lt, 1800, 40, 260, 520, '#060C08', 11, [0, 260]); reeds(c, lt, 1800, 40, 260, 520, '#060C08', 13, [840, W]); }
function ripples(c, lt, x, y, s = 1, a = .5) { c.strokeStyle = `rgba(200,215,240,${a})`; c.lineWidth = 3; for (let k = 0; k < 4; k++) { const r = ((lt * 60 + k * 50) % 200) * s; c.globalAlpha = 1 - r / (200 * s); c.beginPath(); c.ellipse(x, y, r * 1.4, r * .3, 0, 0, 7); c.stroke(); } c.globalAlpha = 1; }
// La Llorona – własny wygląd: biała, mokra suknia z welonem, długie czarne włosy, puste oczy, czarne łzy
function lloFace(c, lt, o = {}) { const sk = c.createRadialGradient(-20, -50, 10, 0, 0, 130); sk.addColorStop(0, '#CCD4D0'); sk.addColorStop(1, '#76827E'); c.fillStyle = sk; c.beginPath(); c.moveTo(0, -112); c.bezierCurveTo(70, -112, 82, -40, 74, 20); c.bezierCurveTo(66, 80, 34, 112, 0, 114); c.bezierCurveTo(-34, 112, -66, 80, -74, 20); c.bezierCurveTo(-82, -40, -70, -112, 0, -112); c.fill();
  c.fillStyle = 'rgba(40,50,56,.35)'; c.beginPath(); c.ellipse(-46, 34, 16, 34, .25, 0, 7); c.ellipse(46, 34, 16, 34, -.25, 0, 7); c.fill();
  for (const sx of [-1, 1]) { const ex = sx * 30, ey = -16; const g = c.createRadialGradient(ex, ey, 4, ex, ey, 38); g.addColorStop(0, 'rgba(10,10,16,.95)'); g.addColorStop(.6, 'rgba(30,34,44,.7)'); g.addColorStop(1, 'rgba(60,70,80,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(ex, ey, 38, 30, 0, 0, 7); c.fill(); c.fillStyle = '#C8CEC8'; c.beginPath(); c.ellipse(ex, ey + 2, 15, 10, 0, 0, 7); c.fill(); circ(c, ex + sx * 2, ey + 2, 6, o.pupil ? '#F4F8F4' : '#9AA8A6'); circ(c, ex + sx * 2, ey + 2, 2, '#0A0A0A'); c.strokeStyle = 'rgba(20,20,26,.8)'; c.lineWidth = 3; c.beginPath(); c.ellipse(ex, ey + 2, 16, 11, 0, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); }
  c.strokeStyle = 'rgba(30,36,40,.55)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-4, -6); c.quadraticCurveTo(-10, 22, -12, 30); c.quadraticCurveTo(0, 38, 12, 30); c.stroke(); circ(c, -7, 31, 3, '#2A2A2E'); circ(c, 7, 31, 3, '#2A2A2E');
  c.strokeStyle = '#0A0B0E'; c.lineCap = 'round'; for (const sx of [-1, 1]) { c.lineWidth = 4; c.beginPath(); c.moveTo(sx * 28, -4); c.bezierCurveTo(sx * 32, 30, sx * 24, 64, sx * 30, 104); c.stroke(); const dy = (lt * 60 + (sx > 0 ? 40 : 0)) % 80; circ(c, sx * 30, 106 + dy, 4, '#0A0B0E'); }
  const w = o.wail ?? 0, mh = 10 + w * 74; const mg = c.createLinearGradient(0, 50, 0, 60 + mh); mg.addColorStop(0, '#2A0E10'); mg.addColorStop(1, '#050304'); c.fillStyle = mg; c.beginPath(); c.ellipse(0, 60 + w * 16, 16 + w * 12, mh / 2, 0, 0, 7); c.fill(); c.strokeStyle = '#5A4A56'; c.lineWidth = 4; c.beginPath(); c.ellipse(0, 60 + w * 16, 18 + w * 12, mh / 2 + 3, 0, 0, 7); c.stroke(); if (w > .3) { c.fillStyle = '#B8B0A0'; for (let k = 0; k < 4; k++) c.fillRect(-12 + k * 7, 60 + w * 16 - mh / 2 + 1, 5, 7); }
  c.strokeStyle = 'rgba(6,7,10,.9)'; c.lineWidth = 3; for (const [x0, x1, y1] of [[-56, -76, 60], [-40, -70, 100], [54, 76, 70]]) { c.beginPath(); c.moveTo(x0, -104); c.bezierCurveTo(x0 - 6, -50, x1 + Math.sin(lt * .8 + x0) * 3, 0, x1, y1); c.stroke(); } }
function lloHairBack(c, lt, len = 620) { const g = c.createLinearGradient(0, -130, 0, len); g.addColorStop(0, '#0A0B0E'); g.addColorStop(1, '#050608'); c.fillStyle = g; c.beginPath(); c.moveTo(-88, -30); c.bezierCurveTo(-96, -140, 96, -140, 88, -30); c.bezierCurveTo(110, 120, 120, 300, 126, len - 60); for (let k = 0; k <= 16; k++) { const x = 126 - k * 252 / 16; c.lineTo(x + Math.sin(lt * 1.3 + k) * 6, len - 40 + Math.sin(k * 2.3) * 26 + (k % 2 ? 22 : 0)); } c.bezierCurveTo(-120, 300, -110, 120, -88, -30); c.closePath(); c.fill(); c.strokeStyle = 'rgba(110,120,140,.22)'; c.lineWidth = 3; for (let k = 0; k < 12; k++) { const x = -90 + k * 16; c.beginPath(); c.moveTo(x * .6, -110); c.bezierCurveTo(x * .9, 80, x * 1.1 + Math.sin(lt + k) * 6, 300, x * 1.25, len - 70); c.stroke(); } for (let k = 0; k < 5; k++) { const dy = (lt * 200 + k * 90) % 200; circ(c, -100 + k * 50, len - 20 + dy * .5, 4, 'rgba(180,200,220,.6)'); } }
function llorona(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y + Math.sin(lt * 1.2) * 10); c.scale(s, s); const sob = o.cry ? Math.sin(lt * 11) * 5 : 0, turn = o.turn ?? 0, front = turn > .5, sx = Math.max(.25, Math.abs(Math.cos(turn * Math.PI)));
  if (o.shadow !== false) { c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0, 10, 220, 30, 0, 0, 7); c.fill(); }
  c.save(); c.scale(sx, 1);
  const dg = c.createLinearGradient(0, -900, 0, 40); dg.addColorStop(0, '#F0F0EA'); dg.addColorStop(.6, '#D8DCDC'); dg.addColorStop(1, 'rgba(200,210,220,0)'); c.fillStyle = dg; c.beginPath(); c.moveTo(-96, -880 + sob); c.quadraticCurveTo(-150, -500, -270, 0); for (let k = 0; k <= 18; k++) { const xx = -270 + k * 30; c.lineTo(xx, Math.sin(xx * .05 + lt * 2.2) * 22 + (k % 2 ? 30 : 0)); } c.quadraticCurveTo(150, -500, 96, -880 + sob); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(90,100,110,.16)'; c.lineWidth = 5; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(k * 18, -840); c.quadraticCurveTo(k * 40 + Math.sin(lt + k) * 10, -400, k * 60, -20); c.stroke(); }
  c.fillStyle = 'rgba(70,90,100,.22)'; for (let k = 0; k < 5; k++) { c.beginPath(); c.ellipse(-180 + k * 90, -60 - hash(k) * 80, 40, 70, 0, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(240,244,248,.35)'; c.beginPath(); c.moveTo(-70, -1000); c.quadraticCurveTo(-200, -600, -180, -420); c.lineTo(180, -420); c.quadraticCurveTo(200, -600, 70, -1000); c.fill();
  const hd = -960 + sob * .6;
  for (const k of [-1, 1]) { c.save(); c.translate(k * 100, -860 + sob); let a = k * .18 + Math.sin(lt * .8 + k) * .04; if (o.reach) a = k * -1.15 + Math.sin(lt * 2 + k) * .05; if (o.face && !front) a = k * -.5; c.rotate(a); const sl = c.createLinearGradient(0, 0, 0, 380); sl.addColorStop(0, '#E8ECEA'); sl.addColorStop(1, 'rgba(220,226,230,.7)'); c.fillStyle = sl; c.beginPath(); c.moveTo(-30, 0); c.lineTo(30, 0); c.lineTo(70, 330); c.lineTo(-50, 340); c.closePath(); c.fill(); c.fillStyle = '#C8D0D0'; fillRR(c, -14, 320, 30, 70, 12, '#C8D0D0'); for (let f = 0; f < 4; f++) { c.save(); c.translate(-12 + f * 9, 384); c.rotate((f - 1.5) * .08); fillRR(c, -4, 0, 8, 80 + (f % 2) * 14, 4, '#B8C0C2'); c.restore(); } c.restore(); }
  if (!front) { c.save(); c.translate(0, hd); c.rotate(o.bow ?? .12); lloHairBack(c, lt, 600); c.restore(); }
  c.save(); c.translate(0, hd); c.rotate(o.tilt ?? 0); if (front) { c.save(); c.fillStyle = '#07080A'; c.beginPath(); c.moveTo(-92, 0); c.quadraticCurveTo(-96, -128, 0, -132); c.quadraticCurveTo(96, -128, 92, 0); c.lineTo(110, 520); c.lineTo(40, 480); c.lineTo(60, 40); c.lineTo(-60, 40); c.lineTo(-40, 480); c.lineTo(-110, 520); c.closePath(); c.fill(); c.restore(); lloFace(c, lt, o); c.fillStyle = '#07080A'; c.beginPath(); c.moveTo(-80, -70); c.quadraticCurveTo(-20, -126, 30, -110); c.quadraticCurveTo(-30, -96, -52, -40); c.lineTo(-74, 20); c.closePath(); c.fill(); c.beginPath(); c.moveTo(80, -60); c.quadraticCurveTo(60, -110, 20, -112); c.quadraticCurveTo(64, -80, 62, -20); c.closePath(); c.fill(); }
  c.restore();
  c.restore();
  if (o.drip) { for (let k = 0; k < 6; k++) { const dy = ((lt * 260 + k * 120) % 300); circ(c, -200 + k * 80, -40 + dy, 5, 'rgba(200,215,235,.7)'); } }
  c.restore(); }
function lloronaHead(c, lt, s = 1, o = {}) { c.save(); c.translate(540, 900); c.scale(s, s); c.rotate(.06 + Math.sin(lt * .9) * .03); const sg = c.createLinearGradient(0, 300, 0, 700); sg.addColorStop(0, 'rgba(225,230,232,.9)'); sg.addColorStop(1, 'rgba(225,230,232,0)'); c.fillStyle = sg; c.beginPath(); c.moveTo(-90, 260); c.quadraticCurveTo(-300, 320, -380, 700); c.lineTo(380, 700); c.quadraticCurveTo(300, 320, 90, 260); c.fill(); const rg = c.createRadialGradient(0, -40, 120, 0, 100, 420); rg.addColorStop(0, 'rgba(120,140,170,.0)'); rg.addColorStop(.6, 'rgba(120,140,170,.22)'); rg.addColorStop(1, 'rgba(120,140,170,0)'); c.fillStyle = rg; c.fillRect(-420, -300, 840, 900); c.fillStyle = '#07080A'; c.beginPath(); c.moveTo(-110, 0); c.quadraticCurveTo(-120, -150, 0, -150); c.quadraticCurveTo(120, -150, 110, 0); for (let k = 0; k <= 10; k++) c.lineTo(150 - k * 30 + Math.sin(lt * 1.4 + k) * 6, 560 + Math.sin(k * 2) * 40); c.closePath(); c.fill(); c.strokeStyle = 'rgba(140,155,180,.35)'; c.lineWidth = 3; for (let k = 0; k < 14; k++) { const sx = k < 7 ? -1 : 1, i = k % 7; c.beginPath(); c.moveTo(sx * (40 + i * 10), -140 + i * 6); c.bezierCurveTo(sx * (110 + i * 4), -60, sx * (120 + i * 6) + Math.sin(lt + k) * 6, 250, sx * (100 + i * 8), 540); c.stroke(); } c.scale(1.18, 1.18); lloFace(c, lt, Object.assign({ pupil: true }, o)); c.fillStyle = '#07080A'; c.beginPath(); c.moveTo(-80, -70); c.quadraticCurveTo(-20, -126, 30, -110); c.quadraticCurveTo(-30, -96, -52, -40); c.lineTo(-74, 20); c.closePath(); c.fill(); c.beginPath(); c.moveTo(80, -60); c.quadraticCurveTo(60, -110, 20, -112); c.quadraticCurveTo(64, -80, 62, -20); c.closePath(); c.fill(); if (o.hands) { const h = clamp(o.hands); for (const k of [-1, 1]) { c.save(); c.translate(k * (260 - h * 40), 560 - h * 200); c.rotate(k * -.5); fillRR(c, -30, -20, 60, 80, 20, '#B8C0C2'); for (let f = 0; f < 4; f++) fillRR(c, -26 + f * 15, -120, 11, 110 + (f % 2) * 14, 5, '#B8C0C2'); c.restore(); } } c.restore(); }
function kartaLL(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#9AB8E8'; c.shadowBlur = 30; txt(c, 'LA LLORONA', 540, 310, 110, '#FFFFFF', 900); c.restore(); txt(c, 'płacząca kobieta znad kanału · Meksyk', 540, 400, 32, '#9AC8F4', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); c.translate(160, 460); c.scale(760 / 1080, 760 / 1080); c.translate(0, -360); rzeka(c, lt, { mx: 540, who: (cc, l) => { const tn = clamp((l - 2.2) / .6); llorona(cc, 540, 1380, .7, l, { cry: tn < .5, turn: tn, wail: tn > .5 ? .6 : 0 }); ripples(cc, l, 540, 1390, 1.2); } }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'SŁYCHAĆ JĄ: nad kanałem, po zmroku', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'SZUKA: swoich dzieci', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
function lazienka(c, lt, o = {}) { c.fillStyle = '#E8E4D8'; c.fillRect(0, 0, W, H); for (let y = 0; y < 1150; y += 108) for (let x = 0; x < W; x += 108) { fillRR(c, x + 3, y + 3, 102, 102, 3, '#F2EEE4'); c.save(); c.translate(x + 54, y + 54); c.strokeStyle = '#2A5AA8'; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, 22, 0, 7); c.stroke(); for (let k = 0; k < 4; k++) { c.rotate(Math.PI / 2); c.beginPath(); c.moveTo(0, -26); c.quadraticCurveTo(18, -40, 0, -50); c.quadraticCurveTo(-18, -40, 0, -26); c.fillStyle = (x / 108 + y / 108) % 2 ? '#2A5AA8' : '#E8A020'; c.fill(); } circ(c, 0, 0, 8, '#E8A020'); c.restore(); }
  c.fillStyle = '#2A5AA8'; c.fillRect(0, 1150, W, 20); for (let y = 1170; y < H; y += 90) for (let x = (y / 90) % 2 ? 0 : 45; x < W; x += 90) fillRR(c, x + 2, y + 2, 86, 86, 2, (x / 45 + y / 90) % 2 ? '#3A3E44' : '#2A2E34');
  fillRR(c, 80, 260, 260, 340, 10, '#8A6A3A'); const mg = c.createLinearGradient(0, 280, 0, 580); mg.addColorStop(0, '#6A7A88'); mg.addColorStop(1, '#3A4450'); fillRR(c, 96, 276, 228, 308, 6, '#5A6A78'); c.fillStyle = 'rgba(230,236,240,.35)'; c.fillRect(96, 276, 228, 308); c.fillStyle = 'rgba(255,255,255,.25)'; c.beginPath(); c.moveTo(110, 290); c.lineTo(200, 290); c.lineTo(110, 420); c.fill(); if (o.mirror) o.mirror(c, lt);
  fillRR(c, 760, 220, 220, 260, 6, '#3A2A1A'); const wg = c.createLinearGradient(0, 236, 0, 464); wg.addColorStop(0, '#0A1430'); wg.addColorStop(1, '#1A2448'); c.fillStyle = wg; c.fillRect(776, 236, 188, 228); c.fillStyle = '#3A2A1A'; c.fillRect(866, 236, 8, 228);
  c.strokeStyle = '#2A2A2A'; c.lineWidth = 3; c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 160); c.stroke(); const fl = o.flick && hash(Math.floor(lt * 12)) > .65; circ(c, 540, 180, 30, fl ? '#5A5A50' : '#FFF4C8');
  fillRR(c, 900, 600, 30, 300, 6, '#9A9A9A'); fillRR(c, 860, 620, 120, 260, 10, '#D8503A'); c.fillStyle = 'rgba(0,0,0,.15)'; for (let k = 0; k < 5; k++) c.fillRect(870, 640 + k * 50, 100, 8);
  const tx = 100, ty = 1180, tw = 880, th = 400; if (o.rise) o.rise(c, lt, { tx, ty, tw, th });
  const wl = ty + 40; c.fillStyle = 'rgba(40,70,90,.85)'; c.beginPath(); c.ellipse(tx + tw / 2, wl, tw / 2 - 30, 30, 0, 0, 7); c.fill(); if (o.bubbles) { for (let k = 0; k < 10; k++) { const bx = tx + 200 + hash(k) * 480, ph = (lt * 2 + hash(k + 3) * 3) % 1; circ(c, bx, wl - ph * 30, 6 + hash(k) * 10, `rgba(200,220,235,${(1 - ph) * .8})`); } }
  const tg = c.createLinearGradient(0, ty, 0, ty + th); tg.addColorStop(0, '#FAFAF6'); tg.addColorStop(1, '#C8C8C0'); c.fillStyle = tg; c.beginPath(); c.moveTo(tx - 20, ty + 20); c.lineTo(tx + tw + 20, ty + 20); c.quadraticCurveTo(tx + tw, ty + th, tx + tw - 60, ty + th); c.lineTo(tx + 60, ty + th); c.quadraticCurveTo(tx, ty + th, tx - 20, ty + 20); c.fill(); fillRR(c, tx - 30, ty + 6, tw + 60, 30, 14, '#FFFFFF');
  for (const fx of [tx + 80, tx + tw - 80]) { c.fillStyle = '#B8963A'; c.beginPath(); c.moveTo(fx - 30, ty + th - 10); c.lineTo(fx + 30, ty + th - 10); c.lineTo(fx + 40, ty + th + 60); c.lineTo(fx - 40, ty + th + 60); c.fill(); }
  fillRR(c, tx + tw - 160, ty - 120, 30, 130, 8, '#B8B8B0'); fillRR(c, tx + tw - 230, ty - 130, 100, 30, 10, '#C8C8C0'); const dy = (lt * 300) % 160; circ(c, tx + tw - 214, ty - 90 + dy, 7, 'rgba(160,200,230,.9)');
  if (o.front) o.front(c, lt, { tx, ty, tw, th });
  c.fillStyle = 'rgba(140,170,200,.25)'; c.beginPath(); c.ellipse(500, 1720, 260, 40, 0, 0, 7); c.fill();
  const lg = c.createRadialGradient(540, 200, 40, 540, 900, 1100); lg.addColorStop(0, `rgba(255,240,200,${fl ? 0 : .12})`); lg.addColorStop(1, `rgba(0,0,10,${o.dark ?? .55})`); c.fillStyle = lg; c.fillRect(0, 0, W, H); if (fl) { c.fillStyle = 'rgba(0,0,0,.45)'; c.fillRect(0, 0, W, H); } }
function footprints(c, lt, pts, a = .6, s = 1) { pts.forEach(([x, y, sc], i) => { const k = i % 2 ? 1 : -1; c.save(); c.translate(x + k * 26 * sc, y); c.scale(sc * s, sc * s * .55); c.fillStyle = `rgba(150,185,215,${a})`; c.beginPath(); c.ellipse(0, 0, 30, 52, k * .1, 0, 7); c.fill(); for (let t = 0; t < 5; t++) circ(c, -20 + t * 10, -62 - Math.abs(t - 2) * 3, 7 - Math.abs(t - 1.5), `rgba(150,185,215,${a})`); c.fillStyle = `rgba(230,240,255,${a * .5})`; c.beginPath(); c.ellipse(-8, -10, 8, 20, 0, 0, 7); c.fill(); c.restore(); }); }
function pasillo(c, lt, o = {}) { const vx = 540, vy = 860; c.fillStyle = '#04050A'; c.fillRect(0, 0, W, H); const L = [0, 0], R = [W, 0], BL = [0, H], BR = [W, H]; const d0 = { x0: 360, x1: 720, y0: 520, y1: 1220 };
  c.fillStyle = '#C89A5A'; c.beginPath(); c.moveTo(0, 0); c.lineTo(d0.x0, d0.y0); c.lineTo(d0.x0, d0.y1); c.lineTo(0, H); c.fill(); c.fillStyle = '#B48A4E'; c.beginPath(); c.moveTo(W, 0); c.lineTo(d0.x1, d0.y0); c.lineTo(d0.x1, d0.y1); c.lineTo(W, H); c.fill(); c.fillStyle = '#7A5A34'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(d0.x1, d0.y0); c.lineTo(d0.x0, d0.y0); c.fill();
  for (const side of [0, 1]) { const xa = side ? W : 0, xb = side ? d0.x1 : d0.x0; const pt = (t, h) => [LR(xa, xb, t), LR(LR(H, d0.y1, t), LR(0, d0.y0, t), h)]; for (let j = 0; j < 8; j++) for (let r = 0; r < 3; r++) { const t0 = j / 8, t1 = (j + 1) / 8, h0 = r * .09, h1 = (r + 1) * .09; quad(c, [pt(t0, h1), pt(t1, h1), pt(t1, h0), pt(t0, h0)], (j + r) % 2 ? '#2A5AA8' : '#F2EEE4'); } quad(c, [pt(0, .28), pt(1, .28), pt(1, .27), pt(0, .27)], '#E8A020');
    const fr = [pt(.35, .75), pt(.55, .75), pt(.55, .52), pt(.35, .52)]; quad(c, fr, '#3A2A1A'); const fi = [pt(.37, .73), pt(.53, .73), pt(.53, .54), pt(.37, .54)]; quad(c, fi, side ? '#5A6A4A' : '#8A5A3A'); }
  const fl = c.createLinearGradient(0, d0.y1, 0, H); fl.addColorStop(0, '#4A3220'); fl.addColorStop(1, '#2A1A10'); c.fillStyle = fl; c.beginPath(); c.moveTo(d0.x0, d0.y1); c.lineTo(d0.x1, d0.y1); c.lineTo(W, H); c.lineTo(0, H); c.fill(); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 3; for (let k = -5; k <= 5; k++) { c.beginPath(); c.moveTo(540 + k * 36, d0.y1); c.lineTo(540 + k * 200, H); c.stroke(); }
  c.fillStyle = '#E8E0CC'; c.fillRect(d0.x0, d0.y0, d0.x1 - d0.x0, d0.y1 - d0.y0); const op = o.door ?? .25; c.fillStyle = '#0A1428'; c.fillRect(d0.x0 + 60, d0.y0 + 90, 240, d0.y1 - d0.y0 - 90); const lg = c.createLinearGradient(d0.x0 + 60, 0, d0.x0 + 60 + 240 * op, 0); lg.addColorStop(0, 'rgba(150,190,230,.7)'); lg.addColorStop(1, 'rgba(150,190,230,.2)'); c.fillStyle = lg; c.fillRect(d0.x0 + 60, d0.y0 + 90, 240 * op, d0.y1 - d0.y0 - 90); c.fillStyle = '#6A4A2A'; c.beginPath(); c.moveTo(d0.x0 + 60 + 240 * op, d0.y0 + 90); c.lineTo(d0.x0 + 300, d0.y0 + 70); c.lineTo(d0.x0 + 300, d0.y1 + 10); c.lineTo(d0.x0 + 60 + 240 * op, d0.y1); c.fill(); c.fillStyle = 'rgba(150,190,230,.35)'; c.beginPath(); c.moveTo(d0.x0 + 60, d0.y1); c.lineTo(d0.x0 + 60 + 240 * op, d0.y1); c.lineTo(700, H); c.lineTo(300, H); c.fill();
  if (o.inDoor) o.inDoor(c, lt, d0);
  footprints(c, lt, [[520, 1250, .35], [530, 1300, .42], [515, 1360, .5], [535, 1440, .6], [520, 1540, .72], [540, 1660, .86], [525, 1800, 1.0]].reverse().slice(0, Math.ceil(7 * clamp(o.prints ?? 1))), .85);
  const vg = c.createRadialGradient(540, 900, 200, 540, 900, 1100); vg.addColorStop(0, 'rgba(0,0,0,.1)'); vg.addColorStop(1, 'rgba(0,0,0,.8)'); c.fillStyle = vg; c.fillRect(0, 0, W, H); }
function fotoStare(c, lt, o = {}) { c.fillStyle = '#1A120C'; c.fillRect(0, 0, W, H); const lg = c.createRadialGradient(540, 900, 50, 540, 900, 900); lg.addColorStop(0, 'rgba(255,200,120,.35)'); lg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = lg; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 900); c.rotate(-.06 + Math.sin(lt * .8) * .01); fillRR(c, -330, -380, 660, 780, 8, '#EDE6D4'); c.save(); c.beginPath(); c.rect(-290, -340, 580, 580); c.clip(); c.translate(-290, -340); c.scale(580 / 1080, 580 / 1080); c.translate(0, -700); c.filter = 'sepia(.85) contrast(.9) brightness(1.1)'; rzeka(c, 3.0, { ff: 0, mistA: .2, who: (cc) => { cc.save(); cc.globalAlpha = .55; llorona(cc, 820, 1360, .38, 3.0, { shadow: false }); cc.restore(); }, kuba: (cc) => toon(cc, 380, 1880, .7, { kind: 'kuba', home: false, cloth: '#8A3A2A', hair: '#1A1410', t: 1, expr: 'smile', look: 0 }) }); c.filter = 'none'; c.restore(); c.fillStyle = 'rgba(120,90,40,.15)'; c.fillRect(-290, -340, 580, 580); txt(c, 'Tomás · 1998', 0, 330, 44, '#3A2A1A', 800); c.restore();
  for (const k of [-1, 1]) { c.save(); c.translate(540 + k * 360, 1350); circ(c, 0, 0, 90, '#D8A27C'); for (let f = 0; f < 4; f++) fillRR(c, -60 + f * 32, -150, 26, 90, 12, '#D8A27C'); c.restore(); } }
// ===== v2: MIASTECZKO NA KANAŁACH (inna sceneria niż El Silbón) =====
function trajinera(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y + Math.sin(lt * 1.3 + x * .01) * 6); c.rotate(Math.sin(lt * .9 + x) * .015); c.scale(s * (o.flip ? -1 : 1), s); const hull = o.hull || '#1E4A6A';
  if (o.refl !== false) { c.save(); c.globalAlpha = .25; c.scale(1, -.5); c.translate(0, -40); fillRR(c, -380, 0, 760, 70, 10, hull); c.restore(); }
  c.fillStyle = hull; c.beginPath(); c.moveTo(-400, -60); c.lineTo(400, -60); c.lineTo(370, 20); c.lineTo(-370, 20); c.closePath(); c.fill(); c.fillStyle = '#F4C24A'; c.fillRect(-390, -54, 780, 10); c.fillStyle = '#D7263D'; c.fillRect(-385, -40, 770, 8);
  fillRR(c, -340, -90, 680, 34, 4, '#6A4A2A'); for (const px of [-320, 320]) fillRR(c, px - 8, -330, 16, 250, 4, '#E8E0CC');
  if (o.rider) o.rider(c);
  const cols = ['#D7263D', '#F4C24A', '#2A7AD8', '#3AC87A']; c.fillStyle = cols[(o.seed || 0) % 4]; c.beginPath(); c.moveTo(-360, -330); c.quadraticCurveTo(0, -420, 360, -330); c.lineTo(360, -270); c.quadraticCurveTo(0, -350, -360, -270); c.closePath(); c.fill();
  for (let k = 0; k < 9; k++) { const t = (k + .5) / 9, xx = -340 + t * 680, yy = -320 - Math.sin(t * Math.PI) * 60; circ(c, xx, yy, 12, cols[(k + 1 + (o.seed || 0)) % 4]); circ(c, xx, yy, 5, '#FFFFFF'); }
  txt(c, o.name || 'LUPITA', 0, -315, 46, '#FFFFFF', 900);
  if (o.lamps) for (const px of [-320, 320]) { circ(c, px, -250, 14, '#FFD27A'); const g = c.createRadialGradient(px, -250, 4, px, -250, 160); g.addColorStop(0, 'rgba(255,210,122,.5)'); g.addColorStop(1, 'rgba(255,210,122,0)'); c.fillStyle = g; c.fillRect(px - 160, -410, 320, 320); }
  c.restore(); }
function ahuejote(c, x, y, h, col = '#0A120E') { c.fillStyle = col; c.fillRect(x - 6, y - h * .25, 12, h * .25); c.beginPath(); c.moveTo(x, y - h); c.bezierCurveTo(x + 44, y - h * .8, x + 40, y - h * .3, x + 10, y - h * .18); c.lineTo(x - 10, y - h * .18); c.bezierCurveTo(x - 40, y - h * .3, x - 44, y - h * .8, x, y - h); c.fill(); }
function muneca(c, x, y, s, lt, k = 0) { c.save(); c.translate(x, y); c.rotate(Math.sin(lt * 1.1 + k) * .12); c.strokeStyle = 'rgba(40,40,40,.8)'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 30 * s); c.stroke(); c.translate(0, 30 * s); c.scale(s, s); fillRR(c, -12, 18, 24, 34, 6, ['#C8A0B0', '#A0B8C8', '#D8C8A0'][k % 3]); circ(c, 0, 8, 13, '#D8D0C4'); circ(c, -4, 6, 3, '#111'); circ(c, 5, 7, 3, '#111'); c.fillStyle = '#3A2A1A'; c.beginPath(); c.arc(0, 4, 14, Math.PI, 0); c.fill(); c.restore(); }
function kanal(c, lt, o = {}) { const hy = o.hy ?? 960; skyL(c, lt, { hy, dusk: o.dusk, mx: o.mx ?? 800, my: 280 });
  const fc = o.dusk ? '#1A1428' : '#060A10'; for (let k = 0; k < 22; k++) ahuejote(c, k * 52 + hash(k) * 30 - 20, hy + 30, 260 + hash(k + 3) * 160, fc);
  if (o.dolls) { c.fillStyle = fc; c.beginPath(); c.ellipse(260, hy + 30, 220, 40, 0, Math.PI, 0); c.fill(); c.strokeStyle = fc; c.lineWidth = 8; c.beginPath(); c.moveTo(220, hy); c.quadraticCurveTo(200, hy - 200, 300, hy - 300); c.moveTo(250, hy - 150); c.lineTo(380, hy - 210); c.moveTo(230, hy - 90); c.lineTo(110, hy - 170); c.stroke(); [[330, hy - 280], [360, hy - 205], [300, hy - 190], [150, hy - 160], [120, hy - 168], [260, hy - 140]].forEach(([dx, dy], k) => muneca(c, dx, dy, .9, lt, k)); }
  const ry0 = hy + 20, ry1 = o.ry1 ?? 1560; const g = c.createLinearGradient(0, ry0, 0, ry1); g.addColorStop(0, o.dusk ? '#3A2A4A' : '#14203A'); g.addColorStop(1, '#060A14'); c.fillStyle = g; c.fillRect(0, ry0, W, ry1 - ry0);
  if (!o.dusk) { const mx = o.mx ?? 800; for (let k = 0; k < 36; k++) { const y = ry0 + 10 + Math.pow(k / 36, 1.3) * (ry1 - ry0 - 20), w = 26 + k * 4 + Math.sin(lt * 2 + k) * 16; c.fillStyle = `rgba(230,235,255,${.45 - k / 90})`; c.fillRect(mx - w / 2 + Math.sin(lt * 1.5 + k * .8) * 12, y, w, 3); } }
  for (let k = 0; k < 7; k++) { const x = ((hash(k) * W + lt * 14 * (k % 2 ? 1 : -1)) % (W + 200)) - 100, y = ry0 + 60 + hash(k + 9) * (ry1 - ry0 - 120); c.fillStyle = 'rgba(30,60,40,.85)'; c.beginPath(); c.ellipse(x, y, 70 + hash(k) * 50, 14, 0, 0, 7); c.fill(); circ(c, x - 20, y - 8, 7, '#B89AD8'); circ(c, x + 14, y - 6, 6, '#C8AAE8'); }
  for (let k = 0; k < 26; k++) { const x = ((hash(k * 3) * W + lt * 10) % W), y = ry0 + 40 + hash(k * 5) * (ry1 - ry0 - 80); circ(c, x, y, 5, k % 3 ? 'rgba(244,154,26,.85)' : 'rgba(244,184,42,.85)'); }
  if (o.boats !== false) { trajinera(c, 170, ry0 + 150, .42, lt, { name: 'ROSITA', seed: 1, hull: '#2A3A5A' }); trajinera(c, 950, ry0 + 200, .48, lt, { name: 'XÓCHITL', seed: 2, flip: true, hull: '#3A2A4A' }); }
  if (o.who) o.who(c, lt);
  mist(c, lt, ry0 + 40, ry0 + 300, o.mistA ?? .26);
  if (o.boatNear) o.boatNear(c, lt);
  const sw = c.createLinearGradient(0, ry1, 0, H); sw.addColorStop(0, '#4A4440'); sw.addColorStop(1, '#2A2624'); c.fillStyle = sw; c.fillRect(0, ry1, W, H - ry1); c.fillStyle = '#5E5650'; c.fillRect(0, ry1, W, 26); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 3; for (let r = 0; r < 6; r++) { const y = ry1 + 26 + r * 60; c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = (r % 2) * 70; x < W; x += 140) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 60); c.stroke(); } } for (const px of [120, 960]) { fillRR(c, px - 18, ry1 - 60, 36, 90, 8, '#1A1A1A'); c.strokeStyle = 'rgba(200,190,170,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(px, ry1 - 40); c.quadraticCurveTo(px + (px < 540 ? 60 : -60), ry1 - 10, px + (px < 540 ? 60 : -60), ry1 - 70); c.stroke(); }
  if (o.marigoldsNear) { marigold(c, 880, ry1 + 120, .8); }
  if (o.ff) fireflies(c, lt, 14, 1000, 1500, o.ff);
  if (o.kuba) o.kuba(c, lt); }
function bugenwilla(c, x, y, s, lt) { c.save(); c.translate(x, y); c.scale(s, s); for (let k = 0; k < 40; k++) { const a = hash(k) * 6.28, r = hash(k + 2) * 140; const px = Math.cos(a) * r * 1.4, py = Math.sin(a) * r * .7 + Math.sin(lt + k) * 2; circ(c, px, py, 16 + hash(k + 5) * 10, k % 4 ? '#D8307A' : '#E85A9A'); if (k % 3 === 0) circ(c, px + 6, py + 6, 10, '#2A5A2A'); } c.restore(); }
function lampki(c, lt, y, x0 = -20, x1 = 1100, sag = 70) { c.strokeStyle = '#1A1612'; c.lineWidth = 3; c.beginPath(); for (let k = 0; k <= 30; k++) { const t = k / 30; const yy = y + Math.sin(t * Math.PI) * sag; k ? c.lineTo(LR(x0, x1, t), yy) : c.moveTo(LR(x0, x1, t), yy); } c.stroke(); for (let k = 1; k < 14; k++) { const t = k / 14, xx = LR(x0, x1, t), yy = y + Math.sin(t * Math.PI) * sag + 14; const on = !(hash(k * 7 + Math.floor(lt * 3)) > .93); circ(c, xx, yy, 9, on ? '#FFE0A0' : '#4A4030'); if (on) { const g = c.createRadialGradient(xx, yy, 2, xx, yy, 70); g.addColorStop(0, 'rgba(255,220,150,.45)'); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.fillRect(xx - 70, yy - 70, 140, 140); } } }
function patio(c, lt, o = {}) { c.fillStyle = '#E26A86'; c.fillRect(0, 0, W, 1400); c.fillStyle = 'rgba(0,0,0,.08)'; for (let k = 0; k < 40; k++) c.fillRect(hash(k) * W, hash(k + 3) * 1300, 40 + hash(k) * 80, 6);
  fillRR(c, 300, 420, 480, 880, 240, '#2A8A8A'); c.fillStyle = '#1A5A5A'; c.beginPath(); c.moveTo(300, 660); c.arc(540, 660, 240, Math.PI, 0); c.lineTo(780, 1300); c.lineTo(300, 1300); c.fill(); fillRR(c, 330, 680, 200, 600, 6, '#2A9A9A'); fillRR(c, 550, 680, 200, 600, 6, '#2A9A9A'); circ(c, 520, 980, 10, '#D8B040'); circ(c, 560, 980, 10, '#D8B040');
  for (const wx of [60, 860]) { fillRR(c, wx, 520, 170, 260, 85, '#F4E8D0'); c.fillStyle = '#20283A'; c.beginPath(); c.moveTo(wx + 15, 650); c.arc(wx + 85, 650, 70, Math.PI, 0); c.lineTo(wx + 155, 765); c.lineTo(wx + 15, 765); c.fill(); c.strokeStyle = '#1A1A1A'; c.lineWidth = 5; for (let k = 1; k < 5; k++) { c.beginPath(); c.moveTo(wx + 15 + k * 28, 590); c.lineTo(wx + 15 + k * 28, 765); c.stroke(); } }
  bugenwilla(c, 160, 360, 1.1, lt); bugenwilla(c, 940, 320, 1.0, lt); bugenwilla(c, 560, 240, .9, lt);
  c.fillStyle = '#B85A3A'; c.fillRect(0, 1400, W, 520); for (let y = 1400; y < H; y += 80) for (let x = (y / 80) % 2 ? 0 : 40; x < W; x += 80) fillRR(c, x + 2, y + 2, 76, 76, 3, (x / 40 + y / 80) % 2 ? '#C86A44' : '#B05834');
  for (const [px, py] of [[90, 1420], [990, 1440]]) { fillRR(c, px - 60, py - 10, 120, 110, 16, '#A04A2A'); for (let k = 0; k < 7; k++) { c.strokeStyle = '#2A6A3A'; c.lineWidth = 12; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + (k - 3) * 30, py - 120, px + (k - 3) * 50, py - 180 - hash(k) * 60); c.stroke(); } }
  lampki(c, lt, 180); lampki(c, lt, 300, -20, 1100, 50);
  const lg = c.createRadialGradient(540, 700, 100, 540, 800, 1100); lg.addColorStop(0, 'rgba(255,200,140,.12)'); lg.addColorStop(1, `rgba(10,8,30,${o.night ?? .55})`); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
function callejon(c, lt, o = {}) { c.fillStyle = '#05070E'; c.fillRect(0, 0, W, H); skyL(c, lt, { hy: 700, mx: 540, my: 300 }); const d0 = { x0: 420, x1: 660, y0: 620, y1: 1100 }; const cols = ['#E26A86', '#F4C24A', '#2A9A9A', '#7A5AD8', '#E8783A', '#3AA86A'];
  c.fillStyle = '#0E1A2A'; c.fillRect(d0.x0, d0.y0, d0.x1 - d0.x0, d0.y1 - d0.y0); c.fillStyle = 'rgba(230,235,255,.3)'; c.fillRect(d0.x0 + 20, d0.y1 - 80, d0.x1 - d0.x0 - 40, 6); for (let k = 0; k < 3; k++) ahuejote(c, d0.x0 + 50 + k * 70, d0.y1 - 60, 220, '#060A10');
  for (const side of [0, 1]) { const xa = side ? W : 0, xb = side ? d0.x1 : d0.x0; const pt = (t, h) => [LR(xa, xb, t), LR(LR(H, d0.y1, t), LR(150, d0.y0 - 60, t), h)]; for (let j = 0; j < 5; j++) { const t0 = Math.pow(j / 5, .8), t1 = Math.pow((j + 1) / 5, .8), col = cols[(j * 2 + side) % cols.length]; quad(c, [pt(t0, 1), pt(t1, 1), pt(t1, 0), pt(t0, 0)], mixc(col, '#05070E', .35 + t0 * .4)); quad(c, [pt(t0 + (t1 - t0) * .25, .5), pt(t0 + (t1 - t0) * .7, .5), pt(t0 + (t1 - t0) * .7, 0), pt(t0 + (t1 - t0) * .25, 0)], mixc('#3A2414', '#05070E', .3 + t0 * .4)); quad(c, [pt(t0 + (t1 - t0) * .3, .85), pt(t0 + (t1 - t0) * .65, .85), pt(t0 + (t1 - t0) * .65, .62), pt(t0 + (t1 - t0) * .3, .62)], mixc('#141A28', '#05070E', .2)); const lp = pt(t0 + (t1 - t0) * .1, .68); if (j % 2 === side) { const sc = 1 - t0 * .7; circ(c, lp[0], lp[1], 14 * sc, '#FFD27A'); const g = c.createRadialGradient(lp[0], lp[1], 4, lp[0], lp[1], 240 * sc); g.addColorStop(0, 'rgba(255,200,110,.4)'); g.addColorStop(1, 'rgba(255,200,110,0)'); c.fillStyle = g; c.fillRect(lp[0] - 240 * sc, lp[1] - 240 * sc, 480 * sc, 480 * sc); } } }
  c.fillStyle = '#2A2622'; c.beginPath(); c.moveTo(d0.x0, d0.y1); c.lineTo(d0.x1, d0.y1); c.lineTo(W, H); c.lineTo(0, H); c.fill(); for (let r = 0; r < 26; r++) { const t = Math.pow(r / 26, 1.7), y = LR(d0.y1, H, t), xl = LR(d0.x0, 0, t), xr = LR(d0.x1, W, t), n = 6 + Math.floor(t * 10); for (let k = 0; k < n; k++) { const x = LR(xl, xr, (k + (r % 2) * .5) / n); c.fillStyle = `rgba(90,84,76,${.35 + t * .4})`; c.beginPath(); c.ellipse(x, y, (xr - xl) / n * .42, 6 + t * 18, 0, 0, 7); c.fill(); } }
  c.strokeStyle = '#0A0A0A'; c.lineWidth = 3; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(0, 120 + k * 80); c.quadraticCurveTo(540, 260 + k * 80, W, 140 + k * 70); c.stroke(); } papelPicado(c, lt, 380, { a: .75, n: 8, x0: 120, x1: 960 });
  if (o.dog) o.dog(c, lt);
  const vg = c.createRadialGradient(540, 1000, 300, 540, 1000, 1200); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = vg; c.fillRect(0, 0, W, H); }
function azotea(c, lt, o = {}) { skyL(c, lt, { hy: 1100, mx: 820, my: 300 }); c.fillStyle = '#080C16'; for (let k = 0; k < 14; k++) { const x = k * 82 - 20, h = 80 + hash(k) * 160; c.fillRect(x, 1100 - h, 76, h + 10); for (let w = 0; w < 4; w++) if (hash(k * 7 + w) > .55) fillRR(c, x + 10 + (w % 2) * 34, 1100 - h + 20 + Math.floor(w / 2) * 50, 22, 26, 2, hash(k + w) > .5 ? '#FFD27A' : '#7AC8E8'); }
  c.fillStyle = '#0E1828'; c.fillRect(0, 1100, W, 60); c.fillStyle = 'rgba(230,235,255,.25)'; c.fillRect(0, 1110, W, 4);
  c.fillStyle = '#C8A07A'; c.fillRect(0, 1160, W, 760); c.fillStyle = '#E26A86'; c.fillRect(0, 1160, W, 120); c.fillStyle = '#B85A74'; c.fillRect(0, 1280, W, 14);
  fillRR(c, 760, 880, 220, 300, 30, '#1A1A1E'); fillRR(c, 750, 870, 240, 40, 16, '#2A2A30'); for (let k = 0; k < 4; k++) c.fillStyle = 'rgba(255,255,255,.05)', c.fillRect(770 + k * 50, 900, 6, 260);
  c.strokeStyle = '#2A2A2A'; c.lineWidth = 3; c.beginPath(); c.moveTo(-20, 760); c.lineTo(700, 820); c.stroke(); [['#F2EEE4', 60], ['#E8A0B0', 260], ['#A0C8E8', 460]].forEach(([col, x], k) => { c.save(); c.translate(x, 770 + x * .08); c.fillStyle = col; c.beginPath(); c.moveTo(0, 0); c.lineTo(160, 12); for (let z = 0; z <= 8; z++) c.lineTo(160 - z * 20 + Math.sin(lt * 2 + z + k) * 8, 260 + Math.sin(lt * 1.6 + z * .7 + k) * 16); c.closePath(); c.fill(); c.restore(); });
  lampki(c, lt, 640, -20, 1100, 60); if (o.kuba) o.kuba(c, lt);
  const lg = c.createRadialGradient(540, 1400, 100, 540, 1200, 1100); lg.addColorStop(0, 'rgba(255,210,150,.1)'); lg.addColorStop(1, 'rgba(5,8,25,.45)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
function pokojM(c, lt, o = {}) { c.fillStyle = '#2E7A7A'; c.fillRect(0, 0, W, 1080); c.fillStyle = '#C86A44'; c.fillRect(0, 1080, W, 420); c.fillStyle = '#F4C24A'; c.fillRect(0, 1070, W, 14); for (let k = 0; k < 30; k++) { c.fillStyle = 'rgba(0,0,0,.06)'; c.fillRect(hash(k) * W, hash(k + 2) * 1000, 60, 5); }
  const wx = o.wx ?? 600, wy = o.wy ?? 300, ww = 380, wh = 520; c.save(); c.beginPath(); c.moveTo(wx, wy + 190); c.arc(wx + ww / 2, wy + 190, ww / 2, Math.PI, 0); c.lineTo(wx + ww, wy + wh); c.lineTo(wx, wy + wh); c.closePath(); c.clip(); const ks = wh / 1080; c.translate(wx + ww / 2 - 540 * ks, wy); c.scale(ks, ks); c.translate(0, -620); kanal(c, lt, { boats: true, mistA: .3, ry1: 1700 }); if (o.inWindow) o.inWindow(c, lt); c.restore();
  c.strokeStyle = '#1A1A1A'; c.lineWidth = 7; for (let k = 1; k < 6; k++) { c.beginPath(); c.moveTo(wx + k * ww / 6, wy + 20); c.lineTo(wx + k * ww / 6, wy + wh); c.stroke(); } for (const yy of [wy + 300, wy + 420]) { c.beginPath(); c.moveTo(wx, yy); c.lineTo(wx + ww, yy); c.stroke(); } c.strokeStyle = '#F4E8D0'; c.lineWidth = 16; c.beginPath(); c.moveTo(wx, wy + wh); c.lineTo(wx, wy + 190); c.arc(wx + ww / 2, wy + 190, ww / 2, Math.PI, 0); c.lineTo(wx + ww, wy + wh); c.stroke(); fillRR(c, wx - 20, wy + wh, ww + 40, 30, 6, '#F4E8D0');
  const op = o.shutter ?? 0; if (op > 0) for (const sx of [0, 1]) { const x0 = sx ? wx + ww - ww / 2 * op : wx; fillRR(c, x0, wy + 30, ww / 2 * op, wh - 30, 4, '#5A3A1E'); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 4; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(x0 + 8, wy + 60 + k * 38); c.lineTo(x0 + ww / 2 * op - 8, wy + 60 + k * 38); c.stroke(); } }
  fillRR(c, 40, 880, 400, 30, 6, '#7A4A2A'); fillRR(c, 60, 910, 360, 170, 6, '#5A3A1E'); c.fillStyle = '#E8E0CC'; c.beginPath(); c.moveTo(40, 880); for (let k = 0; k <= 10; k++) c.lineTo(40 + k * 40, 880 + (k % 2 ? 40 : 26)); c.lineTo(440, 880); c.fill(); for (let k = 0; k < 6; k++) { const fx = 80 + k * 60; circ(c, fx, 850, 22, k % 2 ? '#F49A1A' : '#F4B82A'); circ(c, fx, 850, 9, '#D8701A'); } for (const [cx, h] of [[110, 90], [230, 120], [380, 80]]) { fillRR(c, cx - 12, 860 - h, 24, h, 4, '#F2EEE4'); const fl = 1 + Math.sin(lt * 9 + cx) * .15; c.fillStyle = '#FFD27A'; c.beginPath(); c.ellipse(cx, 860 - h - 14, 7 * fl, 16 * fl, 0, 0, 7); c.fill(); const g = c.createRadialGradient(cx, 860 - h - 14, 2, cx, 860 - h - 14, 200); g.addColorStop(0, 'rgba(255,200,110,.35)'); g.addColorStop(1, 'rgba(255,200,110,0)'); c.fillStyle = g; c.fillRect(cx - 200, 860 - h - 214, 400, 400); }
  for (const [fx, fy, r] of [[160, 690, -.06], [300, 700, .05]]) { c.save(); c.translate(fx, fy); c.rotate(r); fillRR(c, -50, -64, 100, 128, 4, '#C8A04A'); fillRR(c, -40, -54, 80, 100, 2, '#C8BCA0'); circ(c, 0, -14, 18, '#7A6A5A'); fillRR(c, -22, 6, 44, 36, 8, '#5A4A3A'); c.restore(); }
  c.save(); c.translate(540, 120); c.rotate(Math.sin(lt * .6) * .1); c.strokeStyle = '#2A2A2A'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, -120); c.lineTo(0, -40); c.stroke(); for (let k = 0; k < 12; k++) { c.save(); c.rotate(k * Math.PI / 6); c.fillStyle = '#E8A020'; c.beginPath(); c.moveTo(-12, 40); c.lineTo(0, 70); c.lineTo(12, 40); c.fill(); c.restore(); } circ(c, 0, 0, 42, '#F4C24A'); circ(c, -14, -6, 5, '#2A2A2A'); circ(c, 14, -6, 5, '#2A2A2A'); c.strokeStyle = '#2A2A2A'; c.lineWidth = 3; c.beginPath(); c.arc(0, 8, 14, .2, Math.PI - .2); c.stroke(); c.restore();
  if (o.bed !== false) { fillRR(c, 480, 1300, 560, 60, 10, '#6A4A2A'); fillRR(c, 490, 1210, 540, 100, 18, '#F2EEE4'); const cols = ['#D7263D', '#F4C24A', '#2A7AD8', '#3AC87A', '#8A4AD8']; for (let k = 0; k < 10; k++) { c.fillStyle = cols[k % 5]; c.fillRect(560 + k * 46, 1250, 46, 70); } fillRR(c, 1000, 1000, 30, 360, 6, '#5A3A1E'); }
  c.fillStyle = '#7A4A30'; c.fillRect(0, 1500, W, 420); for (let y = 1500; y < H; y += 70) for (let x = (y / 70) % 2 ? 0 : 35; x < W; x += 70) fillRR(c, x + 2, y + 2, 66, 66, 3, (x / 35 + y / 70) % 2 ? '#8A5438' : '#7A4A30');
  if (o.kuba) o.kuba(c, lt);
  c.fillStyle = `rgba(5,8,25,${o.dim ?? .3})`; c.fillRect(0, 0, W, H); }
// ===== v3: Llorona pseudo-3D (obrót po walcu/kuli) + łódź w perspektywie =====
function lloHead3D(c, lt, yaw, o = {}) { const a = yaw - Math.PI, ca = Math.cos(a), sa = Math.sin(a), R = 92;
  if (ca > .25) { c.save(); c.globalAlpha = clamp((ca - .25) / .4); fillRR(c, -30 + sa * 30, 60, 60, 110, 20, '#7A8482'); c.restore(); }
  const hg = c.createRadialGradient(40, -60, 10, 0, 0, 150); hg.addColorStop(0, '#1C1E24'); hg.addColorStop(1, '#050608'); c.fillStyle = hg; c.beginPath(); c.ellipse(0, -6, R + 6, 128, 0, 0, 7); c.fill();
  if (ca > -.15) { c.save(); c.beginPath(); c.ellipse(0, -6, R, 124, 0, 0, 7); c.clip(); c.translate(sa * R * .82, 0); c.scale(Math.max(.04, ca) * (.9 + .1 * ca), 1); c.globalAlpha = clamp((ca + .15) / .35); lloFace(c, lt, o); c.restore();
    c.save(); c.beginPath(); c.ellipse(0, -6, R, 124, 0, 0, 7); c.clip(); const sg = c.createLinearGradient(-R, 0, R, 0); sg.addColorStop(0, 'rgba(4,5,8,.75)'); sg.addColorStop(.35, 'rgba(4,5,8,.15)'); sg.addColorStop(.7, 'rgba(4,5,8,0)'); sg.addColorStop(1, 'rgba(4,5,8,.35)'); c.fillStyle = sg; c.fillRect(-R, -140, 2 * R, 280); c.restore(); }
  for (const side of [-1, 1]) { const th = a + side * .95; if (Math.cos(th) < -.1) continue; const cx = Math.sin(th) * R * .95, w = 30 + 34 * Math.max(0, Math.cos(th)); c.fillStyle = '#07080A'; c.beginPath(); c.moveTo(cx - w / 2 - side * 6, -118); c.quadraticCurveTo(cx - side * 30, -40, cx - w / 2 + side * 6, 140); c.lineTo(cx + w / 2 + side * 4, 520 + Math.sin(lt + side) * 10); c.lineTo(cx + w / 2 + side * 20, 120); c.quadraticCurveTo(cx + w / 2, -60, cx + w / 2, -120); c.closePath(); c.fill(); c.strokeStyle = 'rgba(130,145,170,.25)'; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(cx - w / 3 + k * w / 5, -110); c.quadraticCurveTo(cx - side * 20 + k * 6, 100, cx + k * 8, 500); c.stroke(); } }
  if (ca > 0) { c.fillStyle = '#07080A'; c.beginPath(); c.ellipse(sa * R * .2, -112, R * .92, 34, 0, Math.PI, 0); c.fill(); }
  c.strokeStyle = 'rgba(170,190,220,.35)'; c.lineWidth = 4; c.beginPath(); c.ellipse(0, -6, R + 5, 127, 0, -1.3, .2); c.stroke(); }
function llorona(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y + Math.sin(lt * 1.2) * 10); c.scale(s, s); const sob = o.cry ? Math.sin(lt * 11) * 5 : 0, turn = clamp(o.turn ?? 0);
  const jit = turn > 0 && turn < 1 ? Math.sin(lt * 37) * .05 : 0;
  const hy = eio(clamp(turn * 1.35)) * Math.PI + jit, by = eio(clamp(turn * 1.35 - .35)) * Math.PI;
  const cb = Math.cos(by), sb = Math.sin(by), wf = .74 + .26 * Math.abs(cb), backV = cb > 0;
  if (o.shadow !== false) { c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0, 10, 220, 30, 0, 0, 7); c.fill(); }
  const hd = -960 + sob * .6;
  const arm = (k) => { const z = k * sb; c.save(); c.translate(k * 100 * cb * wf + (Math.abs(cb) < .5 ? -sb * 20 : 0), -860 + sob); let a = k * .18 * (backV ? 1 : -1) + Math.sin(lt * .8 + k) * .04; if (o.reach) a = (backV ? k : -k) * -1.15 + Math.sin(lt * 2 + k) * .05; c.rotate(a); const sl = c.createLinearGradient(-40, 0, 60, 0); const d = z < 0 ? .25 : 0; sl.addColorStop(0, `rgba(${200 - d * 200},${206 - d * 200},${208 - d * 200},1)`); sl.addColorStop(.5, '#EEF0EC'); sl.addColorStop(1, `rgba(${170 - d * 150},${178 - d * 150},${184 - d * 150},1)`); c.fillStyle = sl; c.beginPath(); c.moveTo(-32, 0); c.lineTo(32, 0); c.quadraticCurveTo(64, 160, 72, 330); c.lineTo(-52, 340); c.quadraticCurveTo(-50, 160, -32, 0); c.closePath(); c.fill(); c.strokeStyle = 'rgba(80,90,100,.25)'; c.lineWidth = 3; for (let f = 0; f < 3; f++) { c.beginPath(); c.moveTo(-10 + f * 14, 30); c.quadraticCurveTo(f * 20, 200, -20 + f * 34, 330); c.stroke(); } const hg = c.createLinearGradient(-16, 320, 16, 320); hg.addColorStop(0, '#9AA4A4'); hg.addColorStop(.5, '#CDD4D2'); hg.addColorStop(1, '#8A9494'); c.fillStyle = hg; c.beginPath(); c.ellipse(0, 350, 20, 36, 0, 0, 7); c.fill(); for (let f = 0; f < 4; f++) { c.save(); c.translate(-13 + f * 9, 380); c.rotate((f - 1.5) * .1 + Math.sin(lt * 3 + f) * .03); c.fillStyle = '#B4BCBE'; fillRR(c, -4, 0, 8, 84 + (f % 2) * 16, 4, '#B4BCBE'); fillRR(c, -3, 72 + (f % 2) * 16, 6, 14, 3, '#2A2E30'); c.restore(); } c.restore(); };
  const armsZ = [-1, 1].map(k => [k, k * sb]);
  if (!backV) { c.save(); c.translate(0, hd); c.scale(wf, 1); lloHairBack(c, lt, 620); c.restore(); }
  armsZ.filter(([, z]) => z < -.05).forEach(([k]) => arm(k));
  c.save(); c.scale(wf, 1);
  const dress = () => { c.beginPath(); c.moveTo(-96, -880 + sob); c.quadraticCurveTo(-150, -500, -270, 0); for (let k = 0; k <= 18; k++) { const xx = -270 + k * 30; c.lineTo(xx, Math.sin(xx * .05 + lt * 2.2) * 22 + (k % 2 ? 30 : 0)); } c.quadraticCurveTo(150, -500, 96, -880 + sob); c.closePath(); };
  const dg = c.createLinearGradient(0, -900, 0, 40); dg.addColorStop(0, '#F2F2EC'); dg.addColorStop(.6, '#D6DADA'); dg.addColorStop(1, 'rgba(200,210,220,0)'); c.fillStyle = dg; dress(); c.fill();
  c.save(); dress(); c.clip(); const cg = c.createLinearGradient(-280, 0, 280, 0); cg.addColorStop(0, 'rgba(20,28,40,.62)'); cg.addColorStop(.28, 'rgba(20,28,40,.12)'); cg.addColorStop(.62, 'rgba(255,255,255,.08)'); cg.addColorStop(.86, 'rgba(20,28,40,.25)'); cg.addColorStop(1, 'rgba(150,175,210,.45)'); c.fillStyle = cg; c.fillRect(-290, -1000, 580, 1060);
    for (let k = 0; k < 14; k++) { const ph = k / 14 * Math.PI * 2 + by, cz = Math.cos(ph); if (cz < .05) continue; const sx = Math.sin(ph); c.strokeStyle = `rgba(70,84,96,${.28 * cz})`; c.lineWidth = 4 + 5 * cz; c.beginPath(); c.moveTo(sx * 86, -850); c.quadraticCurveTo(sx * 150 + Math.sin(lt * 1.5 + k) * 8, -420, sx * 262 + Math.sin(lt * 2.2 + k) * 10, -10); c.stroke(); c.strokeStyle = `rgba(255,255,255,${.22 * cz})`; c.lineWidth = 3; c.beginPath(); c.moveTo(sx * 86 + 8, -850); c.quadraticCurveTo(sx * 150 + 10, -420, sx * 262 + 14, -10); c.stroke(); }
    c.strokeStyle = 'rgba(60,72,84,.45)'; c.lineWidth = 10; c.beginPath(); c.ellipse(0, -660, 118, 22, 0, .1, Math.PI - .1); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, -668, 118, 22, 0, .1, Math.PI - .1); c.stroke();
    c.fillStyle = 'rgba(70,90,100,.22)'; for (let k = 0; k < 5; k++) { c.beginPath(); c.ellipse(-180 + k * 90, -60 - hash(k) * 80, 40, 70, 0, 0, 7); c.fill(); } c.restore();
  c.fillStyle = 'rgba(240,244,248,.3)'; c.beginPath(); c.moveTo(-70, -1000); c.quadraticCurveTo(-200, -600, -180, -420); c.lineTo(180, -420); c.quadraticCurveTo(200, -600, 70, -1000); c.fill();
  c.restore();
  armsZ.filter(([, z]) => z >= -.05).forEach(([k]) => arm(k));
  if (backV) { c.save(); c.translate(0, hd); c.rotate((o.bow ?? .12) * cb); c.scale(wf, 1); lloHairBack(c, lt, 600); c.restore(); }
  c.save(); c.translate(0, hd); c.rotate((o.tilt ?? 0) + (o.bow ?? .12) * Math.max(0, Math.cos(hy)) * .6); lloHead3D(c, lt, hy, o); c.restore();
  if (o.drip) { for (let k = 0; k < 6; k++) { const dy = ((lt * 260 + k * 120) % 300); circ(c, -200 + k * 80, -40 + dy, 5, 'rgba(200,215,235,.7)'); } }
  c.restore(); }
function trajinera(c, x, y, s, lt, o = {}) { c.save(); c.translate(x, y + Math.sin(lt * 1.3 + x * .01) * 6); c.rotate(Math.sin(lt * .9 + x) * .015); const fl = o.flip ? -1 : 1; c.scale(s * fl, s); const hull = o.hull || '#1E4A6A', sd = o.seed || 0, cols = ['#D7263D', '#F4C24A', '#2A7AD8', '#3AC87A', '#E26A86', '#8A4AD8'], D = 54;
  if (o.refl !== false) { c.save(); for (let k = 0; k < 12; k++) { c.globalAlpha = .26 - k * .018; c.fillStyle = k < 4 ? hull : cols[(sd + k) % 6]; c.fillRect(-400 + Math.sin(lt * 2.2 + k * 1.3) * 14, 36 + k * 10, 800 - k * 20, 6); } c.restore(); }
  for (const px of [-300, 300]) { const g = c.createLinearGradient(px + D - 8, 0, px + D + 8, 0); g.addColorStop(0, '#A8A090'); g.addColorStop(1, '#D8D0BC'); c.fillStyle = g; c.fillRect(px + D - 7, -470 - D, 14, 400); }
  fillRR(c, -410 + D, -96 - D, 820, 16, 6, mixc(hull, '#000000', .3));
  quad(c, [[-430, -84], [430, -84], [410 + D, -90 - D], [-410 + D, -90 - D]], '#6A4A2C'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 2; for (let k = 1; k < 4; k++) { const t = k / 4; c.beginPath(); c.moveTo(-430 + t * (D + 20), -84 - t * D); c.lineTo(430 + t * (D - 20), -84 - t * D); c.stroke(); }
  if (!o.rider) { fillRR(c, -220 + D / 2, -150 - D / 2, 440, 22, 6, '#8A5A34'); fillRR(c, -200 + D / 2, -128 - D / 2, 12, 50, 3, '#5A3A1E'); fillRR(c, 190 + D / 2, -128 - D / 2, 12, 50, 3, '#5A3A1E'); for (let k = 0; k < 5; k++) circ(c, -120 + k * 60 + D / 2, -162 - D / 2, 10, k % 2 ? '#F49A1A' : '#F4B82A'); }
  if (o.rider) o.rider(c);
  for (const px of [-330, 330]) { const g = c.createLinearGradient(px - 10, 0, px + 10, 0); g.addColorStop(0, '#C8C0AC'); g.addColorStop(.5, '#F4EEDC'); g.addColorStop(1, '#9A927E'); c.fillStyle = g; c.fillRect(px - 10, -456, 20, 380); for (let k = 0; k < 7; k++) { c.fillStyle = cols[(k + sd) % 6]; c.fillRect(px - 10, -430 + k * 50, 20, 10); } }
  c.save(); c.translate(0, -110); quad(c, [[-390, -340], [390, -340], [390 + D, -340 - D], [-390 + D, -340 - D]], cols[(sd + 2) % 6]); c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 6; for (let k = 0; k < 8; k++) { const t = k / 8; c.beginPath(); c.moveTo(-390 + t * 780, -340); c.lineTo(-390 + t * 780 + D, -340 - D); c.stroke(); }
  fillRR(c, -392, -346, 784, 18, 4, mixc(cols[(sd + 2) % 6], '#000000', .35));
  c.save(); const ag = c.createLinearGradient(0, -470, 0, -330); ag.addColorStop(0, cols[sd % 6]); ag.addColorStop(1, mixc(cols[sd % 6], '#000000', .3)); c.fillStyle = ag; c.beginPath(); c.moveTo(-380, -330); c.lineTo(-380, -380); c.quadraticCurveTo(0, -500, 380, -380); c.lineTo(380, -330); c.closePath(); c.fill(); c.strokeStyle = '#F4C24A'; c.lineWidth = 8; c.stroke(); c.strokeStyle = '#FFFFFF'; c.lineWidth = 2; c.beginPath(); c.moveTo(-366, -342); c.lineTo(-366, -378); c.quadraticCurveTo(0, -484, 366, -378); c.lineTo(366, -342); c.closePath(); c.stroke();
  for (const fx of [-300, -230, 230, 300]) { for (let p = 0; p < 6; p++) { const an = p / 6 * 6.28; c.fillStyle = cols[(sd + 3 + (fx > 0 ? 1 : 0)) % 6]; c.beginPath(); c.ellipse(fx + Math.cos(an) * 12, -372 + Math.sin(an) * 12 - (Math.abs(fx) < 260 ? 18 : 0), 9, 6, an, 0, 7); c.fill(); } circ(c, fx, -372 - (Math.abs(fx) < 260 ? 18 : 0), 7, '#FFFFFF'); }
  c.scale(fl, 1); c.lineWidth = 8; c.strokeStyle = 'rgba(0,0,0,.55)'; c.font = `900 50px ${typeof FONT !== 'undefined' ? FONT : 'sans-serif'}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.strokeText(o.name || 'LUPITA', 0, -385); txt(c, o.name || 'LUPITA', 0, -385, 50, '#FFFFFF', 900); c.restore();
  if (o.lamps) for (const px of [-300, 300]) { c.strokeStyle = '#1A1A1A'; c.lineWidth = 2; c.beginPath(); c.moveTo(px, -330); c.lineTo(px, -280); c.stroke(); fillRR(c, px - 12, -282, 24, 34, 6, '#FFD27A'); const g = c.createRadialGradient(px, -264, 4, px, -264, 180); g.addColorStop(0, 'rgba(255,210,122,.5)'); g.addColorStop(1, 'rgba(255,210,122,0)'); c.fillStyle = g; c.fillRect(px - 180, -444, 360, 360); }
  c.restore();
  const hp = () => { c.beginPath(); c.moveTo(-450, -96); c.quadraticCurveTo(-420, 10, -320, 32); c.lineTo(320, 32); c.quadraticCurveTo(420, 10, 450, -96); c.closePath(); };
  const hg = c.createLinearGradient(0, -96, 0, 32); hg.addColorStop(0, mixc(hull, '#FFFFFF', .15)); hg.addColorStop(1, mixc(hull, '#000000', .45)); c.fillStyle = hg; hp(); c.fill();
  c.save(); hp(); c.clip(); c.strokeStyle = 'rgba(0,0,0,.28)'; c.lineWidth = 3; for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(-460, -96 + k * 30); c.lineTo(460, -96 + k * 30); c.stroke(); } c.fillStyle = '#F4C24A'; c.fillRect(-460, -92, 920, 12); c.fillStyle = '#D7263D'; c.fillRect(-460, -74, 920, 8); for (let k = 0; k < 9; k++) { const fx = -320 + k * 80; circ(c, fx, -40, 12, cols[(k + sd) % 6]); circ(c, fx, -40, 5, '#FFFFFF'); } const sg = c.createLinearGradient(-450, 0, 450, 0); sg.addColorStop(0, 'rgba(0,0,0,.45)'); sg.addColorStop(.2, 'rgba(0,0,0,0)'); sg.addColorStop(.8, 'rgba(0,0,0,0)'); sg.addColorStop(1, 'rgba(0,0,0,.4)'); c.fillStyle = sg; c.fillRect(-460, -100, 920, 140); c.restore();
  c.strokeStyle = 'rgba(255,240,200,.55)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-446, -97); c.lineTo(446, -97); c.stroke();
  c.strokeStyle = 'rgba(220,230,255,.35)'; c.lineWidth = 3; for (let k = 0; k < 3; k++) { const w = 300 + k * 90 + Math.sin(lt * 2 + k) * 20; c.beginPath(); c.ellipse(0, 40 + k * 6, w + 160, 10, 0, 0, Math.PI); c.stroke(); }
  c.restore(); }
function mixc(a, b, t) { const p = (h) => h[0] === '#' ? [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)) : h.match(/[\d.]+/g).slice(0, 3).map(Number); const A = p(a), B = p(b); t = Math.max(0, Math.min(1, t)); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * t)).join(',')})`; }
// ===== GŁOSÓWKA OD MAMY (leg43): blok, przedpokój, klatka, szpital – własne postacie i sceneria =====
const MAMAP = { kind: 'mama', cloth: '#2A3A5A', hair: '#6A3A22' }, MAMAS = { kind: 'mama', cloth: '#E8F0F2', hair: '#6A3A22' }, KUBAH = { kind: 'kuba', home: true, cloth: '#3A6A4A' }, OBCY = { kind: 'kierowca', cloth: '#16181E', skin: '#D8C8B8', hair: '#1A1A1E' }, POLI = { kind: 'policjant' };
function drzwiSkaj(c, lt, x, y, w, h, o = {}) { const kn = o.knock ? Math.sin(lt * 70) * o.knock * 4 : 0; c.save(); c.translate(kn, 0); fillRR(c, x - 24, y - 24, w + 48, h + 30, 4, '#E8E0D0'); fillRR(c, x, y, w, h, 6, '#5A3424'); const pg = c.createLinearGradient(x, 0, x + w, 0); pg.addColorStop(0, 'rgba(0,0,0,.25)'); pg.addColorStop(.5, 'rgba(255,255,255,.06)'); pg.addColorStop(1, 'rgba(0,0,0,.3)'); c.fillStyle = pg; c.fillRect(x, y, w, h);
  c.strokeStyle = 'rgba(20,10,6,.45)'; c.lineWidth = 3; for (let i = 0; i <= 6; i++) for (let j = 0; j <= 12; j++) { const bx = x + 30 + i * (w - 60) / 6, by = y + 40 + j * (h - 80) / 12; if ((i + j) % 2) continue; circ(c, bx, by, 7, '#C8A060'); circ(c, bx - 2, by - 2, 2.5, '#F4E0A0'); if (i < 6 && j < 12) { c.beginPath(); c.moveTo(bx, by); c.lineTo(bx + (w - 60) / 6, by + (h - 80) / 12); c.moveTo(bx + (w - 60) / 6 * 2, by); c.lineTo(bx + (w - 60) / 6, by + (h - 80) / 12); c.stroke(); } }
  const px = x + w / 2, py = y + h * .35; circ(c, px, py, 18, '#B89040'); circ(c, px, py, 9, o.peep ? '#FFE8A0' : '#1A1208'); if (o.peep) { const g = c.createRadialGradient(px, py, 2, px, py, 60); g.addColorStop(0, 'rgba(255,230,150,.6)'); g.addColorStop(1, 'rgba(255,230,150,0)'); c.fillStyle = g; c.fillRect(px - 60, py - 60, 120, 120); }
  fillRR(c, x + w - 78, y + h * .46, 46, 70, 8, '#C8A860'); circ(c, x + w - 55, y + h * .46 + 35, 9, '#2A2010'); fillRR(c, x + w - 78, y + h * .58, 46, 70, 8, '#C8A860'); fillRR(c, x + w - 60, y + h * .58 + 26, 8, 22, 3, '#2A2010');
  c.save(); c.translate(x + w - 56, y + h * .66); c.rotate((o.handle || 0) * .55 + (o.handle ? Math.sin(lt * 18) * .03 : 0)); fillRR(c, -14, -30, 28, 60, 8, '#D8B860'); fillRR(c, -120, -12, 120, 24, 12, '#E8C870'); c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(-112, -9, 100, 5); c.restore();
  const ch = o.chain ?? 1; c.strokeStyle = '#C8C8C0'; c.lineWidth = 6; c.beginPath(); if (ch) { c.moveTo(x + w + 18, y + h * .5); c.quadraticCurveTo(x + w - 20, y + h * .5 + 40, x + w - 90, y + h * .5 - 6); } else { c.moveTo(x + w + 18, y + h * .5); c.quadraticCurveTo(x + w + 30, y + h * .5 + 80, x + w + 14, y + h * .5 + 150); } c.stroke(); fillRR(c, x + w + 8, y + h * .5 - 14, 22, 28, 4, '#B8B8B0'); fillRR(c, x + w - 120, y + h * .5 - 16, 60, 18, 4, '#B8B8B0');
  txt(c, o.num || '24', px, y + 110, 40, '#D8B860', 900); c.restore(); }
function przedpokojM(c, lt, o = {}) { c.fillStyle = '#C8B48A'; c.fillRect(0, 0, W, 1560); for (let x = 0; x < W; x += 40) { c.fillStyle = (x / 40) % 2 ? 'rgba(120,90,50,.08)' : 'rgba(255,255,255,.05)'; c.fillRect(x, 0, 20, 1560); } for (let y = 60; y < 1500; y += 120) for (let x = 20; x < W; x += 80) circ(c, x + ((y / 120) % 2) * 40, y, 5, 'rgba(140,100,60,.25)');
  const fg = c.createLinearGradient(0, 1540, 0, H); fg.addColorStop(0, '#6A4A30'); fg.addColorStop(1, '#3A2818'); c.fillStyle = fg; c.fillRect(0, 1540, W, H - 1540); c.strokeStyle = 'rgba(0,0,0,.2)'; c.lineWidth = 2; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(540 + (k - 6) * 60, 1560); c.lineTo(540 + (k - 6) * 260, H); c.stroke(); } fillRR(c, 0, 1530, W, 20, 0, '#4A3020');
  const dx = 330, dy = 330, dw = 420, dh = 1210; if (o.under !== false) { const ug = c.createLinearGradient(0, 1534, 0, 1600); ug.addColorStop(0, o.corr === false ? 'rgba(0,0,0,0)' : 'rgba(255,220,150,.55)'); ug.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = ug; c.beginPath(); c.moveTo(dx, 1540); c.lineTo(dx + dw, 1540); c.lineTo(dx + dw + 120, 1640); c.lineTo(dx - 120, 1640); c.fill(); if (o.feet) { c.fillStyle = 'rgba(0,0,0,.75)'; for (const fx of [470, 600]) { c.beginPath(); c.moveTo(fx - 40, 1540); c.lineTo(fx + 40, 1540); c.lineTo(fx + 70, 1600); c.lineTo(fx - 70, 1600); c.fill(); } } }
  drzwiSkaj(c, lt, dx, dy, dw, dh, o);
  fillRR(c, 40, 560, 230, 24, 6, '#7A5A3A'); for (let k = 0; k < 4; k++) fillRR(c, 64 + k * 56, 584, 10, 30, 4, '#C8A060'); fillRR(c, 52, 600, 110, 560, 40, '#2E5AA8'); c.fillStyle = '#B03A2E'; fillRR(c, 100, 590, 40, 340, 16, '#B03A2E'); if (o.mamaCoat) fillRR(c, 160, 600, 100, 600, 40, '#2A3A5A');
  fillRR(c, 30, 1240, 280, 300, 10, '#8A6A48'); for (let k = 0; k < 2; k++) fillRR(c, 50, 1270 + k * 130, 240, 110, 6, '#9A7A58'); fillRR(c, 60, 1500, 90, 40, 14, '#2A2A30'); fillRR(c, 170, 1505, 80, 34, 12, '#6A3A2A');
  fillRR(c, 830, 460, 200, 420, 16, '#B8A070'); const mg = c.createLinearGradient(840, 470, 1020, 870); mg.addColorStop(0, '#4A5A6A'); mg.addColorStop(1, '#1A2028'); c.fillStyle = mg; c.fillRect(846, 476, 168, 388); c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.moveTo(860, 476); c.lineTo(920, 476); c.lineTo(860, 640); c.fill();
  fillRR(c, 880, 980, 110, 180, 12, '#E8E4D8'); fillRR(c, 900, 1000, 70, 46, 6, '#2A3A3A'); for (let k = 0; k < 6; k++) circ(c, 912 + (k % 3) * 22, 1080 + Math.floor(k / 3) * 26, 7, '#B8B4A8'); fillRR(c, 905, 1130, 60, 18, 6, '#8A8478'); fillRR(c, 790, 1060, 26, 40, 4, '#F2EEE4');
  if (o.lamp !== false) { circ(c, 540, 60, 70, '#F4E8C8'); const lg = c.createRadialGradient(540, 80, 30, 540, 600, 1300); lg.addColorStop(0, 'rgba(255,230,170,.3)'); lg.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
  if (o.kuba) o.kuba(c, lt);
  if (o.dark) { c.fillStyle = `rgba(4,6,14,${o.dark})`; c.fillRect(0, 0, W, H); if (o.under !== false && o.corr !== false) { const ug2 = c.createLinearGradient(0, 1534, 0, 1640); ug2.addColorStop(0, `rgba(255,220,150,${.5 * o.dark})`); ug2.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = ug2; c.fillRect(dx - 120, 1536, dw + 240, 110); } }
  if (o.front) o.front(c, lt); }
function klatkaM(c, lt, o = {}) { const fl = o.flick ? (hash(Math.floor(lt * 9)) > .7 ? .45 : 1) : 1, li = (o.light ?? 1) * fl;
  c.fillStyle = '#E8E0C8'; c.fillRect(0, 0, W, 1000); c.fillStyle = '#3A6A58'; c.fillRect(0, 1000, W, 640); c.fillStyle = '#2A4A3E'; c.fillRect(0, 990, W, 12); for (let k = 0; k < 18; k++) { c.fillStyle = 'rgba(0,0,0,.05)'; c.fillRect(hash(k) * W, 1000 + hash(k + 2) * 600, 60, 4); }
  c.fillStyle = '#8A8478'; c.beginPath(); c.moveTo(0, 1620); c.lineTo(W, 1620); c.lineTo(W, H); c.lineTo(0, H); c.fill(); for (let k = 0; k < 160; k++) circ(c, hash(k) * W, 1630 + hash(k + 7) * 290, 3 + hash(k + 1) * 4, ['#5A5650', '#A8A090', '#6A3A2A', '#2A2A2A'][k % 4]);
  const dop = clamp(o.doorOpen ?? 0); fillRR(c, 100, 540, 400, 1090, 4, '#E8E0D0'); if (dop > 0) { const ig = c.createLinearGradient(0, 560, 0, 1620); ig.addColorStop(0, '#E8C890'); ig.addColorStop(1, '#B89060'); c.fillStyle = ig; c.fillRect(120, 560, 360, 1060); if (o.inDoor) o.inDoor(c, lt); } c.save(); c.translate(120, 0); c.scale(1 - dop * .82, 1); drzwiSkaj(c, lt, 0, 560, 360, 1060, { num: '24', chain: 1 }); c.restore();
  fillRR(c, 820, 1060, 200, 70, 6, '#E8E4D8'); txt(c, '25', 920, 1095, 30, '#2A2A2A', 900);
  c.fillStyle = '#9A9488'; for (let k = 0; k < 9; k++) { const sx = 560 + k * 60, sy = 1620 - k * 80; c.fillStyle = k % 2 ? '#9A9488' : '#8A8478'; c.fillRect(sx, sy - 80, W - sx, 80); c.fillStyle = '#6A6458'; c.fillRect(sx, sy - 80, W - sx, 8); }
  c.strokeStyle = '#2A2A2E'; c.lineWidth = 8; c.beginPath(); c.moveTo(560, 1340); c.lineTo(1080, 640); c.stroke(); c.lineWidth = 4; for (let k = 0; k < 10; k++) { const bx = 580 + k * 56, by = 1312 - k * 75; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx, by + 280); c.stroke(); } c.strokeStyle = '#6A3A2A'; c.lineWidth = 14; c.beginPath(); c.moveTo(560, 1330); c.lineTo(1080, 630); c.stroke();
  if (o.lurk) { const a = clamp(o.lurk); c.save(); c.globalAlpha = a; toon(c, 930, 1150, .42, Object.assign({}, OBCY, { t: lt, expr: 'neutral', look: -1 })); const pg = c.createRadialGradient(905, 1000, 4, 905, 1000, 90); pg.addColorStop(0, 'rgba(160,200,255,.7)'); pg.addColorStop(1, 'rgba(160,200,255,0)'); c.fillStyle = pg; c.fillRect(815, 910, 180, 180); fillRR(c, 892, 1010, 26, 44, 4, '#BFE0FF'); c.restore(); }
  c.strokeStyle = '#3A3A3A'; c.lineWidth = 3; c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 120); c.stroke(); circ(c, 540, 150, 34, li > .5 ? '#FFF0C0' : '#5A5440'); c.strokeStyle = '#2A2A2A'; c.lineWidth = 3; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(510 + k * 15, 120); c.lineTo(510 + k * 15, 184); c.stroke(); }
  fillRR(c, 560, 900, 40, 56, 6, '#E8E4D8'); circ(c, 580, 928, 9, li > .5 ? '#FF9A3A' : '#FF6A1A');
  if (o.police) o.police(c, lt); if (o.mat) o.mat(c, lt); if (o.front) o.front(c, lt);
  c.fillStyle = `rgba(6,8,16,${clamp(.75 - li * .65 + (o.dark || 0))})`; c.fillRect(0, 0, W, H); if (li > .3) { const lg = c.createRadialGradient(540, 200, 20, 540, 700, 1300); lg.addColorStop(0, `rgba(255,235,180,${.25 * li})`); lg.addColorStop(1, 'rgba(255,235,180,0)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); } if (o.top) o.top(c, lt); }
function klatkaOut(c, lt, o = {}) { const li = o.light ?? 0; c.fillStyle = '#E8E0C8'; c.fillRect(0, 0, W, 980); c.fillStyle = '#3A6A58'; c.fillRect(0, 980, W, 700); c.fillStyle = '#8A8478'; c.fillRect(0, 1680, W, 300); drzwiSkaj(c, lt, 380, 420, 320, 1060, { num: '25', chain: 0 }); fillRR(c, 820, 860, 40, 56, 6, '#E8E4D8'); circ(c, 840, 888, 9, '#FF6A1A'); c.fillStyle = '#7A7468'; c.beginPath(); c.moveTo(0, 1100); c.lineTo(200, 1100); c.lineTo(260, 1680); c.lineTo(0, 1680); c.fill(); c.strokeStyle = '#6A3A2A'; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 1000); c.lineTo(230, 1300); c.stroke();
  if (o.who) o.who(c, lt); c.fillStyle = `rgba(4,6,12,${.85 - li * .6})`; c.fillRect(0, 0, W, H); if (o.glow) o.glow(c, lt); }
function wizjerView(c, lt, o = {}) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.save(); c.beginPath(); c.arc(540, 900, 450, 0, 7); c.clip(); c.translate(540, 900); c.scale(.62, .62); c.translate(-540, -960); klatkaOut(c, lt, o); c.restore(); const vg = c.createRadialGradient(540, 900, 150, 540, 900, 455); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(.75, 'rgba(0,0,0,.25)'); vg.addColorStop(1, 'rgba(0,0,0,.95)'); c.fillStyle = vg; c.beginPath(); c.arc(540, 900, 455, 0, 7); c.fill(); c.strokeStyle = 'rgba(200,170,90,.5)'; c.lineWidth = 14; c.beginPath(); c.arc(540, 900, 458, 0, 7); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 30; c.beginPath(); c.arc(540, 900, 380, 3.6, 4.4); c.stroke(); }
const obcyAtDoor = (ex, ph = 1, sc = 1.7) => (c, lt) => { c.save(); toon(c, 560, 2300, sc, Object.assign({}, OBCY, { t: lt, expr: ex, look: 0 })); c.restore(); if (ph) { const px = 520, py = 1420; fillRR(c, px - 70, py - 120, 140, 240, 18, '#0A0A0E'); fillRR(c, px - 60, py - 108, 120, 216, 12, '#BFE0FF'); for (let k = 0; k < 9; k++) fillRR(c, px - 48 + k * 11, py - 20 - Math.abs(Math.sin(lt * 9 + k)) * 40 * ph, 6, 40 + Math.abs(Math.sin(lt * 9 + k)) * 80 * ph, 3, '#3A8AD8'); } };
const obcyGlow = (s = 1) => (c, lt) => { const g = c.createRadialGradient(520, 1380, 20, 540, 1100, 700); g.addColorStop(0, `rgba(170,210,255,${.55 * s})`); g.addColorStop(.5, `rgba(120,160,220,${.2 * s})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(0, 300, W, 1600); c.restore(); };
function pokojNocny(c, lt, o = {}) { c.fillStyle = '#1E2A44'; c.fillRect(0, 0, W, 1500); const led = c.createLinearGradient(0, 0, 0, 120); led.addColorStop(0, 'rgba(170,80,255,.6)'); led.addColorStop(1, 'rgba(170,80,255,0)'); c.fillStyle = led; c.fillRect(0, 0, W, 140); fillRR(c, 0, 0, W, 12, 0, '#C890FF');
  fillRR(c, 380, 220, 360, 420, 6, '#E8E4D8'); c.save(); c.beginPath(); c.rect(396, 236, 328, 388); c.clip(); c.fillStyle = '#05070F'; c.fillRect(396, 236, 328, 388); c.fillStyle = '#20263A'; c.fillRect(420, 320, 300, 304); for (let r = 0; r < 7; r++) for (let k = 0; k < 7; k++) if (hash(r * 9 + k) > .55) fillRR(c, 430 + k * 41, 335 + r * 40, 26, 24, 2, hash(r + k) > .6 ? '#FFD890' : '#8AC8F0'); c.restore(); c.strokeStyle = '#E8E4D8'; c.lineWidth = 10; c.beginPath(); c.moveTo(560, 236); c.lineTo(560, 624); c.stroke();
  fillRR(c, 90, 280, 180, 250, 6, '#D7263D'); txt(c, 'GAME', 180, 380, 40, '#FFFFFF', 900); fillRR(c, 820, 300, 170, 230, 6, '#2A8A6A');
  c.fillStyle = '#3A2E40'; c.fillRect(0, 1500, W, 420); fillRR(c, 0, 1490, W, 14, 0, '#2A1E30');
  fillRR(c, 620, 1180, 460, 360, 30, '#2A3A6A'); fillRR(c, 640, 1140, 200, 80, 30, '#E8E4D8'); fillRR(c, 600, 1500, 480, 40, 6, '#4A3A2A');
  fillRR(c, 40, 1080, 520, 30, 6, '#6A4A2A'); fillRR(c, 60, 1110, 20, 400, 4, '#4A3020'); fillRR(c, 520, 1110, 20, 400, 4, '#4A3020'); fillRR(c, 120, 780, 380, 250, 14, '#0A0A0E'); if (o.screen !== false) { if (o.site && typeof siteScreen === 'function') siteScreen(c, 134, 794, 352, 222, lt); else { const sg = c.createLinearGradient(134, 794, 486, 1016); sg.addColorStop(0, '#3A2A6A'); sg.addColorStop(1, '#1A6A8A'); c.fillStyle = sg; c.fillRect(134, 794, 352, 222); for (let k = 0; k < 5; k++) fillRR(c, 160 + k * 60, 960 - hash(k + Math.floor(lt * 2)) * 80, 40, 20, 4, '#FFD23F'); } const mg = c.createRadialGradient(310, 900, 40, 310, 1000, 700); mg.addColorStop(0, 'rgba(120,140,255,.3)'); mg.addColorStop(1, 'rgba(120,140,255,0)'); c.fillStyle = mg; c.fillRect(0, 300, W, 1500); } fillRR(c, 290, 1030, 40, 50, 4, '#1A1A1E'); fillRR(c, 180, 1050, 220, 30, 8, '#1A1A1E');
  if (o.phone) { fillRR(c, 440, 1050, 60, 30, 6, o.phone > 0 ? '#BFE0FF' : '#1A1A1E'); if (o.phone > 0) { const pg = c.createRadialGradient(470, 1060, 4, 470, 1060, 160); pg.addColorStop(0, `rgba(190,224,255,${.6 * o.phone})`); pg.addColorStop(1, 'rgba(190,224,255,0)'); c.fillStyle = pg; c.fillRect(310, 900, 320, 320); } }
  fillRR(c, 560, 1380, 200, 50, 20, '#1A1A22'); fillRR(c, 640, 1430, 30, 120, 8, '#1A1A22'); if (o.kuba) o.kuba(c, lt);
  c.fillStyle = `rgba(5,8,22,${o.dim ?? .35})`; c.fillRect(0, 0, W, H); }
function dyzurka(c, lt, o = {}) { c.fillStyle = '#C8D8D0'; c.fillRect(0, 0, W, 1300); c.fillStyle = '#9AB4A8'; c.fillRect(0, 900, W, 400); for (let k = 0; k < 6; k++) { fillRR(c, k * 200 + 20, 120, 160, 30, 6, '#F4F8F0'); const g = c.createRadialGradient(k * 200 + 100, 150, 4, k * 200 + 100, 300, 300); g.addColorStop(0, 'rgba(240,255,250,.4)'); g.addColorStop(1, 'rgba(240,255,250,0)'); c.fillStyle = g; c.fillRect(k * 200 - 200, 100, 600, 500); }
  fillRR(c, 700, 300, 300, 560, 6, '#E8ECEA'); fillRR(c, 720, 320, 260, 520, 4, '#B8C8C4'); txt(c, 'ODDZIAŁ', 850, 380, 30, '#2A4A4A', 900); circ(c, 200, 330, 70, '#F4F4F0'); c.strokeStyle = '#2A2A2A'; c.lineWidth = 6; c.beginPath(); c.arc(200, 330, 70, 0, 7); c.stroke(); c.lineWidth = 5; c.beginPath(); c.moveTo(200, 330); c.lineTo(200 + Math.cos(-1.57 + 4 * .52) * 40, 330 + Math.sin(-1.57 + 4 * .52) * 40); c.moveTo(200, 330); c.lineTo(200 + Math.cos(-1.57 + 8.2 * .105) * 56, 330 + Math.sin(-1.57 + 8.2 * .105) * 56); c.stroke();
  if (o.mama) o.mama(c, lt);
  fillRR(c, 0, 1300, W, 620, 0, '#E8ECEA'); fillRR(c, 0, 1290, W, 30, 0, '#5A7A8A'); fillRR(c, 60, 1080, 300, 220, 10, '#1A1E22'); c.strokeStyle = '#3AF07A'; c.lineWidth = 4; c.beginPath(); for (let x = 0; x < 260; x += 4) { const ph = ((x + lt * 160) % 130); const y = ph > 60 && ph < 70 ? -60 : ph > 70 && ph < 76 ? 30 : 0; x ? c.lineTo(80 + x, 1190 + y) : c.moveTo(80 + x, 1190 + y); } c.stroke(); fillRR(c, 700, 1180, 200, 120, 6, '#F2F2EE'); fillRR(c, 720, 1160, 160, 30, 4, '#3A8AD8');
  c.fillStyle = 'rgba(20,40,40,.12)'; c.fillRect(0, 0, W, H); }
function chatUI(c, lt, o = {}) { c.fillStyle = '#05060A'; c.fillRect(0, 0, W, H); const x = 110, y = 140, w = 860, h = 1640; fillRR(c, x - 16, y - 16, w + 32, h + 32, 80, '#16181E'); c.save(); c.beginPath(); rr(c, x, y, w, h, 66); c.clip(); c.fillStyle = o.sms ? '#F2F2F6' : '#0E1016'; c.fillRect(x, y, w, h);
  fillRR(c, x, y, w, 200, 0, o.sms ? '#E4E4EA' : '#1A1C26'); circ(c, x + 110, y + 120, 46, o.sms ? '#8A8A9A' : '#D7263D'); txt(c, o.ini || 'M', x + 110, y + 122, 44, '#FFFFFF', 900); txt(c, o.title || 'Mama ❤️', x + 330, y + 104, 46, o.sms ? '#14161D' : '#FFFFFF', 900, 'left'); txt(c, o.sub || 'w pracy', x + 330, y + 156, 30, o.sms ? '#6A6A7A' : '#8A90A0', 700, 'left');
  let yy = y + 280; for (const m of (o.msgs || [])) { if (lt < (m.t0 || 0)) continue; const a = eout(clamp((lt - (m.t0 || 0)) / .3)); c.save(); c.globalAlpha = a; const me = m.me, bw = m.voice ? 560 : Math.min(640, 40 + m.text.length * 22), bh = m.voice ? 130 : 30 + Math.ceil(m.text.length * 22 / 600) * 54, bx = me ? x + w - 40 - bw : x + 40; const col = me ? (o.sms ? '#2A8AF0' : '#3A5AE8') : (o.sms ? '#E0E0E8' : '#262A36'); fillRR(c, bx, yy, bw, bh, 40, col);
    if (m.voice) { const play = m.play != null && lt > m.play, pr = play ? clamp((lt - m.play) / (m.len || 3)) : 0; circ(c, bx + 70, yy + 65, 40, '#FFFFFF'); c.fillStyle = col; if (play && pr < 1) { c.fillRect(bx + 56, yy + 46, 10, 38); c.fillRect(bx + 76, yy + 46, 10, 38); } else { c.beginPath(); c.moveTo(bx + 58, yy + 42); c.lineTo(bx + 92, yy + 65); c.lineTo(bx + 58, yy + 88); c.fill(); } for (let k = 0; k < 30; k++) { const hh = 14 + hash(k + (m.seed || 0)) * 54 * (play && pr < 1 ? (.6 + .4 * Math.abs(Math.sin(lt * 12 + k))) : 1); fillRR(c, bx + 130 + k * 12, yy + 65 - hh / 2, 7, hh, 3, k / 30 < pr ? '#FFFFFF' : 'rgba(255,255,255,.4)'); } txt(c, m.dur || '0:07', bx + bw - 60, yy + 65, 28, '#FFFFFF', 800); }
    else { c.font = '700 40px Inter, sans-serif'; c.fillStyle = me || !o.sms ? '#FFFFFF' : '#14161D'; c.textAlign = 'left'; c.textBaseline = 'top'; const words = m.text.split(' '); let line = '', ly = yy + 22; for (const wd of words) { const t2 = line ? line + ' ' + wd : wd; if (c.measureText(t2).width > bw - 60) { c.fillText(line, bx + 30, ly); line = wd; ly += 54; } else line = t2; } c.fillText(line, bx + 30, ly); }
    txt(c, m.time || '', me ? bx + bw - 10 : bx + 10, yy + bh + 26, 24, o.sms ? '#8A8A9A' : '#6A7080', 700, me ? 'right' : 'left'); c.restore(); yy += bh + 70; }
  if (o.typing && lt > o.typing) { fillRR(c, x + 40, yy, 160, 80, 40, o.sms ? '#E0E0E8' : '#262A36'); for (let k = 0; k < 3; k++) circ(c, x + 90 + k * 30, yy + 40 - Math.abs(Math.sin(lt * 6 + k)) * 10, 10, '#8A90A0'); }
  c.restore(); if (o.notif) { const a = eout(clamp((lt - o.notif.t0) / .3)); if (lt > o.notif.t0) { c.save(); c.translate(0, (1 - a) * -200); fillRR(c, 140, 170, 800, 160, 40, 'rgba(240,242,246,.97)'); circ(c, 220, 250, 40, '#2A8AF0'); txt(c, o.notif.title, 290, 220, 32, '#14161D', 900, 'left'); txt(c, o.notif.text, 290, 276, 32, '#3A3A4A', 700, 'left'); c.restore(); } } }
function telNaWycieraczce(c, lt, o = {}) { c.fillStyle = '#7A7468'; c.fillRect(0, 0, W, H); for (let k = 0; k < 220; k++) circ(c, hash(k) * W, hash(k + 7) * H, 3 + hash(k + 1) * 5, ['#5A5650', '#A8A090', '#6A3A2A', '#2A2A2A'][k % 4]); c.save(); c.translate(540, 1020); c.rotate(-.08); fillRR(c, -440, -330, 880, 660, 20, '#4A3A2A'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 6; for (let k = 0; k < 18; k++) { c.beginPath(); c.moveTo(-420 + k * 48, -310); c.lineTo(-420 + k * 48, 310); c.stroke(); } txt(c, 'WITAMY', 0, 230, 70, 'rgba(200,170,120,.5)', 900); c.rotate(.2); fillRR(c, -170, -300, 340, 560, 34, '#0A0A0E'); fillRR(c, -154, -284, 308, 528, 24, '#101828'); txt(c, 'DYKTAFON', 0, -220, 34, '#FFFFFF', 900); if (Math.sin(lt * 5) > -.3) circ(c, -60, -140, 14, '#FF2A30'); txt(c, '04:12', 20, -140, 44, '#FFFFFF', 900); for (let k = 0; k < 22; k++) { const hh = 10 + Math.abs(Math.sin(lt * 10 + k * .7)) * 90; fillRR(c, -130 + k * 12, -10 - hh / 2, 7, hh, 3, '#FF5A5A'); } fillRR(c, -130, 120, 260, 70, 16, '#1E2A40'); txt(c, 'kuba_glos.m4a', 0, 156, 28, '#BFE0FF', 800); c.restore(); const lg = c.createRadialGradient(540, 1000, 50, 540, 1000, 800); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(1, 'rgba(0,0,0,.7)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
function kartaGM(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#7AB8FF'; c.shadowBlur = 30; txt(c, 'GŁOS Z TELEFONU', 540, 310, 92, '#FFFFFF', 900); c.restore(); txt(c, 'podrobiony głos bliskiej osoby · może trafić do każdego', 540, 400, 28, '#9AC8F4', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); c.translate(160, 460); c.scale(760 / 1080, 760 / 1080); c.translate(0, -300); klatkaOut(c, lt, { light: .1, who: obcyAtDoor(lt > 2.4 ? 'grin' : 'neutral', 1, 1.5), glow: obcyGlow(1) }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2 && k < 4; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'BRZMI JAK: ktoś, kogo kochasz', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'CHCE: żebyś otworzył drzwi', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }
// ===== v2: zimowe osiedle domków, hol z matową szybą, wideodomofon, szpitalny korytarz =====
function snowfall(c, lt, n = 120, a = .8, y0 = 0, y1 = H) { c.save(); for (let k = 0; k < n; k++) { const sp = 40 + hash(k) * 80, x = (hash(k + 3) * W + Math.sin(lt * .8 + k) * 30 + lt * 12) % W, y = y0 + ((hash(k + 7) * (y1 - y0) + lt * sp) % (y1 - y0)), r = 2 + hash(k + 1) * 4; c.globalAlpha = a * (.4 + hash(k + 2) * .6); circ(c, x, y, r, '#F4F8FF'); } c.restore(); }
function garland(c, lt, x0, y0, x1, y1, n = 14, sag = 30) { c.strokeStyle = '#1A2A1A'; c.lineWidth = 4; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + sag * 2, x1, y1); c.stroke(); const cols = ['#FF3A3A', '#FFD23F', '#3AD07A', '#3A9AFF', '#FF8A2A']; for (let k = 0; k <= n; k++) { const t = k / n, x = (1 - t) * (1 - t) * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t * t * x1, y = (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * ((y0 + y1) / 2 + sag * 2) + t * t * y1, on = Math.sin(lt * 3 + k * 1.7) > -.4, col = cols[k % 5]; if (on) { const g = c.createRadialGradient(x, y + 8, 1, x, y + 8, 34); g.addColorStop(0, col + 'AA'); g.addColorStop(1, col + '00'); c.fillStyle = g; c.fillRect(x - 34, y - 26, 68, 68); } c.fillStyle = on ? col : '#3A3A3A'; c.beginPath(); c.ellipse(x, y + 8, 7, 11, 0, 0, 7); c.fill(); } }
function lamp(c, x, y, h, a = 1) { fillRR(c, x - 8, y - h, 16, h, 4, '#1E2028'); fillRR(c, x - 8, y - h, 90, 12, 4, '#1E2028'); fillRR(c, x + 56, y - h + 6, 50, 24, 8, '#2A2C34'); const g = c.createRadialGradient(x + 80, y - h + 40, 6, x + 80, y - h + 300, h * .9); g.addColorStop(0, `rgba(255,220,150,${.55 * a})`); g.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x + 60, y - h + 30); c.lineTo(x + 100, y - h + 30); c.lineTo(x + 340, y); c.lineTo(x - 180, y); c.fill(); circ(c, x + 80, y - h + 34, 12, '#FFF0C0'); }
function wreath(c, x, y, r) { for (let k = 0; k < 22; k++) { const a = k / 22 * 6.283; circ(c, x + Math.cos(a) * r, y + Math.sin(a) * r, r * .32, k % 2 ? '#1E5A32' : '#2A7A42'); } for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283 + .3; circ(c, x + Math.cos(a) * r, y + Math.sin(a) * r, r * .1, '#D7263D'); } c.fillStyle = '#D7263D'; c.beginPath(); c.moveTo(x, y + r); c.lineTo(x - r * .4, y + r * 1.5); c.lineTo(x, y + r * 1.2); c.lineTo(x + r * .4, y + r * 1.5); c.fill(); }
function nightSky(c, y1 = 1100) { const g = c.createLinearGradient(0, 0, 0, y1); g.addColorStop(0, '#060814'); g.addColorStop(1, '#232A44'); c.fillStyle = g; c.fillRect(0, 0, W, y1); for (let k = 0; k < 40; k++) circ(c, hash(k + 50) * W, hash(k + 60) * y1 * .6, 1.5, 'rgba(255,255,255,.5)'); circ(c, 860, 180, 50, '#E8ECF4'); const mg = c.createRadialGradient(860, 180, 40, 860, 180, 260); mg.addColorStop(0, 'rgba(200,210,240,.25)'); mg.addColorStop(1, 'rgba(200,210,240,0)'); c.fillStyle = mg; c.fillRect(600, 0, 480, 450); }
function domekBg(c, x, y, w, h, lt, k) { c.fillStyle = '#1A1E2C'; c.fillRect(x, y - h, w, h); c.fillStyle = '#E8EEF8'; c.beginPath(); c.moveTo(x - 20, y - h); c.lineTo(x + w / 2, y - h - h * .55); c.lineTo(x + w + 20, y - h); c.fill(); c.fillStyle = '#2A2E3E'; c.beginPath(); c.moveTo(x - 6, y - h + 6); c.lineTo(x + w / 2, y - h - h * .5); c.lineTo(x + w + 6, y - h + 6); c.fill(); c.fillStyle = '#DCE4F0'; c.fillRect(x - 20, y - h - 6, w + 40, 12); for (let i = 0; i < 2; i++) { const on = hash(k * 7 + i) > .3; fillRR(c, x + w * (.15 + i * .45), y - h * .7, w * .28, h * .32, 3, on ? '#F4C870' : '#141826'); if (on) { const g = c.createRadialGradient(x + w * (.29 + i * .45), y - h * .55, 4, x + w * (.29 + i * .45), y - h * .55, w * .5); g.addColorStop(0, 'rgba(255,200,120,.3)'); g.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g; c.fillRect(x - w * .3, y - h * 1.2, w * 1.6, h * 1.4); } } garland(c, lt + k, x - 10, y - h - 4, x + w + 10, y - h - 4, 10, 8); }
function ganek(c, lt, o = {}) { nightSky(c, 1200); for (let k = 0; k < 4; k++) domekBg(c, 560 + k * 170, 1180, 130, 150, lt, k); for (let k = 0; k < 5; k++) swierk(c, 600 + k * 120 + hash(k) * 40, 1200, 220 + hash(k + 3) * 120, '#0E1A16', .5);
  const sg = c.createLinearGradient(0, 1150, 0, H); sg.addColorStop(0, '#9AA8C4'); sg.addColorStop(1, '#D8E0F0'); c.fillStyle = sg; c.fillRect(0, 1150, W, H - 1150); c.strokeStyle = '#2A2E3A'; c.lineWidth = 6; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(640 + k * 40, 1310); c.lineTo(640 + k * 40, 1230); c.stroke(); } c.beginPath(); c.moveTo(620, 1250); c.lineTo(W, 1250); c.moveTo(620, 1290); c.lineTo(W, 1290); c.stroke(); c.fillStyle = '#E8EEF8'; for (let k = 0; k < 12; k++) c.fillRect(634 + k * 40, 1224, 14, 8);
  lamp(c, 980, 1330, 520, 1); if (o.prints) { c.fillStyle = 'rgba(70,80,110,.5)'; for (let k = 0; k < 12; k++) { const t = k / 11; c.beginPath(); c.ellipse(1000 - t * 420 + (k % 2) * 30, 1300 + t * 420, 14 + t * 10, 7 + t * 5, -.3, 0, 7); c.fill(); } }
  if (o.lurk) { c.save(); c.globalAlpha = clamp(o.lurk); toon(c, 860, 1240, .26, Object.assign({}, OBCY, { t: lt, expr: 'neutral', look: -1 })); const pg = c.createRadialGradient(845, 1140, 2, 845, 1140, 60); pg.addColorStop(0, 'rgba(170,210,255,.9)'); pg.addColorStop(1, 'rgba(170,210,255,0)'); c.fillStyle = pg; c.fillRect(785, 1080, 120, 120); c.restore(); }
  if (o.police) o.police(c, lt);
  c.fillStyle = '#6A4A3A'; c.fillRect(0, 0, 640, 1660); for (let y = 0; y < 1660; y += 46) for (let x = (y / 46) % 2 ? -40 : 0; x < 640; x += 80) { c.fillStyle = hash(x * 3 + y) > .5 ? '#7A5544' : '#6A4636'; c.fillRect(x + 2, y + 2, 76, 42); }
  const dop = clamp(o.doorOpen ?? 0); fillRR(c, 130, 600, 420, 1060, 6, '#E8E4DC'); const ig = c.createLinearGradient(0, 620, 0, 1640); ig.addColorStop(0, '#F0D49A'); ig.addColorStop(1, '#B89060'); c.fillStyle = ig; c.fillRect(150, 620, 380, 1040); if (dop > 0 && o.inDoor) o.inDoor(c, lt); c.save(); c.translate(150, 0); c.scale(1 - dop * .8, 1); fillRR(c, 0, 620, 380, 1040, 4, '#2A4A3A'); for (const [yy, hh] of [[660, 360], [1060, 280], [1380, 240]]) { c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 6; rr(c, 40, yy, 300, hh, 6); c.stroke(); } fillRR(c, 150, 680, 80, 300, 6, 'rgba(230,240,255,.55)'); wreath(c, 190, 820, 70); fillRR(c, 300, 1140, 26, 70, 6, '#D8B860'); c.restore();
  fillRR(c, 100, 560, 480, 40, 4, '#E8E4DC'); garland(c, lt, 80, 540, 600, 540, 12, 14); circ(c, 610, 720, 26, '#FFE8B0'); const lg = c.createRadialGradient(610, 720, 10, 500, 1300, 900); lg.addColorStop(0, 'rgba(255,220,150,.45)'); lg.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = lg; c.fillRect(0, 300, W, 1620);
  fillRR(c, 0, 1640, 760, 60, 0, '#8A8A90'); fillRR(c, 0, 1700, 820, 60, 0, '#7A7A80'); fillRR(c, 0, 1760, 880, 160, 0, '#6A6A70'); c.fillStyle = '#F4F8FF'; c.fillRect(0, 1636, 760, 10); c.fillRect(0, 1696, 820, 10); c.fillRect(0, 1756, 880, 10);
  if (o.mat) o.mat(c, lt); if (o.front) o.front(c, lt); snowfall(c, lt, 110, .85); if (o.top) o.top(c, lt); const vg = c.createRadialGradient(540, 1000, 500, 540, 1000, 1300); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,10,.55)'); c.fillStyle = vg; c.fillRect(0, 0, W, H); }
function salon(c, lt, o = {}) { c.fillStyle = '#5A3A3A'; c.fillRect(0, 0, W, 1460); for (let x = 0; x < W; x += 60) { c.fillStyle = 'rgba(255,220,180,.05)'; c.fillRect(x, 0, 24, 1460); } for (let y = 40; y < 1400; y += 90) for (let x = 30; x < W; x += 90) { c.fillStyle = 'rgba(255,210,160,.08)'; c.beginPath(); c.moveTo(x, y - 14); c.lineTo(x + 10, y); c.lineTo(x, y + 14); c.lineTo(x - 10, y); c.fill(); }
  fillRR(c, 600, 260, 420, 620, 8, '#E8E4DC'); c.save(); c.beginPath(); c.rect(620, 280, 380, 580); c.clip(); nightSky(c, 860); c.save(); c.translate(560, 0); for (let k = 0; k < 3; k++) domekBg(c, 80 + k * 150, 780, 110, 130, lt, k + 5); c.restore(); c.fillStyle = '#C8D4E8'; c.fillRect(620, 770, 380, 100); lamp(c, 900, 800, 330, 1); if (o.inWindow) { c.globalAlpha = clamp(o.inWindow); toon(c, 760, 800, .2, Object.assign({}, OBCY, { t: lt, expr: 'neutral' })); circ(c, 750, 720, 14, 'rgba(190,224,255,.9)'); c.globalAlpha = 1; } snowfall(c, lt, 40, .8, 280, 870); c.restore(); c.fillStyle = '#E8E4DC'; c.fillRect(806, 280, 8, 580); c.fillRect(620, 560, 380, 8); fillRR(c, 580, 870, 460, 24, 4, '#E8E4DC'); fillRR(c, 620, 900, 380, 140, 6, '#D8D8D8'); c.strokeStyle = '#B0B0B0'; c.lineWidth = 6; for (let k = 0; k < 12; k++) { c.beginPath(); c.moveTo(640 + k * 30, 910); c.lineTo(640 + k * 30, 1030); c.stroke(); }
  for (let k = 0; k < 7; k++) { const w = 60 + k * 34, y = 360 + k * 110; c.fillStyle = k % 2 ? '#1E5A32' : '#256A3A'; c.beginPath(); c.moveTo(250, y - 40); c.lineTo(250 - w, y + 90); c.lineTo(250 + w, y + 90); c.fill(); } fillRR(c, 230, 1130, 40, 70, 4, '#5A3A22'); fillRR(c, 170, 1190, 160, 90, 10, '#B8303A'); c.fillStyle = '#FFD23F'; c.beginPath(); for (let k = 0; k < 10; k++) { const a = k / 10 * 6.283 - 1.57, r = k % 2 ? 18 : 42; c.lineTo(250 + Math.cos(a) * r, 320 + Math.sin(a) * r); } c.fill(); const cols = ['#FF3A3A', '#FFD23F', '#3AD07A', '#3A9AFF']; for (let k = 0; k < 40; k++) { const t = hash(k + 11), yy = 380 + t * 760, w = 60 + (yy - 360) / 110 * 34, xx = 250 + (hash(k + 13) - .5) * w * 1.6, on = Math.sin(lt * 2.4 + k) > -.2; if (on) { const g = c.createRadialGradient(xx, yy, 1, xx, yy, 30); g.addColorStop(0, cols[k % 4] + '99'); g.addColorStop(1, cols[k % 4] + '00'); c.fillStyle = g; c.fillRect(xx - 30, yy - 30, 60, 60); } circ(c, xx, yy, 7, on ? cols[k % 4] : '#3A3A3A'); } for (let k = 0; k < 8; k++) circ(c, 250 + (hash(k + 30) - .5) * 220, 600 + hash(k + 31) * 480, 14, ['#D7263D', '#E8B13A', '#C8C8D8'][k % 3]); fillRR(c, 120, 1240, 110, 80, 6, '#3A6AB8'); fillRR(c, 260, 1250, 90, 70, 6, '#D8B040'); c.fillStyle = '#D7263D'; c.fillRect(160, 1240, 16, 80);
  circ(c, 470, 300, 60, '#F4F0E4'); c.strokeStyle = '#3A2A1E'; c.lineWidth = 6; c.beginPath(); c.arc(470, 300, 60, 0, 7); c.stroke(); const tm = (o.time || '23:41').split(':').map(Number); c.lineWidth = 6; c.beginPath(); c.moveTo(470, 300); c.lineTo(470 + Math.cos(-1.57 + (tm[0] % 12 + tm[1] / 60) * .5236) * 32, 300 + Math.sin(-1.57 + (tm[0] % 12 + tm[1] / 60) * .5236) * 32); c.moveTo(470, 300); c.lineTo(470 + Math.cos(-1.57 + tm[1] * .1047) * 48, 300 + Math.sin(-1.57 + tm[1] * .1047) * 48); c.stroke();
  fillRR(c, 380, 520, 160, 120, 4, '#C8A060'); fillRR(c, 392, 532, 136, 96, 2, '#5A7A9A'); c.fillStyle = '#E8D8B0'; c.beginPath(); c.moveTo(400, 620); c.lineTo(450, 560); c.lineTo(500, 620); c.fill();
  c.fillStyle = '#3A2420'; c.fillRect(0, 1460, W, 460); fillRR(c, 0, 1450, W, 14, 0, '#2A1A16'); c.save(); c.translate(540, 1720); c.scale(1, .35); circ(c, 0, 0, 520, '#8A2A2A'); circ(c, 0, 0, 440, '#C8A060'); circ(c, 0, 0, 360, '#8A2A2A'); for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283; circ(c, Math.cos(a) * 400, Math.sin(a) * 400, 22, '#2A4A6A'); } circ(c, 0, 0, 120, '#2A4A6A'); c.restore();
  fillRR(c, 380, 1080, 300, 190, 10, '#0A0A0E'); if (typeof siteScreen === 'function') siteScreen(c, 392, 1092, 276, 166, lt); fillRR(c, 360, 1270, 340, 180, 8, '#6A4A2A'); fillRR(c, 380, 1300, 140, 120, 4, '#5A3A1E'); fillRR(c, 540, 1300, 140, 120, 4, '#5A3A1E');
  if (o.kuba) o.kuba(c, lt); fillRR(c, 700, 1240, 380, 260, 40, '#3A5A8A'); fillRR(c, 720, 1180, 340, 120, 40, '#4A6A9A'); fillRR(c, 760, 1200, 110, 90, 24, '#E8B13A'); fillRR(c, 700, 1490, 380, 30, 6, '#2A1A10');
  circ(c, 1030, 1060, 80, '#E8C890'); fillRR(c, 1022, 1140, 16, 320, 4, '#3A2A1E'); const lg = c.createRadialGradient(1030, 1100, 20, 900, 1300, 700); lg.addColorStop(0, 'rgba(255,200,120,.4)'); lg.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = lg; c.fillRect(0, 300, W, 1620);
  c.fillStyle = `rgba(6,8,22,${o.dim ?? .3})`; c.fillRect(0, 0, W, H); if (o.phone) { const pg = c.createRadialGradient(o.phone[0], o.phone[1], 4, o.phone[0], o.phone[1], 220); pg.addColorStop(0, 'rgba(190,224,255,.5)'); pg.addColorStop(1, 'rgba(190,224,255,0)'); c.fillStyle = pg; c.fillRect(o.phone[0] - 220, o.phone[1] - 220, 440, 440); } }
function hol(c, lt, o = {}) { const kn = o.knock ? Math.sin(lt * 70) * o.knock * 4 : 0; c.fillStyle = '#D8D0C0'; c.fillRect(0, 0, W, 1520); for (let y = 0; y < 1520; y += 8) { c.fillStyle = 'rgba(0,0,0,.015)'; c.fillRect(0, y, W, 3); } fillRR(c, 0, 1100, W, 420, 0, '#B8A890'); fillRR(c, 0, 1090, W, 16, 0, '#8A7A60');
  for (let y = 1520; y < H; y += 80) for (let x = 0; x < W; x += 80) { c.fillStyle = ((x + y) / 80) % 2 ? '#2A2A30' : '#E8E4DC'; c.fillRect(x, y, 80, 80); } const fg = c.createLinearGradient(0, 1520, 0, H); fg.addColorStop(0, 'rgba(0,0,0,.3)'); fg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = fg; c.fillRect(0, 1520, W, 400); fillRR(c, 370, 1560, 340, 160, 10, '#8A2A2A'); c.strokeStyle = '#E8B13A'; c.lineWidth = 4; rr(c, 385, 1572, 310, 136, 8); c.stroke();
  const dx = 340, dy = 380, dw = 400, dh = 1150; fillRR(c, dx - 30, dy - 30, dw + 60, dh + 40, 6, '#F2EEE6'); c.save(); c.translate(kn, 0); fillRR(c, dx, dy, dw, dh, 4, '#F6F4EE'); c.strokeStyle = 'rgba(0,0,0,.12)'; c.lineWidth = 5; rr(c, dx + 40, dy + 760, dw - 80, 340, 4); c.stroke();
  const gx = dx + 70, gy = dy + 60, gw = dw - 140, gh = 620; c.save(); c.beginPath(); c.rect(gx, gy, gw, gh); c.clip(); const og = c.createLinearGradient(0, gy, 0, gy + gh); og.addColorStop(0, o.porch === false ? '#1A2030' : '#C8B890'); og.addColorStop(1, o.porch === false ? '#0A0E18' : '#8A8070'); c.fillStyle = og; c.fillRect(gx, gy, gw, gh);
  if (o.sil) { c.globalAlpha = clamp(o.sil) * .9; c.fillStyle = '#1A1A22'; c.beginPath(); c.ellipse(gx + gw / 2 + Math.sin(lt * .7) * 6, gy + 190, 70, 86, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(gx + gw / 2 - 150, gy + gh); c.quadraticCurveTo(gx + gw / 2 - 140, gy + 290, gx + gw / 2, gy + 280); c.quadraticCurveTo(gx + gw / 2 + 140, gy + 290, gx + gw / 2 + 150, gy + gh); c.fill(); if (o.silPhone) { const pg = c.createRadialGradient(gx + gw / 2 + 60, gy + 330, 4, gx + gw / 2 + 60, gy + 330, 110); pg.addColorStop(0, 'rgba(190,224,255,.95)'); pg.addColorStop(1, 'rgba(190,224,255,0)'); c.fillStyle = pg; c.fillRect(gx, gy + 200, gw, 260); } c.globalAlpha = 1; }
  for (let k = 0; k < 260; k++) { c.fillStyle = `rgba(255,255,255,${.08 + hash(k) * .1})`; c.fillRect(gx + hash(k + 1) * gw, gy + hash(k + 2) * gh, 10, 10); } c.fillStyle = 'rgba(255,255,255,.18)'; c.fillRect(gx, gy, gw, gh); c.restore(); c.strokeStyle = '#B8B0A0'; c.lineWidth = 8; c.strokeRect(gx, gy, gw, gh); wreath(c, dx + dw / 2, dy + 810, 80);
  fillRR(c, dx + dw - 70, dy + 700, 30, 120, 6, '#C8C8C8'); c.save(); c.translate(dx + dw - 55, dy + 740); c.rotate((o.handle || 0) * .55 + (o.handle ? Math.sin(lt * 18) * .03 : 0)); fillRR(c, -110, -10, 110, 20, 10, '#E0E0E0'); c.fillStyle = 'rgba(255,255,255,.5)'; c.fillRect(-100, -7, 90, 4); c.restore(); circ(c, dx + dw - 55, dy + 640, 14, '#C8C8C8'); fillRR(c, dx + dw - 60, dy + 634, 10, 14, 2, '#2A2A2A');
  c.strokeStyle = '#C8C8C0'; c.lineWidth = 6; c.beginPath(); c.moveTo(dx + dw + 22, dy + 560); c.quadraticCurveTo(dx + dw - 20, dy + 600 + (o.handle ? 0 : 40), dx + dw - 90, dy + 552); c.stroke(); fillRR(c, dx + dw + 10, dy + 546, 22, 28, 4, '#B8B8B0'); fillRR(c, dx + dw - 120, dy + 540, 60, 18, 4, '#B8B8B0'); c.restore();
  if (o.under !== false) { const ug = c.createLinearGradient(0, dy + dh, 0, dy + dh + 60); ug.addColorStop(0, 'rgba(255,220,150,.4)'); ug.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = ug; c.fillRect(dx, dy + dh, dw, 60); }
  fillRR(c, 40, 520, 250, 26, 6, '#4A3A2A'); for (let k = 0; k < 4; k++) fillRR(c, 64 + k * 60, 546, 10, 30, 4, '#C8A060'); fillRR(c, 52, 560, 110, 560, 40, '#2E5AA8'); fillRR(c, 168, 570, 90, 300, 30, '#C8A040'); if (o.keys) o.keys(c, lt); fillRR(c, 30, 1300, 280, 220, 10, '#6A5A48'); fillRR(c, 50, 1330, 240, 70, 6, '#7A6A58'); fillRR(c, 60, 1450, 90, 50, 16, '#2A2A30'); fillRR(c, 170, 1455, 100, 46, 14, '#8A3A3A'); fillRR(c, 40, 180, 240, 300, 12, '#C8A060'); const mg = c.createLinearGradient(52, 192, 268, 468); mg.addColorStop(0, '#6A7A8A'); mg.addColorStop(1, '#2A3038'); c.fillStyle = mg; c.fillRect(52, 192, 216, 276);
  fillRR(c, 840, 760, 170, 250, 14, '#2A2A30'); const on = o.domofon ? 1 : 0; fillRR(c, 856, 780, 138, 110, 6, on ? '#3A5A7A' : '#101418'); if (on) { c.save(); c.beginPath(); c.rect(856, 780, 138, 110); c.clip(); c.fillStyle = '#2A3A50'; c.fillRect(856, 780, 138, 110); toon(c, 925, 990, .22, Object.assign({}, OBCY, { t: lt, expr: 'neutral' })); c.restore(); } for (let k = 0; k < 3; k++) circ(c, 880 + k * 46, 930, 14, '#4A4A52'); circ(c, 925, 975, 10, on ? '#3AF07A' : '#2A4A2A'); fillRR(c, 860, 1080, 50, 80, 6, '#F2EEE6');
  c.fillStyle = '#8A7058'; for (let k = 0; k < 8; k++) { c.fillRect(1080 - (k + 1) * 30, 1520 - k * 120, (k + 1) * 30, 18); } c.strokeStyle = '#4A3A2A'; c.lineWidth = 10; c.beginPath(); c.moveTo(1080, 560); c.lineTo(840, 1460); c.stroke();
  if (o.lamp !== false) { fillRR(c, 500, 0, 80, 40, 6, '#E8E4DC'); circ(c, 540, 60, 50, '#FFF4D8'); const lg = c.createRadialGradient(540, 80, 20, 540, 700, 1300); lg.addColorStop(0, 'rgba(255,230,170,.28)'); lg.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
  if (o.kuba) o.kuba(c, lt); if (o.dark) { c.fillStyle = `rgba(4,6,14,${o.dark})`; c.fillRect(0, 0, W, H); if (o.sil && o.silPhone) { const pg = c.createRadialGradient(gx + gw / 2 + 60, gy + 330, 4, gx + gw / 2 + 60, gy + 330, 160); pg.addColorStop(0, `rgba(190,224,255,${.5 * o.dark})`); pg.addColorStop(1, 'rgba(190,224,255,0)'); c.fillStyle = pg; c.fillRect(gx - 60, gy + 170, gw + 120, 320); } if (o.domofon) { c.fillStyle = `rgba(120,180,255,${.25 * o.dark})`; c.fillRect(840, 760, 170, 250); } }
  if (o.front) o.front(c, lt); }
function domofonView(c, lt, o = {}) { c.fillStyle = '#C8C0B0'; c.fillRect(0, 0, W, H); fillRR(c, 90, 240, 900, 1420, 50, '#1E1E24'); fillRR(c, 110, 260, 860, 1380, 40, '#2A2A30'); const x = 150, y = 320, w = 780, h = 900; c.save(); c.beginPath(); rr(c, x, y, w, h, 16); c.clip(); c.translate(x + w / 2, y + h / 2); const s = w / 1080 * 1.3; c.scale(s, s); c.translate(-540, -1100); c.save(); c.translate(540, 1100); c.scale(1.08, 1.08); c.translate(-540, -1100); nightSky(c, 1200); for (let k = 0; k < 4; k++) domekBg(c, 60 + k * 260, 1180, 200, 180, lt, k + 2); c.fillStyle = '#9AA8C4'; c.fillRect(0, 1160, W, 800); lamp(c, 900, 1300, 520, .8); toon(c, 540, 2050 + (o.close || 0) * 200, 1.25 + (o.close || 0) * .4, Object.assign({}, OBCY, { t: lt, expr: o.grin ? 'grin' : 'neutral', look: 0 })); const px = 640, py = 1460; c.save(); c.translate(px, py); c.rotate(-.2); fillRR(c, -70, -120, 140, 240, 18, '#0A0A0E'); fillRR(c, -60, -108, 120, 216, 12, '#BFE0FF'); for (let k = 0; k < 9; k++) { const hh = 30 + Math.abs(Math.sin(lt * 9 + k)) * 90; fillRR(c, -48 + k * 11, -hh / 2, 6, hh, 3, '#3A8AD8'); } c.restore(); const pg = c.createRadialGradient(px, py, 20, px, py - 100, 420); pg.addColorStop(0, 'rgba(170,210,255,.5)'); pg.addColorStop(1, 'rgba(170,210,255,0)'); c.fillStyle = pg; c.fillRect(0, 900, W, 1000); snowfall(c, lt, 80, .8, 500, 1900); c.restore(); c.restore();
  c.save(); c.beginPath(); rr(c, x, y, w, h, 16); c.clip(); c.fillStyle = 'rgba(40,90,140,.22)'; c.fillRect(x, y, w, h); for (let k = 0; k < h; k += 4) { c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(x, y + k, w, 2); } const vg = c.createRadialGradient(x + w / 2, y + h / 2, 200, x + w / 2, y + h / 2, 640); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.75)'); c.fillStyle = vg; c.fillRect(x, y, w, h); txt(c, 'KAMERA · WEJŚCIE', x + 30, y + 46, 32, '#E8F0FF', 900, 'left'); txt(c, '23:4' + (lt > 3 ? 4 : 3) + ':' + String(Math.floor(lt * 7) % 60).padStart(2, '0'), x + w - 30, y + 46, 32, '#E8F0FF', 900, 'right'); if (Math.sin(lt * 5) > 0) circ(c, x + w - 270, y + 46, 10, '#FF2A30'); c.restore();
  for (let k = 0; k < 3; k++) { circ(c, 330 + k * 210, 1360, 60, '#3A3A42'); } txt(c, '🔔', 330, 1362, 44, '#FFFFFF', 900); txt(c, '🔑', 540, 1362, 44, '#FFFFFF', 900); txt(c, '✕', 750, 1362, 48, '#FFFFFF', 900); txt(c, 'OTWÓRZ', 540, 1460, 36, '#8A8A92', 900); circ(c, 540, 1560, 12, '#3AF07A'); }
function telSnieg(c, lt) { c.fillStyle = '#C8D4E8'; c.fillRect(0, 0, W, H); for (let k = 0; k < 300; k++) circ(c, hash(k) * W, hash(k + 7) * H, 3 + hash(k + 1) * 6, `rgba(255,255,255,${.3 + hash(k + 2) * .5})`); c.fillStyle = 'rgba(70,80,110,.4)'; for (let k = 0; k < 6; k++) { c.beginPath(); c.ellipse(840 + (k % 2) * 80, 1900 - k * 260, 50, 100, .2, 0, 7); c.fill(); } c.save(); c.translate(540, 1020); c.rotate(-.08); fillRR(c, -440, -330, 880, 660, 20, '#3A2A2A'); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 6; for (let k = 0; k < 18; k++) { c.beginPath(); c.moveTo(-420 + k * 48, -310); c.lineTo(-420 + k * 48, 310); c.stroke(); } txt(c, 'WESOŁYCH ŚWIĄT', 0, 250, 54, 'rgba(230,200,140,.6)', 900); for (let k = 0; k < 40; k++) circ(c, (hash(k + 90) - .5) * 860, (hash(k + 91) - .5) * 640, 4 + hash(k) * 6, 'rgba(255,255,255,.7)'); c.rotate(.2); fillRR(c, -170, -300, 340, 560, 34, '#0A0A0E'); fillRR(c, -154, -284, 308, 528, 24, '#101828'); txt(c, 'DYKTAFON', 0, -220, 34, '#FFFFFF', 900); if (Math.sin(lt * 5) > -.3) circ(c, -60, -140, 14, '#FF2A30'); txt(c, '04:12', 20, -140, 44, '#FFFFFF', 900); for (let k = 0; k < 22; k++) { const hh = 10 + Math.abs(Math.sin(lt * 10 + k * .7)) * 90; fillRR(c, -130 + k * 12, -10 - hh / 2, 7, hh, 3, '#FF5A5A'); } fillRR(c, -130, 120, 260, 70, 16, '#1E2A40'); txt(c, 'kuba_glos.m4a', 0, 156, 28, '#BFE0FF', 800); c.restore(); snowfall(c, lt, 80, .9); const lg = c.createRadialGradient(540, 1000, 50, 540, 1000, 800); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(1, 'rgba(0,0,20,.6)'); c.fillStyle = lg; c.fillRect(0, 0, W, H); }
function szpitalKor(c, lt, o = {}) { const vx = 540, vy = 860; c.fillStyle = '#B8CCC8'; c.fillRect(0, 0, W, H); c.fillStyle = '#D8E4E0'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(vx + 160, vy - 260); c.lineTo(vx - 160, vy - 260); c.fill(); c.fillStyle = '#8AA8A4'; c.beginPath(); c.moveTo(0, H); c.lineTo(W, H); c.lineTo(vx + 160, vy + 200); c.lineTo(vx - 160, vy + 200); c.fill(); const fl = c.createLinearGradient(0, vy + 200, 0, H); fl.addColorStop(0, 'rgba(255,255,255,.0)'); fl.addColorStop(1, 'rgba(255,255,255,.2)'); c.fillStyle = fl; c.fillRect(0, vy + 200, W, H);
  c.fillStyle = '#A8C0BC'; c.beginPath(); c.moveTo(0, 0); c.lineTo(vx - 160, vy - 260); c.lineTo(vx - 160, vy + 200); c.lineTo(0, H); c.fill(); c.fillStyle = '#9AB4B0'; c.beginPath(); c.moveTo(W, 0); c.lineTo(vx + 160, vy - 260); c.lineTo(vx + 160, vy + 200); c.lineTo(W, H); c.fill(); c.strokeStyle = '#5A8A9A'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 1300); c.lineTo(vx - 160, vy + 60); c.moveTo(W, 1300); c.lineTo(vx + 160, vy + 60); c.stroke();
  for (let k = 0; k < 5; k++) { const t = Math.pow(.62, k), x0 = vx - 160 - (vx - 160) * t, yT = vy - 260 - (vy - 260) * t * .8, yB = vy + 200 + (H - vy - 200) * t * .6; const on = !(o.flick && k === (Math.floor(lt * 3) % 5) && hash(Math.floor(lt * 11)) > .4); fillRR(c, vx - 140 * (1 + t * 3), yT + 10 + t * 30, 280 * (1 + t * 3), 18 + t * 20, 4, on ? '#F4FFFC' : '#5A6A68'); if (on) { const g = c.createRadialGradient(vx, yT + 40 + t * 40, 10, vx, yT + 200 + t * 300, 300 + t * 600); g.addColorStop(0, 'rgba(240,255,250,.25)'); g.addColorStop(1, 'rgba(240,255,250,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); } if (k > 0 && k < 4) { const dw = 120 * t * 2, dh = 520 * t * 1.6; fillRR(c, x0 + 30 * t, yB - dh - 20 * t, dw, dh, 4, '#6A9AAA'); fillRR(c, W - x0 - 30 * t - dw, yB - dh - 20 * t, dw, dh, 4, '#6A9AAA'); } }
  const ex = vx - 150, ey = vy - 240, ew = 300, eh = 440; fillRR(c, ex, ey, ew, eh, 4, '#7AA4B0'); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(ex + ew / 2 - 2, ey, 4, eh); for (const sx of [-1, 1]) { const cx = ex + ew / 2 + sx * 75, cy = ey + 150; circ(c, cx, cy, 52, '#3A4A50'); circ(c, cx, cy, 44, '#0A1014'); if (o.face && sx === 1) { c.save(); c.beginPath(); c.arc(cx, cy, 44, 0, 7); c.clip(); c.globalAlpha = clamp(o.face); c.translate(cx, cy + 30); c.scale(.17, .17); toonHead(c, Object.assign({}, OBCY, { expr: 'grin', t: lt, look: 0 }), toonPal(OBCY)); c.restore(); const g = c.createRadialGradient(cx, cy, 4, cx, cy, 100); g.addColorStop(0, `rgba(170,210,255,${.4 * clamp(o.face)})`); g.addColorStop(1, 'rgba(170,210,255,0)'); c.fillStyle = g; c.fillRect(cx - 100, cy - 100, 200, 200); } } fillRR(c, ex + 40, ey - 70, ew - 80, 50, 6, '#2A8A5A'); txt(c, 'ODDZIAŁ', ex + ew / 2, ey - 44, 26, '#FFFFFF', 900); fillRR(c, ex + 20, ey + 270, 40, 70, 4, '#C8C8C8'); fillRR(c, ex + ew - 60, ey + 270, 40, 70, 4, '#C8C8C8');
  c.save(); c.translate(150, 600); c.scale(.6, .6); circ(c, 0, 0, 70, '#F4F4F0'); c.strokeStyle = '#2A2A2A'; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 70, 0, 7); c.stroke(); c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(-1.57 + 3.02 * .5236) * 38, Math.sin(-1.57 + 3.02 * .5236) * 38); c.moveTo(0, 0); c.lineTo(Math.cos(-1.57 + 1 * .1047) * 56, Math.sin(-1.57 + 1 * .1047) * 56); c.stroke(); c.restore();
  fillRR(c, 820, 1080, 120, 260, 30, '#E8ECEA'); fillRR(c, 850, 1340, 60, 40, 6, '#8A8A8A'); circ(c, 860, 1390, 14, '#2A2A2A'); circ(c, 900, 1390, 14, '#2A2A2A');
  if (o.mama) o.mama(c, lt); fillRR(c, 0, 1360, W, 560, 0, '#E8ECEA'); fillRR(c, 0, 1340, W, 34, 0, '#3A7A8A'); fillRR(c, 60, 1130, 300, 220, 10, '#1A1E22'); c.strokeStyle = '#3AF07A'; c.lineWidth = 4; c.beginPath(); for (let x = 0; x < 260; x += 4) { const ph = ((x + lt * 160) % 130); const yy = ph > 60 && ph < 70 ? -60 : ph > 70 && ph < 76 ? 30 : 0; x ? c.lineTo(80 + x, 1240 + yy) : c.moveTo(80 + x, 1240 + yy); } c.stroke(); fillRR(c, 720, 1250, 220, 100, 6, '#F2F2EE'); fillRR(c, 740, 1230, 180, 30, 4, '#3A8AD8'); fillRR(c, 420, 1280, 160, 60, 10, '#D7263D'); txt(c, 'DYŻURKA', 540, 1460, 40, '#5A7A8A', 900);
  c.fillStyle = `rgba(10,20,30,${o.dim ?? .25})`; c.fillRect(0, 0, W, H); }
function kartaGM(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * 40);
  txt(c, 'TO JEST…', 540, 200, 56, '#C9CDD2', 900); c.save(); c.shadowColor = '#7AB8FF'; c.shadowBlur = 30; txt(c, 'GŁOS Z TELEFONU', 540, 310, 92, '#FFFFFF', 900); c.restore(); txt(c, 'podrobiony głos bliskiej osoby · może trafić do każdego', 540, 400, 28, '#9AC8F4', 800);
  fillRR(c, 150, 450, 780, 780, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, 150, 450, 780, 780, 20); c.stroke(); c.save(); c.beginPath(); rr(c, 160, 460, 760, 760, 16); c.clip(); c.translate(160, 460); c.scale(760 / 1080, 760 / 1080); c.translate(0, -290); domofonView(c, lt, { grin: lt > 2.4 }); c.restore();
  txt(c, 'POZIOM ZAGROŻENIA', 540, 1290, 34, '#C9CDD2', 900); for (let k = 0; k < 5; k++) { const on = lt > .6 + k * .2 && k < 4; fillRR(c, 300 + k * 100, 1326, 84, 40, 8, on ? '#D7263D' : '#2A2D36'); }
  txt(c, 'BRZMI JAK: ktoś, kogo kochasz', 540, 1420, 30, '#FFFFFF', 800); txt(c, 'CHCE: żebyś otworzył drzwi', 540, 1468, 30, '#FFFFFF', 800); c.restore(); }

// --- sceny ---
const SCN = [['karta', 4.8], ['wyjscie', 5.4], ['haslo', 5.6], ['gra', 4.6], ['glos1', 5.8], ['pukanie', 5.2], ['klucze', 4.6], ['glos2', 5.4], ['klamka', 5.0], ['wizjer', 6.0], ['pytanie', 5.4], ['cisza', 4.6], ['split', 6.2], ['policja', 5.0], ['klatka', 5.6], ['dyktafon', 5.4], ['szpital', 5.2], ['glos3', 5.6], ['zwrot', 6.8], ['ciemnosc', 1.6], ['epilog', 7.0], ['end', 5.0]];
const TSK = {}; { let t = 0; for (const [n, d] of SCN) { TSK[n] = { start: +t.toFixed(2), end: +(t + d).toFixed(2) }; t += d; } }
const SC = (name, o) => scene(Object.assign({ name }, TSK[name], o));
const camTo = (px, py, z0, z1, d) => (lt) => { const z = z0 + (z1 - z0) * eout(clamp(lt / d)); return { z, x: -(px - 540) * (z - 1), y: -(py - 960) * (z - 1) }; };
const kubaT = (ex, x = 880, y = 1900, s = .62, lk = -1, extra = {}) => (c, lt) => toon(c, x, y, s, Object.assign({}, KUBAH, { t: lt, expr: ex, look: lk }, extra));
const kubaPhoneGlow = (c, x, y, a = 1) => { const g = c.createRadialGradient(x, y, 4, x, y, 240); g.addColorStop(0, `rgba(190,224,255,${.5 * a})`); g.addColorStop(1, 'rgba(190,224,255,0)'); c.fillStyle = g; c.fillRect(x - 240, y - 240, 480, 480); fillRR(c, x - 26, y - 44, 52, 88, 8, '#0A0A0E'); fillRR(c, x - 21, y - 38, 42, 76, 5, '#BFE0FF'); };
const voiceMsgs1 = [{ voice: 1, dur: '0:04', t0: .6, play: 1.4, len: 3.2, seed: 1, time: '23:41' }];
SC('karta', { draw(c, lt) { kartaGM(c, lt); } });
SC('wyjscie', { cam: Zm(1.0, .012), draw(c, lt) { ganek(c, lt, { doorOpen: .9, inDoor: (cc, l) => toon(cc, 330, 1650, .62, Object.assign({}, KUBAH, { t: l, expr: 'neutral', look: 1 })), front: (cc, l) => toon(cc, 640, 1990, .9, Object.assign({}, MAMAP, { t: l, expr: l < 2.4 ? 'smile' : 'neutral', look: -1, talk: l > .4 && l < 4.6 })) }); }, post(c, lt) { band(c, lt, '23:00 · MAMA NA NOCNY DYŻUR', .3, 300, '#14161D'); if (lt > 2.2) band(c, lt, 'MAMA: „NIKOMU NIE OTWIERAJ.”', 2.2, 420, '#2E5A2A'); if (lt > 3.6) band(c, lt, '„MAM KLUCZE.”', 3.6, 540, '#2E5A2A'); } });
SC('haslo', { cam: camTo(700, 1250, 1.0, 1.12, 5.4), draw(c, lt) { ganek(c, lt, { doorOpen: .9, lurk: clamp((lt - 2.6) / 1.6) * .8, inDoor: (cc, l) => toon(cc, 330, 1650, .62, Object.assign({}, KUBAH, { t: l, expr: 'smile', look: 1 })), front: (cc, l) => toon(cc, 640, 1990, .9, Object.assign({}, MAMAP, { t: l, expr: 'smile', look: -1, talk: l > .3 && l < 3.4 })) }); }, post(c, lt) { band(c, lt, '„A GDYBY KTOŚ DZWONIŁ…”', .3, 300, '#2E5A2A'); if (lt > 1.8) band(c, lt, '„NASZE HASŁO TO: BUREK.”', 1.8, 420, '#D7263D'); } });
SC('gra', { cam: Zm(1.0, .015), draw(c, lt) { salon(c, lt, { time: '23:41', phone: lt > 3.4 ? [560, 1420] : null, kuba: (cc, l) => toon(cc, 560, 1760, .62, Object.assign({}, KUBAH, { t: l, expr: lt > 3.4 ? 'neutral' : 'smile', look: lt > 3.4 ? 0 : 1 })) }); }, post(c, lt) { band(c, lt, '23:41 · SAM W DOMU', .3, 300, '#14161D'); if (lt > 3.4) band(c, lt, 'TELEFON ZAWIBROWAŁ', 3.4, 420, '#14161D'); } });
SC('glos1', { cam: camTo(540, 520, 1.0, 1.08, 5), draw(c, lt) { chatUI(c, lt, { msgs: voiceMsgs1 }); }, post(c, lt) { band(c, lt, 'GŁOSÓWKA OD MAMY', .2, 1150, '#14161D'); if (lt > 1.4) band(c, lt, '„KUBA, OTWÓRZ…', 1.4, 1270, '#2E5A2A'); if (lt > 2.8) band(c, lt, '…ZAPOMNIAŁAM KLUCZY.”', 2.8, 1390, '#2E5A2A'); } });
SC('pukanie', { cam: (lt) => ({ z: 1.02, x: lt > .6 && lt < 2.6 ? Math.sin(lt * 50) * 3 : 0 }), draw(c, lt) { const kn = lt > .6 && lt < 2.6 ? clamp(1 - Math.abs(((lt * 2.4) % 1) - .15) * 4) : 0; hol(c, lt, { knock: kn, sil: clamp((lt - .2) / 1.2), dark: .35, kuba: kubaT('fear', 900, 1960, .66, -1) }); }, post(c, lt) { band(c, lt, 'PUK. PUK. PUK.', .6, 300, '#D7263D'); if (lt > 2.8) band(c, lt, 'ZA SZYBĄ STAŁ CIEŃ', 2.8, 420, '#14161D'); if (lt > 3.0) target(c, lt, 540, 640, 300, 420, 'CIEŃ', 3.0); } });
SC('klucze', { cam: camTo(160, 600, 1.0, 1.7, 2.4), draw(c, lt) { hol(c, lt, { dark: .35, sil: 1, kuba: kubaT('fear', 900, 1960, .66, -1), keys: (cc, l) => { if (l > 1.2) { const a = clamp((l - 1.2) / .4); cc.save(); cc.globalAlpha = a; fillRR(cc, 96, 640, 100, 30, 8, '#D7263D'); txt(cc, 'MAMA', 146, 656, 20, '#FFFFFF', 900); for (let k = 0; k < 2; k++) { cc.strokeStyle = '#4A4A4A'; cc.lineWidth = 4; cc.beginPath(); cc.arc(124 + k * 44, 690, 10, 0, 7); cc.stroke(); } txt(cc, 'PUSTO', 146, 730, 22, '#FFFFFF', 900); cc.restore(); } } }); }, post(c, lt) { band(c, lt, 'ALE…', .3, 300, '#14161D'); if (lt > 1.8) band(c, lt, 'MAMA ZABRAŁA KLUCZE', 1.8, 420, '#D7263D'); if (lt > 2.2) target(c, lt, 146, 680, 160, 140, 'HACZYK', 2.2); } });
SC('glos2', { cam: Zm(1.0, .01), draw(c, lt) { chatUI(c, lt, { msgs: voiceMsgs1.concat([{ me: 1, text: 'Przecież masz klucze?', t0: .3, time: '23:42' }, { voice: 1, dur: '0:03', t0: 2.0, play: 2.4, len: 2.6, seed: 7, time: '23:42' }]), typing: lt < 2.0 ? 1.0 : null }); }, post(c, lt) { if (lt > 2.4) band(c, lt, '„ZGUBIŁAM. SZYBKO, ZIMNO MI.”', 2.4, 1420, '#2E5A2A'); } });
SC('klamka', { cam: camTo(640, 1110, 1.0, 1.8, 1.4), draw(c, lt) { const h = lt > 1.4 ? clamp(Math.abs(Math.sin((lt - 1.4) * 4))) : 0; hol(c, lt, { dark: .3, handle: h, sil: 1 }); }, post(c, lt) { if (lt > 1.4) band(c, lt, 'KLAMKA SIĘ RUSZYŁA', 1.4, 300, '#D7263D'); if (lt > 3.0) band(c, lt, 'ŁAŃCUCH SIĘ NAPIĄŁ', 3.0, 420, '#14161D'); } });
SC('wizjer', { cam: (lt) => ({ z: 1.0 + clamp(lt / 5) * .12 }), draw(c, lt) { domofonView(c, lt, { grin: lt > 3.6, close: clamp((lt - 3.6) / 1.6) }); }, post(c, lt) { band(c, lt, 'WŁĄCZYŁEM KAMERĘ DOMOFONU', .3, 160, '#14161D'); if (lt > 2.2) band(c, lt, 'TO NIE BYŁA MAMA', 2.2, 1300, '#D7263D'); if (lt > 3.2) band(c, lt, 'TELEFON GRAŁ JEJ GŁOSEM', 3.2, 1420, '#14161D'); if (lt > 2.6) target(c, lt, 640, 920, 180, 230, 'TELEFON', 2.6); } });
SC('pytanie', { cam: P(1.05, 5), draw(c, lt) { toonClose(c, lt, 'kuba', lt < 3 ? 'fear' : 'shock', Object.assign({}, KUBAH, { look: -1, scene: (cc, l) => hol(cc, l, { dark: .5, sil: 1, silPhone: true }), n: .25, t: lt, talk: lt > .4 && lt < 2.6, tears: lt > 3 })); }, post(c, lt) { band(c, lt, 'ZAPYTAŁEM PRZEZ DRZWI:', .3, 300, '#14161D'); if (lt > 1.2) band(c, lt, '„MAMO… JAKIE JEST NASZE HASŁO?”', 1.2, 420, '#D7263D'); } });
SC('cisza', { cam: camTo(540, 700, 1.0, 1.3, 4.4), draw(c, lt) { hol(c, lt, { dark: .55, sil: lt < 2.6 ? 1 : clamp(1 - (lt - 2.6) / 1.0), silPhone: lt < 2.0, porch: lt < 3.4 }); }, post(c, lt) { band(c, lt, 'CISZA.', .4, 300, '#14161D'); if (lt > 2.6) band(c, lt, 'CIEŃ ODSZEDŁ OD DRZWI', 2.6, 420, '#14161D'); } });
SC('split', { draw(c, lt) { c.save(); c.beginPath(); c.rect(0, 0, W, 952); c.clip(); c.translate(0, -420); szpitalKor(c, lt, { mama: (cc, l) => { toon(cc, 540, 1440, .62, Object.assign({}, MAMAS, { t: l, expr: l < 1.6 ? 'neutral' : 'shock', look: 1, talk: l > 1.8 && l < 4.8 })); kubaPhoneGlow(cc, 690, 1000, .8); } }); c.restore(); c.save(); c.beginPath(); c.rect(0, 968, W, 952); c.clip(); c.translate(-140, 260); hol(c, lt, { dark: .6, porch: false, kuba: (cc, l) => { toon(cc, 700, 1700, .95, Object.assign({}, KUBAH, { t: l, expr: 'fear', look: 1, tears: l > 3 })); kubaPhoneGlow(cc, 840, 1220, 1); } }); c.restore(); fillRR(c, 0, 952, W, 16, 0, '#0A0A0E'); }, post(c, lt) { band(c, lt, 'ZADZWONIŁEM DO MAMY', .3, 120, '#14161D'); if (lt > 1.8) band(c, lt, '„KUBA? JESTEM W SZPITALU.”', 1.8, 800, '#2E5A2A'); if (lt > 3.4) band(c, lt, '„NIC CI NIE WYSYŁAŁAM.”', 3.4, 1040, '#D7263D'); } });
SC('policja', { cam: Zm(1.0, .02), draw(c, lt) { hol(c, lt, { dark: .65, porch: false, lamp: false, kuba: (cc, l) => { toon(cc, 900, 1960, .66, Object.assign({}, KUBAH, { t: l, expr: 'fear', look: -1 })); kubaPhoneGlow(cc, 900, 1540, 1); } }); if (lt > 3.2) { c.save(); c.globalAlpha = .7 * clamp((lt - 3.2) / .6); policeLights(c, lt, 410, 260); c.restore(); } }, post(c, lt) { band(c, lt, 'ZADZWONIŁEM NA 112', .3, 300, '#D7263D'); if (lt > 3.2) band(c, lt, 'PO 6 MINUTACH: POLICJA', 3.2, 420, '#14161D'); } });
SC('klatka', { cam: camTo(600, 1500, 1.0, 1.2, 5), draw(c, lt) { ganek(c, lt, { doorOpen: .7, prints: true, inDoor: (cc, l) => toon(cc, 330, 1650, .62, Object.assign({}, KUBAH, { t: l, expr: 'fear', look: 1 })), police: (cc, l) => { cc.save(); cc.globalAlpha = .8; policeLights(cc, l, 640, 440); cc.restore(); }, front: (cc, l) => toon(cc, 1010, 1990, .8, Object.assign({}, POLI, { t: l, expr: 'neutral', look: -1 })), mat: (cc, l) => { fillRR(cc, 160, 1610, 360, 60, 8, '#3A2A2A'); fillRR(cc, 300, 1618, 60, 36, 6, '#0A0A0E'); if (Math.sin(l * 5) > -.3) circ(cc, 330, 1636, 7, '#FF2A30'); } }); }, post(c, lt) { band(c, lt, 'NIKOGO NIE BYŁO.', .3, 300, '#14161D'); if (lt > 2.4) band(c, lt, 'TYLKO TELEFON NA WYCIERACZCE', 2.4, 420, '#D7263D'); if (lt > 2.8) target(c, lt, 330, 1636, 170, 120, 'NAGRYWA', 2.8); if (lt > 3.8) target(c, lt, 760, 1480, 280, 220, 'ŚLADY', 3.8); } });
SC('dyktafon', { cam: camTo(540, 900, 1.0, 1.18, 5), draw(c, lt) { telSnieg(c, lt); }, post(c, lt) { band(c, lt, 'DYKTAFON. NAGRYWAŁ OD 4 MINUT.', .3, 300, '#14161D'); if (lt > 2.4) band(c, lt, 'NAGRYWAŁ… MÓJ GŁOS', 2.4, 420, '#D7263D'); } });
SC('szpital', { cam: Zm(1.0, .015), draw(c, lt) { szpitalKor(c, lt, { dim: .35, mama: (cc, l) => { toon(cc, 540, 1440, .62, Object.assign({}, MAMAS, { t: l, expr: l < 2.6 ? 'tired' : 'fear', look: 1 })); if (l > 2.4) kubaPhoneGlow(cc, 690, 1000, 1); } }); }, post(c, lt) { band(c, lt, '3:01 · SZPITAL', .3, 300, '#14161D'); if (lt > 1.0) band(c, lt, 'MAMA SAMA NA DYŻURZE', 1.0, 420, '#14161D'); if (lt > 2.4) band(c, lt, 'GŁOSÓWKA OD KUBY', 2.4, 540, '#D7263D'); } });
SC('glos3', { cam: camTo(540, 520, 1.0, 1.08, 5), draw(c, lt) { chatUI(c, lt, { title: 'Kuba 💙', ini: 'K', sub: 'online', msgs: [{ voice: 1, dur: '0:04', t0: .4, play: 1.0, len: 3.4, seed: 4, time: '3:01' }] }); }, post(c, lt) { band(c, lt, 'MÓJ GŁOS.', .2, 1150, '#14161D'); if (lt > 1.2) band(c, lt, '„MAMO, OTWÓRZ…', 1.2, 1270, '#D7263D'); if (lt > 2.8) band(c, lt, '…JESTEM POD DRZWIAMI.”', 2.8, 1390, '#D7263D'); } });
SC('zwrot', { cam: (lt) => (lt < 3.6 ? camTo(615, 760, 1.0, 1.25, 3.6)(lt) : (() => { const z = 1.25 + clamp((lt - 3.6) / .5) * .9; return { z, x: -(615 - 540) * (z - 1) + Math.sin(lt * 35) * (lt < 4.4 ? 6 : 0), y: -(770 - 960) * (z - 1) }; })()), draw(c, lt) { szpitalKor(c, lt, { flick: lt > 2.0, dim: lt > 3.6 ? .45 : .3, face: lt > 3.6 ? clamp((lt - 3.6) / .4) : 0, mama: (cc, l) => toon(cc, 540, 1440, .62, Object.assign({}, MAMAS, { t: l, expr: l < 3.6 ? 'fear' : 'shock', look: 0, talk: l > .6 && l < 2.4, tears: l > 3.6 })) }); }, post(c, lt) { band(c, lt, 'KTOŚ ZAPUKAŁ W DRZWI ODDZIAŁU', .3, 300, '#14161D'); if (lt > 1.0) band(c, lt, 'MAMA: „JAKIE JEST NASZE HASŁO?”', 1.0, 420, '#2E5A2A'); if (lt > 3.6) band(c, lt, '„…BUREK.”', 3.6, 1440, '#D7263D'); } });
SC('ciemnosc', { draw(c, lt) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); }, post(c, lt) { joltFlash(c, lt, [.05]); } });
SC('epilog', { draw(c, lt) { c.fillStyle = '#0B0C10'; c.fillRect(0, 0, W, H); const p = eout(clamp(lt / .5)); c.save(); c.globalAlpha = p; fillRR(c, 110, 600, 860, 700, 20, '#14161D'); c.strokeStyle = '#E8B13A'; c.lineWidth = 5; rr(c, 110, 600, 860, 700, 20); c.stroke(); txt(c, 'Mówi się, że…', 540, 700, 54, '#E8B13A', 900); ['wystarczą mu', 'trzy sekundy twojego głosu.', 'Potem dzwoni do tych,', 'których kochasz…', 'i prosi, żeby', 'otworzyli drzwi.'].forEach((l, i) => { if (lt > .5 + i * .8) txt(c, l, 540, 800 + i * 74, 44, i > 3 ? '#FFD27A' : '#FFFFFF', 800); }); c.restore(); } });
SC('end', { draw(c, lt) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); if (lt < 3.0) { const a = clamp(lt / .6) * clamp((3.0 - lt) / .4); c.save(); c.globalAlpha = a; toonClose(c, lt, 'kierowca', 'grin', Object.assign({}, OBCY, { look: 0, scene: (cc) => { cc.fillStyle = '#000'; cc.fillRect(0, 0, W, H); }, n: .1, t: lt })); obcyGlow(1)(c, lt); c.restore(); } if (lt > 3.0) { const p = eout(clamp((lt - 3.0) / .5)); c.save(); c.globalAlpha = p; txt(c, 'OBSERWUJ,', 540, 820, 80, '#FFD23F', 900); txt(c, 'ŻEBY POZNAĆ', 540, 920, 64, '#FFFFFF', 900); txt(c, 'NASTĘPNĄ LEGENDĘ', 540, 1010, 64, '#FFFFFF', 900); c.restore(); } } });
EP.cues = (add) => { const T = (n, d = 0) => TSK[n].start + d; [[T('haslo', 1.8), 'hit'], [T('gra', 3.4), 'buzz'], [T('glos1', 1.4), 'click'], [T('pukanie', 2.8), 'hit'], [T('klucze', 1.8), 'stab'], [T('glos2', 2.4), 'click'], [T('klamka', 1.4), 'hit'], [T('wizjer', 2.2), 'stab'], [T('pytanie', 1.2), 'hit'], [T('split', 3.4), 'stab'], [T('klatka', 2.4), 'hit'], [T('dyktafon', 2.4), 'stab'], [T('szpital', 2.4), 'buzz'], [T('glos3', 1.2), 'stab'], [T('zwrot', 3.6), 'jolt']].forEach(([t, k]) => add(+t.toFixed(2), k)); };
EP.bioAt = TSK['klamka'].start + .3; EP.bioY = 560;
