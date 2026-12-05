// Miniaturka YouTube 1920x1080 (zapis 1280x720 przez ffmpeg): node film/miniatury/render_yt.js ep out.jpg "$(cat wzor.js)"
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [ep, out, code] = process.argv.slice(2); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file:///home/user/TikTok-films/film/film.html?ep=' + ep); await p.waitForFunction(() => window.FILM); await p.evaluate(() => window.FILM.ready);
  const d = await p.evaluate((code) => { const cv = document.createElement('canvas'); cv.width = 1920; cv.height = 1080; const c = cv.getContext('2d'); (new Function('c', 'YW', 'YH', code))(c, 1920, 1080); return cv.toDataURL('image/jpeg', .93).split(',')[1]; }, code);
  fs.writeFileSync(out, Buffer.from(d, 'base64')); await b.close(); })();
