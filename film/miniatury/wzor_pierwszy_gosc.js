// miniaturka PIERWSZY GOŚĆ ROKU: Bosy Gość w drzwiach i Kuba – node film/miniatury/render.js leg58 wyjscie.jpg "$(cat film/miniatury/wzor_pierwszy_gosc.js)"
EP.capY = 5000; const lt = 2.6; window._T = 2.6;
sien(c, lt, { uch: 1, poroze: false }); mrok(c, 'rgb(74,78,128)', [[700, 900, 760, MR, .9], [120, 1500, 700, OG, .6]]);
sladyW(c, 9, [[560, 1640], [470, 1740]], 1);
BO(c, lt, 700, 2630, 1.12, { twarz: { us: .5, tilt: -.05 } }, { kontur: 'rgba(225,238,255,1)', gr: 10, sila: .08 });
mrok(c, 'rgb(160,164,200)', [[700, 980, 640, '225,236,255', 1]]);
KP(c, lt, 225, 2500, 1.24, { expr: 'fear', tears: true, look: .7, lookY: -.6, tilt: -.06, noBlink: true }, { w: 420, sw: 1, sila: .04, kontur: 'rgba(255,205,130,.95)', gr: 9 });
kino(c, lt, { bloom: .1, vig: .4, grain: .02 });
c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 18; fillRR(c, 270, 338, 540, 84, 42, '#FFD23F'); c.shadowColor = 'transparent'; txt(c, 'HISTORIE GROZY', 540, 380, 54, '#14161B', 900); c.restore();
c.save(); c.translate(540, 536); c.rotate(-.025); c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 34; c.shadowOffsetY = 14; fillRR(c, -440, -84, 880, 168, 26, lg(c, 0, -92, 0, 92, [[0, '#E3202F'], [1, '#A80E1C']])); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 6; rr(c, -426, -70, 852, 140, 18); c.stroke(); txt(c, 'NIE OTWIERAJ', 0, 6, 104, '#FFF', 900); c.restore();
c.save(); c.translate(700, 1508); c.rotate(-.03); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-70, -60); c.lineTo(-30, -150); c.lineTo(20, -60); c.fill(); fillRR(c, -232, -76, 464, 152, 60, '#FFF'); c.shadowColor = 'transparent'; fillRR(c, -232, -76, 464, 152, 60, '#FFF'); txt(c, 'JUŻ ZOSTAJĘ', 0, 4, 62, '#D01828', 900); c.restore();
