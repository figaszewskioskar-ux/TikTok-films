// miniaturka ZARAZ: Zbieracz Godzin i Kuba – node film/miniatury/render.js leg59 wyjscie.jpg "$(cat film/miniatury/wzor_zaraz.js)"
EP.capY = 5000; const lt = 2.6; window._T = 2.6;
rynek(c, lt, { p: 1, h: 11, m: 59, studnia: false }); mrok(c, 'rgb(70,76,136)', [[700, 900, 760, MR, .85], [96, 800, 420, LZ, .9], [998, 800, 420, LZ, .8]]);
ZB(c, lt, 690, 2570, 1.18, { twarz: { us: .5, tilt: -.05 }, Lp: false, Pp: false }, { kontur: 'rgba(225,235,255,1)', gr: 10, sila: .08 });
mrok(c, 'rgb(176,176,206)', [[690, 960, 620, '235,238,255', 1]]);
KP(c, lt, 235, 2400, 1.2, { expr: 'fear', tears: true, look: .7, lookY: -.7, tilt: -.05, noBlink: true }, { w: 420, sw: 1, sila: .04, kontur: 'rgba(255,205,130,.95)', gr: 9 });
licznik(c, 235, 1035, 1, .98, { bl: .3 });
kino(c, lt, { bloom: .1, vig: .4, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 270, 338, 540, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'HISTORIE GROZY', 540, 380, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 536); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -84, 880, 168, 26, lg(c, 0, -92, 0, 92, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -70, 852, 140, 18); c.stroke(); txt(c, 'NIE MÓW ZARAZ', 0, 6, 92, '#FFF', 900); c.restore();
c.save(); c.translate(690, 1508); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-40, -60); c.lineTo(16, -258); c.lineTo(50, -60); c.fill(); fillRR(c, -262, -76, 524, 152, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -262, -76, 524, 152, 60, '#FFF'); txt(c, 'ODDAJ GODZINĘ', 0, 4, 55, '#D01828', 900); c.restore();
