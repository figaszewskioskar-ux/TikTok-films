const lt=0.6;
// tło: ciemny przedpokój + czerwona poświata
c.save(); c.scale(1920/1080, 1920/1080); c.translate(0,-380); kubaHall(c, lt, {}); c.restore();
c.fillStyle='rgba(0,0,8,.86)'; c.fillRect(0,0,YW,YH);
c.save(); c.globalCompositeOperation='lighter'; let rg=c.createRadialGradient(1400,520,40,1400,520,900); rg.addColorStop(0,'rgba(255,30,40,.45)'); rg.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=rg; c.fillRect(0,0,YW,YH); c.restore();
// OGROMNA twarz Momo po prawej (przycięta)
c.save(); c.translate(1430,500); c.rotate(-.08); c.scale(2.4,2.4); momoHead(c, lt, { open: .95, glow: true, look: -1 }); c.restore();
// świecące oczy
for (const [x,y] of [[1280,370],[1570,345]]) { c.save(); c.globalCompositeOperation='lighter'; rg=c.createRadialGradient(x,y,5,x,y,170); rg.addColorStop(0,'rgba(255,230,120,.55)'); rg.addColorStop(1,'rgba(255,230,120,0)'); c.fillStyle=rg; c.fillRect(x-170,y-170,340,340); c.restore(); }
// Kuba z bliska, krzyczy
c.save(); c.translate(390,820); fillRR(c,-300,150,600,500,170,'#3E6FB0'); c.save(); c.beginPath(); rr(c,-300,150,600,500,170); c.clip(); c.fillStyle='#2E5A94'; for (let k=0;k<6;k++) c.fillRect(-300,200+k*70,600,26); c.restore(); c.fillStyle='#EDEDE8'; c.beginPath(); c.moveTo(-90,150); c.lineTo(0,250); c.lineTo(90,150); c.fill(); c.scale(1.5,1.5); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
c.save(); c.globalCompositeOperation='lighter'; rg=c.createRadialGradient(560,900,10,560,900,420); rg.addColorStop(0,'rgba(140,170,255,.35)'); rg.addColorStop(1,'rgba(140,170,255,0)'); c.fillStyle=rg; c.fillRect(140,480,840,840); c.restore();
// telefon z wiadomością
c.save(); c.translate(800,770); c.rotate(.1); fillRR(c,-130,-230,260,460,28,'#14161B'); fillRR(c,-116,-216,232,432,20,'#121826'); txt(c,'4:20',0,-150,58,'#FFFFFF',900); fillRR(c,-104,-80,208,120,22,'#2C2E36'); txt(c,'Opiekun',0,-52,22,'#9AA2AB',800); txt(c,'Tęskniłeś,',0,-14,30,'#FFFFFF',900); txt(c,'Kuba?',0,22,30,'#FFFFFF',900); c.restore();
// czerwone kółko wokół wiadomości + strzałka
c.save(); c.strokeStyle='#FF2A35'; c.lineWidth=12; c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=14; c.beginPath(); c.ellipse(796,745,170,110,.1,0,7); c.stroke(); c.restore();
// TEKST
c.save(); c.translate(520,150); c.rotate(-.03); c.lineJoin='round'; c.font='900 130px Inter, sans-serif'; c.textAlign='center'; c.textBaseline='middle'; c.lineWidth=26; c.strokeStyle='#000'; c.strokeText('NIE ODPISUJ!',0,0); c.fillStyle='#FFE600'; c.fillText('NIE ODPISUJ!',0,0); c.restore();
c.save(); c.translate(400,320); c.rotate(-.04); c.shadowColor='rgba(0,0,0,.7)'; c.shadowBlur=24; fillRR(c,-250,-58,500,116,22,'#D7263D'); c.shadowBlur=0; txt(c,'MOMO 2',0,6,92,'#FFFFFF',900); c.restore();
