// miniaturka „Mamuna” (2D): node film/miniatury/render.js leg49 wyjscie.jpg "$(cat film/miniatury/wzor_mamuna.js)"
EP.capY = 5000; const lt = 3.4;
c.save(); c.translate(540, 900); c.scale(1.12, 1.12); c.translate(-540, -900); rzeka(c, lt, { mx: 900 }); trzcina(c, 60, 1420, 1.2, lt); brzoza(c, 1010, 1440, 1.0, lt); c.restore();
mgla(c, lt, 1420, .3);
mrok(c, 'rgb(72,86,142)', [[640, 900, 900, '190,220,255', .8], [900, 200, 420, '230,240,255', .9]]);
blask(c, 660, 900, 720, '110,190,220', .5);
MM(c, lt, 668, 2560, 1.54, { rece: 'siega', sieg: .35, usm: .92, zr: 2.6, bezCien: true, gl: -.07 }, { sila: .3, gr: 10 });
blask(c, 668, 840, 330, '215,240,245', .2);
pada(c, lt, 46, .8);
c.save(); c.fillStyle = lg(c, 0, 1250, 0, 1920, [[0, 'rgba(4,6,16,0)'], [1, 'rgba(4,6,16,.85)']]); c.fillRect(0, 1250, W, 670); c.restore();
AK(c, lt, 262, 2440, 1.50, { ...KO, mina: { ...MINY.krzyk }, tears: true, lzy: 1, noBlink: true, tilt: -.06, turn: .25, look: .7, lookY: -.5, bezCien: true }, { sw: 1, w: 460, sila: .32, kontur: 'rgba(190,225,255,.95)', gr: 9 });
// kościste palce na ramieniu Kuby i jego czerwona wstążka
c.save(); c.translate(520, 1640); c.rotate(-1.95); c.lineCap = 'round'; c.lineJoin = 'round'; c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 16; c.shadowOffsetY = 8;
for (const [kol, w, r] of [['#2C3D36', 92, 0], ['#A3B7A9', 78, 5]]) { c.strokeStyle = kol; c.lineWidth = w; c.beginPath(); c.moveTo(0, 150); c.quadraticCurveTo(10, 330, -90, 640); c.stroke(); ell(c, 0, 100, 104 - r, 82 - r, kol); } c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(60,84,74,.5)'; c.lineWidth = 6; for (const x of [-52, -18, 18, 52]) { c.beginPath(); c.moveTo(x * .9, 60); c.lineTo(x * .5, 150); c.stroke(); }
for (const [kol, w] of [['#2C3D36', 45], ['#B3C6B8', 35]]) for (let k = 0; k < 4; k++) { const x = (k - 1.5) * 50, L2 = [150, 178, 170, 136][k]; c.strokeStyle = kol; c.lineWidth = w; c.beginPath(); c.moveTo(x * .8, 90); c.lineTo(x + 5, -L2 * .45); c.lineTo(x - 4, -L2); c.stroke(); }
c.shadowColor = 'transparent'; for (let k = 0; k < 4; k++) { const x = (k - 1.5) * 50, L2 = [150, 178, 170, 136][k]; circ(c, x + 5, -L2 * .45, 20, '#97AB9C'); poly(c, [[x - 20, -L2 - 2], [x + 13, -L2 - 2], [x - 6, -L2 - 60]], '#1E2A26'); } c.restore();
kino(c, lt, { bloom: .3, vig: .3, grain: .025 });
// dymek
c.save(); c.translate(712, 1400); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(0, -90); c.lineTo(25, -190); c.lineTo(90, -80); c.fill(); fillRR(c, -212, -102, 424, 208, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -212, -102, 424, 208, 60, '#FFF'); txt(c, 'ZGUBIŁEŚ', 0, -42, 68, '#D01828', 900); txt(c, 'COŚ, SYNKU?', 0, 42, 54, '#D01828', 900); c.restore();
// pigułka i tablica
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 200, 262, 680, 78, 39, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'POLSKIE LEGENDY GROZY', 540, 303, 46, '#14161B', 900); c.restore();
c.save(); c.translate(540, 462); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -400, -95, 800, 190, 26, lg(c, 0, -95, 0, 95, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -386, -81, 772, 162, 18); c.stroke(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 8; c.shadowOffsetY = 5; txt(c, 'MAMUNA', 0, 4, 150, '#FFF', 900); c.restore();
