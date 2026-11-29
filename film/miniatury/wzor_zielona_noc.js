const lt=0.5; domekIn(c, lt, { old: true, dark: .5, lx: 760, ly: 800 });
c.fillStyle='rgba(0,0,0,.55)'; c.fillRect(0,0,W,H);
// zielona poświata za duchem
c.save(); c.globalCompositeOperation='lighter'; const rg=c.createRadialGradient(760,820,40,760,820,620); rg.addColorStop(0,'rgba(60,255,140,.45)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H); c.restore();
// zabite deskami drzwi z 13 w tle po lewej
c.save(); c.translate(150,960); fillRR(c,-110,-260,220,520,6,'#3A2A1E'); c.fillStyle='#6A5034'; for (const [a,y] of [[.3,-150],[-.25,-20],[.2,120]]) { c.save(); c.translate(0,y); c.rotate(a); fillRR(c,-130,-14,260,28,4,'#6A5034'); c.restore(); } fillRR(c,-50,-240,100,60,6,'#E8E0C8'); txt(c,'13',0,-208,44,'#C81E28',900); c.restore();
// duch: duży, tuż nad Kubą
c.save(); c.translate(760,830); c.rotate(-.12); c.scale(2.05,2.05); duchChlopiec(c, lt, { grin: 1 }); c.restore();
for (const [ex,ey] of [[640,856],[860,826]]) { c.save(); c.shadowColor='#40FF90'; c.shadowBlur=40; circ(c,ex,ey,16,'#8AFFC0'); c.restore(); circ(c,ex+5,ey-5,5,'#FFFFFF'); }
c.save(); c.translate(760,830); c.rotate(-.12); c.fillStyle='#EAE6D2'; for (let k=-7;k<=7;k++){ const x=k*22, y=196+(1-Math.pow(k/8,2))*28; c.beginPath(); c.moveTo(x-9,y); c.lineTo(x+9,y); c.lineTo(x,y+26); c.fill(); } c.restore();
// Kuba: wielka głowa z przodu
c.save(); c.translate(300,1500); fillRR(c,-260,120,520,500,160,'#3E6FB0'); c.save(); c.beginPath(); rr(c,-260,120,520,500,160); c.clip(); c.fillStyle='#2E5A94'; for (let k=0;k<6;k++) c.fillRect(-260,170+k*70,520,26); c.restore(); c.fillStyle='#EDEDE8'; c.beginPath(); c.moveTo(-90,120); c.lineTo(0,220); c.lineTo(90,120); c.fill(); c.scale(1.25,1.25); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
// pasta na czole Kuby (napis 13 + spływająca)
c.save(); c.translate(20,40); c.translate(270,1400); c.scale(.85,.85); c.translate(-270,-1400); c.lineCap='round'; c.lineJoin='round'; c.strokeStyle='#E6FFF0'; c.shadowColor='rgba(120,255,180,.7)'; c.shadowBlur=14; c.lineWidth=20; c.beginPath(); c.moveTo(200,1340); c.lineTo(230,1325); c.lineTo(230,1420); c.moveTo(280,1330); c.quadraticCurveTo(340,1310,340,1350); c.quadraticCurveTo(340,1372,300,1375); c.quadraticCurveTo(350,1380,348,1410); c.quadraticCurveTo(340,1440,284,1425); c.stroke(); c.lineWidth=12; c.beginPath(); c.moveTo(230,1420); c.lineTo(232,1470); c.moveTo(340,1420); c.lineTo(338,1458); c.stroke(); c.restore();
// szara ręka ducha z tubką nad czołem Kuby
c.save(); c.lineCap='round'; for (const [w,col] of [[48,'#2E3638'],[36,'#B8C4C4']]) { c.strokeStyle=col; c.lineWidth=w; c.beginPath(); c.moveTo(1100,1320); c.quadraticCurveTo(760,1260,520,1340); c.stroke(); } for (let f=0; f<4; f++) for (const [w,col] of [[20,'#2E3638'],[12,'#B8C4C4']]) { c.strokeStyle=col; c.lineWidth=w; c.beginPath(); c.moveTo(520,1340); c.quadraticCurveTo(470,1310+f*16,450-f*4,1350+f*20); c.stroke(); } c.restore();
c.save(); c.translate(440,1340); c.rotate(.55); fillRR(c,-110,-28,220,56,18,'#2AA06A'); fillRR(c,-140,-18,40,36,8,'#F2F2F2'); fillRR(c,-60,-16,90,32,8,'rgba(255,255,255,.85)'); c.restore();
c.save(); c.strokeStyle='#E6FFF0'; c.lineWidth=14; c.lineCap='round'; c.beginPath(); c.moveTo(360,1290); c.quadraticCurveTo(330,1340,345,1400); c.stroke(); c.restore();
NIGHT(c,.25,560,1100,800);
// dymek
c.save(); c.translate(800,1590); c.rotate(.03); fillRR(c,-230,-62,460,124,36,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(-10,-58); c.lineTo(20,-130); c.lineTo(50,-58); c.fill(); txt(c,'TERAZ TY…',0,6,64,'#D7263D',900); c.restore();
// tytuł
c.save(); c.translate(540,290); c.rotate(-.02); fillRR(c,-330,-44,660,88,44,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,44,'#14161B',900); c.restore();
c.save(); c.translate(540,460); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-470,-95,940,190,22,'#D7263D'); c.restore();
c.save(); c.translate(540,460); c.rotate(-.04); txt(c,'ZIELONA NOC',0,8,112,'#FFFFFF',900); c.restore();
