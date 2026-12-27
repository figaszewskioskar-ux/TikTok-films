// miniaturka NUMEREK: Rejestratorka Nocy i Kuba – node film/miniatury/render.js leg60 wyjscie.jpg "$(cat film/miniatury/wzor_numerek.js)"
EP.capY = 5000; const lt = 2.6; window._T = 7;
c.save(); c.translate(540, 900); c.scale(1.15, 1.15); c.translate(-540, -800); poczek(c, lt, 1020, { ja: .9, tab: { t: '00:15', bl: .6 }, ok: { szyld: false, mleko: 0 } }); c.restore(); mrok(c, 'rgb(76,96,106)', [[640, 900, 820, '215,255,235', .9], [200, 1500, 520, LZ, .5]]);
RN(c, lt, 590, 2010, 1.2, { twarz: { us: .55, tilt: -.05 } }, { kontur: 'rgba(225,255,240,1)', gr: 10, sila: .06 });
rekaRN(c, lt, [790, 1500, 1010, 1490, 930, 1010], .95, { pie: true, ps: 1, rot: .06 });
mrok(c, 'rgb(186,192,196)', [[600, 1010, 640, '235,255,245', 1]]);
zK(c, lt, 205, 2035, 1.1, { expr: 'fear', tears: true, look: .7, lookY: -.7, tilt: -.05, noBlink: true }, '00:15', { w: 420, sw: 1, sila: .04, kontur: 'rgba(255,215,150,.95)', gr: 9 });
kino(c, lt, { bloom: .1, vig: .4, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 270, 338, 540, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'HISTORIE GROZY', 540, 380, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 536); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -460, -84, 920, 168, 26, lg(c, 0, -92, 0, 92, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -446, -70, 892, 140, 18); c.stroke(); txt(c, 'NIE BIERZ NUMERKA', 0, 6, 82, '#FFF', 900); c.restore();
c.save(); c.translate(690, 1515); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-90, -60); c.lineTo(-92, -218); c.lineTo(0, -60); c.fill(); fillRR(c, -262, -76, 524, 152, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -262, -76, 524, 152, 60, '#FFF'); txt(c, 'TWOJA KOLEJ', 0, 4, 62, '#D01828', 900); c.restore();
