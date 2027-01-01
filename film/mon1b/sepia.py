"""Przebitki „kiedyś to było”: pudełko po zapałkach, jedna zapałka, obiad z zapachu, droga do szkoły, zamarznięte słowo, złodziej z kocem."""
from ujecia_b import *; from rodzina import *; TX_ = TB + '/tex/'; SEP = dict(sepia=1, pelne=1)
def sc(n):
    def d(f):
        def g():
            KOPIE.clear(); a, R_, o = f()
            def b(t): a(t); KOPIE and odswiez_kopie()
            return b, R_, o
        U[n] = (*CZ[n], g); return f
    return d
def izba(okno=True, sila=1.):
    """drewniana izba: ściana z bali, nocne okno, świeca"""
    tlo('#20304e', '#3a3040', .35); plaszcz('sc', [(-4, 1.7, -1), (4, 1.7, -1), (4, 1.7, 4), (-4, 1.7, 4)], m_obraz(TX_ + 'deski.png', .9, bump=.6), uv=((0, 0), (3.2, 0), (3.2, 2), (0, 2)))
    if okno: x = 1.15; plaszcz('no', [(x - .42, 1.66, 1.75), (x + .42, 1.66, 1.75), (x + .42, 1.66, 2.75), (x - .42, 1.66, 2.75)], m_swieci('#4a6ea8', .35)); r = lakier('#cdbb96'); [pudlo('r', a, .07, c, r, (x + dx, 1.64, 2.25 + dz), faz=.01) for a, c, dx, dz in ((.08, 1.16, -.46, 0), (.08, 1.16, .46, 0), (1.0, .08, 0, .54), (1.0, .08, 0, -.54), (.045, 1.0, 0, 0), (.9, .045, 0, .12))]
    lampa('AREA', (-1.9, -2.2, 3.1), 85 * sila, '#ffd9a0', .8, (0, .2, .7)); lampa('AREA', (2.2, -1.0, 2.6), 34 * sila, '#8fb0ff', .9, (0, .3, .6)); lampa('AREA', (0, 1.2, 3.0), 22 * sila, '#ffe0b0', .6, (0, .2, .7))
def swieca(x, y, z, sk=1.):
    g = pusty('sw', None, (x, y, z)); g.scale = (sk,) * 3; toczone('wosk', [(0, 0), (.05, 0), (.05, .28), (.042, .30), (0, .285)], m_zwykly('#efe2c0', .4, lak=.4), 28, rodzic=g); toczone('spod', [(0, 0), (.11, .0), (.12, .02), (.06, .012), (0, .012)], m_zwykly('#8d8f92', .35, met=.8), 32, rodzic=g); o = toczone('plom', [(0, 0), (.014, .015), (.016, .035), (.006, .075), (0, .09)], m_swieci('#ffb347', 14), 18, (0, 0, .31), g); l = lampa('POINT', (x, y - .05, z + .42 * sk), 14 * sk, '#ffb050', .06); return lambda t: (setattr(o, 'scale', (1, 1, 1 + .16 * math.sin(t * 17) + .1 * math.sin(t * 29))), setattr(l.data if hasattr(l, 'data') else l, 'energy', 14 * sk * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 23))))
def tylko_glowa(P, ubr=False):
    """w łóżku: wszystko poniżej szyi schowane pod kołdrą"""
    for o in P.g.children_recursive:
        q = o.parent
        while q and q != P.gw: q = q.parent
        if q is None and o.type != 'EMPTY' and '_cialo' not in o.name and not o.name.startswith('jez'): o.hide_render = True
    def szyja(v):   # poniżej brody zostaje sama szyja (walec), reszta ciała schowana w niej
        d_ = v[:, :2] - np.array([0, .03]); r_ = np.maximum(1e-6, np.hypot(d_[:, 0], d_[:, 1])); q_ = np.clip((-.045 - v[:, 2]) / .03, 0, 1); f_ = 1 + (np.minimum(1, .052 / r_) - 1) * q_; w_ = v.copy(); w_[:, :2] = np.array([0, .03]) + d_ * f_[:, None]; w_[:, 2] = np.maximum(w_[:, 2], -.19); return w_
    P.klamp = szyja; P.DOMK = 1.16 if P.__class__.__name__ == "Dziecko" else 1.04
def rodzinka(sen=True):
    m, o, d, c = MamaK_(), Tata(), Dziecko(), Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1); czapka_nocna(o.gl, '#d8d2c0', '#48607a'); czapka_nocna(d.gl, '#e6dcc4', '#9a3a34'); czapka_nocna(c.gl, '#cfd8c8', '#50704c', opad=(-.55, .3, -.1)); return m, o, d, c
class Soltys(ZdzisiekK):
    NZ, GL = 'soltys', 1.80
    def brwi(s, kol, *a, **k): super().brwi('#16110e', *a, **k)
    def wasy_(s, kol='', n=4200): super().wasy_('#1b1512', n)
    def wianek(s, kol=''): super().wianek('#1b1512')
class MamaK_(Mama):
    def trwala(s, kol='#6d5444'): super().trwala(kol)
def spi(P, t, f=0., yaw=0, pitch=0, roll=0, mr=1.18, **k): e = max(0, math.sin(t * 3.1 + f)); P.glowa(yaw=yaw, pitch=pitch + .03 * e, roll=roll, mrug=mr, usta=dict(open=.10 + .40 * e, round=.5 * (1 - e)), **k)
def noga(P, kol=None):
    """podudzie ze stopą wycięte z tej samej postaci; początek w kolanie, stopa w +Z"""
    C = P.C; w = C_sum(C, C.W, [b for b in C.B if b.endswith('.R') and any(x in b for x in ('lowerleg', 'foot', 'toe'))]); F, FT = C.sciany(); q = (w[F] > .5).all(1); k, s_ = C.jo['lowerleg01.R'], C.jo['foot.R']; R_ = zz(s_ - k, V(0, 0, 1)); v = (C.v - k) @ R_.T; g = pusty('noga'); obiekt('noga', v, F[q], FT[q], C.d['T'], P.mat, g, 2); return g, np.linalg.norm(s_ - k)
def koldra(X0, X1, Y0, Y1, z0, B, nx=90, ny=60, h=.13):
    """kołdra z wybrzuszeniami nad śpiącymi; f(t) oddycha"""
    gx, gy = np.meshgrid(np.linspace(X0, X1, nx), np.linspace(Y0, Y1, ny), indexing='ij'); m = m_obraz(TX_ + 'koldra.png', .95, bump=.3); uv = np.stack([(gx - X0) / (X1 - X0), (gy - Y0) / (Y1 - Y0)], -1).reshape(-1, 2); rs = np.random.RandomState(2); fz = rs.rand(8) * 6; o = siatka('koldra', np.stack([gx, gy, gx * 0], -1).reshape(-1, 3), siec(nx, ny), m, uv=uv, sub=1); o.modifiers.new('g', 'SOLIDIFY').thickness = .03
    def f(t):
        z = z0 + .012 * np.sin(gx * 23 + fz[0]) * np.sin(gy * 15 + fz[1]) + .010 * np.sin(gx * 9 + gy * 27 + fz[2])
        for i, (x, y0, y1) in enumerate(B): z = z + (h + .035 * math.sin(t * 3.1 + i * 1.1)) * np.exp(-((gx - x) / .17) ** 2) * np.clip((gy - y0) / .2, 0, 1) * np.clip((y1 - gy) / .15 + .55, 0, 1)
        e = np.minimum(np.minimum(gx - X0, X1 - gx), .12) / .12; z = z - .10 * (1 - np.clip(e, 0, 1)) ** 2; ustaw(o, np.stack([gx, gy, z], -1).reshape(-1, 3))
    return f
def lezy(P, x, y, z, sk=1., rol=0., dl=True):
    """leży na plecach: głowa w głąb kadru (+Y), twarz do góry, nogi wyprostowane, dłonie na brzuchu"""
    P.g.location = (x, y, z); P.g.rotation_euler = (-pi / 2 + .10, rol, 0); P.g.scale = (sk,) * 3
    if dl: [P.reka(q, (s_ * .05, -.20, -.36 if P.C.jo['foot.L'][2] > -1.2 else -.52), 'luz', (-s_, -.1, -.2), (0, -1, 0), (s_, .2, -.2)) for q, s_ in (('p', -1), ('l', 1))]
def poduszka(x, y, z, w=.44): return pudlo('pod', w, .34, .13, m_ubr('#e9e2d0', fald=.6), (x, y, z), (.12, 0, 0), faz=.055, seg=5)
def przykrycie(X0, X1, Y0, Y1, zf, mat, uvs=(1, .5), nx=110, ny=46):
    """koc na leżących: zf(x, v) = wysokość; brzegi miękko opadają; f(t) oddycha"""
    gx, v = np.meshgrid(np.linspace(X0, X1, nx), np.linspace(0, 1, ny), indexing='ij'); o = siatka('koc', np.stack([gx, v, gx * 0], -1).reshape(-1, 3), siec(nx, ny), mat, uv=np.stack([(gx - X0) / (X1 - X0) * uvs[0], v * uvs[1]], -1).reshape(-1, 2), sub=1); o.modifiers.new('g', 'SOLIDIFY').thickness = .022
    def f(t): e = np.clip(np.minimum(gx - X0, X1 - gx) / .10, 0, 1); w = np.clip(np.minimum(v, 1 - v) / .10, 0, 1); z = zf(gx, v, t) + .008 * np.sin(gx * 31 + v * 7) * np.sin(v * 17) - .09 * (1 - e) ** 2 - .05 * (1 - w) ** 2; ustaw(o, np.stack([gx, Y1 + (Y0 - Y1) * v + .012 * np.sin(gx * 17), z], -1).reshape(-1, 3))
    return f
@sc('P05s')
def _():
    izba(); k = m_zwykly('#a98a5c', .85, szumk=.2, sk=12, bump=.3); W, D1 = 1.34, 1.35; pudlo('stol', 9, 7, .2, m_obraz(TX_ + 'deski.png', .6), (0, 0, -.1)); pudlo('dno', 2 * W, 3.0, .05, k, (0, -.10, .05), faz=.01); [pudlo('bok', .05, 3.0, .52, k, (q * W, -.10, .28), faz=.012) for q in (-1, 1)]; pudlo('tyl', 2 * W, .05, .52, k, (0, D1 + .05, .28), faz=.012)
    et = m_obraz(TX_ + 'etykieta.png', .7); dr = m_zwykly('#5a2a20', 1., szumk=.5, sk=120, bump=.6); y0, y1 = -1.95, -.62; plaszcz('etg', [(-W - .06, y0, .62), (W + .06, y0, .62), (W + .06, y1, .62), (-W - .06, y1, .62)], et).modifiers.new('g', 'SOLIDIFY').thickness = .03; [pudlo('drs', .03, y1 - y0, .58, dr, (q * (W + .065), (y0 + y1) / 2, .32), faz=.004) for q in (-1, 1)]; pudlo('spd', 2 * W + .1, y1 - y0, .03, k, (0, (y0 + y1) / 2, .015), faz=0)
    m, o, d, c = rodzinka(); [tylko_glowa(P) for P in (m, o, d, c)]; X = [-1.02, -.51, 0, .51, 1.02]; R0 = [(o, X[0]), (d, X[1]), (m, X[2]), (c, X[3]), (d, X[4])]; R1 = [(c, X[0] + .1), (d, X[1] + .03), (c, X[2] + .02), (d, X[3] - .02), (c, X[4] - .1)]; uz = set(); L = []; mpod = m_ubr('#e9e2d0', fald=.5); [pudlo('pod', 2.55, .40, .18, mpod, (0, y, z), (.22, 0, 0), faz=.08, seg=5) for y, z in ((1.14, .50), (.44, .38))]
    for P, x, y, z in [(P, x, .92, .66) for P, x in R0] + [(P, x, .20, .50) for P, x in R1]:
        if id(P) not in uz: uz.add(id(P)); P.g.location = (x, y, z); P.g.rotation_euler = (-1.02, 0, 0); P.g.scale = (1.28,) * 3; L.append((P.g, x, y, z, None)); spi(P, 0)
        else: L.append((None, x, y, z, P))
    L = [(g or kopia(P, (x, y, z), (-1.02, 0, 0), 1.28), x, y, z) for g, x, y, z, P in L]; kd = koldra(-W + .03, W - .03, -1.0, .34, .42, [(x + (.1 if x < 0 else -.1), -.9, .5) for x in X]); kd2 = koldra(-W + .04, W - .04, .60, .96, .60, [(x, .5, 1.1) for x in X], ny=16, h=.10); ng, l = noga(d); ng.scale = (1.35,) * 3; sw = swieca(-1.75, .6, 0, 2.6); mu = lampa('SPOT', (-.8, -4.2, 3.4), 190, '#ffe2b4', .3, (0, .3, .4), kat=.7)
    kamera((.14, -3.55, 4.25), (0, .0, .62), 42, (0, .5, .5), 5.6); a0, b0 = CZ['P05s']
    def a(t):
        u = t - a0; [spi(P, t, i * 1.7, mr=1.18) for i, P in enumerate((m, o, d, c))]; o.was(.25 * math.sin(t * 3.1), .25 * math.sin(t * 3.1 + .4), .02, t); r = .55 * math.sin(clamp((u - .7) / .35) * pi / 2) - 1.0 * gladko((u - 1.45) / .35)
        for i, (g, x, y, z) in enumerate(L): q = clamp(r + .12 * math.sin(i * 3)) if 0 else r + .10 * math.sin(i * 2.7); g.location = (x + .05 * r, y, z + .02 * abs(math.sin(t * 9 + i)) * (abs(r) > .05)); g.rotation_euler = (-1.02, q * .32, q * .55)
        kd(t); kd2(t); ng.location = (.72, -1.0, -5); ng.rotation_euler = (1.18 + .10 * math.sin(t * 7), .25 * math.sin(t * 5), .15 + .2 * math.sin(t * 6)); sw(t)
    return a, [], dict(ruch=(1.0, 1.08), **SEP)
@sc('P06t')
def _():
    # sołtys: to samo pudełko, a w nim jedna osoba, złota szlafmyca i mrugnięcie do widza
    izba(); k = m_zwykly('#a98a5c', .85, szumk=.2, sk=12, bump=.3); W, D1 = 1.34, 1.35; pudlo('stol', 9, 7, .2, m_obraz(TX_ + 'deski.png', .6), (0, 0, -.1)); pudlo('dno', 2 * W, 3.0, .05, k, (0, -.10, .05), faz=.01); [pudlo('bok', .05, 3.0, .52, k, (q * W, -.10, .28), faz=.012) for q in (-1, 1)]; pudlo('tyl', 2 * W, .05, .52, k, (0, D1 + .05, .28), faz=.012)
    et = m_obraz(TX_ + 'etykieta1.png', .7); dr = m_zwykly('#5a2a20', 1., szumk=.5, sk=120, bump=.6); y0, y1 = -1.95, -.62; plaszcz('etg', [(-W - .06, y0, .62), (W + .06, y0, .62), (W + .06, y1, .62), (-W - .06, y1, .62)], et).modifiers.new('g', 'SOLIDIFY').thickness = .03; [pudlo('drs', .03, y1 - y0, .58, dr, (q * (W + .065), (y0 + y1) / 2, .32), faz=.004) for q in (-1, 1)]; pudlo('spd', 2 * W + .1, y1 - y0, .03, k, (0, (y0 + y1) / 2, .015), faz=0)
    o = Soltys(); czapka_nocna(o.gl, '#d9a520', '#b3261c'); tylko_glowa(o)
    o.g.scale = (1.75,) * 3; mpod = m_ubr('#e9e2d0', fald=.5); [pudlo('pod', w_, .5, .2, mpod, (x, y, z), (.25, 0, r_), faz=.09, seg=5) for w_, x, y, z, r_ in ((1.5, 0, 1.05, .46, 0), (.8, -.72, .98, .58, .16), (.8, .72, .98, .58, -.16), (.95, 0, .86, .62, 0))]
    kd = koldra(-W + .03, W - .03, -1.0, .53, .50, [(-.17, .15, .9), (.17, .15, .9), (-.06, -.5, .9), (.06, -.5, .9)], h=.13); sw = swieca(-1.75, .6, 0, 2.6); lampa('SPOT', (-.8, -4.2, 3.4), 210, '#ffe2b4', .3, (0, .3, .8))
    kamera((.14, -3.35, 3.75), (0, .13, .64), 40.5, (0, .5, .7), 5.6); a0, b0 = CZ['P06t']
    def a(t):
        u = t - a0; q = (t - a0) / (b0 - a0); t -= 19 / 24; L_ = .22 * math.sin(u * 2.6); o.g.location = (.10 * L_, .44, .74); o.g.rotation_euler = (-1.0, .16 * L_, .5 * L_); w_ = gladko((q - .45) / .15)
        o.glowa(spoj=(0, .30 * w_), yaw=.0, pitch=.05 * math.sin(t * 3), roll=.05, mrug=1 - w_, brew=.5 * w_, usta=dict(smile=.9, open=.10 + .15 * w_)); o.was(.25 * math.sin(t * 5), .25 * math.sin(t * 5 + .6), .05, t); kd(t); sw(t)
    return a, [], dict(ruch=(1.06, 1.0), **SEP)
def zapalka(L=2.5, r=.15, zar=False, x0=0.):
    """jedna duża zapałka: jasne drewniane patyczko i wyraźna owalna główka (czerwona albo zużyta: czarna, z żarem)"""
    d = m_zwykly('#f0d8a8', .7, szumk=.16, sk=7, bump=.35); g = pusty('zap'); pudlo('pat', L, 2 * r, 2 * r, d, (x0, 0, r), faz=.012, rodzic=g); xg = x0 + L / 2
    if zar: m = M('glo'); n = m.szum(11, 5); m.pb(kol=m.rampa(n, (.4, '#16110f'), (.62, '#4a2018')), szor=.95, em=m.rampa(n, (.54, '#000000'), (.68, '#ff5a14')), ems=2.6, norm=m.bump(n, .8, .02)); mg = m.m; pudlo('zweg', .42, 2 * r + .006, 2 * r + .006, m_zwykly('#221814', 1., szumk=.5, sk=30, bump=.5), (xg - .18, 0, r), faz=.014, rodzic=g)
    else: mg = m_zwykly('#c8231b', .75, szumk=.25, sk=40, bump=.5)
    P = [(xg - .16, r * 1.00), (xg - .10, r * 1.16), (xg + .04, r * 1.34), (xg + .22, r * 1.42), (xg + .40, r * 1.24), (xg + .52, r * .80), (xg + .565, 0)]; u = np.linspace(0, 1, len(P)); v = np.linspace(0, 1, 30); X = np.interp(v, u, [p[0] for p in P]); R_ = np.sqrt(np.interp(v, u, [p[1] ** 2 for p in P])); toczone('lep', [(b, a) for a, b in zip(X, R_)], mg, 40, (0, 0, r), g, (0, pi / 2, 0)); return g
def na_zapalce(zar):
    """wszyscy LEŻĄ w poprzek jednej zapałki: zapałka pod plecami, głowy na poduszkach, bose stopy wystają spod kusej kołdry"""
    izba(); pudlo('stol', 9, 9, .2, m_obraz(TX_ + 'deski.png', .6), (0, 0, -.1)); z = zapalka(2.55, .215, zar); z.location = (0, -.27, -.045); m, o, d, c = rodzinka(); Z0 = .44; X = dict(o=.86, d=.42, k=.04, c=-.35, m=-.82)
    for P, n, y in ((o, 'o', .52), (m, 'm', .50), (d, 'd', .40), (c, 'c', .40)): lezy(P, X[n], y, Z0); spi(P, 0)
    bpy.context.view_layer.update(); kopia(c, (X['k'], .40, Z0), (-pi / 2 + .10, 0, 0)); [poduszka(X[n], y, .40, w) for n, y, w in (('o', .74, .46), ('m', .72, .44), ('d', .62, .36), ('k', .62, .36), ('c', .62, .36))]; pudlo('lawa', 2.35, .44, .33, m_zwykly('#6d4c30', .8, szumk=.3, sk=12, bump=.4), (.02, .68, .165), faz=.02)
    XS = list(X.values()); SZ_ = [.20, .15, .15, .15, .18]; WY = [.20, .13, .13, .13, .17]; zf = lambda x, v, t: Z0 + .035 + np.max([w * np.sqrt(np.clip(1 - ((x - a) / (s * 1.25)) ** 2, 0, 1)) * (1 + .09 * math.sin(t * 3.1 + i * 1.3)) for i, (a, s, w) in enumerate(zip(XS, SZ_, WY))], 0); kc = przykrycie(-1.06, 1.10, -.235, .30, zf, m_obraz(TX_ + 'koldra.png', .95, bump=.3), (1, .36)); zl = lampa('POINT', (1.55, -.80, .62), 16 if zar else 2, '#ff6a20', .12); return m, o, d, c, kc, zl
@sc('P06s')
def _():
    m, o, d, c, kc, zl = na_zapalce(False); kamera((.24, -3.9, 5.6), (.30, -.08, .38), 50, (.2, .1, .5), 5.6, roll=-.80); a0 = CZ['P06s'][0]
    def a(t):
        u = t - a0; kc(t); [spi(P, t, i * 1.9, roll=.10 * math.sin(i * 2)) for i, P in enumerate((m, o, d, c))]; o.was(.2 * math.sin(t * 6), .2 * math.sin(t * 6 + .4), .05, t); w = .05 * math.sin(u * 3.4)
        for P, x, y in ((o, .86, .52), (m, -.82, .50), (d, .42, .40), (c, -.35, .40)): P.g.rotation_euler = (-pi / 2 + .10, w * 1.3, w * .5)
    return a, [], dict(ruch=(1.05, 1.0), **SEP)
@sc('P08s')
def _():
    m, o, d, c, kc, zl = na_zapalce(True); kamera((.98, -2.25, 3.35), (.92, .18, .42), 42, (.9, .4, .5), 4.)
    def a(t):
        kc(t); b = math.sin(t * 2.6); spi(m, t, 1); spi(c, t, 2); d.glowa(yaw=.1, roll=.06 * math.sin(t * 44), pitch=.05, mrug=1, brewk=-1., brew=.3, usta=dict(wide=.8, open=.22 + .2 * (math.sin(t * 60) > 0))); o.glowa(yaw=-.62, pitch=.05, roll=.06 * b, mrug=1, usta=dict(smile=1., open=.12 + .1 * max(0, b)), brew=.5); o.was(.28 + .16 * b, .28 - .16 * b, .0, t)
        [o.reka(q, ((.30 if q == 'p' else .44), (-.24 if q == 'p' else -.10), -.40 + .03 * b + (.10 if q == 'l' else 0)), 'otwarta', (.95, -.1, .1), (-.1, -.9, .3), (.1, -.4, -1) if q == 'p' else (.5, -.3, -1)) for q in 'pl']; zl.data.energy = 18 * (1 + .3 * math.sin(t * 7)) if hasattr(zl, 'data') else 18
    return a, [], dict(ruch=(1.0, 1.10), **SEP)
# ---------- obiad
def stol_(z=.62):
    pudlo('blat', 2.5, .95, .06, m_obraz(TX_ + 'deski.png', .6, bump=.3), (0, -.55, z), faz=.012); [pudlo('noga', .09, .09, z, m_zwykly('#5c4129', .7), (q * 1.12, -.95, z / 2), faz=.01) for q in (-1, 1)]; plaszcz('pod', [(-4, -4, 0), (4, -4, 0), (4, 1.7, 0), (-4, 1.7, 0)], m_obraz(TX_ + 'deski.png', .8), uv=((0, 0), (2, 0), (2, 2), (0, 2)))
def talerz(x, y, z, sk=1., rodzic=None): o = toczone('tal', [(0, .012), (.085, .012), (.10, .020), (.150, .036), (.152, .040), (.148, .042), (.10, .028), (.085, .020), (0, .020)], m_zwykly('#f1ece0', .18, lak=.9), 48, (x, y, z), rodzic); o.scale = (sk,) * 3; rura('pas', [(math.cos(a) * .128 * sk + x, math.sin(a) * .128 * sk + y, z + .0345 * sk) for a in np.linspace(0, 2 * pi, 40)], .0022, m_zwykly('#3e6a9a', .3), 6, rodzic=rodzic); return o
def lyzka(x, y, z, r=.2): g = pusty('ly', None, (x, y, z)); g.rotation_euler = (0, 0, r); m = m_zwykly('#c9ccd0', .2, met=.95); kula('mis', 1, m, g, (0, .09, .004), (.022, .034, .006), 20); rura('trz', [(0, .06, .006), (0, -.02, .012), (0, -.10, .006)], .0042, m, 8, rodzic=g)
def para_wst(n=7):
    """smużki zapachu wpływające oknem"""
    m = M('dym'); e = m.w('Emission'); e.inputs[0].default_value = (1, .86, .62, 1); e.inputs[1].default_value = 1.1; tr = m.w('BsdfTransparent'); mx = m.w('MixShader'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], s.inputs[0]); u, v = s.outputs[0], s.outputs[1]; bok = m.math('MULTIPLY', m.math('SINE', m.math('MULTIPLY', u, pi)), m.math('SINE', m.math('MULTIPLY', v, pi))); m.t.links.new(m.math('MULTIPLY', bok, .55), mx.inputs[0]); m.t.links.new(tr.outputs[0], mx.inputs[1]); m.t.links.new(e.outputs[0], mx.inputs[2]); m.t.links.new(mx.outputs[0], m.o.inputs[0]); O_s = [siatka('smuga', np.zeros((60, 3)), siec(20, 3), m.m, uv=np.stack(np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 3), indexing='ij')[::-1], -1).reshape(-1, 2), sub=2) for _ in range(n)]
    def f(t, moc=1.):
        for i, o in enumerate(O_s): q = np.linspace(0, 1, 20); fz = i * 1.3; x = 1.25 - q * (1.5 + .5 * math.sin(fz)); y = 1.45 - q * (1.9 + .15 * i / n); z = 2.05 + .18 * math.sin(fz * 2) - q * .55 + .10 * np.sin(q * 9 - t * 3.4 + fz); w = .035 * moc + 1e-4; ustaw(o, np.stack([np.stack([x, y, z + k * w * (1 + q)], -1) for k in (-1, 0, 1)], 1).reshape(-1, 3))
    return f
def przy_stole():
    izba(okno=False); stol_(); m, o, d, c = MamaK_(), Tata(), Dziecko(), Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1); Z_ = .655
    for P, x, z, r in ((o, -.74, 1.24, .16), (d, -.27, 1.05, .06), (c, .20, 1.05, -.04), (m, .68, 1.19, -.18)): P.g.location = (x, .02, z); P.g.rotation_euler = (.06, 0, r)
    for x in (-.68, -.25, .20, .62): talerz(x, -.62, Z_, 1.15); lyzka(x + .20, -.64, Z_, -.1)
    return m, o, d, c, swieca(-1.12, -.30, Z_, .95)
def rece_stol(P, z=.66, dx=.15, y=-.34): [P.reka(q, lok(P, (P.g.location.x + s * dx, y, z + .03)), 'plask', lokd(P, (-s * .35, -1, -.05)), lokd(P, (0, -.1, 1)), lokd(P, (s, .3, -.4))) for q, s in (('p', -1), ('l', 1))]
def okno_w_scianie(x=1.05, z=2.25):
    r = lakier('#cdbb96'); plaszcz('no', [(x - .42, 1.66, z - .5), (x + .42, 1.66, z - .5), (x + .42, 1.66, z + .5), (x - .42, 1.66, z + .5)], m_swieci('#ffcf7a', 2.6)); [pudlo('r', a, .07, c, r, (x + dx, 1.64, z + dz), faz=.01) for a, c, dx, dz in ((.08, 1.16, -.46, 0), (.08, 1.16, .46, 0), (1.0, .08, 0, .54), (1.0, .08, 0, -.54))]; L = []
    for q in (-1, 1): g = pusty('ok', None, (x + q * .43, 1.60, z)); pudlo('okien', .43, .035, 1.04, m_zwykly('#6f5136', .7, szumk=.3, sk=14, bump=.3), (-q * .215, 0, 0), faz=.008, rodzic=g); [pudlo('lis', .36, .02, .05, m_zwykly('#5a4029', .7), (-q * .215, -.022, h), faz=.004, rodzic=g) for h in (-.32, 0, .32)]; L.append((g, q))
    return lambda k: [setattr(g, 'rotation_euler', (0, 0, q * 2.3 * (1 - k))) for g, q in L]
@sc('P10s')
def _():
    m, o, d, c, sw = przy_stole(); ok = okno_w_scianie(); ok(0); dym = para_wst(); kamera((.0, -4.0, 2.05), (-.02, 0, 1.36), 44, (0, 0, 1.2), 5.6)
    def a(t):
        s = [max(0, math.sin(t * 7.5 + f)) for f in (0, .9, 1.9, 3.)]
        for P, q, y in ((o, s[0], .75), (d, s[1], .55), (c, s[2], .40), (m, s[3], .18)): P.glowa(yaw=y, pitch=-.38 - .10 * q, mrug=.92, brew=.5, usta=dict(smile=.8)); P.g.location.y = .02 - .02 * q; rece_stol(P)
        o.was(.3 * s[0], .3 * s[0], .03, t); dym(t); sw(t)
    return a, [], dict(ruch=(1.0, 1.08), **SEP)
@sc('P11s')
def _():
    m, o, d, c, sw = przy_stole(); ok = okno_w_scianie(); dym = para_wst(); kamera((.0, -4.0, 2.05), (-.02, 0, 1.36), 44, (0, 0, 1.2), 5.6); z0 = SL('11', 2) + .15
    def a(t):
        k = clamp((t - z0) / .16); ok(k + .05 * math.exp(-max(0, t - z0 - .16) * 12) * math.sin(max(0, t - z0) * 60) * (k >= 1)); dym(t, 1 - clamp((t - z0) / .25)); u = t - z0 - .16; p = gladko((u - .25) / .55)
        for i, (P, y) in enumerate(((o, .75), (d, .55), (c, .40), (m, .18))): h = math.exp(-max(0, u) * 8) * (u > 0); P.glowa(yaw=y * (1 - p), pitch=lerp(-.38, .30, p) - .1 * h, mrug=.92 * (u < 0) + .35 * p * (u > 0), szer=.9 * (0 < u < .5), brew=.6 * (1 - p), brewk=-.9 * p, usta=dict(smile=.8 * (1 - clamp(u / .1)) - .9 * p)); rece_stol(P)
        o.was(.3 - .75 * p, .3 - .75 * p, 0, t); sw(t)
    return a, [], dict(ruch=(1.06, 1.0), uderz=z0 + .16, **SEP)
@sc('P12s')
def _():
    m, o, d, c, sw = przy_stole(); okno_w_scianie()(1); tal = talerz(0, 0, 0, 1.25); m.g.location.x += .17; kamera((.24, -3.1, 1.75), (.31, 0, 1.28), 40, (.5, 0, 1.2), 4.5); t1 = SL('12', 9) - .05
    def a(t):
        b = clamp((t - CZ['P12s'][0] - .3) / .2) * (t < t1 - .1) * (.75 + .25 * math.sin(t * 9)); T = 0; w = gladko((t - t1) / .25); m.glowa(yaw=lerp(-.25, -.85, w), pitch=lerp(.28, .08, w), brew=.4 + .3 * w, mrug=mrug(t, 1), usta=dict(round=1. * b, open=.22 * b + w * (.15 + .5 * abs(math.sin(t * 11)) * (t < t1 + 1.3)), smile=.5 * w)); m.g.rotation_euler = (.06 + .06 * b, 0, -.20); tal.location = (.60, -.42, 1.04 + .01 * math.sin(t * 3) + .025 * w * abs(math.sin(t * 11))); tal.rotation_euler = (.25, .05, 0)
        m.reka('l', lok(m, (.82, -.37, .958 + .025 * w * abs(math.sin(t * 11)))), 'otwarta', lokd(m, (-1, -.35, .15)), lokd(m, (.1, -.15, -1)), lokd(m, (1, .2, -.6))); m.reka('p', lok(m, (.40, -.36, .958 + .025 * w * abs(math.sin(t * 11)))), 'otwarta', lokd(m, (1, -.35, .15)), lokd(m, (-.1, -.15, -1)), lokd(m, (-1, .2, -.6)))
        for i, (P, y) in enumerate(((o, .75), (d, .70), (c, .62))): h = .05 * math.sin(t * 5 + i); P.glowa(yaw=y, pitch=.10 + h, szer=.8, brew=.6, mrug=mrug(t, i), usta=dict(smile=.4, open=.25 + .15 * w)); rece_stol(P)
        o.was(.15, .15 + .1 * math.sin(t * 6), 0, t); sw(t)
    return a, [], dict(ruch=(1.0, 1.10), **SEP)
# ---------- droga do szkoły
def zbocze():
    """śnieżny stok (płaski w scenie, stromy dzięki przechyłowi kamery)"""
    tlo('#52657f', '#a9b2bf', .8); n = 130; gx, gy = np.meshgrid(np.linspace(-7, 7, n), np.linspace(-4, 9, n), indexing='ij'); z = .10 * np.sin(gx * 1.7 + 1) * np.cos(gy * 1.3) + .05 * np.sin(gx * 5 + gy * 3) + .5 * np.clip((gy - 2.5) / 6, 0, 1) ** 2 * 3; z = z * np.clip(np.abs(gy) / .8, .15, 1); m = M('snieg'); f = m.szum(70, 4); f2 = m.szum(7, 3); m.pb(kol=m.mix(m.rampa(f2, (.4, (0, 0, 0, 1)), (.65, (1, 1, 1, 1))), '#d3dbe8', '#a3b4cf'), szor=.75, sss=.15, ssss=.03, norm=m.bump(f, .35, .01)); siatka('sn', np.stack([gx, gy, z], -1).reshape(-1, 3), siec(n, n), m.m, sub=1)
    lampa('SUN', (0, 0, 9), 2.0, '#fff0d8', .1, None).rotation_euler = Vector((.5, .8, -.9)).to_track_quat('-Z', 'Y').to_euler(); lampa('AREA', (-1.5, -2.8, 2.4), 60, '#fff0dc', 1.2, (0, 0, .6))
def tablica(x, y, plik, r=0, h=1.35):
    g = pusty('tab', None, (x, y, 0)); g.rotation_euler = (0, r, 0); d = m_zwykly('#5c4129', .8, szumk=.3, sk=12, bump=.4); pudlo('sl', .07, .06, h, d, (0, .03, h / 2), faz=.01, rodzic=g); pudlo('dsk', .92, .035, .57, d, (0, 0, h - .18), faz=.01, rodzic=g); plaszcz('nap', [(-.45, -.019, h - .45), (.45, -.019, h - .45), (.45, -.019, h + .09), (-.45, -.019, h + .09)], m_obraz(TX_ + plik, .8), rodzic=g); kula('czsn', 1, m_zwykly('#eef2f8', .8), g, (0, 0, h + .12), (.47, .07, .045), 24); return g
class NaRekach(Dziecko):
    """chłopiec bez nóg (nogi ma akurat brat): nogawki zawiązane na supeł"""
    def __init__(s): super().__init__(n='dziecko', nogi=True)
    def gotowe(s):
        C = s.C; nn = C_sum(C, C.W, [b for b in C.B if any(x in b for x in ('leg', 'foot', 'toe'))]) > .5; s.zakr |= nn; super().gotowe()
        for o in s.ub:
            if 'spodnie' in o['o'].name: o['o'].hide_render = True
        ms = m_ubr('#5d5348', fald=.9, mech=.5)
        for q in (-1, 1): h = C.jo['upperleg01.L']; P = krzywa([(q * .055, h[1], h[2] + .05), (q * .062, h[1] - .01, h[2] - .05), (q * .066, h[1] - .01, h[2] - .12), (q * .060, h[1], h[2] - .165), (q * .075, h[1], h[2] - .20), (q * .11, h[1] - .01, h[2] - .25)], 40); r = np.interp(np.linspace(0, 1, 40), [0, .25, .5, .62, .70, .80, 1], [.088, .080, .062, .030, .022, .040, .062]) * (1 + .05 * np.sin(np.arange(40) * 1.1)); s.przypnij('nogawka', rura_v(P, r, 24, gora=(0, 1, 0)), siec(40, 24, zv=True), ms, grub=.004, kosci=['root'] if 'root' in C.kn else ['pelvis.L', 'pelvis.R']); rura_ = [(q * .070 + math.cos(a) * .034, h[1] + math.sin(a) * .034, h[2] - .178 + .008 * math.sin(a * 2)) for a in np.linspace(0, 2 * pi, 22)]; s.przypnij('supel', rura_v(np.array(rura_), .016, 10), siec(22, 10, zv=True), ms, kosci=['root'] if 'root' in C.kn else ['pelvis.L', 'pelvis.R'])
        pk = m_ubr('#7a5230', fald=.5); s.przypnij('tornister', (lambda o: (np.array([v.co[:] for v in o.data.vertices]), bpy.data.objects.remove(o))[0])(pudlo('tt', .24, .11, .25, None, (0, .135, -.20), faz=.02)), [], pk) if 0 else None
def czapka_zim(g, kol='#a5443a', kol2='#e9dfc8'):
    kr = lambda A: np.interp(A, [0, 60, 100, 180], [30, 24, 4, -18]); O_.czepiec(g, None, m_ubr(kol, wys='dzian_h.png', sila=1., odl=.01, mech=.8), .05, kr); R_ = np.array([g.ksztalt(kier(q, kr(abs(q)) + 2)[None])[0] for q in np.linspace(-180, 180, 60)]); rura('otok', R_ + nrm(R_) * .05, .07, m_ubr(kol2, mech=.9), 12, rodzic=g.g); rs = np.random.RandomState(1); t = g.ksztalt(kier(0, 88)[None])[0] + V(0, 0, .12); wlosy('pomp', np.array([[t, t + d * .10, t + d * .19] for d in nrm(rs.randn(700, 3))]), .012, m_wlos(kol2, .5), g.g)
def na_rekach(P, t, x, y, krok=5.2, **k):
    """stoi na dłoniach, głowa w dół przy śniegu; ręce na zmianę w przód"""
    C = P.C; s = math.sin(t * krok); P.g.rotation_euler = (.14 + .03 * math.sin(t * krok * 2), pi + .09 * s, 0); H = .54 + .015 * abs(s); P.g.location = (x, y, H); P.glowa(**k)
    for q, z in (('p', 1), ('l', -1)): w = s * z; n = V(x + (.27 if q == 'p' else -.27) * 1.0, y - .06 - .09 * w, .055 + .07 * max(0, math.cos(t * krok) * z)); P.reka(q, lok(P, n), 'otwarta', lokd(P, (0, -1, -.12)), lokd(P, (0, -.1, 1)), lokd(P, ((.8 if q == 'p' else -.8), .7, .2)))
def _kam_zb(kat, c=(0, -4.2, .95), cel=(0, 0, .85), mm=42): kamera(c, cel, mm, cel, 5.6, roll=kat)
@sc('P14s')
def _():
    zbocze(); tablica(.86, .62, 't_szkola.png', .05); tablica(-.86, .62, 't_dom.png', -.05); B = Dziecko(n='dziecko'); czapka_zim(B.gl); B.buty(kol='#5a3a26', pod='#2c1f18', szn='#d9c7a0', dl=.19, sk=.9)
    _kam_zb(0, (0, -5.0, 1.2), (0, 0, .74), 37); K = bpy.context.scene.camera; bpy.context.view_layer.update(); m0 = K.matrix_world.copy(); a0 = CZ['P14s'][0]; tp = SL('14', 9) - .10   # „W obie strony!”: świat przechyla się na drugą stronę
    def a(t):
        g = gladko((t - tp) / .26); od = math.exp(-max(0, t - tp - .2) * 9) * math.sin(max(0, t - tp - .2) * 26) * .10; K.matrix_world = m0 @ Matrix.Rotation(-.74 + 1.48 * g + od, 4, 'Z')
        u = t - a0; z = 1 - 2 * g; x = (-.10 + .30 * u) if t < tp + .13 else (-.10 + .30 * (tp + .13 - a0)) - .30 * (t - tp - .13); f = t * 8.5; W = .97 + .02 * abs(math.sin(f)); s = math.sin(f)
        B.g.location = (x, .05, W * (1 - .075 * abs(z))); B.g.rotation_euler = (.10 + .32 * abs(z), 0, 1.15 * z); B.nogi((-.07, -.16 * s, .10 * max(0, math.cos(f))), (.07, .16 * s, .10 * max(0, -math.cos(f))), W, ap=-.2 * s, al=.2 * s)
        zd = clamp((t - tp) / .2) * clamp((tp + .75 - t) / .2); B.glowa(yaw=-.75 * z, pitch=-.05 + .06 * s, roll=.06 * s, brew=.5 - 1.1 * zd, brewk=-.9, squint=.25 * (1 - zd), usta=dict(open=.25 + .6 * zd, wide=.5)); [B.reka(q, (w * .20, -.06 - .15 * s * w, -.28), 'piesc', (0, -.4, -1), (w, 0, 0), (w * .6, .8, 0)) for q, w in (('p', -1), ('l', 1))]
    return a, [], dict(ruch=(1.0, 1.0), snieg=1, **SEP)
@sc('P16s')
def _():
    zbocze(); tablica(-1.35, 1.1, 't_szkola.png', -.06); P = NaRekach(); czapka_zim(P.gl); B = Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1); czapka_zim(B.gl, '#4e6c8c'); B.buty(kol='#5a3a26', pod='#2c1f18', szn='#d9c7a0', dl=.19, sk=.9); _kam_zb(-.58, (.16, -3.8, 1.10), (.14, 0, .88), 44); a0, b0 = CZ['P16s']; t2 = SL('16', 7) - .1
    def a(t):
        u = t - a0; g = gladko((t - t2) / .3); na_rekach(P, t, .12 - .10 * u, -.25, 6., yaw=lerp(0, .5, g), pitch=-.25, roll=.08 * math.sin(t * 6), brew=.5, brewk=-.9 * (1 - g) + .7 * g, squint=.3 * g, usta=dict(wide=.6 * (1 - g), open=.25, smile=-.6 * g)); x = 1.35 - .72 * clamp((t - t2) / (b0 - t2)) * 1.0; f = (t - t2) * 8.5; W = .99 + .02 * abs(math.sin(f)); B.g.location = (x, .42, W); B.g.rotation_euler = (.04, 0, -.55); s = math.sin(f); B.nogi((-.07, -.16 * s, .10 * max(0, math.cos(f))), (.07, .16 * s, .10 * max(0, -math.cos(f))), W, ap=-.2 * s, al=.2 * s); B.glowa(yaw=-.25, pitch=.10 + .05 * s, roll=.06 * s, brew=.7, squint=.3, usta=dict(smile=1., open=.3)); [B.reka(q, (z * .20, -.06 - .13 * s * z, -.30), 'piesc', (0, -.4, -1), (z, 0, 0), (z * .6, .8, 0)) for q, z in (('p', -1), ('l', 1))]
    return a, [], dict(ruch=(1.0, 1.06), snieg=1, **SEP)
# ---------- zamarznięte słowo
def slowo(tekst='K***A\nMAĆ!', sk=.30):
    """przekleństwo z lodu (zawsze wykropkowane)"""
    m = M('lod'); p = m.pb(kol=hexk('#4f9fdc'), szor=.10, lak=1., sss=.35, ssss=.08, norm=m.bump(m.szum(5, 4), .6, .05)); g = pusty('slowo'); FN = bpy.data.fonts.load(os.path.abspath(TB + '/../mon1/fonty/Bungee-Regular.ttf'))
    for l, z_ in zip(tekst.split('\n'), (.30, -.30)): c = bpy.data.curves.new('sl', 'FONT'); c.body = l; c.font = FN; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.size = 1; c.extrude = .17; c.bevel_depth = .025; c.bevel_resolution = 2; c.materials.append(m.m); o = bpy.data.objects.new('sl', c); bpy.context.collection.objects.link(o); o.parent = g; o.location = (0, 0, z_); o.rotation_euler = (pi / 2, 0, 0)
    mz = m_zwykly('#eaf5ff', .15, lak=1.); rs = np.random.RandomState(3)
    for i in range(9): x = -.72 + .18 * i + .04 * rs.rand(); l = .12 + .22 * rs.rand(); toczone('sopel', [(0, -l), (.018, -l * .6), (.04, -.02), (.03, .03), (0, .04)], mz, 10, (x, 0, -.53 + .02 * rs.rand()), g)
    g.scale = (sk,) * 3; return g
@sc('P17s')
def _():
    zbocze(); P = Tata(); czapka_zim(P.gl, '#4a4238', '#8d7a5c'); P.g.location = (-.62, .15, 1.5); P.g.rotation_euler = (0, 0, .45); P.nogi((-.12, 0, 0), (.12, 0, 0), 1.5); W = slowo(sk=.30); P.buty(kol='#3a2a20', pod='#1c1613', szn='#8d7a5c'); kamera((.0, -4.5, 1.72), (.10, 0, 1.25), 42, (0, 0, 1.5), 5.6); drzewo(2.4, 4.5, 5, 3, 1) if 0 else None; a0 = CZ['P17s'][0]; t1 = SL('17', 3) - .02; t2 = SL('17', 7) - .15; lampa('AREA', (1.9, -1.4, 2.6), 40, '#bcd8ff', .7, (.5, 0, 1.3))
    def a(t):
        k = clamp((t - t1) / .28); o = k * (1 - clamp((t - t2 - .1) / .25)); d = .03 * math.sin(t * 55); P.glowa(yaw=.35 - .1 * o + d * .4, pitch=lerp(.25, -.12, k) + .12 * clamp((t - t2) / .4), roll=d * .5, brew=.6 * k, brewk=.9 * o - .6 * (1 - o) * (t > t2), szer=.8 * (t > t2), usta=dict(open=1.1 * o, wide=.4 * o, round=.5 * (t > t2 + .3))); P.was(.3 * o, .3 * o, .05 + .15 * o, t); P.g.rotation_euler = (-.06 * o + .05 * (1 - k), d * .3, .45); [P.reka(q, (z * .33, -.16, -.25 + .12 * o), 'piesc', (z * .1, -.7, .4), (z, .2, .5), (z * .8, .5, -.5)) for q, z in (('p', -1), ('l', 1))]
        s = gladko((t - t1 - .05) / .45); x = lerp(-.28, .60, s); z = lerp(1.62, 1.80, s); u = t - t2; r = .10 * math.sin(t * 20) * (1 - s)
        if u > 0: z = max(.74, z - 3.5 * u * u) if u < .55 else .74 + .12 * abs(math.sin((u - .55) * 11)) * math.exp(-(u - .55) * 5); r = -.16 * clamp(u / .5) + .06 * math.sin(u * 30) * math.exp(-u * 4)
        W.location = (x, lerp(-.55, .85, s), z); W.scale = (.005 + .84 * s * (1 + .15 * math.sin(s * pi)),) * 3; W.rotation_euler = (-.10, r, -.12)
    return a, [], dict(ruch=(1.0, 1.06), uderz=t2 + .56, snieg=1, **SEP)
# ---------- złodziej z litości
@sc('P23s')
def _():
    izba(okno=False, sila=.75); d_ = m_zwykly('#4a3322', .8, szumk=.3, sk=14, bump=.4); x = .78; plaszcz('dziura', [(x - .5, 1.68, 0), (x + .5, 1.68, 0), (x + .5, 1.68, 2.15), (x - .5, 1.68, 2.15)], m_swieci('#7ea6dc', 1.1)); [pudlo('fut', a, .12, c, d_, (x + dx, 1.64, z), faz=.01) for a, c, dx, z in ((.12, 2.2, -.55, 1.1), (.12, 2.2, .55, 1.1), (1.25, .14, 0, 2.22))]; plaszcz('pod', [(-4, -4, 0), (4, -4, 0), (4, 1.7, 0), (-4, 1.7, 0)], m_obraz(TX_ + 'deski.png', .8), uv=((0, 0), (2, 0), (2, 2), (0, 2))); lampa('AREA', (x, 1.4, 1.6), 30, '#8fb6f0', .8, (0, -.4, .3)); lampa('AREA', (-.6, -2.4, 2.9), 75, '#ffdfae', .7, (-.1, .2, .4))
    o, d, c = Tata(), Dziecko(), Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1); czapka_nocna(o.gl, '#d8d2c0', '#48607a'); czapka_nocna(c.gl, '#cfd8c8', '#50704c', opad=(-.55, .3, -.1)); X = (-.66, -.22, .16)
    X = (-.80, -.30, .12); [(lezy(P, x_, y_, .20), poduszka(x_, y_ + .22, .10, w_)) for P, x_, y_, w_ in ((o, X[0], .62, .46), (d, X[1], .50, .36), (c, X[2], .50, .36))]
    Z = Zlodziej(); nx, ny = 70, 50; gx, gy = np.meshgrid(np.linspace(-1.08, .52, nx), np.linspace(0, 1, ny), indexing='ij'); kc = siatka('koc', np.stack([gx, gy, gx * 0], -1).reshape(-1, 3), siec(nx, ny), m_obraz('koc.png', .95, bump=.3), uv=np.stack([(gx + 1.08) / 1.6, gy], -1).reshape(-1, 2), sub=1); kc.modifiers.new('g', 'SOLIDIFY').thickness = .025; kamera((.02, -4.1, 3.3), (.02, .05, .66), 42, (0, .1, .6), 5.6); a0, b0 = CZ['P23s']; t2 = SL('23', 9) + .1; kr = kula('lza', .020, m_szyba('#dff0ff', .5), Z.gl.g, (0, 0, 0), (1, .8, 1.5), 16); kr.scale = (.045,) * 3
    def a(t):
        u = t - a0; w = gladko(u / 1.1); k = gladko((t - t2) / .75); x_ = lerp(.90, .80, w); y = lerp(1.0, .02, w); Wz = 1.5 - .17 * k; Z.g.location = (x_, y, Wz); Z.g.rotation_euler = (.25 * k, 0, lerp(-.15, -.62, w)); s = math.sin(u * 9) * (1 - w); Z.nogi((-.13, -.10 * s, .08 * max(0, math.cos(u * 9)) * (1 - w)), (.13, .10 * s, .08 * max(0, -math.cos(u * 9)) * (1 - w)), Wz); Z.glowa(yaw=-.25, pitch=.32, roll=.10, brew=.5, brewk=-1., squint=.1, usta=dict(smile=-.9 + .6 * k, open=.10, round=.3), spoj=(-.1, -.3))
        e = (Z.C.oko - Z.hc) / Z.R; f = (t * .9) % 1; kr.location = (-e[0] * 1.12, e[1] - .16 - .04 * f, e[2] - .20 - .42 * f)
        [Z.reka(q, lok(Z, (lerp(.52, .36, k) + (-.16 if q == 'p' else .12), lerp(y - .42, -.72, k), lerp(1.14, .92, k))), 'chwyt', lokd(Z, (-.3, -1, -.1)), lokd(Z, (0, -.1, 1)), lokd(Z, (-1 if q == 'p' else 1, .5, -.3))) for q in 'pl']
        A = np.stack([.52 + (gx + .28) * .26, np.full_like(gy, y - .48) - .05 * np.sin(gx * 14), 1.12 - gy * .50], -1); zk = .22 + np.max([w_ * np.sqrt(np.clip(1 - ((gx - x_) / s_) ** 2, 0, 1)) for x_, w_, s_ in ((X[0], .20, .27), (X[1], .13, .20), (X[2], .13, .20))], 0) + .008 * np.sin(gx * 23 + gy * 5) - .10 * (1 - np.clip(np.minimum(gx + 1.08, .52 - gx) / .12, 0, 1)); B = np.stack([gx, .34 - gy * 1.05, zk], -1); q = np.clip(k * 1.6 - (gx - gx.max()) / (gx.min() - gx.max()) * .6, 0, 1)[..., None]; q = q * q * (3 - 2 * q); ustaw(kc, (A + (B - A) * q + V(0, 0, 1) * .35 * np.sin(pi * q)).reshape(-1, 3))
        for i, P in enumerate((o, d, c)): zi = (1 - k) * .03 * math.sin(t * 46 + i); P.glowa(yaw=zi + .1 * math.sin(i * 2), roll=zi, mrug=1, usta=dict(wide=.7 * (1 - k), smile=.9 * k, open=.18))
        o.was(.1, .1, .1 * (1 - k), t)
    return a, [], dict(ruch=(1.0, 1.10), **SEP)

@sc('P03s')
def _():
    """matka ryknęła z okna: czapki i dzieci zwiewa"""
    tlo('#5d6f86', '#c9c2b2', .8); w_ = m_tynk('#a89a84'); [pudlo('sc', a, .2, c, w_, (x, 1.2 + .012 * (abs(x) > 1), z), faz=0) for a, c, x, z in ((8, 1.55, 0, .775), (8, 2.4, 0, 3.95), (3.2, 1.3, -2.42, 2.15), (3.2, 1.3, 2.32, 2.15))]; plaszcz('ciem', [(-1, 1.9, 1.4), (1, 1.9, 1.4), (1, 1.9, 3), (-1, 1.9, 3)], m_zwykly('#2a2019', 1.)); r = lakier('#d8c8a4'); [pudlo('r', a, .10, c, r, (-.05 + dx, 1.08, 2.17 + dz), faz=.01) for a, c, dx, dz in ((.09, 1.36, -.78, 0), (.09, 1.36, .78, 0), (1.65, .09, 0, .64), (1.75, .10, 0, -.64))]; plaszcz('pod', [(-5, -6, 0), (5, -6, 0), (5, 1.2, 0), (-5, 1.2, 0)], m_tynk('#8d8068')); lampa('SUN', (0, 0, 9), 2.2, '#fff0d8', .1, None).rotation_euler = Vector((.5, .9, -.9)).to_track_quat('-Z', 'Y').to_euler(); lampa('AREA', (-1.5, -2.5, 3.2), 60, '#ffe6c0', 1., (0, .6, 2.1))
    m, d, c = MamaK_(), Dziecko(), Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1); m.g.scale = (1.55,) * 3; cz = []
    for P, x, kol in ((d, -.55, '#a5443a'), (c, .55, '#4e6c8c')): h = pusty('hh', P.gl.g); h_ = __import__('types').SimpleNamespace(g=h, ksztalt=P.gl.ksztalt); czapka_zim(h_, kol); cz.append(h); P.buty(kol='#5a3a26', pod='#2c1f18', szn='#d9c7a0', dl=.19, sk=.9)
    LN = [rura('fala', [(math.cos(a) * 1., 0, math.sin(a) * 1.) for a in np.linspace(pi * 1.18, pi * 1.82, 26)], .014, m_swieci('#fff3d0', 1.6), 8) for _ in range(4)]; kamera((.0, -5.2, 1.75), (0, .3, 1.35), 42, (0, .4, 1.4), 5.6); a0 = CZ['P03s'][0]
    def a(t):
        u = t - a0; k = gladko(u / .18); dr = math.sin(t * 52); m.g.location = (-.05 + .012 * dr * k, 1.52 - .22 * k, 2.10 - .03 * k); m.g.rotation_euler = (.10 + .24 * k, .02 * dr, 0); m.glowa(yaw=.10 * math.sin(t * 5), pitch=-.06 + .03 * dr, mrug=.25 * k, brew=.7, brewk=1.2, usta=dict(open=.35 + .85 * k, wide=.5)); [m.reka(q, (z * .30, -.20, .02 + .01 * dr), 'otwarta', (z * .1, -.25, 1), (-z * .8, .1, 0) if 0 else (0, 1, .2), (z, .2, -.8)) for q, z in (('p', -1), ('l', 1))]
        for i, o in enumerate(LN): f = (u * 1.5 + i / 4) % 1; s = .25 + 2.1 * f; o.location = (-.05, .75 - 1.0 * f, 2.10 - .10 * f); o.scale = (s * .62, 1, s * .8) if u > .08 else (.001,) * 3
        g = gladko((u - .22) / .3)
        for i, (P, x, h) in enumerate(((d, -.55, cz[0]), (c, .55, cz[1]))): f = t * 11 + i; W = .99 - .05 * g + .02 * abs(math.sin(f)) * g; s = math.sin(f); P.g.location = (x + (.10 * (u - .3) if u > .3 else 0) * (1 if i else -1), -.35 - .22 * max(0, u - .4), W); P.g.rotation_euler = (.30 * g, .04 * s * g, (pi * (0 if 0 else 0)) + (.35 if i else -.35)); P.nogi((-.07, .14 * s * g, .07 * max(0, math.cos(f)) * g), (.07, -.14 * s * g, .07 * max(0, -math.cos(f)) * g), W); P.glowa(yaw=-.2 if i else .2, pitch=-.1, brew=.8, brewk=-1., szer=1. * g, usta=dict(open=.5 * g, wide=.5, round=.3)); [P.reka(q, (z * .17, -.10, .02 + .01 * dr), 'plask', (0, .1, 1), (z, 0, 0), (z, -.3, -.3)) for q, z in (('p', -1), ('l', 1))]; v = max(0, u - .2); h.location = (0, -2.6 * v, 3.4 * v - 2.2 * v * v); h.rotation_euler = (v * 6, v * 3, 0)
    return a, [], dict(ruch=(1.0, 1.08), **SEP)
@sc('P21s')
def _():
    """troje dzieci, dwa etaty i meblościanka: wszystko naraz na plecach"""
    tlo('#5d6f86', '#c9c2b2', .8); pudlo('sc', 9, .2, 6, m_tynk('#a89a84'), (0, 2.2, 3), faz=0); plaszcz('pod', [(-5, -6, 0), (5, -6, 0), (5, 2.1, 0), (-5, 2.1, 0)], m_tynk('#8d8068')); lampa('SUN', (0, 0, 9), 2.0, '#fff0d8', .1, None).rotation_euler = Vector((.5, .9, -.9)).to_track_quat('-Z', 'Y').to_euler(); lampa('AREA', (-1.6, -2.8, 2.8), 70, '#ffe6c0', 1., (0, 0, 1.6))
    M_ = pusty('meb'); dr = m_zwykly('#8a4f28', .35, lak=.6, szumk=.3, sk=9); ci = m_zwykly('#3a2113', .8); zl = m_zwykly('#d9b25a', .3, met=.9); pudlo('korp', 1.7, .42, .95, dr, (0, 0, .475), faz=.015, rodzic=M_)
    for i, x in enumerate((-.56, 0, .56)): pudlo('wn', .50, .02, .50, ci, (x, -.205, .66), faz=.005, rodzic=M_) if i == 1 else [pudlo('drz', .24, .025, .50, lakier('#a0622f'), (x + q * .127, -.215, .66), faz=.01, rodzic=M_) for q in (-1, 1)]; pudlo('szu', .50, .025, .26, lakier('#a0622f'), (x, -.215, .22), faz=.01, rodzic=M_); pudlo('uch', .12, .02, .02, zl, (x, -.24, .22), faz=.005, rodzic=M_)
    [toczone('waz', [(0, 0), (.05, 0), (.065, .07), (.03, .14), (.045, .18)], m_zwykly(k_, .15, lak=1.), 24, (x, -.16, .41), M_) for x, k_ in ((-.13, '#c0392b'), (.02, '#3f8f6a'), (.15, '#e0b040'))]
    o, d, c, m = Tata(), Dziecko(), Dziecko(n='dziecko2', wl='#b08a50', sw='#9a5a4a', nos=1.1), MamaK_(); bpy.context.view_layer.update(); o.buty(kol='#3a2a20', pod='#1c1613', szn='#8d7a5c'); tk = [pusty('tecz') for _ in range(2)]; [(pudlo('tecz', .34, .10, .24, m_zwykly('#6b4426', .5, lak=.3), (0, 0, -.15), faz=.02, rodzic=g_), rura('racz', krzywa([(-.06, 0, -.03), (-.05, 0, .0), (.05, 0, .0), (.06, 0, -.03)], 14), .010, zl, 10, rodzic=g_)) for g_ in tk]; d3 = pusty('d3'); m.g.location = (0, 9, -9); kamera((.25, -5.9, 1.75), (.0, 0, 1.66), 50, (0, 0, 1.7), 5.6); a0 = CZ['P21s'][0]; K3 = [None]
    def a(t):
        u = t - a0; f = t * 7; s = math.sin(f); W = 1.30 + .03 * abs(s); o.g.location = (.22 - .16 * u, 0, W); o.g.rotation_euler = (.22, .04 * s, .30); o.nogi((-.14, -.20 * s, .09 * max(0, math.cos(f))), (.14, .20 * s, .09 * max(0, -math.cos(f))), W, ap=-.2 * s, al=.2 * s); o.glowa(yaw=-.05, pitch=-.12, roll=.05 * s, brew=.5, brewk=-.9, szer=.7, usta=dict(wide=.9, open=.25 + .1 * abs(s))); o.was(.3 * s, -.3 * s, .12, t); mx, mz = .22 - .16 * u, W + .335; M_.location = (mx, .16, mz); M_.rotation_euler = (.03, .05 * s, .10)
        for i, (P, x) in enumerate(((d, -.55), (c, .0))): P.g.location = (mx + x, .18, mz + .95 + .42 + .03 * abs(math.sin(f + i))); P.g.rotation_euler = (.05, .05 * s, .05); P.nogi((-.09, -.34, -.10 + .06 * s), (.09, -.34, -.10 - .06 * s), .42); P.glowa(yaw=.15 * math.sin(t * 2 + i), brew=.5, usta=dict(smile=1., open=.35 + .2 * abs(s))); [P.reka(q, (z * .26, -.08, .16 + .05 * math.sin(t * 9 + z + i)), 'otwarta', (z * .3, -.2, 1), (0, 1, .2), (z, .2, -.5)) for q, z in (('p', -1), ('l', 1))]
        for q, z in (('p', -1), ('l', 1)): n = V(z * .27, -.07, -.54 + .02 * s * z); o.reka(q, n, 'piesc', (0, -.1, -1), (z, 0, 0), (z * .6, .8, 0))
        bpy.context.view_layer.update()
        if K3[0] is None: K3[0] = kopia(d, (0, 0, 0), (0, 0, 0))
        K3[0].location = (mx + .55, .18, mz + .95 + .42 + .03 * abs(math.sin(f + 2.4))); K3[0].rotation_euler = (.05, -.05 * s, -.15); mo = np.array(o.g.matrix_world)
        for g_, z in zip(tk, (-1, 1)): p = mo[:3, :3] @ V(z * .275, -.075, -.625 + .02 * s * z) + mo[:3, 3]; g_.location = (p[0], p[1], p[2]); g_.rotation_euler = (.1 * s, 0, .3 + .9)
    return a, [], dict(ruch=(1.0, 1.08), **SEP)
