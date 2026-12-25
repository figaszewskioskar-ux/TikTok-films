// PRZYKŁAD 3D: „STRACH Z POLA” – krótka legenda w 7 ujęciach. Wszystkie wymiary w METRACH.
// Zasada historii: nie licz strachów na wróble po zmroku. Za drugim razem jest o jednego więcej.
window.EP = { loop: false, vignette: 0, captions: true, cut: 'none', capY: 1470, capSize: 78, hideHud: () => true,
  hl: ['strachów', 'trzy', 'cztery', 'czterech', 'bliżej'], cues(add) { } };
const S = []; const SCN = [['hak', 3.0], ['pole', 3.8], ['licze', 3.4], ['trzy', 3.4], ['cztery', 4.0], ['blizej', 3.8], ['skok', 2.6]];
{ let t = 0; for (const [name, d] of SCN) { S.push({ name, noDip: true, start: +t.toFixed(2), end: +(t + d).toFixed(2) }); t += d; } }
const ujecie = (name, draw) => { S.find(s => s.name === name).draw = draw; };

// ---------- 1. BOHATER: zmień kolory, włosy, czapkę i skalę (s: .15 = dziecko 1,5 m, .185 = dorosły 1,8 m) ----------
OBSADA.bohater = () => person3({ s: .15, hair: 'krotkie', hairC: '#3A2418', skin: '#EBC09C', iris: '#4A7A5A', top: { color: '#B5482E' }, coat: true, collar: '#E8DCC2', pants: '#2C3448', boots: '#2A211C', gloves: '#2F5D7C', scarf: '#D9A22C' });

// ---------- 2. POTWÓR: strach na wróble, 2,6 m. Jeden znak rozpoznawczy: zszyte usta i oczy jak żar ----------
function strach3(seed = 1) {
  const g = new T3.Group(), r = rnd3(seed);
  const drewno = mat3({ key: 'drewno', color: '#5A4230', rim: .25 }), plaszcz = mat3({ key: 'plaszcz', color: '#2E2A2C', rim: .55, rimC: '#8fb0ff', side: T3.DoubleSide });
  const worek = mat3({ key: 'worek', color: '#FFFFFF', rim: .35, map: tex3('worekT', 256, 256, (c) => { c.fillStyle = '#8E8068'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 256; i += 5) { c.fillStyle = `rgba(50,32,14,${.10 + hash(i) * .22})`; c.fillRect(i, 0, 2, 256); c.fillRect(0, i, 256, 2); } }) });
  const sloma = mat3({ key: 'sloma', color: '#B8923E', rim: .5 }), nic = mat3({ key: 'nic', color: '#120C0A', rim: .1 });
  g.add(mesh3(new T3.CylinderGeometry(.05, .06, 2.2, 8), drewno, 0, 1.1, 0));                                  // słup
  const cialo = new T3.Group(); cialo.position.y = 1.55; g.add(cialo);
  cialo.add(mesh3(new T3.CylinderGeometry(.04, .04, 2.0, 8), drewno, 0, .30, 0, { r: [0, 0, Math.PI / 2] }));     // ramiona z żerdzi
  const pl = new T3.CylinderGeometry(.20, .52, 1.35, 26, 8, true), p = pl.attributes.position;                    // płaszcz z postrzępionym dołem
  for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), k = .5 - p.getY(i) / 1.35; const f = 1 + .13 * Math.sin(a * 7 + seed) * k; p.setX(i, p.getX(i) * f); p.setZ(i, p.getZ(i) * f * .75); if (k > .95) p.setY(i, p.getY(i) - Math.abs(Math.sin(a * 5.5 + seed)) * .28); } pl.computeVertexNormals();
  cialo.add(mesh3(pl, plaszcz, 0, -.25, 0));
  for (const s of [-1, 1]) { const rk = new T3.CylinderGeometry(.10, .19, .82, 14, 3, true); cialo.add(mesh3(rk, plaszcz, s * .56, .29, 0, { r: [0, 0, s * Math.PI / 2] }));   // rękawy i palce ze słomy
    for (let i = 0; i < 9; i++) cialo.add(mesh3(new T3.CylinderGeometry(.008, .004, .30 + r() * .14, 4), sloma, s * 1.08, .28 + (r() - .5) * .10, (r() - .5) * .12, { r: [(r() - .5) * .9, 0, s * (Math.PI / 2 + (r() - .5) * .9)] })); }
  const glowa = new T3.Group(); glowa.position.y = .72; cialo.add(glowa);
  glowa.add(mesh3(supell(.25, .29, .24, 2.4, 36), worek));
  for (let i = 0; i < 16; i++) { const a = i / 16 * 6.28; glowa.add(mesh3(new T3.CylinderGeometry(.007, .004, .26, 4), sloma, Math.cos(a) * .15, -.32, Math.sin(a) * .14, { r: [Math.sin(a) * .7, 0, -Math.cos(a) * .7] })); }   // kołnierz ze słomy
  glowa.add(mesh3(new T3.CylinderGeometry(.46, .50, .035, 30), plaszcz, 0, .20, 0, { r: [.06, 0, .08] }), mesh3(new T3.ConeGeometry(.26, .52, 22, 4), plaszcz, .03, .46, -.02, { r: [-.10, 0, -.16] }));        // kapelusz
  const oczy = [], zar = new T3.MeshBasicMaterial({ color: '#ff7a1e', fog: false });
  for (const s of [-1, 1]) { glowa.add(mesh3(new T3.SphereGeometry(.062, 18, 12), nic, s * .10, .045, .205, { s: [1.1, .85, .5], cast: false })); const o = mesh3(new T3.SphereGeometry(.024, 12, 10), zar.clone(), s * .10, .04, .240, { cast: false }), h = glow3('#ff6a14', .34, .8); h.position.set(s * .10, .04, .27); glowa.add(o, h); oczy.push([o, h]); }
  glowa.add(mesh3(tube3([[-.13, -.11, .205], [-.05, -.145, .235], [.05, -.145, .235], [.13, -.11, .205]], .010, 20, 6), nic, 0, 0, 0, { cast: false }));                                                  // zszyte usta
  for (let i = 0; i < 7; i++) { const x = -.12 + i * .04; glowa.add(mesh3(new T3.CylinderGeometry(.005, .005, .075, 5), nic, x, -.13 - (1 - Math.pow(x / .13, 2)) * .012, .236 - Math.abs(x) * .16, { r: [0, 0, (i % 2 ? .25 : -.25)], cast: false })); }
  const api = { g, glowa, cialo, set({ t = 0, oczy: k = 0, nachyl = 0, przechyl = 0, wiatr = 1 } = {}) {        // oczy 0..1 = żar, nachyl = pochylenie do widza
    cialo.rotation.set(nachyl, 0, Math.sin(t * 1.1 + seed) * .025 * wiatr); glowa.rotation.set(nachyl * .3, 0, przechyl + Math.sin(t * .8 + seed * 2) * .03);
    oczy.forEach(([o, h]) => { o.material.color.set('#ff7a1e').multiplyScalar(.05 + 2.4 * k); h.material.opacity = .55 * k * (.88 + .12 * Math.sin(t * 23)); }); return api; } };
  return api.set();
}
const STRACH = (i) => zestaw('strach' + i, () => strach3(i + 1));

// ---------- 3. PLAN: ośnieżone pole pod lasem, płot, chata z jednym oknem ----------
const hPole = (x, z) => .10 * Math.sin(x * 2.2) * smooth(1.6, 4, Math.abs(x)) + (fbm2(x * .22 + 4, z * .22) - .5) * .7 * smooth(2, 10, Math.abs(x));   // wysokość terenu w punkcie
const POLE = () => zestaw('pole', () => {
  const sc = new T3.Scene(), cam = cam3(45); sc.fog = new T3.FogExp2('#182c52', .017);
  const niebo = new T3.HemisphereLight('#6a86d0', '#1a2036', .55), ksL = sun3('#a9c0ff', 1.5, [-16, 20, -14], [0, 0, -8], 24, 2048); sc.add(niebo, ksL, ksL.target);
  const ks = ksiezyc3(26); sc.add(gwiazdy3(), ks); ks.userData.set([-.20, .30, -.93], 1);
  sc.add(teren3({ h: hPole, w: 90, d: 110, sx: 130, sz: 160, z: -22, tone: (x) => .35 * smooth(1.8, .9, Math.abs(x)) }));
  const r = rnd3(7); for (let i = 0; i < 46; i++) { const a = -1.25 + 2.5 * (i / 45), R = 27 + r() * 9, x = Math.sin(a) * R, z = -6 - Math.cos(a) * R; const s = swierk3(5.5 + r() * 4.5, i + 1); s.position.set(x, hPole(x, z) - .2, z); sc.add(s); }   // ściana lasu
  const dr = mat3({ key: 'plot', color: '#4A3A2E', rim: .3, snow: .9 }); for (const s of [-1, 1]) for (let i = 0; i < 13; i++) { const z = 5 - i * 2.1, x = s * 2.5, y = hPole(x, z); sc.add(mesh3(box3(.10, 1.05, .10, .02), dr, x, y + .5, z)); for (const yy of [.42, .82]) sc.add(mesh3(box3(.05, .09, 2.1, .02), dr, x, y + yy, z - 1.05)); }   // płot po obu stronach drogi
  const chata = dom3({ seed: 3, col: '#5A3B28', w: 4.8, h: 2.6 }); chata.position.set(8.5, hPole(8.5, -15), -15); chata.rotation.y = -.6; sc.add(chata);
  const lampa = new T3.PointLight('#ffae5a', 0, 9, 1.4), sn = snow3(900, 26, 10, 26, .07, 3); sn.position.set(0, 0, -6); sc.add(lampa, sn);
  return { sc, cam, set(t, o = {}) { sc.userData.sky = { name: 'noc', t, moonDir: [-.20, .30, -.93], aurora: 0, clouds: .55 }; if (sn.userData.set) sn.userData.set(t); const L = o.lampa; lampa.intensity = L ? (o.moc ?? 2.4) * (.92 + .08 * Math.sin(t * 17)) : 0; if (L) lampa.position.set(...L); } };
});
const latarka = () => zestaw('latarka', () => { const m = mat3({ key: 'mosiadz', color: '#7A5A2A', rim: .7 }), g = grp(mesh3(new T3.CylinderGeometry(.075, .085, .05, 14), m, 0, -.26, 0), mesh3(new T3.ConeGeometry(.09, .08, 14), m, 0, -.04, 0), mesh3(new T3.TorusGeometry(.05, .008, 6, 18), m, 0, .035, 0), mesh3(new T3.CylinderGeometry(.045, .05, .15, 14), new T3.MeshBasicMaterial({ color: '#ffd89a', fog: false }), 0, -.16, 0, { cast: false })), h = glow3('#ffb25e', .9, .8); h.position.y = -.16; g.add(h); return { g }; });
const TRZY = [[-3.9, -7.5, .35], [0.6, -11.5, 0], [4.3, -8.6, -.35]];                       // gdzie stoją strachy: x, z, obrót
const kadr = (c, A, o) => G3.render(c, A.sc, A.cam, Object.assign({ bloom: .95, vig: .55, sat: 1.08 }, o));   // o: bloom, vig, sat, ex (jasność), gain (kolor)

function plan(t, ile, o = {}) {                                                              // wspólny plan: strachy + bohater z latarnią
  const A = POLE(), B = aktor('bohater'), L = latarka(), Z = o.z ?? 1.2; const st = TRZY.slice(0, 3).map(([x, z, ry], i) => { const s = STRACH(i); poz(s, x, hPole(x, z), z, ry); return s.set({ t, oczy: o.oczy || 0 }); });
  if (ile > 3) { const s = STRACH(3), [x, z, ry] = o.czwarty; poz(s, x, hPole(x, z), z, ry); st.push(s.set({ t, oczy: o.zar ?? 1, nachyl: o.nachyl || 0, przechyl: o.przechyl || 0 })); }
  poz(B, 0, 0, Z, o.ry ?? Math.PI); B.set(Object.assign({ t, arms: [[-.05, 0, -.16, -.2], [-1.25, 0, .18, -.35]], cold: true }, o.poza)); graj(A.sc, B, ...(o.ukryj ? st.slice(3) : st), L);
  B.g.updateWorldMatrix(true, true); const d = B.armR.hd.getWorldPosition(V3()); L.g.position.set(d.x, d.y - .07, d.z); A.set(t, { lampa: [d.x, d.y - .1, d.z], moc: o.moc }); return A;
}

// ---------- 4. UJĘCIA ----------
ujecie('hak', (c, t) => { const A = POLE(), s = STRACH(3), e = smooth(1.1, 1.25, t) * (t < 1.5 && Math.sin(t * 90) > .2 ? .3 : 1); poz(s, 0, 0, 0, 0); s.set({ t, oczy: e, nachyl: .10, przechyl: .22 * smooth(1.6, 2.0, t) }); graj(A.sc, s); A.set(t, { lampa: [.7, 1.7, 1.7], moc: 3 }); jazda(A.cam, [[0, [.10, 2.12, 1.55], [0, 2.26, .1], 40], [3, [.02, 2.16, 1.05], [0, 2.27, .1], 40]], t); kadr(c, A, { vig: .7 }); });
ujecie('pole', (c, t) => { const A = plan(t, 3, { moc: 5, z: 3.4 - t * .75, poza: { walk: t * 6.5, amp: .6, arms: [[-.05, 0, -.16, -.2], [-1.25, 0, .18, -.35]] } }); jazda(A.cam, [[0, [1.5, 2.9, 8.2], [0, 1.4, -6], 50], [3.8, [.9, 2.2, 6.0], [0, 1.4, -7], 48]], t); kadr(c, A); });
ujecie('licze', (c, t) => { const A = plan(t, 3, { ukryj: true, poza: { turn: Math.sin(t * 2.2) * .28, look: Math.sin(t * 2.2) * .8, talk: true, expr: 'neutral' }, ry: 0 }); jazda(A.cam, [[0, [.45, 1.35, 3.0], [0, 1.20, 1.2], 38], [3.4, [.15, 1.32, 2.7], [0, 1.22, 1.2], 38]], t); kadr(c, A); });
ujecie('trzy', (c, t) => { const A = plan(t, 3, { z: 6 }); const k = Math.min(2, Math.floor(t / 1.1)), [x, z] = TRZY[k]; jazda(A.cam, [[0, [x * .55, 1.9, z + 4.2], [x, 1.8, z], 40], [3.4, [x * .55, 1.9, z + 3.4], [x, 1.8, z], 40]], t); A.set(t, { lampa: [x * .6, 2.0, z + 2.0], moc: 4 }); kadr(c, A); });
ujecie('cztery', (c, t) => { const A = plan(t, 4, { czwarty: [-1.45, -4.6, .18], zar: smooth(2.2, 2.4, t), poza: { arms: [[-.05, 0, -.16, -.2], [-1.25, 0, .18, -.35]] } }); jazda(A.cam, [[0, [.75, 2.0, 4.3], [-.2, 1.55, -5], 50], [4, [.35, 1.9, 3.3], [-.7, 1.65, -5], 42]], t); kadr(c, A); });
ujecie('blizej', (c, t) => { const u = t < 1.7 ? 0 : 1, A = plan(t, 4, { ry: 0, ukryj: true, czwarty: u ? [-.62, .05, .25] : [-1.3, -3.6, .2], nachyl: u ? .30 : 0, przechyl: u ? .25 : 0, poza: { expr: 'shock', tears: true, trem: 1, look: u ? -.9 : 0, turn: u ? -.12 : 0 } }); jazda(A.cam, [[0, [.42, 1.52, 3.5], [-.12, 1.42, 1.0], 42], [3.8, [.30, 1.50, 3.05], [-.16, 1.50, 1.0], 42]], t, { shake: u && t < 2.0 ? .06 : 0 }); kadr(c, A, { vig: .68 }); });
ujecie('skok', (c, t) => { if (t > 1.1) { c.fillStyle = '#000'; c.fillRect(0, 0, W, H); return; } const A = POLE(), s = STRACH(3), k = ease3((t - .15) / .22); poz(s, 0, 0, lerp(-2.2, 0, k), 0); s.set({ t, oczy: 1.2, nachyl: .02 + .10 * k, przechyl: -.18 }); graj(A.sc, s); A.set(t, { lampa: [.5, 1.9, 1.8], moc: 4 }); jazda(A.cam, [[0, [0, 1.92, 1.15], [0, 2.26, 0], 46], [1, [0, 1.92, 1.05], [0, 2.26, 0], 46]], t, { shake: t > .3 ? .14 : 0 }); kadr(c, A, { vig: .75, gain: [1.12, .95, .85] }); });
