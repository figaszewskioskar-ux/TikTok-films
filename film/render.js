// Użycie:
//   EP=odc2 node render.js stills 0.5 12 30  -> klatki do <odc>/out/stills
//   EP=odc2 node render.js cues               -> <odc>/out/cues.json (wskazówki dźwiękowe)
//   EP=odc2 node render.js video [workers]    -> <odc>/out/video_noaudio.mp4
//   EP=odc2 node render.js czesc 4 6.2-9.7 71-96.5 -> przelicza tylko te sekundy i wkleja je w gotowy video_noaudio.mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const EP = process.env.EP || 'odc1';
const OUT = path.join(__dirname, EP, 'out');
fs.mkdirSync(OUT, { recursive: true });
const URL = 'file://' + path.join(__dirname, 'film.html') + '?ep=' + EP + (process.env.RS ? '&rs=' + process.env.RS : ''); // RS=.5 = szybki szkic filmów 3D

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto(URL);
  await page.waitForFunction(() => window.FILM);
  await page.evaluate(() => window.FILM.ready);
  return page;
}
const grab = (page, t, type = 'jpeg') => page.evaluate(([t, type]) => {
  FILM.renderFrame(t);
  return document.getElementById('cv').toDataURL(type === 'png' ? 'image/png' : 'image/jpeg', 0.98).split(',')[1];
}, [t, type]);

(async () => {
  const mode = process.argv[2];
  const G3D = fs.existsSync(path.join(__dirname, EP, 'format.js')) && fs.readFileSync(path.join(__dirname, EP, 'format.js'), 'utf8').includes('g3d/');
  const LOPT = { args: ['--disable-gpu-vsync', '--allow-file-access-from-files', '--disable-web-security', ...(G3D ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : [])] }; // filmy 3D: WebGL programowy
  const browser = await chromium.launch(LOPT);
  if (mode === 'stills') {
    const page = await openPage(browser);
    const SD = path.join(OUT, 'stills'); fs.mkdirSync(SD, { recursive: true }); for (const f of fs.readdirSync(SD)) fs.unlinkSync(path.join(SD, f));
    for (const s of process.argv.slice(3)) {
      const b = await grab(page, parseFloat(s), 'jpeg');
      fs.writeFileSync(path.join(OUT, 'stills', `t${String(s).padStart(6, '0')}.jpg`), Buffer.from(b, 'base64'));
    }
  } else if (mode === 'cues') {
    const page = await openPage(browser);
    const info = await page.evaluate(() => ({ cues: FILM.cues, DUR: FILM.DUR, FPS: FILM.FPS, timeline: FILM.timeline }));
    fs.writeFileSync(path.join(OUT, 'cues.json'), JSON.stringify(info, null, 1));
  } else if (mode === 'video') {
    const N = parseInt(process.argv[3] || '4');
    const page0 = await openPage(browser);
    const { DUR, FPS } = await page0.evaluate(() => ({ DUR: FILM.DUR, FPS: FILM.FPS }));
    await page0.close();
    const total = Math.round(DUR * FPS);
    const per = Math.ceil(total / N);
    const t0 = Date.now();
    let done = 0;
    const TYLKO = process.env.SEGS ? process.env.SEGS.split(',').map(Number) : [...Array(N).keys()], PRE = process.env.PRE || 'seg'; // SEGS=0,1 PRE=dog → dorenderowanie wybranych kawałków
    await Promise.all(TYLKO.map(async w => {
      const wb = G3D ? await chromium.launch(LOPT) : browser; // 3D: osobna przeglądarka na każdy rdzeń (wspólny proces GPU liczyłby po kolei)
      const page = await openPage(wb);
      const a = w * per, b = Math.min(total, a + per);
      const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', process.env.CRF || '15', '-pix_fmt', 'yuv420p', path.join(OUT, `${PRE}${w}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let f = a; f < b; f++) {
        const buf = Buffer.from(await grab(page, f / FPS), 'base64');
        if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
        if (++done % 300 === 0) console.log(`${done}/${total} klatek, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
      }
      ff.stdin.end();
      await new Promise(r => ff.on('close', r));
      if (wb !== browser) await wb.close();
    }));
    if (process.env.SEGS) return void await browser.close();
    fs.writeFileSync(path.join(OUT, 'segs.txt'), [...Array(N).keys()].map(w => `file 'seg${w}.mp4'`).join('\n'));
    await new Promise(r => spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(OUT, 'segs.txt'), '-c', 'copy', path.join(OUT, 'video_noaudio.mp4')], { stdio: 'inherit' }).on('close', r));
    console.log('Gotowe w', ((Date.now() - t0) / 1000).toFixed(0), 's');
  } else if (mode === 'czesc') {
    const N = parseInt(process.argv[3] || '4'), page0 = await openPage(browser), { DUR, FPS } = await page0.evaluate(() => ({ DUR: FILM.DUR, FPS: FILM.FPS })); await page0.close();
    const total = Math.round(DUR * FPS), Z = process.argv.slice(4).map(s => s.split('-').map(x => Math.min(total, Math.round(parseFloat(x) * FPS)))).sort((a, b) => a[0] - b[0]), t0 = Date.now(), Q = [];
    for (const [a, b] of Z) for (let f = a; f < b; f += 60) Q.push([f, Math.min(b, f + 60)]);
    const kaw = Q.map(q => q); let done = 0; const ile = Q.reduce((s, q) => s + q[1] - q[0], 0);
    await Promise.all([...Array(N).keys()].map(async () => {
      const wb = G3D ? await chromium.launch(LOPT) : browser, page = await openPage(wb);
      for (let q; (q = Q.shift());) {
        const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', path.join(OUT, `cz_${q[0]}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
        for (let f = q[0]; f < q[1]; f++) { const buf = Buffer.from(await grab(page, f / FPS), 'base64'); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if (++done % 120 === 0) console.log(`${done}/${ile} klatek, ${((Date.now() - t0) / 1000).toFixed(0)} s`); }
        ff.stdin.end(); await new Promise((r, j) => ff.on('close', k => k ? j(new Error('ffmpeg ' + k)) : r()));
      }
      if (wb !== browser) await wb.close();
    }));
    // sklejka: stare fragmenty wycięte co do klatki do osobnych plików + nowe kawałki; stary film zostaje, dopóki liczba klatek się nie zgadza
    const ff = (args) => new Promise((r, j) => spawn('ffmpeg', ['-y', '-v', 'error', ...args], { stdio: 'inherit' }).on('close', k => k ? j(new Error('ffmpeg zakończył się kodem ' + k)) : r()));
    const stary = path.join(OUT, 'video_noaudio.mp4'), nowy = path.join(OUT, 'video_nowe.mp4'), L = [], CIECIA = []; let p = 0; const stare = (a, b) => { if (b > a) { const f = `st_${a}.mp4`; L.push(f); CIECIA.push([a, b, f]); } };
    for (const [a, b] of kaw) { stare(p, a); L.push(`cz_${a}.mp4`); p = b; } stare(p, total);
    for (let i = 0; i < CIECIA.length; i += 2) await Promise.all(CIECIA.slice(i, i + 2).map(([a, b, f]) => ff(['-ss', String(Math.max(0, (a - .4) / FPS)), '-i', stary, '-frames:v', String(b - a), '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', path.join(OUT, f)])));
    fs.writeFileSync(path.join(OUT, 'czesci.txt'), L.map(f => `file '${f}'`).join('\n')); await ff(['-f', 'concat', '-safe', '0', '-i', path.join(OUT, 'czesci.txt'), '-c', 'copy', nowy]);
    const n = parseInt(require('child_process').execFileSync('ffprobe', ['-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', nowy]).toString());
    if (n !== total) throw new Error(`zła liczba klatek po sklejeniu: ${n} zamiast ${total} (kawałki zostają w out/)`);
    fs.renameSync(stary, path.join(OUT, 'video_stare.mp4')); fs.renameSync(nowy, stary); for (const f of L) fs.unlinkSync(path.join(OUT, f));
    console.log('Wklejone w', ((Date.now() - t0) / 1000).toFixed(0), 's');
  }
  await browser.close();
})();
