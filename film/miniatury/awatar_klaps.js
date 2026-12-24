// Okrągły awatar Warsztatu Grozy: klaps (0) albo laptop (1) z oczami z profilowego. node awatar_klaps.js wyj.png 0|1
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [out, typ] = process.argv.slice(2), img = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../reklama3d/img/avatar.png')).toString('base64');
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  await p.setContent('<body style="margin:0"><canvas id=c width=1080 height=1080></canvas>');
  await p.evaluate(async ([src, typ]) => {
    const c = document.getElementById('c').getContext('2d'), I = new Image(); I.src = src; await I.decode();
    const R = (x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); }, G = (y0, y1, a, b) => { const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, a); g.addColorStop(1, b); return g; };
    let g = c.createRadialGradient(540, 540, 40, 540, 540, 760); g.addColorStop(0, '#FFF27A'); g.addColorStop(.5, '#FFE000'); g.addColorStop(1, '#FFB800'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1080);
    c.fillStyle = 'rgba(255,255,255,.34)'; for (let k = 0; k < 16; k++) { const a = k / 16 * 6.2832; c.beginPath(); c.moveTo(540, 540); c.arc(540, 540, 900, a, a + .196); c.fill(); }
    // oczy: wypełniają czarny prostokąt
    const oczy = (x, y, w, h, r, z) => { c.save(); R(x, y, w, h, r); c.fillStyle = '#050507'; c.fill(); c.clip(); const s = w * z; c.drawImage(I, x + w / 2 - s / 2, y + h / 2 - s / 2, s, s); const q = c.createLinearGradient(x, y, x + w, y + h); q.addColorStop(0, 'rgba(255,255,255,.13)'); q.addColorStop(.38, 'rgba(255,255,255,.03)'); q.addColorStop(.39, 'rgba(255,255,255,0)'); c.fillStyle = q; c.fillRect(x, y, w, h); c.restore(); };
    const ksztalt = typ === '0' ? () => {
      const listwa = (rot) => { c.save(); c.translate(190, 392); c.rotate(rot); R(0, -118, 700, 118, 24); c.fillStyle = '#16181F'; c.fill(); c.save(); c.clip(); for (let i = -1; i < 6; i++) { const x = i * 150 + 20; c.beginPath(); c.moveTo(x + 60, -120); c.lineTo(x + 135, -120); c.lineTo(x + 75, 2); c.lineTo(x, 2); c.fillStyle = i % 2 ? '#fff' : '#FF1F35'; c.fill(); } c.fillStyle = G(-118, 0, 'rgba(255,255,255,.25)', 'rgba(0,0,0,.28)'); c.fillRect(0, -118, 700, 118); c.restore(); c.restore(); };
      listwa(-.19); R(190, 400, 700, 440, 34); c.fillStyle = G(400, 840, '#2b2f3c', '#101218'); c.fill(); oczy(214, 424, 652, 392, 20, 1.22);
      c.beginPath(); c.arc(226, 372, 24, 0, 7); c.fillStyle = '#c9ced8'; c.fill(); c.beginPath(); c.arc(226, 372, 10, 0, 7); c.fillStyle = '#5b606c'; c.fill();
    } : () => {
      R(200, 270, 680, 450, 38); c.fillStyle = G(270, 720, '#4a5168', '#232735'); c.fill(); oczy(226, 296, 628, 398, 18, 1.04);
      c.beginPath(); c.moveTo(200, 716); c.lineTo(880, 716); c.lineTo(956, 800); c.quadraticCurveTo(960, 836, 920, 836); c.lineTo(160, 836); c.quadraticCurveTo(120, 836, 124, 800); c.closePath(); c.fillStyle = G(716, 836, '#dfe4f2', '#8d95b0'); c.fill(); R(440, 716, 200, 24, [0, 0, 14, 14]); c.fillStyle = '#7b83a0'; c.fill();
      c.strokeStyle = 'rgba(40,46,70,.35)'; c.lineWidth = 5; c.beginPath(); c.moveTo(126, 804); c.lineTo(954, 804); c.stroke();
    };
    // naklejka: biały obrys + cień
    const T = document.createElement('canvas'); T.width = T.height = 1080; const t = T.getContext('2d'); const cp = document.createElement('canvas'); cp.width = cp.height = 1080; const cx = cp.getContext('2d'); cx.drawImage(c.canvas, 0, 0);
    c.clearRect(0, 0, 1080, 1080); ksztalt(); t.drawImage(c.canvas, 0, 0); const kol = (k) => { const q = document.createElement('canvas'); q.width = q.height = 1080; const z = q.getContext('2d'); z.drawImage(T, 0, 0); z.globalCompositeOperation = 'source-in'; z.fillStyle = k; z.fillRect(0, 0, 1080, 1080); return q; }, bi = kol('#fff'), cz = kol('#14161B');
    c.clearRect(0, 0, 1080, 1080); c.drawImage(cp, 0, 0); c.translate(540, 540); c.rotate(typ === '0' ? -.02 : -.05); c.scale(.98, .98); c.translate(-545, typ === '0' ? -528 : -552);
    for (let k = 0; k < 64; k++) { const a = k / 64 * 6.2832; c.drawImage(cz, 22 + 16 * Math.cos(a), 26 + 16 * Math.sin(a)); } for (let k = 0; k < 64; k++) { const a = k / 64 * 6.2832; c.drawImage(bi, 16 * Math.cos(a), 16 * Math.sin(a)); } c.drawImage(T, 0, 0);
  }, [img, typ]);
  await p.screenshot({ path: out }); await b.close();
})();
