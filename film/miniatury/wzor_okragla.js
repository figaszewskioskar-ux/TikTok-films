c.fillStyle='#050507'; c.fillRect(0,0,W,H);
{const g=c.createRadialGradient(540,960,40,540,960,560); g.addColorStop(0,'rgba(200,20,40,.55)'); g.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=g; c.fillRect(0,0,W,H);}
c.save(); c.translate(540,930); c.scale(2.9,2.9); jeffHead(c,.5,{grin:1,look:0}); c.restore();
{const g=c.createRadialGradient(540,960,330,540,960,540); g.addColorStop(0,'rgba(0,0,0,0)'); g.addColorStop(1,'rgba(0,0,0,.95)'); c.fillStyle=g; c.fillRect(0,420,1080,1080);}
c.save(); c.translate(540,1300); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.9)'; c.shadowBlur=30; fillRR(c,-400,-80,800,160,26,'#D7263D'); c.restore();
c.save(); c.translate(540,1300); c.rotate(-.04); txt(c,'NIE OGLĄDAJ',0,8,108,'#FFFFFF',900); c.restore();
