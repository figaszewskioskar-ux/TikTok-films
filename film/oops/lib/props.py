"""Props and effects: umbrellas, rain, bursts, mop, worm, puddle."""
from .core import *
class Umbrella:
    """handle bottom at the origin, shaft along +Z. k: 0 closed .. 1 open"""
    N, S = 8, 7
    def __init__(s, cols, inner=None, shaft=1.0, rad=.66, handle='#a8683a'):
        s.col = group('umb'); s.L, s.rad = shaft, rad; s.root = empty(); h = mat(handle, .5); tube([(0, 0, .02), (0, 0, shaft + .07)], .013 * (1.5 if shaft > 1.2 else .6 if shaft < .6 else 1), mat('#e9e4ee', .35), s.root); a = np.linspace(0, pi, 9); r = .055; tube([(0, 0, .22), (0, 0, .05)] + [(0, r * math.cos(x) - r, -r * math.sin(x) + .03) for x in a[1:]], .022 * (1.25 if shaft > 1.2 else .6 if shaft < .6 else 1), h, s.root, seg=10); ball(.022, h, s.root, T(0, 0, shaft + .08), 10)
        n, m = s.N * 4, s.S; f = []; mi = []; s.off = n * m
        for q in range(2):
            for i in range(m - 1):
                for j in range(n): v = [i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j]; f.append([x + q * s.off for x in (v if q else v[::-1])]); mi.append((j // 4) % s.N + q * s.N)
        C = [mat(cols[i % len(cols)], .6) for i in range(s.N)]; I = [mat((inner or cols)[i % len(inner or cols)], .7, .12 if inner else 0) for i in range(s.N)]; s.can = mesh([(0, 0, 0)] * (2 * n * m), f, C + I, s.root, smooth=True, mi=mi); CUR['col'] = None; s.k = None; s.shape(0.)
    def shape(s, k):
        k = round(k, 3)
        if k == s.k: return
        s.k = k; n, m = s.N * 4, s.S; u = np.linspace(0, 1, 40); th = np.radians(lerp(5 - 3 * u, 82 - 52 * u, k)); ln = s.rad * 1.18; st = ln / 39; r = np.r_[0, np.cumsum(np.sin(th[1:]) * st)]; z = np.r_[0, -np.cumsum(np.cos(th[1:]) * st)]; i = np.linspace(0, 39, m).astype(int); r, z = r[i] + .012, z[i]; j = np.arange(n); a = j * 2 * pi / n; fr = (j % 4) / 4; sc = np.sin(fr * pi) * (.10 * k) ; w = np.linspace(0, 1, m)[:, None]
        rr = r[:, None] * (1 - sc[None] * w); zz = z[:, None] + sc[None] * w * s.rad * .55 + 0 * a[None]; rr = rr + (1 - k) * .012 * np.sin(fr * pi)[None]; tw = (1 - k) * .5 * w; v = np.stack([rr * np.cos(a + tw), rr * np.sin(a + tw), zz + s.L + .03], -1).reshape(-1, 3); d = .008; v2 = np.stack([rr * .99 * np.cos(a + tw), rr * .99 * np.sin(a + tw), zz + s.L + .03 - d], -1).reshape(-1, 3); setv(s.can, np.r_[v, v2])
    def at(s, pos, tx=0., ty=0., yaw=0.): s.M = T(*pos) @ R('Z', yaw) @ R('X', tx) @ R('Y', ty); s.root.matrix_basis = s.M
    def grip(s, z): return ('w', s.M @ Vector((0, 0, z)))
    def show(s, v): s.col.hide_render = not v
class Rain:
    """drops fall in a box around the camera target and stop on open umbrellas; rings on the ground"""
    ND, NR = 620, 90
    def __init__(s):
        s.col = group('rain'); n = s.ND; g = np.random.default_rng(3); s.p = g.random((n, 3)); s.v = .8 + .4 * g.random(n); f = [[i * 8 + x for x in q] for i in range(n) for q in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0))]; s.o = mesh(np.zeros((n * 8, 3)), f, mat('#bfe4ff', .2, .25, name='rain')); a = np.arange(8) * pi / 4; s.ring = np.r_[np.c_[np.cos(a), np.sin(a), a * 0], np.c_[np.cos(a) * .72, np.sin(a) * .72, a * 0]]; s.rp = g.random((s.NR, 4)); s.r = mesh(np.zeros((s.NR * 16, 3)), [[i * 16 + x for x in (j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j)] for i in range(s.NR) for j in range(8)], mat('#eaf7ff', .3, .4, name='ring')); CUR['col'] = None; s.sh = []; s.amt = 0
    def tick(s, t, c, amt=1., box_=(7., 8., 6.5), stop=None, cam=None):
        s.col.hide_render = amt <= 0
        if amt <= 0: return
        b = np.array(box_); tt = t if stop is None else min(t, stop); q = s.p.copy(); q[:, 2] = (q[:, 2] - tt * s.v * 11 / b[2]) % 1; p = (q - [.5, .5, 0]) * b + [c[0], c[1], 0]; on = np.arange(s.ND) < s.ND * amt
        if cam is not None: on &= np.hypot(p[:, 0] - cam[0], p[:, 1] - cam[1]) > 1.5
        for x, y, z, r in s.sh: on &= ~((np.hypot(p[:, 0] - x, p[:, 1] - y) < r) & (p[:, 2] < z))
        w, l = .0042, .26 * (.7 + .5 * s.v); k = np.array([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (-.3, -.3, 1), (.3, -.3, 1), (.3, .3, 1), (-.3, .3, 1)]); v = p[:, None] + k[None] * np.stack([np.full(s.ND, w), np.full(s.ND, w), l], -1)[:, None] * on[:, None, None]; v[~on] = [0, 0, -9]; setv(s.o, v.reshape(-1, 3))
        ph = (t * 2.4 + s.rp[:, 2]) ; cy = np.floor(ph); k = ph - cy; h = lambda a: (np.sin(a) * 43758.5453) % 1; x = (h(s.rp[:, 0] * 91 + cy * 7.3) - .5) * b[0] + c[0]; y = (h(s.rp[:, 1] * 57 + cy * 3.1) - .5) * b[1] + c[1]; on = (np.arange(s.NR) < s.NR * amt)
        for a, d, z, r in s.sh: on &= np.hypot(x - a, y - d) > r
        rr = (.02 + .10 * k) * on; v = s.ring[None] * rr[:, None, None] * np.where(np.arange(16) < 8, 1, 1)[None, :, None]; v = v + np.stack([x, y, np.where(on & (k < .75), .012, -2.)], -1)[:, None]; setv(s.r, v.reshape(-1, 3))
class Burst:
    """confetti pop"""
    def __init__(s, n=26): s.col = group('burst'); C = ['#ffd15a', '#ff6f7d', '#4fc3f0', '#54c46a', '#b06cf0', '#ffffff']; s.o = [box(.07, .025, .07, mat(C[i % 6], .5, .35, name='conf'), None, r=.012) for i in range(n)]; CUR['col'] = None; s.show(False)
    def show(s, v): s.col.hide_render = not v
    def tick(s, t, pos, size=1., life=.9):
        on = 0 <= t < life; s.show(on)
        if on:
            for i, o in enumerate(s.o): a = i * 2.39996; e = -.2 + 1.1 * rnd(i); d = size * (1.1 + .7 * rnd(i + 50)) * (1 - math.exp(-5 * t)); g = -1.6 * t * t; c = math.cos(e); k = max(0, 1 - (t / life) ** 3) * size; o.matrix_basis = T(pos[0] + math.cos(a) * c * d, pos[1] + math.sin(a) * c * d, max(.03, pos[2] + math.sin(e) * d + g)) @ R('Z', a + 7 * t) @ R('X', i + 9 * t) @ Sc(k, k, k)
class Splash(Burst):
    def __init__(s, n=22): s.col = group('splash'); s.o = [box(.06, .06, .09, mat('#bfe9ff', .15, .3, name='spl'), None, r=.025) for i in range(n)]; CUR['col'] = None; s.show(False)
class Prop:
    def __init__(s, f): s.col = group('prop'); s.root = empty(); f(s); CUR['col'] = None
    def at(s, pos, yaw=0., tx=0., ty=0., k=1.): s.M = T(*pos) @ R('Z', yaw) @ R('X', tx) @ R('Y', ty) @ Sc(k, k, k); s.root.matrix_basis = s.M
    def grip(s, *v): return ('w', s.M @ Vector(v))
    def show(s, v): s.col.hide_render = not v
def mop(s):
    from .cast import Face
    box(.05, .05, 1.0, mat('#c98a4b', .6), s.root, None, .015, org='b'); w = mat('#f4ecd8', .95); box(.34, .28, .14, w, s.root, T(0, 0, .98), .05, org='b')
    for i in range(14): a = i * 2 * pi / 14; box(.075, .075, .34 + .06 * (i % 3), w if i % 2 else mat('#e4d8bd', .95), s.root, T(math.cos(a) * .15, math.sin(a) * .12, 1.08) @ R('Z', a) @ R('Y', -.22), .03, org='t')
    r = mat('#e5383b', .8); box(.52, .48, .04, r, s.root, T(0, 0, 1.12), .018); box(.32, .30, .19, r, s.root, T(0, 0, 1.12), .06, .9, org='b'); box(.335, .315, .04, mat('#ffffff', .8), s.root, T(0, 0, 1.17), .01); s.face = Face(s.root, -.205, .93, .13, .075, .09, .80, .11, '', INKM, .02); s.face.draw()
INKM = '#2a1b2c'
def worm(s):
    from .cast import Face
    p = mat('#ff8fa8', .5); s.seg = [box(.062, .062, .062, p if i % 2 else mat('#f5748f', .5), s.root, r=.022) for i in range(5)]; s.h = empty(s.root); box(.088, .08, .085, p, s.h, T(0, 0, .02), .03); s.face = Face(s.h, -.0405, .038, .042, .036, .042, -.006, .03, '', '#a83a55', .006, True, (.52, .10))
def worm_pose(s, t, lean=0., **f):
    for i, o in enumerate(s.seg): o.matrix_basis = T(lean * (i / 4) ** 2 + .008 * math.sin(t * 9 + i), 0, .03 + i * .046)
    s.h.matrix_basis = T(lean * 1.25 + .008 * math.sin(t * 9 + 5), 0, .03 + 5 * .046) @ R('Y', lean * 2); s.face.draw(**f)
def fish(s):
    o = mat('#ff8a1f', .35); w = mat('#fff3df', .4); k = mat('#1c1220', .25); box(.24, .10, .15, o, s.root, T(0, 0, .075), .045); box(.05, .105, .14, w, s.root, T(.0, 0, .075), .01); s.tail = box(.10, .04, .16, o, s.root, T(.16, 0, .08), .018); box(.08, .03, .07, o, s.root, T(.01, 0, .17), .012)
    for sd in (-1, 1): ball(.034, mat('#ffffff', .3), s.root, T(-.075, sd * .047, .10), 12); ball(.018, k, s.root, T(-.088, sd * .072, .10), 10)
def ring(s): a = np.linspace(0, 2 * pi, 29); [tube([(math.cos(x) * .20, math.sin(x) * .21, 0) for x in a[i * 7:i * 7 + 8]], .062, mat(('#ffd93b', '#ff5d5d')[i % 2], .35), s.root, seg=10) for i in range(4)]
def puddle(s): a = np.arange(28) * 2 * pi / 28; r = .75 + .12 * np.sin(a * 3) + .07 * np.sin(a * 5 + 1); mesh([(x, y, 0) for x, y in zip(np.cos(a) * r, np.sin(a) * r * .7)], [list(range(28))], mat('#86bfe0', .05, spec=.8, name='pud'), s.root)
def rays(s):
    """sunburst backdrop for covers and the avatar"""
    for i in range(24): a, b = i * 2 * pi / 24, (i + 1) * 2 * pi / 24; mesh([(0, 0, 0), (math.cos(a) * 9, 0, math.sin(a) * 9), (math.cos(b) * 9, 0, math.sin(b) * 9)], [(0, 1, 2)], mat('#19c9d8' if i % 2 else '#4fe0e6', .9, .75, name='ray'), s.root)
