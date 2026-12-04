c.fillStyle='#0B0C10'; c.fillRect(0,0,W,H);
{const g=c.createRadialGradient(540,1150,60,540,1150,900); g.addColorStop(0,'rgba(215,38,61,.35)'); g.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=g; c.fillRect(0,0,W,H);}
// pigułka
c.save(); c.translate(500,330); fillRR(c,-250,-38,500,76,38,'#FFD23F'); txt(c,'WARSZTAT GROZY',0,4,40,'#14161B',900); c.restore();
// nagłówek
c.save(); c.translate(500,470); c.rotate(-.03); c.shadowColor='rgba(0,0,0,.9)'; c.shadowBlur=24; txt(c,'HORROR',0,0,150,'#FFFFFF',900); c.restore();
c.save(); c.translate(500,610); c.rotate(-.03); fillRR(c,-410,-70,820,140,22,'#D7263D'); txt(c,'JEDNYM ZDANIEM',0,6,86,'#FFFFFF',900); c.restore();
// okno z poleceniem
c.save(); c.translate(0,0); c.shadowColor='rgba(255,230,0,.35)'; c.shadowBlur=40; fillRR(c,80,730,780,170,26,'#16181F'); c.restore();
c.strokeStyle='#FFE600'; c.lineWidth=4; c.beginPath(); rr(c,80,730,780,170,26); c.stroke();
['#FF5F57','#FEBC2E','#28C840'].forEach((k,i)=>{c.fillStyle=k; c.beginPath(); c.arc(118+i*30,765,9,0,7); c.fill();});
c.textAlign='left'; c.font='700 30px monospace'; c.fillStyle='#9AA0AA'; c.fillText('Ty → Claude',220,775);
c.font='800 40px sans-serif'; c.fillStyle='#FFFFFF'; c.fillText('„Zrób horror o Jeffie',112,835); c.fillText(' w nocnym pociągu”',112,880);
{const w=c.measureText(' w nocnym pociągu”').width; c.fillStyle='#FFE600'; c.fillRect(118+w,850,6,38);}
// strzałka
c.fillStyle='#FFE600'; c.beginPath(); c.moveTo(470,925); c.lineTo(530,925); c.lineTo(530,965); c.lineTo(565,965); c.lineTo(500,1020); c.lineTo(435,965); c.lineTo(470,965); c.fill();
// kadr filmu
c.save(); c.beginPath(); rr(c,90,1040,760,520,30); c.clip();
c.save(); c.translate(90,1040); c.scale(760/W,760/W); c.translate(0,-300); korytarzW(c,.5,{off:2}); c.restore();
c.fillStyle='rgba(0,0,8,.3)'; c.fillRect(90,1040,760,520);
c.save(); c.translate(560,1330); c.rotate(.08); c.scale(1.9,1.9); jeffHead(c,.5,{grin:1,look:-1}); c.restore();
c.save(); c.translate(240,1440); c.scale(.95,.95); fillRR(c,-200,60,400,300,120,'#3E6FB0'); toonHead(c,{kind:'kuba',expr:'shock',t:.3,look:1,tears:true},toonPal({kind:'kuba'})); c.restore();
c.restore();
c.strokeStyle='#FFFFFF'; c.lineWidth=6; c.beginPath(); rr(c,90,1040,760,520,30); c.stroke();
c.fillStyle='#D7263D'; c.beginPath(); c.arc(130,1080,12,0,7); c.fill(); c.textAlign='left'; c.font='800 30px sans-serif'; c.fillStyle='#FFF'; c.fillText('GOTOWY FILM',152,1091);
// odznaka
c.save(); c.translate(655,1485); c.rotate(-.05); c.shadowColor='rgba(0,0,0,.8)'; c.shadowBlur=20; fillRR(c,-215,-40,430,80,40,'#FFE600'); c.restore();
c.save(); c.translate(655,1485); c.rotate(-.05); txt(c,'1 MLN+ WYŚWIETLEŃ',0,4,31,'#14161B',900); c.restore();
