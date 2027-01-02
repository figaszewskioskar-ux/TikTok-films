"""World of episode 5: a town on the sea floor under one giant air bubble.  New: shell houses, coral trees, jellyfish lamps, turtle bus, sand with water light.
Only drawing tools are shared with the other episodes (boxes, lathe, Kit)."""
import bmesh
from mathutils import noise
from .core import *; from . import kit
from .globe import _new, _mth, air, once, inst, grid, puff, group_col
sin, cos = math.sin, math.cos; nz = lambda *v: noise.noise(Vector(v)); OR, CO, YL, AQ, LI, SA, PP, GN = '#ff8a3a', '#ff6f6a', '#ffd23f', '#19c3c9', '#b79bff', '#ffe3b0', '#ff9ccb', '#58d08a'
candy = lambda c: mat(c, .35); GOLD = lambda: mat('#ffc93a', .25, metal=.4); GLOW = lambda: mat('#ffe08a', .25, 1.1, name='hearth5')
# ---------- materials ----------
def sand(name='sand', a='#fff0cc', b='#ffd79a', light=.55):
    """warm sand: soft patches, fine ripples and the dancing net of light that water throws on the floor"""
    if name in MATS: return MATS[name]
    m, t, p, N, L = _new(name); c = N('NewGeometry').outputs['Position']; n = N('TexNoise'); n.inputs['Scale'].default_value = .5; n.inputs['Detail'].default_value = 3; L(c, n.inputs[0]); r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = .36; e[1].position = .62; e[0].color = hexk(b); e[1].color = hexk(a); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .9; p.inputs['Specular IOR Level'].default_value = .2
    f = N('TexWave'); f.inputs['Scale'].default_value = 1.1; f.inputs['Distortion'].default_value = 5.; f.inputs['Detail'].default_value = 2; f.bands_direction = 'Y'; L(c, f.inputs[0]); bu = N('Bump'); bu.inputs['Strength'].default_value = .30; bu.inputs['Distance'].default_value = .05; L(f.outputs['Fac'], bu.inputs['Height']); L(bu.outputs[0], p.inputs['Normal']); caustic(N, L, p, c, light); return m
def caustic(N, L, p, c, k):
    w = N('TexNoise'); w.noise_dimensions = '4D'; w.inputs['Scale'].default_value = .7; L(c, w.inputs[0]); w.inputs['W'].default_value = 0.; w.name = 'water'; x = N('VectorMath'); x.operation = 'MULTIPLY_ADD'; L(w.outputs['Color'], x.inputs[0]); x.inputs[1].default_value = (1.1, 1.1, 0); L(c, x.inputs[2]); v = N('TexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = .95; L(x.outputs[0], v.inputs[0]); r = N('MapRange'); r.inputs[1].default_value = .0; r.inputs[2].default_value = .10; r.inputs[3].default_value = k; r.inputs[4].default_value = 0.; r.interpolation_type = 'SMOOTHSTEP'; L(v.outputs[0], r.inputs[0]); g = N('NewGeometry'); z = N('SeparateXYZ'); L(g.outputs['Normal'], z.inputs[0]); q = _mth(N, L, 'MULTIPLY', r.outputs[0], _mth(N, L, 'MAXIMUM', z.outputs[2], 0.)); p.inputs['Emission Color'].default_value = hexk('#fffbe0'); L(q, p.inputs['Emission Strength'])
def reefmat(c, c2=None, sc=3., bump=.5, name=None, rough=.5, obj=True):
    """living coral / shell: two tones in soft stripes of noise, little bumps"""
    k = name or f'reef{c}{c2}{sc}'
    if k in MATS: return MATS[k]
    m, t, p, N, L = _new(k); q = N('TexCoord').outputs['Object']; n = N('TexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 2; L(q, n.inputs[0]); r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = .38; e[1].position = .62; e[0].color = vivid(c2 or c); e[1].color = vivid(c); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); v = N('TexVoronoi'); v.inputs['Scale'].default_value = sc * 5; L(q, v.inputs[0]); b = N('Bump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .03; b.invert = True; L(v.outputs['Distance'], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .5; return m
def soap(name='soap', rim=('#ffffff', '#ff8fdc', '#4fe6ff'), fill=.07, edge=1., tint='#eafcff'):
    """bubble skin: almost clear in the middle, bright pearly edge that changes colour"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; MATS[name] = m; o, e, tr, mx = N('OutputMaterial'), N('Emission'), N('BsdfTransparent'), N('MixShader'); w = N('LayerWeight'); w.inputs[0].default_value = .32; r = N('ValToRGB'); q = r.color_ramp.elements; q[0].position = .18; q[0].color = (fill,) * 3 + (1,); q[1].position = .84; q[1].color = (edge,) * 3 + (1,); x = q.new(.60); x.color = (fill + .20,) * 3 + (1,); L(w.outputs['Facing'], r.inputs[0]); L(r.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    g = N('NewGeometry'); z = N('SeparateXYZ'); L(g.outputs['Normal'], z.inputs[0]); s = _mth(N, L, 'ADD', _mth(N, L, 'MULTIPLY', z.outputs[2], .38), _mth(N, L, 'ADD', _mth(N, L, 'MULTIPLY', z.outputs[0], .25), .5)); c = N('ValToRGB'); k = c.color_ramp.elements; k[0].color = hexk(rim[1]); k[0].position = .15; k[1].color = hexk(rim[2]); k[1].position = .9; x = k.new(.5); x.color = hexk(rim[0]); L(s, c.inputs[0]); y = N('MixRGB'); L(w.outputs['Facing'], y.inputs[0]); y.inputs[1].default_value = hexk(tint); L(c.outputs[0], y.inputs[2]); L(y.outputs[0], e.inputs[0]); m.surface_render_method = 'BLENDED'; m.use_backface_culling = True; return m
# ---------- small tools ----------
def rope(k, P, r, mt, M=None, seg=12):
    """tube with its own thickness at every point"""
    P = [Vector(p) for p in P]; n = len(P); V = []; up = None
    for i, p in enumerate(P):
        d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); u = (up - d * up.dot(d)) if up else d.orthogonal(); u.normalize(); up = u; w = d.cross(u); V += [tuple(p + (u * cos(a) + w * sin(a)) * r[i]) for a in np.arange(seg) * 2 * pi / seg]
    k.add(V, [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)] + [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))], mt, M, True)
def ob(k, n='k'): return bpy.data.objects.new(n, k.mesh(n))
# ---------- houses ----------
def swirl(k, R0, H, c, M=None, turns=3.6, lean=.12, c2=None):
    """snail-shell roof: one thick ribbon that winds up to a point"""
    n = int(turns * 26); P, r = [], []
    for i in range(n + 1): u = i / n; a = u * turns * 2 * pi; q = R0 * .70 * (1 - u) ** .85; w = lerp(R0 * .46, .05, u ** .8); P.append((q * cos(a) + lean * u * u * H, q * sin(a), .30 * R0 + H * u ** .92)); r.append(w)
    rope(k, P, r, c, M, 16)
    if c2: rope(k, [(p[0] + cos(i / n * turns * 2 * pi) * r[i] * .80, p[1] + sin(i / n * turns * 2 * pi) * r[i] * .80, p[2] + r[i] * .62) for i, p in enumerate(P)], [x * .17 for x in r], c2, M, 8)
    k.ball(.13 * R0 + .05, GOLD(), (M or Matrix()) @ T(lean * H, 0, .30 * R0 + H + .06), 14)
def scallop(k, M, r, c, c2, n=9, d=.10):
    """fan shell, ribs in two colours; lies in the XZ plane, hinge at the bottom"""
    for i in range(n):
        a = lerp(pi * .97, pi * .03, (i + .5) / n); b = pi * .94 / n * .56; V = []; m = 8
        for j in range(m + 1):
            u = j / m; q = r * u * (1 + .0 * i); w = b * q * 1.08 + .015
            for s_, y in ((-1, 0.), (-.6, -d * .8), (0, -d * 1.15), (.6, -d * .8), (1, 0.)): V.append((q * cos(a) - s_ * w * sin(a) * -1, y * sin(pi * min(1, u * .72 + .18)), q * sin(a) + s_ * w * cos(a) * -1))
        F = [(j * 5 + i_, j * 5 + i_ + 1, (j + 1) * 5 + i_ + 1, (j + 1) * 5 + i_) for j in range(m) for i_ in range(4)]; k.add(V, F + [f[::-1] for f in F], (c, c2)[i % 2], M, True); k.ball(b * r * 1.02, (c, c2)[i % 2], M @ T(r * cos(a), -d * .25, r * sin(a)) @ Sc(1, .55, 1), 10)
    k.box(r * .42, d * 1.5, r * .16, c2, M @ T(0, -d * .3, .01), .03)
def porthole(k, M, r=.30, c='#ffffff'):
    k.lathe([(0, 0), (r, 0)], GLOW(), M @ T(0, -.04, 0) @ R('X', pi / 2), 22, False); rope(k, [(r * 1.08 * cos(a), -.05, r * 1.08 * sin(a)) for a in np.linspace(0, 2 * pi, 25)], [.075 if r > .2 else .035] * 25, candy(c), M, 10); [k.box(r * 2, .04, .045, candy(c), M @ T(0, -.06, 0) @ R('Y', a), .01) for a in (0, pi / 2)]
def door(k, M, c, w=.92, h=1.7):
    P = [(-w / 2, 0), (-w / 2, h - w / 2)] + [(w / 2 * cos(a), h - w / 2 + w / 2 * sin(a)) for a in np.linspace(pi, 0, 13)][1:-1] + [(w / 2, h - w / 2), (w / 2, 0)]; n = len(P); k.add([(x, -.08, z) for x, z in P], [tuple(range(n))[::-1]], candy(c), M); [k.ball(.115 + .02 * (i % 2), (candy('#fff6ea'), candy(PP))[i % 2], M @ T(x * 1.14, -.06, z + .05), 12) for i, (x, z) in enumerate([(-w / 2, .1 + .24 * j) for j in range(5)] + [(w / 2 * cos(a), h - w / 2 + w / 2 * sin(a)) for a in np.linspace(pi, 0, 8)] + [(w / 2, .1 + .24 * j) for j in range(5)])]; [k.box(.028, .03, h * .8, candy('#ffffff'), M @ T(x, -.09, h * .42), .008) for x in (-.18, .18)]; k.ball(.05, GOLD(), M @ T(w * .32, -.13, h * .45), 12); k.lathe([(0, 0), (.16, 0)], GLOW(), M @ T(0, -.09, h * .74) @ R('X', pi / 2), 18, False); k.box(w * 1.5, .6, .14, candy('#ffd9a0'), M @ T(0, -.35, .04), .05)
def blocks(k, R0, z0, n, h, C, seed, hole=None, q=None, bulge=0.):
    """round wall of soft coral stones"""
    q = q or max(11, int(R0 * 2 * pi / .62))
    for i in range(n):
        r = R0 * (1 + bulge * sin(pi * (i + .5) / n))
        for j in range(q):
            a = (j + .5 * (i % 2)) * 2 * pi / q
            if hole and abs((a - hole[0] + pi) % (2 * pi) - pi) < hole[1] and z0 + h * (i + .5) < hole[2]: continue
            k.box(2 * pi * r / q * .97, .32, h * .96, C[int(rnd(seed + i * 31 + j) * len(C))], R('Z', a + pi / 2) @ T(0, -r + .16, z0 + h * (i + .5)), .075)
def frill(k, R0, z, C, seed, n=None):
    """ring of round corals round the foot of a wall or under a roof"""
    n = n or int(2 * pi * R0 / .30); [k.ball(.15 + .05 * rnd(seed + i), C[i % len(C)], T(R0 * cos(a), R0 * sin(a), z + .03 * rnd(i)) @ Sc(1, 1, .8), 10) for i in range(n) for a in [i * 2 * pi / n]]
def home(kind, seed, wall, wall2, roof, roof2, dr):
    """'snail' round house with a wound roof, 'tower' two floors, 'urchin' dome with soft round spikes, 'fan' house with a fan shell on top"""
    def f():
        k = kit.Kit(seed); W = [candy(wall), candy(wall), candy(wall2)]; A, B = reefmat(roof, None, 2., .25), candy(roof2); D = -pi / 2; w1 = candy('#fff3e2')
        if kind == 'snail': blocks(k, 1.45, 0, 5, .40, W, seed, (D, .36, 1.75)); k.lathe([(1.72, 1.96), (1.78, 2.06), (1.6, 2.2), (.1, 2.5)], w1, None, 30); frill(k, 1.66, 1.98, [candy(roof2), w1], seed); swirl(k, 1.72, 1.9, A, T(0, 0, 1.95), 3.3, .18, B); door(k, T(0, -1.48, 0), dr); [porthole(k, R('Z', a) @ T(0, -1.50, 1.15), .25) for a in (-.95, .95)]
        elif kind == 'tower': blocks(k, 1.25, 0, 5, .42, W, seed, (D, .42, 1.8)); frill(k, 1.32, 2.14, [candy(roof2), w1], seed); blocks(k, 1.06, 2.2, 4, .40, [candy(wall2), candy(wall2), candy(wall)], seed + 5); k.lathe([(1.34, 3.74), (1.36, 3.84), (.1, 4.2)], w1, None, 28); swirl(k, 1.30, 2.3, A, T(0, 0, 3.72), 3.9, -.10, B); door(k, T(0, -1.28, 0), dr); [porthole(k, R('Z', a) @ T(0, -1.10, 2.95), .24) for a in (-.7, .25, 1.2)]
        elif kind == 'urchin':
            k.lathe([(1.75 * cos(a) ** .8, 2.05 * sin(a)) for a in np.linspace(0, pi / 2 - .001, 15)], reefmat(wall, wall2, 1.6, .3), None, 36); door(k, T(0, -1.72, 0), dr, .9, 1.55); [porthole(k, R('Z', a) @ T(0, -1.62, 1.0), .25) for a in (-.85, .85)]; frill(k, 1.80, .05, [candy(roof), w1], seed)
            for i in range(54):
                z = 1 - (i + .5) / 54; a = i * 2.39996; d = Vector((cos(a) * math.sqrt(1 - z * z), sin(a) * math.sqrt(1 - z * z), z)); p = Vector((d.x * 1.72, d.y * 1.72, d.z * 2.02))
                if p.y < -1. and abs(p.x) < 1.35 and p.z < 1.75: continue
                q = T(*p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); k.lathe([(.10, -.05), (.085, .18), (.05, .34)], candy(roof), q, 9); k.ball(.085, B, q @ T(0, 0, .37), 10)
        else: blocks(k, 1.5, 0, 5, .40, W, seed, (D, .36, 1.75), None, .05); k.lathe([(1.72, 1.94), (1.78, 2.05), (1.2, 2.45), (.1, 2.6)], A, None, 30); frill(k, 1.68, 1.98, [w1, candy(roof2)], seed); scallop(k, T(0, -.50, 2.25) @ R('X', .14), 1.75, candy(roof), B, 11, .22); k.ball(.24, mat('#fff6ff', .12, spec=.8), T(0, -.95, 2.55), 18); door(k, T(0, -1.53, 0), dr); [porthole(k, R('Z', a) @ T(0, -1.55, 1.15), .25) for a in (-.95, .95)]
        return ob(k, 'home')
    return once(('home5', kind, seed, wall, roof), f)
# ---------- plants and animals of the reef ----------
def coraltree(c, seed=0, tip='#fff3d8'):
    """branching coral with round pale tips"""
    def f():
        k = kit.Kit(seed); g = np.random.default_rng(seed + 3); m, t = reefmat(c, None, 5., .45), candy(tip)
        def grow(p, d, L, r, n):
            q = [p]; 
            for i in range(5): d = (d + Vector(g.normal(0, .10, 3)) + Vector((0, 0, .07))).normalized(); q.append(q[-1] + d * L / 5)
            rope(k, q, [lerp(r, r * .72, i / 5) for i in range(6)], m, None, 10)
            if n == 0: k.ball(r * .98, t, T(*q[-1]), 12); return
            s = d.orthogonal().normalized(); a0 = g.random() * 6.28
            for j in range(3 if n > 1 else 2): a = a0 + j * 2 * pi / (3 if n > 1 else 2) + g.normal(0, .25); e = (Quaternion(d, a) @ s); grow(q[-1] - d * r * .3, (d * .80 + e * .62).normalized(), L * (.68 + .16 * g.random()), r * .72, n - 1)
        [grow(Vector((.12 * cos(a), .12 * sin(a), 0)), Vector((.35 * cos(a), .35 * sin(a), 1)).normalized(), .62, .135, 3) for a in (.4, 2.5, 4.6)]; k.lathe([(.5, 0), (.42, .10), (.15, .18)], m, None, 16); return ob(k, 'ct')
    return once(('ct', c, seed), f)
def sponge(c, c2, seed=0):
    def f():
        k = kit.Kit(seed); m, d = reefmat(c, None, 4., .6), candy(c2)
        for i in range(6): a = i * 2.4 + seed; q = .30 * math.sqrt(i); h = .95 - .10 * i + .25 * rnd(seed + i); r = .20 - .012 * i; M = T(q * cos(a), q * sin(a), 0) @ R('X', .16 * sin(a) * -1) @ R('Y', .16 * cos(a)); k.lathe([(r * .75, 0), (r, h * .5), (r * 1.08, h * .93), (r * .98, h), (r * .72, h), (r * .60, h * .7)], m, M, 18); k.lathe([(0, h * .72), (r * .62, h * .72)], d, M, 14)
        return ob(k, 'sp')
    return once(('sp', c, seed), f)
def brain(c, c2, seed=0): return puff(40 + seed, reefmat(c, c2, 2.6, .9), .07, 2.6, 4, 2.2)
def anemone(c, tip, seed=0):
    def f():
        k = kit.Kit(seed); m, t = candy(c), mat(tip, .4, .12, name='an' + tip); k.lathe([(.34, 0), (.30, .25), (.36, .36), (.1, .42)], m, None, 20)
        for i in range(34):
            a = i * 2.39996; q = .33 * math.sqrt((i + .5) / 34); L = .44 + .14 * rnd(i + seed); P = [Vector((q * cos(a), q * sin(a), .33)) + Vector((cos(a) * u * u * .7 * q * 2 + .05 * sin(u * 5 + i), sin(a) * u * u * .7 * q * 2, L * u)) for u in np.linspace(0, 1, 7)]; rope(k, P, [.045 - .010 * u for u in range(3)] + [.026] * 4, m, None, 7); k.ball(.048, t, T(*P[-1]), 9)
        return ob(k, 'an')
    return once(('an', c, seed), f)
def kelp(c, seed=0, H=4.5):
    def f():
        k = kit.Kit(seed); m = [candy(c), candy(kit.DARK)] if 0 else [candy(c)]
        for s in range(4):
            a = s * 1.7 + seed; x0, y0 = .28 * cos(a), .28 * sin(a); h = H * (.7 + .3 * rnd(s + seed)); P = [Vector((x0 + .22 * sin(z * 1.5 + s), y0 + .12 * cos(z * 1.2 + s), z)) for z in np.linspace(0, h, 22)]; rope(k, P, [.05] * 22, m[0], None, 7)
            for i in range(2, 21):
                for sd in (-1, 1): L = .52 * (1 - .5 * i / 22); q = T(*P[i]) @ R('Z', .5 * s + .2 * sin(i)) @ R('Y', sd * -.45); V = [(sd * L * u, .02 * sin(pi * u), w * .11 * sin(pi * min(1, u * .93 + .07)) + .16 * L * sin(u * 2)) for u in np.linspace(0, 1, 7) for w in (-1, 1)]; F = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(6)]; k.add(V, F + [x[::-1] for x in F], m[0], q, True)
        return ob(k, 'kelp')
    return once(('kelp', c, seed), f)
def starfish(c, seed=0):
    def f():
        k = kit.Kit(seed); V = [(0, 0, .11)]; n = 50
        for s, z in ((.55, .085), (1, .0)):
            for j in range(n): a = j * 2 * pi / n; r = .18 + .30 * abs(cos(a * 2.5)) ** 1.6; V.append((r * s * cos(a), r * s * sin(a), z))
        k.add(V, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + j, 1 + n + j, 1 + n + (j + 1) % n, 1 + (j + 1) % n) for j in range(n)], candy(c), None, True); [k.ball(.022, candy('#fff3d8'), T(q * cos(a), q * sin(a), .10 - .10 * q), 8) for a in np.arange(5) * 2 * pi / 5 for q in (.10, .20, .30)]; return ob(k, 'st')
    return once(('star', c), f)
def jelly(c, post=True):
    """street lamp: a smiling jellyfish that floats on a curly coral post"""
    def f():
        k = kit.Kit(3); g = mat(c, .25, .75, name='jel' + c); z = 2.55 if post else 0.
        if post: rope(k, [(.05 * sin(u * 9), .05 * cos(u * 9), u * 2.1) for u in np.linspace(0, 1, 26)], [.10 - .03 * u for u in np.linspace(0, 1, 26)], reefmat('#fff3e2', None, 5., .3), None, 12); frill(k, .20, .05, [candy(CO), candy('#fff3e2')], 3, 7); k.lathe([(.06, 2.05), (.20, 2.14), (.17, 2.20), (.02, 2.18)], GOLD(), None, 18)
        k.lathe([(.001, z + .44), (.16, z + .42), (.29, z + .32), (.36, z + .17), (.37, z + .04), (.33, z), (.2, z + .05), (.001, z + .07)][::-1], g, None, 26); [k.ball(.07, mat('#ffffff', .3, .8, name='jelw'), T(.345 * cos(a), .345 * sin(a), z + .01), 10) for a in np.arange(13) * 2 * pi / 13]
        for i in range(8): a = i * pi / 4 + .2; rope(k, [(.20 * cos(a) + .05 * sin(u * 9 + i), .20 * sin(a) + .04 * cos(u * 8 + i), z + .02 - .36 * u) for u in np.linspace(0, 1, 10)], [.028 * (1 - .6 * u) for u in np.linspace(0, 1, 10)], mat('#ffffff', .3, .5, name='jelt'), None, 7)
        ink = mat('#3a2350', .4); [k.ball(.034, ink, T(x, -.352, z + .17) @ Sc(1, .6, 1.25), 10) for x in (-.11, .11)]; rope(k, [(.07 * cos(a), -.372, z + .125 + .045 * sin(a)) for a in np.linspace(pi * 1.1, pi * 1.9, 9)], [.011] * 9, ink, None, 6); return ob(k, 'jelly')
    return once(('jelly', c, post), f)
def fish(c, c2, seed=0):
    """round little fish, looks to -X"""
    def f():
        k = kit.Kit(seed); b, w = candy(c), candy(c2); M = Sc(1.25, .62, 1.); k.ball(.26, b, M, 18); [k.lathe([(.262 * sin(a), -.262 * cos(a)) for a in np.linspace(x, x + .32, 5)], w, M @ R('Y', -pi / 2), 18) for x in (1.05, 1.75)]
        V = [(.30, 0, 0), (.58, .0, .22), (.52, 0, 0), (.58, 0, -.22), (.05, 0, .23), (.20, 0, .42), (.24, 0, .17)]; F = [(0, 1, 2), (0, 2, 3), (4, 5, 6)]; k.add([(x, y + d, z) for d in (-.025, .025) for x, y, z in V], F + [tuple(7 + i for i in f_[::-1]) for f_ in F], w); [(k.ball(.075, candy('#ffffff'), T(-.20, sd * .125, .06), 12), k.ball(.045, mat('#1c1220', .2), T(-.235, sd * .165, .06), 10), k.ball(.016, mat('#ffffff', .3, .6, name='glint5'), T(-.262, sd * .195, .08), 8)) for sd in (-1, 1)]; return ob(k, 'fish')
    return once(('fish', c, c2), f)
def turtle_bus():
    """the town bus: a big kind turtle with windows in the shell.  Swims to -X"""
    def f():
        k = kit.Kit(5); sk, sk2, sh = reefmat('#7fdc8a', '#9fe8a0', 2., .2), candy('#d8f7c2'), candy('#2fa88f'); pl = [candy('#ffb84a'), candy('#ff9a4a')]
        k.lathe([(1.02 * cos(a) ** .75, 1.0 * sin(a)) for a in np.linspace(0, pi / 2 - .001, 16)], sh, Sc(1.75, 1.15, 1.15), 40); k.lathe([(.01, -.34), (.8, -.28), (1.10, -.06), (1.12, .05), (1.02, .12)], sk2, Sc(1.75, 1.15, 1.), 40)
        rope(k, [(1.84 * cos(a), 1.21 * sin(a), .06) for a in np.linspace(0, 2 * pi, 49)], [.10] * 49, candy('#fff3e2'), None, 10)
        for i in range(26):
            z = 1 - (i + .5) / 30; a = i * 2.39996 + .3; d = Vector((cos(a) * math.sqrt(1 - z * z), sin(a) * math.sqrt(1 - z * z), z))
            if z < .46: continue
            p = Vector((d.x * 1.02 * 1.75, d.y * 1.02 * 1.15, d.z * 1.15)); nn = Vector((d.x / 1.75, d.y / 1.15, d.z / 1.15)).normalized(); k.lathe([(.27, -.06), (.25, .05), (.17, .085), (0, .09)], pl[i % 2], T(*p) @ nn.to_track_quat('Z', 'Y').to_matrix().to_4x4(), 6, False)
        for sd in (-1, 1):
            for i in range(5): x = -1.02 + .51 * i; y = sd * 1.15 * math.sqrt(max(.05, 1 - (x / 1.80) ** 2)); a = math.atan2(x / 1.8 ** 2, sd * abs(y) / 1.17 ** 2); M = T(x * 1.02, y * 1.03, .36) @ R('Z', (-a if sd > 0 else -a)) @ (R('Z', pi) if sd > 0 else Matrix()) @ R('X', -.12 if sd < 0 else -.12); porthole(k, M, .17)
        P = [(-1.6, 0, .05), (-1.95, 0, .18), (-2.25, 0, .42)]; rope(k, P, [.42, .36, .34], sk, None, 18); k.ball(.52, sk, T(-2.48, 0, .62) @ Sc(1.08, 1.0, .95), 24)
        for sd in (-1, 1): k.ball(.155, candy('#ffffff'), T(-2.80, sd * .27, .78) @ Sc(.7, 1, 1.15), 16); k.ball(.105, mat('#2a1a3a', .2), T(-2.88, sd * .28, .78) @ Sc(.7, 1, 1.2), 14); k.ball(.036, mat('#ffffff', .3, .6, name='glint5'), T(-2.96, sd * .25, .85), 9); k.ball(.09, candy(PP), T(-2.82, sd * .40, .52) @ Sc(.5, 1, .7), 12)
        rope(k, [(-3.00 + .10 * abs(cos(a)), .24 * cos(a), .50 + .13 * sin(a)) for a in np.linspace(pi * 1.08, pi * 1.92, 11)], [.018] * 11, mat('#2a1a3a', .4), None, 7)
        for sd in (-1, 1):
            for x, L, w, r in ((-1.05, 1.25, .42, .35), (1.15, .85, .32, -.35)): k.ball(1, sk, T(x, sd * 1.05, -.05) @ R('Z', sd * r) @ R('X', -sd * .35) @ T(.12, sd * L * .48, 0) @ Sc(w, L * .62, .11), 18)
        k.lathe([(.10, 0), (.02, .5)], sk, T(1.75, 0, 0) @ R('Y', pi / 2), 12); k.box(1.05, .10, .34, candy('#ffd23f'), T(-.05, -.78, 1.14) @ R('X', -.5), .06); k.box(.12, .1, .1, GOLD(), T(-2.48, 0, 1.13)); k.lathe([(.44, 0), (.46, .05), (.30, .08), (.30, .30), (.25, .34), (0, .36)], candy('#2f6fe0'), T(-2.42, 0, 1.06) @ R('Y', -.06), 24); k.lathe([(.305, .09), (.31, .15)], candy(YL), T(-2.42, 0, 1.06) @ R('Y', -.06), 24); return ob(k, 'bus')
    return once('bus5', f)
# ---------- floor, far world, air ----------
def scales(R0, cy, y0=-9.):
    """square paved with round shells that lie like fish scales"""
    k = kit.Kit(7); C = [candy(c) for c in ('#ffc9a3', '#ffe0bd', '#ffb3a0', '#fff0dc')]; A = [candy(c) for c in ('#8fe6df', '#b6f2ea')]; r = .36; j = 0; y = y0
    while y < cy + R0:
        for i in range(int(2 * R0 / (2 * r)) + 2):
            x = -R0 + (i + .5 * (j % 2)) * 2 * r * .97; d = math.hypot(x, y - cy)
            if d > R0: continue
            c = A if abs(d - R0 * .62) < .42 or d < 1.1 else C; k.lathe([(r * 1.02, -.05), (r * 1.0, .030), (r * .90, .048), (0, .055)], c[int(rnd(i * 7 + j * 31) * len(c))], T(x, y, .0) @ R('X', .065), 22)
        y += r * .88; j += 1
    k.obj(); k = kit.Kit(8); n = int(2 * pi * R0 / .5); [k.ball(.30, (candy('#fff3e2'), candy(PP), candy('#fff3e2'), candy(AQ))[i % 4], T((R0 + .15) * cos(a), cy + (R0 + .15) * sin(a), .02) @ Sc(1, 1, .7), 12) for i in range(n) for a in [i * 2 * pi / n]]; k.obj()
def coned(mt, M, par, al): o = mesh(*al[0], mt, par, M); o.data.color_attributes.new('a', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.repeat(np.asarray(al[1], 'f'), 4)); o.visible_shadow = False; return o
def skin(par, y=72., R0=33., z=2.):
    """the far wall of the air bubble: a thin pearly arc, deeper water outside, light falling from the surface"""
    E = empty(par, T(0, y, z) @ R('X', pi / 2)); A = np.linspace(-.1 * pi, 1.1 * pi, 97); n = len(A)
    def band(r, al, mt, d): V = [(q * cos(a), q * sin(a), d) for q in r for a in A]; coned(mt, None, E, ((V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(r) - 1) for j in range(n - 1)]), [x for x in al for _ in A]))
    band([R0, R0 * 1.1, R0 * 1.5, R0 * 3.4], [.55, .75, .9, 1.], air('deep', '#1676d8', 'a'), -1.); band([R0 * .80, R0 * .93, R0 * .985, R0 * 1.0], [0, .10, .30, .62], air('pearl', '#e6fffb', 'a'), .2); band([R0 * .985, R0 * 1.0, R0 * 1.012, R0 * 1.03], [0, 1, 1, 0], air('pearl2', '#ffffff', 'a'), .4); band([R0 * .95, R0 * .965, R0 * .985], [0, .55, 0], air('pearl3', '#ffb9e6', 'a'), .3); band([R0 * 1.02, R0 * 1.035, R0 * 1.06], [0, .6, 0], air('pearl4', '#8df5ff', 'a'), .3)
    for i in range(9): x = -30 + 7.6 * i + 3 * rnd(i); w = 1.0 + 2.0 * rnd(i + 5); b = 5 + 4 * rnd(i + 9); V = [(x - w, 0, 46), (x + w, 0, 46), (x - w * 1.8 - b, 0, -1), (x + w * 1.8 - b, 0, -1), (x, 0, 46), (x - b, 0, -1)]; coned(air('ray', '#ffffff', 'a'), T(0, y - 26 + 2 * i, 0), par, ((V, [(0, 4, 5, 2), (4, 1, 3, 5)]), [0, 0, 0, 0, .30 + .14 * rnd(i + 3), 0]))
def dune(x, y, r, h, seed, c=('#ffe9c4', '#ffcf9a'), par=None):
    m = sand('dune' + c[0], *c, .0); n, q = 48, 16; V = [(r * u * (1 + .1 * nz(cos(a) * 1.4 + seed, sin(a) * 1.4, 2)) * cos(a), r * u * sin(a), h * (cos(u * pi) * .5 + .5) ** .8 - .6 * u) for u in np.linspace(0, 1, q) for a in np.arange(n) * 2 * pi / n]; return mesh(V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(q - 1) for j in range(n)], m, par, T(x, y, 0), True)
class Bubbles:
    """little air pearls that rise round the camera"""
    def __init__(s, n=26, H=10.):
        s.col = group('pearls'); s.H = H; s.o = []
        for q in range(3):
            k = kit.Kit(q); g = np.random.default_rng(q + 11)
            for i in range(n): x, y = (g.random(2) - .5) * (11, 13) + (0, 9); z = g.random() * H; r = .025 + .055 * g.random() ** 2; [k.ball(r, soap('pearl5', fill=.25), T(x, y, z + d), 12) for d in (0, H)]
            o = k.obj(); o.visible_shadow = False; s.o.append(o)
        CUR['col'] = None; s.amt = 1.
    def tick(s, t, P, yaw=0., amt=1.):
        for q, o in enumerate(s.o): v = .5 + .22 * q; z = (t * v * amt + q * 2.3) % s.H - s.H; o.matrix_basis = T(P[0] + .18 * sin(t * .9 + q), P[1], P[2] - 4.) @ R('Z', yaw) @ T(0, 0, z)
