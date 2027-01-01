// zrzuty „Odpowiedz ceną” na podglądzie lokalnym; baza jest udawana, nic nie wychodzi do sieci
const { chromium } = require('playwright'), K = process.argv[2];
const Z = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa', J = (r, o) => r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body: JSON.stringify(o) });
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), bl = [], zap = [];
  const nowa = async (w, h) => { const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, locale: 'pl-PL', timezoneId: 'Europe/Warsaw' }), p = await c.newPage(); p.on('pageerror', e => bl.push(String(e))); return p; };
  const of = { id: 1, cena: 11, mail: 'ola.przyklad@example.com', czemu: 'Chcę zacząć własny kanał, ale na razie mam mały budżet', st: 'nowa', kod: null, wyslane: null, utworzona: new Date(Date.now() - 24e5).toISOString() };
  const p0 = 0, of2 = { ...of, id: 2, cena: 14, mail: 'jan.przyklad@example.com', czemu: '', st: 'zl', wyslane: new Date().toISOString() };
  const panel = async p => {
    await p.route('https://lddcvprrytswwsboxtam.supabase.co/**', r => { const u = r.request().url(), m = r.request().method(); if (m === 'OPTIONS') return J(r, {}); const d = r.request().postDataJSON?.() ?? {};
      if (/auth/.test(u)) return J(r, { access_token: 'a', refresh_token: 'r', expires_in: 3600 });
      if (/po_panel/.test(u)) return J(r, { dni: Array.from({ length: 60 }, (_, i) => ({ dz: new Date(Date.now() - (59 - i) * 864e5).toISOString().slice(0, 10), w: 20 + i % 9, z: 0, p: 0 })), godz: [], zr: [], kl: {}, licz: 10, oferty: [of, of2], zam: [] });
      if (/po_kontry/.test(u)) return J(r, [of, of2].filter(x => x.st === 'kontra').map(x => ({ id: x.id, kontra: x.kontra, wiad: x.wiad })));
      if (/po_kontra/.test(u)) { zap.push(d); Object.assign(of, { st: 'kontra', kontra: d.c, wiad: d.w, kod: 'PRZYKLAD' }); return J(r, { id: 1, st: 'kontra', kontra: d.c, wiad: d.w, kod: 'PRZYKLAD', wyslane: null }); }
      if (/functions\/v1\/mail/.test(u)) { if (d.co) return J(r, { polaczony: true }); zap.push({ temat: d.temat, obraz: d.obraz, html: d.html }); of.wyslane = new Date().toISOString(); return J(r, { wyslane: of.wyslane }); }
      return J(r, []); });
    await p.goto('file://' + __dirname + '/wynik/podglad.html'); await p.waitForTimeout(500); if (await p.locator('#loh').isVisible()) { await p.fill('#loh', 'test'); await p.click('#lok'); } await p.waitForTimeout(900);
  };
  const p = await nowa(390, 844); await panel(p);
  const kar = p.locator('#ol article').first(); await kar.scrollIntoViewIfNeeded(); await kar.screenshot({ path: K + '/a1.png' });
  await p.click('[data-ko="1"]'); const pusto = await p.inputValue('[data-kof] input'); await p.click('[data-kof] button:not([type])'); await p.waitForTimeout(100); console.log('puste pole na start:', pusto === '', '| blad:', await p.textContent('.kob2'));
  await p.fill('[data-kof] input', '9'); await p.click('[data-kof] button:not([type])'); console.log('za malo:', await p.textContent('.kob2'));
  await p.fill('[data-kof] input', '27'); await p.fill('[data-kof] textarea', 'Trzymamy kciuki za Twój kanał!'); await kar.screenshot({ path: K + '/a2.png' });
  await p.click('[data-kof] button:not([type])'); await p.waitForTimeout(600); await p.screenshot({ path: K + '/a3.png' }); await p.waitForTimeout(6200); await p.locator('.dok [data-w=oferty]').first().click(); await p.waitForTimeout(300); await kar.screenshot({ path: K + '/a4.png' });
  console.log('zapis:', JSON.stringify(zap[0]), '| mail:', zap[1]?.temat, zap[1]?.obraz);
  const e = await nowa(420, 900); await e.setContent(zap[1].html.replace('cid:baner', 'data:image/jpeg;base64,' + require('fs').readFileSync(__dirname + '/mail/cena.jpg').toString('base64'))); await e.waitForTimeout(300); await e.screenshot({ path: K + '/a5.png', fullPage: true });
  // strona: klient wraca i widzi odpowiedź
  const s = await nowa(390, 844); let pyt = null, odp = { st: 'kontra', cena: 27, wiad: 'Trzymamy kciuki za Twój kanał!', kod: 'PRZYKLAD' }, wys = null;
  await s.route('https://lddcvprrytswwsboxtam.supabase.co/**', r => { const u = r.request().url(); if (r.request().method() === 'OPTIONS') return J(r, {}); const d = r.request().postDataJSON(); if (/po_moja/.test(u)) { pyt = d; return J(r, odp); } if (/po_oferta/.test(u)) { wys = d; return J(r, true); } return r.fulfill({ status: 204, headers: { 'access-control-allow-origin': '*' } }); });
  const A = 'file://' + __dirname.replace('panel2', 'strona2') + '/podglad.html';
  await s.goto(A); await s.evaluate(() => localStorage.clear()); await s.reload(); await s.waitForTimeout(500);
  await s.evaluate(() => document.querySelector('.bab[data-czat]').click()); await s.fill('#w2ce', '11'); await s.click('#w2dal'); await s.waitForTimeout(500); await s.fill('#w2em', 'ola.przyklad@example.com'); await s.check('#w2zg'); await s.click('#w2k2 [type=submit]'); await s.waitForTimeout(700);
  const zn = await s.evaluate(() => JSON.parse(localStorage.w2cena)); console.log('klient wyslal znak:', !!wys.s && wys.s === zn.s);
  await s.reload(); await s.waitForTimeout(1500); await s.screenshot({ path: K + '/b1.png' });
  console.log('pyta swoim znakiem:', pyt?.s === zn.s, '| link:', await s.getAttribute('#w2zp', 'href'), '| okno otwarte:', await s.evaluate(() => document.querySelector('#w2okn').open));
  await s.click('#w2zp'); console.log('bez zgody nie zaplaci:', await s.isVisible('#w2zb')); await s.reload(); await s.waitForTimeout(1200); console.log('drugi raz nie wyskakuje:', !(await s.evaluate(() => document.querySelector('#w2okn').open)));
  await s.screenshot({ path: K + '/b2.png' });
  odp = { st: 'zl', cena: null, wiad: '', kod: null }; await s.reload(); await s.waitForTimeout(1200); await s.screenshot({ path: K + '/b3.png' });
  console.log('bledy JS:', bl); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
