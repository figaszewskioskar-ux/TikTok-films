const t=.7;
c.fillStyle='#07080C'; c.fillRect(0,0,W,H);
{const g=c.createRadialGradient(330,1000,40,330,1000,800); g.addColorStop(0,'rgba(240,210,120,.30)'); g.addColorStop(1,'rgba(0,0,0,0)'); c.fillStyle=g; c.fillRect(0,0,W,H);}
txt(c,'POŁUDNICA',540,90,84,'#FFFFFF',900); txt(c,'projekt postaci · LEGENDY GROZY',540,150,30,'#E8B13A',800);
c.save(); c.beginPath(); rr(c,30,200,600,1500,24); c.clip(); c.save(); c.translate(30,200); c.scale(600/1080,1500/1920); poleZboza(c,t,{hy:1100}); c.restore(); poludnica(c,330,1600,.62,t,{head:{smile:.6}}); for(let k=0;k<14;k++) klos(c,40+k*45,1700,1.3,Math.sin(k)*.15); c.restore();
c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,30,200,600,1500,24); c.stroke();
txt(c,'wys. ok. 2,2 m · unosi się nad zbożem',330,1680,24,'#3A2A10',800);
function pan(y,h,title,fn){ c.save(); c.beginPath(); rr(c,660,y,390,h,20); c.clip(); const g=c.createRadialGradient(855,y+h/2,10,855,y+h/2,h); g.addColorStop(0,'#2E2A20'); g.addColorStop(1,'#08080C'); c.fillStyle=g; c.fillRect(660,y,390,h); fn(); c.restore(); c.strokeStyle='#E8B13A'; c.lineWidth=3; rr(c,660,y,390,h,20); c.stroke(); fillRR(c,660,y+h-46,390,46,0,'rgba(0,0,0,.7)'); txt(c,title,855,y+h-14,26,'#FFFFFF',900); }
pan(200,380,'TWARZ – zadaje zagadkę',()=>{ c.save(); c.translate(855,430); c.scale(.62,.62); poludnicaHead(c,t,{smile:.35,glow:.6}); c.restore(); });
pan(600,380,'ATAK – krzyk w południe',()=>{ c.save(); c.translate(855,820); c.scale(.6,.6); c.rotate(.1); poludnicaHead(c,t,{open:1,glow:1.4}); c.restore(); });
pan(1000,380,'ZZA ZBOŻA',()=>{ c.save(); c.translate(660,1000); c.scale(390/1080,380/1920*1.6); poleZboza(c,t,{hy:500}); c.restore(); c.save(); c.translate(855,1230); c.scale(.5,.5); poludnicaHead(c,t,{smile:.9,glow:1}); c.restore(); for(let k=0;k<12;k++) klos(c,670+k*34,1340,1.1,Math.sin(k*2)*.2); });
pan(1400,300,'REKWIZYTY',()=>{ sierp(c,750,1590,.55,.2); c.save(); c.translate(940,1520); c.scale(.55,.55); for (let k=0;k<13;k++){const a=Math.PI+k/12*Math.PI; klos(c,Math.cos(a)*128,Math.sin(a)*52,1.1,(a-Math.PI*1.5)*.9);} for(let k=0;k<7;k++){const a=Math.PI+(k+.5)/7*Math.PI; if(k%2) mak(c,Math.cos(a)*124,Math.sin(a)*50,20); else chaber(c,Math.cos(a)*124,Math.sin(a)*50,20);} c.restore(); txt(c,"sierp",750,1625,22,'#E8E4DA',800); txt(c,"wianek",940,1625,22,'#E8E4DA',800); });
txt(c,'Lniana biała suknia z czerwonym haftem · wianek z kłosów, chabrów i maków',540,1770,24,'#E8E4DA',700);
txt(c,'Pojawia się w samo południe. Kto nie odgadnie zagadki…',540,1815,26,'#E8B13A',800);
