// Podstawowe narzędzia silnika: czas, matematyka, napisy, efekty. Klatka = renderFrame(t), płótno 1080×1920.
'use strict';
const LAND = !!window.LAND; // 16:9 (YouTube): <odc>/format.js ustawia window.LAND = true
const W = LAND ? 1920 : 1080, H = LAND ? 1080 : 1920, FPS = 30;
let DUR = 60;
const FONT = 'Inter';

// ---------- narzędzia ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const prog = (t, a, b) => clamp((t - a) / (b - a));
const eio = t => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const eout = t => 1 - Math.pow(1 - t, 3);
const back = t => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const mv = (t, a, b, v0, v1, e = eio) => lerp(v0, v1, e(prog(t, a, b)));

function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function fillRR(c, x, y, w, h, r, col) { rr(c, x, y, w, h, r); c.fillStyle = col; c.fill(); }
function circ(c, x, y, r, col) { c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fillStyle = col; c.fill(); }
function ell(c, x, y, rx, ry, col) { c.beginPath(); c.ellipse(x, y, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); c.fillStyle = col; c.fill(); }
function font(c, size, weight = 800) { c.font = `${weight} ${size}px ${FONT}`; }
function txt(c, s, x, y, size, col, weight = 800, align = 'center') {
  font(c, size, weight); c.fillStyle = col; c.textAlign = align; c.textBaseline = 'middle'; c.fillText(s, x, y);
}

// ---------- napisy / etykiety ----------
const LSTYLE = {
  dark: ['rgba(14,16,21,0.92)', '#FFFFFF'],
  red: ['#D7263D', '#FFFFFF'],
  yellow: ['#F5C542', '#14161B'],
  orange: ['#F39C12', '#14161B'],
  white: ['#FFFFFF', '#14161B'],
};
function label(c, s, x, y, st = 'dark', size = 44, age = 9, left = 9) {
  const [bg, fg] = LSTYLE[st];
  const lines = s.split('\n');
  font(c, size, 800);
  const w = Math.max(...lines.map(l => c.measureText(l).width)) + size * 1.1;
  const lh = size * 1.18, h = lines.length * lh + size * 0.55;
  const sc = age < 0.28 ? back(age / 0.28) : 1;
  const al = clamp(left / 0.18);
  c.save(); c.globalAlpha *= al; c.translate(x, y); c.scale(sc, sc);
  c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 18; c.shadowOffsetY = 6;
  fillRR(c, -w / 2, -h / 2, w, h, Math.min(h / 2, 26), bg);
  c.shadowColor = 'transparent';
  lines.forEach((l, i) => txt(c, l, 0, -h / 2 + size * 0.28 + lh * (i + .5), size, fg, 800));
  c.restore();
}
function bubble(c, s, cx, by, tx, ty, age = 9, left = 9, size = 42) {
  const lines = s.split('\n');
  font(c, size, 700);
  const w = Math.max(...lines.map(l => c.measureText(l).width)) + 70;
  const lh = size * 1.25, h = lines.length * lh + 46;
  let x = clamp(cx - w / 2, 40, 1040 - w), y = by - h;
  const sc = age < 0.25 ? back(age / 0.25) : 1, al = clamp(left / 0.15);
  c.save(); c.globalAlpha *= al;
  const ox = tx, oy = ty; c.translate(ox, oy); c.scale(sc, sc); c.translate(-ox, -oy);
  c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 20; c.shadowOffsetY = 8;
  // ogonek
  const below = ty > y + h;
  const bx = clamp(tx, x + 50, x + w - 50);
  c.beginPath();
  if (below) { c.moveTo(bx - 22, y + h - 2); c.lineTo(bx + 22, y + h - 2); c.lineTo(lerp(bx, tx, .55), ty - 20); } // ogonek sięga głowy mówiącego
  else { c.moveTo(bx - 22, y + 2); c.lineTo(bx + 22, y + 2); c.lineTo(lerp(bx, tx, .55), Math.max(ty + 20, y - 70)); }
  c.closePath(); c.fillStyle = '#FFFFFF'; c.fill();
  fillRR(c, x, y, w, h, 22, '#FFFFFF');
  c.shadowColor = 'transparent';
  c.setLineDash([9, 7]); c.lineWidth = 3; c.strokeStyle = '#2A2D35';
  rr(c, x + 9, y + 9, w - 18, h - 18, 16); c.stroke(); c.setLineDash([]);
  lines.forEach((l, i) => txt(c, l, x + w / 2, y + 23 + lh * (i + .5), size, '#14161B', 700));
  c.restore();
}
function shade(hex, f) { const n = parseInt(hex.slice(1), 16); const r = n >> 16, g = (n >> 8) & 255, b = n & 255; const m = v => Math.max(0, Math.min(255, Math.round(f < 0 ? v * (1 + f) : v + (255 - v) * f))); return '#' + ((1 << 24) + (m(r) << 16) + (m(g) << 8) + m(b)).toString(16).slice(1); }
function jolt(times, base) {
  return lt => {
    const b = base ? base(lt) : { z: 1 }; let x = b.x || 0, y = b.y || 0, r = b.r || 0;
    for (const t0 of times) { const d = lt - t0; if (d >= 0 && d < .6) { const k = Math.pow(1 - d / .6, 2.2), fr = Math.floor(d * 48);
      x += ((hash(fr * 3 + 1) - .5) * 70 + Math.sin(d * 90) * 26) * k; y += ((hash(fr * 3 + 2) - .5) * 56 + Math.cos(d * 77) * 18) * k; r += (hash(fr * 3 + 3) - .5) * .07 * k; } }
    return { z: b.z || 1, x, y, r };
  };
}
// błysk/zakłócenie obrazu w momencie szarpnięcia (rysować w post)
function joltFlash(c, lt, times) {
  for (const t0 of times) { const d = lt - t0; if (d >= 0 && d < .35) { const k = 1 - d / .35;
    c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = `rgba(255,40,50,${.18 * k})`; c.fillRect(-20, 0, W + 40, H); c.restore();
    c.fillStyle = `rgba(0,0,0,${.35 * k})`; for (let i = 0; i < 7; i++) { const yy = hash(Math.floor(d * 40) * 7 + i) * H; c.fillRect(0, yy, W, 6 + hash(i + 3) * 26); } } }
}
// szybkie przejścia: najazd kamery w scenie (push) i błysk/szarpnięcie na cięciu
function push(z0 = 1, z1 = 1.08, dur = 3, x = 0, y = 0) { return (lt) => { const k = clamp(lt / dur); const e = k * k * (3 - 2 * k); const kick = lt < .18 ? (1 - lt / .18) : 0; return { z: z0 + (z1 - z0) * e + kick * .06, x: x * e + Math.sin(lt * 90) * kick * 14, y: y * e }; }; }
// obraz na ekranie telewizora (podmień na własny)
function siteScreen(c, x, y, w, h) { c.fillStyle = '#0B0C10'; c.fillRect(x, y, w, h); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(190,205,255,${hash(i) * .35})`; c.fillRect(x + hash(i + 3) * w, y + hash(i + 7) * h, 7, 3); } }
