// okładka reklamy Warsztatu Grozy: pół szkic, pół gotowy film – node film/miniatury/render.js reklama49 wyjscie.jpg "$(cat film/miniatury/wzor_reklama49.js)"
EP.capY = 5000; const lt = 2.6, G = (k, g, z) => dziecko(k, 545, 2990, 3.0, lt, { szkic: z, kto: 'on', golo: true, oczy: 1, tilt: .03, usm: g, kaluza: false }), P = () => { c.beginPath(); c.moveTo(-10, -10); c.lineTo(610, -10); c.lineTo(500, H + 10); c.lineTo(-10, H + 10); c.closePath(); };
klatkaB(c, lt, {}); wSwietle(c, k => G(k, 1), { x: 540, w: 700, sw: 1, sila: .45, cien: '4,6,30', kontur: 'rgba(150,175,255,.95)', gr: 9 }); mrok(c, 'rgb(44,48,96)', [[620, 1000, 900, '210,220,255', 1.2]]); blask(c, 640, 960, 760, '110,140,255', .3); platki(c, lt, 46, .8, 60);
c.save(); P(); c.clip(); kartka(c, lt); szkic(c, 0, k => G(k, 1, true), 1);
c.restore();
olowek(c, 300, 1475, 2.35, 1.5);
c.save(); c.shadowColor = 'rgba(255,214,60,.9)'; c.shadowBlur = 50; c.strokeStyle = '#FFD23F'; c.lineWidth = 16; c.beginPath(); c.moveTo(610, -10); c.lineTo(500, H + 10); c.stroke(); c.restore();

kino(c, lt, { bloom: .22, vig: .3, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 190, 262, 700, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'WARSZTAT GROZY + AI', 540, 304, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 480); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -450, -122, 900, 244, 26, lg(c, 0, -122, 0, 122, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -436, -108, 872, 216, 18); c.stroke(); txt(c, 'ZRÓB WŁASNY', 0, -48, 96, '#FFF', 900); txt(c, 'HORROR', 0, 52, 116, '#FFF', 900); c.restore();
c.save(); c.translate(690, 1500); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-60, -80); c.lineTo(-40, -170); c.lineTo(30, -70); c.fill(); fillRR(c, -232, -96, 464, 196, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -232, -96, 464, 196, 60, '#FFF'); txt(c, 'BYŁEM TYLKO', 0, -38, 58, '#D01828', 900); txt(c, 'SZKICEM…', 0, 40, 74, '#D01828', 900); c.restore();
