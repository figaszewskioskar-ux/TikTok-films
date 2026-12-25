// Silnik 3D do filmów (three.js w canvasie 2D): światło, cienie, niebo z zorzą, poświata, korekcja barw.
// Użycie w scenie: G3.render(c, scena, kamera, { ...opcje }) rysuje gotową klatkę 3D na płótnie filmu.
const T3 = window.THREE;
T3.ColorManagement.enabled = true;
// --- tańsze, miękkie cienie (4 próbki z obrotem) i miękkie światło na krawędziach ---
{
  const k = 'shadowmap_pars_fragment', src = T3.ShaderChunk[k], a = src.indexOf('#if defined( SHADOWMAP_TYPE_PCF )'), b = src.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )');
  T3.ShaderChunk[k] = src.slice(0, a) + `#if defined( SHADOWMAP_TYPE_PCF )
    vec2 ts4 = shadowRadius / shadowMapSize; float an4 = 6.2831853 * fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( 0.06711056, 0.00583715 ) ) ) );
    vec2 e1 = vec2( cos( an4 ), sin( an4 ) ) * ts4, e2 = vec2( - e1.y, e1.x ) * .55;
    shadow = ( texture2DCompare( shadowMap, shadowCoord.xy + e1, shadowCoord.z ) + texture2DCompare( shadowMap, shadowCoord.xy - e1, shadowCoord.z ) + texture2DCompare( shadowMap, shadowCoord.xy + e2, shadowCoord.z ) + texture2DCompare( shadowMap, shadowCoord.xy - e2, shadowCoord.z ) ) * .25;
  ` + src.slice(b);
  T3.ShaderChunk.lights_lambert_pars_fragment = T3.ShaderChunk.lights_lambert_pars_fragment.replace('saturate( dot( geometryNormal, directLight.direction ) )', 'saturate( ( dot( geometryNormal, directLight.direction ) + .22 ) / 1.22 )');
}
const G3 = (() => {
  const RS = +(new URLSearchParams(location.search).get('rs') || 1), RW = Math.round(W * RS), RH = Math.round(H * RS); // ?rs=.5 = szybki szkic
  const gl = document.createElement('canvas');
  const R = new T3.WebGLRenderer({ canvas: gl, antialias: false, preserveDrawingBuffer: true, alpha: false });
  R.setPixelRatio(1); R.setSize(RW, RH, false); R.shadowMap.enabled = true; R.shadowMap.type = T3.PCFShadowMap; R.outputColorSpace = T3.LinearSRGBColorSpace; R.toneMapping = T3.NoToneMapping; R.autoClear = true;
  const rt = (w, h, o = {}) => new T3.WebGLRenderTarget(w, h, Object.assign({ type: T3.HalfFloatType, depthBuffer: false, minFilter: T3.LinearFilter, magFilter: T3.LinearFilter }, o));
  const main = rt(RW, RH, { samples: RS < 1 ? 0 : 4, depthBuffer: true }), sky = rt(270, 480), b1 = rt(270, 480), b2 = rt(270, 480), c1 = rt(90, 160), c2 = rt(90, 160);
  const qcam = new T3.OrthographicCamera(-1, 1, 1, -1, 0, 1), qsc = new T3.Scene(), qm = new T3.Mesh(new T3.PlaneGeometry(2, 2)); qm.frustumCulled = false; qsc.add(qm);
  const VS = 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }';
  const pass = (fs, un) => new T3.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: un, depthTest: false, depthWrite: false });
  const draw = (m, target) => { qm.material = m; R.setRenderTarget(target); R.render(qsc, qcam); };
  // niebo: gradient, księżyc, zorza (liczone w małej rozdzielczości)
  const mSky = pass(`varying vec2 vUv; uniform vec3 uTop,uHor,uGnd,uAur,uAur2,uMoonC; uniform vec3 uX,uY,uZ,uMoon; uniform vec2 uF; uniform float uT,uA,uMoonS,uCl; uniform vec3 uClC;
    float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
    void main(){ vec2 q=(vUv*2.-1.)*uF; vec3 d=normalize(uX*q.x+uY*q.y-uZ); float y=d.y; vec3 col=mix(uHor,uTop,pow(clamp(y*1.25,0.,1.),.6)); col=mix(col,uGnd,smoothstep(.0,-.12,y));
      if(uA>0.&&y>.0){ float az=atan(d.x,-d.z); float w=0.; vec3 ac=vec3(0.); for(int i=0;i<3;i++){ float fi=float(i); float base=.20+fi*.13+.09*sin(az*2.3+fi*1.9+uT*.10)+.05*sin(az*5.1-fi*2.7+uT*.17); float q2=(y-base)/(.20+.07*fi); float cur=smoothstep(0.,.07,q2)*exp(-max(q2,0.)*2.1); float ray=.35+.65*pow(n(vec2(az*26.+fi*31.,uT*.35+fi)),1.4); float br=.35+.65*n(vec2(az*2.6+fi*9.,uT*.12)); float a=cur*ray*br*(1.-fi*.18); w+=a; ac+=mix(uAur,uAur2,clamp(q2*.75,0.,1.))*a; } col+=ac*uA*smoothstep(.0,.6,3.14159-abs(az)); }
      float m=max(dot(d,uMoon),0.); col+=uMoonC*uMoonS*(pow(m,260.)*.55+pow(m,40.)*.16+pow(m,7.)*.05);
      if(uCl>0.&&y>-.02){ vec2 p=d.xz/(max(y,0.)+.20)*.9+vec2(uT*.014,uT*.004); float f=n(p*1.1)*.46+n(p*2.4+7.)*.28+n(p*5.3+3.)*.16+n(p*11.+1.)*.10; float k=smoothstep(.40,.74,f)*uCl*smoothstep(-.02,.10,y); vec3 cc=uClC*(.55+.75*smoothstep(.45,.9,f))+uMoonC*uMoonS*(pow(m,10.)*.34+pow(m,60.)*.5); col=mix(col,cc,k); }
      gl_FragColor=vec4(col,1.); }`,
    { uTop: { value: new T3.Color() }, uHor: { value: new T3.Color() }, uGnd: { value: new T3.Color() }, uAur: { value: new T3.Color('#38ffb0') }, uAur2: { value: new T3.Color('#7a5cff') }, uMoonC: { value: new T3.Color('#dfe9ff') }, uMoon: { value: new T3.Vector3(0, .5, -1).normalize() }, uMoonS: { value: 1 }, uX: { value: new T3.Vector3() }, uY: { value: new T3.Vector3() }, uZ: { value: new T3.Vector3() }, uF: { value: new T3.Vector2() }, uT: { value: 0 }, uA: { value: 0 }, uCl: { value: 0 }, uClC: { value: new T3.Color() } });
  const mCopy = pass('varying vec2 vUv; uniform sampler2D t; void main(){ gl_FragColor=texture2D(t,vUv); }', { t: { value: null } });
  const mBright = pass('varying vec2 vUv; uniform sampler2D t; uniform float th; void main(){ vec3 s=vec3(0.); vec2 e=vec2(1./540.,1./960.); s+=texture2D(t,vUv+e*vec2(-1,-1)).rgb; s+=texture2D(t,vUv+e*vec2(1,-1)).rgb; s+=texture2D(t,vUv+e*vec2(-1,1)).rgb; s+=texture2D(t,vUv+e*vec2(1,1)).rgb; s=min(s*.25,vec3(12.)); float l=max(s.r,max(s.g,s.b)); gl_FragColor=vec4(s*smoothstep(th,th+.9,l),1.); }', { t: { value: null }, th: { value: .75 } });
  const mBlur = pass('varying vec2 vUv; uniform sampler2D t; uniform vec2 d; void main(){ vec3 s=texture2D(t,vUv).rgb*.227; s+=(texture2D(t,vUv+d*1.385).rgb+texture2D(t,vUv-d*1.385).rgb)*.316; s+=(texture2D(t,vUv+d*3.231).rgb+texture2D(t,vUv-d*3.231).rgb)*.0703; gl_FragColor=vec4(s,1.); }', { t: { value: null }, d: { value: new T3.Vector2() } });
  const mOut = pass(`varying vec2 vUv; uniform sampler2D t,tb,tc; uniform float ex,bl,vig,sat,ab,gr,sd; uniform vec3 lift,gain;
    float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233))+sd)*43758.5453); }
    vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
    void main(){ vec2 q=vUv-.5; vec3 c; if(ab>0.){ vec2 o=q*dot(q,q)*ab; c=vec3(texture2D(t,vUv+o).r,texture2D(t,vUv).g,texture2D(t,vUv-o).b); } else c=texture2D(t,vUv).rgb;
      c+=(texture2D(tb,vUv).rgb*.6+texture2D(tc,vUv).rgb*.8)*bl; c*=ex*gain; float v=1.-vig*smoothstep(.28,.95,length(q*vec2(.92,.78))*1.42); c*=v; c=aces(c); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c+=lift*(1.-l)*(1.-l);
      c=pow(clamp(c,0.,1.),vec3(1./2.2)); c+=(h(vUv*vec2(1080.,1920.))-.5)*gr; gl_FragColor=vec4(c,1.); }`,
    { t: { value: null }, tb: { value: null }, tc: { value: null }, ex: { value: 1 }, bl: { value: .8 }, vig: { value: .55 }, sat: { value: 1.08 }, ab: { value: 0 }, gr: { value: .045 }, sd: { value: 0 }, lift: { value: new T3.Vector3() }, gain: { value: new T3.Vector3(1, 1, 1) } });
  const SKY = { noc: ['#071230', '#1b3560', '#0a1428', 1, .55], zmierzch: ['#141b4a', '#8a5a78', '#1a1c34', .3, .0], ranek: ['#5f86c4', '#f3c9b0', '#c9d2e6', 0, 0], ciemno: ['#02040c', '#0b1730', '#04070f', .0, .18] };
  let frame = 0;
  function render(c, scene, cam, o = {}) {
    cam.updateMatrixWorld(); const e = cam.matrixWorld.elements;
    const sk = scene.userData.sky;
    if (sk) { const u = mSky.uniforms, P = SKY[sk.name] || SKY.noc; u.uTop.value.set(sk.top || P[0]); u.uHor.value.set(sk.hor || P[1]); u.uGnd.value.set(sk.gnd || P[2]); u.uCl.value = sk.clouds ?? 0; u.uClC.value.set(sk.cloudC || '#2a4270'); u.uMoonS.value = sk.moon ?? P[3]; u.uA.value = sk.aurora ?? P[4]; u.uT.value = sk.t || 0; if (sk.moonDir) u.uMoon.value.set(...sk.moonDir).normalize(); u.uX.value.set(e[0], e[1], e[2]); u.uY.value.set(e[4], e[5], e[6]); u.uZ.value.set(e[8], e[9], e[10]); const f = Math.tan(cam.fov * Math.PI / 360); u.uF.value.set(f * cam.aspect, f); draw(mSky, sky); scene.background = sky.texture; }
    R.setRenderTarget(main); R.render(scene, cam);
    mBright.uniforms.t.value = main.texture; mBright.uniforms.th.value = o.th ?? .75; draw(mBright, b1);
    const bu = mBlur.uniforms; const bl = (src, dst, x, y) => { bu.t.value = src.texture; bu.d.value.set(x, y); draw(mBlur, dst); };
    bl(b1, b2, 1 / 270, 0); bl(b2, b1, 0, 1 / 480); bl(b1, b2, 2 / 270, 0); bl(b2, b1, 0, 2 / 480);
    bl(b1, c1, 1 / 90, 0); bl(c1, c2, 0, 1 / 160); bl(c2, c1, 2 / 90, 0); bl(c1, c2, 0, 2 / 160); bl(c2, c1, 4 / 90, 0); bl(c1, c2, 0, 4 / 160);
    const u = mOut.uniforms; u.t.value = main.texture; u.tb.value = b1.texture; u.tc.value = c2.texture; u.ex.value = o.ex ?? 1; u.bl.value = o.bloom ?? .9; u.vig.value = o.vig ?? .5; u.sat.value = o.sat ?? 1.1; u.ab.value = o.ab ?? 0; u.gr.value = o.grain ?? .05; u.sd.value = (frame++ % 97) * .37;
    u.lift.value.set(...(o.lift || [.004, .008, .022])); u.gain.value.set(...(o.gain || [1, 1, 1])); draw(mOut, null); R.setRenderTarget(null);
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = o.alpha ?? 1; c.drawImage(gl, 0, 0, W, H); c.restore();
  }
  // render sceny do małej tekstury (np. zdjęcie na ścianie)
  function toTex(scene, cam, w, h) { const t = rt(w, h, { samples: 4, depthBuffer: true, type: T3.HalfFloatType }); R.setRenderTarget(t); R.render(scene, cam); R.setRenderTarget(null); return t.texture; }
  return { R, render, toTex, gl };
})();

// ---------- narzędzia ----------
const V3 = (x = 0, y = 0, z = 0) => new T3.Vector3(x, y, z);
const rnd3 = (s) => { let a = s * 9301 + 49297; return () => (a = (a * 9301 + 49297) % 233280) / 233280; };
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const noise2 = (x, y) => { const ix = Math.floor(x), iy = Math.floor(y), fx = x - ix, fy = y - iy, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), h = (a, b) => hash(a * 1.37 + b * 57.11 + 3.3); return lerp(lerp(h(ix, iy), h(ix + 1, iy), u), lerp(h(ix, iy + 1), h(ix + 1, iy + 1), u), v); };
const fbm2 = (x, y) => noise2(x, y) * .55 + noise2(x * 2.1 + 5, y * 2.1 + 9) * .28 + noise2(x * 4.3 + 11, y * 4.3 + 3) * .17;
function cvTex(w, h, fn, o = {}) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d'); fn(g, w, h); const t = new T3.CanvasTexture(cv); t.colorSpace = o.data ? T3.NoColorSpace : T3.SRGBColorSpace; t.anisotropy = 4; if (o.rep) { t.wrapS = t.wrapT = T3.RepeatWrapping; t.repeat.set(...o.rep); } t.userData = { cv, g }; return t; }

// materiał: matowy, z poświatą krawędzi (rim), śniegiem na górnych powierzchniach (snow) i ciemniejszym dołem (ao)
const MATS = {};
function mat3(o = {}) {
  const key = o.key; if (key && MATS[key]) return MATS[key];
  const { rim = .35, rimC = '#7fa8ff', rimP = 3, snow = 0, snowC = '#e9f1ff', ao = 0, metal = 0, bump, ziarno, key: _k, ...r } = o; const FK = typeof window !== 'undefined' && window.FAKT;   // FAKT = nowa faktura materiałów (od leg47)
  if (r.color) r.color = new T3.Color(r.color); if (r.emissive) r.emissive = new T3.Color(r.emissive);
  if (FK && r.map && bump !== 0 && !r.transparent) { r.bumpMap = r.map; r.bumpScale = bump ?? 1.6; }
  const m = new T3.MeshLambertMaterial(r); const un = m.userData.u = { rimK: { value: rim }, rimC: { value: new T3.Color(rimC) }, snowK: { value: snow }, snowC: { value: new T3.Color(snowC) }, aoK: { value: ao }, metK: { value: metal }, ziaK: { value: FK ? (ziarno ?? (r.map ? .35 : 1)) : 0 } };
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, un);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWN; varying vec3 vWP; varying vec3 vOP;').replace('#include <project_vertex>', `#include <project_vertex>
      { vOP = position * length( modelMatrix[0].xyz ); vec3 wn = objectNormal; vec4 wp = vec4( transformed, 1.0 );
      #ifdef USE_INSTANCING
        wn = mat3( instanceMatrix ) * wn; wp = instanceMatrix * wp;
      #endif
      vWN = normalize( mat3( modelMatrix ) * wn ); vWP = ( modelMatrix * wp ).xyz; }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWN; varying vec3 vWP; varying vec3 vOP; uniform float rimK, snowK, aoK, metK, ziaK; uniform vec3 rimC, snowC;\nfloat hz3( vec3 p ) { p = fract( p * .3183 + .1 ); p *= 17.; return fract( p.x * p.y * p.z * ( p.x + p.y + p.z ) ); }\nfloat nz3( vec3 x ) { vec3 i = floor( x ), f = fract( x ); f = f * f * ( 3. - 2. * f ); return mix( mix( mix( hz3( i ), hz3( i + vec3( 1, 0, 0 ) ), f.x ), mix( hz3( i + vec3( 0, 1, 0 ) ), hz3( i + vec3( 1, 1, 0 ) ), f.x ), f.y ), mix( mix( hz3( i + vec3( 0, 0, 1 ) ), hz3( i + vec3( 1, 0, 1 ) ), f.x ), mix( hz3( i + vec3( 0, 1, 1 ) ), hz3( i + vec3( 1, 1, 1 ) ), f.x ), f.y ), f.z ); }')
      .replace('#include <specularmap_fragment>', `#include <specularmap_fragment>
      if ( snowK > 0. ) { float sn = smoothstep( .45, .72, normalize( vWN ).y + ( .16 * sin( vWP.x * 3.1 ) * sin( vWP.z * 2.7 ) + .07 * sin( vWP.x * 11. + vWP.z * 7. ) ) / ( 1. + .0025 * dot( vViewPosition, vViewPosition ) ) ) * snowK; diffuseColor.rgb = mix( diffuseColor.rgb, snowC, sn ); }
      if ( ziaK > 0. ) { float dl = 1. / ( 1. + .06 * dot( vViewPosition, vViewPosition ) ); float zz = ( nz3( vOP * 9. + 3. ) - .5 ) * .26 + ( nz3( vOP * 38. ) - .5 ) * .20 * dl + ( nz3( vOP * 150. ) - .5 ) * .26 * dl; diffuseColor.rgb *= 1. + zz * ziaK; }
      if ( aoK > 0. ) diffuseColor.rgb *= mix( 1. - aoK, 1., smoothstep( 0., 1.6, vWP.y ) );`)
      .replace('#include <opaque_fragment>', `if ( metK > 0. ) { vec3 rv = reflect( -normalize( vViewPosition ), normal ); float e = smoothstep( .1, .75, rv.y ) * .75 + smoothstep( .10, .0, abs( rv.y + .12 ) ) * .35 + pow( saturate( dot( rv, normalize( vec3( -.45, .55, .7 ) ) ) ), 26. ) * 2.2; outgoingLight = outgoingLight * ( .55 + .9 * e * metK ) + diffuseColor.rgb * e * metK * ( .25 + .9 * length( outgoingLight ) ); }
      { float rf = pow( 1. - saturate( dot( normal, normalize( vViewPosition ) ) ), ${rimP.toFixed(1)} ); outgoingLight += rimC * rf * rimK * ( .35 + .65 * saturate( vWN.y * .6 + .5 ) ); }
      #include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'mat3' + rimP; if (key) MATS[key] = m; return m;
}
const mesh3 = (geo, mt, x = 0, y = 0, z = 0, o = {}) => { const m = new T3.Mesh(geo, mt); m.position.set(x, y, z); if (o.r) m.rotation.set(...o.r); if (o.s) Array.isArray(o.s) ? m.scale.set(...o.s) : m.scale.setScalar(o.s); m.castShadow = o.cast ?? true; m.receiveShadow = o.recv ?? true; return m; };
const box3 = (w, h, d, r = .05, s = 2) => new T3.RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
const grp = (...ch) => { const g = new T3.Group(); for (const x of ch.flat()) if (x) g.add(x); return g; };
// superelipsoida – „kwadratowa kula” (głowy, czapki, tułów)
function supell(a, b, c, n = 3, seg = 48, o = {}) { const g = new T3.SphereGeometry(1, seg, Math.round(seg * .7)), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const k = Math.pow(Math.pow(Math.abs(x), n) + Math.pow(Math.abs(y), n) + Math.pow(Math.abs(z), n), -1 / n); x *= k; y *= k; z *= k;
    if (o.planar) { let u = x, v = y; if (z < 0) { const m = Math.max(Math.abs(x), Math.abs(y), 1e-4), e = Math.pow(Math.pow(Math.abs(x), n) + Math.pow(Math.abs(y), n) + 1e-6, -1 / n); u = x * e; v = y * e; } uv.setXY(i, u * .5 + .5, v * .5 + .5); }
    if (o.warp) { const q = o.warp(x, y, z); x = q[0]; y = q[1]; z = q[2]; } p.setXYZ(i, x * a, y * b, z * c); } g.computeVertexNormals();
  // zszycie normalnych na szwie kuli
  const nr = g.attributes.normal, sx = seg + 1, rows = Math.round(seg * .7) + 1; for (let r = 0; r < rows; r++) { const i0 = r * sx, i1 = r * sx + seg; const v = V3(nr.getX(i0) + nr.getX(i1), nr.getY(i0) + nr.getY(i1), nr.getZ(i0) + nr.getZ(i1)).normalize(); nr.setXYZ(i0, v.x, v.y, v.z); nr.setXYZ(i1, v.x, v.y, v.z); } return g; }
const caps3 = (r, len, s = 14) => { const g = new T3.CapsuleGeometry(r, len, 6, s); g.translate(0, -len / 2, 0); return g; }; // zwisa w dół od (0,0,0)
const tube3 = (pts, r, seg = 24, rad = 8, closed = false) => new T3.TubeGeometry(new T3.CatmullRomCurve3(pts.map(p => V3(...p)), closed), seg, r, rad, closed);
// miękki punkt światła (sprite) – poświata lamp, okien, oczu
const softTex = cvTex(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.45)'); r.addColorStop(.6, 'rgba(255,255,255,.1)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
const puffTex = cvTex(128, 128, (g) => { for (let k = 0; k < 26; k++) { const x = 64 + (hash(k) - .5) * 56, y = 64 + (hash(k + 50) - .5) * 56, r = 14 + hash(k + 9) * 24, q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, 'rgba(255,255,255,.16)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); } });
function glow3(col, size, op = 1, o = {}) { const s = new T3.Sprite(new T3.SpriteMaterial({ map: o.tex || softTex, color: new T3.Color(col), blending: o.normal ? T3.NormalBlending : T3.AdditiveBlending, transparent: true, depthWrite: false, opacity: op, fog: o.fog ?? false })); s.scale.setScalar(size); return s; }
// plama światła na śniegu / podłodze
function pool3(col, w, d, op = 1) { const m = new T3.Mesh(new T3.PlaneGeometry(w, d), new T3.MeshBasicMaterial({ map: softTex, color: new T3.Color(col), blending: T3.AdditiveBlending, transparent: true, depthWrite: false, opacity: op, fog: false, polygonOffset: true, polygonOffsetFactor: -4 })); m.rotation.x = -Math.PI / 2; return m; }
// padający śnieg w objętości [w,h,d]
function snow3(n, w, h, d, size = .09, seed = 1) { const g = new T3.BufferGeometry(), p = new Float32Array(n * 3), r = rnd3(seed); const S0 = []; for (let i = 0; i < n; i++) S0.push([r(), r(), r(), .6 + r() * .8, r() * 6.28]); g.setAttribute('position', new T3.BufferAttribute(p, 3)); const m = new T3.Points(g, new T3.PointsMaterial({ map: softTex, size, transparent: true, depthWrite: false, opacity: .9, color: '#eef4ff', fog: false, alphaTest: .02 })); m.frustumCulled = false; m.userData.upd = (t, wind = .5, sp = 1.5) => { for (let i = 0; i < n; i++) { const q = S0[i]; p[i * 3] = (((q[0] + t * wind * q[3] / w) % 1 + 1) % 1 - .5) * w + Math.sin(t * 1.1 + q[4]) * .25; p[i * 3 + 1] = (1 - ((q[1] + t * sp * q[3] / h) % 1 + 1) % 1) * h; p[i * 3 + 2] = (q[2] - .5) * d; } g.attributes.position.needsUpdate = true; }; m.userData.upd(0); return m; }
// kamera
const cam3 = (fov = 40) => new T3.PerspectiveCamera(fov, W / H, .05, 600);
function look3(cam, px, py, pz, tx, ty, tz, roll = 0) { cam.position.set(px, py, pz); cam.up.set(Math.sin(roll), Math.cos(roll), 0); cam.lookAt(tx, ty, tz); }
const hand3 = (cam, t, a = 1) => { cam.rotation.x += (Math.sin(t * 1.7) * .0022 + Math.sin(t * 4.1) * .0008) * a; cam.rotation.y += (Math.cos(t * 1.3) * .0026 + Math.sin(t * 3.7) * .0009) * a; };
const shake3 = (cam, t, a) => { cam.position.x += (noise2(t * 22, 1) - .5) * a; cam.position.y += (noise2(t * 24, 7) - .5) * a; cam.rotation.z += (noise2(t * 20, 13) - .5) * a * .05; };
function sun3(col, k, pos, tgt, ext, size = 2048, o = {}) { const l = new T3.DirectionalLight(col, k); l.position.set(...pos); l.target.position.set(...tgt); l.castShadow = true; l.shadow.mapSize.set(size, size); const s = l.shadow.camera; s.left = -ext; s.right = ext; s.top = ext; s.bottom = -ext; s.near = 1; s.far = o.far || 160; l.shadow.bias = o.bias ?? -.0008; l.shadow.normalBias = o.nb ?? .06; l.shadow.radius = o.rad ?? 2.2; return l; }

// wielki księżyc (tarcza + poświata) i gwiazdy – dodawane do sceny, mgła ich nie zasłania
const moonTex = cvTex(256, 256, (g) => { g.beginPath(); g.arc(128, 128, 122, 0, 7); const q = g.createRadialGradient(108, 104, 20, 128, 128, 124); q.addColorStop(0, '#ffffff'); q.addColorStop(.8, '#f1f5ff'); q.addColorStop(1, '#d9e4fb'); g.fillStyle = q; g.fill(); g.save(); g.clip(); for (const [x, y, r, a] of [[84, 92, 26, .10], [150, 70, 17, .09], [160, 150, 34, .10], [92, 168, 20, .08], [128, 118, 12, .07], [196, 110, 14, .08], [60, 130, 11, .07]]) { const w = g.createRadialGradient(x, y, 1, x, y, r); w.addColorStop(0, `rgba(120,140,185,${a * 3})`); w.addColorStop(1, 'rgba(120,140,185,0)'); g.fillStyle = w; g.fillRect(x - r, y - r, 2 * r, 2 * r); } g.restore(); });
function ksiezyc3(size = 26, dist = 330) { const g = new T3.Group(), d = new T3.Sprite(new T3.SpriteMaterial({ map: moonTex, transparent: true, depthWrite: false, fog: false })), h = glow3('#a9c3ff', size * 5.2, .34), h2 = glow3('#cfdcff', size * 2.1, .5); d.scale.setScalar(size); d.renderOrder = -2; h.renderOrder = -3; h2.renderOrder = -3; g.add(h, h2, d); g.userData.set = (dir, k = 1) => { const v = V3(...dir).normalize().multiplyScalar(dist); g.position.copy(v); d.material.color.setScalar(1.25 * k); d.material.opacity = Math.min(1, k * 1.4); h.material.opacity = .34 * k; h2.material.opacity = .5 * k; g.visible = k > .01; }; return g; }
function gwiazdy3(n = 420, seed = 5) { const r = rnd3(seed), p = new Float32Array(n * 3), c = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const a = r() * 6.2832, e = Math.pow(r(), 1.3) * 1.35 + .03, k = 420, b = .25 + Math.pow(r(), 3) * 1.1; p.set([Math.cos(a) * Math.cos(e) * k, Math.sin(e) * k, Math.sin(a) * Math.cos(e) * k], i * 3); c.set([b * .92, b * .96, b * 1.08], i * 3); } const g = new T3.BufferGeometry(); g.setAttribute('position', new T3.BufferAttribute(p, 3)); g.setAttribute('color', new T3.BufferAttribute(c, 3)); const m = new T3.Points(g, new T3.PointsMaterial({ map: softTex, size: 7.5, sizeAttenuation: false, vertexColors: true, transparent: true, depthWrite: false, blending: T3.AdditiveBlending, fog: false })); m.frustumCulled = false; m.renderOrder = -4; return m; }
// snop światła (przez szparę w dachu, z lampy, z drzwi): stożek z gradientem
const beamTex = cvTex(64, 256, (g) => { const q = g.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, 'rgba(255,255,255,.95)'); q.addColorStop(.35, 'rgba(255,255,255,.38)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 64, 256); });
function snop3(r0, r1, len, col = '#bcd4ff', op = .3) { const g = new T3.CylinderGeometry(r0, r1, len, 28, 1, true); g.translate(0, -len / 2, 0); const m = new T3.Mesh(g, new T3.MeshBasicMaterial({ map: beamTex, color: new T3.Color(col), transparent: true, opacity: op, blending: T3.AdditiveBlending, side: T3.DoubleSide, depthWrite: false, fog: false })); m.castShadow = false; return m; }
// chmura śniegu / kurzu: k 0..1 (wybuch -> opadanie): miękkie obłoki + lecące grudki; obłoki znikają tuż przy kamerze
const mgielka = (m) => { m.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <fog_fragment>', '#include <fog_fragment>\n#ifdef USE_FOG\n gl_FragColor.a *= smoothstep(1.2, 6.0, vFogDepth);\n#endif'); }; m.customProgramCacheKey = () => 'mgielka'; return m; };
function pyl3(n = 26, o = {}) { const g = new T3.Group(), r = rnd3(o.seed || 9), S = []; for (let i = 0; i < n; i++) { const s = glow3(o.col || '#b9c9ea', 1, .5, { tex: puffTex, normal: true, fog: true }); mgielka(s.material); g.add(s); S.push([s, (r() - .5) * 2, r(), (r() - .5) * 2, .6 + r() * .9]); }
  const N = o.grudki ?? n * 10, V = [], pp = new Float32Array(N * 3), gg = new T3.BufferGeometry(); for (let i = 0; i < N; i++) { const a = r() * 6.2832, q = Math.sqrt(r()); V.push([Math.cos(a) * q, .35 + r() * 1.1, Math.sin(a) * q, .7 + r() * .6]); } gg.setAttribute('position', new T3.BufferAttribute(pp, 3)); const pt = new T3.Points(gg, new T3.PointsMaterial({ map: softTex, size: (o.size || 2) * .04, transparent: true, depthWrite: false, opacity: .95, color: o.col || '#e6eeff', fog: true, alphaTest: .02 })); pt.frustumCulled = false; g.add(pt);
  g.userData.set = (k, a = 1) => { const q = 1 - Math.pow(1 - clamp(k), 2.4), w0 = o.w || 3, h0 = o.h || 2, d0 = o.d || 3; S.forEach(([s, x, y, z, w]) => { s.position.set(x * w0 * (.25 + q), y * h0 * q * (1.25 - .35 * k), z * d0 * (.25 + q)); s.scale.setScalar((o.size || 2) * w * (.35 + q)); s.material.opacity = (o.op || .5) * .42 * a * smooth(0, .06, k) * (1 - smooth(.35, 1, k)); }); V.forEach((v, i) => { const u = clamp(k * 1.15) * v[3], y = h0 * (v[1] * 3.4 * u - 4.4 * u * u); pp[i * 3] = v[0] * w0 * (.12 + 1.5 * u); pp[i * 3 + 1] = Math.max(-.2, y); pp[i * 3 + 2] = v[2] * d0 * (.12 + 1.5 * u); }); gg.attributes.position.needsUpdate = true; pt.material.opacity = .95 * clamp(a * 1.2) * smooth(0, .03, k) * (1 - smooth(.6, .95, k)); g.visible = k > 0 && k < 1; }; g.userData.set(0); return g; }
