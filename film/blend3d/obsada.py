from postac import *
def halina_g(r):
    g = Glowa('halina', dict(R=.125, osie=(.90, .92, .98), szczeka=.02, skora='#eab597', policzki=.13, podbrodek=.09, podwojny=.10, wargi=.05, warga='#c8374f', wargas=.95, usta_w=.27, rum=.6, rumien='#e0606a', nos=dict(dl=.25, r=14., bulwa=.12, skrz=.07, el=-9), oczy='#5f8f5a', powieka='#6f9fc4', rzesy=.016, pow_o=.62, oko_r=.25, opad=.06,
        zmarszczki=[([(14, -14), (21, -22), (25, -34)], .035, 1.9), ([(40, 6), (50, 9)], .018, 1.1), ([(40, 2), (51, 0)], .018, 1.1), ([(0, 33), (22, 34)], .014, 1.3), ([(0, 40), (20, 41)], .012, 1.3), ([(20, -44), (22, -56)], .022, 1.7)], plamy=[(-34, -8, 1.6)], brwi=dict(kol='#6e4a3a', n=260, sz=24, gr=.8, dl=.07, luk=6., el=21, r=.0042), uszy=.9), r); return g
def zdzisiek_g(r):
    g = Glowa('zdzisiek', dict(R=.128, osie=(.86, .92, 1.06), szczeka=.10, ciemie=.05, skora='#dfa283', policzki=.09, podbrodek=.12, podwojny=.06, wargi=.035, warga='#b56a58', wargas=.55, usta_w=.27, usta_el=-34, rum=.5, nosr=.7, nos=dict(dl=.36, r=16.5, bulwa=.20, skrz=.10, el=-11), oczy='#6d7f8f', oko_r=.225, pow_o=.34, pow_d=.5, opad=.14, wory=.07,
        zmarszczki=[([(13, -14), (22, -24), (28, -38)], .045, 2.), ([(40, 5), (52, 9)], .025, 1.2), ([(40, 1), (53, -1)], .025, 1.2), ([(0, 31), (26, 33)], .026, 1.4), ([(0, 38), (26, 40)], .024, 1.4), ([(0, 45), (22, 46)], .018, 1.4), ([(13, -8), (28, -12)], .02, 1.4)], plamy=[(24, 50, 3.), (-14, 58, 2.4), (38, 40, 2.)], brwi=dict(kol='#a9a49c', n=620, sz=27, gr=2.4, dl=.17, luk=2.5, el=17, r=.0052), uszy=1.2, zarost=('#9a9490', .28), brak=(2,), zeby='#e2cf9f'), r); g.zrob_wasy('#aca69c', 2200, .24, .40, .125); return g
def mariusz_g(r):
    g = Glowa('mariusz', dict(R=.130, osie=(.92, .93, .98), szczeka=.12, ciemie=.02, skora='#e6a88c', policzki=.12, podbrodek=.10, podwojny=.09, wargi=.045, warga='#b9615a', wargas=.6, usta_w=.29, rum=.6, nosr=.5, nos=dict(dl=.25, r=14.5, bulwa=.14, skrz=.10, el=-9), oczy='#6b4a30', oko_r=.235, pow_o=.5, luk=.08,
        zmarszczki=[([(14, -14), (21, -23)], .02, 1.8), ([(0, 32), (22, 34)], .016, 1.4), ([(3, 14), (4, 22)], .02, 1.)], brwi=dict(kol='#3a281e', n=520, sz=26, gr=1.7, dl=.09, luk=2., el=18, r=.005), uszy=1.25, zarost=('#6f6058', .5), szczecina=('#7d6b62', .45), zloty=(5,)), r); return g
def mama_g(r):
    g = Glowa('mama', dict(R=.124, osie=(.92, .92, .96), szczeka=.08, skora='#e9b092', policzki=.14, podbrodek=.09, podwojny=.13, wargi=.045, warga='#a8524e', wargas=.7, usta_w=.28, rum=.7, nos=dict(dl=.24, r=14., bulwa=.13, skrz=.08, el=-9), oczy='#4d6a86', oko_r=.225, pow_o=.42, rzesy=.009, opad=.1, powieka='#d79a80',
        zmarszczki=[([(14, -14), (22, -24), (26, -36)], .04, 2.), ([(40, 5), (51, 8)], .02, 1.1), ([(0, 33), (22, 34)], .02, 1.3), ([(3, 13), (5, 23)], .03, 1.1)], brwi=dict(kol='#5a4034', n=360, sz=25, gr=1.2, dl=.08, luk=3., el=18), uszy=.9), r); return g
GL = dict(halina=halina_g, zdzisiek=zdzisiek_g, mariusz=mariusz_g, mama=mama_g)

# ================= CAŁE POSTACIE =================
def luk_pow(tab, z):
    t = np.array(tab, float)[::-1]; return [np.interp(z, t[:, 0], t[:, i]) for i in range(1, t.shape[1])]
def tulow_pt(tab, u, z):
    """punkt na tułowiu: u = kąt (0 = +X, -90° = przód), z = wysokość; tab: (z, pół szer., głęb. przód, głęb. tył, przesunięcie y)"""
    W, Fp, Bp, Y = luk_pow(tab, z); c, s = np.cos(u), np.sin(u); e = .82; return np.stack([W * np.sign(c) * np.abs(c) ** e, Y + np.where(s < 0, Fp, Bp) * np.sign(s) * np.abs(s) ** e, z * np.ones_like(c)], -1)
def tulow(n, tab, mat, rodzic, od=0., nz=80, nu=96, kol=None, fald=.0, zmin=None):
    t = krzywa(np.array(tab, float), 60); zz = np.linspace(tab[0][0], zmin or tab[-1][0], nz); u = np.arange(nu + 1) * 2 * pi / nu; Z, U = np.meshgrid(zz, u, indexing='ij'); P = tulow_pt(t, U, Z); N = np.stack([np.cos(U), np.sin(U), 0 * U], -1); f = fald * (np.sin(U * 9 + Z * 14) * .5 + np.sin(U * 5 - Z * 31) * .5) * np.clip((tab[0][0] - Z) * 6, 0, 1); P = P + N * (od + f)[..., None]
    uv = np.stack([U / 2 / pi, (Z - zz[-1]) / (zz[0] - zz[-1])], -1); return siatka(n, P.reshape(-1, 3), [q[::-1] for q in siec(nz, nu + 1)], mat, uv=uv.reshape(-1, 2), rodzic=rodzic, kol=kol)
def mat_wzor(plik, sk, szor=.85): return m_tkanina('#ffffff', 700., .25, .3, plik=plik, sk=sk, szor=szor)
class Postac:
    def __init__(s, n, tab, R, gl, rodzic=None, bark=(.165, .01, -.095), ramie=(.27, .25), skora='#eab597', gr=1., paz=None, szyja=.058, glz=.155, gly=-.025):
        s.n = n; s.g = pusty(n, rodzic); s.tab = tab; s.R = R; s.sz = pusty(n + '_szyja', s.g, (0, 0, -.02)); s.gl = GL[gl](s.sz); s.gl.R = R; s.gl.g.scale = (R,) * 3; s.gl.g.location = (0, gly, glz + .02); s.bark, s.ramie = V(*bark), ramie; s.D = {}; s.skora = skora; s.gr = gr; s.stroje = []
        P = np.array([(0, .012, -.10), (0, .008, -.02), (0, .0, .06), (0, -.004, .11)]); s.szyja = rura(n + '_szy', krzywa(P, 14), np.r_[np.linspace(szyja * 1.35, szyja, 5), np.full(9, szyja)], m_skora(.12), seg=28, rodzic=s.g); a = s.szyja.data.color_attributes.new('kol', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.tile(np.r_[np.array(hexk(skora)[:3]) * .93, 1], (len(s.szyja.data.vertices), 1)).ravel())
        for q, z in (('p', -1), ('l', 1)): s.D[q] = Dlon(n + '_dlon_' + q, skora, gr, paz, strona=z * -1 * -1 if False else (1 if q == 'l' else -1) * -1, rodzic=s.g)
    def rekaw(s, mat, rod, r0=.062, r1=.052, dl=.62, mankiet=None, pas=None, r2=.046): s.rk = dict(mat=mat, rod=rod, r0=r0, r1=r1, dl=dl, r2=r2); s.R_ = {q: siatka(s.n + '_rekaw_' + q, np.zeros((26 * 24, 3)), siec(26, 24, zv=True), mat, uv=np.stack(np.meshgrid(np.linspace(0, 1.3 if rod == 'dlugi' else .6, 26), np.arange(24) / 24, indexing='ij'), -1).reshape(-1, 2), rodzic=s.g) for q in 'pl'}; s.Rg = {q: siatka(s.n + '_goleramie_' + q, np.zeros((14 * 20, 3)), siec(14, 20, zv=True), m_skora(.12), kol=np.tile(np.array(hexk(s.skora)[:3]), (280, 1)), rodzic=s.g) for q in 'pl'} if rod == 'krotki' else {}; s.pas = {q: [siatka('pas', np.zeros((26 * 4, 3)), siec(26, 4), pas, rodzic=s.g) for _ in range(1)] for q in 'pl'} if pas else {}; s.mk = {q: siatka('mank', np.zeros((8 * 24, 3)), siec(8, 24, zv=True), mankiet, rodzic=s.g) for q in 'pl'} if mankiet else {}
    def reka(s, q, n, poza='luz', palce=None, grzbiet=(0, 0, 1), lok=None, w=False):
        """n = nadgarstek (lokalnie), lok = kierunek łokcia"""
        z = -1 if q == 'p' else 1; b = s.bark * V(z, 1, 1); a1, a2 = s.ramie; E, N = lokiec(b, n, a1, a2, lok if lok is not None else (z * .8, .5, -.6)); s.D[q].set(N, E if s.rk['rod'] != 'dlugi' else E + (N - E) * .5, poza, palce, grzbiet, rl=(.030, .043) if s.rk['rod'] != 'dlugi' else (.030, .031)); k = s.rk; w_ = b + V(-z * .085, .0, -.03); s.ost = dict(E=E, N=N)
        if k['rod'] == 'krotki':
            K = b + (E - b) * k['dl']; P = krzywa([w_, b, b + (E - b) * k['dl'] * .5, K], 23); r = np.interp(np.linspace(0, 1, 23), [0, .3, 1], [k['r0'] * .72, k['r0'], k['r1'] * 1.12]) * (1 + .03 * np.sin(np.arange(23) * 1.9)); P = np.vstack([P, K - (K - b) * .02, K - (K - b) * .06, K - (K - b) * .12]); r = np.r_[r, r[-1] * .94, r[-1] * .9, r[-1] * .86]; ustaw(s.R_[q], rura_v(P, r, 24)); g = krzywa([b, b + (E - b) * .5, E], 14); ustaw(s.Rg[q], rura_v(g, np.linspace(.047, .043, 14) * (s.gr * .5 + .5), 20))
        else:
            zz = nrm(N - E); K = N - zz * .025; P = krzywa([w_, b, b + (E - b) * .5, E - nrm(E - b) * .05, E + zz * .05, E + (K - E) * .6, K], 24); f = np.linspace(0, 1, 24); r = np.interp(f, [0, .17, .5, .62, 1], [k['r0'] * .7, k['r0'], k['r1'], k['r1'] * .98, k['r2']]) * (1 + .045 * np.sin(np.arange(24) * 2.1) * np.exp(-((f - .6) / .16) ** 2) + .05 * np.sin(np.arange(24) * 2.6) * np.exp(-((f - .97) / .08) ** 2)); P = np.vstack([P, K - zz * .012, K - zz * .04]); r = np.r_[r, r[-1] * .86, r[-1] * .7]; ustaw(s.R_[q], rura_v(P, r, 24))
            if s.mk: Q = np.array([K + zz * x for x in (-.004, .0, .008, .018, .024, .026, .02, .0)]); ustaw(s.mk[q], rura_v(Q, np.array([.036, .040, .0415, .0415, .040, .036, .032, .031]) * (k['r2'] / .046), 24))
            if s.pas: T, Nn, B = ramki(P); out = nrm(np.tile(V(z, .25, .25), (26, 1)) - (np.tile(V(z, .25, .25), (26, 1)) * T).sum(1)[:, None] * T); si = np.cross(T, out); ustaw(s.pas[q][0], np.stack([P + out * (r * math.cos(a) + .004)[:, None] + si * (r * math.sin(a) * 1.0)[:, None] for a in (-.24, -.08, .08, .24)], 1).reshape(-1, 3))
    def glowa(s, yaw=0, pitch=0, roll=0, dz=0, dy=0, **k): s.sz.rotation_euler = (pitch, roll, yaw); s.sz.location = (0, dy, -.02 + dz); s.gl.set(**k)
    def napowierzchni(s, u, z, od=0.): t = krzywa(np.array(s.tab, float), 60); u = np.atleast_1d(np.array(u, float)); z = np.atleast_1d(np.array(z, float)); return tulow_pt(t, u, z) + np.stack([np.cos(u), np.sin(u), 0 * u], -1) * od

def czepiec(g, kol, mat, od=.02, kraw=None, rodz=None):
    """skóra głowy pod włosami: kierunki powyżej linii włosów"""
    n1, n2 = 40, 90; a = np.linspace(-180, 180, n2); v = []
    for i in range(n1):
        for q in a: e = kraw(abs(q)); el = lerp(e, 90, (i / (n1 - 1)) ** .9); v.append(kier(q, el))
    d = np.array(v); f = np.repeat(np.linspace(0, 1, n1), n2); p = g.ksztalt(d) + d * (od * np.clip(f * 14, .1, 1))[:, None]; return siatka('czepiec', p, siec(n1, n2), mat, rodzic=g.g)
def walki(g, kolw='#a79fb0'):
    """włosy naprawdę nawinięte na wałki"""
    kr = lambda A: np.interp(A, [0, 40, 70, 95, 130, 180], [40, 34, 14, 2, -22, -34]); mt = m_zwykly('#8b8396', .6, szumk=.25, bump=.5, sk=30); czepiec(g, None, mt, .025, kr); K = []; pl = [m_zwykly(q, .32, lak=.4, szumk=.02) for q in ('#f06a9c', '#58b7d8', '#f3a53c', '#8ac66a')]; rs = np.random.RandomState(2)
    U = [(0, 52, 0), (0, 82, 0), (180, 66, 0), (180, 38, 0), (180, 12, 0)]; B = [(z * a, e, z * t) for z in (-1, 1) for a, e, t in ((58, 48, 58), (95, 52, 80), (62, 30, 60), (98, 25, 84), (128, 40, 110), (128, 10, 104), (146, -14, 96))]
    for i, (az, el, t) in enumerate(U + B):
        d = kier(az, el); p = g.ksztalt(d[None])[0]; r = .135 if i < 5 else .115; L = .33 if i < 5 else .24; n = nrm(p); a = V(1, 0, 0) if i < 5 else nrm(np.cross(n, nrm(np.cross(V(1, 0, 0), n)) * math.cos(t * D2R) + V(1, 0, 0) * math.sin(t * D2R))) ; a = nrm(a - (a @ n) * n); b = np.cross(n, a); b = b if b[2] > 0 or i < 5 else -b; c = p + n * (r * .92); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = a, b, n, c
        W = pl[(i * 5 + 1) % 4]; pr = [(r * .80, -L), (r * .97, -L), (r * .99, -L + .03), (r * .93, -L + .04), (r * .93, L - .04), (r * .99, L - .03), (r * .97, L), (r * .80, L), (r * .78, -L)]; o = toczone('walek', pr, W, 28, rodzic=g.g); R0 = Matrix(((0, 0, 1, 0), (0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1))); o.matrix_basis = Matrix(m.tolist()) @ R0
        for q in range(6):  # dziurki przy brzegu
            f = q * pi / 3; [kula('dz', 1, m_zwykly('#3a2430', .6), g.g, c + a * (z * L * .985) + (b * math.cos(f) + n * math.sin(f)) * r * .885, (.012, .012, .012), 8) for z in (-1, 1)]
        for q in range(300):
            x = (rs.rand() * 2 - 1) * L * .74; f0 = -1.75 + rs.randn() * .05; rr = r * (1.03 + .10 * rs.rand() ** 2) + .012 * (1 - (x / (L * .74)) ** 2); s0 = p + a * x * 1.1 - b * (r * (1.15 + .5 * rs.rand())) - n * .02; pts = [s0, s0 * .4 + (c + a * x + rr * (b * math.cos(pi + .5) + n * math.sin(pi + .5))) * .6 + n * .0]
            for h in np.linspace(0, 1, 15): f = pi + .3 - h * 6.6; pts.append(c + a * (x * (1 - .03 * h) + .008 * math.sin(h * 9 + q)) + (rr * (1 - .02 * h)) * (b * math.cos(f) + n * math.sin(f)))
            K.append(krzywa(pts, 26))
    wlosy('wl_walki', np.array(K), .0060, m_wlos(kolw, .3), g.g, zwez=.7)
    L = []  # luźne kosmyki przy czole i karku
    for i in range(70): z = 1 if i % 2 else -1; q = z * (44 + 30 * rs.rand()); e = kr(abs(q)) + 1; d = kier(q, e); p = g.ksztalt(d[None])[0]; l = .16 + .2 * rs.rand(); L.append(krzywa([p, p + d * .05 + V(0, 0, .02), p + d * .09 + V(z * .03, 0, -l * .4), p + d * .05 + V(z * .05 * math.sin(i), -.02, -l)], 12))
    wlosy('kosm', np.array(L), .005, m_wlos(kolw, .3), g.g)
def okulary(g, kol='#7a3b2a', wys=.30, sz=.335, x0=.355, z0=.03, y0=-1.03, grub=.028, lan=True):
    mt = m_zwykly(kol, .18, lak=1., szumk=.35, sk=9); w = np.linspace(0, 2 * pi, 57)[:-1]; ob = []
    for z in (-1, 1):
        e = 2 / 2.9; X = sz * np.sign(np.cos(w)) * np.abs(np.cos(w)) ** e; Z = wys * np.sign(np.sin(w)) * np.abs(np.sin(w)) ** e; Z = Z + .05 * (X / sz) * (Z > 0); P = np.stack([z * (x0 + X), y0 + .16 * ((x0 + X) / .7) ** 2, z0 + Z], -1); rura('opr', np.vstack([P, P[:2]]), grub, mt, 10, rodzic=g.g, gora=(0, 1, 0)); c = P.mean(0); siatka('szklo', np.vstack([[c - V(0, .02, 0)], P]), [(0, i + 1, (i + 1) % 56 + 1) for i in range(56)], m_szyba('#fdf6ee', .05), rodzic=g.g); q = P[np.argmax(P[:, 0] * z)]
        rura('zaus', krzywa([q + V(0, 0, .12), q + V(z * .10, .10, .12), V(z * .93, -.25, .16), V(z * .97, .15, .12)], 16), grub * .8, mt, 8, rodzic=g.g)
        if lan: 
            K = krzywa(s_lan(g, q, z) if lan is not True else [q + V(z * .05, .1, .1), V(z * .98, -.45, -.35), V(z * .92, -.2, -.85), V(z * .75, .35, -1.05), V(z * .3, .7, -1.0)], 44); [kula('kor', .021, m_zwykly('#e6c15a', .25, met=.9), g.g, p, seg=10) for p in K]
    rura('most', krzywa([(-.075, y0 + .01, z0 + .1), (0, y0 - .035, z0 + .14), (.075, y0 + .01, z0 + .1)], 8), grub * .9, mt, 8, rodzic=g.g, gora=(0, 1, 0))
def rant(pp, P, r, mat): return rura('rant', P, r, mat, 10, rodzic=pp.g)
def guzik(pp, p, n, r, mat): o = toczone('guz', [(0, 0), (r * .5, 0), (r * .6, r * .1), (r * .85, r * .25), (r, r * .12), (r, -r * .2), (0, -r * .2)], mat, 20, p, pp.g); o.rotation_euler = Vector(n).to_track_quat('Z', 'Y').to_euler(); return o

TAB_H = [(0, .075, .066, .07, .012), (-.02, .10, .08, .08, .010), (-.045, .145, .092, .095, .008), (-.085, .188, .11, .108, .004), (-.14, .205, .148, .115, 0), (-.21, .208, .20, .116, -.004), (-.28, .205, .205, .115, -.004), (-.36, .198, .165, .112, 0), (-.45, .20, .155, .12, 0), (-.56, .225, .18, .145, 0), (-.75, .25, .20, .17, 0)]
class Halina(Postac):
    def __init__(s, rodzic=None):
        super().__init__('halina', TAB_H, .150, 'halina', rodzic, paz='#d22a4a', gr=.94); w = mat_wzor('podomka.png', (2.9, 1.9)); tulow('podomka', TAB_H, w, s.g, .006, fald=.004); s.rekaw(mat_wzor('podomka.png', (1.9, .75)), 'krotki', .068, .066, .60); r = m_tkanina('#e9577f', 900., .2)
        u = np.linspace(-pi / 2 + .32, 1.5 * pi - .32, 60); K = s.napowierzchni(u, -.018 - .03 * np.clip(-np.sin(u), 0, 1) ** 2, .012)
        # kołnierzyk + listwa z guzikami
        for z in (-1, 1):
            a = np.linspace(0, 1, 26); un = (-pi / 2 + z * (.10 + 2.0 * a)); P0 = s.napowierzchni(un, -.012 - .045 * (1 - a) ** 2, .012); P1 = s.napowierzchni(un, -.045 - .065 * np.cos(a * 1.4) ** 1.5, .016); G = np.stack([P0 * (1 - q) + P1 * q + np.stack([np.cos(un), np.sin(un), 0 * un], -1) * .012 * math.sin(q * pi) for q in np.linspace(0, 1, 7)], 1); o = siatka('koln', G.reshape(-1, 3), siec(26, 7), r, rodzic=s.g); m = o.modifiers.new('g', 'SOLIDIFY'); m.thickness = .004
        zz = np.linspace(-.07, -.7, 50); L = [s.napowierzchni(np.full(50, -pi / 2 + q), zz, .0095) for q in (-.085, -.03, .03, .085)]; siatka('listwa', np.stack(L, 1).reshape(-1, 3), siec(50, 4), w, uv=np.stack(np.meshgrid(np.linspace(0, 1, 50), np.linspace(0, .06, 4), indexing='ij'), -1).reshape(-1, 2), rodzic=s.g)
        for z in (-.115, -.19, -.265, -.34, -.42): p = s.napowierzchni(-pi / 2, z, .012)[0]; q = s.napowierzchni(-pi / 2, z - .01, .012)[0] - p; guzik(s, p, np.cross(V(1, 0, 0), q) * (1 if np.cross(V(1, 0, 0), q)[1] < 0 else -1), .0125, m_zwykly('#f4efe2', .25, lak=.8))
        walki(s.gl); okulary(s.gl)
        for z in (-1, 1): d = kier(z * 88, -17); p = s.gl.ksztalt(d[None])[0]; kula('kolcz', .045, m_zwykly('#e6c15a', .2, met=1.), s.gl.g, p + V(z * .06, 0, -.10), seg=16)
TAB_Z = [(0, .072, .064, .07, .012), (-.02, .09, .075, .08, .010), (-.045, .15, .088, .095, .008), (-.085, .20, .105, .11, .004), (-.14, .212, .125, .118, 0), (-.21, .208, .140, .118, 0), (-.29, .20, .155, .114, 0), (-.37, .202, .185, .116, 0), (-.45, .208, .205, .12, 0), (-.53, .205, .19, .125, 0), (-.62, .195, .15, .13, 0)]
class Zdzisiek(Postac):
    def __init__(s, rodzic=None, spodnie=True):
        super().__init__('zdzisiek', TAB_Z, .150, 'zdzisiek', rodzic, skora='#dfa283', gr=1.08, bark=(.178, .01, -.092), ramie=(.29, .26), glz=.165); k = np.tile(np.array(hexk('#dfa283')[:3]), (80 * 97, 1)); tulow('cialo', TAB_Z, m_skora(.12), s.g, 0, kol=k)
        m = M('podk'); t = m.obraz('podkoszulek.png'); n = m.szum(14, 3, dist=.5); m.pb(kol=t.outputs[0], alfa=t.outputs[1], szor=.9, mech=.3, norm=m.bump(t.outputs[0], .35, .003, m.bump(n, .4, .015))); tulow('podkoszulek', TAB_Z, m.m, s.g, .007, fald=.003); s.rk = dict(rod='goly'); szl = m_tkanina('#7d2b2b', 1200., .3)
        for z in (-1, 1):  # szelki
            for f, (a0, a1) in ((-1, (.62, .50)), (1, (.55, .2))):
                zz = np.linspace(-.062, -.56, 44); uu = f * pi / 2 + z * -f * np.linspace(a0, a1, 44) * -1 * (1 if f < 0 else 1); w = .10; L = [s.napowierzchni(uu + q, zz, .0125) for q in (-w, -w * .5, w * .5, w)]; o = siatka('szelka', np.stack(L, 1).reshape(-1, 3), siec(44, 4), szl, rodzic=s.g); o.modifiers.new('g', 'SOLIDIFY').thickness = .003
                if f < 0: p = s.napowierzchni(uu[24], zz[24], .017)[0]; b = pudlo('klamra', .040, .006, .026, m_zwykly('#c9b178', .3, met=.9), p, (.15, 0, z * .5), .003, s.g)
        if spodnie: tulow('spodnie', [(-.50, .212, .205, .13, 0), (-.56, .212, .20, .135, 0), (-.66, .205, .16, .14, 0)], m_tkanina('#4d4a45', 700., .4), s.g, .012)
        rs = np.random.RandomState(4); L = []
        for i in range(260): u = -pi / 2 + rs.randn() * .15; z = -.135 + .022 * rs.randn(); p = s.napowierzchni(u, z, 0)[0]; h = V(rs.randn() * .014, -.018, rs.randn() * .012 - .004); L.append([p, p + h * .6, p + h * 1.1 + V(0, .004, -.006)])
        wlosy('klata', np.array(L), .0006, m_wlos('#b5b0a6'), s.g); g = s.gl; L = []
        for i in range(2600):  # wianuszek włosów
            z = 1 if i % 2 else -1; a = 68 + 112 * rs.rand(); e = np.interp(a, [66, 90, 130, 180], [12, 30, 34, 32]) * rs.rand() - np.interp(a, [66, 100, 180], [4, 14, 34]) * rs.rand(); d = kier(z * a, e); p = g.ksztalt(d[None])[0]; h = nrm(V(z * .15, .8, -.45) + rs.randn(3) * .16); q = .10 + .10 * rs.rand(); L.append([p - d * .01, p + d * .045 + h * q * .5, p + d * .04 + h * q])
        for i in range(26): x = rs.randn() * .25; d = kier(x * 60, 80 + rs.randn() * 5); p = g.ksztalt(d[None])[0]; L.append([p, p + V(.10, .05, .10), p + V(.26, .12 + rs.randn() * .05, .09)])
        wlosy('wianek', np.array(L), .0052, m_wlos('#b8b2a8'), g.g)
    def reka(s, q, n, poza='luz', palce=None, grzbiet=(0, 0, 1), lok=None):
        z = -1 if q == 'p' else 1; b = s.bark * V(z, 1, 1); a1, a2 = s.ramie; E, N = lokiec(b, n, a1, a2, lok if lok is not None else (z * .8, .5, -.6)); s.D[q].set(N, E, poza, palce, grzbiet, rl=(.031, .044)); s.ost = dict(E=E, N=N)
        if not hasattr(s, 'Rg'): s.Rg = {k: siatka('zd_ramie_' + k, np.zeros((18 * 22, 3)), siec(18, 22, zv=True), m_skora(.12), kol=np.tile(np.array(hexk(s.skora)[:3]), (396, 1)), rodzic=s.g) for k in 'pl'}
        f = np.linspace(0, 1, 18); P = krzywa([b + V(-z * .06, 0, .0), b + V(-z * .01, 0, -.002), b + (E - b) * .5, E], 18); ustaw(s.Rg[q], rura_v(P, np.interp(f, [0, .12, .3, .6, 1], [.055, .068, .066, .056, .046]), 22))
TAB_M = [(0, .078, .070, .075, .010), (-.02, .10, .085, .09, .010), (-.045, .16, .10, .10, .008), (-.085, .215, .12, .118, .004), (-.14, .232, .15, .125, 0), (-.21, .230, .165, .125, 0), (-.30, .225, .19, .125, 0), (-.39, .228, .215, .13, 0), (-.47, .235, .22, .14, 0), (-.54, .232, .20, .15, 0), (-.60, .225, .175, .15, 0)]
class Mariusz(Postac):
    def __init__(s, rodzic=None):
        super().__init__('mariusz', TAB_M, .152, 'mariusz', rodzic, skora='#e6a88c', gr=1.1, bark=(.19, .005, -.10), ramie=(.29, .26), szyja=.070, glz=.165); dr = m_tkanina('#2f6f63', 500., .25, .6, szor=.55); bi = m_tkanina('#f0ead8', 500., .2, .4, szor=.6); cz = m_tkanina('#c8402f', 500., .2, .4, szor=.6); tulow('dres', TAB_M, dr, s.g, .010, fald=.007); s.rekaw(dr, 'dlugi', .076, .066, mankiet=m_tkanina('#24564d', 1500., .5), pas=bi, r2=.050)
        # jasny pas na klatce, zamek, stójka, ściągacz
        for z0, z1, m in ((-.165, -.205, bi), (-.209, -.225, cz)): zz = np.linspace(z0, z1, 6); u = np.linspace(0, 2 * pi, 97); siatka('pas', np.stack([s.napowierzchni(u, np.full(97, z), .0175) for z in zz], 0).reshape(-1, 3), [q[::-1] for q in siec(6, 97)], m, rodzic=s.g)
        u = np.linspace(-pi / 2 + .10, 1.5 * pi - .10, 60); K = np.stack([s.napowierzchni(u, np.full(60, -.015), .004 + .006 * q) + V(0, 0, 1) * (.055 * q)[None] if False else s.napowierzchni(u, np.full(60, -.015), .006 + .010 * q) + V(0, 0, .058 * q) for q in np.linspace(0, 1, 6)], 0); o = siatka('stojka', K.reshape(-1, 3), [q[::-1] for q in siec(6, 60)], dr, rodzic=s.g); o.modifiers.new('g', 'SOLIDIFY').thickness = .008
        zz = np.linspace(-.02, -.58, 60); rura('zamek', s.napowierzchni(np.full(60, -pi / 2), zz, .0165), .0045, m_zwykly('#d8d4c8', .3, met=.8), 8, rodzic=s.g); pudlo('suwak', .010, .006, .026, m_zwykly('#e6e2d6', .25, met=.9), s.napowierzchni(-pi / 2, -.075, .024)[0], (.2, 0, 0), .002, s.g); tulow('sciagacz', [(-.575, .228, .19, .15, 0), (-.60, .222, .18, .146, 0), (-.63, .218, .175, .142, 0)], m_tkanina('#24564d', 1500., .5), s.g, .014, nz=8)
        s.nogi_m = dr; s.N = {}; s.but = {}; bu = m_zwykly('#e9e4d8', .45, bump=.1); pod = m_zwykly('#b9b2a2', .7)
        tulow('biodra', [(-.56, .215, .175, .15, 0), (-.66, .222, .165, .165, .01), (-.76, .205, .13, .15, .01), (-.80, .15, .09, .10, .01)], dr, s.g, .006, nz=24)
        for q in 'pl':
            s.N[q] = siatka('noga_' + q, np.zeros((30 * 26, 3)), siec(30, 26, zv=True), dr, rodzic=s.g); s.N[q + 'p'] = siatka('lampas_' + q, np.zeros((30 * 4, 3)), siec(30, 4), bi, rodzic=s.g); b = s.but[q] = pusty('but_' + q, s.g); x = np.linspace(0, 1, 26); pr = np.interp(x, [0, .1, .35, .6, .85, 1], [.028, .040, .042, .046, .040, .012]); hh = np.interp(x, [0, .08, .3, .45, .75, 1], [.055, .085, .088, .062, .046, .018]); w = np.linspace(0, 2 * pi, 25)[:-1]; v = np.stack([pr[:, None] * np.cos(w), np.repeat((.085 - x * .285)[:, None], 24, 1), .018 + hh[:, None] * (.5 + .5 * np.sin(w)) ** .8], -1); siatka('but', v.reshape(-1, 3), siec(26, 24, zv=True) + [tuple(range(24)), tuple(range(25 * 24, 26 * 24))[::-1]], bu, rodzic=b, sub=1)
            v2 = np.stack([(pr[:, None] + .006) * np.cos(w), np.repeat((.088 - x * .292)[:, None], 24, 1), np.tile(np.clip(.014 + .016 * np.sin(w) * 2, 0, .028), (26, 1))], -1); siatka('pod', v2.reshape(-1, 3), siec(26, 24, zv=True) + [tuple(range(24)), tuple(range(25 * 24, 26 * 24))[::-1]], pod, rodzic=b); [rura('szn', krzywa([(-.032, y, h - .012), (0, y, h + .006), (.032, y, h - .012)], 8), .004, cz, 6, rodzic=b) for y, h in ((-.03, .092), (-.055, .080), (-.08, .071))]
        s.nogi()
    def nogi(s, p=(-.115, 0, 0), l=(.115, 0, 0), wys=1.50, ap=0., al=0.):
        """stopy na ziemi: pozycje (x, y, wysokość nad ziemią); wys = wysokość podstawy szyi nad ziemią"""
        for q, st, z, a in (('p', p, -1, ap), ('l', l, 1, al)):
            H = V(z * .10, .01, -.72); A = V(st[0], st[1] + .02, st[2] - wys + .10); K, A2 = lokiec(H, A, .37, .37, (z * .25, -1, .1)); P = krzywa([H + V(0, 0, .05), H + (K - H) * .5, K, K + (A - K) * .5, A - V(0, 0, .025)], 28); f = np.linspace(0, 1, 28); r = np.interp(f, [0, .3, .5, .85, 1], [.108, .092, .076, .066, .070]) * (1 + .05 * np.sin(np.arange(28) * 2.3) * np.exp(-((f - .97) / .13) ** 2) + .03 * np.sin(np.arange(28) * 2) * np.exp(-((f - .5) / .1) ** 2)); P = np.vstack([P, P[-1] + V(0, 0, .01), P[-1] + V(0, 0, .03)]); r = np.r_[r, .058, .045]; ustaw(s.N[q], rura_v(P, r, 26, gora=(0, 1, 0))); T, _, _ = ramki(P, (0, 1, 0)); o = np.tile(V(z, 0, 0), (30, 1)); o = nrm(o - (o * T).sum(1)[:, None] * T); si = np.cross(T, o); ustaw(s.N[q + 'p'], np.stack([P + o * (r * math.cos(e) + .004)[:, None] + si * (r * math.sin(e))[:, None] for e in (-.24, -.08, .08, .24)], 1).reshape(-1, 3)); s.but[q].location = (st[0], st[1], st[2] - wys); s.but[q].rotation_euler = (a, 0, z * .22)
class Mama(Postac):
    def __init__(s, rodzic=None):
        super().__init__('mama', TAB_H, .148, 'mama', rodzic, skora='#e9b092', gr=.98); tulow('bluzka', TAB_H, mat_wzor('mama_blu.png', (2.9, 1.9)), s.g, .006, fald=.004); s.rekaw(m_tkanina('#d8b27a', 260., .9, .8), 'dlugi', .072, .062, mankiet=m_tkanina('#c79f66', 1500., .8), r2=.05); mt = m_tkanina('#d8b27a', 260., .9, .8)
        for z in (-1, 1): a = np.linspace(.42, pi - .05, 40); zz = np.linspace(-.014, -.74, 60); Z, U = np.meshgrid(zz, -pi / 2 + z * a, indexing='ij'); P = s.napowierzchni(U.ravel() , Z.ravel(), .016); o = siatka('sweter', P, [q if z > 0 else q[::-1] for q in siec(60, 40)], mt, rodzic=s.g); o.modifiers.new('g', 'SOLIDIFY').thickness = .008
        g = s.gl; kr = lambda A: np.interp(A, [0, 40, 70, 95, 130, 180], [45, 33, 12, -8, -30, -40]); czepiec(g, None, m_zwykly('#6b5648', .7, szumk=.3), .03, kr); rs = np.random.RandomState(6); L = []
        for i in range(2400):  # trwała: sprężynki
            a = rs.uniform(-180, 180); e0 = kr(abs(a)); e = math.asin(rs.uniform(math.sin((e0 - 3 + 7 * math.sin(a * .21) * math.sin(a * .083)) * D2R), 1)) / D2R; d = kier(a, e); p = g.ksztalt(d[None])[0]; u1 = nrm(np.cross(d, V(.3, .2, 1))); u2 = np.cross(d, u1); r = .035 + .02 * rs.rand(); f = np.linspace(0, 1, 16); fz = rs.rand() * 6; h = .13 + .07 * rs.rand(); L.append(p + d * (h * np.sin(f * 2.2))[:, None] + (u1 * (np.cos(f * 13 + fz) * r)[:, None] + u2 * (np.sin(f * 13 + fz) * r)[:, None]) * np.minimum(1, f * 4)[:, None] + V(0, 0, -.05) * (f ** 2)[:, None])
        wlosy('trwala', np.array(L), .0068, m_wlos('#8a7060', .35), g.g, zwez=.6)
