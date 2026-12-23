// Kontrola proporcji (metry): postacie, auto, dom i rekwizyty z planów odcinka 3D.
//   cd film && NODE_PATH=$(npm root -g) node g3d/miara.js leg45b 10.5 14 26 46      (czasy = klatki, które budują plany)
// Wypisuje szerokość / wysokość / głębokość każdego obiektu; porównaj z tabelą „Prawdziwe proporcje” w CLAUDE.md.
const { chromium } = require('playwright'); const path = require('path');
const [EP, ...TS] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--disable-gpu-vsync', '--allow-file-access-from-files', '--disable-web-security', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await pg.goto('file://' + path.join(__dirname, '..', 'film.html') + '?ep=' + EP + '&rs=.25'); await pg.waitForFunction(() => window.FILM, null, { timeout: 60000 }); await pg.evaluate(() => window.FILM.ready);
  const r = await pg.evaluate((TS) => { const out = [], ile = (o) => { o.updateWorldMatrix(true, true); const B = new T3.Box3(); o.traverse(m => { if (!m.isMesh || (m.material && (m.material.transparent || m.material.blending === T3.AdditiveBlending))) return; let p = m, v = true; while (p) { if (!p.visible) v = false; p = p.parent; } if (v) B.expandByObject(m, true); }); return B.isEmpty() ? null : B.getSize(new T3.Vector3()); };
    const pisz = (n, o) => { const s = ile(o); if (s) out.push(n.padEnd(30) + ' szer ' + s.x.toFixed(2) + '  wys ' + s.y.toFixed(2) + '  gł ' + s.z.toFixed(2)); };
    TS.forEach(t => FILM.renderFrame(parseFloat(t)));
    if (typeof OBSADA !== 'undefined') for (const n of Object.keys(OBSADA)) { try { const a = OBSADA[n](0); a.set({ t: 0, arms: 'down' }); pisz('postać ' + n, a.g); } catch (e) { } }
    if (typeof SETY !== 'undefined') for (const k of Object.keys(SETY)) { const S = SETY[k]; if (!S || typeof S !== 'object') continue; for (const q of Object.keys(S)) { const o = S[q], x = Array.isArray(o) ? o[0] : o; if (x && x.isObject3D && !x.isScene && !x.isLight && !x.isCamera) { try { pisz(k + '.' + q, x); } catch (e) { } } } }
    return out; }, TS.length ? TS : ['1']);
  console.log(r.join('\n')); await b.close(); })();
