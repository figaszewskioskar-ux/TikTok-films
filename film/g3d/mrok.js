// MROK – nowy, realistyczny styl potworów. Ciało to jedna organiczna powierzchnia (pole odległości -> siatka), skóra z porami i żyłami, sierść z pojedynczych włosów.
// Bryły: B.kap(a, b, r1, r2) = stożek o okrągłych końcach, B.eli(środek, promienie) = elipsoida. bryla([{f, k, minus}]) łączy je miękko.
const MR = (() => {
  const len3 = (x, y, z) => Math.sqrt(x * x + y * y + z * z);
  const kap = (a, b, r1, r2 = r1) => { const bx = b[0] - a[0], by = b[1] - a[1], bz = b[2] - a[2], L = bx * bx + by * by + bz * bz; return (x, y, z) => { const px = x - a[0], py = y - a[1], pz = z - a[2]; let t = (px * bx + py * by + pz * bz) / L; t = t < 0 ? 0 : t > 1 ? 1 : t; return len3(px - bx * t, py - by * t, pz - bz * t) - (r1 + (r2 - r1) * t); }; };
  const eli = (c, r, rot) => { const inv = rot ? new T3.Matrix4().makeRotationFromEuler(new T3.Euler(...rot)).invert().elements : null; return (x, y, z) => { x -= c[0]; y -= c[1]; z -= c[2]; if (inv) { const a = inv[0] * x + inv[4] * y + inv[8] * z, b = inv[1] * x + inv[5] * y + inv[9] * z; z = inv[2] * x + inv[6] * y + inv[10] * z; x = a; y = b; } const k0 = len3(x / r[0], y / r[1], z / r[2]), k1 = len3(x / (r[0] * r[0]), y / (r[1] * r[1]), z / (r[2] * r[2])); return k1 < 1e-6 ? -Math.min(...r) : k0 * (k0 - 1) / k1; }; };
  const bryla = (L) => (x, y, z) => { let d = 1e3; for (const { f, k = .02, minus } of L) { const e = f(x, y, z); if (minus) { const h = Math.max(k - Math.abs(-e - d), 0) / k; d = Math.max(d, -e) + h * h * k * .25; } else { const h = Math.max(k - Math.abs(e - d), 0) / k; d = Math.min(d, e) - h * h * k * .25; } } return d; };
  const lustro = (L) => L.flatMap(q => q.lr ? [{ ...q, f: q.f }, { ...q, f: (x, y, z) => q.f(-x, y, z) }] : [q]);
  // siatka powierzchni f = 0 (surface nets)
  function siatka(f, a, b, h) {
    const nx = Math.ceil((b[0] - a[0]) / h) + 1, ny = Math.ceil((b[1] - a[1]) / h) + 1, nz = Math.ceil((b[2] - a[2]) / h) + 1, V = new Float32Array(nx * ny * nz), ix = (i, j, k) => i + nx * (j + ny * k);
    for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) V[ix(i, j, k)] = f(a[0] + i * h, a[1] + j * h, a[2] + k * h);
    const id = new Int32Array(nx * ny * nz).fill(-1), P = [], I = [], C = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]], E = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
    for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) { let m = 0; const v = C.map((c, n) => { const q = V[ix(i + c[0], j + c[1], k + c[2])]; if (q < 0) m |= 1 << n; return q; }); if (!m || m === 255) continue; let x = 0, y = 0, z = 0, n = 0; for (const [p, q] of E) if ((v[p] < 0) !== (v[q] < 0)) { const t = v[p] / (v[p] - v[q]); x += C[p][0] + (C[q][0] - C[p][0]) * t; y += C[p][1] + (C[q][1] - C[p][1]) * t; z += C[p][2] + (C[q][2] - C[p][2]) * t; n++; } id[ix(i, j, k)] = P.length / 3; P.push(a[0] + (i + x / n) * h, a[1] + (j + y / n) * h, a[2] + (k + z / n) * h); }
    const quad = (p, q, r, s, o) => { if (p < 0 || q < 0 || r < 0 || s < 0) return; o ? I.push(p, q, r, p, r, s) : I.push(p, r, q, p, s, r); };
    for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) { const v = V[ix(i, j, k)] < 0; if (v !== V[ix(i + 1, j, k)] < 0) quad(id[ix(i, j - 1, k - 1)], id[ix(i, j, k - 1)], id[ix(i, j, k)], id[ix(i, j - 1, k)], v); if (v !== V[ix(i, j + 1, k)] < 0) quad(id[ix(i - 1, j, k - 1)], id[ix(i - 1, j, k)], id[ix(i, j, k)], id[ix(i, j, k - 1)], v); if (v !== V[ix(i, j, k + 1)] < 0) quad(id[ix(i - 1, j - 1, k)], id[ix(i, j - 1, k)], id[ix(i, j, k)], id[ix(i - 1, j, k)], v); }
    const g = new T3.BufferGeometry(), p = new Float32Array(P), n = new Float32Array(P.length), e = h * .6; g.setAttribute('position', new T3.BufferAttribute(p, 3)); g.setIndex(I);
    for (let i = 0; i < p.length; i += 3) { const x = p[i], y = p[i + 1], z = p[i + 2], a = f(x + e, y, z) - f(x - e, y, z), b = f(x, y + e, z) - f(x, y - e, z), c = f(x, y, z + e) - f(x, y, z - e), l = len3(a, b, c) || 1; n[i] = a / l; n[i + 1] = b / l; n[i + 2] = c / l; } g.setAttribute('normal', new T3.BufferAttribute(n, 3)); return g;
  }
  // kolory wierzchołków: kol(x, y, z, nx, ny, nz) -> [r,g,b]; zaciemnienie zagłębień liczone z pola
  function maluj(g, f, kol, s = .035) { const p = g.attributes.position, n = g.attributes.normal, c = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = n.getX(i), b = n.getY(i), d = n.getZ(i); let o = 0; for (const q of [.4, 1, 2]) o += clamp((q * s - f(x + a * q * s, y + b * q * s, z + d * q * s)) / (q * s)) / 3; const k = Math.pow(1 - clamp(o) * .92, 1.6), q = kol(x, y, z, a, b, d); c[i * 3] = q[0] * k; c[i * 3 + 1] = q[1] * k; c[i * 3 + 2] = q[2] * k; } g.setAttribute('color', new T3.BufferAttribute(c, 3)); return g; }
  // materiał z fakturą liczoną w przestrzeni: sk = skala plam, wyp = głębokość nierówności, zyl = żyły, mok = wilgoć (plamy połysku), str = rozciągnięcie (słoje)
  function mat(o = {}) {
    const { sk = 14, wyp = .5, zyl = 0, mok = 0, str = [1, 1, 1], plam = .5, brud = '#1a120c', swiat = 0, por = 1, ...r } = o; for (const k of ['color', 'emissive']) if (r[k]) r[k] = new T3.Color(r[k]);
    const m = new T3.MeshStandardMaterial({ roughness: .7, metalness: 0, ...r }), un = { mSk: { value: sk }, mWy: { value: wyp }, mZy: { value: zyl }, mMo: { value: mok }, mPl: { value: plam }, mPo: { value: por }, mSt: { value: V3(...str) }, mBr: { value: new T3.Color(brud) } }; m.userData.u = un;
    m.onBeforeCompile = (s) => { Object.assign(s.uniforms, un);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMP; varying vec3 vMX; varying vec3 vMY; varying vec3 vMZ;').replace('#include <project_vertex>', `#include <project_vertex>
        { vec4 q = vec4( position, 1. ); mat3 nm = normalMatrix;
        #ifdef USE_INSTANCING
          q = instanceMatrix * q; vMP = q.xyz + instanceMatrix[3].xyz * 3.7;
        #else
          vMP = ${swiat ? '( modelMatrix * q ).xyz' : 'q.xyz'};
        #endif
        vMX = nm * vec3( 1., 0., 0. ); vMY = nm * vec3( 0., 1., 0. ); vMZ = nm * vec3( 0., 0., 1. ); }`);
      s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
        varying vec3 vMP; varying vec3 vMX; varying vec3 vMY; varying vec3 vMZ; uniform float mSk, mWy, mZy, mMo, mPl, mPo; uniform vec3 mSt, mBr; float mWet;
        float mh( vec3 p ) { p = fract( p * .3183099 + .1 ); p *= 17.; return fract( p.x * p.y * p.z * ( p.x + p.y + p.z ) ); }
        float mn( vec3 x ) { vec3 i = floor( x ), f = fract( x ); f = f * f * ( 3. - 2. * f ); return mix( mix( mix( mh( i ), mh( i + vec3( 1, 0, 0 ) ), f.x ), mix( mh( i + vec3( 0, 1, 0 ) ), mh( i + vec3( 1, 1, 0 ) ), f.x ), f.y ), mix( mix( mh( i + vec3( 0, 0, 1 ) ), mh( i + vec3( 1, 0, 1 ) ), f.x ), mix( mh( i + vec3( 0, 1, 1 ) ), mh( i + vec3( 1, 1, 1 ) ), f.x ), f.y ), f.z ); }
        float mz( vec3 p ) { float a = abs( mn( p * 1.3 + 2.7 * mn( p * .9 + 7. ) ) - .5 ); return 1. - smoothstep( .0, .055, a ); }
        float mw( vec3 q ) { vec3 p = q * mSk * mSt; float v = mn( p ) * .5 + mn( p * 2.7 + 5. ) * .28 + mn( p * 7.3 + 1. ) * .16; if ( mPo > 0. ) v += mn( p * 19. ) * .075 * mPo; if ( mZy > 0. ) v += mz( q * mSk * .8 ) * .14 * mZy; return v; }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        { vec3 p = vMP * mSk * mSt; float a = mn( p * .35 + 11. ) * .6 + mn( p * 1.7 + 3. ) * .4, b = mn( p * 6. ); diffuseColor.rgb = mix( diffuseColor.rgb, mBr, clamp( smoothstep( .42, .78, a ) * mPl + ( b - .5 ) * .35 * mPl, 0., 1. ) ); diffuseColor.rgb *= .78 + .44 * mn( p * 15. );
          if ( mZy > 0. ) diffuseColor.rgb = mix( diffuseColor.rgb, diffuseColor.rgb * vec3( .55, .42, .62 ), mz( vMP * mSk * .8 ) * .75 * mZy ); mWet = mMo * smoothstep( .45, .7, mn( p * .55 + 21. ) ); }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp( roughnessFactor * ( .82 + .36 * mn( vMP * mSk * 5. ) ) * ( 1. - .75 * mWet ), .08, 1. );')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if ( mWy > 0. ) { float e = .035 / mSk, h0 = mw( vMP ); vec3 g = vec3( mw( vMP + vec3( e, 0., 0. ) ), mw( vMP + vec3( 0., e, 0. ) ), mw( vMP + vec3( 0., 0., e ) ) ) - h0; g *= mWy * ( 1. - .5 * mWet ) * 3.2 / .035 * .06; vec3 gv = g.x * vMX + g.y * vMY + g.z * vMZ; normal = normalize( normal - ( gv - dot( gv, normal ) * normal ) ); }`); };
    m.customProgramCacheKey = () => 'mrok' + swiat; return m;
  }
  // sierść: n włosów na siatce g; dl(x,y,z) = długość 0..1 (0 = łysina), czesz(x,y,z,n) = kierunek czesania
  function siersc(g, n, o) { const { dl, czesz, d = .05, w = .0016, kol = () => [.3, .25, .2], seed = 3, odst = .35, chaos = .3 } = o, r = rnd3(seed), p = g.attributes.position, nr = g.attributes.normal, I = g.index.array, T = I.length / 3, A = new Float32Array(T); let s = 0; const a = V3(), b = V3(), c = V3(), N = V3(), D = V3(), Q = V3(), S = V3();
    for (let i = 0; i < T; i++) { a.fromBufferAttribute(p, I[i * 3]); b.fromBufferAttribute(p, I[i * 3 + 1]); c.fromBufferAttribute(p, I[i * 3 + 2]); s += b.sub(a).cross(c.sub(a)).length(); A[i] = s; }
    const P = [], NN = [], C = []; for (let i = 0; i < n; i++) { const u = (i + Math.random() * 0 + hash(i * 1.37 + seed)) / n * s; let lo = 0, hi = T - 1; while (lo < hi) { const m = (lo + hi) >> 1; A[m] < u ? lo = m + 1 : hi = m; } let u1 = hash(i * 3.1 + seed), v1 = hash(i * 5.7 + seed + 9); if (u1 + v1 > 1) { u1 = 1 - u1; v1 = 1 - v1; } const [i0, i1, i2] = [I[lo * 3], I[lo * 3 + 1], I[lo * 3 + 2]];
      a.fromBufferAttribute(p, i0); b.fromBufferAttribute(p, i1).sub(a); c.fromBufferAttribute(p, i2).sub(a); a.addScaledVector(b, u1).addScaledVector(c, v1); N.fromBufferAttribute(nr, i0); const L = dl(a.x, a.y, a.z, N) * (.55 + .7 * hash(i * 2.3 + 4)); if (L <= .03) continue;
      const kep = noise2(a.x * 34 + a.z * 21 + 40, a.y * 34 - a.z * 17 + 40); D.set(...czesz(a.x, a.y, a.z, N)).normalize(); D.addScaledVector(N, odst + (kep - .5) * .3); D.x += (hash(i * 7.7) - .5) * chaos + (kep - .5) * .8; D.y += (hash(i * 8.9) - .5) * chaos; D.z += (hash(i * 9.3) - .5) * chaos + (noise2(a.y * 30 + 9, a.x * 30 + 70) - .5) * .8; D.normalize(); const l = d * L; S.copy(D).cross(N).normalize(); if (!S.lengthSq()) S.set(1, 0, 0); S.applyAxisAngle(D, (hash(i * 4.1) - .5) * 2.4).multiplyScalar(w * (.7 + hash(i * 6.1) * .7));
      const k = kol(a.x, a.y, a.z, kep, hash(i * 1.9)), m = Q.copy(a).addScaledVector(D, l * .5).addScaledVector(N, l * .06), t = a.clone().addScaledVector(D, l); t.y -= l * .22; const pn = (v, sg) => { P.push(v.x + S.x * sg, v.y + S.y * sg, v.z + S.z * sg); }, put = (cs) => { for (const q of cs) { C.push(k[0] * q, k[1] * q, k[2] * q); NN.push(N.x * .75 + D.x * .4, N.y * .75 + D.y * .4 + .1, N.z * .75 + D.z * .4); } };
      pn(a, -1); pn(a, 1); pn(m, .75); put([.22, .22, .75]); pn(a, -1); pn(m, .75); pn(m, -.75); put([.22, .75, .75]); pn(m, -.75); pn(m, .75); pn(t, 0); put([.75, .75, 1.25]); }
    const q = new T3.BufferGeometry(); q.setAttribute('position', new T3.BufferAttribute(new Float32Array(P), 3)); q.setAttribute('normal', new T3.BufferAttribute(new Float32Array(NN), 3)); q.setAttribute('color', new T3.BufferAttribute(new Float32Array(C), 3)); const m = new T3.Mesh(q, new T3.MeshStandardMaterial({ vertexColors: true, roughness: .62, side: T3.DoubleSide })); m.castShadow = false; m.receiveShadow = true; m.frustumCulled = false; return m; }
  return { kap, eli, bryla, lustro, siatka, maluj, mat, siersc };
})();
