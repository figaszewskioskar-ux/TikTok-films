"""Obsada „Monitoring 24/7”: Halina, Zdzisiek, Mariusz, Mama, Panna – na nowym rdzeniu."""
from czlowiek import *
import obsada as O_
def K(*L): r = {}; [r.update(x) for x in L]; return r
def ramie_t(C, p, z):
    """położenie wzdłuż ręki: 0 = bark, 1 = łokieć, 2 = nadgarstek"""
    a, b, c = C.jo[f'upperarm01.{z}'], C.jo[f'lowerarm01.{z}'], C.jo[f'wrist.{z}']; f = lambda q, u, w: ((q - u) @ (w - u)) / ((w - u) @ (w - u)); t1, t2 = f(p, a, b), f(p, b, c); return np.where(t2 > 0, 1 + t2, np.minimum(t1, 1))
def rece_f(p, C, do, bark=.35):
    """> 0 poza rękami i na rękach powyżej „do”"""
    o = np.full(len(p), 1.)
    for z in 'LR': w = C_sum(C, C.W, [b for b in C.B if b.endswith('.' + z) and ('arm' in b or 'wrist' in b or 'finger' in b or 'metac' in b)]) if len(p) == len(C.W) else None; o = np.minimum(o, np.where(w > .5, (do - ramie_t(C, p, z)) * .27, 1.))
    return o
def nogi_f(p, C): return .5 - C_sum(C, C.W, [b for b in C.B if any(x in b for x in ('arm', 'wrist', 'finger', 'metac'))])
def pas_f(p, C, z0): return np.where(nogi_f(p, C) > 0, p[:, 2] - z0, 1.)
def dekolt(p, V_=.10, sz=.05, kark=-.028, bok=-.022):
    """linia szyi: z tyłu przy karku, z przodu wycięcie w szpic; wynik w metrach pod linią"""
    x, y, z = p.T; r = np.hypot(x, (y - .0)); przod = np.clip(-(y + .02) / .05, 0, 1); lin = np.where(np.abs(x) < sz, bok - (V_) * (1 - np.abs(x) / sz) * przod, bok) * przod + (1 - przod) * kark; poza = np.clip((r - .082) * 1.3, 0, 1) * np.clip((np.abs(x) - .055) / .03, 0, 1); return np.minimum(lin - z + poza, .004 - z)
class Halina(Czlowiek):
    NZ, GL, KD, OKS = 'halina', 1.35, {}, 1.   # karykatura.py nadpisuje
    def __init__(s, rodzic=None):
        k = K({'caucasian-female-old': 1.15, 'universal-female-old-averagemuscle-averageweight': .1, 'universal-female-old-averagemuscle-maxweight': .9, 'neck/neck-double-incr': .6, 'nose/nose-volume-incr': 1., 'nose/nose-point-width-incr': 1., 'nose/nose-hump-incr': .5, 'nose/nose-scale-horiz-incr': .4, 'head/head-fat-incr': .3, 'mouth/mouth-scale-horiz-incr': .6, 'mouth/mouth-lowerlip-volume-incr': .1, 'chin/chin-prominent-incr': .6, 'mouth/mouth-laugh-lines-in': .8}, oba('eyes/eye-scale-incr', 2.4), oba('cheek/cheek-volume-incr', 1.), oba('cheek/cheek-trans-down', .5), oba('eyes/eye-bag-incr', 1.), oba('ears/ear-lobe-incr', .6), s.KD)
        super().__init__(s.NZ, k, dict(skora='#d9ab90', wiek=1.25, rum=.42, nosr=.5, warga='#a13a42', wargas=.62, powieka='#7492a3', paznokiec='#a8182c', plamy=70, ziarno=2), rodzic, glowa=s.GL, teczowka='#5d8a58')
        s.brwi('#6e5346', 230, .0075, .90, gr=.045, luk=.20, r=.00020); s.rzesy()
        fd = lambda p, C: np.minimum(np.minimum(dekolt(p, .075, .055), rece_f(p, C, .78)), pas_f(p, C, -.44)); s.uvk = 1.; w = m_ubr(plik=TX + '/podomka.png', fald=.7, box=True); u = s.ub_podomka = s.ubranie('podomka', fd, lambda v, C: np.full(len(v), .007), w, 14, faldy=.003, sk_uv=2.6, wisi=1.)
        r = m_ubr('#d9486f', fald=.3); P = s.petla(u, lambda c: c[:, 2] > -.13); s.lin = P; i = np.argmin(P[:, 2]); P = np.roll(P, -i, 0); P = P[2:-1]; s.kolnierz('koln', u, P, lambda t: .030 + .012 * math.sin(pi * t) + .012 * max(0, 1 - 6 * min(t, 1 - t)), r)
        b = s.drzewo(u); zz = np.linspace(P[:, 2].min() - .004, -.44, 60); x0 = np.array([-.013, -.012, .012, .013]); L = [[s.promien((x, -1, z), (0, 1, 0), (.0022, .0034, .0034, .0022)[j], b)[0] for j, x in enumerate(x0)] for z in zz]; s.przypnij('listwa', np.array(L).reshape(-1, 3), siec(60, 4), r, uv=np.stack(np.meshgrid(zz, x0, indexing='ij')[::-1], -1).reshape(-1, 2) * 2.6, grub=.0015)
        for z in (-.125, -.195, -.265, -.335, -.405): s.guzik((0, z), b, '#f1ead8')
        s.spodnica(u, w, 2.6, .52); O_.walki(s.gl); s.zaczes(); s.okulary(); s.odlor = .058
        s.gotowe()
    def zaczes(s):
        g = s.gl; rs = np.random.RandomState(8); kr = lambda A: np.interp(A, [0, 40, 70, 95, 130, 180], [40, 34, 14, 2, -22, -34]); L = []
        for i in range(5200): a = rs.uniform(-180, 180); e0 = kr(abs(a)); el = e0 - 1.5 + (86 - e0) * rs.rand() ** 1.5; f = np.linspace(0, 1, 6); q = np.array([kier(a * (1 - .10 * t), min(89, el + 26 * t)) for t in f]); p = g.ksztalt(q); L.append(p + nrm(p) * (np.array([-.004, .030, .040, .042, .038, .022]) + .008 * rs.rand())[:, None])
        wlosy('zaczes', np.array(L), .0036, m_wlos('#a59db0', .3), g.g, .6)
    def okulary(s):
        """oprawki dopasowane do tej głowy: mostek i noski na nosie, zauszniki nad uchem i za nim, łańcuszek z luzem od skóry"""
        q_ = s.GL / 1.35; e = s.C.oko / q_; R = s.R / q_; hc = s.hc / q_; fo = s.OKS; L_ = lambda p: (np.asarray(p, float) - hc) / R; g = s.gl.g; skP = lambda x, z: (lambda a: (a[0] / q_, a[1]))(s.skoraP(x * q_, z * q_)); z0 = e[2] - .0060; cx = .0060 + .0345 * fo; mt = m_zwykly('#6e2f22', .16, lak=1., szumk=.45, sk=9); w = np.linspace(0, 2 * pi, 73)[:-1]; ex = 2 / 2.7
        X = .0345 * fo * np.sign(np.cos(w)) * np.abs(np.cos(w)) ** ex; Z = .0290 * fo * np.sign(np.sin(w)) * np.abs(np.sin(w)) ** ex; Z = Z + .0035 * np.clip(X / .0345, 0, 1) * np.clip(Z / .0290, 0, 1); X = X + .0065 * np.clip(-X / .0345, 0, 1) * np.clip(-Z / .0290, 0, 1); X = X + cx; Y = 1.5 * X ** 2 - .10 * Z
        gr = .0018 + .0009 * np.clip(np.sin(w - .35), 0, 1) ** 2; luz = min(skP(x, z0 + z)[0][1] - y - r for x, y, z, r in zip(X, Y, Z, gr)); yb = skP(0, z0 + .012)[0][1]; yF = min(luz - .0032, yb - .0012); s.yF = yF * q_
        sz = M('szklo'); gl = sz.w('BsdfGlossy'); gl.inputs['Roughness'].default_value = .03; tr = sz.w('BsdfTransparent'); tr.inputs[0].default_value = (.985, .985, .98, 1); mx = sz.w('MixShader'); fr = sz.w('Fresnel'); fr.inputs[0].default_value = 1.25; sz.t.links.new(sz.math('MULTIPLY', fr.outputs[0], .55), mx.inputs[0]); sz.t.links.new(tr.outputs[0], mx.inputs[1]); sz.t.links.new(gl.outputs[0], mx.inputs[2]); sz.t.links.new(mx.outputs[0], sz.o.inputs[0])
        zl = m_zwykly('#d9b04e', .22, met=.95); ln = []
        for q in (-1, 1):
            P = np.stack([q * X, yF + Y, z0 + Z], -1); rura('opr', L_(np.vstack([P, P[:2]])), np.r_[gr, gr[:2]] / R, mt, 12, rodzic=g, gora=(0, 1, 0)); c = P.mean(0); vv = [c - V(0, .0045, 0)]; F = [(0, i + 1, (i + 1) % 72 + 1) for i in range(72)]
            for j, f in enumerate(np.linspace(0, 1, 7)[1:]): vv += list(c + (P - c) * f - V(0, .0045 * (1 - f * f), 0)); F += [(1 + (j - 1) * 72 + i, 1 + j * 72 + i, 1 + j * 72 + (i + 1) % 72, 1 + (j - 1) * 72 + (i + 1) % 72) for i in range(72)] if j else []
            siatka('szklo', L_(np.array(vv)), F, sz.m, rodzic=g).visible_shadow = False
            h = P[np.argmin((Z - .0135 * fo) ** 2 + (X - X.max()) ** 2)]; kula('zawias', 1, mt, g, L_(h + V(q * .0018, .0022, 0)), (.0030 / R, .0036 / R, .0042 / R), 16)
            T = krzywa([h + V(q * .0012, .001, 0), h + V(q * (.0060 if fo == 1. else -.001), .012, .0), V(q * .0885, -.095, e[2] + .0118), V(q * .0985, -.050, e[2] + .0130), V(q * .1005, -.018, e[2] + .0135), V(q * .0985, .003, e[2] + .0110), V(q * .0905, .0175, e[2] - .004), V(q * .0835, .0265, e[2] - .026)], 40); T = np.array(T); rura('zaus', L_(T), np.interp(np.linspace(0, 1, len(T)), [0, .15, .7, 1], [.0024, .0019, .0019, .0026]) / R, mt, 10, rodzic=g, gora=(0, 0, 1))
            p, n = skP(q * .0125, z0 - .001); wz = P[np.argmin(np.linalg.norm(P - (p + V(0, -.004, .004)), axis=1))]; t = nrm(np.cross(n, V(0, 0, 1))); u = np.cross(t, n); k = None if fo != 1. else kula('nosek', 1, m_zwykly('#f3e2cf', .25, lak=.8), g, L_(p + n * .0012), 1, 16)
            if k: k.matrix_basis = Matrix.Translation(L_(p + n * .0012).tolist()) @ Matrix(np.stack([t * .0030, n * .0014, u * .0052], 1).tolist()).to_4x4() @ Matrix.Scale(1 / R, 4)
            i = np.argmin(np.abs(T[:, 1] + .040)); a = T[i]; ln.append(np.array(krzywa([a + V(q * .0022, 0, -.002), V(q * .1105, -.043, e[2] - .012), V(q * .1165, -.036, e[2] - .046), V(q * .1090, -.012, e[2] - .080), V(q * .086, .028, e[2] - .096), V(q * .048, .058, e[2] - .099), V(0, .068, e[2] - .099)], 60))); kula('ring', .0030 / R, zl, g, L_(a), (.6, 1, 1.1), 14)
        j = np.argmin((Z - .0125) ** 2 + (X - X.min()) ** 2); q0 = V(X[j], yF + Y[j], z0 + Z[j]); B = np.array(krzywa([q0 * V(-1, 1, 1), V(-.004, min(yF - .0012, yb - .0030), q0[2] + .0030), V(.004, min(yF - .0012, yb - .0030), q0[2] + .0030), q0], 14)); rura('most', L_(B), .0021 / R, mt, 12, rodzic=g, gora=(0, 1, 0))
        # łańcuszek: jedna linia od zausznika do zausznika, odsunięta od ciała
        K = np.vstack([ln[0], ln[1][::-1][1:]]); 
        for it in range(13):
            for i in range(3, len(K) - 3):
                c, n, _i, d = s.bvh.find_nearest(Vector(K[i] * q_)); c, n = np.array(c) / q_, np.array(n); h = (K[i] - c) @ n
                if h < .0055: K[i] = K[i] + n * (.0055 - h) * .8
            if it < 12: K[1:-1] = K[1:-1] * .5 + (K[2:] + K[:-2]) * .25
        l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]; m = int(l[-1] / .0040); K = np.stack([np.interp(np.linspace(0, l[-1], m), l, K[:, i]) for i in range(3)], 1); r = np.where(np.arange(m) % 6 == 0, .0025, .0016); lat, lon = np.meshgrid(np.linspace(0, pi, 7), np.arange(9) * 2 * pi / 9, indexing='ij'); S0 = np.stack([np.sin(lat) * np.cos(lon), np.sin(lat) * np.sin(lon), np.cos(lat)], -1).reshape(-1, 3); F0 = siec(7, 9, zv=True)
        siatka('lancuszek', L_((K[:, None] + S0[None] * r[:, None, None]).reshape(-1, 3)), [tuple(i + 63 * k for i in f) for k in range(m) for f in F0], zl, rodzic=g); rura('lanc', L_(K), .0007 / R, zl, 6, rodzic=g)
def _guzik(s, xz, b, kol, r=.0068):
    p, n = s.promien((xz[0], -1, xz[1]), (0, 1, 0), .0042, b); w = np.arange(20) * 2 * pi / 20; a = nrm(np.cross(n, V(1, 0, .01))); c = np.cross(n, a); R = [(r, 0), (r, .0016), (r * .84, .0024), (r * .72, .0014), (r * .1, .0014)]; v = np.concatenate([p + q * (np.cos(w)[:, None] * a + np.sin(w)[:, None] * c) + n * h for q, h in R]); s.przypnij('guz', v, siec(5, 20, zv=True) + [tuple(range(80, 100))], m_zwykly(kol, .25, lak=.8), sub=0, cal=True)
Czlowiek.guzik = _guzik
def _spodnica(s, u, mat, sk, dl, klosz=.10, z0=-.425, kpas='#d9486f'):
    """dół sukienki od bioder: rura z zakładkami, jedzie z miednicą"""
    q = u['v']; f = np.linspace(0, 1, 26); th = np.linspace(-pi, pi, 97); P = []; po = np.zeros(97); bi = s.C.g('body'); X = s.C.v[bi]; X = np.vstack([q[np.abs(q[:, 0]) < .3], X[nogi_f(X, s.C) > .2] if len(X) == len(s.C.W) else X[C_sum(s.C, s.C.W[bi], [b for b in s.C.B if any(x in b for x in ('arm', 'wrist', 'finger', 'metac'))]) < .3]])
    for j, g in enumerate(f):
        z = z0 - .005 - dl * g; w_ = min(1, g / .16); k = X[np.abs(X[:, 2] - z) < .008 + .014 * w_]; a = np.arctan2(k[:, 0], -k[:, 1]); r = np.hypot(k[:, 0], k[:, 1]); R0 = np.array([r[np.abs((a - t + pi) % (2 * pi) - pi) < .10 + .06 * w_].max(initial=0) for t in th]) + .004 + .006 * w_; m_ = R0[R0 > .05].min(initial=9); R0 = np.where(R0 < .05, m_, R0); R1 = np.array([max(R0[(i + d) % 96] * math.cos(d * .0655) for d in range(-9, 10)) for i in range(97)]); R0 = R0 + (R1 - R0) * w_; R0 = np.convolve(np.r_[R0[-6:-1], R0, R0[1:6]], np.ones(11) / 11, 'valid'); po = np.maximum(po, R0) + (.0004 if j else 0); rr = po + klosz * .15 * g + .010 * g * np.sin(th * 13) + .006 * g * np.sin(th * 7 + 2); rr[-1] = rr[0]; P.append(np.stack([rr * np.sin(th), -rr * np.cos(th), np.full(97, z)], 1))
    P = np.array(P); pas = np.stack([(np.linalg.norm(P[1, :, :2], axis=1) + .004) * np.sin(th), -(np.linalg.norm(P[1, :, :2], axis=1) + .004) * np.cos(th)], 1); w8 = np.array([(-.030, -.0165), (.0005, -.0165), (.0028, -.013), (.0034, 0), (.0028, .013), (.0005, .0165), (-.030, .0150)]); rr_ = np.linalg.norm(pas, axis=1); B_ = np.stack([np.stack([(rr_ + a) * np.sin(th), -(rr_ + a) * np.cos(th), np.full(97, z0 - .012 + b)], 1) for a, b in w8], 1); s.przypnij('pasek', B_.reshape(-1, 3), siec(97, 7), m_ubr(kpas, fald=.3), kosci=['root'] if 'root' in s.C.kn else ['pelvis.L', 'pelvis.R'], sub=1)
    uv = np.stack([np.tile(th * .2 * sk, (26, 1)), np.tile((-dl * f * sk)[:, None], (1, 97))], -1); o = s.przypnij('spodnica', P.reshape(-1, 3), siec(26, 97), mat, uv=uv.reshape(-1, 2), grub=.002, kosci=['root'] if 'root' in s.C.kn else ['pelvis.L', 'pelvis.R']); at = o.data.attributes.new('spocz', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', (P.reshape(-1, 3) * sk).astype('f').ravel()); return o
Czlowiek.spodnica = _spodnica
class Zdzisiek(Czlowiek):
    NZ, GL, KD, SK = 'zdzisiek', 1.32, {}, {}
    def __init__(s, rodzic=None, spodnie=True):
        k = K({'caucasian-male-old': 1.05, 'universal-male-old-averagemuscle-averageweight': .75, 'universal-male-old-averagemuscle-maxweight': .25, 'nose/nose-volume-incr': .9, 'nose/nose-hump-incr': .6, 'nose/nose-scale-vert-incr': .4, 'nose/nose-point-down': .4, 'nose/nose-point-width-incr': .8, 'mouth/mouth-scale-horiz-incr': .4, 'chin/chin-prominent-incr': .4}, oba('eyes/eye-scale-incr', 2.2), oba('eyes/eye-bag-incr', 1.), oba('ears/ear-scale-incr', .9), oba('ears/ear-lobe-incr', 1.), s.KD)
        super().__init__(s.NZ, k, {**dict(skora='#cb9a7f', wiek=1.15, rum=.38, nosr=.7, wargas=.35, plamy=110, ziarno=7, zarost=('#8d8782', .30), siwy=1), **s.SK}, rodzic, glowa=s.GL, teczowka='#6d8494')
        s.brwi('#a8a298', 520, .017, .92, gr=.11, luk=.12, r=.00026); s.rzesy('#6a5c50', .7)
        fk = lambda p, C: np.minimum(np.minimum(dekolt(p, .055, .035, -.012, -.010), rece_f(p, C, 1.42)), pas_f(p, C, -.62)); u = s.ub_kosz = s.ubranie('koszula', fk, .007, m_ubr(plik='krata.png', fald=.7, mech=.5), 12, faldy=.0035, sk_uv=7.)
        s.uvk = 7.; P = s.petla(u, lambda c: c[:, 2] > -.13); P = np.roll(P, -np.argmin(P[:, 2]), 0)[2:-1]; s.kolnierz('koln', u, P, lambda t: .034 + .020 * max(0, 1 - 7 * min(t, 1 - t)), m_ubr(plik='krata.png', fald=.4, mech=.5), .010, .012)
        fv = lambda p, C: np.minimum(np.minimum(dekolt(p, .165, .078, -.030, -.030), .163 + .07 * np.clip(-(p[:, 2] + .13) / .08, 0, 1) ** 2 - np.abs(p[:, 0])), p[:, 2] + .60); fv2 = lambda p, C: np.minimum(fv(p, C), rece_f(p, C, .12)); wv = s.ub_kam = s.ubranie('kamizelka', fv2, .017, m_ubr(plik='romby.png', wys='dzian_h.png', sila=.9, odl=.0022, fald=.35, mech=.6), 16, faldy=.0025, sk_uv=5., grub=.004, wisi=.98)
        s.nad(wv, u, .011); sc = m_ubr('#3a4034', fald=.2, mech=.6); s.lamowka('lam', wv, np.vstack([(q := s.petla(wv, lambda c: (c[:, 2] > -.32) & (np.abs(c[:, 0]) < .125))), q[:1]]), .0055, sc, od=.0015, gl=4, m=260)
        for z in (-1, 1): q = s.petla(wv, lambda c: (c[:, 0] * z > .125) & (c[:, 2] > -.40)); s.lamowka('lamr', wv, np.vstack([q, q[:1]]), .0055, sc, od=.003)
        b = s.drzewo(u); [s.guzik((0, z), b, '#e9e2d0', .0055) for z in (-.098, -.135)]
        if spodnie: s.ubranie('spodnie', lambda p, C: np.minimum(np.minimum(-.50 - p[:, 2], p[:, 2] - C.jo['foot.L'][2] - .02), nogi_f(p, C)), .014, m_ubr('#4a4640', fald=.8), 14, faldy=.004)
        m = m_ubr('#ece8df', fald=.2); pod = s.ubranie('podkoszulek', lambda p, C: np.minimum(np.minimum(dekolt(p, .035, .05, -.02, -.028), .13 - np.abs(p[:, 0])), p[:, 2] + .3), .0035, m, 4, faldy=0)
        s.odlor = .040; s.wasy_(); s.wianek(); s.gotowe()
    def wasy_(s, kol='#b3aca0', n=1900):
        rs = np.random.RandomState(9); L = []; e = s.C.oko; q = e[0]; 
        for i in range(n): x = rs.rand() * 2 - 1; x = np.sign(x) * abs(x) ** .8; zc = -1.72 - .16 * abs(x) ** 1.5 + rs.randn() * .085 * (1.1 - .5 * abs(x)); p, no = s.skoraP(x * .78 * q, e[2] + zc * q); l = .020 * (.6 + .6 * rs.rand()) * (1 + .1 * abs(x)); u = nrm(V(x * 1.7 + rs.randn() * .15, -.35, -1. + rs.randn() * .15)); u = nrm(u - .75 * (u @ no) * no); L.append([p - no * .001, p + no * .0035 + u * l * .3, p + no * .0052 + u * l * .68, p + no * .0038 + u * l + V(x * .0025, 0, -.0012)])
        s.wlosyT('wasy', L, .00030, m_wlos(kol, .4))
    def wianek(s, kol='#bdb7ac'):
        g = s.gl; rs = np.random.RandomState(4); L = []
        for i in range(3800): z = 1 if i % 2 else -1; a = 74 + 106 * rs.rand(); hi = np.interp(a, [70, 90, 130, 180], [26, 38, 40, 38]); lo = np.interp(a, [70, 84, 100, 180], [12, 6, -14, -34]); el = lo + (hi - lo) * rs.rand(); d = kier(z * a, el); p = g.ksztalt(d)[0]; no = nrm(p); h = nrm(V(z * .12, .75, -.55) + rs.randn(3) * .14); h = nrm(h - (h @ no) * no * .9); q = .11 + .12 * rs.rand(); L.append([p - no * .01, p + no * .035 + h * q * .4, p + no * .045 + h * q * .8, p + no * .03 + h * q])
        for i in range(34): x = rs.randn() * .3; p = g.ksztalt(kier(x * 70, 72 + rs.randn() * 7))[0]; no = nrm(p); u = nrm(V(.9, .5, 0) + rs.randn(3) * .12); L.append([p, p + no * .05 + u * .08, p + no * .055 + u * .2, p + no * .02 + u * .32])
        wlosy('wianek', np.array(L), .0021, m_wlos(kol), g.g)

def nad(s, gora, dol, od=.010):
    """warstwa wierzchnia odsunięta od spodniej na całej powierzchni (bez przebić)"""
    b = s.drzewo(dol); v = gora['v']; n = 0
    for i, p in enumerate(v):
        c, no, _, d = b.find_nearest(Vector(p))
        if c is None or d > .06: continue
        c, no = np.array(c), np.array(no); h = (p - c) @ no
        if h < od and abs(h) > d * .5: v[i] = p + no * (od - h); n += 1
    return n
Czlowiek.nad = nad
def m_dres(kol, pasy):
    """ortalion: gładki, lekko błyszczący, pasy według wysokości w spoczynku"""
    m = M('dr'); at = m.w('Attribute'); at.attribute_name = 'spocz'; sx = m.w('SeparateXYZ'); m.t.links.new(at.outputs['Vector'], sx.inputs[0]); k = hexk(kol); z = sx.outputs[2]
    for a, b, c in pasy: k = m.mix(m.math('MULTIPLY', m.math('GREATER_THAN', z, a), m.math('LESS_THAN', z, b)), k, c)
    f = m.szum(9, 3, dist=1.6); f2 = m.szum(30, 3, dist=2.); m.pb(kol=k, szor=.50, mech=.35, spec=.40, norm=m.bump(f2, .10, .008, m.bump(f, .20, .030))); return m.m
class Mariusz(Czlowiek):
    NZ, GL, KD = None, 1.28, {}
    def __init__(s, rodzic=None, k=None, sk=None, kol='#2f6f63', ciem='#24564d', pasy=None, tw={}, wl=True):
        k = k or K({'caucasian-male-old': .55, 'caucasian-male-young': .45, 'universal-male-old-averagemuscle-maxweight': .55, 'universal-male-young-averagemuscle-maxweight': .45, 'nose/nose-volume-incr': .7, 'nose/nose-point-up': .4, 'nose/nose-scale-horiz-incr': .5, 'neck/neck-double-incr': .7, 'head/head-fat-incr': .5, 'mouth/mouth-lowerlip-volume-incr': .5, 'forehead/forehead-nubian-incr': .1, 'forehead/forehead-scale-vert-decr': .6, 'head/head-scale-vert-decr': .1}, oba('eyes/eye-scale-incr', 2.3), oba('ears/ear-scale-incr', .7), oba('ears/ear-wing-incr', 1.2), oba('cheek/cheek-volume-incr', .8), s.KD)
        super().__init__(s.NZ or s.__class__.__name__.lower(), k, sk or dict(skora='#d6a288', wiek=.6, rum=.42, nosr=.5, warga='#b0655c', wargas=.5, plamy=14, ziarno=11, zarost=('#5d5049', .42), czaszka=('#6b5a50', .55, 1.75), zyly=.3), rodzic, glowa=s.GL, skala=1.05, **{'teczowka': '#6b4a30', 'zeby': '#e0d3b0', **tw})
        s.brwi('#3a281e', 420, .0095, .86, gr=.085, luk=.10, r=.00024); s.rzesy('#2a1c14', .7)
        dr = m_dres(kol, pasy or [(-.215, -.165, '#ece4cc'), (-.240, -.221, '#b8372a')]); bi = m_zwykly('#ece4cc', .55); sc = m_ubr(ciem, fald=.2); C = s.C; f = lambda p, C: np.minimum(np.minimum(dekolt(p, .035, .03, -.014, -.012), rece_f(p, C, 1.93)), pas_f(p, C, -.56)); u = s.ub_bl = s.ubranie('bluza', f, .010, dr, 16, faldy=.006, wisi=.97)
        P = s.petla(u, lambda c: c[:, 2] > -.13); s.lam_stojka(u, P, dr)
        b = s.drzewo(u); zz = np.linspace(-.055, -.55, 60); L = np.array([s.promien((0, -1, z), (0, 1, 0), .003, b)[0] for z in zz]); s.przypnij('zamek', rura_v(L, .0042, 8), siec(60, 8, zv=True), m_zwykly('#cfcabc', .3, met=.8)); q = L[2]; s.suw = kula('suwak', 1, m_zwykly('#e6e2d6', .25, met=.9), None, (0, 0, 0), (.006, .004, .013), 12); v_ = np.empty(len(s.suw.data.vertices) * 3); s.suw.data.vertices.foreach_get('co', v_); F = [tuple(p.vertices) for p in s.suw.data.polygons]; bpy.data.objects.remove(s.suw); s.przypnij('suwak', v_.reshape(-1, 3) + q + V(0, -.006, -.010), F, m_zwykly('#e6e2d6', .25, met=.9), cal=True)
        for z in 'LR': sg = 1 if z == 'L' else -1; q = s.petla(u, lambda c: (c[:, 0] * sg > .30)); s.lamowka('mank', u, np.vstack([q, q[:1]]), .0085, sc, od=.0)
        q = s.petla(u, lambda c: (c[:, 2] < -.50) & (np.abs(c[:, 0]) < .32)); s.lamowka('pas', u, np.vstack([q, q[:1]]), .013, sc, od=-.002)
        sp_ = s.ubranie('spodnie', lambda p, C: np.minimum(np.minimum(-.50 - p[:, 2], p[:, 2] - C.jo['foot.L'][2] - .015), nogi_f(p, C)), .013, m_dres(kol, []), 14, faldy=.007); b = s.drzewo(sp_)
        for sg in (-1, 1):
            zz = np.linspace(-.60, C.jo['foot.L'][2] + .03, 70); L = []
            for z in zz:
                y = np.interp(z, [C.jo['foot.L'][2], C.jo['lowerleg01.L'][2], C.jo['upperleg01.L'][2]], [C.jo['foot.L'][1], C.jo['lowerleg01.L'][1], C.jo['upperleg01.L'][1]]); L.append([s.promien((sg * 1., y + d, z), (-sg, 0, 0), .004 if abs(d) < .01 else .0025, b)[0] for d in (-.014, -.005, .005, .014)])
            s.przypnij('lampas', np.array(L).reshape(-1, 3), siec(70, 4) if sg < 0 else [q[::-1] for q in siec(70, 4)], bi, grub=.001)
        s.ubranie('podkoszulek', lambda p, C: np.minimum(np.minimum(dekolt(p, .0, .05, -.006, -.004), .13 - np.abs(p[:, 0])), p[:, 2] + .3), .0035, m_ubr('#7d8388', fald=.2), 4, faldy=0); s.buty(); s.nogi()
        if wl: s.gotowe()
def _stojka(s, u, P, mat, h=.040):
    L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; P = np.roll(P, -np.argmin(P[:, 2]), 0)[2:-1]; L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, L_[-1], 90); P = np.stack([np.interp(t, L_, P[:, i]) for i in range(3)], 1)
    for _ in range(12): P[1:-1] = P[1:-1] * .4 + .3 * (P[:-2] + P[2:])
    c = P.mean(0); o = nrm((P - c) * V(1, 1, 0)); R = np.stack([P + o * (.002 + a) + V(0, 0, b) for a, b in ((-.004, -.006), (.004, .002), (.010, h * .35), (.013, h * .7), (.011, h), (.005, h * 1.02), (.001, h * .7), (-.002, h * .2))], 1); s.przypnij('stojka', R.reshape(-1, 3), siec(90, 8), mat, sub=1)
Czlowiek.lam_stojka = _stojka
class Mama(Czlowiek):
    def __init__(s, rodzic=None):
        k = K({'caucasian-female-old': .95, 'universal-female-old-averagemuscle-maxweight': 1., 'neck/neck-double-incr': .9, 'nose/nose-volume-incr': .8, 'nose/nose-point-up': .5, 'nose/nose-point-width-incr': .6, 'head/head-round': .5, 'head/head-fat-incr': .6, 'mouth/mouth-scale-horiz-incr': .5, 'chin/chin-width-incr': .5}, oba('eyes/eye-scale-incr', 2.), oba('cheek/cheek-volume-incr', 1.), oba('eyes/eye-bag-incr', .8))
        super().__init__('mama', k, dict(skora='#dcab91', wiek=1., rum=.5, nosr=.45, warga='#96423f', wargas=.6, powieka='#b98a86', plamy=30, ziarno=21), rodzic, teczowka='#4d6a86')
        s.brwi('#5a4034', 260, .008, .84, gr=.05, luk=.14, r=.00021); s.rzesy()
        f = lambda p, C: np.minimum(np.minimum(dekolt(p, .06, .05), rece_f(p, C, .9)), pas_f(p, C, -.44)); u = s.ubranie('bluzka', f, .006, m_ubr(plik=TX + '/mama_blu.png', fald=.6, box=True), 14, faldy=.003, sk_uv=2.6, wisi=1.); s.uvk = 1.; P = s.petla(u, lambda c: c[:, 2] > -.13); P = np.roll(P, -np.argmin(P[:, 2]), 0)[2:-1]; s.kolnierz('koln', u, P, lambda t: .028 + .010 * max(0, 1 - 6 * min(t, 1 - t)), m_ubr('#efe6d2', fald=.3))
        dz = m_ubr('#c9a26c', wys='dzian_h.png', sila=1., odl=.0026, fald=.4, mech=.7); fs = lambda p, C: np.minimum(np.minimum(np.minimum(dekolt(p, .02, .02, -.036, -.034), rece_f(p, C, 1.86)), pas_f(p, C, -.46)), np.where((p[:, 1] < -.01) & (np.abs(p[:, 0]) < .16), np.abs(p[:, 0]) - .062 - .02 * np.clip(-p[:, 2] / .4, 0, 1), 1)); w = s.ubranie('sweter', fs, .017, dz, 14, faldy=.003, sk_uv=5., grub=.005, wisi=1.); s.nad(w, u, .011); q = s.petla(w, lambda c: (np.abs(c[:, 0]) < .20) ); s.lamowka('plisa', w, np.vstack([q, q[:1]]), .0085, m_ubr('#b48d58', fald=.2, mech=.6), od=.002)
        for z in 'LR': sg = 1 if z == 'L' else -1; q = s.petla(w, lambda c: (c[:, 0] * sg > .30)); s.lamowka('mank', w, np.vstack([q, q[:1]]), .008, m_ubr('#b48d58', fald=.2, mech=.6), od=.0)
        s.spodnica(u, m_ubr('#4a4450', fald=.5), 2.6, .52, kpas='#3a3540'); s.trwala(); s.gotowe()
    def trwala(s, kol='#8a7060'):
        g = s.gl; kr = lambda A: np.interp(A, [0, 40, 70, 95, 130, 180], [45, 33, 12, -8, -30, -40]); O_.czepiec(g, None, m_zwykly('#6b5648', .7, szumk=.3), .03, kr); rs = np.random.RandomState(6); L = []
        for i in range(8500):
            a = rs.uniform(-180, 180); e0 = kr(abs(a)); e = math.asin(rs.uniform(math.sin((e0 - 3 + 7 * math.sin(a * .21) * math.sin(a * .083)) * D2R), 1)) / D2R; d = kier(a, e); p = g.ksztalt(d)[0]; d = nrm(p); u1 = nrm(np.cross(d, V(.3, .2, 1))); u2 = np.cross(d, u1); r = .026 + .016 * rs.rand(); f = np.linspace(0, 1, 18); fz = rs.rand() * 6; h = .11 + .10 * rs.rand(); L.append(p + d * (h * np.sin(f * 2.2))[:, None] + (u1 * (np.cos(f * 13 + fz) * r)[:, None] + u2 * (np.sin(f * 13 + fz) * r)[:, None]) * np.minimum(1, f * 4)[:, None] + V(0, 0, -.05) * (f ** 2)[:, None])
        wlosy('trwala', np.array(L), .0030, m_wlos(kol, .6), g.g, zwez=.5)
