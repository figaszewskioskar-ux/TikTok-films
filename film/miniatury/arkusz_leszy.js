const t=.7;
c.fillStyle='#07080C'; c.fillRect(0,0,W,H);
txt(c,'LESZY',540,90,90,'#FFFFFF',900); txt(c,'projekt postaci · LEGENDY GROZY',540,150,30,'#E8B13A',800);
c.save(); c.beginPath(); rr(c,30,200,600,1500,24); c.clip(); c.save(); c.translate(30,200); c.scale(600/1080,1500/1920); lasZima(c,t,{tracks:14,leszy:{x:540,y:1820,s:.88,head:{grin:.8}},dark:.3,lights:[{x:540,y:500,r:500,a:.6}]}); c.restore(); c.restore();
c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,30,200,600,1500,24); c.stroke();
txt(c,'wysoki jak świerk albo niski jak trawa',330,1680,24,'#C9CDD2',800);
function pan(y,h,title,fn){ c.save(); c.beginPath(); rr(c,660,y,390,h,20); c.clip(); const g=c.createRadialGradient(855,y+h/2,10,855,y+h/2,h); g.addColorStop(0,'#1E2A26'); g.addColorStop(1,'#08080C'); c.fillStyle=g; c.fillRect(660,y,390,h); fn(); c.restore(); c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,660,y,390,h,20); c.stroke(); fillRR(c,660,y+h-46,390,46,0,'rgba(0,0,0,.7)'); txt(c,title,855,y+h-14,26,'#FFFFFF',900); }
pan(200,380,'TWARZ – kora i mech',()=>{ c.save(); c.translate(855,450); c.scale(.55,.55); leszyHead(c,t,{grin:.3}); c.restore(); });
pan(600,380,'WOŁA GŁOSEM DZIADKA',()=>{ c.save(); c.translate(855,850); c.scale(.55,.55); leszyHead(c,t,{grin:1}); c.restore(); });
pan(1000,380,'MIĘDZY DRZEWAMI',()=>{ c.save(); c.translate(660,1000); c.scale(390/1080,380/1080); c.translate(0,-500); lasZima(c,t,{leszy:{x:700,y:1250,s:.42,head:{grin:.6}},fog:true}); c.restore(); });
pan(1400,300,'OCHRONA',()=>{ c.save(); c.translate(760,1530); fillRR(c,-70,-50,140,90,40,'#C8202E'); fillRR(c,-80,20,160,40,16,'#A81A26'); c.strokeStyle='#FFFFFF'; c.lineWidth=4; c.setLineDash([8,6]); c.beginPath(); c.moveTo(-60,0); c.lineTo(60,0); c.stroke(); c.setLineDash([]); circ(c,0,-70,24,'#F2EEE4'); c.restore(); txt(c,'czapka na lewą stronę',760,1650,20,'#E8E4DA',800); for(let k=0;k<10;k++){const a=k/10*6.283; ell(c,960+Math.cos(a)*60,1540+Math.sin(a)*40,7,12,'rgba(220,230,255,.7)');} txt(c,'ślady w kółko',960,1650,20,'#E8E4DA',800); });
txt(c,'Kora, mech, huby · świecące oczy w sękach · palce jak gałęzie',540,1770,24,'#E8E4DA',700);
txt(c,'Woła cię po imieniu głosem bliskich. Prowadzi w kółko.',540,1815,26,'#E8B13A',800);
