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
    NZ, GL, WSK = 'zdzisiekk', 1.80, .185
    KD = {**K({'nose/nose-volume-incr': 1.5, 'nose/nose-scale-vert-incr': -.1, 'nose/nose-hump-incr': 1.1, 'nose/nose-point-down': -.1, 'nose/nose-point-width-incr': 1.5, 'nose/nose-scale-horiz-incr': .6, 'head/head-scale-vert-incr': .5, 'chin/chin-prominent-incr': .2}, oba('eyes/eye-scale-incr', 3.2), oba('eyes/eye-bag-incr', 1.5), oba('ears/ear-scale-incr', 1.9), oba('ears/ear-wing-incr', 1.2), oba('ears/ear-lobe-incr', 1.5), oba('cheek/cheek-bones-incr', .8))}
    SK = dict(zarost=('#8d8782', .12))
    def brwi(s, kol, n=420, dl=.012, wys=.98, **k): k['gr'] = .15; super().brwi(kol, int(n * 1.9), dl * 1.55, wys + .06, **k)
    def wasy_(s, kol='#d9d6cf', n=6400):
        """ogromny, gęsty, siwy wąs-szczotka: kępy, jaśniejsze i ciemniejsze pasma, odstające kłaki, podkręcone końce; was(l, p, drg, t) rusza nim razem z ustami"""
        rs = np.random.RandomState(9); q = s.C.oko[0]; v = s.C.v; w_ = s.C.warga > .5; zu = v[w_][:, 2].max(); zn = zu + .24 * q; u_ = np.linspace(0, 1, 60); wyg = lambda k: np.convolve(np.r_[[k[0]] * 4, k, [k[-1]] * 4], np.ones(9) / 9, 'valid')
        KX = wyg(np.interp(u_, [0, .2, .45, .7, .85, .95, 1], [.03, .42, 1.15, 1.85, 2.20, 2.24, 2.02]) * q * 1.22); KZ = wyg(np.interp(u_, [0, .2, .45, .7, .85, .95, 1], [.00, -.02, -.34, -.34, .04, .46, .66]) * q * 1.22); tx, tz = np.gradient(KX), np.gradient(KZ); l = np.hypot(tx, tz); tx, tz = tx / l, tz / l; GR = np.interp(u_, [0, .12, .4, .68, .88, 1], [.30, .44, .50, .34, .13, .02]) * q * 1.22
        KY = np.array([s.skoraP(x, zn + z)[0][1] if s.bvh.ray_cast(Vector((x, -1, zn + z)), Vector((0, 1, 0)))[0] else 9 for x, z in zip(KX, KZ)]); KY = np.minimum(KY, 1); KY = np.minimum(KY, KY[:30].max() + .012); KY = np.convolve(np.r_[[KY[0]] * 5, KY, [KY[-1]] * 5], np.ones(11) / 11, 'valid'); G = {0: [], 1: [], 2: []}; kep = rs.uniform(-1, 1, (26, 2))
        for i in range(n):
            sg = 1 if i % 2 else -1; k = rs.randint(26); luz = rs.rand() < .05; u0 = rs.rand() ** 1.2 * .80; u = np.linspace(u0, min(1., u0 + .26 + .26 * rs.rand()), 9); w = np.linspace(0, 1, 9); a = np.clip(rs.uniform(-1, 1) * (1 - .0 * w) + .28 * (kep[k, 0] - 0) * w, -1, 1); a = a - .30 * w * (1 - u) ; a = np.clip(a, -1.15, 1); h = rs.rand() ** .5; I = lambda A: np.interp(u, u_, A); g_ = I(GR); gl = .62 * g_ * np.sqrt(np.maximum(.02, 1 - np.clip(a, -1, 1) ** 2)) * h + luz * .20 * g_ * w; a = a + luz * rs.uniform(-.5, .5) * w ** 2
            G[0 if rs.rand() < .62 else (1 if kep[k, 1] > 0 else 2)].append(np.stack([sg * (I(KX) - I(tz) * a * g_), I(KY) - .0015 - gl * np.linspace(.25, 1, 9) ** .5, zn + I(KZ) + I(tx) * a * g_], -1))
        s.wo = np.array([0, KY[0], zn]) - s.hc; s.wq = q; s.wK = []
        for j, (kl, r) in enumerate(((kol, .00050), ('#f4f2ec', .00046), ('#8f8b84', .00050))): s.wlosyT(f'wasy{j}', np.array(G[j]), r, m_wlos(kl, .35)); d = s.wl[-1]; s.wK.append((d, d['K'].copy()))
    def was(s, l=0., p=0., drg=0., t=0.):
        """podniesienie lewej i prawej połowy (rad), drganie końców; do tego wąs sam pracuje z ustami: unosi się przy otwarciu, stroszy przy „e/i”, zwija przy „o/u”"""
        u = (s.st.get('m') or {}).get('usta') or {}; o, wd, rd, sm = (float(u.get(k, 0)) for k in ('open', 'wide', 'round', 'smile')); pod = .16 * o + .16 * max(0, sm) + .08 * wd; dz = s.wq * (.20 * o + .10 * rd); sz = 1 + .05 * wd + .04 * max(0, sm) - .12 * rd; gr = 1 + .10 * o
        for d, K0 in s.wK:
            K_ = K0 - s.wo; x = np.abs(K_[..., 0]); sg = np.sign(K0[:, :1, 0]); ax = np.clip(x / (2.2 * s.wq), 0, 1); a = np.where(sg > 0, l, p) * ax ** .8 + pod * ax + drg * ax ** 2 * np.sin(t * 34 + sg * 1.1); c, e = np.cos(a), np.sin(a); d['K'] = np.stack([sg * (x * c - K_[..., 2] * e) * sz, K_[..., 1] * gr, (x * e + K_[..., 2] * c) * gr + dz], -1) + s.wo + np.array([0, -1., 0]) * (getattr(s, 'was_y', 0.) * np.clip(x / (1.1 * s.wq), 0, 1))[..., None]
class MariuszK(Mariusz):
    NZ, GL = 'mariuszk', 1.55
    KD = {**K({'nose/nose-volume-incr': 1.2, 'nose/nose-point-up': .8, 'head/head-fat-incr': .9, 'chin/chin-width-incr': .9, 'chin/chin-prominent-incr': .7, 'neck/neck-double-incr': 1.1, 'mouth/mouth-lowerlip-volume-incr': 1., 'forehead/forehead-scale-vert-decr': .9, 'mouth/mouth-scale-horiz-decr': .2}, oba('eyes/eye-scale-incr', 3.0), oba('ears/ear-scale-incr', 1.5), oba('ears/ear-wing-incr', 1.9), oba('cheek/cheek-volume-incr', 1.5))}
    def brwi(s, kol, n=420, dl=.012, wys=.98, **k): super().brwi(kol, int(n * 1.5), dl * 1.25, wys, **k)
