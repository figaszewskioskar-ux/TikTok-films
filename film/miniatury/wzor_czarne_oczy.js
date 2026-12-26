// miniaturka „Dzieci o czarnych oczach” (2D): node film/miniatury/render.js leg48 wyjscie.jpg "$(cat film/miniatury/wzor_czarne_oczy.js)"
EP.capY = 5000; const lt = 3.4;
c.save(); c.translate(540, 760); c.scale(-1.22, 1.22); c.translate(-560, -860); klatkaB(c, lt, {}); fillRR(c, 20, 400, 250, 400, 8, '#B9B7A0'); c.restore();
mrok(c, 'rgb(38,42,92)', [[640, 900, 900, '120,150,255', .75], [540, 520, 420, '150,175,255', .4]]);
blask(c, 640, 820, 760, '80,120,255', .5);
DW(c, lt, 598, 2030, 1.74, { oczy: 1, usm: 1, odst: 246, kaluza: false, on: { tilt: .09 }, ona: { tilt: -.10 } }, { w: 760, sw: 1, sila: .3, kontur: 'rgba(165,195,255,.95)', gr: 9, dol: .6, y0: 1300, y1: 1800 });
for (const [x, y] of [[385, 900], [838, 1060]]) blask(c, x, y, 260, '190,205,255', .16);
platki(c, lt, 46, .8, 60);
// Kuba z bliska
c.save(); c.fillStyle = lg(c, 0, 1250, 0, 1920, [[0, 'rgba(4,5,16,0)'], [1, 'rgba(4,5,16,.85)']]); c.fillRect(0, 1250, W, 670); c.restore();
K1(c, lt, 262, 2500, 1.34, { expr: 'shock', look: .5, lookY: -.3, tears: true, sweat: true, noBlink: true, tilt: -.05 }, { sw: 1, w: 460, sila: .35, kontur: 'rgba(190,210,255,.95)', gr: 9 });
kino(c, lt, { bloom: .3, vig: .3, grain: .025 });
// dymek
c.save(); c.translate(720, 1420); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(50, -80); c.lineTo(120, -150); c.lineTo(130, -70); c.fill(); fillRR(c, -205, -100, 410, 210, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -205, -100, 410, 210, 60, '#FFF'); txt(c, 'WPUŚCISZ', 0, -40, 66, '#D01828', 900); txt(c, 'NAS?', 0, 48, 86, '#D01828', 900); c.restore();
// pigułka i tablica
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 200, 262, 680, 78, 39, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'POLSKIE LEGENDY GROZY', 540, 303, 46, '#14161B', 900); c.restore();
c.save(); c.translate(540, 474); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -112, 880, 224, 26, lg(c, 0, -112, 0, 112, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -98, 852, 196, 18); c.stroke(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 8; c.shadowOffsetY = 5; txt(c, 'DZIECI', 0, -42, 92, '#FFF', 900); txt(c, 'O CZARNYCH OCZACH', 0, 46, 70, '#FFF', 900); c.restore();
