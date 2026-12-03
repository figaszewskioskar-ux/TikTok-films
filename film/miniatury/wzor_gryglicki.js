const lt=0.5; walWisla(c, lt, { dark: .55 });
c.fillStyle='rgba(0,0,8,.45)'; c.fillRect(0,0,W,H);
c.save(); c.globalCompositeOperation='lighter'; const rg=c.createRadialGradient(640,820,40,640,820,700); rg.addColorStop(0,'rgba(255,40,40,.28)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,W,H); c.restore();
// wielka głowa Gryglickiego w kapturze za Kubą
c.save(); c.translate(640, 930); c.rotate(.12); c.scale(2.35, 2.35); gryHead(c, lt, { mouth: .45, look: -1 }); c.restore();
// Kuba z przodu
c.save(); c.translate(300,1330); fillRR(c,-250,110,500,470,150,'#5E7A3A'); c.save(); c.beginPath(); rr(c,-250,110,500,470,150); c.clip(); c.strokeStyle='rgba(0,0,0,.35)'; c.lineWidth=6; c.beginPath(); c.moveTo(0,130); c.lineTo(0,600); c.stroke(); c.restore(); c.fillStyle='#4E6830'; c.beginPath(); c.moveTo(-84,110); c.lineTo(0,190); c.lineTo(84,110); c.fill(); c.scale(1.2,1.2); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba',home:false})); c.restore();
// długie blade palce na ramieniu Kuby
c.save(); c.translate(585, 1395); c.rotate(.95); const sk='#D6D2CA'; fillRR(c,-40,-120,80,110,30,'#15151A'); fillRR(c,-34,-20,68,66,22,sk); for(let f=0;f<4;f++){ c.save(); c.translate(-26+f*17,40); c.rotate((f-1.5)*.08); fillRR(c,-6,0,12,120+(f===1||f===2?26:0),6,sk); c.fillStyle='rgba(30,26,26,.6)'; c.fillRect(-5,112+(f===1||f===2?26:0),10,8); c.restore(); } c.restore();
NIGHT(c,.25,600,1000,800);
// ramka VHS
c.fillStyle='rgba(0,0,0,.18)'; for(let y=0;y<H;y+=6) c.fillRect(0,y,W,2);
circ(c,110,262,16,'#FF2A35'); txt(c,'REC',140,264,38,'#FFFFFF',900,'left'); txt(c,'TARCHOMIN · 03:00',900,264,30,'#FFFFFF',800,'right');
c.strokeStyle='rgba(255,255,255,.75)'; c.lineWidth=6; for(const [x,y,dx,dy] of [[70,220,1,1],[1010,220,-1,1],[70,1540,1,-1],[1010,1540,-1,-1]]){ c.beginPath(); c.moveTo(x,y+dy*60); c.lineTo(x,y); c.lineTo(x+dx*60,y); c.stroke(); }
// dymek
c.save(); c.translate(700,1330); c.rotate(.03); fillRR(c,-210,-56,420,112,34,'#FFFFFF'); c.fillStyle='#FFFFFF'; c.beginPath(); c.moveTo(-10,-52); c.lineTo(30,-120); c.lineTo(50,-52); c.fill(); txt(c,'TO JA, KUBA…',0,6,46,'#D7263D',900); c.restore();
// tytuł
c.save(); c.translate(510,380); c.rotate(-.02); fillRR(c,-300,-40,600,80,40,'#FFD23F'); txt(c,'POLSKIE LEGENDY GROZY',0,4,40,'#14161B',900); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=30; fillRR(c,-400,-88,800,176,22,'#D7263D'); c.restore();
c.save(); c.translate(510,530); c.rotate(-.04); txt(c,'GRYGLICKI',0,8,110,'#FFFFFF',900); c.restore();
