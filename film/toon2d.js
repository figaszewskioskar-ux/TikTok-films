// Wspólny moduł filmów 2D: postacie „toon” (Kuba, rodzice…) i wykończenie kinowe kino()/fgLayer(). Ładowany przez <odc>/format.js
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
  const tk = o.mv != null ? o.mv : o.talk ? Math.abs(Math.sin(t * 13)) : 0; c.save(); c.translate(0, villain ? 98 : 82);
  if (ex === 'grin') { c.fillStyle = '#3A1414'; c.beginPath(); c.moveTo(-80, -8); c.quadraticCurveTo(0, 56, 80, -8); c.quadraticCurveTo(0, 16, -80, -8); c.fill(); c.fillStyle = '#F2EEE0'; c.beginPath(); c.moveTo(-72, -4); c.quadraticCurveTo(0, 44, 72, -4); c.quadraticCurveTo(0, 12, -72, -4); c.fill(); c.strokeStyle = 'rgba(90,70,60,.55)'; c.lineWidth = 2; for (let k = -4; k <= 4; k++) { c.beginPath(); c.moveTo(k * 15, 6 - Math.abs(k)); c.lineTo(k * 15, 26 - Math.abs(k) * 3); c.stroke(); } }
  else if (window.RECE2 && ex === 'fear' && tk < .08) { c.strokeStyle = '#6A1E24'; c.lineWidth = 7; c.lineCap = c.lineJoin = 'round'; c.beginPath(); for (let k = 0; k < 6; k++) c.lineTo(-30 + k * 12, (k % 2 ? 5 : -5) + Math.sin(t * 30 + k) * 1.6 + Math.abs(k - 2.5) * 2); c.stroke(); }
  else if (window.RECE2 && ex === 'smile' && tk > .1) { c.fillStyle = '#6A1E24'; c.beginPath(); c.moveTo(-28, -8); c.quadraticCurveTo(0, 0, 28, -8); c.quadraticCurveTo(18, 14 + tk * 24, 0, 14 + tk * 24); c.quadraticCurveTo(-18, 14 + tk * 24, -28, -8); c.fill(); }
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
  const L = A === 'up' ? [-230, ty - 160] : A === 'hold' || (A === 'phone' && !window.RECE2) ? [-60, ty + 230] : [-200 - sw * .3, -300 + sw], R = A === 'up' ? [230, ty - 160] : A === 'reach' || A === 'point' ? [330, ty + 120] : A === 'hold' ? [60, ty + 230] : A === 'phone' ? [120, ty + 40] : [200 + sw * .3, -300 - sw];
  const sU = window.RECE2 && A === 'up' ? -34 : 30, sR = window.RECE2 && A === 'phone' ? -30 : sU; if (window.RECE2) for (const [a, b, x, y] of [[-150, ty + 70, L[0], L[1] - sU], [150, ty + 70, R[0], R[1] - sR]]) { c.strokeStyle = shade(P.top, -.34); c.lineWidth = 84; c.lineCap = 'round'; c.beginPath(); c.moveTo(a, b); c.quadraticCurveTo((a + x) / 2 + (a < 0 ? -30 : 30), (b + y) / 2, x, y); c.stroke(); } sleeve(-150, ty + 70, L[0], L[1] - sU); sleeve(150, ty + 70, R[0], R[1] - sR);
  if (o.item === 'teddy') { c.save(); c.translate(0, ty + 230); circ(c, 0, 0, 74, '#B0773A'); circ(c, 0, -92, 58, '#B0773A'); circ(c, -44, -136, 22, '#B0773A'); circ(c, 44, -136, 22, '#B0773A'); circ(c, -20, -98, 7, '#14161B'); circ(c, 20, -98, 7, '#14161B'); ell(c, 0, -78, 18, 12, '#E8C79A'); c.restore(); }
  if (o.item === 'mug') { fillRR(c, -50, ty + 160, 100, 110, 16, '#F2EEE4'); }
  if (A === 'phone' && window.RECE2) { c.save(); c.translate(R[0] + 22, R[1] - 116); c.rotate(.16); fillRR(c, -44, -112, 88, 196, 18, '#8E9AC0'); fillRR(c, -39, -107, 78, 186, 15, '#1B1E30'); fillRR(c, -30, -98, 34, 40, 10, '#3A4060'); circ(c, -13, -87, 7, '#8EA0D8'); circ(c, -13, -70, 7, '#8EA0D8'); c.restore(); }
  else if (A === 'phone' || o.item === 'phone') { c.save(); c.translate(R[0] - 10, R[1] - 80); fillRR(c, -30, -56, 60, 112, 10, '#14161B'); fillRR(c, -24, -50, 48, 100, 6, '#5FD0FF'); c.restore(); }
  if (o.item === 'flash') { c.save(); c.translate(R[0], R[1] - 40); fillRR(c, -18, -50, 36, 100, 10, '#14161B'); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(0, -50, 5, 0, -500, 500); lg.addColorStop(0, 'rgba(255,250,220,.55)'); lg.addColorStop(1, 'rgba(255,250,220,0)'); c.fillStyle = lg; c.beginPath(); c.moveTo(-12, -50); c.lineTo(-280, -900); c.lineTo(280, -900); c.lineTo(12, -50); c.fill(); c.restore(); }
  hand(L[0], L[1]); hand(R[0], R[1]);
  // głowa osadzona na ramionach (bez szyi)
  c.save(); c.translate(0, ty - 140); toonHead(c, Object.assign({ kind: kd }, o), P); c.restore();
  c.restore(); }
const _toonBase = toon, _toonHeadBase = toonHead;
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
// ===== KINO: wykończenie kinowe – bloom, korekcja barw, ziarno, winieta, aberracja, bokeh, kamera z ręki =====
const _bl = document.createElement('canvas'); _bl.width = 270; _bl.height = 480; const _blc = _bl.getContext('2d');
const _bl2 = document.createElement('canvas'); _bl2.width = 135; _bl2.height = 240; const _bl2c = _bl2.getContext('2d');
const _ab = document.createElement('canvas'); _ab.width = W; _ab.height = H; const _abc = _ab.getContext('2d');
const _gr = document.createElement('canvas'); _gr.width = 256; _gr.height = 256; { const g = _gr.getContext('2d'), im = g.createImageData(256, 256); for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (hash(i * .37) - .5) * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); }
function kino(c, lt, o = {}) { const cv = c.canvas; c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  _blc.filter = 'blur(4px) brightness(.85) contrast(2.2)'; _blc.clearRect(0, 0, 270, 480); _blc.drawImage(cv, 0, 0, 270, 480); _blc.filter = 'none';
  _bl2c.filter = 'blur(6px)'; _bl2c.clearRect(0, 0, 135, 240); _bl2c.drawImage(_bl, 0, 0, 135, 240); _bl2c.filter = 'none';
  c.globalCompositeOperation = 'screen'; c.globalAlpha = (o.bloom ?? .3) * .8; c.drawImage(_bl, 0, 0, W, H); c.globalAlpha = (o.bloom ?? .3) * .6; c.drawImage(_bl2, 0, 0, W, H);
  c.globalAlpha = 1; c.globalCompositeOperation = 'soft-light'; const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, o.top || 'rgba(30,90,150,.6)'); g.addColorStop(.55, 'rgba(128,128,128,0)'); g.addColorStop(1, o.bot || 'rgba(210,120,50,.45)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  if (o.ab) { const d = 7 * o.ab; _abc.globalCompositeOperation = 'source-over'; _abc.clearRect(0, 0, W, H); _abc.drawImage(cv, 0, 0); _abc.globalCompositeOperation = 'multiply'; _abc.fillStyle = '#FF0000'; _abc.fillRect(0, 0, W, H); _abc.globalCompositeOperation = 'source-over'; c.globalCompositeOperation = 'lighten'; c.globalAlpha = .8; c.drawImage(_ab, d, 0); }
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; const vg = c.createRadialGradient(540, 900, 380, 540, 960, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,8,${o.vig ?? .55})`); c.fillStyle = vg; c.fillRect(0, 0, W, H);
  c.globalCompositeOperation = 'overlay'; c.globalAlpha = o.grain ?? .09; const f = Math.floor(lt * 30), ox = -Math.floor(hash(f) * 256), oy = -Math.floor(hash(f + 9) * 256); for (let y = oy; y < H; y += 256) for (let x = ox; x < W; x += 256) c.drawImage(_gr, x, y);
  c.restore(); }
function fgLayer(c, lt, kind) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'screen';
  if (kind === 'bokeh') { const cols = ['255,80,70', '255,210,90', '120,200,255', '255,240,200']; for (let k = 0; k < 9; k++) { const side = k % 2 ? 1 : -1, x = 540 + side * (420 + hash(k + 3) * 220) + Math.sin(lt * .4 + k) * 18, y = 1350 + hash(k + 5) * 560 + Math.cos(lt * .3 + k) * 12, r = 60 + hash(k + 7) * 90, a = .16 + .08 * Math.sin(lt * 2 + k); const g = c.createRadialGradient(x, y, r * .55, x, y, r); g.addColorStop(0, `rgba(${cols[k % 4]},${a})`); g.addColorStop(.85, `rgba(${cols[k % 4]},${a * .8})`); g.addColorStop(1, `rgba(${cols[k % 4]},0)`); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } }
  if (kind === 'snow') { for (let k = 0; k < 14; k++) { const sp = 260 + hash(k) * 220, x = (hash(k + 1) * W + Math.sin(lt * 1.1 + k) * 60 + lt * 50) % W, y = ((hash(k + 2) * H) + lt * sp) % (H + 200) - 100, r = 14 + hash(k + 3) * 26; const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } }
  c.restore(); }
