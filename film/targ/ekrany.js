// Zdjęcia nowej strony i czatu z ceną do filmu (bez cen sklepu, bo film zostaje na profilu): node targ/ekrany.js
const { chromium } = require('playwright'), path = require('path');
const D = path.join(__dirname, 'img') + '/', U = 'file://' + path.join(__dirname, '../../sklep/strona2/podglad.html');
(async () => {
  const b = await chromium.launch(), nowa = async () => { const p = await b.newPage({ viewport: { width: 390, height: 836 }, deviceScaleFactor: 1.4 }); p.setDefaultTimeout(8000); await p.goto(U); await p.waitForTimeout(700);
    await p.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), T = []; while (w.nextNode()) T.push(w.currentNode); T.forEach(n => { const x = n.data; n.data = x.replace(/49,50 zł to za dużo\? /, '').replace(/ za 49,50(\s|\u00a0)zł/g, '').replace(/49,50(\s|\u00a0)zł/g, ''); }); document.querySelector('.osz').style.display = 'none'; const s = document.createElement('style'); s.textContent = '#w2 .pas,#w2 .promo,.bbar{display:none!important}'; document.head.append(s); }); return p; };
  const z = (p, n) => p.screenshot({ path: D + n + '.jpg', type: 'jpeg', quality: 84 });
  const cena = async (p, n) => { await p.locator('[data-czat]').first().evaluate(e => e.click()); await p.waitForTimeout(500); await p.evaluate(n => { const s = document.querySelector('#w2su'); s.value = n; s.dispatchEvent(new Event('input', { bubbles: true })); }, n); };
  await Promise.all([
    (async () => { const p = await nowa(); for (let y = 0; y < 5200; y += 400) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(170); } await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(300);
      for (let i = 0; i < 28; i++) { await p.evaluate(y => scrollTo({ top: y, behavior: 'instant' }), Math.round(3300 * (i / 27) ** 1.15)); await p.waitForTimeout(140); await z(p, 'st' + String(i).padStart(2, '0')); } })(),
    (async () => { const p = await nowa(); await cena(p, 15); for (let i = 15; i <= 45; i++) { await p.evaluate(n => { const s = document.querySelector('#w2su'); s.value = n; s.dispatchEvent(new Event('input', { bubbles: true })); }, i); await p.waitForTimeout(40); await z(p, 'ce' + i); } })(),
    (async () => { const p = await nowa(); await cena(p, 45); await p.locator('#w2dal').click(); const t0 = Date.now(); for (let i = 0; i < 20; i++) { await p.waitForTimeout(Math.max(0, 100 + i * 185 - (Date.now() - t0))); await z(p, 'we' + String(i).padStart(2, '0')); } await p.waitForTimeout(2200); await p.check('#w2zo'); await p.waitForTimeout(300); await z(p, 'ok'); })(),
    (async () => { const p = await nowa(); await cena(p, 10); await p.locator('#w2dal').click(); await p.waitForTimeout(5200); const T = 'Mam pomysły na straszne filmy, ale mały budżet.'; for (let i = 0; i < 12; i++) { await p.fill('#w2pw', T.slice(0, Math.round(T.length * i / 11))); await z(p, 'dl' + String(i).padStart(2, '0')); } })()]);
  await b.close();
})();
