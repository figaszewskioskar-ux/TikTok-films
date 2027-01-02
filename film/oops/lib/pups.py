"""Snow puppies, the stubborn snowball, blankets and the winter people of episode 4 (all new models; the jointed block body comes from bloc.py)."""
from .bloc import *; from . import bloc, cast, kit; from .globe import snow, candy, ice, puff, inst, once, dk, TQ, PK, VI, YE, MI, CRL, cap_, WARM; import bmesh
from mathutils import noise
FUR = dict(white=('#ffffff', '#e4e9ff', '#cfd8ff', '#ff5f9e'), blue=('#a9dcff', '#7cc0f7', '#5aa6ea', '#ffd23f'), cream=('#fff0cf', '#ffdfa6', '#f2c27c', '#25c9cf'), pink=('#ffd3e8', '#ffb0d6', '#ff8cc2', '#9a6bff'), yellow=('#fff3a8', '#ffe470', '#f7c93e', '#ff5f9e'), white2=('#ffffff', '#e9e4ff', '#c9bdff', '#25c9cf'), white3=('#ffffff', '#e0f4ff', '#a9e2f5', '#ff8a3a'))
LOW = [0]
def fluff(key, M, mt, par, amp=.10, p=2.3, n=5, tuft=1.):
    """body part covered in little snowy tufts (real bumps, all pointing back and down)"""
    n = max(2, n - LOW[0])
    def f():
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=n, radius=1)
        for v in b.verts:
            d = v.co.normalized(); r = (abs(d.x) ** p + abs(d.y) ** p + abs(d.z) ** p) ** (-1 / p); q = d * 3.1 + Vector((key * 5.3, 0, 0)); q.z -= .25 * noise.noise(q * .9); c = noise.cell_vector(q * 1.0); w = noise.voronoi(q * 1.25)[0]; v.co = d * r * (1 + amp * tuft * (.55 - 1.15 * min(.62, w[0])) + .05 * noise.noise(d * 1.7 + Vector((key, 0, 0))))
        m = bpy.data.meshes.new('fluff'); b.to_mesh(m); b.free(); m.materials.append(mt); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); return bpy.data.objects.new('x', m)
    return inst(once(('fluff', key, mt.name, amp, p, n, tuft), f), M, par)
class Pup:
    """faces -Y.  p: pos yaw k sq head(x nod, z turn, y tilt) wag ph(walk phase) go(0..1) sit curl blink mouth ears cloth"""
    REST = dict(pos=(0, 0, 0), yaw=0., k=1., sq=1., head=(0, 0, 0), wag=1., ph=0., go=0., sit=0., curl=0., lid=1., mo=0., ears=0., roll=0., pitch=0., lift=0., cloth=None, paw=0.)
    def __init__(s, n, fur='white'):
        s.n = n; s.seed = sum(map(ord, n)); a, b, c, d = FUR[fur]; s.col = group('pup_' + n); m = snow('fur' + fur, a, b, .55, True, 4.); m2 = snow('ear' + fur, b, c, .3, True, 4.); ink = mat('#2a1838', .12); w = mat('#ffffff', .3, .9, name='hl2'); s.root = empty(); s.b = empty(s.root); s.hd = empty(s.b)
        fluff(1, T(0, .02, 0) @ Sc(.165, .235, .165), m, s.b); fluff(2, T(0, -.15, .035) @ Sc(.135, .12, .15), m, s.b, .14); s.leg = []
        for x, y in ((-1, -1), (1, -1), (-1, 1), (1, 1)): e = empty(s.b); fluff(3, T(0, 0, -.055) @ Sc(.062, .066, .095), m, e, .08, 2.6, 3); fluff(4, T(0, -.022, -.128) @ Sc(.070, .088, .046), m2 if 0 else m, e, .05, 2.6, 3); s.leg.append((x, y, e))
        h = s.hd; fluff(5, T(0, 0, 0) @ Sc(.215, .190, .185), m, h, .085, 2.5); fluff(6, T(0, -.160, -.055) @ Sc(.098, .080, .066), snow('furmuzzle', '#ffffff', '#fff3f8', .3, True, 4.), h, .03, 2.3, 4); ball(1, mat('#ff6f9f', .25), h, T(0, -.238, -.022) @ Sc(.032, .020, .023), 16); [fluff(7, T(x * .045, -.17, .165) @ R('Y', x * .5) @ Sc(.045, .04, .06), m, h, .1, 2.2, 3) for x in (-1, 0, 1)]
        s.eye, s.zz = [], []
        for sd in (-1, 1):
            e = empty(h, T(sd * .088, -.170, .030) @ R('Z', sd * .22)); ball(1, ink, e, Sc(.042, .020, .055), 20); ball(1, w, e, T(-.012, -.017, .022) @ Sc(.0155, .008, .019), 12); ball(1, w, e, T(.014, -.018, -.022) @ Sc(.008, .005, .009), 10); ball(1, mat({'#ff5f9e': '#7a4fd8'}.get(d, '#3a7fd8'), .2, .25, name='irisp' + d[1:]), e, T(0, -.0115, -.020) @ Sc(.029, .0105, .022), 14); s.eye.append(e); q = empty(h, T(sd * .088, -.170, .030) @ R('Z', sd * .22)); s.zz.append(q); tube([(.040 * math.cos(a), -.022 + .010 * math.cos(a) ** 2, -.004 + .024 * math.sin(a)) for a in np.linspace(pi, 2 * pi, 11)], .0078, ink, q); ball(1, mat('#ff9cc4', .9), h, T(sd * .150, -.138, -.040) @ R('Z', sd * .55) @ Sc(.032, .012, .020), 14)
        [tube([(sd * (.018 + .022 * math.cos(a)) , -.236 + .010 * abs(math.cos(a) * .5), -.062 + .018 * math.sin(a)) for a in np.linspace(pi, 2 * pi, 9)], .0055, ink, h) for sd in (-1, 1)]; s.ton = box(.040, .016, .060, mat('#ff5f8a', .35), h, None, .014, org='t', seg=4); s.ear = []
        for sd in (-1, 1): e = empty(h); fluff(8, T(sd * .014, 0, -.105) @ Sc(.050, .080, .130), m2, e, .09, 2.2, 4); s.ear.append((sd, e))
        s.tail = empty(s.b); [fluff(9 + i, T(0, .030 + .034 * i - .010 * i * i, .006 + .036 * i) @ Sc(.046 + .006 * math.sin(i * .8), .052 - .004 * (i > 3), .050 - .003 * i), m, s.tail, .07, 2.1, 3) for i in range(5)]; col = mat(d, .5); tube([(.128 * math.cos(a), -.165 + .100 * math.sin(a), .105 + .018 * math.sin(a)) for a in np.linspace(0, 2 * pi, 25)], .020, col, s.b); ball(.028, mat('#ffd23f', .2, metal=.5), s.b, T(0, -.275, .075), 14)
        s.cl = {c: cloth_roll(s.hd, c) for c in ()}; CUR['col'] = None; s.p = dict(s.REST)
    def rest(s): s.p = dict(s.REST)
    def M(s):
        p = s.p; return T(*p['pos']) @ R('Z', p['yaw']) @ Sc(*[p['k'] * 1.18] * 3)
    def apply(s, t):
        p = s.p; u, c = p['sit'], p['curl']; g = p['go']; w = p['ph'] * 2 * pi; br = math.sin(t * 3.4 + s.seed); z = .215 - .075 * u * .6 - .085 * c + g * .030 * abs(math.sin(w)) + p['lift']; s.root.matrix_basis = s.M(); sq = p['sq'] * (1 + .010 * br); s.b.matrix_basis = T(0, .05 * u, z) @ R('X', -.62 * u + p['pitch'] + .05 * g * math.sin(2 * w)) @ R('Y', p['roll'] + .035 * g * math.sin(w)) @ Sc(2 - sq, 2 - sq, sq)
        for x, y, e in s.leg:
            a = .75 * g * math.sin(w + (0 if x * y > 0 else pi)) ; back_ = y > 0; q = (T(x * .100, .13, -.02) @ R('X', .62 * u) @ R('X', -1.15 * u) @ T(0, -.02 * u, .0)) if back_ else (T(x * .085, -.145, -.02) @ R('X', .62 * u)); e.matrix_basis = q @ R('X', a - (.9 * c if back_ else -.9 * c) - (p['paw'] if x > 0 and not back_ else 0)) @ Sc(1, 1, 1 - .45 * c)
        h = p['head']; s.hd.matrix_basis = T(0, -.225 + .06 * c + .03 * u, .195 - .10 * c + .02 * u) @ R('X', .55 * u - p['pitch'] * .8 + h[0] + .02 * br) @ R('Z', h[1]) @ R('Y', h[2])
        for sd, e in s.ear: e.matrix_basis = T(sd * .180, .005, .105) @ R('Y', -sd * (.26 + p['ears'] * .9 + .05 * math.sin(t * 2.1 + s.seed + sd))) @ R('X', -.15 * g * math.cos(2 * w))
        s.tail.matrix_basis = T(0, .215, .065) @ R('Z', .62 * p['wag'] * math.sin(t * 15 + s.seed)) @ R('X', .25 - .9 * c); b = t * .41 + rnd(s.seed); f = b - math.floor(b); l = max(.07, p['lid'] * (1 - .93 * math.exp(-((f - .5) / .022) ** 2))); o = l > .35; [(setattr(e, 'matrix_basis', T(sd * .088, -.170, .030 - .02 * (1 - l)) @ R('Z', sd * .22) @ Sc(1, 1, l) @ Sc(*[1. if o else 1e-4] * 3)), setattr(q, 'matrix_basis', T(sd * .088, -.170, .030) @ R('Z', sd * .22) @ Sc(*[1e-4 if o else 1.] * 3))) for sd, e, q in zip((-1, 1), s.eye, s.zz)]
        m = p['mo']; s.ton.matrix_basis = T(0, -.208, -.078) @ R('X', -.25) @ Sc(1, 1, max(.001, m))
    def mouth(s): return s.root.matrix_basis @ s.b.matrix_basis @ s.hd.matrix_basis @ T(0, -.235, -.075)
    def show(s, v): hidc(s.col, not v)
def cloth_roll(par, c): return None
class Flock:
    """hundreds of puppies: seven colours x four poses, each baked into one light mesh and shown many times; groups hop in turn"""
    POSE = (dict(sit=1., head=(-.45, .1, .12), mo=1.), dict(go=1., ph=.15, head=(-.3, -.2, 0), mo=.8), dict(go=1., ph=.65, pitch=-.15, head=(-.35, .2, -.1), mo=1.), dict(sit=1., head=(-.5, -.35, -.15), ears=.3), dict(curl=1., head=(.1, .2, .25), sleep=1))
    def __init__(s, where, seed=0, G=12, sleep=False):
        """where = list of (x, y, z, yaw or None, size)"""
        D = bpy.data.objects; s.me = Flock.bake(); s.col = group('flock%d' % seed); s.e = [empty() for _ in range(G)]; K = list(FUR); W = [0, 1, 2, 3, 4, 0, 5, 6, 0]
        for i, (x, y, z, yaw, q) in enumerate(where): inst(s.me[W[int(rnd(i * 3 + seed) * 9)] % 7, 4 if sleep else int(rnd(i * 5 + 1 + seed) * 4)], T(x, y, z) @ R('Z', (rnd(i * 7 + seed) - .5) * 1.1 if yaw is None else yaw + .5 * (rnd(i * 7 + seed) - .5)) @ Sc(q, q, q), s.e[i % G])
        CUR['col'] = None
    ME = {}
    @staticmethod
    def bake():
        if Flock.ME and next(iter(Flock.ME.values())).users >= 0: return Flock.ME
        LOW[0] = 2
        for c, fur in enumerate(FUR):
            P = Pup('bake' + fur, fur)
            for j, q in enumerate(Flock.POSE):
                z = q.get('sleep'); P.p = dict(P.REST, lid=.08 if z else 1., **{a: b for a, b in q.items() if a != 'sleep'}); P.apply(.1); V, F, MI, MS, SM = [], [], [], [], []; k = 0
                def walk(o, M):
                    nonlocal k
                    M = M @ o.matrix_basis
                    if o.data and len(o.data.vertices):
                        me = o.data; n = len(me.vertices); v = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', v); A = np.array(M); mt = me.materials[0]; mt in MS or MS.append(mt); V.append(v.reshape(-1, 3) @ A[:3, :3].T + A[:3, 3]); F.extend([k + a for a in f.vertices] for f in me.polygons); MI.extend([MS.index(mt)] * len(me.polygons)); k += n
                    for x in o.children: walk(x, M)
                bpy.context.view_layer.update(); walk(P.root, Matrix()); o = mesh(np.concatenate(V).tolist(), F, MS, None, None, True, MI); Flock.ME[c, j] = o.data; o.data.use_fake_user = True; bpy.data.objects.remove(o)
            [bpy.data.objects.remove(o) for o in list(P.col.objects)]; bpy.data.collections.remove(P.col)
        LOW[0] = 0; return Flock.ME
    def hop(s, t, h=.16, v=1.5, o=(0, 0, 0)):
        for i, e in enumerate(s.e): e.matrix_basis = T(o[0], o[1], o[2] + h * abs(math.sin((t * v + i * .37) * pi)))
    def show(s, v): hidc(s.col, not v)
# ---------- snowballs ----------
def snowball(r, milo=False, ears=None):
    """r = Prop.  Milo's ball is plain with two small dents like eyes; the others can already have ears and a tail"""
    m = snow('ball', '#ffffff', '#e6ebff', .8, True, 3.); r.ball = inst(puff(11 if milo else 12, m, .05, 2.6, 5, 2.0), Matrix(), r.root)
    if milo: r.dent = [ball(1, mat('#a9b6ee', .9), r.root, T(sd * .30, -.895, .20) @ R('Z', sd * .30) @ R('X', -.2) @ Sc(.115, .050, .165), 18) for sd in (-1, 1)]
    if ears: a, b, c, d = FUR[ears]; e = snow('ear' + ears, b, c, .3, True, 4.); [fluff(8, T(sd * .80, 0, .72) @ R('Y', -sd * 1.05) @ Sc(.26, .36, .62), e, r.root, .09, 2.2, 4) for sd in (-1, 1)]; [fluff(9 + i, T(0, .95 + .16 * i, .35 + .22 * i) @ Sc(.24, .25, .24), e, r.root, .12, 2.1, 3) for i in range(3)]; ball(1, mat('#ff6f9f', .25), r.root, T(0, -1.0, .02) @ Sc(.13, .09, .10), 14); [ball(1, mat('#2a1838', .12), r.root, T(sd * .34, -.90, .26) @ Sc(.14, .07, .19), 16) for sd in (-1, 1)]; [ball(1, mat('#ffffff', .3, .9, name='hl2'), r.root, T(sd * .34 - .04, -.965, .33) @ Sc(.05, .03, .06), 10) for sd in (-1, 1)]
def pop(r, seed=0):
    """snow flying in all directions: crumbs, a soft ring and little stars"""
    m = snow('ball', '#ffffff', '#e6ebff', .8, True, 3.); r.bits = [inst(puff(i % 4, m, .12, 2.1, 2), None, r.root) for i in range(22)]; y = [mat(c, .3, .9, name='spk' + c) for c in ('#ffe27a', '#ffffff', '#8ff0ff', '#ffb0e6')]; st = lambda k: [(math.cos(a) * (1 if j % 2 == 0 else .42), 0, math.sin(a) * (1 if j % 2 == 0 else .42)) for j in range(10) for a in [pi / 2 + j * pi / 5]]; r.st = [mesh(st(0), [tuple(range(10))], y[i % 4], r.root) for i in range(12)]; r.seed = seed
    def go(u):
        """u 0..1"""
        for i, o in enumerate(r.bits): a = i * 2.39996; e = .15 + 1.1 * rnd(i + seed); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); q = (.30 + 1.05 * (1 - (1 - u) ** 2)) * (.6 + .6 * rnd(i * 3 + seed)); k = (.055 + .06 * rnd(i + 5)) * (1 - u ** 3) + 1e-4; o.matrix_basis = T(*(d * q - Vector((0, 0, .9 * u * u)))) @ Sc(k, k, k)
        for i, o in enumerate(r.st): a = i * 2 * pi / 12 + seed; q = .45 + .60 * (1 - (1 - u) ** 2) * (.8 + .4 * rnd(i + seed)); k = (.032 + .030 * rnd(i + 2)) * math.sin(pi * min(1, .25 + u * .75)) + 1e-4; o.matrix_basis = T(q * math.cos(a), -.25, q * math.sin(a) * .9 + .15) @ R('Y', u * 2 + i) @ Sc(k, k, k)
    [setattr(o, 'visible_shadow', False) for o in (*r.bits, *r.st)]; r.go = go; go(.4)
def blanket(r, c='#ffd23f', c2='#ffffff', w=.62, h=.50):
    """soft folded baby blanket with stripes and a fringe, hanging from a mouth or lying down"""
    a, b = mat(c, .95, vary=.06, scale=30.), mat(c2, .95); n, q = 15, 13; f = lambda u, v: ((u - .5) * w * (1 - .55 * (1 - v) ** 2), .035 * math.sin(u * 15 + 2 * v) * (.4 + v), -v * h + .05 * math.cos((u - .5) * 5) * (1 - v)); V = [f(i / (n - 1), j / (q - 1)) for j in range(q) for i in range(n)]; F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(q - 1) for i in range(n - 1)]; o = mesh(V, F, [a, b], r.root, None, True, [int(j in (2, 3, 8, 9)) for j in range(q - 1) for i in range(n - 1)]); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .028
    [box(.014, .014, .05, b, r.root, T(*f((i + .5) / 11, 1.)), .005, org='t') for i in range(11)]
def bed(r):
    """what Milo's snowball becomes: a big soft round bed with a fat rim, still with its two little dents"""
    m = snow('ball', '#ffffff', '#e6ebff', .8, True, 3.); n = 64; prof = [(.012, .17), (.25, .17), (.55, .17), (.92, .20), (1.06, .33), (1.24, .43), (1.42, .40), (1.53, .25), (1.50, .06), (1.36, 0)]; V = []
    for q, z in prof:
        for j in range(n): a = j * 2 * pi / n; w = 1 + .045 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, q * 2))); V.append((q * w * math.cos(a), q * w * math.sin(a), z * (1 + .12 * (q > .6) * noise.noise(Vector((math.cos(a) * 4, math.sin(a) * 4, 5 + q))))))
    r.o = mesh(V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(len(prof) - 1) for j in range(n)], m, r.root, None, True); [ball(1, mat('#a9b6ee', .9), r.root, T(sd * .17, -1.515, .235) @ R('Z', sd * .11) @ R('X', .15) @ Sc(.050, .026, .080), 18) for sd in (-1, 1)]; c = mat('#ffc6e6', .95); [ball(1, c, r.root, T(sd * .33, -1.475, .17) @ R('Z', sd * .2) @ Sc(.055, .02, .032), 14) for sd in (-1, 1)]
def glowball(r): ball(.9, mat('#ffe9a8', .5, .95, name='glowball'), r.root, None, 24); [ball(1, mat('#ff9f4a', .6, .35, name='glowdent'), r.root, T(sd * .27, -.86, .10) @ Sc(.10, .07, .15), 14) for sd in (-1, 1)]; [mesh([(k * math.cos(a), .95 - .1 * i, k * math.sin(a)) for a in np.arange(28) * 2 * pi / 28], [tuple(range(28))], mat('#fff0a8', .5, .5 + .3 * i, name='halo%d' % i), r.root) if 0 else None for i, k in enumerate((2.0, 1.5))]; [mesh([(math.cos(a + .1) * 1.15, 0, math.sin(a + .1) * 1.15), (math.cos(a) * (2.2 if j % 2 else 1.7), 0, math.sin(a) * (2.2 if j % 2 else 1.7)), (math.cos(a - .1) * 1.15, 0, math.sin(a - .1) * 1.15)], [(0, 1, 2)], mat('#ffe45e', .4, 1.4, name='glowray'), r.root) for j in range(10) for a in [j * pi / 5]]
def sleigh(r):
    """red candy sleigh"""
    a, g, w = mat('#ff4f6d', .3), mat('#ffd23f', .25, metal=.4), mat('#ffffff', .4); box(1.15, 1.9, .14, a, r.root, T(0, .1, .36), .06); [box(.10, 1.9, .42, a, r.root, T(sd * .56, .1, .58), .05) for sd in (-1, 1)]; box(1.15, .12, .74, a, r.root, T(0, 1.05, .72), .05); box(1.2, .14, .08, g, r.root, T(0, 1.05, 1.10), .03); [tube([(sd * .46, 1.15, .10), (sd * .46, -.6, .08), (sd * .46, -1.05, .14), (sd * .46, -1.28, .36), (sd * .46, -1.18, .56), (sd * .46, -1.02, .52)], .045, g, r.root) for sd in (-1, 1)]; [box(.07, .07, .30, w, r.root, T(sd * .46, y, .22), .02) for sd in (-1, 1) for y in (-.5, .7)]; r.rope = [tube([(-.46, -1.2, .5), (-.2, -2.0, .62), (0, -2.55, .74)], .018, w, r.root), tube([(.46, -1.2, .5), (.2, -2.0, .62), (0, -2.55, .74)], .018, w, r.root)]
def storm(r):
    """a tiny private snowstorm: a fluffy cloud and snow that whirls round"""
    m = snow('cloudy', '#ffffff', '#cfd6ff', 0, True, 2.); [inst(puff(i % 4, m, .12, 2.1, 3), T(x, y, z) @ Sc(k, k * .8, k * .7), r.root) for i, (x, y, z, k) in enumerate(((0, 0, 0, .42), (.42, .02, -.04, .32), (-.42, 0, -.05, .33), (.2, -.12, .16, .30), (-.22, -.1, .14, .28), (.72, 0, -.10, .20), (-.70, 0, -.10, .21)))]; r.sw = []
    for q in range(3):
        V, F = [], []
        for i in range(70): a = rnd(i * 3 + q) * 2 * pi; d = .35 + .55 * rnd(i * 5 + q); z = -.1 - 1.35 * rnd(i * 7 + q); k = .020 + .018 * rnd(i); n = len(V); P = Vector((d * math.cos(a), d * math.sin(a), z)); V += [tuple(P + Vector(v) * k) for v in ((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, 1, 0), (0, -1, 0))]; F += [(n, n + 1, n + 2, n + 3), (n + 4, n + 1, n + 5, n + 3)]
        o = mesh(V, F, mat('#ffffff', .5, .85, name='flake0'), r.root); o.visible_shadow = False; r.sw.append(o)
def stack(r, n=6):
    """blankets that were dropped, one on another"""
    from . import globe as gb; C = ('#ffd23f', '#ff7fc4', TQ, '#c9b0ff', '#ff9a8a', '#8fe08a', '#ffe27a', '#ff9ccf'); r.b = []
    for i in range(n): k = kit.Kit(i); gb.folded(k, Matrix(), [C[i % 8]]); r.b.append(k.obj(r.root)); r.b[-1].matrix_basis = T(.05 * (rnd(i) - .5), .04 * (rnd(i + 3) - .5), .14 * i) @ R('Z', .35 * (rnd(i + 7) - .5))
def cups(r):
    from . import globe as gb; k = kit.Kit(2); k.box(.62, .42, .06, mat('#c98a4b', .7), T(0, 0, .03), .02); [k.box(.64, .04, .16, mat('#e0a660', .7), T(0, s * .21, .08), .02) for s in (-1, 1)]; [k.box(.04, .42, .16, mat('#e0a660', .7), T(s * .31, 0, .08), .02) for s in (-1, 1)]; [gb.cup(k, T(-.20 + .2 * i, -.09 + .18 * j, .06), (TQ, PK, YE, VI, '#ff8a6b', '#ffffff')[i + 3 * j], 1.1) for i in range(3) for j in range(2)]; k.obj(r.root)
# ---------- winter people ----------
KIN = dict(pip=dict(kid=True, skin='#b87a4c', coat='#ff6fb5', pants='#5b4bd0', boot='#fff1d8', hair='#5b2f22', iris='#8a5a1f', scarf='#ffd23f', hat=('headband', '#25c9cf', '#ffffff'), style='puffs'),
 tomo=dict(kid=True, skin='#f3bf98', coat='#ff9a2e', pants='#3a4fa8', boot='#ffffff', hair='#4a2c1c', iris='#3f8fd0', scarf=None, hat=('bobble', '#2f7cf4', '#ffffff'), style='short'),
 flake=dict(kid=False, skin='#f6cdb0', coat='#8a63e8', pants='#c9b6ff', boot='#ff7fc4', hair='#f4f2ff', iris='#4a8fd0', scarf='#ff9ccf', hat=None, style='bun', specs=True, skirt=True),
 cocoa=dict(kid=False, skin='#b97a50', coat='#e8455f', pants='#5a2f4a', boot='#ffffff', hair='#5a2a1a', iris='#7a4a22', scarf=None, hat=('beret', '#ffffff', '#ff7fc4'), style='long', apron='#fff6e6', skirt=True),
 tot=dict(kid=True, skin='#f8d0ae', coat='#ffe066', pants='#ffe066', boot='#25c9cf', hair='#f2b14a', iris='#3f8fd0', scarf='#ff7fc4', hat=('hood', '#ffe066', '#ffffff'), style='short', fix=dict(leg=.24, torso=.36, tw=.42, td=.27, head=(.38, .35, .35), arm=.17)),
 lina=dict(kid=True, skin='#9a6038', coat='#2fb6f0', pants='#ff7fc4', boot='#ffd23f', hair='#1d1418', iris='#6a3f1f', scarf='#ffffff', hat=('flaps', '#9a6bff', '#ffffff'), style='braids'),
 oli=dict(kid=True, skin='#f7cba6', coat='#7ed348', pants='#4b3aa0', boot='#ff6f59', hair='#e0662a', iris='#3f9a5a', scarf='#ff6f59', hat=('band', '#ffffff', '#ff6f59'), style='spikes'),
 greg=dict(kid=False, skin='#e9b48c', coat='#2b6fd6', pants='#2f2f66', boot='#7a4a2e', hair='#8a4a22', iris='#4a7a3a', scarf='#ffb52e', hat=('bobble', '#35c45a', '#eaffdc'), style='beard'))
class Kin(Bloc):
    def __init__(s, n):
        s.D_ = D = KIN[n]; s.seed = sum(map(ord, n)); super().__init__(n, D['kid'], 'kin', D['skin'], D['coat'], D['pants'], D['boot'], D['hair'], None, D.get('fix'))
    def detail(s, *a): pass
    def dress(s, k, hr, hw, hd, hh, to, tw, td, top, skin):
        D = s.D_; h, b = s.hd, s.body; B = lambda x, y, z, sx, sy, sz, m, r=.03, M=None, p=b, **q: box(sx, sy, sz, m, p, T(x, y, z) @ (M or Matrix()), r, **q); J, W = mat(D['coat'], .5), snow('wool', '#ffffff', '#efeaff', 0, True, 6.); F = -td / 2; rn = lambda i: rnd(i * 7 + s.seed) - .5; g = mat('#ffd23f', .25, metal=.4)
        fur = lambda w, d, z, r, p, n=None: inst(many(('fur', round(w, 3), round(d, 3), r), lambda: [(puff(i % 4, W, .25, 2.4, 2), T(x, y, .006 * (rnd(i * 7) - .5)) @ R('Z', i) @ Sc(r, r, r * .95)) for i, (x, y) in enumerate(ringpts(w, d, r * 1.25))]), T(0, 0, z), p)
        # quilted coat: fat rolls, zip, pockets, woolly hem and collar
        n = 4; [B(0, 0, to * (.12 + .24 * i), tw * (1.10 - .02 * i), td * 1.20, to * .245, J, .065, seg=5) for i in range(n)]; B(0, F - .038, to * .46, .030, .018, to * .86, g, .008); B(0, F - .050, to * .86, .030, .016, .060, g, .008); [B(sd * tw * .31, F - .045, to * .20, tw * .26, .03, to * .18, mat(dk(D['coat'], .84), .5), .02) for sd in (-1, 1)]; fur(tw * 1.07, td * 1.16, .0, .052 * tw / .5, b)
        if D.get('skirt'): B(0, 0, .02, tw * 1.16, td * 1.28, s.leg * .62, J, .05, org='t', top=.90); fur(tw * 1.14, td * 1.28, .02 - s.leg * .60, .056, b)
        if D.get('apron'): a = mat(D['apron'], .9); B(0, F - .066, to * .18, tw * .78, .022, to * 1.15, a, .02); B(0, F - .082, to * .02, tw * .44, .02, to * .26, mat('#ff9ccf', .9), .02); [B(sd * tw * .28, F - .05, to * .80, .05, .05, to * .42, a, .01) for sd in (-1, 1)]; ball(.045, mat('#8a4a2e', .6), b, T(0, F - .09, to * .48), 14, (1, .5, 1)); 
        sc = D.get('scarf')
        if sc: q = mat(sc, .95, vary=.08, scale=34.); B(0, -.01, to * 1.0, tw * .80, td * 1.36, .115, q, .05); B(0, -.02, to * 1.06, tw * .66, td * 1.26, .08, q, .038); B(tw * .18, F - .085, to * .76, .115, .045, to * .46, q, .018, R('Y', -.12)); B(tw * .17, F - .095, to * .95, .13, .07, .10, q, .03); [B(tw * .15 + .030 * j, F - .085, to * .505, .018, .024, .05, mat('#ffffff', .95), .006) for j in range(4)]; [B(tw * .18 + .004 * j, F - .088, to * (.62 + .09 * j), .118, .046, .018, mat('#ffffff', .95), .006, R('Y', -.12)) for j in range(2)]
        else: fur(tw * .74, td * 1.10, to * 1.01, .058, b)
        mit = mat(D.get('muff') or dk(D['coat'], .70) if not sc else sc, .9)
        for sd, u, cu, ha, _ in s.ar: A, L = s.armw, s.AL; B(0, 0, -.06, A * 1.14, A * 1.14, L * .24, J, .055, None, u, seg=5); B(0, 0, -L * .30, A * 1.10, A * 1.10, L * .25, J, .055, None, u, seg=5); B(0, 0, -L * .52, A * 1.08, A * 1.08, L * .22, J, .050, None, u, seg=5); fur(A * .90, A * .90, -L * .685, .040, u); B(0, 0, -L * .005, A * 1.10, A * 1.12, L * .34, mit, .055, None, ha, org='t', seg=5); B(-sd * A * .52, -A * .34, -L * .12, A * .36, A * .40, L * .17, mit, .035, R('Y', -sd * .35), ha, org='t')
        bo = mat(D['boot'], .5)
        for sd, l in s.lg: w, lg = s.lw, s.leg; B(0, -.022, -lg, w * 1.14, td * 1.24, lg * .33, bo, .045, None, l, org='b', seg=4); B(0, -.022, -lg - .004, w * 1.18, td * 1.30, .040, mat('#ffffff', .6), .014, None, l, org='b'); fur(w * 1.02, td * 1.08, -lg * .655, .038, l)
        # hair, then hats
        z = hh; cap = lambda m, dz=0.: (B(0, .022, z * .86 + dz, hw * 1.06, hd * .99, z * .34, m, .08, None, h), B(0, hd * .27, z * .58, hw * 1.08, hd * .54, z * .74, m, .07, None, h)); st = D['style']; hm = mat(D['hair'], .7, vary=.12, scale=9.); tf = lambda P, d, ln, w_, r=0.: tuft(P, d, ln, w_, hm, h, r)
        from .hero import tuft
        cap(hm); fr = lambda n, w_=.075, ln=.10: [hero_tuft((u * hw * .45, -hd * .45, z * .96), (.25 + u * .5 + .4 * rn(j), -.6, -.5 - .2 * abs(u)), ln + .02 * (j % 2), w_, hm, h, rn(j)) for j in range(n) for u in [j / (n - 1) * 2 - 1]]
        if st in ('short', 'spikes', 'braids', 'long', 'beard'): fr(6)
        if st == 'spikes': [hero_tuft((hw * (-.40 + .2 * i), hd * (-.22 + .24 * j), z * 1.0), (rn(i * 5 + j) * .8, -.2 + .25 * j, 1), .15 + .05 * rnd(i + j), .085, hm, h, rn(i)) for i in range(5) for j in range(3)]
        if st == 'puffs': fr(5, .07, .07); [(fluff(21, T(sd * hw * .66, .06, z * .44) @ Sc(.110, .125, .150), mat(D['hair'], .85), h, .16, 2.1, 4), tube([(sd * hw * .60, .06 + .070 * math.cos(a), z * .80 + .03 * math.sin(a)) for a in np.linspace(0, 2 * pi, 17)], .022, mat('#25c9cf', .4), h)) for sd in (-1, 1)]
        if st == 'bun': fr(6, .08, .09); fluff(22, T(0, .05, z * 1.22) @ Sc(.145, .145, .125), mat(D['hair'], .75), h, .12, 2.1, 4); [hero_tuft((sd * hw * .50, -.06 + .06 * i, z * .84), (sd * .3, -.1, -1), .17, .07, hm, h, 1.5) for sd in (-1, 1) for i in range(3)]; tube([(-.13, .05, z * 1.17), (.19, .02, z * 1.33)], .012, mat('#ff7fc4', .3), h); ball(.03, mat('#ffd23f', .3), h, T(.20, .02, z * 1.34), 12)
        if st in ('long',): [B(sd * hw * .52, .03, z * .36, .075, hd * .80, z * .98, hm, .034, None, h) for sd in (-1, 1)]; B(0, hd * .46, z * .22, hw * 1.02, .12, z * 1.0, hm, .05, None, h)
        if st == 'braids': [[ball(1, hm, h, T(sd * (hw * .54 + .01 * i), -.04, z * .50 - .075 * i) @ Sc(.056 - .003 * i, .056 - .003 * i, .050), 14) for i in range(5)] + [ball(.034, mat(YE, .4), h, T(sd * (hw * .54 + .05), -.04, z * .50 - .365), 12)] for sd in (-1, 1)]
        if st == 'beard': B(0, s.y + .006, z * .065, hw * .98, .085, z * .20, hm, .04, None, h); [B(sd * hw * .49, -hd * .16, z * .30, .05, hd * .50, z * .50, hm, .02, None, h) for sd in (-1, 1)]; [hero_tuft((hw * (-.42 + .14 * i), s.y - .01, z * .05), (rn(i) * .5, -.3, -1), .085, .07, hm, h, rn(i)) for i in range(7)]; [hero_tuft((sd * .01, s.y - .016, z * .335), (sd, -.1, -.25), .11, .045, hm, h, 1.5) for sd in (-1, 1)]
        if D.get('specs'): gl = mat('#ff7fc4', .3); [tube([(math.cos(x) * hw * .225 + sd * hw * .25, s.y - .026, math.sin(x) * hw * .225 + z * .47) for x in np.arange(25) * 2 * pi / 24], .011, gl, h) for sd in (-1, 1)]; B(0, s.y - .026, z * .50, .03, .014, .014, gl, .004, None, h)
        ht = D.get('hat')
        if ht:
            k, c1, c2 = ht; m1, m2 = mat(c1, .95, vary=.06, scale=30.), mat(c2, .95)
            if k in ('bobble', 'flaps'):
                box(hw * 1.20, hd * 1.20, z * .46, m1, h, T(0, .012, z * .90), .12, .74, .74, 'b', 5); B(0, .006, z * .90, hw * 1.24, hd * 1.24, z * .17, m2, .05, None, h, seg=4); [B(0, .010, z * (1.06 + .10 * i), hw * (1.17 - .09 * i), hd * (1.17 - .09 * i), .020, m2, .009, None, h) for i in range(2)]; fluff(23, T(0, .01, z * 1.46) @ Sc(.095, .095, .090), W, h, .2, 2.1, 4)
                if k == 'flaps': [(B(sd * hw * .58, .01, z * .58, .075, hd * .56, z * .52, m1, .034, None, h), B(sd * hw * .625, .01, z * .58, .03, hd * .40, z * .36, m2, .014, None, h)) for sd in (-1, 1)]
            if k == 'beret': box(hw * 1.34, hd * 1.30, z * .20, m1, h, T(.03, .02, z * 1.04) @ R('Y', .14), .09, seg=5); B(0, .01, z * .95, hw * 1.12, hd * 1.12, .05, m2, .02, None, h); ball(.035, m2, h, T(.02, .02, z * 1.18), 12)
            if k == 'band': B(0, .004, z * .90, hw * 1.15, hd * 1.15, z * .18, m1, .035, None, h); [B(0, .004, z * (.87 + .06 * i), hw * 1.16, hd * 1.16, .014, m2, .006, None, h) for i in range(2)]
            if k == 'headband': B(0, .004, z * .86, hw * 1.16, hd * 1.14, z * .15, m1, .035, None, h); [B(hw * (-.45 + .18 * i), -hd * .575, z * .86, .030, .012, .030, m2, .008, R('Y', pi / 4), h) for i in range(6)]; B(hw * .36, -hd * .60, z * .93, .12, .05, .075, mat('#ffd23f', .5), .025, R('Y', .5), h); B(hw * .58, -hd * .58, z * .97, .11, .05, .075, mat('#ffd23f', .5), .025, R('Y', -.5), h)
            if k == 'hood': B(0, .05, z * .60, hw * 1.30, hd * 1.10, z * 1.16, m1, .13, None, h, seg=5) if 0 else None; B(0, .03, z * .99, hw * 1.26, hd * 1.14, z * .26, m1, .09, None, h, seg=5); [B(sd * hw * .58, .05, z * .50, .08, hd * .94, z * .94, m1, .036, None, h) for sd in (-1, 1)]; B(0, hd * .52, z * .52, hw * 1.2, .09, z * .96, m1, .04, None, h); [(fluff(24, T(sd * hw * .38, .03, z * 1.24) @ Sc(.070, .05, .075), m1, h, .08, 2.2, 3)) for sd in (-1, 1)]; [inst(puff(i % 4, W, .25, 2.4, 2), T(hw * .60 * math.cos(a), -hd * .52, z * .52 + z * .58 * math.sin(a)) @ Sc(.042, .042, .042), h) for i, a in enumerate(np.linspace(-.35, pi + .35, 17))]
        if D.get('muff') and not ht: q = mat(D['muff'], .95); [fluff(25, T(sd * hw * .60, .0, z * .46) @ Sc(.060, .105, .105), q, h, .14, 2.2, 4) for sd in (-1, 1)]; tube([(hw * .60 * math.cos(a), .0, z * .46 + z * .66 * math.sin(a)) for a in np.linspace(.15, pi - .15, 19)], .020, mat('#ffffff', .4), h)
def many(key, f):
    """many small lumps as one mesh"""
    def g():
        V, F, L = [], [], f(); k = 0
        for me, M in L: n = len(me.vertices); v = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', v); A = np.array(M); V.append(v.reshape(-1, 3) @ A[:3, :3].T + A[:3, 3]); F += [[k + a for a in q.vertices] for q in me.polygons]; k += n
        o = mesh(np.concatenate(V).tolist(), F, L[0][0].materials[0], None, None, True); return o
    return once(key, g)
def hero_tuft(*a): from .hero import tuft; return tuft(*a)
def ringpts(w, d, s):
    """points along a rectangle w x d, about s apart"""
    n, m = max(2, round(w / s)), max(2, round(d / s)); return [(w * (i / n - .5), sd * d / 2) for i in range(n + 1) for sd in (-1, 1)] + [(sd * w / 2, d * (i / m - .5)) for i in range(1, m) for sd in (-1, 1)]
