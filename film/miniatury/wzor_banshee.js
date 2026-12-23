const lt=1.3;
oknoWidok(c, lt, {}); c.save(); c.beginPath(); c.rect(110,300,860,1180); c.clip(); c.shadowColor='rgba(220,40,50,.6)'; c.shadowBlur=80; banshee(c, 730, 2250, 1.55, lt, { look: 0, glow: true, scream: .75, hands: true }); c.restore(); c.fillStyle='#2A1C14'; c.fillRect(530,300,20,1180); c.fillRect(110,880,860,20);
let rg=c.createRadialGradient(640,950,60,640,950,820); rg.addColorStop(0,'rgba(0,0,0,0)'); rg.addColorStop(1,'rgba(0,0,0,.6)'); c.fillStyle=rg; c.fillRect(0,0,W,H);
c.save(); c.translate(290,1340); fillRR(c,-250,110,500,470,150,"#B8303A"); c.strokeStyle="#C9CDD2"; c.lineWidth=8; c.beginPath(); c.moveTo(0,130); c.lineTo(0,580); c.stroke(); c.scale(1.2,1.2); toonHead(c,Object.assign({},KUBA_I,{expr:'shock',t:.3,look:1,tears:true}),toonPal(KUBA_I)); c.restore();
grzebien(c, 500, 1640, .42, -.5, true, lt);
c.save(); c.translate(640,800); c.rotate(.03); fillRR(c,-210,-56,420,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(20,52); c.lineTo(60,130); c.lineTo(90,52); c.fill(); txt(c,'ODDAJ.',0,6,70,'#D7263D',900); c.restore();
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-340,-80,680,160,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'BANSHEE',0,4,120,'#FFFFFF',900); c.restore();
