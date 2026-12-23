function sniezynka(c, x, y, r, a = .9) { c.save(); c.translate(x, y); c.strokeStyle = `rgba(255,255,255,${a})`; c.lineWidth = r * .14; c.lineCap = 'round'; for (let k = 0; k < 6; k++) { c.rotate(Math.PI / 3); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -r); c.moveTo(0, -r * .55); c.lineTo(-r * .25, -r * .78); c.moveTo(0, -r * .55); c.lineTo(r * .25, -r * .78); c.stroke(); } c.restore(); }
const lt = 1.6, X = 540, Y = 960;
const bg = c.createRadialGradient(X, Y, 60, X, Y, 1100); bg.addColorStop(0, '#E0303C'); bg.addColorStop(.55, '#9E1420'); bg.addColorStop(1, '#3A050A'); c.fillStyle = bg; c.fillRect(0, 0, W, H);
c.save(); c.globalCompositeOperation = 'screen'; c.translate(X, Y); for (let k = 0; k < 16; k++) { c.rotate(Math.PI / 8); const rg = c.createLinearGradient(0, 0, 0, -900); rg.addColorStop(0, 'rgba(255,210,140,.18)'); rg.addColorStop(1, 'rgba(255,210,140,0)'); c.fillStyle = rg; c.beginPath(); c.moveTo(-40, 0); c.lineTo(0, -900); c.lineTo(40, 0); c.fill(); } c.restore();
for (let k = 0; k < 40; k++) { const a = hash(k * 3.3) * 6.283, r = 470 + hash(k * 7.1) * 500; sniezynka(c, X + Math.cos(a) * r, Y + Math.sin(a) * r * 1.6, 10 + hash(k) * 16, .35 + hash(k + 5) * .4); }
c.save(); c.strokeStyle = '#FFD23F'; c.lineWidth = 12; c.beginPath(); c.arc(X, Y, 415, 0, 7); c.stroke(); c.strokeStyle = 'rgba(255,210,63,.35)'; c.lineWidth = 4; c.beginPath(); c.arc(X, Y, 385, 0, 7); c.stroke(); c.restore();
// prezent na górze
prezentBox(c, X - 95, Y - 318, 190, 150, '#1F7A3A', '#FFD23F');
// gałązki ostrokrzewu po bokach prezentu
for (const sx of [-1, 1]) { c.save(); c.translate(X + sx * 175, Y - 250); c.scale(sx, 1); for (const [a, l] of [[-.5, 70], [.15, 64]]) { c.save(); c.rotate(a); c.fillStyle = '#1E6A34'; c.beginPath(); c.moveTo(0, 0); for (let k = 0; k <= 6; k++) { const t = k / 6; c.lineTo(l * t, -(k % 2 ? 22 : 12) * Math.sin(t * 3.14)); } for (let k = 6; k >= 0; k--) { const t = k / 6; c.lineTo(l * t, (k % 2 ? 22 : 12) * Math.sin(t * 3.14)); } c.fill(); c.restore(); } circ(c, -4, -6, 11, '#E8303A'); circ(c, 10, 6, 11, '#C8202E'); circ(c, -7, -9, 3.5, 'rgba(255,255,255,.6)'); c.restore(); }
// lampki choinkowe wokół koła
c.save(); c.strokeStyle = '#123A20'; c.lineWidth = 6; c.beginPath(); for (let k = 0; k <= 96; k++) { const a = k / 96 * 6.283, r = 452 + Math.sin(k / 96 * 6.283 * 14) * 10; k ? c.lineTo(X + Math.cos(a) * r, Y + Math.sin(a) * r) : c.moveTo(X + Math.cos(a) * r, Y + Math.sin(a) * r); } c.stroke(); c.restore();
const LC = ['255,70,70', '255,215,80', '90,170,255', '120,235,140', '255,140,220'];
for (let k = 0; k < 28; k++) { const a = (k + .5) / 28 * 6.283, x = X + Math.cos(a) * 462, y = Y + Math.sin(a) * 462, cl = LC[k % 5];
  c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 2, x, y, 60); g.addColorStop(0, `rgba(${cl},.85)`); g.addColorStop(1, `rgba(${cl},0)`); c.fillStyle = g; c.fillRect(x - 60, y - 60, 120, 120); c.restore();
  c.save(); c.translate(x, y); c.rotate(a + Math.PI / 2); fillRR(c, -7, -26, 14, 12, 3, '#2A3A2A'); c.fillStyle = `rgb(${cl})`; c.beginPath(); c.ellipse(0, 0, 13, 20, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(-4, -6, 3.5, 7, 0, 0, 7); c.fill(); c.restore(); }
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 30; c.shadowOffsetY = 12; txt(c, '−50%', X, Y + 10, 250, '#FFFFFF', 900); c.restore();
fillRR(c, X - 250, Y + 165, 500, 92, 46, '#FFD23F'); txt(c, 'WARSZTAT GROZY', X, Y + 213, 50, '#14161B', 900);
kino(c, lt, { bloom: .35, vig: .25, grain: .04 });
