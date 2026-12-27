// miniaturka BIAŁA DAMA: zjawa wychodzi z ramy i podaje dłoń, Kuba ze łzami – node film/miniatury/render.js leg55 wyjscie.jpg "$(cat film/miniatury/wzor_biala_dama.js)"
EP.capY = 5000; const lt = 2.6;
sala(c, lt, { swiece: 0, boki: false, portret: false }); ramaZ(c, 610, 1130, 800, 1180); c.fillStyle = rg(c, 640, 1000, 60, 760, [[0, '#3E4E5E'], [.6, '#1E2838'], [1, '#0C101C']]); c.fillRect(210, 540, 800, 1180);
mrok(c, 'rgb(92,100,134)', [[640, 1000, 760, '205,226,255', .9], [200, 1500, 520, '190,214,250', .5]]);
blask(c, 660, 1000, 620, KS, .4);
wSwietle(c, k => dama(k, 676, 2712, 1.62, lt, { twarz: { zla: 1, us: .62, mrug: 1, look: -.45, lookY: .3, tilt: -.06 }, Lp: false, Pp: false }), { x: 676, w: 460, sw: -1, sila: .16, gr: 9, kontur: 'rgba(230,242,255,.9)' });
rekaR(c, lt, 880, 1400, 1080, 1800, 770, 1700, 1.6, { otw: true, rot: 0 });
wSwietle(c, k => { const q = { t: lt, expr: 'fear', tears: true, look: .8, lookY: -.5, tilt: -.06 }; toon(k, 250, 2520, 1.34, Object.assign({}, KG, q)); }, { x: 250, w: 420, sw: 1, sila: .3, kontur: 'rgba(200,225,255,.95)', gr: 9 });
kino(c, lt, { bloom: .24, vig: .26, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 170, 338, 740, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'POLSKIE LEGENDY GROZY', 540, 380, 50, '#14161B', 900); c.restore();
c.save(); c.translate(540, 546); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -88, 880, 176, 26, lg(c, 0, -88, 0, 88, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -74, 852, 148, 18); c.stroke(); txt(c, 'BIAŁA DAMA', 0, 6, 122, '#FFF', 900); c.restore();
c.save(); c.translate(742, 1486); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-60, -80); c.lineTo(-10, -170); c.lineTo(40, -80); c.fill(); fillRR(c, -200, -86, 400, 172, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -200, -86, 400, 172, 60, '#FFF'); txt(c, 'PODASZ MI', 0, -40, 54, '#D01828', 900); txt(c, 'DŁOŃ?', 0, 40, 74, '#D01828', 900); c.restore();
