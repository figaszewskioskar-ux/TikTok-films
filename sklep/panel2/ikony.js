const { chromium } = require('playwright'), fs = require('fs'); const av = 'data:image/png;base64,' + fs.readFileSync('/home/user/TikTok-films/film/reklama3d/img/avatar.png').toString('base64');
const ikona = (p) => `<body style="margin:0;background:#000"><div style="width:512px;height:512px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 38%,${p ? '#ffd45a 0,#e39a12 34%,#7a3a06 78%,#3c1a03 100%' : '#e0202e 0,#8d0f1a 36%,#2a060b 76%,#0c0305 100%'})">
<div style="position:absolute;left:36px;right:36px;top:${p ? 26 : 36}px;height:${p ? 392 : 440}px;border-radius:50%;background:#050405;box-shadow:0 0 70px ${p ? '#fff0b0aa' : '#ff4656cc'},inset 0 -30px 60px ${p ? '#e39a1233' : '#ff304055'}"></div>
<div style="position:absolute;left:${p ? 66 : 46}px;top:${p ? 32 : 46}px;width:${p ? 380 : 420}px;height:${p ? 380 : 420}px;border-radius:50%;overflow:hidden"><img src="${av}" style="width:118%;margin:-9%"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,#ffffff2e,#fff0 34%)"></div>
${p ? '<div style="position:absolute;left:50%;bottom:30px;transform:translateX(-50%);background:#d3202f;color:#fff;font:900 88px/1 Inter,Arial;padding:18px 40px 20px;border-radius:99px;box-shadow:0 12px 30px #0009;white-space:nowrap;letter-spacing:-.02em">PARTNER</div>'.replace('88px','74px') : ''}</div>`;
(async () => { const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 512, height: 512 } }), W = '/home/user/TikTok-films/sklep/panel2/wynik/';
for (const [n, p] of [['po-panel', 0], ['po-partner', 1]]) { await g.setContent(ikona(p)); await g.waitForTimeout(300); await g.screenshot({ path: W + n + '-512.png' }); }
await b.close(); })();
