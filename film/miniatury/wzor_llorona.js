const lt=1.3; const KUBAH=Object.assign({},KUBAM);
kanal(c, lt, { boats: true, mistA: .3, ff: .5, mx: 820 });
let rg=c.createRadialGradient(640,1000,40,640,1000,760); rg.addColorStop(0,'rgba(0,0,0,.5)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H);
c.save(); c.shadowColor='rgba(170,200,255,.55)'; c.shadowBlur=60; llorona(c, 640, 2080, 1.18, lt, { turn: 1, wail: .75, shadow: false, drip: true }); c.restore();
c.save(); c.translate(290,1340); fillRR(c,-250,110,500,470,150,"#2A7A8A"); c.strokeStyle="#C9CDD2"; c.lineWidth=8; c.beginPath(); c.moveTo(0,130); c.lineTo(0,580); c.stroke(); c.scale(1.2,1.2); toonHead(c,Object.assign({},KUBAH,{expr:'shock',t:.3,look:1,tears:true}),toonPal(KUBAH)); c.restore();
c.save(); c.translate(660,1490); c.rotate(.03); fillRR(c,-220,-56,440,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(-10,-52); c.lineTo(20,-130); c.lineTo(60,-52); c.fill(); txt(c,'MÓJ SYNU…',0,6,64,'#D7263D',900); c.restore();
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-400,-80,800,160,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'LA LLORONA',0,4,110,'#FFFFFF',900); c.restore();
