"""Postacie komediowe „Monitoring 24/7”: te same osoby, przerysowane (wielkie głowy, mocne rysy, żyjące wałki i wąs)."""
from obsada2 import *; import inspect
_w = inspect.getsource(O_.walki).replace('def walki(', 'def walkiZ(').replace("    for i, (az, el, t) in enumerate(U + B):\n", "    gr = []\n    for i, (az, el, t) in enumerate(U + B):\n        G_ = pusty('wal_g', g.g); K = []\n").replace('28, rodzic=g.g)', '28, rodzic=G_)').replace(".6), g.g, c + a", ".6), G_, c + a").replace("            K.append(krzywa(pts, 26))\n    wlosy('wl_walki', np.array(K), .0060, m_wlos(kolw, .3), g.g, zwez=.7)", "            K.append(krzywa(pts, 26))\n        wlosy('wl_walki', np.array(K), .0060, mw, G_, zwez=.7); gr.append((G_, n, c))").replace("rs = np.random.RandomState(2)\n", "rs = np.random.RandomState(2); mw = m_wlos(kolw, .3)\n") + "    return gr\n"
exec(_w, O_.__dict__)
class HalinaK(Halina):
    NZ, GL, OKS = 'halinak', 1.82, 1.20; LUPA = 1.42, 2.6
    KD = {**K({'nose/nose-volume-incr': 1.6, 'nose/nose-point-width-incr': 1.5, 'nose/nose-hump-incr': .9, 'chin/chin-prominent-incr': 1.6, 'chin/chin-prognathism-incr': .6, 'mouth/mouth-scale-horiz-incr': 1.1, 'head/head-fat-incr': .2, 'neck/neck-double-incr': .9}, oba('eyes/eye-scale-incr', 5.6), oba('cheek/cheek-volume-incr', 1.5), oba('cheek/cheek-bones-incr', .8), oba('ears/ear-lobe-incr', 1.3))}
    def __init__(s, rodzic=None):
        st = O_.walki; O_.walki = lambda g: setattr(s, 'wal', O_.walkiZ(g))
        try: super().__init__(rodzic)
        finally: O_.walki = st
    def podskocz(s, f):
        """f(i) → (podskok 0..1, przechył) każdego wałka"""
        for i, (G, n, c) in enumerate(s.wal): h, p = f(i); Rr = obrot((1, .3, 0), p); G.matrix_basis = Matrix(np.vstack([np.c_[Rr, c - Rr @ c + n * .16 * h], [0, 0, 0, 1]]).tolist())
class ZdzisiekK(Zdzisiek):
    NZ, GL = 'zdzisiekk', 1.80
    KD = {**K({'nose/nose-volume-incr': 1.5, 'nose/nose-scale-vert-incr': -.1, 'nose/nose-hump-incr': 1.1, 'nose/nose-point-down': -.1, 'nose/nose-point-width-incr': 1.5, 'nose/nose-scale-horiz-incr': .6, 'head/head-scale-vert-incr': .5, 'chin/chin-prominent-incr': .2}, oba('eyes/eye-scale-incr', 3.2), oba('eyes/eye-bag-incr', 1.5), oba('ears/ear-scale-incr', 1.9), oba('ears/ear-wing-incr', 1.2), oba('ears/ear-lobe-incr', 1.5), oba('cheek/cheek-bones-incr', .8))}
    SK = dict(zarost=('#8d8782', .12))
    def brwi(s, kol, n=420, dl=.012, wys=.98, **k): k['gr'] = .15; super().brwi(kol, int(n * 1.9), dl * 1.55, wys + .06, **k)
    def wasy_(s, kol='#b9b2a6', n=3000):
        """sumiasty wąs z podkręconymi końcami; was(l, p, drg) porusza nim jak żywym"""
        rs = np.random.RandomState(9); L = []; q = s.C.oko[0]; v = s.C.v; w_ = s.C.warga > .5; zu = v[w_][:, 2].max(); zn = zu + .16 * q; u_ = np.linspace(0, 1, 60)
        KX = np.interp(u_, [0, .2, .45, .7, .85, .95, 1], [.02, .34, .86, 1.30, 1.50, 1.50, 1.38]) * q * 1.35; KZ = np.interp(u_, [0, .2, .45, .7, .85, .95, 1], [.10, .12, -.10, -.14, .10, .34, .44]) * q * 1.4; KX, KZ = [np.convolve(np.r_[[k[0]] * 4, k, [k[-1]] * 4], np.ones(9) / 9, 'valid') for k in (KX, KZ)]; tx, tz = np.gradient(KX), np.gradient(KZ); l = np.hypot(tx, tz); tx, tz = tx / l, tz / l; GR = np.interp(u_, [0, .15, .4, .7, .9, 1], [.13, .24, .25, .15, .06, .012]) * q * 1.4
        KY = np.array([s.skoraP(x, zn + z)[0][1] if s.bvh.ray_cast(Vector((x, -1, zn + z)), Vector((0, 1, 0)))[0] else 9 for x, z in zip(KX, KZ)]); KY = np.minimum.accumulate(np.minimum(KY, 1)[::1]) * .35 + np.minimum(KY, KY[:36].max()) * .65; KY = np.convolve(np.r_[[KY[0]] * 5, KY, [KY[-1]] * 5], np.ones(11) / 11, 'valid')
        for i in range(n):
            sg = 1 if i % 2 else -1; u0 = rs.rand() ** 1.25 * .78; u = np.linspace(u0, min(1., u0 + .30 + .22 * rs.rand()), 9); a = rs.uniform(-1, 1); h = rs.rand() ** .6; I = lambda A: np.interp(u, u_, A); g_ = I(GR); gl = .55 * g_ * np.sqrt(np.maximum(0, 1 - a * a)) * h; L.append(np.stack([sg * (I(KX) - I(tz) * a * g_), I(KY) - .0012 - gl * np.linspace(.2, 1, 9) ** .5, zn + I(KZ) + I(tx) * a * g_], -1))
        o0 = V(0, KY[0], zn); c = o0
        s.wlosyT('wasy', np.array(L), .00046, m_wlos(kol, .4)); s.wK = s.wl[-1]; s.wK0 = s.wK['K'].copy(); s.wo = np.array([0, o0[1], c[2]]) - s.hc; s.wq = q
    def was(s, l=0., p=0., drg=0., t=0.):
        """podniesienie lewej i prawej połowy (rad), drganie końców"""
        K_ = s.wK0 - s.wo; ax = np.clip(np.abs(K_[..., 0]) / (1.5 * s.wq), 0, 1); a = np.where(K_[..., 0] > 0, l, p) * ax ** .8 + drg * ax ** 2 * np.sin(t * 34 + np.sign(K_[..., 0]) * 1.1); sg = np.sign(K_[..., 0]); c, d = np.cos(a), np.sin(a); x = np.abs(K_[..., 0]); s.wK['K'] = np.stack([sg * (x * c - K_[..., 2] * d), K_[..., 1], x * d + K_[..., 2] * c], -1) + s.wo
class MariuszK(Mariusz):
    NZ, GL = 'mariuszk', 1.55
    KD = {**K({'nose/nose-volume-incr': 1.2, 'nose/nose-point-up': .8, 'head/head-fat-incr': .9, 'chin/chin-width-incr': .9, 'chin/chin-prominent-incr': .7, 'neck/neck-double-incr': 1.1, 'mouth/mouth-lowerlip-volume-incr': 1., 'forehead/forehead-scale-vert-decr': .9, 'mouth/mouth-scale-horiz-decr': .2}, oba('eyes/eye-scale-incr', 3.0), oba('ears/ear-scale-incr', 1.5), oba('ears/ear-wing-incr', 1.9), oba('cheek/cheek-volume-incr', 1.5))}
    def brwi(s, kol, n=420, dl=.012, wys=.98, **k): super().brwi(kol, int(n * 1.5), dl * 1.25, wys, **k)
