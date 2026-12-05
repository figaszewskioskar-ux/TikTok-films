const lt=0.6; kubaHall(c, lt, {});
c.fillStyle='rgba(0,0,12,.78)'; c.fillRect(0,0,W,H);
c.save(); c.globalCompositeOperation='lighter'; const rg=c.createRadialGradient(660,820,40,660,820,640); rg.addColorStop(0,'rgba(120,160,255,.30)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H); c.restore();
momoFigure(c, 705, 2180, .98, lt, { look: -1, tilt: .08, open: .55, glow: true });
c.save(); c.translate(290,1340); fillRR(c,-250,110,500,470,150,'#3E6FB0'); c.save(); c.beginPath(); rr(c,-250,110,500,470,150); c.clip(); c.fillStyle='#2E5A94'; for (let k=0;k<6;k++) c.fillRect(-250,160+k*66,500,24); c.restore(); c.fillStyle='#EDEDE8'; c.beginPath(); c.moveTo(-84,110); c.lineTo(0,205); c.lineTo(84,110); c.fill(); c.scale(1.2,1.2); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
// telefon w ręce Kuby: 4:20
c.save(); c.translate(400,1720); c.rotate(-.1); fillRR(c,-70,-120,140,240,18,'#14161B'); fillRR(c,-60,-110,120,220,12,'#1E2A4A'); txt(c,'4:20',0,-40,40,'#FFFFFF',900); fillRR(c,-50,0,100,50,10,'#2C2E36'); txt(c,'Opiekun',0,30,18,'#FFFFFF',800); const g=c.createRadialGradient(0,0,10,0,0,260); g.addColorStop(0,'rgba(140,170,255,.35)'); g.addColorStop(1,'rgba(140,170,255,0)'); c.globalCompositeOperation='lighter'; c.fillStyle=g; c.fillRect(-260,-260,520,520); c.restore();
NIGHT(c,.3,600,1100,850);
c.save(); c.translate(300,960); c.rotate(-.03); fillRR(c,-220,-56,440,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(200,-20); c.lineTo(290,10); c.lineTo(200,30); c.fill(); txt(c,'ZAGRAMY?',0,6,52,'#D7263D',900); c.restore();
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-370,-88,740,176,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'MOMO 2',0,8,120,'#FFFFFF',900); c.restore();
