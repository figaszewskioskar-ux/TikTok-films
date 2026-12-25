// miniaturka/post do reklamy „Aukcja u potworów”: node film/miniatury/render3d.js licytator wyjscie.jpg film/miniatury/wzor_aukcja.js 2
EP.capY = 5000; const A = sala(); CZ = 14; window.USTA = null;
A.set({ krzesla: false, pulpit: false, paczka: false, snop: true });
const bx = zestaw('boxMin', () => { const g = pud2(); g.scale.setScalar(1.36); return g; }); bx.position.set(.02, .66, -.92); bx.rotation.set(-.05, 0, .03);
const L = licytator().set({ t: 1.1, open: .85, look: [0, -.12], brow: [1.3, .5], lid: [.05, .05], oczy: .25, smile: 1, tilt: -.07, lean: .10, was: .6,
  rece: [[-.34, 1.14, .93, .5, .5, -.1, .75], [.60, 1.50, .42, 0, -.15, -.10, 1], [-.42, .70, .30, 0, .1, .30, .5], [.36, 1.14, .93, .5, -.5, .1, .75]] });
poz(L, 0, .3, -1.72);
const s0 = poz(stwor(0).set({ t: .4, up: 1, open: .75, look: [.75, .2], lid: .05 }) && stwor(0), -.98, .66, -1.95, -.30), s1 = poz(stwor(1).set({ t: .2, up: 0, liz: false, open: .8, look: [-.5, .0], lid: .05 }) && stwor(1), 1.12, .62, -2.0, -.15), s2 = poz(stwor(2).set({ t: 1, up: 0, liz: false, open: .8, look: [-.7, .35], lid: .05 }) && stwor(2), .76, .30, -.80, -.2);
const kb = poz(aktor('kubaNoc').set({ t: 1, expr: 'smile', talk: true, usta: .8, look: .1, lookY: -.1, tilt: -.06, blink: false, arms: [[-.5, 0, -.1, -1.0], [-2.75, 0, .30, -.25]] }), -.73, .22, -.70, .2);
stwor(2).kn.visible = false;
const sw = zestaw('swMin', () => { const l = new T3.PointLight('#ffe0b8', 5, 6, 1.6); l.position.set(-.6, 2.1, 1.3); return l; });
graj(A.sc, bx, L, s0, s1, s2, kb, sw); jazda(A.cam, [[0, [0, 1.75, V.z || 3.0], [0, 1.50, -1.2], 50], [1, [0, 1.75, V.z || 3.0], [0, 1.50, -1.2], 50]], 0); G3R(c, A, { gora: V.gora ?? -20, bloom: .35, grain: .01, vig: .30 });
// tekst
const gr = c.createLinearGradient(0, 0, 0, 620); gr.addColorStop(0, 'rgba(24,5,14,.92)'); gr.addColorStop(.6, 'rgba(24,5,14,.55)'); gr.addColorStop(1, 'rgba(24,5,14,0)'); c.fillStyle = gr; c.fillRect(0, 0, W, 620);
const g2 = c.createLinearGradient(0, 1380, 0, 1920); g2.addColorStop(0, 'rgba(24,5,14,0)'); g2.addColorStop(.5, 'rgba(24,5,14,.85)'); g2.addColorStop(1, 'rgba(24,5,14,.97)'); c.fillStyle = g2; c.fillRect(0, 1380, W, 540);
const nap = (s, x, y, r, col, rot = 0) => { c.save(); c.translate(x, y); c.rotate(rot); c.font = `900 ${r}px "Archivo Narrow", Archivo, Inter, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 26; c.shadowOffsetY = 10; c.lineWidth = r * .16; c.strokeStyle = '#1a0610'; c.strokeText(s, 0, 0); c.shadowColor = 'transparent'; c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); };
nap('TY PODAJESZ', W / 2, 322, 122, '#fff', -.03); nap('CENĘ!', W / 2, 462, 200, '#FFC531', -.03);
c.save(); fillRR(c, 130, 1470, 820, 96, 48, '#FFC531'); c.restore(); txt(c, 'Zestaw do robienia horrorów z AI', W / 2, 1520, 45, '#17131c', 900); txt(c, 'protokolocaleni.online', W / 2, 1616, 54, '#fff', 900);
