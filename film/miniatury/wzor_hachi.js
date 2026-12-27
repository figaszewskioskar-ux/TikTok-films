// miniaturka HACHISHAKUSAMA: postać w kapeluszu nad płotem i Kuba – node film/miniatury/render.js leg61 wyjscie.jpg "$(cat film/miniatury/wzor_hachi.js)"
EP.capY = 5000; const lt = 2.6; window._T = 7;
niebo61(c, lt, 'zmierzch', 1250); poleS(c, lt, 900, { n: 2, s: .95, p: .5 }); swP.zmierzch(c, [[620, 900, 700, '255,190,150', .5]]);
HG(c, lt, 640, 1060, 1.38, { us: .85, tilt: -.05, dl: 700 }, { kontur: 'rgba(235,240,255,1)', gr: 10, sila: .06 });
plot61(c, 1300, 2100, { w: 128, kol: '#7E5A3C' }); for (const [x, e] of [[955, 1]]) paluchy(c, lt, x, 1290, 1.15, e);
mrok(c, 'rgb(188,176,190)', [[620, 1000, 640, '240,246,255', .9], [250, 1600, 500, '255,200,140', .6]]);
K61(c, lt, 235, 2140, 1.06, { expr: 'shock', tears: true, look: .7, lookY: -.9, tilt: -.05, noBlink: true, arms: 'down' }, { w: 420, sw: 1, sila: .04, kontur: 'rgba(255,215,150,.95)', gr: 9 });
kino(c, lt, { bloom: .1, vig: .36, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 270, 338, 540, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'HISTORIE GROZY', 540, 380, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 536); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -460, -84, 920, 168, 26, lg(c, 0, -92, 0, 92, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -446, -70, 892, 140, 18); c.stroke(); txt(c, 'NIE PATRZ ZA PŁOT', 0, 6, 88, '#FFF', 900); c.restore();
c.save(); c.translate(700, 1518); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-60, -60); c.lineTo(-40, -190); c.lineTo(40, -60); c.fill(); fillRR(c, -226, -76, 452, 152, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -226, -76, 452, 152, 60, '#FFF'); txt(c, 'PO… PO…', 0, 4, 82, '#D01828', 900); c.restore();
