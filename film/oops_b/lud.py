"""Oops Town B: zabawkowe ludziki własnego projektu. Przód = -Y, góra = +Z. Cała postać ma ok. 3,3 jednostki (głowa 1,25)."""
import sys, os; TU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TU)
from baza import *; from baza import M, raz
os.makedirs(TU + '/tex', exist_ok=True); A_, B_, C_, N_ = .64, .60, .62, 3.2   # półosie głowy i „kanciastość”
# ---------- materiały ----------
@raz
def mat(kol, szor=.5, lak=0., met=0., ems=0., bump=0., sk=30., var=.06, sss=0., mech=0.):
    m = M('mt'); n = m.szum(sk, 4); k = m.mix(m.rampa(n, (.3, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))), tuple(x * (1 - var) for x in hexk(kol)[:3]) + (1,), tuple(min(1, x * (1 + var)) for x in hexk(kol)[:3]) + (1,)); d = dict(kol=k, szor=szor, met=met, lak=lak)
    if bump: d['norm'] = m.bump(n, bump, .012)
    if ems: d.update(em=hexk(kol), ems=ems)
    if sss: d.update(sss=sss, ssss=.05, sssr=(1., .45, .3))
    if mech: d.update(mech=mech, mechr=.5)
    m.pb(**d); return m.m
@raz
def tkan(kol, sp=34., sila=.5, drugi=None, pas=None, mech=.35):
    """splot widoczny z bliska; pas=(z0, z1) i drugi = kolorowy pas na wysokości"""
    m = M('tk'); c = m.w('TexCoord'); w = []
    for b in ('X', 'Z'): q = m.w('TexWave'); q.inputs['Scale'].default_value = sp; q.bands_direction = b; q.inputs['Distortion'].default_value = .35; m.t.links.new(c.outputs['Object'], q.inputs[0]); w.append(q.outputs[1])
    h = m.math('ADD', w[0], w[1]); f = m.szum(3.2, 4); k = m.mix(m.math('MULTIPLY', f.outputs[0], .20), hexk(kol), tuple(x * .55 for x in hexk(kol)[:3]) + (1,))
    if drugi: s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], s.inputs[0]); k = m.mix(m.math('MULTIPLY', m.math('GREATER_THAN', s.outputs[2], pas[0]), m.math('LESS_THAN', s.outputs[2], pas[1])), k, hexk(drugi))
    m.pb(kol=k, szor=.85, mech=mech, mechr=.5, norm=m.bump(h, sila * .55, .008, m.bump(f, .35, .05))); return m.m
@raz
def dzian(kol, sp=9.):
    """gruby ścieg swetra: kolumny „warkoczyków”"""
    m = M('dz'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], s.inputs[0]); u = m.math('MULTIPLY', s.outputs[0], sp * 6.283 * 4); zig = m.math('ABSOLUTE', m.math('SINE', m.math('MULTIPLY', u, .5))); v = m.math('MULTIPLY', m.math('ADD', s.outputs[1], m.math('MULTIPLY', zig, .018)), 6.283 * 22); h = m.math('MULTIPLY', m.math('ADD', m.math('SINE', v), 1.4), m.math('ABSOLUTE', m.math('SINE', u))); k = m.mix(m.math('MULTIPLY', h, .42), tuple(x * .66 for x in hexk(kol)[:3]) + (1,), tuple(min(1, x * 1.15) for x in hexk(kol)[:3]) + (1,)); m.pb(kol=k, szor=.95, mech=.5, mechr=.5, norm=m.bump(h, .8, .03)); return m.m
@raz
def skora(rodz='a'):
    m = M('sk'); a = m.w('VertexColor'); a.layer_name = 'kol'; m.pb(kol=a.outputs[0], szor=.42, sss=.22, ssss=.07, sssr=(1., .38, .22), lak=.12, lakr=.35, norm=m.bump(m.szum(26, 3), .05, .01)); return m.m
@raz
def wlosm(kol):
    """pukiel: smugi pasm wzdłuż, jaśniejszy grzbiet"""
    m = M('wl'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], s.inputs[0]); n = m.w('TexNoise'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (26, .55, 1); m.t.links.new(c.outputs['UV'], mp.inputs[0]); m.t.links.new(mp.outputs[0], n.inputs['Vector']); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 3
    k = hexk(kol)[:3]; q = m.mix(m.rampa(n, (.32, (0, 0, 0, 1)), (.68, (1, 1, 1, 1))), tuple(x * .52 for x in k) + (1,), tuple(min(1, x * 1.28 + .012) for x in k) + (1,)); m.pb(kol=q, szor=.40, lak=.25, lakr=.3, sss=.06, ssss=.05, norm=m.bump(n, .75, .03)); return m.m
def teczowka(kol, n):
    """tekstura tęczówki: promienie, ciemny brzeg, jasny dół"""
    from PIL import Image; f = f'{TU}/tex/ir_{n}.png'
    if os.path.exists(f): return f
    N = 512; y, x = np.mgrid[0:N, 0:N] / (N - 1) * 2 - 1; r = np.hypot(x, y); a = np.arctan2(y, x); rs = np.random.RandomState(3); pr = sum(rs.rand() * np.sin(a * k + rs.rand() * 6) for k in rs.randint(18, 90, 26)) / 8; c = np.array([int(kol[i:i + 2], 16) for i in (1, 3, 5)], float); v = .62 + .55 * np.clip(y * .9 + .15, -.5, 1) + .20 * pr * np.clip(r * 1.6 - .35, 0, 1); v = v * (1 - .78 * np.clip((r - .80) / .17, 0, 1)); im = c[None, None] * v[..., None]; im += np.array([255, 240, 150.]) * (np.exp(-((r - .50) / .10) ** 2) * (.20 + .12 * pr))[..., None]; Image.fromarray(im.clip(0, 255).astype('u1')).save(f); return f
# ---------- bryły ----------
def kostka(a, b, c, n=N_, k=22):
    """superelipsoida z siatki sześcianu: wierzchołki, ściany"""
    P, F = [], []; t = np.tan(np.linspace(-1, 1, k) * pi / 4)
    for ax in range(3):
        for s in (-1, 1):
            u, v = np.meshgrid(t, t, indexing='ij'); q = np.zeros((k, k, 3)); q[..., ax] = s; q[..., (ax + 1) % 3] = u; q[..., (ax + 2) % 3] = v * s; i0 = len(P) * k * k; P.append(q.reshape(-1, 3)); F += [tuple(i0 + i for i in f) for f in siec(k, k)]
    P = np.concatenate(P); P = P / (np.abs(P) ** n).sum(1, keepdims=True) ** (1 / n); return P * V(a, b, c), F
def bryla(n, a, b, c, m, g=None, loc=(0, 0, 0), rot=(0, 0, 0), e=3.2, k=14, def_=None):
    P, F = kostka(a, b, c, e, k); P = def_(P) if def_ else P; o = siatka(n, P, F, m, rodzic=g); o.location = loc; o.rotation_euler = rot; return o
def spoj(o, d=.002):
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=d); b.to_mesh(o.data); b.free(); return o
def sup(a, e): c, s = np.cos(a), np.sin(a); return np.sign(c) * np.abs(c) ** (2 / e), np.sign(s) * np.abs(s) ** (2 / e)
def loft(n, S, m, g=None, e=3.4, seg=56, a0=0., a1=2 * pi, prazki=0., ile=0, fal=0., denka=True, loc=(0, 0, 0), rot=(0, 0, 0), gest=1):
    """S = [(z, półszer, półgłęb, cx, cy)]; kąt 0 = +x, 1.5π = przód. a0..a1 pozwala zostawić rozcięcie"""
    S = np.array([tuple(s) + (0,) * (5 - len(s)) for s in S], float); S = krzywa(S, len(S) * 5 * gest) if gest and len(S) > 2 else S; zam = a1 - a0 > 2 * pi - 1e-6; w = np.linspace(a0, a1, seg, endpoint=not zam); x, y = sup(w, e); rs = np.random.RandomState(len(S)); q = 1 + prazki * np.cos(w * ile)[None] + fal * (np.sin(w * 3 + S[:, :1] * 9) * np.sin(S[:, :1] * 13 + w[None] * 2)); P = np.stack([S[:, 3:4] + S[:, 1:2] * x * q, S[:, 4:5] + S[:, 2:3] * y * q, np.repeat(S[:, :1], seg, 1)], -1); uv = np.stack([np.repeat(((w - a0) / (2 * pi))[None], len(S), 0), np.repeat(S[:, :1], seg, 1)], -1)
    F = siec(len(S), seg, zv=zam); F = [f[::-1] for f in F]
    if zam and denka: F += [tuple(range(seg))[::-1], tuple(range((len(S) - 1) * seg, len(S) * seg))]
    o = siatka(n, P.reshape(-1, 3), F, m, uv=uv.reshape(-1, 2), rodzic=g); o.location = loc; o.rotation_euler = rot; return o
def tekst(t, rozm, m, g=None, loc=(0, 0, 0), rot=(pi / 2, 0, 0), gr=.03, faz=.01, czc='Baloo2Flat'):
    d = bpy.data.curves.new('tx', 'FONT'); d.body = t; d.font = bpy.data.fonts.load(f'{TU}/fonty/{czc}.ttf', check_existing=True); d.size = rozm; d.align_x = 'CENTER'; d.align_y = 'CENTER'; d.extrude = gr; d.bevel_depth = faz; d.bevel_resolution = 3; d.materials.append(m); o = bpy.data.objects.new('tx', d); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = g; return o
# ---------- twarz ----------
def S(x, z, off=0.):
    """punkt na przodzie głowy + odsunięcie na zewnątrz"""
    x, z = np.asarray(x, float), np.asarray(z, float); r = np.clip(np.abs(x / A_) ** N_ + np.abs(z / C_) ** N_, 0, .97); y = -B_ * (1 - r) ** (1 / N_); nx = np.sign(x) * np.abs(x / A_) ** 3 / A_; nz = np.sign(z) * np.abs(z / C_) ** 3 / C_; ny = -np.abs(y / B_) ** 3 / B_; n = np.stack([nx, ny, nz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return np.stack([x, y, z], -1) + n * np.asarray(off)[..., None]
def krag(n, c, rx, rz, m, g, off=.004, wyp=.0, pod=None, przytnij=None, nr=10, na=48, e=2., uvk=False):
    """plaster na twarzy: elipsa o środku c; pod(x, z) = dodatkowa wysokość podłoża; przytnij = (cx, cz, rx, rz) ogranicza do elipsy"""
    r = np.linspace(0, 1, nr)[:, None]; a = np.arange(na) * 2 * pi / na; ca, sa = sup(a, e); x = c[0] + r * ca * rx; z = c[1] + r * sa * rz
    uv = np.stack([.5 + .5 * r * ca, .5 + .5 * r * sa], -1)
    if przytnij: px, pz, qx, qz = przytnij; d = np.hypot((x - px) / qx, (z - pz) / qz); k = np.where(d > .97, .97 / np.maximum(d, 1e-6), 1); x = px + (x - px) * k; z = pz + (z - pz) * k
    o = off + wyp * np.sqrt(np.clip(1 - r ** 2, 0, 1)) * np.ones_like(x); o = o + pod(x, z) if pod else o; return siatka(n, S(x, z, o).reshape(-1, 3), [f[::-1] for f in siec(nr, na, zv=True)], m, uv=uv.reshape(-1, 2), rodzic=g)
SKORY = dict(a='#f6c29a', b='#a8683f', c='#e0a070', d='#6f4128', e='#ffd6b4')
class Ludzik:
    def __init__(s, loc=(0, 0, 0), rot=0., skin='a', oko='#3f9a3a', brw='#7a2c10', sz=1., szer=1.):
        s.g = pusty('lud', None, loc); s.g.rotation_euler = (0, 0, rot); s.g.scale = (sz,) * 3; s.sk = SKORY[skin]; s.oko, s.brw = oko, brw; s.gl = pusty('gl', s.g, (0, 0, 2.66)); s.szer = szer; s.hd()
    def skm(s, o, kol=None):
        k = hexk(kol or s.sk)[:3]; a = o.data.color_attributes.new('kol', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.tile((*k, 1.), (len(o.data.vertices), 1)).ravel()); o.data.materials.clear(); o.data.materials.append(skora()); return o
    def hd(s):
        P, F = kostka(A_, B_, C_, N_, 40); k = np.array(hexk(s.sk)[:3]); K = np.tile(k, (len(P), 1)); fr = np.clip(-P[:, 1] / B_, 0, 1)
        for q in (-1, 1): d = np.exp(-(((P[:, 0] - q * .44) / .17) ** 2 + ((P[:, 2] + .27) / .13) ** 2)) * fr; K = K * (1 - .55 * d[:, None]) + K * np.array([1.08, .50, .46]) * .55 * d[:, None]
        o = siatka('glowa', P, F, skora(), kol=K, rodzic=s.gl); spoj(o); s.skm(bryla('szyja', .24, .22, .22, None, s.g, (0, .03, 2.02), e=2.4, k=9))
        for q in (-1, 1): s.skm(bryla('ucho', .085, .13, .17, None, s.gl, (q * .715, .02, -.10), (0, q * .12, q * .25), 2.3, 10)); s.skm(bryla('uchw', .03, .07, .10, None, s.gl, (q * .785, -.01, -.10), (0, q * .12, q * .25), 2.2, 7), '#%02x%02x%02x' % tuple(int(int(s.sk[i:i + 2], 16) * f) for i, f in zip((1, 3, 5), (.86, .62, .55))))
        s.skm(bryla('nos', .085, .075, .070, None, s.gl, (0, -B_ - .015, -.155), e=2.1, k=10))
    def twarz(s, patrz=(0, 0), open=(1., 1.), zren=1., brwi=(.0, .0), usta='smiech', mx=0., exz=(.205, .265), oz=.0, piegi=False, rzesy=.016, brg=.045, mz=-.375, um=1.):
        """patrz -1..1; open = powieki; brwi = (uniesienie, skos: + smutne, - złe)"""
        g = s.gl; bi = mat('#fdfcf7', .16, lak=1., var=.01, sss=.05); cz = mat('#120c0b', .12, lak=1.); ex, ez = exz; ir = m_obraz(teczowka(s.oko, s.oko[1:]), .2, lak=1., ems=.14); tw = mat('#3a1c12', .5)
        for i, q in enumerate((-1, 1)):
            c = (q * .285, oz); pod = lambda x, z: .045 * np.sqrt(np.clip(1 - ((x - c[0]) / ex) ** 2 - ((z - c[1]) / ez) ** 2, 0, 1)); E = (c[0], c[1], ex, ez); krag('bial', c, ex, ez, bi, g, .003, .045, nr=14); p = (c[0] + patrz[0] * .075 - q * .018, c[1] + patrz[1] * .09); r = .162 * min(1, ex / .19)
            krag('tecz', p, r, r * 1.10, ir, g, .007, pod=pod, przytnij=E); krag('zren', p, .48 * r * zren, .54 * r * zren, cz, g, .011, pod=pod, przytnij=E); sw = m_swieci('#ffffff', 2.6); krag('bl', (p[0] - .055, p[1] + .068), .040, .046, sw, g, .016, pod=pod, przytnij=E, nr=5, na=24); krag('bl', (p[0] + .058, p[1] - .066), .019, .022, sw, g, .016, pod=pod, przytnij=E, nr=4, na=18)
            o = open[i]; t = np.linspace(-1, 1, 34); gor = np.sqrt(1 - t ** 2 * .996); lin = ez * (gor * (2 * o - 1) * (1 if o < .999 else 1)) if o < .98 else ez * gor; x = c[0] + t * ex * 1.02
            if o < .98:
                v = np.linspace(0, 1, 12)[:, None]; Z = c[1] + (ez * 1.05 * gor) * (1 - v) + lin * v; X = np.repeat(x[None], 12, 0); pw = siatka('pow', S(X, Z, .016 + pod(X, Z) * 1.08).reshape(-1, 3), siec(12, 34), None, rodzic=g); s.skm(pw, '#%02x%02x%02x' % tuple(int(int(s.sk[j:j + 2], 16) * f) for j, f in zip((1, 3, 5), (.95, .84, .80))))
            zz = c[1] + lin; rura('rzes', S(x, zz, .020 + pod(x, zz)), rzesy * (.35 + .65 * np.sqrt(1 - t ** 2 * .98)), tw, 10, rodzic=g)
            if o < .15: continue
        for i, q in enumerate((-1, 1)):
            t = np.linspace(-1, 1, 26); bx = q * (.30 + .0) + t * .185; bz = .345 + oz + brwi[0] * .10 + .045 * (1 - t ** 2) - brwi[1] * q * t * .085 * -1 * -1; rura('brew', S(bx, np.minimum(bz, .55), .030), brg * np.sin(np.linspace(.35, pi - .25, 26) if q > 0 else np.linspace(.25, pi - .35, 26)) ** .8, wlosm(s.brw), 14, sy=.62, rodzic=g, gora=(0, -1, 0))
        s.usta(usta, mx, mz, um)
        if piegi: pm = mat('#c9743f', .6); [krag('pieg', (q * (.36 + dx), -.235 + dz), .017, .015, pm, g, .002, nr=3, na=12) for q in (-1, 1) for dx, dz in ((0, 0), (.075, .022), (.045, -.050))]
    def usta(s, r, mx=0., mz=-.375, um=1.):
        g = s.gl; w, cu, ht, hb = dict(smiech=(.27, .085, -.045, .205), szok=(.15, 0., .12, .15), oo=(.115, 0, .085, .095), wow=(.215, .05, .03, .215), usmiech=(.20, .075, 0, 0), dmucha=(.060, 0, .045, .050), smutek=(.13, -.05, 0, 0), ups=(.24, .01, .035, .055))[r]; w, hb, ht = w * um, hb * um, ht * um; n = 40; t = np.linspace(-1, 1, n); q = np.sqrt(np.clip(1 - t ** 2, 0, 1)); q2 = (1 - np.abs(t) ** 2.6).clip(0, 1) ** .7; T = mz + cu * t ** 2 + ht * q; B = mz + cu * t ** 2 - hb * q2; X = mx + t * w; lip = '#%02x%02x%02x' % tuple(int(int(s.sk[j:j + 2], 16) * f) for j, f in zip((1, 3, 5), (.72, .55, .50)))
        if hb == 0: rura('uszy', S(X, T, .006), .020 * np.sin(np.linspace(.3, pi - .3, n)), mat('#7a3524', .5), 10, rodzic=g); return
        m = M('jama'); c = m.w('TexCoord'); z = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], z.inputs[0]); m.pb(kol=m.rampa(z.outputs[1], (.0, '#2a0508'), (.5, '#5c0d16'), (1., '#8a1a24')), szor=.5)
        def pas(nz, v0, v1, off, wyp, mt, zk=1.0, zero=None):
            v = np.linspace(0, 1, 12)[:, None]; L = np.abs(t) <= zk; tt = t[L]; a, b = T[L], B[L]; u = v0 + (v1 - v0) * v; u = u * np.ones_like(tt); u = zero(tt, v) if zero else u; Z = a + (b - a) * u; XX = np.repeat(X[L][None], 12, 0); o = off + wyp * np.sqrt(np.clip(1 - (2 * v - 1) ** 2, 0, 1)) * np.sqrt(np.clip(1 - (tt / zk) ** 2 * .9, 0, 1)); return siatka(nz, S(XX, Z, o).reshape(-1, 3), siec(12, L.sum()), mt, uv=np.stack([np.repeat((tt[None] + 1) / 2, 12, 0), np.repeat(v, L.sum(), 1)], -1).reshape(-1, 2), rodzic=g)
        pas('jama', 0, 1, .004, 0, m.m)
        if r in ('smiech', 'wow', 'szok', 'ups'): pas('zeby', .0, .30 if r != 'ups' else .97, .009, .016, mat('#fffdf4', .15, lak=1., var=.01, sss=.05), .93)
        if r in ('smiech', 'wow', 'szok'): pas('jez', 0, 0, .007, .024, mat('#ef6a74', .35, lak=.4, sss=.15), .70, lambda tt, v: .93 - (1 - v) * (.40 * np.sqrt((1 - (tt / .72) ** 2).clip(0, 1))))
        O = np.concatenate([np.stack([X, T], 1), np.stack([X, B], 1)[::-1][1:-1]]); O = np.concatenate([O, O[:2]]); rura('warga', S(O[:, 0], O[:, 1], .006), .0115, mat(lip, .4, sss=.1), 10, rodzic=g, zam=False)
    # ---------- włosy ----------
    def loki(s, kol='#d9531c', ile=150, R=.085, gr=.056, linia=.47, bok=.02, tyl=-.30, ziarno=2, dl=1., omin=None):
        """bujne loki: spirale odstające od głowy"""
        rs = np.random.RandomState(ziarno); m = wlosm(kol); bryla('czep', A_ * 1.02, B_ * 1.02, C_ * 1.02, m, s.gl, (0, .015, .02), e=N_, k=20, def_=lambda P: np.stack([P[:, 0], P[:, 1], np.maximum(P[:, 2], np.where(P[:, 1] < -.38, linia + .03, np.where(P[:, 1] < .05, .08, tyl)))], 1)); k = np.arange(ile * 3) + .5; f = np.arccos(1 - 2 * k / (ile * 3)); a = pi * (1 + 5 ** .5) * k; D = np.stack([np.cos(a) * np.sin(f), np.sin(a) * np.sin(f), np.cos(f)], 1); P = D / (np.abs(D) ** N_).sum(1, keepdims=True) ** (1 / N_) * V(A_, B_, C_); gran = np.interp(P[:, 1], [-.60, -.42, -.15, .1, .6], [linia, linia - .02, .20, bok, tyl]); L = P[:, 2] > gran; W_ = []; FF = []; UV = []; ni = 30; nj = 10; i0 = 0
        for p in P[L]:
            n = nrm(p * V(1, 1, 1.25)); e1 = nrm(np.cross(n, V(0, 0, 1) + rs.randn(3) * .25)); e2 = np.cross(n, e1); ph = rs.rand() * 6.28; zn = rs.choice((-1, 1)); t = np.linspace(0, 1, ni); obr = rs.uniform(1.15, 1.7) * 2 * pi; r = R * rs.uniform(.85, 1.3) * (1 - .45 * t); wys = (.01 + (.10 + .10 * rs.rand()) * dl * t ** .8) + (.06 * max(0, n[2])); q = p + n * wys[:, None] + (r * np.cos(ph + zn * obr * t))[:, None] * e1 + (r * np.sin(ph + zn * obr * t))[:, None] * e2 + V(0, 0, -.04) * (t ** 2)[:, None] * (1 - abs(n[2])); g_ = gr * rs.uniform(.85, 1.2) * np.interp(t, [0, .15, .75, .93, 1], [.75, 1, .92, .6, .12]); v = rura_v(q, g_, nj); W_.append(v); FF += [tuple(i0 + i for i in x) for x in siec(ni, nj, zv=True)] + [tuple(i0 + (ni - 1) * nj + i for i in range(nj))[::-1]]; i0 += len(v); UV.append(np.stack([np.tile(np.arange(nj) / nj, ni) + rs.rand(), np.repeat(t, nj) * 1.4 + rs.rand() * 9], 1))
        return siatka('loki', np.concatenate(W_), FF, m, uv=np.concatenate(UV), rodzic=s.gl, sub=1)
    # ---------- ręce ----------
    def reka(s, q, cel, dlon='otwarta', kier=None, norm=(0, -1, 0), rekaw=None, mankiet=None, lok=(0, .6, -1), gr=.165, ramie=None):
        """q = -1 prawa (lewa strona kadru), +1 lewa; cel = środek dłoni w układzie postaci; kier = kierunek palców, norm = strona wewnętrzna"""
        H = V(q * .60 * s.szer, .02, 1.79) if ramie is None else V(*ramie); K = V(*cel); d = nrm(V(*kier)) if kier is not None else nrm(K - H); W_ = K - d * .20; L1 = L2 = .50; v = W_ - H; r = np.linalg.norm(v); W_ = H + v * min(1, .985 * (L1 + L2) / r); r = min(r, .985 * (L1 + L2)); u = nrm(W_ - H); h = math.sqrt(max(0, L1 ** 2 - (r / 2) ** 2)); b = V(*lok) * V(q, 1, 1); b = nrm(b - (b @ u) * u); E_ = H + u * r / 2 + b * h; P = krzywa([H - nrm(E_ - H) * .10, H, (H + E_) / 2, E_, (E_ + W_) / 2, W_], 34); t = np.linspace(0, 1, 34); G = gr * np.interp(t, [0, .1, .5, .9, 1], [.70, 1.12, 1.0, .97, .90]) * (1 + .035 * np.sin(t * 46) * np.exp(-((t - .5) / .2) ** 2) + .03 * np.sin(t * 70) * np.exp(-((t - .9) / .09) ** 2)); rura('rek', P, G, rekaw, 28, rodzic=s.g, sub=1); bryla('ramk', gr * 1.10, gr * 1.05, gr * 1.06, rekaw, s.g, tuple(H), e=2.5, k=12)
        D_ = nrm(W_ - E_)
        if mankiet:
            c = np.stack([W_ + D_ * x for x in np.linspace(-.05, .075, 10)]); n = 48; T_, N1, B1 = ramki(c); a = np.arange(n) * 2 * pi / n; rr = gr * 1.02 * np.interp(np.linspace(0, 1, 10), [0, .12, .5, .88, 1], [.86, 1, 1.03, 1, .84])[:, None] * (1 + .035 * np.cos(a * 16)); siatka('mank', (c[:, None] + N1[:, None] * (rr * np.cos(a))[..., None] + B1[:, None] * (rr * np.sin(a))[..., None]).reshape(-1, 3), siec(10, n, zv=True) + [tuple(range(n)), tuple(range(9 * n, 10 * n))[::-1]], mankiet, rodzic=s.g)
        s.dlon(q, W_ + D_ * .03, d, V(*norm), dlon)
    def dlon(s, q, p, d, n, poza):
        d = nrm(d); n = nrm(n - (n @ d) * d); b = np.cross(d, n) * -q * -1; g = pusty('dlon', s.g); R_ = Matrix(np.stack([b, -n, d], 1).tolist()).to_4x4(); R_.translation = Vector(p); g.matrix_local = R_   # x = ku małemu palcowi*q, -y = wnętrze, z = palce
        z = np.linspace(0, 1, 14); s.skm(loft('nadg', [(-.06, .085, .080), (.06, .095, .082), (.12, .13, .083)], None, g, 2.4, 24)); s.skm(bryla('sr', .150, .085, .145, None, g, (0, 0, .17), e=2.7, k=12)); zg = dict(otwarta=(.12, .05, .12), piesc=(1.9, 1.9, 1.9), wskaz=(.05, 1.9, 1.9), luz=(.7, .7, .75), kciuk=(1.9, 1.9, 1.9))[poza]; roz = .20 if poza == 'otwarta' else .05
        for i, c in enumerate(zg):
            x = (i - 1) * .098; t = np.linspace(0, 1, 16); k = np.cumsum(np.r_[0, np.full(15, c / 15)]); L = .215 * (1.08 if i == 1 else .98); ds = L / 15; X = x + (i - 1) * roz * L * t; Y = -np.cumsum(np.sin(k)) * ds; Z = .235 + np.cumsum(np.cos(k)) * ds - (.03 if c > 1 else 0); s.skm(rura('pal', np.stack([X, Y, Z], 1), .058 * np.sqrt(np.clip(1 - (np.clip(t - .78, 0, 1) / .225) ** 2, .02, 1)), None, 16, rodzic=g))
        ko = dict(otwarta=((.10, -.02, .08), (.20, -.05, .18), (.255, -.06, .29)), kciuk=((.08, -.03, .13), (.16, -.03, .14), (.30, -.01, .15)))[poza if poza in ('otwarta', 'kciuk') else 'otwarta'] if poza in ('otwarta', 'kciuk') else ((.10, -.03, .10), (.15, -.10, .20), (.06, -.15, .25)); K = krzywa(np.array(ko) * V(-1, 1, 1), 16); t = np.linspace(0, 1, 16); s.skm(rura('kc', K, .062 * np.sqrt(np.clip(1 - (np.clip(t - .78, 0, 1) / .225) ** 2, .02, 1)), None, 16, rodzic=g))
    # ---------- nogi i buty ----------
    def nogi(s, kol='#22315f', but='#f5c21c', lata=True, spod=True):
        m = tkan(kol, 30, .6); sw = mat('#f0a53a', .7); loft('biod', [(.80, .30, .24), (.86, .50, .29), (1.02, .55, .31), (1.15, .545, .31)], m, s.g, 3.4)
        for q in (-1, 1):
            X = q * .275; loft('nog', [(.16, .215, .22, X), (.20, .245, .25, X), (.5, .235, .25, X), (.9, .25, .27, X)], m, s.g, 3.2, fal=.012); loft('wyw', [(.12, .225, .235, X), (.14, .262, .27, X), (.28, .262, .27, X), (.30, .235, .245, X)], tkan('#5b78b8', 30, .6), s.g, 3.2)
            bm = mat(but, .4, lak=.3); bi = mat('#fbf7ea', .5); bryla('but', .235, .36, .17, bm, s.g, (X, -.09, .15), e=2.8, def_=lambda P: P * np.stack([np.ones(len(P)), np.ones(len(P)), np.where(P[:, 1] < -.05, .80, 1.) * np.where(P[:, 2] > 0, 1, 1)], 1)); bryla('pod', .25, .385, .050, bi, s.g, (X, -.095, .035), e=3.6); bryla('nos', .175, .12, .085, bi, s.g, (X, -.385, .115), e=2.4)
            [rura('szn', krzywa([(X - .11, -.20 - i * .075, .26 - i * .035), (X, -.215 - i * .075, .312 - i * .038), (X + .11, -.20 - i * .075, .26 - i * .035)], 12), .019, bi, 8, rodzic=s.g) for i in range(3)]
        if lata: bryla('lat', .12, .016, .13, tkan('#e8873a', 30, .6), s.g, (.275, -.262, .58), (0, .12, 0), 5, 8); [bryla('sc', .017, .008, .006, bi, s.g, (.275 + .135 * dx + .0, -.277, .58 + .145 * dz), (0, .5, 0), 3, 5) for dx, dz in [(c, r) for c in (-1, 1) for r in (-.8, -.3, .3, .8)] + [(c, r) for r in (-1, 1) for c in (-.7, 0, .7)]]
def sciegi(g, P, m, krok=.055, gr=.0085):
    """przeszycie: krótkie nitki wzdłuż krzywej"""
    P = np.asarray(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = int(L[-1] / krok)
    for i in range(n): a, b = [np.array([np.interp((i + f) * krok, L, P[:, j]) for j in range(3)]) for f in (.18, .72)]; rura('sc', np.array([a, (a + b) / 2, b]), gr, m, 6, rodzic=g)
# ---------- obsada ----------
def milo(loc=(0, 0, 0), rot=0., **tw):
    s = Ludzik(loc, rot, 'a', '#35a437', '#a8380f'); g = s.g; f = tkan('#6a22c8', 30, .45); zo = tkan('#ffc81e', 34, .5); bl = tkan('#fbf6e8', 30, .45); ni = mat('#ffd44a', .6)
    s.nogi(); loft('kosz', [(1.06, .48, .27), (1.10, .53, .29), (1.5, .525, .30), (1.80, .50, .28), (1.93, .30, .22), (1.97, .24, .20)], tkan('#fbf6e8', 30, .4, '#ffc81e', (1.30, 1.50)), g, 3.2)
    # kurtka rozpięta: od jednej krawędzi dookoła pleców do drugiej
    ro = .36; a0, a1 = 1.5 * pi + ro, 3.5 * pi - ro; Z = [(1.10, .60, .375), (1.16, .615, .385), (1.5, .60, .375), (1.76, .575, .345), (1.90, .44, .29), (1.985, .31, .26)]; o = loft('kurt', Z, f, g, 3.2, 90, a0, a1, fal=.010); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .045; q.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .015; b.segments = 3; b.limit_method = 'ANGLE'
    o = loft('sciag', [(.975, .575, .355), (.99, .60, .375), (1.12, .61, .385), (1.14, .59, .365)], tkan('#4a1496', 30, .3), g, 3.2, 200, a0, a1, prazki=.014, ile=66); o.modifiers.new('s', 'SOLIDIFY').thickness = .06; paski = [(1.035, 1.050), (1.075, 1.090)]
    for z in (1.03, 1.08): w = np.linspace(a0 + .02, a1 - .02, 90); x, y = sup(w, 3.2); rura('pask', np.stack([x * .612, y * .387, np.full(90, z)], 1), .0135, zo, 8, rodzic=g)
    o = loft('koln', [(1.95, .32, .275, 0, .01), (2.02, .335, .29, 0, .01), (2.09, .33, .29, 0, .015)], tkan('#4a1496', 30, .3), g, 2.6, 150, a0 + .05, a1 - .05, prazki=.02, ile=50); o.modifiers.new('s', 'SOLIDIFY').thickness = .07; w = np.linspace(a0 + .07, a1 - .07, 60); x, y = sup(w, 2.6); rura('kpas', np.stack([x * .342, y * .300 + .01, np.full(60, 2.045)], 1), .014, zo, 8, rodzic=g)
    kr = lambda w, d=.0: np.array([(sup(np.array([w]), 3.2)[0][0] * (np.interp(z, [c[0] for c in Z], [c[1] for c in Z]) + .026 + d), sup(np.array([w]), 3.2)[1][0] * (np.interp(z, [c[0] for c in Z], [c[2] for c in Z]) + .026 + d), z) for z in np.linspace(1.14, 1.88, 30)])
    for w in (a0, a1): rura('lis', kr(w), .020, zo, 10, rodzic=g)
    for w in (a0 + .13, a1 - .13): sciegi(g, kr(w), ni)
    for i, z in enumerate((1.25, 1.45, 1.65)): toczone('nap', [(.034, 0), (.036, .010), (.026, .022), (.012, .016), (0, .018)], mat('#ffe27a', .25, met=.8), 24, tuple(kr(a0 + .065)[np.argmin(abs(kr(a0)[:, 2] - z))] + V(0, -.012, 0)), g, (pi / 2, 0, 0))
    for q in (-1, 1): bryla('kiesz', .125, .018, .03, tkan('#4a1496', 30, .3), g, (q * .415, -.388, 1.27), (0, q * .5, q * .06), 4, 8)
    y_ = -.398; bryla('ml', .125, .014, .135, bl, g, (.40, y_ + .006, 1.63), (-.10, 0, .10), 6, 8); tekst('M', .30, zo, g, (.40, y_ - .018, 1.625), (pi / 2 - .10, 0, .10), .010, .003)
    s.loki('#e8661c', linia=.50, R=.092, gr=.050, ile=185, dl=1.45); s.twarz(piegi=True, **tw); s.bl, s.ma = bl, tkan('#5a1bb0', 30, .3); return s
def dziadek(loc=(0, 0, 0), rot=0., dmucha=False, **tw):
    s = Ludzik(loc, rot, 'e', '#4a7fc0', '#f4f1ea'); g = s.g; sw = dzian('#4fae5c'); s.nogi('#6b4a30', '#7a4526', False); loft('swet', [(1.02, .50, .33), (1.06, .59, .37), (1.4, .615, .40), (1.78, .57, .35), (1.92, .40, .28), (1.99, .28, .24)], sw, g, 3.0, fal=.008); loft('sciag', [(.98, .56, .345), (1.0, .585, .365), (1.10, .595, .375), (1.12, .57, .355)], tkan('#1f6e32', 30, .4), g, 3.0, 160, prazki=.018, ile=50); loft('kol', [(1.95, .29, .25), (2.03, .31, .27), (2.07, .28, .25)], mat('#fdfaf0', .7), g, 2.6)
    for q in (-1, 1): z = np.linspace(1.10, 1.90, 24); rura('szel', np.stack([q * np.interp(z, [1.1, 1.9], [.34, .25]), -np.interp(z, [1.1, 1.4, 1.78, 1.9], [.372, .400, .358, .285]) - .012, z], 1), .062, tkan('#8a3a1e', 30, .5), 14, sy=.28, rodzic=g, gora=(0, -1, 0)); bryla('kl', .055, .018, .045, mat('#f0c650', .25, met=.9), g, (q * .335, -.408, 1.19), e=4, k=7); bryla('mu', .125, .060, .088, mat('#d8232b', .5, lak=.2), g, (q * .125, -.315, 2.00), (0, q * .22, 0), 2.6, 10, lambda P, q=q: P * np.stack([np.ones(len(P)), np.ones(len(P)), .55 + .45 * (q * P[:, 0] / .125 * .5 + .5) * 1.25], 1))
    bryla('muw', .045, .055, .052, mat('#a8141d', .5, lak=.2), g, (0, -.335, 2.00), e=2.6, k=8)
    s.twarz(brg=.060, mz=-.475, exz=(.178, .215), oz=.085, **tw); k = mat('#7a4a22', .30, lak=.6); gl = s.gl
    for q in (-1, 1): a = np.linspace(0, 2 * pi, 49); rura('okul', S(q * .285 + .235 * np.cos(a), .085 + .245 * np.sin(a), .085), .027, k, 12, rodzic=gl, gora=(0, -1, 0)); rura('zausz', [(q * .535, -B_ - .01, .10), (q * .72, -.45, .09), (q * .735, -.1, .03)], .020, k, 8, rodzic=gl)
    rura('mostek', krzywa([(-.06, -B_ - .085, .10), (0, -B_ - .10, .135), (.06, -B_ - .085, .10)], 10), .022, k, 10, rodzic=gl); w = wlosm('#fbf8f0')
    for q in (-1, 1):   # wąsy: kilka grubych pasm z podkręconym końcem
        for i, (x1, z0, z1, ko, gr_) in enumerate(((.44, -.215, -.235, .075, .062), (.40, -.245, -.285, .060, .066), (.33, -.262, -.325, .030, .060), (.22, -.262, -.345, .0, .050))): P = krzywa(np.array([(q * .005, z0), (q * x1 * .38, z0 - .010), (q * x1 * .78, z1), (q * x1, z1 + ko * .5), (q * (x1 + ko * .25), z1 + ko * 1.5)]), 30); t = np.linspace(0, 1, 30); rura('was', S(P[:, 0], P[:, 1], .060 - i * .004), gr_ * np.interp(t, [0, .12, .45, .8, 1], [.75, 1, 1, .62, .12]), w, 16, rodzic=gl)
        for i in range(7): z = .22 - i * .065; rs = np.random.RandomState(i + 5); a = np.linspace(0, 1.3 * 2 * pi, 22); r = .065 * (1 - .4 * np.linspace(0, 1, 22)); [rura('bok', np.stack([np.full(22, q * (.735 + .02 * j)), yy + r * np.cos(a + i), z + r * np.sin(a + i)], 1) + np.linspace(0, .06, 22)[:, None] * V(q, 0, 0), .040 * np.interp(np.linspace(0, 1, 22), [0, .2, .85, 1], [.7, 1, .8, .15]), w, 10, rodzic=gl) for j, yy in enumerate((.20, .36, .50))]
    if dmucha: [s.skm(bryla('pol', .17, .14, .15, None, gl, (q * .36, -B_ + .03, -.37), e=2.1, k=14), '#f08f74') for q in (-1, 1)]
    # kaszkiet
    c = tkan('#8a5a30', 26, .6); cd = tkan('#6e4422', 26, .6); loft('otok', [(.36, .735, .635, 0, .03), (.38, .765, .665, 0, .03), (.50, .775, .675, 0, .03), (.54, .76, .66, 0, .03)], cd, gl, 3.4, rot=(-.06, 0, 0)); bryla('czap', .86, .80, .24, c, gl, (0, .03, .62), (-.02, .03, 0), 2.6, 22, lambda P: P + np.stack([0 * P[:, 0], 0 * P[:, 0], .030 * np.cos(np.arctan2(P[:, 1], P[:, 0]) * 8) * np.hypot(P[:, 0], P[:, 1]) * (P[:, 2] > 0)], 1)); bryla('guz', .07, .07, .045, cd, gl, (0, .03, .855), e=2.2, k=8); u, v = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 1, 10), indexing='ij'); dz = siatka('dasz', np.stack([u * .66 * (1 - .10 * v ** 2), -.50 - np.sqrt(np.clip(1 - u ** 2 * .96, 0, 1)) * (.14 + .36 * v), .43 - .10 * v ** 1.5 - .06 * u ** 2], -1).reshape(-1, 3), siec(30, 10), cd, rodzic=gl); q = dz.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05; q = dz.modifiers.new('b', 'BEVEL'); q.width = .02; q.segments = 3; s.bl, s.ma = sw, tkan('#1f6e32', 30, .4); return s
