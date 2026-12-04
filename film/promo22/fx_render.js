const { chromium } = require('playwright');
// czyste kadry (bez napisów) do „flipbooka”: [ep, t0, n, krok]
const SETS = [['leg27', 48.9, 10, .35, 'a'], ['leg27', 72.0, 6, .4, 'b'], ['leg26', 62.8, 8, .45, 'c'], ['leg25', 41.8, 6, .5, 'd'], ['leg27', 24.6, 4, .6, 'e'], ['leg24', 67.0, 4, .5, 'f']];
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
 for (const [ep, t0, n, st, tag] of SETS) { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file:///home/user/TikTok-films/film/film.html?ep=' + ep); await p.waitForFunction(() => window.FILM); await p.evaluate(() => window.FILM.ready); await p.evaluate(() => { window.EP.captions = false; });
  for (let i = 0; i < n; i++) { await p.evaluate((t) => FILM.renderFrame(t), t0 + i * st); await p.locator('#cv').screenshot({ path: `${process.argv[2]}/${tag}${i}.jpg`, type: 'jpeg', quality: 70, scale: 'css' }); }
  await p.close(); }
 await b.close(); })();
