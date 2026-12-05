const lt=0.6;
// tło: przedpokój Kuby rozciągnięty na szerokość, mocno przyciemniony
c.save(); c.scale(1920/1080, 1920/1080); c.translate(0,-380); kubaHall(c, lt, {}); c.restore();
c.fillStyle='rgba(0,0,12,.8)'; c.fillRect(0,0,YW,YH);
c.save(); c.globalCompositeOperation='lighter'; const rg=c.createRadialGradient(1300,420,40,1300,420,700); rg.addColorStop(0,'rgba(120,160,255,.32)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,YW,YH); c.restore();
// Momo po prawej, duża
momoFigure(c, 1390, 2130, 1.12, lt, { look: -1, tilt: .08, open: .6, glow: true });
// Kuba z bliska po lewej
c.save(); c.translate(430,700); fillRR(c,-300,150,600,500,170,'#3E6FB0'); c.save(); c.beginPath(); rr(c,-300,150,600,500,170); c.clip(); c.fillStyle='#2E5A94'; for (let k=0;k<6;k++) c.fillRect(-300,200+k*70,600,26); c.restore(); c.fillStyle='#EDEDE8'; c.beginPath(); c.moveTo(-90,150); c.lineTo(0,250); c.lineTo(90,150); c.fill(); c.scale(1.45,1.45); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
// telefon 4:20
c.save(); c.translate(720,900); c.rotate(.12); fillRR(c,-75,-130,150,260,18,'#14161B'); fillRR(c,-64,-118,128,236,12,'#1E2A4A'); txt(c,'4:20',0,-40,44,'#FFFFFF',900); fillRR(c,-54,4,108,52,10,'#2C2E36'); txt(c,'Opiekun',0,32,19,'#FFFFFF',800); c.globalCompositeOperation='lighter'; const g=c.createRadialGradient(0,0,10,0,0,280); g.addColorStop(0,'rgba(140,170,255,.35)'); g.addColorStop(1,'rgba(140,170,255,0)'); c.fillStyle=g; c.fillRect(-280,-280,560,560); c.restore();
NIGHT(c,.2,1000,600,1100);
// dymek
c.save(); c.translate(1720,250); c.rotate(.03); fillRR(c,-190,-62,380,124,40,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(-120,40); c.lineTo(-210,130); c.lineTo(-40,58); c.fill(); txt(c,'ZAGRAMY?',0,8,58,'#D7263D',900); c.restore();
// tytuł
c.save(); c.translate(470,120); c.rotate(-.02); fillRR(c,-330,-44,660,88,44,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,5,46,'#14161B',900); c.restore();
c.save(); c.translate(470,290); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=36; fillRR(c,-420,-105,840,210,26,'#D7263D'); c.restore();
c.save(); c.translate(470,290); c.rotate(-.04); txt(c,'MOMO 2',0,10,150,'#FFFFFF',900); c.restore();
