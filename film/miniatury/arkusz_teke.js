const t=.7;
c.fillStyle='#07080C'; c.fillRect(0,0,W,H);
{const g=c.createRadialGradient(330,1000,40,330,1000,800); g.addColorStop(0,'rgba(90,120,180,.25)'); g.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=g; c.fillRect(0,0,W,H);}
txt(c,'TEKE TEKE',540,90,84,'#FFFFFF',900); txt(c,'projekt postaci · LEGENDY GROZY',540,150,30,'#E8B13A',800);
c.save(); c.beginPath(); rr(c,30,200,600,1500,24); c.clip(); c.save(); c.translate(30,200); c.scale(600/1080,1500/1920); przystanekNoc(c,t,{teke:{x:540,y:1640,s:.72,head:{grin:.7}}}); c.restore(); c.restore();
c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,30,200,600,1500,24); c.stroke();
txt(c,'pełznie po torach na łokciach · teke, teke…',330,1680,24,'#C9CDD2',800);
function pan(y,h,title,fn){ c.save(); c.beginPath(); rr(c,660,y,390,h,20); c.clip(); const g=c.createRadialGradient(855,y+h/2,10,855,y+h/2,h); g.addColorStop(0,'#1E2230'); g.addColorStop(1,'#08080C'); c.fillStyle=g; c.fillRect(660,y,390,h); fn(); c.restore(); c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,660,y,390,h,20); c.stroke(); fillRR(c,660,y+h-46,390,46,0,'rgba(0,0,0,.7)'); txt(c,title,855,y+h-14,26,'#FFFFFF',900); }
pan(200,380,'TWARZ – patrzy spod grzywki',()=>{ c.save(); c.translate(855,400); c.scale(1.0,1.0); tekeHead(c,t,{grin:.35}); c.restore(); });
pan(600,380,'ATAK – krzyk',()=>{ c.save(); c.translate(855,790); c.scale(.95,.95); c.rotate(-.15); tekeHead(c,t,{open:1}); c.restore(); });
pan(1000,380,'W ŚWIETLE LATARNI',()=>{ c.save(); c.translate(660,1000); c.scale(390/1080,380/1080); przystanekNoc(c,t,{lamp:.7,snow:false}); c.restore(); teke(c,820,1330,.32,t,{speed:1,crawl:1.2,head:{grin:.9}}); });
pan(1400,300,'REKWIZYTY',()=>{ fillRR(c,690,1440,200,100,10,'#0A0A0C'); txt(c,'8 ▸ PĘTLA',790,1470,20,'#FFB020',900); txt(c,'∞ min',790,1510,30,'#FF3A30',900); c.strokeStyle='#6A7080'; c.lineWidth=6; for(const yy of [1450,1530]){c.beginPath(); c.moveTo(920,yy); c.lineTo(1040,yy); c.stroke();} c.strokeStyle='rgba(220,220,230,.6)'; c.lineWidth=3; for(let k=0;k<5;k++){c.beginPath(); c.moveTo(930+k*22,1470); c.lineTo(944+k*22,1520); c.stroke();} txt(c,'tablica',790,1625,22,'#E8E4DA',800); txt(c,'ślady',980,1625,22,'#E8E4DA',800); });
txt(c,'Szkolny sweter z kołnierzykiem · czarne mokre włosy · brak nóg (ukryte w cieniu)',540,1770,24,'#E8E4DA',700);
txt(c,'Pojawia się nocą na torach. Słychać ją, zanim ją widać.',540,1815,26,'#E8B13A',800);
