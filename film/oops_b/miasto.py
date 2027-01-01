"""Miasteczko Oops Town: domki, wieża, piekarnia, drzewa, girlandy, tort. Własny projekt."""
from lud import *; rng = np.random.RandomState(4)
@raz
def tynk(kol): m = M('ty'); n = m.szum(5, 5); m.pb(kol=m.mix(m.math('MULTIPLY', n.outputs[0], .45), hexk(kol), tuple(x * .68 for x in hexk(kol)[:3]) + (1,)), szor=.85, norm=m.bump(m.szum(30, 4), .25, .02)); return m.m
@raz
def drewno(kol): m = M('dr'); c = m.w('TexCoord'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (9, 9, 1.2); m.t.links.new(c.outputs['Object'], mp.inputs[0]); n = m.w('TexNoise'); n.inputs['Detail'].default_value = 4; m.t.links.new(mp.outputs[0], n.inputs['Vector']); m.pb(kol=m.mix(n.outputs[0], tuple(x * .6 for x in hexk(kol)[:3]) + (1,), hexk(kol)), szor=.6, norm=m.bump(n, .4, .02)); return m.m
def gront():
    m = M('bruk'); c = m.w('TexCoord'); v = m.w('TexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 2.2; v.inputs['Randomness'].default_value = .55; m.t.links.new(c.outputs['Object'], v.inputs['Vector']); q = m.w('TexVoronoi'); q.inputs['Scale'].default_value = 2.2; q.inputs['Randomness'].default_value = .55; m.t.links.new(c.outputs['Object'], q.inputs['Vector']); s = m.w('SeparateColor'); m.t.links.new(q.outputs['Color'], s.inputs[0]); e = m.rampa(v.outputs[0], (.0, (0, 0, 0, 1)), (.07, (1, 1, 1, 1))); k = m.mix(s.outputs[0], hexk('#e6c49a'), hexk('#c99a78')); m.pb(kol=m.mix(e, hexk('#9a7558'), k), szor=.75, norm=m.bump(e, .8, .04)); o = pudlo('grunt', 60, 60, .1, m.m, (0, 10, -.05)); return o
def scal(L):
    """wiele brył w jedną (szybkość)"""
    return L
def okno(g, x, y, z, w=.72, h=.95, okien='#3f7fb8', ram='#fff8ea', swiat=False, kwiaty=True):
    pudlo('ram', w + .18, .12, h + .18, mat(ram, .6), (x, y, z), faz=.03, rodzic=g); pudlo('szy', w, .14, h, mat('#ffd27a', .3, ems=1.4) if swiat else mat('#86c5ea', .08, lak=1.), (x, y - .01, z), rodzic=g); pudlo('sz1', .05, .17, h, mat(ram, .6), (x, y - .01, z), rodzic=g); pudlo('sz2', w, .17, .05, mat(ram, .6), (x, y - .01, z + .08), rodzic=g)
    for q in (-1, 1): pudlo('okn', .30, .08, h + .12, drewno(okien), (x + q * (w / 2 + .27), y - .03, z), faz=.02, rodzic=g); [pudlo('lis', .22, .11, .035, drewno(okien), (x + q * (w / 2 + .27), y - .04, z - h / 2 + .1 + i * .14), faz=.01, rodzic=g) for i in range(int(h / .14))]
    if kwiaty: pudlo('skrz', w + .1, .26, .2, drewno('#a8643a'), (x, y - .17, z - h / 2 - .2), faz=.03, rodzic=g); [bryla('kw', .10, .10, .09, mat(('#ff5f7a', '#ffd23f', '#ff8fc0', '#4fa84a')[i % 4], .6), g, (x - w / 2 + i * w / 6, y - .2 + .05 * (i % 2), z - h / 2 - .05 + .03 * (i % 3)), e=2, k=6) for i in range(7)]
def dachowki(g, w, d, z, h, kol, x=0, y=0):
    """dwuspadowy dach z zaokrąglonymi dachówkami, kalenica wzdłuż x"""
    L = np.hypot(d / 2 + .25, h); al = np.arctan2(h, d / 2 + .25); ny = int(L / .30); nx = int((w + .5) / .30); V_, F_, n0 = [], [], 0; P, F = kostka(.165, .20, .045, 2.6, 7)
    for s in (-1, 1):
        for j in range(ny):
            for i in range(nx + j % 2):
                u = (j + .5) * .30; X = -(w + .5) / 2 + (i + .5 - .5 * (j % 2)) * (w + .5) / nx; q = P.copy(); q[:, 2] += -q[:, 1] * .16; c, sn = np.cos(al), np.sin(al); yy = -(u + .0) + q[:, 1]; V_.append(np.stack([X + q[:, 0], s * -(yy * c - q[:, 2] * sn) * -1 if False else s * (-(u - q[:, 1]) * c * -1 - q[:, 2] * sn * -1), h - u * sn + q[:, 1] * sn + q[:, 2] * c], 1)); F_ += [tuple(n0 + k for k in (f if s < 0 else f[::-1])) for f in F]; n0 += len(P)
    m = M('dach'); a = m.w('VertexColor'); a.layer_name = 'kol'; m.pb(kol=a.outputs[0], szor=.55, lak=.15); B = hexk(kol)[:3]; K = np.concatenate([np.tile(np.array(B) * f, (len(P), 1)) for f in rng.uniform(.72, 1.18, len(V_))]).clip(0, 1); o = siatka('dachy', np.concatenate(V_), F_, m.m, kol=K, rodzic=g); o.location = (x, y, z); rura('kal', [(-(w + .6) / 2 + x, y, z + h + .04), (x, y, z + h + .04), ((w + .6) / 2 + x, y, z + h + .04)], .11, mat(kol, .6), 12, rodzic=g)
    for sx in (-1, 1): siatka('szcz', [(x + sx * w / 2, y - d / 2, z), (x + sx * w / 2, y + d / 2, z), (x + sx * w / 2, y, z + h * .96)], [(0, 1, 2)], tynk('#f6e2c0'), rodzic=g, gladka=False)
def dom(x, y, w, h, kol, dach, rot=0., pietra=2, okien='#3f7fb8', d=3., swiat=(), drzwi='#b5482f'):
    g = pusty('dom', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); pudlo('sci', w, d, h, tynk(kol), (0, 0, h / 2), faz=.06, rodzic=g); pudlo('cok', w + .1, d + .1, .5, tynk('#c9a888'), (0, 0, .25), faz=.05, rodzic=g); [pudlo('bel', .16, .1, h, drewno('#fff3df'), (q * (w / 2 - .05), -d / 2 - .02, h / 2), faz=.02, rodzic=g) for q in (-1, 1)]; pudlo('gzy', w + .2, d + .2, .16, mat('#fff3df', .6), (0, 0, h), faz=.04, rodzic=g); dachowki(g, w, d, h + .06, 1.5, dach); pudlo('kom', .5, .5, 1.3, tynk('#c56a4c'), (w * .28, .2, h + 1.5), faz=.04, rodzic=g); n = max(1, int(w / 1.5))
    for p in range(pietra):
        for i in range(n):
            X = (i - (n - 1) / 2) * (w / n); Z = 1.5 + p * (h - 1.2) / pietra
            if p == 0 and i == n // 2: pudlo('odr', 1.0, .14, 2.0, mat('#fff3df', .6), (X, -d / 2 - .02, 1.05), faz=.05, rodzic=g); pudlo('drz', .8, .16, 1.85, drewno(drzwi), (X, -d / 2 - .04, .97), faz=.05, rodzic=g); bryla('gal', .05, .05, .05, mat('#ffd04a', .2, met=.9), g, (X + .28, -d / 2 - .16, .95), e=2, k=6); continue
            okno(g, X, -d / 2 - .02, Z, okien=okien, swiat=(p, i) in swiat)
    return g
def markiza(g, x, y, z, w, d=1.0, k1='#ff6f91', k2='#fff8ea', n=9):
    for i in range(n):
        u = np.linspace(0, 1, 9)[:, None]; v = np.linspace(-.5, .5, 7)[None]; X = x - w / 2 + (i + .5 + v) * w / n + 0 * u; Y = y - d * u + 0 * v; Z = z - .55 * u ** 1.3 + .035 * np.cos(v * pi) + 0 * u; P = np.stack([X, Y, Z], -1); f = np.stack([X[-1:], Y[-1:] - .01, Z[-1:] - .20 * np.sqrt(np.clip(1 - (2 * v) ** 2, 0, 1)) - .06], -1); P = np.concatenate([P, f]); o = siatka('mark', P.reshape(-1, 3), siec(10, 7), tkan((k1, k2)[i % 2], 12, .2), rodzic=g); o.modifiers.new('s', 'SOLIDIFY').thickness = .04
def piekarnia(x, y, rot=0.):
    g = dom(x, y, 5.4, 4.6, '#ffdf9a', '#e8546a', rot, 2, '#3aa79a', swiat=((1, 0), (1, 2)), drzwi='#2f8f8a'); yy = -1.5; pudlo('szyld', 4.7, .18, .86, drewno('#7a3f22'), (0, yy - .42, 5.20), faz=.08, rodzic=g); pudlo('szyl2', 4.5, .2, .70, mat('#fff4dc', .5), (0, yy - .44, 5.20), faz=.06, rodzic=g); tekst('OOPS! BAKERY', .62, mat('#e5395a', .3, lak=.6), g, (0, yy - .57, 5.17), gr=.03, faz=.006); markiza(g, 0, yy - .05, 2.55, 5.2); [bryla('zar', .07, .07, .09, mat('#ffe09a', .3, ems=5.), g, (-2.35 + i * .47, yy - .48, 5.70), e=2, k=6) for i in range(11)]
    P, T = paczek(.75, .30); o = siatka('pacz', P[0], P[1], mat('#e0a052', .6), rodzic=g); o.location = (0, yy - .40, 6.62); o.rotation_euler = (pi / 2, 0, 0); o = siatka('luk', T[0], T[1], mat('#ff7fb0', .2, lak=1.), rodzic=g); o.location = (0, yy - .40, 6.62); o.rotation_euler = (pi / 2, 0, 0); rs = np.random.RandomState(1)
    for i in range(46): a, b = rs.rand() * 6.28, rs.uniform(-.7, .7); bryla('pos', .065, .022, .022, mat(('#fff', '#ffe04a', '#5ad0ff', '#8be06a', '#ff5050')[i % 5] if i % 5 else '#ffffff', .4), g, ((.75 + .30 * np.sin(b)) * np.cos(a), yy - .40 - .345 * np.cos(b), 6.62 + (.75 + .30 * np.sin(b)) * np.sin(a)), (0, rs.rand() * 3, 0), 2.4, 5)
    return g
def paczek(R, r):
    u = np.arange(48) * 2 * pi / 48; out = []
    for rr, a in ((r, None), (r * 1.10, 1)):
        v = np.arange(20) * 2 * pi / 20 if a is None else np.linspace(.06, pi - .06, 16); U, W_ = np.meshgrid(u, v, indexing='ij'); W2 = W_ if a is None else pi / 2 + (W_ - pi / 2) * (1 + .12 * np.sin(U * 7)) * .98; out.append((np.stack([(R + rr * np.cos(W2)) * np.cos(U), (R + rr * np.cos(W2)) * np.sin(U), rr * np.sin(W2)], -1).reshape(-1, 3), [f[::-1] for f in (siec(48, 20, True, True) if a is None else siec(48, 16, True, False))]))
    return out
def wieza(x, y, h=9.5, w=2.3):
    g = pusty('wie', None, (x, y, 0)); pudlo('t', w, w, h, tynk('#fff0d2'), (0, 0, h / 2), faz=.08, rodzic=g); [pudlo('nar', .32, .32, h, tynk('#f2b98a'), (a * w / 2, b * w / 2, h / 2), faz=.05, rodzic=g) for a in (-1, 1) for b in (-1, 1)]; [pudlo('gz', w + .6, w + .6, .22, mat('#fff8ea', .6), (0, 0, z), faz=.05, rodzic=g) for z in (h * .64, h)]; zz = h * .82; toczone('ob', [(1.02, 0), (1.06, .08), (1.02, .20), (.92, .22), (.90, .14), (0, .14)], mat('#f0b43a', .25, met=.85), 48, (0, -w / 2, zz), g, (pi / 2, 0, 0)); toczone('tar', [(.92, .0), (.92, .15), (0, .15)], mat('#fffdf5', .4), 48, (0, -w / 2, zz), g, (pi / 2, 0, 0))
    for i in range(12): a = i * pi / 6; pudlo('kr', .07 if i % 3 else .11, .05, .17 if i % 3 else .24, mat('#33261f', .5), (.76 * np.sin(a), -w / 2 - .17, zz + .76 * np.cos(a)), (0, a, 0), rodzic=g)
    for a, l, b in ((.0, .62, .07), (-pi / 2.2, .44, .10)): pudlo('ws', b, .05, l, mat('#33261f', .5), (l / 2 * np.sin(a), -w / 2 - .20, zz + l / 2 * np.cos(a)), (0, a, 0), faz=.02, rodzic=g)
    loft('hel', [(h + .1, w * .72, w * .72), (h + .9, w * .52, w * .52), (h + 2.2, w * .2, w * .2), (h + 3.2, .03, .03)], mat('#3f9fd0', .45, lak=.3, bump=.05, sk=9), g, 4., 96, prazki=.012, ile=24); bryla('kul', .17, .17, .17, mat('#ffd04a', .2, met=.9), g, (0, 0, h + 3.3), e=2, k=8); okno(g, 0, -w / 2 - .02, h * .42, kwiaty=True, okien='#d8573f'); return g
def drzewo(x, y, s=1., kol='#5fb54a', z=0):
    g = pusty('drz', None, (x, y, z)); g.scale = (s,) * 3; loft('pien', [(0, .28, .28), (.3, .19, .19), (1.6, .16, .16), (2.1, .2, .2)], drewno('#8a5a34'), g, 2.); rs = np.random.RandomState(int(abs(x * 7 + y * 3))); m = M('lis'); n = m.szum(9, 5); m.pb(kol=m.mix(n.outputs[0], tuple(c * .62 for c in hexk(kol)[:3]) + (1,), tuple(min(1, c * 1.35) for c in hexk(kol)[:3]) + (1,)), szor=.75, sss=.1, norm=m.bump(n, .9, .10))
    for i in range(9): a = i * 2.4; r = .62 * (i > 0); R_ = rs.uniform(.55, .8); P, F = kostka(R_, R_, R_ * .9, 2.2, 14); q = 1 + .07 * np.sin(P[:, 0] * 9 + i) * np.sin(P[:, 1] * 8) * np.sin(P[:, 2] * 9 + i); o = siatka('kor', P * q[:, None], F, m.m, rodzic=g, sub=1); o.location = (r * np.cos(a), r * np.sin(a), 2.5 + (.55 if i % 3 == 0 else 0) + rs.uniform(-.2, .3))
def chmura(x, y, z, s=1.):
    g = pusty('ch', None, (x, y, z)); g.scale = (s,) * 3; m = M('chm'); m.pb(kol=hexk('#ffffff'), szor=.9, em=hexk('#fff3ea'), ems=.45, sss=.2); rs = np.random.RandomState(int(abs(x * 3) + z)); [kula('c', rs.uniform(.75, 1.35) * (1 - abs(i - 3) * .12), m.m, g, ((i - 3) * .82, rs.uniform(-.3, .3), rs.uniform(-.1, .45) * (3 - abs(i - 3)) / 2), (1, .8, .82)) for i in range(7)]
def girlanda(a, b, zwis=.8, n=14, sw=False, K=('#ff5a5f', '#ffd23f', '#35c0c8', '#8d5bd8', '#7ccf4f', '#ff8fc0'), s=.34):
    a, b = V(*a), V(*b); f = lambda t: a + (b - a) * t + V(0, 0, -1) * zwis * 4 * t * (1 - t); t = np.linspace(0, 1, 40); rura('sz', np.array([f(x) for x in t]), .016, mat('#fff4dc', .6), 6); u = nrm((b - a) * V(1, 1, 0))
    for i in range(n):
        p = f((i + .5) / n)
        if sw: kula('zr', .075, mat(('#ffd98a', '#ffc36a')[i % 2], .2, ems=7.), None, tuple(p + V(0, 0, -.10)), (1, 1, 1.25)); continue
        w = s; q = .05 * np.sin(i * 2.1); P = np.array([p - u * w / 2, p + u * w / 2, p + V(0, q, -w * 1.25)]); o = siatka('ch', P, [(0, 1, 2)], tkan(K[i % len(K)], 20, .2), gladka=False); o.modifiers.new('s', 'SOLIDIFY').thickness = .03
def plomien(g, p, s=1.):
    m = m_swieci; kula('pl', .050 * s, m('#ff9a10', 4.), g, (p[0], p[1], p[2] + .045 * s), (.8, .8, 1.9), 10); kula('pl2', .026 * s, m('#ffe890', 9.), g, (p[0], p[1] - .012, p[2] + .04 * s), (1, 1, 1.9), 8)
def tort(loc, n=70):
    g = pusty('tort', None, loc); kr = mat('#fff3e0', .35, lak=.35, sss=.15, bump=.12, sk=9, var=.02); roz = mat('#ff86b4', .28, lak=.7, sss=.12); nieb = mat('#6fd0ee', .3, lak=.6, sss=.1); z = 0; tor = [(1.30, .62, '#ffd9e6', roz), (.98, .55, '#fff3dc', nieb), (.66, .50, '#ffe3a0', roz)]; S_ = []; rs = np.random.RandomState(7); toczone('pat', [(1.62, 0), (1.66, .04), (1.60, .08), (0, .08)], mat('#ffffff', .15, lak=1.), 64, (0, 0, -.08), g)
    for R, h, kol, pol in tor:
        toczone('p', [(R, 0), (R + .015, .05), (R, h - .09), (R - .03, h - .025), (R - .10, h), (0, h)], mat(kol, .4, sss=.15, bump=.1, sk=8, var=.03), 72, (0, 0, z), g); a = np.linspace(0, 2 * pi, 289)[:-1]; d = (.13 + .10 * np.abs(np.sin(a * round(R * 7))) ** 1.5 + .05 * np.sin(a * 5 + R)); v = np.linspace(0, 1, 9)[:, None]; RR = (R + .035) * np.ones_like(d) + .030 * np.sin(v * pi) * 1.; Z = z + h + .022 - .03 * (1 - np.cos(v * 1.5)) - v * d; P = np.stack([RR * np.cos(a), RR * np.sin(a), Z], -1); top = np.stack([(R - .05) * np.cos(a), (R - .05) * np.sin(a), np.full_like(a, z + h + .034)], -1)[None]; cen = np.stack([.01 * np.cos(a), .01 * np.sin(a), np.full_like(a, z + h + .034)], -1)[None]; siatka('pol', np.concatenate([cen, top, P]).reshape(-1, 3), siec(11, 288, zv=True), pol, rodzic=g)
        for i in range(int(R * 20)): w = i * 2 * pi / int(R * 20); [kula('krem', .085 - .024 * j, kr, g, ((R + .05) * np.cos(w), (R + .05) * np.sin(w), z + .05 + .055 * j), (1, 1, .8), 10) for j in range(2)]
        for i in range(int(R * 26)): w, zz = rs.rand() * 6.28, z + rs.uniform(.16, h - .30); bryla('pos', .042, .016, .016, mat(('#ff5a5f', '#ffd23f', '#35c0c8', '#8d5bd8', '#7ccf4f')[i % 5], .4), g, ((R + .012) * np.cos(w), (R + .012) * np.sin(w), zz), (rs.rand(), rs.rand() * 3, w + pi / 2), 2.4, 5)
        S_.append((R, z + h + .03)); z += h
    il = (30, 23, n - 53); K = ('#ff5a5f', '#35a7e8', '#ffc21f', '#8d5bd8', '#6cc24a', '#ff7fb5')
    for (R, zz), k in zip(S_, il):
        for i in range(k):
            w = i * 2 * pi / k + R; r = R - (.10 if R > .7 else .11 + .24 * (i % 2)); x, y = r * np.cos(w), r * np.sin(w); H = .30; swieca(g, (x, y, zz), H, K[i % 6]); plomien(g, (x, y, zz + H + .05))
    zl = mat('#ffc62a', .22, met=.75, lak=1.); tekst('70', 1.0, zl, g, (-.22, -2.06, -.56), gr=.05, faz=.02); return g, z
def swieca(g, p, H, kol, r=.038):
    v = np.linspace(0, 1, 22)[:, None]; a = np.arange(14) * 2 * pi / 14; P = np.stack([p[0] + r * np.cos(a) * np.ones_like(v), p[1] + r * np.sin(a) * np.ones_like(v), p[2] + H * v + 0 * a], -1); uv = np.stack([a / 6.283 + 0 * v, v + 0 * a], -1); siatka('sw', P.reshape(-1, 3), [f[::-1] for f in siec(22, 14, zv=True)] + [tuple(21 * 14 + i for i in range(14))], swm(kol), uv=uv.reshape(-1, 2), rodzic=g); rura('kn', [(p[0], p[1], p[2] + H), (p[0], p[1], p[2] + H + .03), (p[0], p[1], p[2] + H + .06)], .007, mat('#2a2018', .9), 6, rodzic=g)
@raz
def swm(kol): m = M('swm'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], s.inputs[0]); a = m.math('SINE', m.math('MULTIPLY', m.math('ADD', s.outputs[1], m.math('MULTIPLY', s.outputs[0], .25)), 6.283 * 4)); m.pb(kol=m.mix(m.math('GREATER_THAN', a, 0), hexk('#fffaf0'), hexk(kol)), szor=.35, lak=.3, sss=.15); return m.m
def latarnia(x, y):
    g = pusty('lat', None, (x, y, 0)); m = mat('#3b4a5a', .4, met=.5); toczone('sl', [(.20, 0), (.20, .12), (.10, .25), (.06, .5), (.05, 3.4), (.10, 3.5), (.16, 3.55)], m, 20, (0, 0, 0), g); loft('kl', [(3.55, .15, .15), (4.0, .23, .23)], mat('#ffe2a0', .2, ems=2.2), g, 5., 20); loft('da', [(4.0, .30, .30), (4.12, .24, .24), (4.35, .04, .04)], m, g, 5., 20)

def wzgorze():
    """zielone wzgórza z rzędami domków: głębia jak w prawdziwym miasteczku"""
    tr = M('tr'); n = tr.szum(3, 5); tr.pb(kol=tr.mix(n.outputs[0], hexk('#5fae42'), hexk('#a8d85a')), szor=.9); rs = np.random.RandomState(12)
    f = lambda x, y: np.clip((y - 19) / 30, 0, 1) ** 1.1 * 12 + 1.3 * np.sin(x * .21 + 1) * np.clip((y - 19) / 12, 0, 1); u, v = np.meshgrid(np.linspace(-38, 38, 70), np.linspace(18.5, 62, 46), indexing='ij'); siatka('wz', np.stack([u, v, f(u, v) - .05], -1).reshape(-1, 3), siec(70, 46), tr.m)
    K = ['#ffb3a0', '#8fd0e8', '#ffe08a', '#c8b0f0', '#bfe6a8', '#ffc9dc', '#fff0d2']; D = ['#d8503a', '#e8743a', '#3fa88a', '#5a78c8', '#8a5ac8', '#e8546a']
    for j, y in enumerate((25, 31, 37.5, 44)):
        for i in range(-3, 4):
            x = i * 5.6 + (j % 2) * 2.8 + rs.uniform(-.6, .6)
            if abs(x) > 5 + y * .33: continue
            g = dom(x, y, 3.6, rs.uniform(3.8, 5.2), K[rs.randint(7)], D[rs.randint(6)], rs.uniform(-.2, .2)); g.location.z = float(f(x, y)) - .2
            drzewo(x + 2.8, y - .6, rs.uniform(.9, 1.25), ('#6cc24f', '#8ccf4a', '#55ab50')[rs.randint(3)], float(f(x + 2.8, y)) - .1)

def niebo(sila=1.):
    """czyste, letnie niebo: głęboki błękit u góry, jasny i ciepły horyzont"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x); c, s, r, b, o = N('TexCoord'), N('SeparateXYZ'), N('ValToRGB'), N('Background'), N('OutputWorld'); t.links.new(c.outputs['Generated'], s.inputs[0]); t.links.new(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .0; e[0].color = hexk('#d9f0ff'); e[1].position = .75; e[1].color = hexk('#0a5fd6'); q = e.new(.16); q.color = hexk('#7cc8ff'); q = e.new(.36); q.color = hexk('#2c8cf0'); t.links.new(r.outputs[0], b.inputs[0]); b.inputs[1].default_value = sila; t.links.new(b.outputs[0], o.inputs[0])
