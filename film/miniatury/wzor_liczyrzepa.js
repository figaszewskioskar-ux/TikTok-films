// miniaturka LICZYRZEPA: mgła, świerki, starzec z kosturem i oczami jak okna, Kuba ze łzami – node film/miniatury/render.js leg54 wyjscie.jpg "$(cat film/miniatury/wzor_liczyrzepa.js)"
EP.capY = 5000; const lt = 2.6;
gory(c, lt, { hor: 1080, mg: .55, gora: false }); swierk(c, 60, 1330, 1.5, 1, '#14202C', .8); swierk(c, 1050, 1620, 1.9, 2, '#14202C', .8); mglaF(c, lt, 1000, .4, 10); mrok(c, 'rgb(98,106,146)', [[620, 940, 800, '215,226,250', .95], [640, 900, 420, '255,205,130', .5], [180, 1500, 620, '255,190,120', .5]]);
wSwietle(c, k => kostur(k, 900, 1760, 1.3, .02), { x: 900, w: 120, sw: -1, kontur: 'rgba(255,220,160,.8)', gr: 8 });
LI(c, lt, 620, 1700, 1.5, { oczy: 1, nb: true, look: -.5, usm: .9, ot: .25, tilt: -.05, D: false, kij: false }, { w: 520, gr: 10, sila: .22 });
mglaF(c, lt, 1560, .3, 7);
wSwietle(c, k => toon(k, 262, 2600, 1.34, Object.assign({ t: lt, expr: 'shock', tears: true, look: .8, lookY: -.5, tilt: -.06 }, KUBZ)), { x: 262, w: 420, sw: 1, sila: .32, kontur: 'rgba(255,215,150,.95)', gr: 9 });
platki(c, lt, 90, 1, 40);
kino(c, lt, { bloom: .26, vig: .28, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 170, 262, 740, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'POLSKIE LEGENDY GROZY', 540, 304, 50, '#14161B', 900); c.restore();
c.save(); c.translate(540, 470); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -104, 880, 208, 26, lg(c, 0, -104, 0, 104, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -90, 852, 180, 18); c.stroke(); txt(c, 'LICZYRZEPA', 0, 8, 120, '#FFF', 900); c.restore();
c.save(); c.translate(710, 1500); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-90, -80); c.lineTo(-20, -190); c.lineTo(0, -80); c.fill(); fillRR(c, -230, -96, 460, 192, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -230, -96, 460, 192, 60, '#FFF'); txt(c, 'POMOŻESZ', 0, -38, 72, '#D01828', 900); txt(c, 'MI?', 0, 42, 82, '#D01828', 900); c.restore();
