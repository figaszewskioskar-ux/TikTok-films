const lt=0.6; salon(c, lt, {});
c.fillStyle='rgba(0,0,10,.62)'; c.fillRect(0,0,W,H);
c.save(); c.globalCompositeOperation='lighter'; let rg=c.createRadialGradient(640,860,40,640,860,700); rg.addColorStop(0,'rgba(255,60,20,.32)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H); c.restore();
// Boruta duży nad Kubą
c.save(); c.translate(650, 930); c.rotate(.05); c.scale(2.0, 2.0); borutaHead(c, lt, { grin: 1, glow: 1, look: -1, hat: true }); c.restore();
// Kuba z bliska, czerwony sweter świąteczny
c.save(); c.translate(290,1340); fillRR(c,-250,110,500,470,150,'#C8202E'); c.save(); c.beginPath(); rr(c,-250,110,500,470,150); c.clip(); c.strokeStyle='#FFFFFF'; c.lineWidth=16; c.beginPath(); for (let k=0;k<=10;k++) c.lineTo(-250+k*50, 240+(k%2?36:0)); c.stroke(); for (let k=0;k<5;k++) txt(c,'❄',-200+k*100,340,40,'#FFFFFF',900); c.restore(); c.scale(1.2,1.2); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
// dukat w dłoni
dukat(c, 560, 1560, 2.2, lt, 1);
snowfall(c, lt, 40, .5);
NIGHT(c,.15,560,1000,900);
// dymek
c.save(); c.translate(690,1430); c.rotate(.03); fillRR(c,-230,-56,460,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(0,-52); c.lineTo(40,-120); c.lineTo(60,-52); c.fill(); txt(c,'ODDAJ, CO MOJE…',0,6,38,'#D7263D',900); c.restore();
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-370,-88,740,176,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'BORUTA',0,8,120,'#FFFFFF',900); c.restore();
