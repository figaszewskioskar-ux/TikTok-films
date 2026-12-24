// miniaturki filmów 3D: node film/miniatury/render3d.js EP wyjscie.jpg wzor.js [rs] ['{"parametr":1}' ...]
// rs = .5 szybki szkic, 1 pełna jakość, 2 z nadpróbkowaniem. Kilka zestawów parametrów (dostępne we wzorze jako V) = kilka plików wyjscie_1.jpg, wyjscie_2.jpg …
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => { const [ep, out, plik, rs, ...par] = process.argv.slice(2); const b = await chromium.launch({ args: ['--disable-gpu-vsync', '--allow-file-access-from-files', '--disable-web-security', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.error('ERR', e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load/.test(m.text())) console.error('KONSOLA', m.text()); });
  await p.goto('file://' + path.join(__dirname, '..', 'film.html') + '?ep=' + ep + (rs ? '&rs=' + rs : '')); await p.waitForFunction(() => window.FILM); await p.evaluate(() => window.FILM.ready);
  if (!await p.evaluate(() => typeof sdfMesh !== 'undefined')) await p.addScriptTag({ path: path.join(__dirname, '..', 'g3d', 'cat.js') });
  await p.addScriptTag({ path: path.join(__dirname, 'paszcza3d.js') }); const kod = fs.readFileSync(plik, 'utf8'), Z = par.length ? par : ['{}'];
  for (let i = 0; i < Z.length; i++) { const d = await p.evaluate(([code, v]) => { const cv = document.getElementById('cv'), c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; (new Function('c', 'V', code))(c, JSON.parse(v)); return cv.toDataURL('image/jpeg', .95).split(',')[1]; }, [kod, Z[i]]); fs.writeFileSync(par.length > 1 ? out.replace(/\.jpg$/, `_${i + 1}.jpg`) : out, Buffer.from(d, 'base64')); }
  await b.close(); })();
