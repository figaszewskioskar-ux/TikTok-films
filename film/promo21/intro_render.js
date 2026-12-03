// Renderuje otwarcie-zwiastun: ujęcia z naszych filmów (bez napisów) + nakładki tekstowe, 30 kl./s
const { chromium } = require('playwright'); const fs = require('fs');
const SHOTS = [['leg27', 50.0, 2.2], ['leg26', 66.5, .8], ['leg25', 42.3, .8], ['leg24', 68.4, .8], ['leg27', 72.3, .8], ['leg26', 64.8, .8], ['leg25', 91.6, .8]];
(async () => { const out = process.argv[2]; fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); let n = 0, T = 0;
 for (let si = 0; si < SHOTS.length; si++) { const [ep, t0, dur] = SHOTS[si]; const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file:///home/user/TikTok-films/film/film.html?ep=' + ep); await p.waitForFunction(() => window.FILM); await p.evaluate(() => window.FILM.ready); await p.evaluate(() => { window.EP.captions = false; });
  const nf = Math.round(dur * 30);
  for (let f = 0; f < nf; f++) { const lt = f / 30, gt = T + lt;
   await p.evaluate(([t, si, lt, gt]) => { FILM.renderFrame(t); const c = document.getElementById('cv').getContext('2d'); const W = 1080, H = 1920;
    // gradacja: kontrast i chłodna noc, ziarno, pasy kinowe
    c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(120,140,190,.35)'; c.fillRect(0, 0, W, H); c.restore();
    for (let k = 0; k < 900; k++) { const x = Math.random() * W, y = Math.random() * H; c.fillStyle = Math.random() > .5 ? 'rgba(255,255,255,.06)' : 'rgba(0,0,0,.08)'; c.fillRect(x, y, 2, 2); }
    const v = c.createRadialGradient(540, 960, 400, 540, 960, 1150); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.75)'); c.fillStyle = v; c.fillRect(0, 0, W, H);
    c.fillStyle = '#000'; c.fillRect(0, 0, W, 170); c.fillRect(0, H - 170, W, 170);
    const T = (s, x, y, size, col, a = 1, w = 900, ls = 0) => { c.save(); c.globalAlpha = a; c.font = `${w} ${size}px Inter, system-ui, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = size * .14; c.strokeStyle = 'rgba(0,0,0,.85)'; c.strokeText(s, x, y); c.fillStyle = col; c.fillText(s, x, y); c.restore(); };
    if (si === 0) { const k = Math.min(1, lt / 1.8), e = 1 - Math.pow(1 - k, 3), num = Math.round(e * 1000000); const s = num.toLocaleString('pl-PL').replace(/ /g, ' ') + (k >= 1 ? '+' : ''); T(s, 540, 380, 128, '#D4FF3A', Math.min(1, lt / .2)); T('WYŚWIETLEŃ', 540, 500, 64, '#FFFFFF', Math.min(1, lt / .4)); }
    else { T('Z NASZYCH FILMÓW', 540, 260, 34, '#D4FF3A', .9, 800); if (si >= 4) T('BEZ ANIMATORA. BEZ MONTAŻU.', 540, 1700, 48, '#FFFFFF', Math.min(1, (gt - 4.6) / .3)); }
    if (lt < .08 && si > 0) { c.fillStyle = 'rgba(255,255,255,.55)'; c.fillRect(0, 0, W, H); }
    if (si === 6 && lt > .55) { c.fillStyle = `rgba(0,0,0,${Math.min(1, (lt - .55) / .25)})`; c.fillRect(0, 0, W, H); }
   }, [t0 + lt, si, lt, gt]);
   await p.locator('#cv').screenshot({ path: `${out}/i${String(n++).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 88 }); }
  T += dur; await p.close(); }
 await b.close(); console.log('frames', n); })();
