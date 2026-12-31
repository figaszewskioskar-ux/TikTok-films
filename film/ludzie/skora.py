"""Skóra: kolor i wysokość (zmarszczki, pory, plamy, żyły) liczone z położenia 3D każdego piksela mapy UV."""
from rdzen import *
from PIL import Image
from scipy import ndimage as nd
def raster(v, N_, F, FT, T, n):
    """mapa UV → położenie i normalna"""
    P = np.zeros((n, n, 6), 'f4'); M_ = np.zeros((n, n), bool); A = np.c_[v, N_].astype('f4'); tr = []
    for a, b, c in ((0, 1, 2), (0, 2, 3)): tr.append(np.stack([F[:, a], F[:, b], F[:, c], FT[:, a], FT[:, b], FT[:, c]], 1))
    for i, j, k, p, q, r in np.concatenate(tr):
        if i == j or j == k or i == k: continue
        a, b, c = T[p] * n, T[q] * n, T[r] * n; x0, y0 = np.floor(np.minimum(np.minimum(a, b), c) - 1.5).astype(int); x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c) + 1.5).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, n), min(y1, n); de = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(de) < 1e-9 or x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); u = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / de; w = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / de; e = .02 + 1.2 / math.sqrt(abs(de)); ok = (u > -e) & (w > -e) & (u + w < 1 + e); y, x = Y[ok].astype(int), X[ok].astype(int); u, w = u[ok][:, None], w[ok][:, None]; P[y, x] = A[i] * (1 - u - w) + A[j] * u + A[k] * w; M_[y, x] = True
    return P[..., :3], nrm(P[..., 3:]), M_
def normalne(v, F):
    n = np.zeros_like(v); a = np.cross(v[F[:, 2]] - v[F[:, 0]], v[F[:, 3]] - v[F[:, 1]])
    for k in range(4): np.add.at(n, F[:, k], a)
    return nrm(n)
class Szum3:
    """szum wartościowy 3D"""
    def __init__(s, z=1): s.t = np.random.RandomState(z).rand(48, 48, 48).astype('f4')
    def __call__(s, P, f, okt=1):
        o = 0; a = 1; q = 0
        for k in range(okt): o = o + a * nd.map_coordinates(s.t, ((P * f * 2 ** k + 7.3 * k) % 48).reshape(-1, 3).T, order=1, mode='grid-wrap').reshape(P.shape[:-1]); q += a; a *= .5
        return o / q - .5
def linia(X, Z, pts, s, ost=1.4):
    """odległość od łamanej (płaszczyzna twarzy) → rowek 0..1 zanikający ku końcom"""
    P = krzywa(np.array(pts, float), 24) if len(pts) > 2 else np.linspace(pts[0], pts[-1], 12); D = np.full(X.shape, 1e9, 'f4'); U = np.zeros_like(D); n = len(P) - 1
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])): ab = b - a; t = np.clip(((X - a[0]) * ab[0] + (Z - a[1]) * ab[1]) / (ab @ ab), 0, 1); d = np.hypot(X - a[0] - t * ab[0], Z - a[1] - t * ab[1]); m = d < D; D = np.where(m, d, D); U = np.where(m, (i + t) / n, U)
    f = np.sin(np.clip(U, .02, .98) * pi) ** .55; w = s * (.55 + .6 * f); q = D / w; return (np.exp(-q ** ost) - .28 * np.exp(-((q - 1.9) / .8) ** 2)) * f
def rob(C, n, k, N=2048):
    """k: ustawienia (skora, zmarszczki, plamy…). Współrzędne twarzy: q = (p − środek głowy) / promień oczu; x bok, z góra."""
    F, FT = C.sciany(); T = C.d['T']; no = normalne(C.v, F); P, No, M_ = raster(C.v, no, F, FT, T, N); W = C.gm[:, None] * 1.; Pf, Mf = P, M_; P, No = P[Mf], No[Mf]; raster_ = lambda *a: raster(*a)[0][Mf]; Rg = raster_(np.c_[W, C.czesc([b for b in C.B if 'finger' in b or 'metacarpal' in b or 'wrist' in b]), C.czesc(['lowerarm01.L', 'lowerarm02.L', 'lowerarm01.R', 'lowerarm02.R'])], no, F, FT, T, N); gl = np.clip(Rg[..., 0] * 1.6 - .5, 0, 1); dl = np.clip(Rg[..., 1] * 1.3 - .15, 0, 1); pr = np.clip(Rg[..., 2], 0, 1)
    e = C.oko; r = e[0]; X = np.abs(P[..., 0]) / r; Xs = P[..., 0] / r; Z = (P[..., 2] - e[2]) / r; Y = (P[..., 1] - e[1]) / r; przod = np.clip(-No[..., 1] * 1.6 + .55, 0, 1) * gl; S = Szum3(k.get('ziarno', 1)); w = k.get('wiek', 1.); H = np.zeros(len(P), 'f4'); st = k.get('usta', (.62, -2.15)); nz = k.get('nos', (0., -1.25)); 
    A = S(P, 90, 2); B = S(P + 3, 90, 2); Xw = X + .13 * A; Zw = Z + .13 * B; dod = lambda pts, g, s, o=1.4, x=Xw, z=Zw: H.__isub__(g * w * linia(x, z, pts, s, o) * przod)
    if w > 0:
        for i, z in enumerate(k.get('czolo', (.98, 1.22, 1.48, 1.76, 2.04))):  # czoło: fale przez całą szerokość
            q = .5 * i; dod([(-1.5 + .1 * i, z - .10), (-.9, z + .07 + .03 * math.sin(q)), (-.35, z), (.0, z - .05), (.4, z + .02), (.95, z + .09), (1.45 - .1 * i, z - .06)], (1.0, 1.2, 1.1, .8, .5)[i % 5] * k.get('g_czolo', 1.), .050, 1.4, Xs + .13 * A)
        dod([(.10, .22), (.15, .50), (.13, .78)], .9, .045, x=Xw)   # lwia zmarszczka
        for a, b in ((-.42, -.34), (-.20, -.12), (.02, .10), (.24, .34), (.46, .58)): dod([(1.52, .02 + a * .18), (1.80, a * .55), (2.10 + .1 * math.cos(a * 9), b * 1.05)], .95, .036)   # kurze łapki
        dod([(.50, -.46), (.80, -.62), (1.18, -.58), (1.46, -.36)], 1.0, .050); dod([(.44, -.60), (.80, -.84), (1.22, -.86), (1.58, -.62)], .9, .058); dod([(.52, -.38), (.85, -.48), (1.15, -.44)], .5, .03)   # worki pod oczami
        for i in range(4): dod([(.70 + .2 * i, -.42 - .02 * i), (.80 + .2 * i, -.62), (.95 + .22 * i, -.86)], .32, .024)
        dod([(.55, .42), (.90, .50), (1.30, .34), (1.60, .06)], .8, .045)   # fałda nad powieką
        ux, uz = st; dod([(.44, nz[1] + .18), (.66, nz[1] - .15), (ux + .22, uz + .30), (ux + .26, uz - .12)], 2.0 * k.get('g_nos', 1.), .075, 1.3); dod([(ux + .02, uz - .05), (ux + .10, uz - .38), (ux + .06, uz - .75)], 1.3, .055)
        dod([(ux + .52, uz + .45), (ux + .62, uz + .02), (ux + .52, uz - .40)], .8, .055); dod([(ux + .80, uz + .60), (ux + .92, uz + .15), (ux + .84, uz - .30)], .55, .05)
        for i in range(8): x = .05 + i * ux / 7.; dod([(x * 1.05, uz + .13), (x * 1.12 + .01, uz + .42 - .05 * (i % 2))], .55 * k.get('g_warga', 1.), .024)   # nad górną wargą
        for i in range(5): x = .08 + i * ux / 5.; dod([(x, uz - .22), (x * 1.08, uz - .42)], .30 * k.get('g_warga', 1.), .024)
        dod([(0, uz - .62), (.30, uz - .60), (.52, uz - .76)], .9, .06, x=np.abs(Xs) + .13 * A)
        for i in range(9): dod([(1.25 + .13 * i, -1.0 - .05 * i), (1.33 + .12 * i, -1.7 - .05 * i), (1.22 + .10 * i, -2.5)], .30, .028)   # policzki: drobne pionowe
    # szyja: poziome fałdy i luźna skóra
    sz = np.clip(1.4 - np.abs(P[..., 2] - C.jo['neck03'][2]) / .075, 0, 1) * (1 - gl * .5) * (1 - dl) * (np.abs(P[..., 0]) < .12)
    for i, z in enumerate((.052, .028, .004, -.022)): d = (P[..., 2] - C.jo['neck03'][2] - z - .35 * (P[..., 0]) ** 2 * 8 + .012 * A) / .0030; H -= (.9 - .1 * i) * w * np.exp(-np.abs(d) ** 1.3) * sz
    H -= .35 * w * np.abs(np.sin(P[..., 0] * 210 + 6 * A)) ** 6 * sz * np.clip(-No[..., 1] + .3, 0, 1)
    # drobna starcza siateczka i pory
    fine = np.abs(S(P * V(1, 1, .45), 620, 2)); H -= (.42 * w + .06) * np.clip(.16 - fine, 0, 1) * 6 * .35 * (.45 + .55 * gl); cr = np.abs(S(P + 1.7, 230, 2)); H -= .42 * w * np.clip(.10 - cr, 0, 1) * 7 * .35; H += .10 * S(P, 1500, 1)
    # dłonie: kostki, ścięgna, żyły
    zy = np.abs(S(P * V(1, 1, 1), 42, 1)); zz_ = np.exp(-(zy / .034) ** 2); reka_ = np.maximum(dl, pr * .8) * np.clip(No[..., 2] * 1.2 + .5, 0, 1); H += .55 * k.get('zyly', .9) * zz_ * reka_ * np.clip(1.2 - 1. * np.abs(S(P + 9, 20)) * 2, 0, 1); H -= 1.1 * w * np.clip(.12 - np.abs(S(P + 4, 330, 1)), 0, 1) * 5 * dl * .35
    sk = np.array(hexk(k.get('skora', '#d9a888'))[:3], 'f4'); K = np.tile(sk, (len(P), 1)); mz = lambda kol, f: K.__setitem__(slice(None), K * (1 - np.clip(f, 0, 1)[..., None]) + np.array(hexk(kol)[:3], 'f4') * np.clip(f, 0, 1)[..., None]); g = lambda x, z, a, b: np.exp(-((X - x) / a) ** 2 - ((Z - z) / b) ** 2) * przod
    C1 = S(P, 26, 3); C2 = S(P + 5, 75, 3); mz('#b9795c', np.clip(C1 * 1.6 + .10, 0, .5) * .55); mz('#ecc9a6', np.clip(-C1 * 1.6, 0, .5) * .7); mz('#cf8a78', np.clip(C2 * 2, 0, 1) * .35)
    na = np.clip(.5 + 2.2 * C2, 0, 1); mz('#b5483c', k.get('rum', .5) * g(1.45, -1.25, .85, .62) * (.45 + .55 * na)); mz('#b0433a', k.get('nosr', .55) * g(0, -1.12, .42, .42) * (.5 + .5 * na)); nac = np.clip(.030 - np.abs(S(P + 8, 210, 2)), 0, 1) * 30; mz('#a03030', nac * .55 * (g(1.35, -1.2, .8, .55) + g(.35, -1.15, .3, .3)) * k.get('nacz', 1.))
    mz('#8d5a5c', k.get('cienie', .42) * (g(.85, -.62, .62, .30) + .5 * g(.35, .05, .25, .4))); mz('#a4605a', .30 * g(1.0, .25, .75, .22)); mz('#bf5a48', .40 * np.clip((np.abs(P[..., 0]) - C.ucho + .014) / .010, 0, 1) * gl); mz('#c99a7c', .5 * sz)
    rs = np.random.RandomState(k.get('ziarno', 1) + 3); u = np.nonzero((gl > .6) & (Z > .5) | (dl > .4) & (No[..., 2] > .1) | (pr > .5) | (gl > .6) & (X > 1.7))
    for i in rs.choice(len(u[0]), int(k.get('plamy', 46))): c = P[u[0][i]]; q = np.linalg.norm(P - c, axis=-1) / (.0014 + .0042 * rs.rand() ** 2.2) + 1.5 * C2; mz('#8a5638', np.clip((1.25 - q) * 2, 0, 1) * (.28 + .30 * rs.rand()) * (np.abs(No @ No[u[0][i]]) > .3))
    if k.get('zarost'):
        kz, sz_ = k['zarost']; ob = np.clip((1.75 - np.abs(Z + 2.35) * 1.05) * 2, 0, 1) * np.clip(-(No[..., 1]) + .75, 0, 1) * gl * np.clip((Zd := (-Z - .95 - .28 * np.clip(X - .8, 0, 2) * -1)) * 3, 0, 1) * (1 - np.exp(-((X / (st[0] * 1.05)) ** 4 + ((Z - st[1]) / .16) ** 4))); mz(kz, ob * sz_ * (.6 + .4 * na)); ob = ob * np.clip(1.15 - g(.35, -1.1, .75, .45) * 1.6 - np.clip((Z + 1.45) * 2 , 0, 1) * (X < 1.5), 0, 1); kr_ = np.clip(S(P, 2600, 1) * 9 - 2.6, 0, 1); mz('#efeae0' if k.get('siwy') else '#2c221d', kr_ * ob * .5); H += .10 * kr_ * ob
    if k.get('czaszka'): kz, sz_, lin = k['czaszka']; q = np.clip((Z - lin - .30 * np.cos(np.clip(X, 0, 3) * 1.0) + np.where(Y > 1.2, (Y - 1.2) * 1.1, 0)) * 3, 0, 1) * gl; mz(kz, q * sz_ * (.8 + .4 * np.clip(S(P, 1700, 1) + .5, 0, 1)))
    mz('#b5665a', dl * np.clip(1 - np.abs(S(P + 2, 55, 1)) * 5, 0, 1) * .30); mz('#8b8794', zz_ * reka_ * .20 * np.clip(.35 + 2.2 * S(P + 9, 20), 0, 1) * k.get('zyly', .9))
    # wargi: z grupy wierzchołków
    wa = raster_(np.repeat(C.warga[:, None], 3, 1), no, F, FT, T, N)[..., 0]; wa = np.clip((wa - .42) * 6 + .8 * C2, 0, 1); mz(k.get('warga', '#b06058'), wa * k.get('wargas', .6)); pw = np.abs(np.sin(P[..., 0] / r * 38 + 5 * A)) ** 3; H -= wa * .45 * pw * (w * .8 + .3); H *= (1 - wa * .35)
    if k.get('powieka'): mz(k['powieka'], np.clip(g(1.0, .28, .62, .20) * 1.5 - .15, 0, .75) * (.7 + .5 * C2))
    if k.get('paznokiec'):   # płytka paznokcia: gładka elipsa liczona z położenia piksela
        f = np.zeros(len(P), 'f4'); sk_ = np.zeros(len(P), 'f4')
        for a, u, L, dn, bk, sz_, kon in C.paz_:
            d = P - a; t = d @ u; m = (t > 0) & (t < kon * 1.05) & (np.abs(d @ bk) < sz_ * 1.3) & (np.abs(d @ dn) < .02); dl_ = kon * .46; e_ = np.sqrt((np.abs(t - (kon - dl_ * .5 - .0004)) / (dl_ * .5)) ** 2.6 + (np.abs(d @ bk) / (sz_ * .80)) ** 2.6); q = np.clip((1.04 - e_) * 14, 0, 1) * np.clip((No @ dn - .12) * 8, 0, 1) * m; f = np.maximum(f, q); sk_ = np.maximum(sk_, np.clip(1 - np.abs(e_ - 1.10) * 9, 0, 1) * (No @ dn > .1) * m)
        mz('#8a4038', sk_ * .35); mz(k['paznokiec'], f); H *= 1 - f
    else: f = 0
    chrop = .50 - .10 * g(0, -.9, .5, .7) - .06 * g(0, 1.4, 1.5, .7) + .10 * C2 + .06 * w * (1 - gl); chrop = chrop * (1 - f * .6) if k.get('paznokiec') else chrop; chrop = np.where(wa > .3, chrop - .12, chrop)
    # rozlanie poza wyspy UV
    U3 = lambda q: (lambda o: (o.__setitem__(Mf, q), o)[1])(np.zeros((N, N) + q.shape[1:], 'f4')); K, H, chrop = U3(K), U3(H), U3(np.broadcast_to(chrop, H.shape)); ix = nd.distance_transform_edt(~Mf, return_distances=False, return_indices=True); K, H, chrop = K[ix[0], ix[1]], H[ix[0], ix[1]], chrop[ix[0], ix[1]]
    os.makedirs(TU + '/tex', exist_ok=True); sr = np.where(K <= .0031308, K * 12.92, 1.055 * np.clip(K, 1e-5, 1) ** (1 / 2.4) - .055); Image.fromarray((np.clip(sr, 0, 1)[::-1] * 255 + .5).astype('u1')).save(f'{TU}/tex/{n}_kol.png'); Image.fromarray((np.clip(H / 5 + .6, 0, 1)[::-1] * 65535).astype('u2')).save(f'{TU}/tex/{n}_wys.png'); Image.fromarray((np.clip(chrop, .1, 1)[::-1] * 255).astype('u1')).save(f'{TU}/tex/{n}_chr.png')
@raz
def m_skoraT(n, sila=1.):
    m = M('skT'); t = lambda q, kol: m.obraz(f'{TU}/tex/{n}_{q}.png', kolor=kol).outputs[0]; h = t('wys', False); p = m.w('TexVoronoi'); c = m.w('TexCoord'); m.t.links.new(c.outputs['Object'], p.inputs['Vector']); p.inputs['Scale'].default_value = 620; b1 = m.bump(p.outputs[0], .10, .0006); m.pb(kol=t('kol', True), szor=t('chr', False), sss=.22, sssr=(1., .32, .16), ssss=.0065, spec=.42, norm=m.bump(h, .9 * sila, .0052, b1)); return m.m
