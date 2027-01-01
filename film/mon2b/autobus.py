"""mały autokar miejski z epoki, własny projekt, bez marki: wydrążone nadwozie z prawdziwymi oknami, nadkolami i wnętrzem.
Przód w stronę +x, drzwi od strony -y, koła na z = 0."""
from sceny import *; import sety as _SE
TN = os.path.dirname(os.path.abspath(__file__)) + '/tex_n/'
L, W, ZB, ZT, PAS = 7.3, 1.15, .40, 3.10, 1.33; KOLA = (-2.12, -5.55); RK = .48; OKNA = (-2.20, -3.32, -4.44, -5.56, -6.60); DRZ = (-1.42, -.52)
def D(P):
    """wspólne wygięcie: boki zwężają się ku górze, przód jest wypukły i lekko pochylony"""
    P = np.array(P, float).reshape(-1, 3); x, y, z = P.T; g = np.clip((z - PAS) / 1.7, 0, 1); f = np.clip((x + 1.0) / 1.0, 0, 1.3) ** 1.5; t = np.clip((-x - L + .8) / .8, 0, 1); return np.stack([x - f * (.24 * (y / W) ** 2 + .20 * g) + t * (.10 * (y / W) ** 2 + .10 * g), y * (1 - .075 * g), z], -1)
def _prof(h, zb, zt, r0, r1, n=10):
    """zaokrąglony przekrój yz"""
    P = []; r0, r1 = max(r0, .02), max(r1, .02)
    for (cy, cz, r, a) in ((-h + r0, zb + r0, r0, pi), (h - r0, zb + r0, r0, 1.5 * pi), (h - r1, zt - r1, r1, 0), (-h + r1, zt - r1, r1, .5 * pi)): P += [(cy + r * math.cos(a + q), cz + r * math.sin(a + q)) for q in np.linspace(0, pi / 2, n)]
    O = []
    for i, p in enumerate(P):
        q = P[(i + 1) % len(P)]; O.append(p); d = math.dist(p, q)
        if d > .35: k = 10; O += [(p[0] + (q[0] - p[0]) * j / k, p[1] + (q[1] - p[1]) * j / k) for j in range(1, k)]
    return O
def rr(w, h, r, n=7): return [(sx * (w / 2 - r) + r * math.cos(a), sy * (h / 2 - r) + r * math.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for a in np.linspace(a0, a0 + pi / 2, n)]
def graniast(K, f):
    """graniastosłup z konturu K, f(a, b, k) daje punkt dla k = 0/1"""
    n = len(K); return [f(a, b, k) for k in (0, 1) for a, b in K], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
def zatoka():
    """autobus stoi na czystym asfalcie przy krawężniku (bez płyt chodnika i kałuż na jezdni)"""
    from sety import m_ziemia; pudlo('zatoka', 60, 4.92, .03, m_ziemia('asfalt'), (0, -13.0, .050), faz=0); b = m_zwykly('#d9d4c4', .8, szumk=.25, bump=.2, sk=14); [pudlo('pasy', .9, .10, .004, b, (-9 + i * 1.8, -11.6, .066), faz=0) for i in range(12)]
def _mat():
    """lakier dwukolorowy: granica po wysokości, bez szwów w siatce"""
    m = M('bus'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], s.inputs[0]); z = s.outputs[2]; n = m.szum(3, 4); k = m.mix(m.math('GREATER_THAN', z, PAS), hexk('#b92d22'), hexk('#efe4ca')); k = m.mix(m.math('MULTIPLY', n.outputs[0], .16), k, (.10, .07, .05, 1)); k = m.mix(m.rampa(z, (.43, (.55, .55, .55, 1)), (.62, (0, 0, 0, 1))), k, (.06, .05, .045, 1)); m.pb(kol=k, szor=.26, lak=.85); return m.m
def nadwozie(g):
    h, R = W, .26; S = []
    for a in np.linspace(0, pi / 2, 8)[::-1]: S.append((-L + R * (1 - math.cos(pi / 2 - a + 0) if 0 else 1 - math.sin(pi / 2 - a)), R * (1 - math.cos(pi / 2 - a))))
    S = [(-L + R * (1 - math.sin(a)), R * (1 - math.cos(a))) for a in np.linspace(pi / 2, 0, 8)] + [(x, 0) for x in np.linspace(-L + R, -R, 22)[1:-1]] + [(-R + R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(0, pi / 2, 8)]
    V_ = []; N = None
    for x, i in S: p = _prof(h - i, ZB + i * .6, ZT - i, .12 - min(.1, i * .4), .34 - i * .7); N = len(p); V_ += [(x, *q) for q in p]
    F = [f[::-1] for f in siec(len(S), N, zv=True)]; zs = (ZB + ZT) / 2
    for kon, x in ((0, -L), (len(S) - 1, 0.)):   # denka z pierścieni
        b = np.array(V_[kon * N:(kon + 1) * N]); pr = list(range(kon * N, (kon + 1) * N))
        for s_ in np.linspace(1, 0, 11)[1:-1]:
            i0 = len(V_); V_ += [(x, q[1] * s_, zs + (q[2] - zs) * s_) for q in b]; no = list(range(i0, i0 + N)); F += [(pr[j], no[j], no[(j + 1) % N], pr[(j + 1) % N]) if kon else (pr[j], pr[(j + 1) % N], no[(j + 1) % N], no[j]) for j in range(N)]; pr = no
        V_.append((x, 0, zs)); F += [(pr[j], len(V_) - 1, pr[(j + 1) % N]) if kon else (pr[j], pr[(j + 1) % N], len(V_) - 1) for j in range(N)]
    o = siatka('bud', V_, F, _mat()); o.data.materials.append(m_zwykly('#d9cfb8', .7, szumk=.05)); C = []
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for X in OKNA: C.append(graniast(rr(.96 if X > -6.5 else .80, .86, .13), lambda a, b, k, X=X: (X + a, 2 - 4 * k, 1.85 + b)))
    C.append(graniast(rr(DRZ[1] - DRZ[0], 1.96, .10), lambda a, b, k: (sum(DRZ) / 2 + a, -.8 - 1 * k, 1.44 + b)))
    for q in (-1, 1): C.append(graniast(rr(.94, .86, .14), lambda a, b, k, q=q: (-.35 + k, q * .505 + a, 1.86 + b)))
    C.append(graniast(rr(1.5, .7, .14), lambda a, b, k: (-L - .5 + k, a, 1.9 + b)))
    for X in KOLA:
        for q in (-1, 1): C.append(graniast([(.60 * math.cos(a), .60 * math.sin(a)) for a in np.linspace(0, 2 * pi, 49)[:-1]], lambda a, b, k, X=X, q=q: (X + a, q * (.7 + .8 * k), RK + .02 + b)))
    P, G = [], []
    for v, f in C: G += [tuple(i + len(P) for i in q) for q in f]; P += v
    c = siatka('ciecie', P, G, None, gladka=False); bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(c.data); bm.free()
    q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = .05; q.offset = -1; q.material_offset = 1; q = o.modifiers.new('b', 'BOOLEAN'); q.solver = 'EXACT'; q.object = c; q.operation = 'DIFFERENCE'
    dg = bpy.context.evaluated_depsgraph_get(); m = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = m; bpy.data.objects.remove(c); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', v); m.vertices.foreach_set('co', D(v).ravel()); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); m.update(); m.set_sharp_from_angle(angle=.6); q = o.modifiers.new('w', 'WEIGHTED_NORMAL'); q.keep_sharp = True; o.parent = g; return o
def lata(n, a, b, f, mat, g, nu=10, nv=8, odw=False):
    """płat nad prostokątem a×b (zakresy), zgięty tak jak nadwozie"""
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); P = [f(a[0] + (a[1] - a[0]) * p, b[0] + (b[1] - b[0]) * q) for p, q in zip(u.ravel(), v.ravel())]; return siatka(n, D(P), siec(nu, nv), mat, uv=np.stack([1 - u if odw else u, v], -1).reshape(-1, 2), rodzic=g)
def uszcz(P, r, mat, g): P = D(P); rura('uszcz', np.concatenate([P, P[:2]]), r, mat, 8, rodzic=g)
def autobus(x, y):
    g = pusty('bus', None, (x, y, 0)); gu = m_zwykly('#17171a', .6, szumk=.1); ch = m_zwykly('#d6d6da', .16, met=1., szumk=.02); cz = m_zwykly('#b92d22', .26, lak=.85, szumk=.05); kr = m_zwykly('#efe4ca', .3, lak=.6, szumk=.04); sz = m_szyba('#dfe9ea', .25); ci = m_zwykly('#1c1a1a', .9); nadwozie(g)
    # szyby, uszczelki, firanki, przesuwne lufciki
    fi = m_tkanina('#e9dcc0', 500., .2, .5)
    for X in OKNA:
        w = .96 if X > -6.5 else .80
        for s in (-1, 1):
            lata('szyb', (X - w / 2 - .03, X + w / 2 + .03), (1.40, 2.30), lambda a, b: (a, s * (W - .03), b), sz, g, 3, 6); uszcz([(X + a, s * (W + .002), 1.85 + b) for a, b in rr(w, .86, .13)], .017, gu, g); rura('lufc', D([(X - w / 2, s * (W - .018), 2.08), (X + w / 2, s * (W - .018), 2.08)]), .010, gu, 6, rodzic=g)
            for q in (-1, 1):
                u, v = np.meshgrid(np.linspace(0, 1, 22), np.linspace(0, 1, 9), indexing='ij'); zw = .34 * (1 - .45 * np.sin(v * pi * .9) ** 2); xx = X + q * (w / 2 + .02 - u * .22 * (zw / .34)); siatka('firan', D(np.stack([xx, s * (W - .09) + .018 * np.sin(u * 26), 2.30 - v * .86], -1)), siec(22, 9), fi, rodzic=g)
    # przód: dwie szyby, słupek, wycieraczki, tablica
    for q in (-1, 1): lata('pszyb', (q * .505 - .50, q * .505 + .50), (1.40, 2.32), lambda a, b: (-.03, a, b), sz, g, 12, 8); uszcz([(.004, q * .505 + a, 1.86 + b) for a, b in rr(.94, .86, .14)], .019, gu, g); rura('wyc', D([(.03, q * .12, 1.40), (.035, q * .30, 1.52), (.035, q * .62, 1.78)]), .010, gu, 8, rodzic=g); rura('pior', D([(.022, q * .40, 1.50), (.022, q * .74, 1.98)]), .013, gu, 8, rodzic=g)
    for n, a, b, f, K in (('p', (-.96, .96), (2.43, 2.81), lambda d: (lambda a, b: (d, a, b)), [(0, a, 2.62 + b) for a, b in rr(1.98, .44, .09)]), ('b', (-4.05, -2.05), (2.40, 2.81), lambda d: (lambda a, b: (a, -W - d, b)), [(-3.05 + a, -W, 2.605 + b) for a, b in rr(2.06, .46, .09)])):
        lata('ledt' + n, a, b, f(.014), m_obraz(TN + 'led.png', .35, ems=3.4), g, 14, 6); uszcz([(p[0] + .012, *p[1:]) if n == 'p' else (p[0], p[1] - .012, p[2]) for p in K], .028, gu, g); lata('ledr' + n, (a[0] - .02, a[1] + .02), (b[0] - .02, b[1] + .02), f(.008), ci, g, 14, 6)
    # listwy
    for s in (-1, 1):
        for a, b in ([(-L + .3, -.30)] if s > 0 else [(-L + .3, DRZ[0] - .04), (DRZ[1] + .04, -.30)]): rura('lis', D([(x_, s * (W + .006), PAS) for x_ in np.linspace(a, b, 20)]), .020, ch, 10, rodzic=g)
        for a, b in ((-L + .35, KOLA[1] - .66), (KOLA[1] + .66, KOLA[0] - .66)): rura('lis2', D([(x_, s * (W + .004), .66) for x_ in np.linspace(a, b, 8)]), .014, ch, 8, rodzic=g)
    lp = [(-.26 + .26 * math.sin(k), s * (W - .26 + .26 * math.cos(k)), PAS) for s in (-1, 1) for k in np.linspace(0, pi / 2, 9)]; lp = lp[:9] + [(0, v, PAS) for v in np.linspace(-.85, .85, 14)] + lp[9:][::-1]; rura('lisp', D(np.array(lp) + np.array([.006, 0, 0])), .020, ch, 10, rodzic=g)
    zk = krzywa([(-.42, -W - .03, .50), (-.14, -W - .02, .50), (.05, -W + .22, .50), (.09, -.45, .50), (.10, 0, .50), (.09, .45, .50), (.05, W - .22, .50), (-.14, W + .02, .50), (-.42, W + .03, .50)], 46); rura('zderz', zk, np.full(46, .075), ch, 16, rodzic=g, sy=1.25); rura('zderg', zk + np.array([.055, 0, .0]), .020, gu, 8, rodzic=g); [pudlo('kiel', .09, .09, .24, ch, (.14, q * .55, .53), faz=.035, rodzic=g, seg=4) for q in (-1, 1)]
    # atrapa, światła
    for j in range(6): rura('krat', D([(.012, v, .74 + j * .062) for v in np.linspace(-.46, .46, 12)]), .013, ch, 8, rodzic=g)
    lata('atr', (-.50, .50), (.70, 1.09), lambda a, b: (.004, a, b), ci, g, 10, 3); uszcz([(.008, a, .895 + b) for a, b in rr(1.04, .43, .10)], .018, ch, g); toczone('znak', [(0, .03), (.06, .028), (.085, .012), (.09, 0)], ch, 28, tuple(D([(.0, 0, 1.21)])[0]), g, (0, pi / 2, 0))
    for q in (-1, 1):
        p = D([(0, q * .76, .93)])[0]; k = pusty('lampa', g, tuple(p)); k.rotation_euler = (0, 0, q * .26); toczone('odbl', [(0, -.05), (.06, -.045), (.12, -.015), (.145, .015)], ch, 32, (.02, 0, 0), k, (0, pi / 2, 0)); kula('lam', 1, m_swieci('#ffefc4', 7), k, (.0, 0, 0), (.045, .075, .075), 20); kula('klosz', 1, m_szyba('#fff8e8', .5), k, (.03, 0, 0), (.055, .145, .145), 28); toczone('lamr', [(.140, -.02), (.150, .03), (.168, .038), (.186, .02), (.190, -.03)], ch, 36, (.02, 0, 0), k, (0, pi / 2, 0)); u = np.linspace(.35, pi - .35, 16); rura('brew', [(.055 - .01 * abs(math.cos(a)), .195 * math.cos(a), .195 * math.sin(a)) for a in u], .026 * np.sin(np.linspace(.25, pi - .25, 16)), cz, 10, rodzic=k)
        e = D([(0, q * 1.01, .93)])[0]; kula('kier', 1, m_swieci('#ff8a1e', 1.6), g, tuple(e + np.array([-.01, 0, 0])), (.03, .045, .075), 18, (0, 0, q * .5)); kula('mgl', 1, m_swieci('#ffe9b8', 1.5), g, tuple(D([(.02, q * .76, .665)])[0]), (.02, .055, .045), 16)
        b0 = D([(-.20, q * (W - .02), 2.36)])[0]; rura('lus', krzywa([tuple(b0), tuple(b0 + np.array([.24, q * .10, .10])), tuple(b0 + np.array([.34, q * .20, .04])), tuple(b0 + np.array([.34, q * .20, -.14]))], 16), .014, gu, 8, rodzic=g); c = tuple(b0 + np.array([.34, q * .20, -.34])); pudlo('lu', .07, .21, .40, gu, c, (0, 0, q * .15), .035, g, 4); pudlo('luo', .01, .17, .35, m_zwykly('#c8d2d8', .04, met=1.), (c[0] - .037, c[1], c[2]), (0, 0, q * .15), .004, g)
    # koła i nadkola
    for X in KOLA:
        for s in (-1, 1):
            a = np.linspace(-.20, pi + .20, 34); rura('nadk', D([(X + .605 * math.cos(k), s * (W + .006), RK + .02 + .605 * math.sin(k)) for k in a]), .030, cz, 10, rodzic=g); u, v = np.meshgrid(a, [W - .03, .62], indexing='ij'); siatka('wneka', np.stack([X + .612 * np.cos(u), s * v, RK + .02 + .612 * np.sin(u)], -1).reshape(-1, 3), siec(34, 2), ci, rodzic=g); pudlo('wnk', 1.24, .03, 1.0, ci, (X, s * .62, .62), rodzic=g)
            k = pusty('kolo', g, (X, s * (W - .17), RK)); r_ = (-s * pi / 2 * -1, 0, 0); r_ = (pi / 2 if s < 0 else -pi / 2, 0, 0); toczone('opona', [(.27, -.11), (.36, -.135), (.43, -.13), (.468, -.105), (RK, -.07), (RK, -.012), (RK - .012, -.008), (RK - .012, .008), (RK, .012), (RK, .07), (.468, .105), (.43, .13), (.36, .135), (.285, .115), (.275, .09)], gu, 56, rodzic=k, rot=r_); toczone('felga', [(.285, .10), (.27, .115), (.255, .10), (.235, .03), (.17, .045), (.13, .085), (.115, .115), (.07, .135), (0, .14)], m_zwykly('#d8cfb8', .35, met=.15, lak=.5), 48, rodzic=k, rot=r_); toczone('kolpak', [(.108, .118), (.10, .14), (.06, .158), (0, .165)], ch, 32, rodzic=k, rot=r_); toczone('rant', [(.268, .117), (.279, .126), (.290, .117)], ch, 48, rodzic=k, rot=r_)
            for i in range(8): h = i * pi / 4; kula('sruba', .016, ch, k, (.19 * math.cos(h), s * .055, .19 * math.sin(h)), seg=10)
    # podwozie i wnętrze
    pudlo('spod', L - .6, 1.9, .14, ci, (-L / 2, 0, .44), faz=.02, rodzic=g); [rura('os', [(X, -.95, RK), (X, .95, RK)], .06, ci, 10, rodzic=g) for X in KOLA]; pudlo('podl', L - .2, 1.42, .05, m_zwykly('#6b5a48', .6, szumk=.2), (-L / 2, 0, .80), faz=.0, rodzic=g); [pudlo('podb', 2.1 if X > -4 else 1.0, .40, .05, m_zwykly('#6b5a48', .6, szumk=.2), (X, s * .9, .80), faz=0, rodzic=g) for X in (-3.84,) for s in (-1, 1)]
    sd = m_tkanina('#2f7f86', 260., .3, .5); sc_ = m_tkanina('#c9762b', 260., .3, .5)
    for i, X in enumerate(OKNA):
        for s in (-1, 1): pudlo('sied', .44, .84, .13, sd, (X + .02, s * .66, 1.20), faz=.05, rodzic=g, seg=4); [(pudlo('opar', .11, .40, .70, sd, (X - .24, s * (.66 + q * .215), 1.55), (0, -.13, 0), .05, g, 4), pudlo('zagl', .12, .33, .17, sc_, (X - .285, s * (.66 + q * .215), 1.87), (0, -.13, 0), .05, g, 4)) for q in (-1, 1)]
    [rura('por', [(X, s * .25, .8), (X, s * .25, 2.98)], .018, m_zwykly('#e0a72c', .35, lak=.5), 10, rodzic=g) for X, s in ((-1.55, -1), (-1.55, 1), (-4.0, -1))]; [pudlo('swsuf', 1.5, .16, .03, m_swieci('#fff0cc', 3.2), (X, s * .34, 2.985), faz=.01, rodzic=g) for X in (-1.0, -3.2, -5.4) for s in (-1, 1)]
    pudlo('desk', .30, 1.9, .22, m_zwykly('#2a2522', .6), (-.38, 0, 1.28), faz=.06, rodzic=g, seg=4)
    # stopnie i drzwi: dwa skrzydła z szybami, odchylone na zewnątrz
    xd = sum(DRZ) / 2; [(pudlo('stop', .92, .34, .05, m_zwykly('#3a3634', .7, szumk=.2), (xd, -W + .19 + j * .26, .50 + .16 * j), faz=.008, rodzic=g), pudlo('kraw', .90, .03, .055, m_zwykly('#e8b62c', .5), (xd, -W + .03 + j * .26, .502 + .16 * j), faz=.006, rodzic=g)) for j in range(2)]; pudlo('sciw', .05, .80, 1.1, kr, (DRZ[0] - .04, -.70, 1.3), faz=.01, rodzic=g); uszcz([(xd + a, -W - .002, 1.44 + b) for a, b in rr(DRZ[1] - DRZ[0], 1.96, .10)], .017, gu, g)
    for q in (-1, 1):
        k = pusty('skrz', g, (xd + q * .44, -W - .01, 1.44)); k.rotation_euler = (0, 0, q * .30); w_, h_ = .42, 1.90
        for z_, hh in ((-h_ / 2 + .05, .10), (-.22, .10), (h_ / 2 - .05, .10)): pudlo('skp', .045, w_, hh, cz, (0, -w_ / 2, z_), faz=.012, rodzic=k, seg=3)
        for v in (.035, w_ - .035): pudlo('sks', .045, .07, h_, cz, (0, -v, 0), faz=.012, rodzic=k, seg=3)
        pudlo('skszy', .008, w_ - .10, h_ - .12, sz, (0, -w_ / 2, 0), faz=0, rodzic=k); rura('skg', [(0, -w_ - .004, -h_ / 2 + .03), (0, -w_ - .004, h_ / 2 - .03)], .018, gu, 8, rodzic=k); rura('ucho', krzywa([(-q * .02, -.10, -.35), (-q * .08, -.10, -.30), (-q * .08, -.10, .25), (-q * .02, -.10, .30)], 14), .013, ch, 8, rodzic=k)
    # kierowca: wąsy, czapka i kierownica
    k = pusty('kier_', g, (-.98, .55, 0)); sk = m_zwykly('#d99c7c', .55, szumk=.08); gr = m_zwykly('#26344f', .8); kula('tul', 1, gr, k, (0, 0, 1.50), (.19, .27, .40), 28); kula('szyj', 1, sk, k, (.01, 0, 1.87), (.075, .08, .10), 16); kula('glo', 1, sk, k, (.03, 0, 2.06), (.145, .135, .175), 32); kula('nos', 1, sk, k, (.18, 0, 2.04), (.045, .035, .04), 16); [kula('uch', 1, sk, k, (.02, s * .135, 2.05), (.03, .02, .045), 12) for s in (-1, 1)]; [(kula('bial', 1, m_zwykly('#f4f0e6', .2, lak=.8), k, (.135, s * .052, 2.10), (.034, .036, .034), 16), kula('zren', 1, ci, k, (.162, s * .050, 2.10), (.012, .015, .015), 10), kula('brw', 1, m_zwykly('#57504a', .9), k, (.155, s * .055, 2.155), (.018, .045, .012), 12, (s * .25, 0, 0))) for s in (-1, 1)]
    rura('wasy', krzywa([(.15, -.10, 1.965), (.175, -.05, 1.995), (.185, 0, 1.985), (.175, .05, 1.995), (.15, .10, 1.965)], 15), .024 * np.sin(np.linspace(.3, pi - .3, 15)), m_zwykly('#57504a', .9), 10, rodzic=k); toczone('czap', [(.14, 0), (.15, .03), (.175, .085), (.16, .115), (0, .125)], gr, 32, (.02, 0, 2.155), k); kula('dasz', 1, ci, k, (.15, 0, 2.168), (.10, .12, .012), 20, (0, .22, 0)); pudlo('opk', .12, .5, 1.0, sd, (-.24, 0, 1.55), (0, -.1, 0), .05, k, 4)
    for s in (-1, 1): rura('nog', krzywa([(-.02, s * .11, 1.20), (.34, s * .13, 1.22), (.44, s * .13, 1.10), (.46, s * .13, .90)], 16), .085, gr, 14, rodzic=k); kula('but', 1, ci, k, (.52, s * .13, .87), (.13, .065, .05), 14)
    pudlo('siedk', .50, .52, .14, sd, (0, 0, 1.06), faz=.05, rodzic=k, seg=4); pudlo('nozk', .2, .2, .25, ci, (0, 0, .92), faz=.01, rodzic=k)
    kk = pusty('kierow', k, (.46, 0, 1.50)); kk.rotation_euler = (0, -.75, 0); a = np.linspace(0, 2 * pi, 41); rura('kieo', [(.23 * math.cos(q), .23 * math.sin(q), 0) for q in a], .016, ci, 10, rodzic=kk); [rura('kies', [(0, 0, -.02), (.23 * math.cos(q), .23 * math.sin(q), 0)], .012, ci, 8, rodzic=kk) for q in (.6, 2.5, 4.7)]
    for s in (-1, 1): p = np.array([.46 - .02, s * .20, 1.55]); rura('ram', krzywa([(0, s * .24, 1.72), (.18, s * .31, 1.48), tuple(p)], 14), np.linspace(.075, .045, 14), gr, 14, rodzic=k); kula('dlo', 1, sk, k, tuple(p), (.06, .045, .05), 16)
    for X in (-1.3, -3.4, -5.6): lampa('AREA', (X, 0, 2.95), 26, '#ffdca0', .9, (X, 0, .8), rodzic=g)
    return g
