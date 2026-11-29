const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [ep, out, code] = process.argv.slice(2); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file:///home/user/TikTok-films/film/film.html?ep=' + ep); await p.waitForFunction(() => window.FILM); await p.evaluate(() => window.FILM.ready);
  const d = await p.evaluate((code) => { const cv = document.getElementById('cv'); const c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); (new Function('c', code))(c); return cv.toDataURL('image/jpeg', .92).split(',')[1]; }, code);
  fs.writeFileSync(out, Buffer.from(d, 'base64')); await b.close(); })();
