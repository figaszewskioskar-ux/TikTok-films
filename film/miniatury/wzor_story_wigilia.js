const GX = 120, GW = 840;
function kartaST(c, y, h, a = 1) { c.save(); c.globalAlpha = a; c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 40; c.shadowOffsetY = 12; fillRR(c, GX, y, GW, h, 34, 'rgba(14,16,24,.92)'); c.restore(); c.save(); c.globalAlpha = a; c.strokeStyle = 'rgba(232,177,58,.9)'; c.lineWidth = 4; rr(c, GX + 10, y + 10, GW - 20, h - 20, 26); c.stroke(); c.restore(); }
function pill(c, x, y, text, size, bg, fg, a = 1, padX = 34) { c.save(); c.globalAlpha = a; c.font = `900 ${size}px ${typeof FONT !== 'undefined' ? FONT : 'sans-serif'}`; const w = c.measureText(text).width + padX * 2, h = size * 1.75; fillRR(c, x - w / 2, y - h / 2, w, h, h / 2, bg); c.restore(); c.save(); c.globalAlpha = a; txt(c, text, x, y + 2, size, fg, 900); c.restore(); }
function sniezynka(c, x, y, r, a = .9) { c.save(); c.translate(x, y); c.strokeStyle = `rgba(255,255,255,${a})`; c.lineWidth = r * .14; c.lineCap = 'round'; for (let k = 0; k < 6; k++) { c.rotate(Math.PI / 3); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -r); c.moveTo(0, -r * .55); c.lineTo(-r * .25, -r * .78); c.moveTo(0, -r * .55); c.lineTo(r * .25, -r * .78); c.stroke(); } c.restore(); }
function okladkaWG(c, x, y, s, lt) { c.save(); c.translate(x, y); c.scale(s, s); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 50; fillRR(c, -230, -300, 460, 600, 18, '#0E0F14'); c.restore(); c.save(); c.translate(x, y); c.scale(s, s); const g = c.createLinearGradient(0, -300, 0, 300); g.addColorStop(0, '#1C1F2E'); g.addColorStop(1, '#0B0C10'); fillRR(c, -230, -300, 460, 600, 18, '#14161D'); c.fillStyle = g; c.fillRect(-222, -292, 444, 584); c.strokeStyle = '#E8B13A'; c.lineWidth = 6; rr(c, -206, -276, 412, 552, 12); c.stroke(); kotEye(c, -70, -120, 34, lt, { slit: .9 }); kotEye(c, 70, -120, 34, lt, { slit: .9 }); txt(c, 'WARSZTAT', 0, 20, 62, '#FFFFFF', 900); txt(c, 'GROZY', 0, 90, 86, '#D7263D', 900); txt(c, 'poradnik · silnik · dźwięki', 0, 170, 26, '#C9CDD2', 800); fillRR(c, -120, 210, 240, 40, 20, '#E8B13A'); txt(c, '@PROTOKOLOCALENI', 0, 231, 20, '#14161B', 900); c.restore(); }
function tloST(c, lt, o = {}) { stofa(c, lt, Object.assign({ time: '19:00', dim: .25, lamp: .45 }, o)); c.fillStyle = `rgba(6,8,18,${o.shade ?? .45})`; c.fillRect(0, 0, W, H); }
const lt = 1.6;
tloST(c, lt, { shade: .5 });
// ciepła poświata za okładką + promienie
c.save(); c.globalCompositeOperation = 'screen'; const gw = c.createRadialGradient(540, 930, 40, 540, 930, 620); gw.addColorStop(0, 'rgba(255,190,90,.55)'); gw.addColorStop(1, 'rgba(255,190,90,0)'); c.fillStyle = gw; c.fillRect(0, 300, W, 1300);
c.translate(540, 930); for (let k = 0; k < 14; k++) { c.rotate(Math.PI / 7); const rg = c.createLinearGradient(0, 0, 0, -760); rg.addColorStop(0, 'rgba(255,215,140,.22)'); rg.addColorStop(1, 'rgba(255,215,140,0)'); c.fillStyle = rg; c.beginPath(); c.moveTo(-26, 0); c.lineTo(0, -760); c.lineTo(26, 0); c.fill(); } c.restore();
// okładka jak prezent: wstążka i kokarda
okladkaWG(c, 540, 930, 1.0, lt);
c.save(); c.translate(540, 930); c.beginPath(); rr(c, -230, -300, 460, 600, 18); c.clip(); c.strokeStyle = '#C8202E'; c.lineWidth = 40; c.beginPath(); c.moveTo(70, -320); c.lineTo(250, -140); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.2)'; c.lineWidth = 8; c.beginPath(); c.moveTo(62, -312); c.lineTo(242, -132); c.stroke(); c.restore();
c.save(); c.translate(540 + 168, 930 - 232); c.rotate(.78); c.fillStyle = '#A8141E'; c.beginPath(); c.moveTo(-10, 8); c.lineTo(-40, 92); c.lineTo(-16, 86); c.lineTo(-2, 16); c.moveTo(10, 8); c.lineTo(42, 94); c.lineTo(18, 88); c.lineTo(2, 16); c.fill(); c.fillStyle = '#D7263D'; c.beginPath(); c.ellipse(-50, -6, 58, 28, -.4, 0, 7); c.ellipse(50, -6, 58, 28, .4, 0, 7); c.fill(); c.strokeStyle = 'rgba(120,0,10,.5)'; c.lineWidth = 3; c.beginPath(); c.ellipse(-50, -6, 34, 14, -.4, 0, 7); c.ellipse(50, -6, 34, 14, .4, 0, 7); c.stroke(); circ(c, 0, 0, 22, '#E8303A'); circ(c, -6, -6, 7, 'rgba(255,255,255,.35)'); c.restore();
for (const [x, y, r] of [[160, 700, 26], [930, 640, 20], [190, 1210, 18], [905, 1180, 28], [300, 560, 14], [800, 1300, 14]]) sniezynka(c, x, y, r, .85);
fgLayer && fgLayer(c, lt, { kind: 'snow' });
kino(c, lt, { bloom: .5, vig: .55, grain: .05 });
// napisy
pill(c, 540, 300, '🎄 ŚWIĄTECZNA PROMOCJA', 40, '#FFD23F', '#14161B');
c.save(); c.translate(540, 455); c.rotate(-.05); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; fillRR(c, -230, -90, 460, 180, 26, '#D7263D'); c.restore();
c.save(); c.translate(540, 455); c.rotate(-.05); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowOffsetY = 6; txt(c, '−50%', 0, 6, 150, '#FFFFFF', 900); c.restore();
kartaST(c, 1290, 190);
txt(c, '99 zł', 330, 1385, 58, '#8A8E98', 900); c.strokeStyle = '#D7263D'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(255, 1392); c.lineTo(405, 1376); c.stroke();
c.save(); c.shadowColor = 'rgba(255,200,60,.6)'; c.shadowBlur = 30; txt(c, '49,50 zł', 640, 1385, 104, '#FFD23F', 900); c.restore();
pill(c, 540, 1545, 'TYLKO DO WIGILII · LINK W BIO ↑', 34, '#FFFFFF', '#D7263D');
