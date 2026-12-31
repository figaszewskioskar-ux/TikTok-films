"""Postacie: głowa z prawdziwymi ustami (siatka zbudowana pierścieniami wokół warg), oczy z powiekami, włosy, dłonie zrośnięte z przedramieniem."""
from baza import *
from skimage.measure import marching_cubes
D2R = pi / 180
def kier(az, el): a, e = az * D2R, el * D2R; return V(math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
def kat(d, q): return np.arccos(np.clip(d @ q, -1, 1))

USTA = dict(open=0., wide=0., round=0., smile=0., up=0., dy=0., skos=0.)
WIZ = {  # układ ust dla głosek
    ' ': dict(), 'mbp': dict(open=0, wide=-.05, press=1), 'a': dict(open=.9, wide=.1), 'e': dict(open=.62, wide=.35), 'i': dict(open=.32, wide=.6), 'o': dict(open=.7, round=.75), 'u': dict(open=.34, round=1.),
    'y': dict(open=.42, wide=.25), 'fw': dict(open=.16, wide=.1, up=.25), 's': dict(open=.18, wide=.45, up=.2), 'l': dict(open=.42, wide=.1), 'k': dict(open=.34, wide=.12), 'r': dict(open=.36, wide=.15)}
def wiz(z):
    z = z.lower()
    for k, L in (('mbp', 'mbp'), ('a', 'aą'), ('e', 'eę'), ('i', 'ij'), ('o', 'oó'), ('u', 'uł'), ('y', 'y'), ('fw', 'fwv'), ('s', 'szcśźżćtdń'), ('l', 'ln'), ('k', 'kghx'), ('r', 'r')):
        if z in L: return k
    return ' '

class Glowa:
    def __init__(s, n, k, rodzic=None):
        s.n, s.k = n, k; s.g = pusty(n + '_glowa', rodzic); s.R = k.get('R', .125); s.g.scale = (s.R,) * 3
        s.w0 = k.get('usta_w', .30); s.dm = kier(0, k.get('usta_el', -31)); s.ex = V(1, 0, 0); s.ey = nrm(np.cross(s.ex, s.dm)) * 1.; 
        if s.ey[2] < 0: s.ey = -s.ey
        th = np.r_[0, .010, .021, .033, .046, .06, .075, .092, .112, np.linspace(.135, 1.5, 50), np.linspace(1.55, pi - .02, 26)]; s.th = th; s.S = 144; ph = np.arange(s.S) * 2 * pi / s.S; s.c, s.s = np.cos(ph), np.sin(ph)
        s.inn = [(0.012, 1.0), (.035, 1.02), (.075, 1.10), (.14, 1.16), (.24, 1.05), (.34, .7), (.38, .05)]
        TH = th[:, None]; s.bx = s.c * (s.w0 * np.exp(-TH / .5) + TH); s.by = s.s * TH; s.by = np.where(s.s > 0, s.by, s.by)
        s.F_g = np.exp(-(TH / .17) ** 1.6); s.F_d = np.exp(-(TH / .52) ** 2.2); sm = 1 / (1 + np.exp(s.s * 9)); s.FF = s.F_g * (1 - sm) + s.F_d * sm; s.FX = np.exp(-(TH / .22) ** 1.5)
        s.sk = m_skora(k.get('sss', .14)); v = s.licz(USTA); nI = len(s.inn); nT = len(th); F = []
        for a in range(nI + nT - 1):
            for b in range(s.S): c = (b + 1) % s.S; F.append((a * s.S + b, a * s.S + c, (a + 1) * s.S + c, (a + 1) * s.S + b))
        F += [tuple(range((nI + nT - 1) * s.S, (nI + nT) * s.S))]
        s.o = siatka(n + '_twarz', v, F, s.sk, kol=s.kolory(), rodzic=s.g, sub=1); s.oczy(); s.zeby(); s.uszy(); s.brwi()
        s.stan = {}; s.set()
    # --- kształt spoczynkowy ---
    def ksztalt(s, d, smile=0., puff=0.):
        k = s.k; ax = V(*k.get('osie', (.88, .93, 1.02))); p = d * ax; z = d[:, 2]; sz = k.get('szczeka', .0); p[:, 0] *= 1 + sz * np.clip(-z, 0, 1) - k.get('ciemie', .0) * np.clip(z, 0, 1)
        az = np.arctan2(d[:, 0], -d[:, 1]) / D2R; el = np.arcsin(np.clip(d[:, 2], -1, 1)) / D2R; A = np.abs(az)
        g = lambda a, e, sa, se=None: np.exp(-((A - a) / sa) ** 2 - ((el - e) / (se or sa)) ** 2)
        R = np.zeros(len(d)); Lz = np.zeros(len(d)); L = lambda q, dflt: k.get(q, dflt)
        R += L('policzki', .10) * g(38, -20 + 6 * smile, 20, 16) * (1 + .75 * smile + puff) ; zn = d - np.outer(d @ kier(0, -56), kier(0, -56)); R += L('podbrodek', .10) * np.exp(-(zn[:, 0] / .34) ** 2 - ((el + 56) / 13) ** 2) * (A < 120); ld = np.clip(-(d[:, 2] + .55) / .45, 0, 1) * (d[:, 1] < .5); R += L('dol', .10) * np.clip((np.abs(d[:, 0]) - .0) / .6, 0, 1) * np.exp(-((el + 44) / 18) ** 2) * (d[:, 1] < .35); R += .10 * np.exp(-((el + 90) / 26) ** 2); R += L('podwojny', .0) * np.exp(-((el + 76) / 12) ** 2); R += L('luk', .05) * g(17, 22, 15, 7); R -= L('oczod', .10) * g(L('oko_az', 21), L('oko_el', 5), 12, 10); R += L('wory', .02) * g(L('oko_az', 21), L('oko_el', 5) - 16, 9, 3.2); R -= L('skronie', .04) * g(62, 14, 16, 20); R += L('czolo', .03) * g(0, 42, 30, 16)
        for pts, gl, sg in k.get('zmarszczki', []):
            P = np.array(pts, float); D = np.full(len(d), 1e9); T = np.zeros(len(d))
            for a, b in zip(P[:-1], P[1:]):
                ab = b - a; t = np.clip(((A - a[0]) * ab[0] + (el - a[1]) * ab[1]) / (ab @ ab), 0, 1); q = np.hypot(A - a[0] - t * ab[0], el - a[1] - t * ab[1]); D = np.minimum(D, q)
            c = P.mean(0); ext = np.ptp(P, 0).max() * .75 + 3; fade = np.clip(1.35 - np.hypot(A - c[0], el - c[1]) / ext, 0, 1); R -= gl * np.exp(-(D / sg) ** 2) * fade * (1 + .8 * smile)
        p += d * R[:, None]
        # nos: grzbiet + bulwa + skrzydełka
        nz = L('nos', dict()); N = lambda q, dflt: nz.get(q, dflt); el0 = N('el', -10); Lg = N('dl', .30); br = np.exp(-(A / N('grzb_sz', 6.5)) ** 2) * np.where(el > el0, np.exp(-((el - el0) / N('grzb_dl', 17)) ** 2), 0); fwd = nrm(V(0, -1, N('opad', -.12)))
        r0 = N('r', 16.); ro = np.hypot(A * N('waski', 1.), (el - el0) * 1.05) / r0; f = np.where(ro < 1, (1 - ro ** 2) ** 1.05, 0); 
        p += fwd * (Lg * np.maximum(f, .52 * br * (el > el0)))[:, None]; sp = np.where(ro < 1, np.sin(np.clip(ro, 0, 1) * pi) * f, 0) * N('bulwa', .10); lat = np.c_[np.sign(d[:, 0]) * A / r0, np.zeros(len(d)), (el - el0) / r0]; p += lat * sp[:, None] * 1.4
        sk = np.exp(-((A - N('skrz_az', 10.5)) / 4.5) ** 2 - ((el - el0 + 4.5) / 4.5) ** 2) * N('skrz', .09); p += (nrm(np.c_[np.sign(d[:, 0]) * .75, np.full(len(d), -1.), np.full(len(d), .05)])) * sk[:, None]
        return p
    def xy(s, x, y): 
        q = np.hypot(x, y); f = np.arctan2(y, x); return (np.cos(q)[..., None] * s.dm + np.sin(q)[..., None] * (np.cos(f)[..., None] * s.ex + np.sin(f)[..., None] * s.ey)).reshape(-1, 3)
    def licz(s, u):
        u = {**USTA, **u}; o, wd, rd, sm = u['open'], u['wide'], u['round'], u['smile']; W0 = s.w0; w = W0 * (1 + .20 * wd - .50 * rd + .20 * sm); up = .10 * o + .075 * u['up'] + .035 * rd * min(1, o * 3) + .03 * sm * o; dn = .36 * o + .02 * u['up'] + .02 * rd * min(1, o * 3); s.up, s.dn = up, dn
        c, si = s.c, s.s; pr = u.get('press', 0); x0 = w * np.sign(c) * np.abs(c) ** (1 + .0 * rd); cor = np.abs(c) ** 2.4; y0 = np.where(si > 0, up * np.abs(si) ** .85, -dn * np.abs(si) ** .85) + (sm * .13 - .07 * max(0, -sm) * 0) * cor + np.where(sm < 0, sm * .10, 0) * cor + u['skos'] * .1 * c
        if sm > 0: y0 = y0 - .02 * sm * (1 - cor)
        dx, dy = x0 - W0 * c, y0 + u['dy']; X = s.bx + s.FX * dx; Y = s.by + s.FF * dy; Y = Y - (.10 * o * np.exp(-((s.th[:, None] - .55) / .3) ** 2) * (s.s < 0) * np.abs(s.s) ** 1.5)
        d = s.xy(X, Y); p = s.ksztalt(d, smile=max(0, sm), puff=u.get('puff', 0)).reshape(len(s.th), s.S, 3)
        # wargi
        TH = s.th[:, None]; tp = np.clip(1 - (np.abs(s.bx) / (W0 + .06)) ** 2.6, 0, 1); la = s.k.get('wargi', .045); B = la * (np.exp(-((TH - .036) / .030) ** 2) * tp * np.where(s.s > 0, .85, 1.1)) * (1 + .5 * rd - .45 * pr) + .05 * rd * np.exp(-(TH / .16) ** 2)
        p = p - s.dm * -1 * B[..., None]; s.p0 = p[0]; ce = p[0].mean(0); I = []
        for dep, sc in s.inn[::-1]: q = ce + (p[0] - ce) * sc; q = q - s.dm * dep * (1 if dep > .02 else 1); I.append(q)
        return np.vstack([np.array(I).reshape(-1, 3), p.reshape(-1, 3)])
    def kolory(s):
        k = s.k; nI = len(s.inn) * s.S; n = nI + len(s.th) * s.S; sk = np.array(hexk(k.get('skora', '#e8b394'))[:3]); K = np.tile(sk, (n, 1)); d = s.xy(s.bx, s.by); az = np.abs(np.arctan2(d[:, 0], -d[:, 1])) / D2R; el = np.arcsin(np.clip(d[:, 2], -1, 1)) / D2R; Q = K[nI:]
        def naloz(kol, f): Q[:] = Q * (1 - f[:, None]) + np.array(hexk(kol)[:3]) * f[:, None]
        g = lambda a, e, sa, se=None: np.exp(-((az - a) / sa) ** 2 - ((el - e) / (se or sa)) ** 2)
        naloz(k.get('rumien', '#d9604f'), k.get('rum', .45) * g(38, -19, 15, 12)); naloz('#c94f42', k.get('nosr', .45) * g(0, -13, 11, 9)); naloz('#a8604f', k.get('cien_oka', .25) * g(21, 4, 11, 9))
        for a in k.get('plamy', []): naloz('#9a6a48', .5 * np.exp(-(np.hypot((np.arctan2(d[:, 0], -d[:, 1]) / D2R - a[0]) * math.cos(a[1] * D2R), el - a[1]) / a[2]) ** 4))
        if k.get('zarost'): naloz(k['zarost'][0], k['zarost'][1] * np.clip((np.exp(-((el + 45) / 26) ** 4) * (az < 78) * (1 - .9 * g(0, 0, 60, 20)) + .7 * g(0, -22, 14, 5)), 0, 1))
        if k.get('szczecina'): naloz(k['szczecina'][0], k['szczecina'][1] * np.clip((el - 38 + az * .28 * -1 + 0) / 12, 0, 1) * (az >= 0))
        TH = np.repeat(s.th, s.S); wx = np.abs(s.bx.ravel()); tp = np.clip(1.15 - (wx / (s.w0 + .055)) ** 4, 0, 1); lim = .072 * np.where(np.tile(s.s, len(s.th)) > 0, .9, 1.1) * np.sqrt(np.clip(1 - (wx / (s.w0 + .06)) ** 2, 0, 1)) + .004; naloz(k.get('warga', '#c0665a'), np.clip((lim - TH) / .012 + .5, 0, 1) * k.get('wargas', .8) * (tp > 0)); K[nI:] = Q
        wn = np.array(hexk('#4a0f12')[:3]); wd = np.array(hexk(k.get('warga', '#c0665a'))[:3]); m = len(s.inn)
        for j in range(m): dep = s.inn[::-1][j][0]; f = clamp(dep / .06); K[j * s.S:(j + 1) * s.S] = (wd * .8 * (1 - f) + wn * f) * (1 if dep < .2 else .35)
        return K
    # --- oczy ---
    def oczy(s):
        k = s.k; s.re = k.get('oko_r', .235); s.O = []; t = np.linspace(0, 1, 2)
        bial = M('bialko'); bial.pb(kol=hexk(k.get('bialko', '#f3ece4')), szor=.18, sss=.08, ssss=.05, lak=1., lakr=.03); 
        for z in (-1, 1):
            d = kier(z * k.get('oko_az', 21), k.get('oko_el', 5)); p = s.ksztalt(d[None])[0] ; c = p - nrm(V(d[0] * .6, d[1], d[2] * .4)) * s.re * k.get('oko_gl', .52); g = pusty('oko', s.g, c); g.rotation_euler = (0, 0, z * k.get('oko_zez', .16)); gal = pusty('galka', g); kula('bialko', s.re, bial.m, gal, seg=40)
            # tęczówka: czasza z kolorami pierścieni
            u = np.linspace(0, .62, 22); w = np.arange(48) * 2 * pi / 48; Rr = s.re * 1.006; v = np.stack([np.sin(u)[:, None] * np.cos(w), -np.cos(u)[:, None] * np.ones(48), np.sin(u)[:, None] * np.sin(w)], -1) * Rr; ir = k.get('teczowka', .47); zr = k.get('zrenica', .21); K = []; a, b = np.array(hexk(k.get('oczy', '#5b86a8'))[:3]), np.array(hexk(k.get('bialko', '#f3ece4'))[:3])
            for q in u:
                for h in range(48):
                    st = .75 + .5 * hsh(h * 3 + int(z)) * (q > zr); f = (q - zr) / (ir - zr); col = V(.004, .004, .005) if q < zr else a * st * (.7 + .9 * f) if f < .82 else a * .16 if f < 1.02 else b; K.append(col)
            mt = M('tecz'); vc = mt.w('VertexColor'); vc.layer_name = 'kol'; mt.pb(kol=vc.outputs[0], szor=.2, lak=1., lakr=.02); siatka('tecz', v[:, ::-1].reshape(-1, 3), siec(22, 48, zv=True), mt.m, kol=np.array(K).reshape(22, 48, 3)[:, ::-1].reshape(-1, 3), rodzic=gal)
            # powieki
            A = 30; B = 15; s.pA, s.pB = A, B; F = siec(A, B); pk = k.get('powieka', k.get('skora', '#e8b394')); mg = siatka('pow_g', np.random.rand(A * B, 3), F, s.sk, kol=np.tile(np.array(hexk(pk)[:3]), (A * B, 1)), rodzic=g, sub=1); md = siatka('pow_d', np.random.rand(A * B, 3), F, s.sk, kol=np.tile(np.array(hexk(k.get('powieka_d', k.get('skora', '#e8b394')))[:3]) * .93, (A * B, 1)), rodzic=g, sub=1)
            rz = siatka('rzesy', np.random.rand(A * 8, 3), siec(A, 8, zv=True), m_zwykly(k.get('rzesy_k', '#1a1210'), .5), rodzic=g) if k.get('rzesy', 0) else None; s.O.append((z, g, gal, mg, md, rz))
    def powieka(s, e0, e1, gr, skos):
        A, B = s.pA, s.pB; r = s.re * 1.085; ax = np.linspace(.04, pi - .04, A)[:, None]; b = np.linspace(0, 1, B - 3)[None]; al = e0 + (e1 - e0) * b; al = al * (np.sin(ax) ** .25) + skos * np.cos(ax) * .6 * b
        rr = r * (1 + .035 * np.exp(-((1 - b) / .10) ** 2)); f = lambda al, rr: np.stack([-np.cos(ax) * rr * np.ones_like(al), -np.sin(ax) * np.cos(al) * rr, np.sin(ax) * np.sin(al) * rr], -1)
        v = f(al, rr); sg = np.sign(e1 - e0); e = al[:, -1:]; x = [f(e + sg * d, np.full_like(e, q)) for d, q in ((.045, r * 1.0), (.045, r * .955), (.0, r * .92))]; return np.concatenate([v] + x, 1), e
    def set(s, usta=None, mrug=0., mrugl=None, squint=0., szer=0., spoj=(0, 0), brew=0., brewk=0., brewl=None, **_):
        u = {**USTA, **(usta or {})}; ustaw(s.o, s.licz(u)); sm = max(0, u['smile'])
        for z, g, gal, mg, md, rz in s.O:
            m = mrug if (mrugl is None or z < 0) else mrugl; og = lerp(s.k.get('pow_o', .52) + .35 * szer - .28 * squint, -.20, m); od = lerp(-s.k.get('pow_d', .62) + .30 * squint + .16 * sm - .12 * szer, -.24, m * .9); og = max(og, od + .02); sk = -z * brewk * .22 + z * s.k.get('opad', .0)
            va, e = s.powieka(2.3, og, 0, sk); ustaw(mg, va[:, :, :].reshape(-1, 3)); vb, _e = s.powieka(-2.3, od, 0, -z * s.k.get('opad', .0) * 0); ustaw(md, vb[:, ::-1].reshape(-1, 3)); gal.rotation_euler = (spoj[1], 0, spoj[0])
            if rz: P = va[:, -3] * 1.02; T = rura_v(P, s.k['rzesy'] * np.sin(np.linspace(.12, pi - .05, s.pA)) ** .6, 8); ustaw(rz, T)
        for z, b, (x0, y0, z0) in s.B:
            q = brew if (brewl is None or z < 0) else brewl; b.location = (x0, y0 - .02 * abs(q), z0 + .11 * q - .05 * max(0, brewk)); b.rotation_euler = (0, z * brewk * .38, 0)
        s.zg.location = V(0, 0, 0) + s.ey * s.up * .12; s.zd.location = -s.ey * (s.dn * .86) + s.dm * (-.03 * u['open']); s.jz.location = -s.ey * (s.dn * .72); s.zg.scale = s.zd.scale = (1 - .35 * u['round'] * 1,) + (1, 1)
        if getattr(s, 'wasy', None): s.wasy.location = s.ey * (s.up * .45 + u['dy'] * .5 + .02 * sm); s.wasy.scale = (1 + .10 * u['wide'] - .14 * u['round'] + .1 * sm, 1, 1)
    # --- zęby, język ---
    def zeby(s):
        k = s.k; mz = M('zab'); mz.pb(kol=hexk(k.get('zeby', '#efe3c8')), szor=.22, sss=.1, ssss=.03, lak=.6); md = m_zwykly('#d9a036', .25, met=1.); s.zg = pusty('zg', s.g); s.zd = pusty('zd', s.g); W = s.w0 * .86
        for gr, N, y, h, ww in ((s.zg, 8, .035, .062, 1.), (s.zd, 8, -.035, .05, .86)):
            for i in range(N):
                x = (i - (N - 1) / 2) / (N / 2) * W * ww; 
                if gr is s.zg and i in k.get('brak', ()): continue
                p = s.ksztalt(s.xy(np.array([x]), np.array([y])))[0] - s.dm * (.105 + .20 * (x / W) ** 2 * .5); o = kula('z', 1, md if gr is s.zg and i in k.get('zloty', ()) else mz.m, gr, p, (W * ww / N * 1.05, .03, h), seg=16); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = v / np.array([W * ww / N * 1.05, .03, h]); a = np.sign(a) * np.abs(a) ** .55; ustaw(o, a * np.array([W * ww / N * 1.02, .03, h])); o.rotation_euler = (.25, 0, x * 1.1)
        mj = M('jez'); mj.pb(kol=hexk('#c4545a'), szor=.35, sss=.15, ssss=.05); c = s.ksztalt(s.dm[None])[0] - s.dm * .24; s.jz = kula('jezyk', 1, mj.m, s.g, (0, 0, 0), (1, 1, 1), 24); v = np.empty(len(s.jz.data.vertices) * 3); s.jz.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3) * np.array([s.w0 * .62, .16, .055]); v[:, 2] -= .03 * np.exp(-(v[:, 0] / .05) ** 2); ustaw(s.jz, v + c + V(0, 0, .035))
    def uszy(s):
        if s.k.get('uszy', 1) == 0: return
        rk = s.k.get('uszy', 1); nu, nv = 20, 40; ro = np.linspace(0, 1, nu)[:, None]; w = np.arange(nv)[None] * 2 * pi / nv; ks = np.where(np.sin(w) < 0, .82, 1.) * (1 - .12 * np.cos(w)); X = ro * np.cos(w) * .17 * ks; Z = ro * np.sin(w) * .27 * ks
        H = .055 * np.exp(-((ro - .86) / .13) ** 2) - .06 * np.exp(-(np.hypot(ro * np.cos(w) + .1, ro * np.sin(w) + .15) / .33) ** 2) + .03 * np.exp(-((ro - .5) / .12) ** 2) * (np.sin(w) > -.2); H = H - .04 * ro ** 6; sk = np.array(hexk(s.k.get('skora', '#e8b394'))[:3]); ru = np.array(hexk('#c9523f')[:3])
        for z in (-1, 1):
            P = np.stack([z * (H + .03), X, Z], -1); T = np.stack([z * (-.03 - .02 * (1 - ro ** 2)) * np.ones_like(w), X * .93, Z * .93], -1); v = np.concatenate([P.reshape(-1, 3), T.reshape(-1, 3)]); F = [q if z < 0 else q[::-1] for q in siec(nu, nv, zv=True)]; n = nu * nv; F += [tuple(i + n for i in q[::-1]) for q in F[:]]; l = (nu - 1) * nv
            br = [(l + j, l + (j + 1) % nv, l + (j + 1) % nv + n, l + j + n) for j in range(nv)]; F += [q if z < 0 else q[::-1] for q in br]; f = np.clip(.38 + .3 * (H < 0), 0, 1).reshape(-1, 1) * np.ones((nu, nv)).reshape(-1, 1); K = np.vstack([sk * (1 - f) + ru * f, np.tile(sk, (n, 1))])
            d = kier(z * 88, s.k.get('ucho_el', -2)); p = s.ksztalt(d[None])[0]; o = siatka('ucho', v * rk, F, s.sk, kol=K, rodzic=s.g, sub=1); o.location = p + V(z * .02, .02, 0); o.rotation_euler = (.12, z * .12, z * -.42)
    def brwi(s):
        k = s.k.get('brwi', dict(kol='#8a8580')); s.B = []; rs = np.random.RandomState(5); az0 = s.k.get('oko_az', 21); el0 = s.k.get('oko_el', 5) + k.get('el', 19)
        for z in (-1, 1):
            N = k.get('n', 420); t = rs.rand(N); a = az0 + (t - .5) * k.get('sz', 24); e = el0 + k.get('luk', 3.) * np.sin(t * pi) - 2.5 * t + rs.randn(N) * k.get('gr', 1.5) * (1.1 - .6 * t); d = np.array([kier(z * x, y) for x, y in zip(a, e)]); p = s.ksztalt(d); dl = k.get('dl', .10) * (.6 + .6 * rs.rand(N)); L = []
            for i in range(N):
                h = nrm(V(z * (.35 + t[i]), -.55, .75 - 1.1 * t[i] + rs.randn() * .15)); L.append([p[i] - d[i] * .01, p[i] + h * dl[i] * .5 + d[i] * .02, p[i] + (h + V(z * .4, .1, -.35)) * dl[i]])
            c = p.mean(0); o = wlosy('brew', np.array(L) - c, k.get('r', .0045) * s.R / s.R, m_wlos(k.get('kol', '#8a8580')), s.g); o.location = c; s.B.append((z, o, tuple(c)))
    def zrob_wasy(s, kol, n=1500, dl=.20, sz=.42, el=.115):
        rs = np.random.RandomState(9); L = []
        for i in range(n):
            x = (rs.rand() * 2 - 1); x = np.sign(x) * abs(x) ** .85; y = el + .05 * rs.randn() * .6 - .055 * abs(x) ** 1.6; d = s.xy(np.array([x * sz]), np.array([y]))[0]; p = s.ksztalt(d[None])[0]; q = dl * (.65 + .5 * rs.rand()) * (1 - .25 * abs(x)); h = nrm(V(x * 1.5 + rs.randn() * .12, -.55, -.75 + rs.randn() * .12)); L.append([p - d * .01, p + d * .05 + h * q * .4, p + d * .055 + h * q * .75 + V(0, 0, -.02), p + d * .035 + h * q + V(x * .05, 0, -.045 + .03 * abs(x))])
        s.wasy = wlosy('wasy', np.array(L), .0052, m_wlos(kol), s.g)

# ---------- dłoń zrośnięta z przedramieniem ----------
PAL = dict(  # zgięcia [śródręcze, środkowy, końcowy] dla palców: wskazujący..mały, kciuk (odwiedzenie, zgięcie, zgięcie)
    luz=dict(f=[(.35, .45, .3), (.42, .5, .35), (.5, .55, .4), (.58, .6, .4)], k=(.55, .35, .3), roz=.10), plask=dict(f=[(.08, .12, .08), (.06, .1, .08), (.08, .12, .1), (.12, .16, .12)], k=(.75, .15, .1), roz=.16),
    piesc=dict(f=[(1.35, 1.55, 1.0), (1.4, 1.6, 1.0), (1.42, 1.6, 1.), (1.45, 1.6, 1.)], k=(.15, .75, .7), roz=.02), chwyt=dict(f=[(.75, .95, .55), (.8, 1., .6), (.85, 1., .6), (.9, 1.05, .6)], k=(.35, .55, .5), roz=.05),
    wskaz=dict(f=[(.02, .06, .04), (1.3, 1.5, .9), (1.38, 1.55, .9), (1.42, 1.55, .9)], k=(.25, .7, .6), roz=.03), pioro=dict(f=[(.75, .7, .35), (.95, .8, .4), (1.2, 1.1, .6), (1.3, 1.2, .7)], k=(.35, .55, .35), roz=.02),
    szczypta=dict(f=[(.7, .75, .4), (.62, .6, .35), (.55, .5, .3), (.45, .4, .3)], k=(.4, .5, .3), roz=.12), otwarta=dict(f=[(-.08, .1, .08), (-.1, .08, .06), (-.06, .1, .08), (0, .14, .1)], k=(.95, .05, .0), roz=.28))
def mix_poz(a, b, k): return dict(f=[tuple(lerp(x, y, k) for x, y in zip(p, q)) for p, q in zip(a['f'], b['f'])], k=tuple(lerp(x, y, k) for x, y in zip(a['k'], b['k'])), roz=lerp(a['roz'], b['roz'], k))
def stozek(P, a, b, ra, rb):
    ab = b - a; t = np.clip(((P - a) @ ab) / max(1e-9, ab @ ab), 0, 1); return np.linalg.norm(P - a - t[:, None] * ab, axis=1) - (ra + (rb - ra) * t)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
class Dlon:
    """lustro: strona=+1 prawa ręka postaci (kciuk w stronę +X lokalnie). Układ: palce +Y, grzbiet +Z, dłoń w dół."""
    def __init__(s, n, skora='#e8b394', gr=1., paznokcie=None, strona=1, rodzic=None, wlos=0):
        s.gr, s.paz, s.st = gr, paznokcie, strona; s.sk = np.array(hexk(skora)[:3]); s.o = siatka(n, [(0, 0, 0), (0, 0, .001), (0, .001, 0)], [(0, 1, 2)], m_skora(.12), rodzic=rodzic); s.kl = None
    def set(s, nadg, lokiec, poza, palce=None, grzbiet=(0, 0, 1), vox=.0036, rl=(.030, .040)):
        """nadg, lokiec: punkty w świecie; palce: kierunek palców; grzbiet: kierunek grzbietu dłoni"""
        nadg, lokiec = np.array(nadg, float), np.array(lokiec, float); y = nrm(np.array(palce, float)) if palce is not None else nrm(nadg - lokiec); z = np.array(grzbiet, float); z = nrm(z - (z @ y) * y); x = np.cross(y, z) * s.st; Rm = np.stack([x, y, z], 0); L = Rm @ (lokiec - nadg)
        L = np.round(L / .008) * .008; kl = (tuple(np.round(L, 3)), str(poza), s.gr); 
        if kl != s.kl: s.siatkuj(L, PAL[poza] if isinstance(poza, str) else poza, vox, rl); s.kl = kl
        s.Rm, s.nadg = Rm, nadg; m = np.eye(4); m[:3, :3] = Rm.T; m[:3, 3] = nadg; s.o.matrix_world = Matrix(m.tolist()) if s.o.parent is None else s.o.parent.matrix_world @ Matrix(m.tolist()); s.mac = m
    def punkt(s, q): return s.Rm.T @ np.array(q, float) * 1. + s.nadg
    def siatkuj(s, L, p, vox, rl):
        g = s.gr; C = []; add = lambda a, b, ra, rb, k=.010: C.append((np.array(a, float), np.array(b, float), ra, rb, k)); W = V(0, 0, 0)
        add(L, W, rl[1] * g, rl[0] * g * .92, .02); 
        for x, ll in ((.030, .082), (.010, .088), (-.012, .084), (-.031, .074)): add((x * .55 * g, .012, 0), (x * g, ll * .93 * g, .002), .0185 * g, .0135 * g, .016)
        add((.012 * g, .018 * g, -.008 * g), (.034 * g, .046 * g, -.010 * g), .019 * g, .0165 * g, .016); Nk = []; s.kon = []
        for i, (x, y0, l, r) in enumerate(((.030, .080, .076, .0112), (.010, .087, .084, .0116), (-.012, .083, .078, .0110), (-.031, .073, .062, .0100))):
            a = V(x, y0, .002) * g; roz = (1.5 - i) * p['roz']; an = 0; r *= g
            for q, (cz, kr) in enumerate(((.45, 1.), (.31, .93), (.24, .84))): an += p['f'][i][q]; d = V(math.sin(roz) * math.cos(an), math.cos(roz) * math.cos(an), -math.sin(an)); b = a + d * l * g * cz; add(a, b, r * kr, r * kr * .93, .0055 if q else .009); a = b
            n = V(math.sin(roz) * math.sin(an), math.cos(roz) * math.sin(an), math.cos(an)); Nk.append((a - d * .002 * g + n * r * .82, d, n)); s.kon.append(a)
        a = V(.036, .040, -.010) * g; od = p['k'][0]; d0 = nrm(V(math.sin(od) * 1., math.cos(od), -.35)); c = nrm(V(-1., .15, -.25)); 
        for q, (l, r) in enumerate(((.036, .0142), (.030, .0128))): f = p['k'][1 + q] + (p['k'][1] * .6 if q else 0); d = nrm(d0 * math.cos(f) + c * math.sin(f)); b = a + d * l * g; add(a, b, r * g, r * g * .92, .010 if not q else .006); a = b
        n = nrm(np.cross(np.cross(d, V(.5, -.2, 1)), d)); Nk.append((a + n * .010 * g, d, n)); s.kon.append(a)
        P = np.array([q for x in C for q in x[:2]]); lo = P.min(0) - .045 * g; hi = P.max(0) + .045 * g; ax = [np.arange(lo[i], hi[i], vox) for i in range(3)]; D = np.ones([len(q) for q in ax], 'f4')
        for a, b, ra, rb, k in C:
            m_ = max(ra, rb) + k * g + vox * 2; I = [slice(max(0, int((min(a[i], b[i]) - m_ - lo[i]) / vox)), int((max(a[i], b[i]) + m_ - lo[i]) / vox) + 2) for i in range(3)]; gx, gy, gz = (ax[i][I[i]].astype('f4').reshape([-1 if j == i else 1 for j in range(3)]) for i in range(3)); ba = (b - a).astype('f4'); px, py, pz = gx - a[0], gy - a[1], gz - a[2]; h_ = np.clip((px * ba[0] + py * ba[1] + pz * ba[2]) / float(ba @ ba), 0, 1); q = np.sqrt((px - ba[0] * h_) ** 2 + (py - ba[1] * h_) ** 2 + (pz - ba[2] * h_) ** 2) - (ra + (rb - ra) * h_); D[I[0], I[1], I[2]] = smin(D[I[0], I[1], I[2]], q, k * g)
        v, f, _, _ = marching_cubes(D, 0, spacing=(vox,) * 3); v = v + lo; v[:, 0] *= 1
        K = np.tile(s.sk, (len(v), 1)); ru = np.array(hexk('#c8604e')[:3])
        for i, (c0, d, n) in enumerate(Nk):
            q = np.exp(-(np.linalg.norm(v - c0 + d * .004 * g, axis=1) / (.015 * g)) ** 2) * .35; K = K * (1 - q[:, None]) + ru * q[:, None]; h = v - c0; r2 = (np.linalg.norm(h - (h @ d)[:, None] * d, axis=1) / (.0078 * g)) ** 2 + ((h @ d) / (.0105 * g)) ** 2; ok = (r2 < 1) & (h @ n > -.0045 * g); K[ok] = np.array(hexk(s.paz or '#f0c0ac')[:3])
        for q in Nk[:4]: pass
        m = s.o.data; m.clear_geometry(); m.from_pydata(v.tolist(), [], (f[:, ::-1] if s.st > 0 else f[:, ::-1]).tolist()); a = m.color_attributes.new('kol', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[K, np.ones(len(K))].ravel()); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); m.update()
def lokiec(bark, nadg, a, b, kier_):
    """dwukostna ręka: gdzie jest łokieć (kier_ = w którą stronę się zgina)"""
    bark, nadg = np.array(bark, float), np.array(nadg, float); d = nadg - bark; L = np.linalg.norm(d); L2 = min(L, (a + b) * .999); u = d / max(L, 1e-9); x = (a * a - b * b + L2 * L2) / (2 * L2); h = math.sqrt(max(0, a * a - x * x)); k = np.array(kier_, float); k = nrm(k - (k @ u) * u); return bark + u * x + k * h, bark + u * L2
