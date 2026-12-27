// miniaturka WOSKOWA WRÓŻBA: Woskowy Gość nad Kubą – node film/miniatury/render.js leg57 wyjscie.jpg "$(cat film/miniatury/wzor_woskowa_wrozba.js)"
EP.capY = 5000; const lt = 2.6; window._T = 2.6;
tapetaB(c, lt); mrok(c, 'rgb(36,30,56)', [[660, 820, 760, SWI, .9]]);
sylw(c, k => goscW(k, 760, 2700, 1.42, lt, { twarz: { knot: 0 }, klucz: false }), '#0B0818', .75, 9);
GO(c, lt, 650, 2560, 1.3, { twarz: { us: .5, tilt: -.05, knot: 1 }, Lp: false, Pp: false }, { kontur: 'rgba(255,226,170,1)', gr: 10, sila: .1 });
mrok(c, 'rgb(150,136,160)', [[700, 900, 620, '255,235,200', 1]]);
wSwietle(c, k => KD(k, lt, 262, 2500, 1.3, { expr: 'fear', tears: true, look: .7, lookY: -.7, tilt: -.06, noBlink: true }, null), { x: 262, w: 420, sw: 1, sila: .04, kontur: 'rgba(255,205,130,.9)', gr: 9 });
kino(c, lt, { bloom: .1, vig: .4, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 270, 338, 540, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'HISTORIE GROZY', 540, 380, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 546); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -92, 880, 184, 26, lg(c, 0, -92, 0, 92, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -78, 852, 156, 18); c.stroke(); txt(c, 'NIE LEJ WOSKU', 0, 6, 100, '#FFF', 900); c.restore();
c.save(); c.translate(710, 1500); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-70, -70); c.lineTo(-40, -150); c.lineTo(20, -70); c.fill(); fillRR(c, -222, -84, 444, 168, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -222, -84, 444, 168, 60, '#FFF'); txt(c, 'TERAZ', 0, -38, 58, '#D01828', 900); txt(c, 'MOJA KOLEJ', 0, 34, 60, '#D01828', 900); c.restore();
