"""Odc. 2 i 3: składak, mama w całej postaci z garnkiem na głowie, kurier, pelargonia, herbatnik, paczka, panna"""
from obsada import *; from sety import *; import obsada as _O
def garnek(rodzic=None, r=1.):
    g = pusty('garnek', rodzic); e = m_zwykly('#3d6fb0', .16, lak=1., szumk=.04); b = m_zwykly('#f1ead8', .25, lak=.8); cz = m_zwykly('#1c1c22', .4)
    toczone('gar', [(1.00, -.02), (1.06, 0), (1.05, .06), (1.03, .10), (1.03, .82), (.98, .93), (.86, .98), (0, 1.0)], e, 56, rodzic=g, sub=1); toczone('rant', [(1.00, -.03), (1.07, -.02), (1.08, .02), (1.05, .04)], cz, 56, rodzic=g); toczone('wew', [(.98, 0), (.96, .8), (0, .9)], b, 40, rodzic=g)
    for q in (-1, 1): rura('ucho', krzywa([(q * 1.02, -.16, .55), (q * 1.24, -.15, .57), (q * 1.24, .15, .57), (q * 1.02, .16, .55)], 20), .05, cz, 12, rodzic=g)
    for i in range(10): a = i * 2 * pi / 10; kula('grosz', 1, b, g, (1.035 * math.cos(a), 1.035 * math.sin(a), .38 + .24 * (i % 2)), (.02 + .08 * abs(math.sin(a)), .02 + .08 * abs(math.cos(a)), .085), 12)
    g.scale = (r,) * 3; return g
class Rower:
    """składak: przód w stronę -y, początek na ziemi pod suportem"""
    def __init__(s, kol='#2f8f8a'):
        g = s.g = pusty('rower', None); m = m_zwykly(kol, .22, lak=.9, szumk=.05); ch = m_zwykly('#d6d8dc', .15, met=1.); gu = m_zwykly('#1b1b1d', .8, bump=.1); sk = m_zwykly('#5a3420', .55, lak=.2); kr = m_tkanina('#c49a5a', 260., .8, .3); s.kola = []
        for y in (.50, -.50):
            k = pusty('kolo', g, (0, y, .27)); a = np.linspace(0, 2 * pi, 65); rura('op', np.stack([0 * a, .245 * np.cos(a), .245 * np.sin(a)], -1), .024, gu, 12, rodzic=k, zam=False, gora=(1, 0, 0)); rura('ob', np.stack([0 * a, .222 * np.cos(a), .222 * np.sin(a)], -1), .009, ch, 8, rodzic=k, zam=False, gora=(1, 0, 0)); kula('pi', .026, ch, k, (0, 0, 0), (1.4, 1, 1) if 0 else (.03, .02, .02), 12) if 0 else rura('pi', [(-.045, 0, 0), (.045, 0, 0)], .018, ch, 10, rodzic=k)
            [rura('sz', [(0, 0, 0), (0, .222 * math.cos(b), .222 * math.sin(b))], .0016, ch, 5, rodzic=k) for b in np.arange(18) * 2 * pi / 18]; rura('blot', krzywa([(0, .275 * math.cos(b), .275 * math.sin(b)) for b in np.linspace(.15 if y < 0 else -.1, 2.9 if y < 0 else 2.7, 9)], 30), .024, m, 10, .35, rodzic=pusty('bl', g, (0, y, .27)), gora=(1, 0, 0)); s.kola.append(k)
        rura('rama', krzywa([(0, .30, .33), (0, .05, .33), (0, -.22, .42), (0, -.36, .66)], 24), .028, m, 14, rodzic=g); rura('podsi', [(0, .20, .30), (0, .27, .60)], .024, m, 12, rodzic=g); rura('sztyca', [(0, .27, .60), (0, .30, .78)], .014, ch, 10, rodzic=g); [rura('wid', krzywa([(q * .02, .22, .34), (q * .045, .40, .29), (q * .045, .50, .27)], 12), .012, m, 8, rodzic=g) for q in (-1, 1)]; [rura('wid2', krzywa([(q * .015, .26, .56), (q * .045, .40, .40), (q * .045, .50, .27)], 12), .009, m, 8, rodzic=g) for q in (-1, 1)]
        k = s.kier = pusty('kier', g, (0, -.38, .60)); rura('mo', [(0, 0, .02), (0, .05, .40)], .017, ch, 12, rodzic=k); [rura('wi', krzywa([(q * .03, .0, .0), (q * .042, -.04, -.14), (q * .045, -.12, -.33)], 12), .012, m, 8, rodzic=k) for q in (-1, 1)]; rura('kr', krzywa([(-.27, .14, .45), (-.22, .06, .45), (-.10, .04, .42), (0, .05, .40), (.10, .04, .42), (.22, .06, .45), (.27, .14, .45)], 36), .011, ch, 10, rodzic=k); [rura('gr', [(q * .255, .115, .45), (q * .285, .19, .45)], .017, gu, 10, rodzic=k) for q in (-1, 1)]; toczone('dzw', [(.028, 0), (.026, .014), (.014, .024), (0, .026)], ch, 20, (.13, .04, .435), k)
        kula('lam', .042, ch, k, (0, -.055, .24), seg=18); kula('lam2', .036, m_swieci('#fff0c0', 14), k, (0, -.075, .24), (1, .6, 1) if 0 else (.036, .022, .036), 14); kosz = pusty('kosz', k, (0, -.19, .22)); [rura('w', np.array([(.15 * math.copysign(abs(math.cos(a)) ** .5, math.cos(a)) * (.82 + .18 * z / .2), .11 * math.copysign(abs(math.sin(a)) ** .5, math.sin(a)) * (.82 + .18 * z / .2), z) for a in np.linspace(0, 2 * pi, 41)]), .008, kr, 6, rodzic=kosz, zam=False) for z in np.linspace(0, .2, 12)]; pudlo('dno', .24, .17, .01, kr, (0, 0, 0), rodzic=kosz)
        for x in (-.05, .05): toczone('mleko', [(0, 0), (.036, 0), (.038, .02), (.038, .15), (.020, .20), (.020, .235), (0, .236)], m_zwykly('#f6f4ee', .12, lak=1.), 20, (x, 0, .01), kosz); toczone('kapsel', [(.022, .232), (.022, .243), (0, .244)], m_zwykly('#d23a34', .3, met=.6), 16, (x, 0, .01), kosz)
        kula('siod', 1, sk, g, (0, .31, .80), (.085, .13, .035), 24); [rura('bag', [(q * .07, .34, .56), (q * .07, .68, .57)], .008, ch, 8, rodzic=g) for q in (-1, 1)]; [rura('bag', [(-.07, y, .565), (.07, y, .565)], .006, ch, 6, rodzic=g) for y in (.42, .52, .62, .68)]; kula('odb', .025, m_swieci('#ff3020', 3), g, (0, .79, .42), seg=12)
        s.korba = pusty('korba', g, (0, .14, .29)); toczone('zeb', [(.0, -.004), (.075, -.004), (.075, .004), (0, .004)], ch, 28, (.05, 0, 0), s.korba, (0, pi / 2, 0)); [rura('ram', [(q * .055, 0, 0), (q * .075, 0, q * .15)], .010, ch, 8, rodzic=s.korba) for q in (-1, 1)]; s.ped = [pudlo('ped', .09, .07, .022, gu, (0, 0, 0), faz=.006, rodzic=g) for _ in range(2)]
    def jedz(s, x, y, rot, dr, kol=0., prz=0., skret=0., pedal=True):
        """dr = przejechana droga (m); przód wg rot; kol = kołysanie"""
        s.g.location = (x, y, .045); s.g.rotation_euler = (0, kol, rot); [setattr(k, 'rotation_euler', (dr / .27, 0, 0)) for k in s.kola]; f = dr * 1.6 if pedal else .6; s.kier.rotation_euler = (0, 0, skret); s.korba.rotation_euler = (f, 0, 0); s.pk = []
        for o, q in zip(s.ped, (-1, 1)): p = V(q * .115, .14 - q * .15 * math.sin(f), .29 + q * .15 * math.cos(f)); o.location = p; s.pk.append(p)
class MamaR:
    """mama w całości: tors + spódnica + nogi w kapciach; na rowerze albo stojąca"""
    def __init__(s, rodzic=None, gar=True):
        s.M = Mama(rodzic); s.M.gl.g; m = m_tkanina('#6b4a7a', 400., .4, .5); s.pon = m_zwykly('#c99b7d', .55); s.kap = m_tkanina('#c0485a', 500., .5, 1.); g = s.M.g; s.sp = siatka('spod', np.zeros((24 * 40, 3)), siec(24, 40, zv=True), m, rodzic=g, sub=1); s.no = [rura('no', np.zeros((24, 3)) + np.arange(24)[:, None] * V(0, 0, -.01), .05, s.pon, 18, rodzic=g) for _ in (0, 1)]; s.ka = []
        for q in (0, 1): k = pusty('ka', g); kula('k', 1, s.kap, k, (0, -.055, .035), (.052, .125, .045), 20); kula('pom', .026, m_zwykly('#f4ead0', 1., mech=1.), k, (0, -.12, .085), seg=12); s.ka.append(k)
        s.gar = garnek(s.M.gl.g, 1.16) if gar else None
        if gar: s.gar.location = (0, .04, .30); s.gar.rotation_euler = (-.10, 0, 0)
    def nogi(s, st, bi, kol_kier=(0, -1, .3), dl=(.40, .38)):
        """st: dwie stopy (lokalnie względem szyi), bi: środek bioder"""
        for i, q in enumerate((-1, 1)):
            H = V(*bi) + V(q * .09, 0, 0); A = V(*st[i]) + V(0, .02, .07); K, A2 = lokiec(H, A, *dl, (q * .25 + kol_kier[0], kol_kier[1], kol_kier[2])); ustaw(s.no[i], np.asarray(_rv(krzywa([H, H + (K - H) * .5, K, K + (A - K) * .5, A], 24), np.interp(np.linspace(0, 1, 24), [0, .5, .8, 1], [.085, .062, .058, .040])))) ; s.ka[i].location = V(*st[i]); s.K = getattr(s, 'K', {}); s.K[i] = K
        # spódnica: od talii nad kolana
        KM = (s.K[0] + s.K[1]) / 2; T = V(0, .01, -.50); f = np.linspace(0, 1, 24)[:, None]; os_ = krzywa([T, V(*bi) + V(0, .01, .02), V(*bi) * .45 + KM * .55, KM + (KM - V(*bi)) * .06], 24); w = np.interp(f[:, 0], [0, .3, .75, 1], [.185, .225, .235, .25]); d = np.interp(f[:, 0], [0, .3, .75, 1], [.155, .185, .15, .14]); TT, N, B = ramki(os_, (1, 0, 0)); a = np.arange(40) * 2 * pi / 40; k = 1 + .05 * f * np.sin(a * 9)[None]; v = os_[:, None] + N[:, None] * (w[:, None] * np.cos(a)[None] * k)[..., None] + B[:, None] * (d[:, None] * np.sin(a)[None] * k)[..., None]; ustaw(s.sp, v.reshape(-1, 3))
    def na_rowerze(s, R, e=0, yaw=0, pitch=-.1, roll=0, pusc=False, **k):
        P = s.M; P.g.parent = R.g; P.g.location = (0, .27, 1.44 + .012 * e); le = .16; P.g.rotation_euler = (le, 0, 0); c, z = math.cos(le), math.sin(le); inv = lambda p: (lambda q: V(q[0], q[1] * c + q[2] * z, -q[1] * z + q[2] * c))(V(*p) - V(0, .27, 1.44 + .012 * e)); P.glowa(yaw=yaw, pitch=pitch, roll=roll, **k)
        for q, x in (('p', -1), ('l', 1)):
            sk = R.kier.rotation_euler[2]; a = V(x * .27, .155, .45); a = V(a[0] * math.cos(sk) - a[1] * math.sin(sk), a[0] * math.sin(sk) + a[1] * math.cos(sk), a[2]) + V(0, -.38, .60)
            if pusc and q == 'p': P.reka(q, (-.42, -.18, .30), 'otwarta', (-.3, -.2, 1), (0, 1, .3), (-1, .3, -.4))
            else: P.reka(q, inv(a + V(0, .055, .045)), 'chwyt', (0, -1, -.35), (0, -.3, 1), (x, .4, -.4))
        s.nogi([inv(p + V(0, .03, .015)) for p in R.pk], inv((0, .31, .90)))
    def stoi(s, x, y, rot, e=0, z0=.045):
        P = s.M; P.g.location = (x, y, 1.42 + z0 + .01 * e); P.g.rotation_euler = (-.04 * e, 0, rot); s.nogi([(-.12, -.02, -1.42), (.12, -.05, -1.42)], (0, .02, -.68), (0, -1, 0), (.35, .335))
def _rv(P, r): return rura_v(P, r, 18)
def pelargonia(rodzic=None):
    g = pusty('pelarg', rodzic); d = m_zwykly('#b8613c', .8, szumk=.15); li = m_zwykly('#3f7a35', .5, szumk=.25); li2 = m_zwykly('#5b9a44', .5, szumk=.2); kw = m_zwykly('#e0304a', .5, szumk=.12); toczone('don', [(0, 0), (.062, 0), (.085, .12), (.095, .12), (.097, .15), (.085, .15), (.08, .13), (0, .13)], d, 32, rodzic=g); rs = np.random.RandomState(4)
    for i in range(46): a = rs.rand() * 6.28; r = .03 + .12 * rs.rand(); z = .17 + .15 * rs.rand(); o = kula('li', 1, li if i % 3 else li2, g, (r * math.cos(a), r * math.sin(a), z), (.038, .038, .005), 10); o.rotation_euler = (rs.uniform(-.7, .7), rs.uniform(-.7, .7), a)
    for i in range(6): a = i * 1.05; c = V(.075 * math.cos(a) * (i > 0), .075 * math.sin(a) * (i > 0), .39 + .05 * hsh(i)); rura('lod', [(c[0] * .4, c[1] * .4, .2), tuple(c)], .004, li, 6, rodzic=g); [kula('kw', .017, kw, g, c + .032 * nrm(rs.randn(3)), seg=8) for _ in range(16)]
    return g
def herbatnik(rodzic=None):
    m = m_zwykly('#d9a659', .8, szumk=.15, bump=.2); g = pusty('herb', rodzic); pudlo('h', .065, .012, .050, m, (0, 0, 0), faz=.004, rodzic=g); [kula('z', .0045, m, g, (x * sx, 0, z * sz), seg=8) for x, z, n in ((1, 1, 0),) for sx in np.linspace(-.033, .033, 9) for sz in (-.026, .026)]; [kula('d', .002, m_zwykly('#8a5a24', .9), g, (x, -.0065, z), seg=6) for x in (-.02, 0, .02) for z in (-.012, .012)]; return g
class Kurier(Mariusz):
    """kurier w pomarańczowej kurtce i czapce z daszkiem (własny, bez marki)"""
    def __init__(s, rodzic=None):
        o = _O.m_tkanina; MAP = {'#2f6f63': '#e0752a', '#24564d': '#8a3f14', '#f0ead8': '#f3efe2', '#c8402f': '#2a3a5a'}; _O.m_tkanina = lambda k, *a, **b: o(MAP.get(k, k), *a, **b); Mariusz.__init__(s, rodzic); _O.m_tkanina = o; g = s.gl; g_ = g.g
        kr = lambda A: np.interp(A, [0, 60, 95, 130, 180], [38, 26, -12, -22, -30]); czepiec(g, None, m_zwykly('#3a2a1c', .75, szumk=.3, bump=.3), .035, kr); cz = m_tkanina('#e0752a', 500., .4, .4); q = toczone('czap', [(1.07, .28), (1.09, .34), (1.05, .62), (.86, .92), (.45, 1.10), (0, 1.14)], cz, 48, rodzic=g_, sub=1); kula('gu', .06, cz, g_, (0, 0, 1.14), seg=10); da = kula('dasz', 1, cz, g_, (0, -1.02, .36), (.74, .62, .035), 32, (.16, 0, 0)); okulary(g, '#22252b', lan=False)
