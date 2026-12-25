// PETRYK – próbka nowego, mrocznego stylu (ok. 11 s). Własna postać, bez dźwięku i obrazu z oryginalnego mema.
window.EP = { badge: '', loop: false, vignette: 0, hud: 'none', captions: false, cut: 'none', bio: false, hideHud: () => true, images: {} };
const S = []; function scene(o) { S.push(o); return o; }
const SCN = [['wejscie', 3.4], ['plecy', 2.6], ['obrot', 2.7], ['twarz', 2.6], ['model', 12]];
{ let t = 0; for (const [n, d] of SCN) { scene({ name: n, start: +t.toFixed(2), end: +(t + d).toFixed(2), noDip: true, noWhoosh: true, draw: (c, lt) => RYS[n](c, lt) }); t += d; } }
const MR3 = (c, A, o = {}) => G3.render(c, A.sc, A.cam, Object.assign({ bloom: .35, vig: .75, sat: .82, grain: .085, ab: .012, lift: [.002, .003, .005], ex: 1 }, o));
const reka3 = (cam, t, a = 1) => { cam.position.x += (noise2(t * 1.3, 3) - .5) * .05 * a; cam.position.y += (noise2(t * 1.7, 9) - .5) * .045 * a; cam.rotation.x += (noise2(t * 2.1, 5) - .5) * .035 * a; cam.rotation.y += (noise2(t * 1.9, 15) - .5) * .045 * a; cam.rotation.z += (noise2(t * 1.1, 25) - .5) * .05 * a; };
const mig = (t, ...z) => z.some(([a, b]) => t >= a && t < b) ? .04 : 1;
const stoj = (A, o = {}) => { const P = petryk(), u = P.userData; A.sc.add(P); P.visible = true; P.position.set(...(o.p || [0, 0, -4.6])); P.rotation.set(0, o.ry ?? Math.PI, 0); u.P.rotation.set(o.gx ?? .12, o.gy || 0, o.gz || 0, 'YXZ'); u.c.scale.set(1, 1 + .006 * Math.sin((o.t || 0) * 2.1), 1 + .012 * Math.sin((o.t || 0) * 2.1)); u.h.userData.set(o); return P; };
const RYS = {
  model(c, t) { const A = piwnica(); POKAZ[Math.floor(t + .001)](A); MR3(c, A); },
  wejscie(c, t) { const A = piwnica(), k = smooth(0, 3.2, t), q = smooth(.5, 1.7, t); stoj(A, { t }); A.cam.fov = 52; A.cam.updateProjectionMatrix(); look3(A.cam, .08, 1.42, .9 - k * 1.15, lerp(-.10, 0, q), lerp(.30, 1.0, q), lerp(-1.6, -4.6, q)); reka3(A.cam, t); A.swiec(95 * mig(t, [2.1, 2.16], [2.24, 2.28])); A.pyl(t); MR3(c, A); },
  plecy(c, t) { const A = piwnica(), u = smooth(1.35, 1.6, t); stoj(A, { t: t + 3, uszy: [[0, u * 2.2, .1 * u], [.05 * Math.sin(t * 30) * (t > .7 && t < .85 ? 1 : 0), 0, 0]] }); A.cam.fov = 40; A.cam.updateProjectionMatrix(); look3(A.cam, .22, 1.48, -2.55 - t * .06, 0, 1.18, -4.6); reka3(A.cam, t + 5, .8); A.swiec(62); A.pyl(t + 3); MR3(c, A); },
  obrot(c, t) { const A = piwnica(), k = smooth(.25, 1.9, t), dr = t > .3 && t < 1.9 ? (noise2(t * 18, 4) - .5) * .10 : 0; stoj(A, { t: t + 6, gy: k * 3.05 + dr, gx: lerp(.25, -.10, k), gz: .16 * k, blask: .9 * smooth(1.3, 1.9, t), uszy: [[0, 1.2, .1], [0, 0, 0]] }); A.cam.fov = 30; A.cam.updateProjectionMatrix(); look3(A.cam, .10, 1.45, -2.75 - t * .07, 0, 1.38, -4.6); reka3(A.cam, t + 9, .7); A.swiec(46 * mig(t, [2.25, 2.31], [2.4, 3])); A.pyl(t + 6); MR3(c, A); },
  twarz(c, t) { const A = piwnica(), on = t > .75, u = t - .75, k = smooth(.25, .75, u); if (!on) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); return; } stoj(A, { t, p: [0, .12, -1.75], ry: 0, gx: lerp(.10, -.22, k), gz: .12 + (noise2(u * 14, 2) - .5) * .05, usta: lerp(.06, 1, k), blask: .25, uszy: [[-.2, 0, .15], [-.1, 0, -.1]] }); A.cam.fov = 40; A.cam.updateProjectionMatrix(); const z = -1.75 + .72 - k * .07; look3(A.cam, .03, 1.50, z, 0, lerp(1.49, 1.44, k), -1.5); reka3(A.cam, t * 2, .5); shake3(A.cam, t, .010 + k * .03); A.swiec(5.2, 0, -.02); A.pyl(t); MR3(c, A, { vig: .65 }); if (t > 2.45) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); } },
};

// oglądanie modeli (t od 11.3)
const kam = (A, f, p, q, m, dx = 0, dy = 0) => { A.cam.fov = f; A.cam.updateProjectionMatrix(); look3(A.cam, ...p, ...q); A.swiec(m, dx, dy); };
const frita = (A, x = 0, z = -3, ry = 0) => { if (PET) PET.visible = false; const P = papaF(); A.sc.add(P); P.visible = true; P.position.set(x, 0, z); P.rotation.y = ry; return P; };
const sam = (A, o) => { if (PFR) PFR.visible = false; return stoj(A, o); };
const POKAZ = [
  (A) => { sam(A, { p: [-.05, 0, -3.2], ry: .35, uszy: [[-.5, 0, 0], [-.35, 0, 0]] }); kam(A, 52, [.0, 1.25, -.75], [0, 1.12, -3.2], 75); },
  (A) => { sam(A, { p: [-.12, 0, -3.2], ry: .30, usta: .12, blask: .15, gx: .05, uszy: [[-.5, 0, 0], [-.35, 0, 0]] }); kam(A, 33, [.10, 1.56, -1.72], [.01, 1.72, -2.8], 13); },
  (A) => { frita(A, 0, -3.0, .22); kam(A, 46, [0, 1.15, -.65], [0, .82, -3.0], 80); },
  (A) => { frita(A, 0, -3.0, .16); kam(A, 30, [.05, 1.12, -1.55], [.02, 1.10, -2.8], 17); },
];
