const lt=0.6; wioska(c, lt, {});
c.fillStyle='rgba(0,0,10,.45)'; c.fillRect(0,0,W,H);
c.save(); c.globalCompositeOperation='lighter'; const rg=c.createRadialGradient(640,900,40,640,900,680); rg.addColorStop(0,'rgba(255,90,30,.28)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H); c.restore();
// łańcuch z dzwonkami w tle
kChain(c, 80, 760, 1000, 700, 90, lt); for (let k=0;k<6;k++) kBell(c, 150+k*150, 780+Math.sin(k*1.3)*30, 1.5, lt, k);
c.save(); c.translate(640, 960); c.rotate(.05); c.scale(2.1, 2.1); krampusHead(c, lt, { open: .9, tongue: 1, glow: 1, look: -1 }); c.restore();
c.save(); c.translate(290,1340); fillRR(c,-250,110,500,470,150,'#3E6FB0'); c.save(); c.beginPath(); rr(c,-250,110,500,470,150); c.clip(); c.fillStyle='#2E5A94'; for (let k=0;k<6;k++) c.fillRect(-250,160+k*66,500,24); c.restore(); c.fillStyle='#EDEDE8'; c.beginPath(); c.moveTo(-84,110); c.lineTo(0,205); c.lineTo(84,110); c.fill(); c.scale(1.2,1.2); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
snowfall(c, lt, 60, .6);
NIGHT(c,.15,560,1000,900);
c.save(); c.translate(670,1450); c.rotate(.03); fillRR(c,-250,-56,500,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(0,-52); c.lineTo(40,-120); c.lineTo(60,-52); c.fill(); txt(c,'BYŁEŚ NIEGRZECZNY…',0,6,36,'#D7263D',900); c.restore();
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-370,-88,740,176,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'KRAMPUS',0,8,120,'#FFFFFF',900); c.restore();
