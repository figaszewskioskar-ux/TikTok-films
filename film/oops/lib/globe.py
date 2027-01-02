"""World of episode 4: the inside of a giant snow globe.  Everything here is new: glass dome, violet sky, turquoise ice houses, pink hills, glitter snow.
Only the drawing tools are shared with the other episodes (boxes, lathe, Kit); no place, building, prop or person of episodes 1-3."""
import bmesh
from mathutils import noise
from .core import *; from . import kit
sin, cos = math.sin, math.cos; nz = lambda *v: noise.noise(Vector(v)); TQ, PK, VI, YE, MI, CRL = '#25c9cf', '#ff7fc4', '#9a6bff', '#ffd23f', '#58e0b4', '#ff8a6b'
# ---------- materials ----------
def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; MATS[name] = m; return m, t, t.nodes['Principled BSDF'], (lambda x: t.nodes.new('ShaderNode' + x)), t.links.new
def _mth(N, L, op, a, b=None):
    n = N('Math'); n.operation = op
    for i, v in enumerate((a, b)):
        if v is None: continue
        L(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', v)
    return n.outputs[0]
def snow(name='snow', a='#ffffff', b='#dfe4ff', glit=1., obj=False, sc=1.):
    """soft snow: big pale blue drifts, fine crumbs, tiny glitter that fades out far away (no flicker)"""
    if name in MATS: return MATS[name]
    m, t, p, N, L = _new(name); c = N('TexCoord').outputs['Object'] if obj else N('NewGeometry').outputs['Position']; n = N('TexNoise'); n.inputs['Scale'].default_value = .55 * sc; n.inputs['Detail'].default_value = 3; L(c, n.inputs[0]); r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = .36; e[1].position = .62; e[0].color = hexk(b); e[1].color = hexk(a); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
    f = N('TexNoise'); f.inputs['Scale'].default_value = 9. * sc; f.inputs['Detail'].default_value = 4; L(c, f.inputs[0]); bu = N('Bump'); bu.inputs['Strength'].default_value = .32; bu.inputs['Distance'].default_value = .035 / sc; L(f.outputs[0], bu.inputs['Height']); L(bu.outputs[0], p.inputs['Normal']); p.inputs['Roughness'].default_value = .85; p.inputs['Specular IOR Level'].default_value = .25
    if glit:
        v = N('TexVoronoi'); v.inputs['Scale'].default_value = 20. * sc; L(c, v.inputs[0]); s = N('SeparateColor'); L(v.outputs['Color'], s.inputs[0]); on = _mth(N, L, 'MULTIPLY', _mth(N, L, 'LESS_THAN', v.outputs['Distance'], .20), _mth(N, L, 'GREATER_THAN', s.outputs[0], .80)); z = N('CameraData').outputs['View Distance']; g = N('MapRange'); g.inputs[1].default_value = 5; g.inputs[2].default_value = 13; g.inputs[3].default_value = 1; g.inputs[4].default_value = 0; L(z, g.inputs[0])
        q = N('ValToRGB'); e = q.color_ramp.elements; e[0].color = hexk('#ffe08a'); e[1].color = hexk('#8fe8ff'); x = e.new(.5); x.color = hexk('#ffb0e6'); L(s.outputs[1], q.inputs[0]); L(q.outputs[0], p.inputs['Emission Color']); L(_mth(N, L, 'MULTIPLY', _mth(N, L, 'MULTIPLY', on, g.outputs[0]), 1.6 * glit), p.inputs['Emission Strength'])
    return m
def ice(c=TQ, glow=.10, rough=.16):
    """frosted ice: every block its own shade, pale rims, white veins"""
    k = f'ice{c}{glow}'
    if k in MATS: return MATS[k]
    m, t, p, N, L = _new(k); a = N('VertexColor'); a.layer_name = 'j'; s = N('SeparateColor'); L(a.outputs[0], s.inputs[0]); h = N('HueSaturation'); h.inputs['Color'].default_value = hexk(c); mr = N('MapRange'); mr.inputs[3].default_value = .74; mr.inputs[4].default_value = 1.20; L(s.outputs[0], mr.inputs[0]); L(mr.outputs[0], h.inputs['Value'])
    w = N('LayerWeight'); w.inputs[0].default_value = .35; n = N('TexNoise'); n.inputs['Scale'].default_value = 2.6; n.inputs['Detail'].default_value = 5; n.inputs['Distortion'].default_value = 1.4; L(N('NewGeometry').outputs['Position'], n.inputs[0]); v = N('MapRange'); v.inputs[1].default_value = .52; v.inputs[2].default_value = .72; v.inputs[4].default_value = .55; L(n.outputs[0], v.inputs[0]); f = _mth(N, L, 'MAXIMUM', _mth(N, L, 'MULTIPLY', w.outputs['Facing'], .55), v.outputs[0])
    x = N('MixRGB'); L(f, x.inputs[0]); L(h.outputs[0], x.inputs[1]); x.inputs[2].default_value = hexk('#eafcff'); L(x.outputs[0], p.inputs['Base Color']); L(x.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = glow; p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .6; bu = N('Bump'); bu.inputs['Strength'].default_value = .18; bu.inputs['Distance'].default_value = .05; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], p.inputs['Normal']); return m
def air(name, c, a=None, k=1.):
    """flat light for sky things; a = name of the vertex colour layer used as transparency"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; o, e = N('OutputMaterial'), N('Emission'); e.inputs[0].default_value = hexk(c); e.inputs[1].default_value = k; MATS[name] = m
    if a: v = N('VertexColor'); v.layer_name = a; s = N('SeparateColor'); L(v.outputs[0], s.inputs[0]); q, x = N('BsdfTransparent'), N('MixShader'); L(s.outputs[0], x.inputs[0]); L(q.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'
    else: L(e.outputs[0], o.inputs[0])
    return m
candy = lambda c: mat(c, .35)
# ---------- drawing ----------
def once(key, f):
    if key not in BOX: o = f(); BOX[key] = o.data; bpy.data.objects.remove(o)
    return BOX[key]
def inst(me, M, par=None): return put(bpy.data.objects.new('g', me), par, M)
def grid(f, X, Y, n, m, mt, M=None, par=None):
    x = np.linspace(*X, n); y = np.linspace(*Y, m); V = [(a, b, f(a, b)) for b in y for a in x]; return mesh(V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], mt, par, M, True)
def puff(key, mt, amp=.16, f=2.1, seg=4, p=2.4):
    """soft lump of snow"""
    def g():
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=seg, radius=1)
        for v in b.verts: d = v.co.normalized(); r = (abs(d.x) ** p + abs(d.y) ** p + abs(d.z) ** p) ** (-1 / p); v.co = d * r * (1 + amp * (nz(*(d * f + Vector((key * 7.1, 0, 3)))) + .45 * abs(nz(*(d * f * 2.7 + Vector((0, key * 3.3, 0)))))))
        m = bpy.data.meshes.new('puff'); b.to_mesh(m); b.free(); m.materials.append(mt); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); return bpy.data.objects.new('x', m)
    return once(('puff', key, mt.name, amp, seg, p), g)
def cap_(k, R0, H, mt, M, seed, n=40, drip=.16, over=1.08):
    """a thick blanket of snow on something round, with a wavy edge that hangs down"""
    V = []; rings = 9
    for i in range(rings):
        u = i / (rings - 1)
        for j in range(n): a = j * 2 * pi / n; w = drip * (.5 + .9 * abs(nz(cos(a) * 2.3 + seed, sin(a) * 2.3, seed * .7))) ; r = R0 * over * sin(u * pi / 2) ** .8; z = H * cos(u * pi / 2) + .07 - (w * max(0, u - .72) / .28); V.append((r * cos(a), r * sin(a), z))
    for j in range(n): a = j * 2 * pi / n; x = V[(rings - 1) * n + j]; V.append((x[0] * .93, x[1] * .93, x[2] - .05))
    k.add(V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(rings) for j in range(n)], mt, M, True)
def bricks(k, R0, z0, n, h, c, seed, door=None, taper=0., q=None):
    """courses of ice blocks round a tower; door = angle left open at the bottom"""
    q = q or max(12, int(R0 * 2 * pi / .62))
    for i in range(n):
        r = R0 * (1 - taper * i / n)
        for j in range(q):
            a = (j + .5 * (i % 2)) * 2 * pi / q
            if door and any(abs((a - d + pi) % (2 * pi) - pi) < w and z0 + h * (i + .5) < hh for d, w, hh in door): continue
            s = 2 * pi * r / q; k.box(s * .965, .30, h * .955, c[int(rnd(seed + i * 31 + j) * len(c))], R('Z', a + pi / 2) @ T(0, -r + .15, z0 + h * (i + .5)) @ R('X', .02 * (rnd(i + j * 3) - .5)), .045)
WARM = lambda: mat('#ffd77a', .25, 1.15, name='hearth')
def round_window(k, M, r=.34, fr='#ffffff'):
    k.lathe([(0, .0), (r, .0)], WARM(), M @ T(0, -.03, 0) @ R('X', pi / 2), 24, False); k.lathe([(r * .94, 0), (r * .98, .13), (r * 1.18, .15), (r * 1.30, .06), (r * 1.30, -.1)], candy(fr), M @ R('X', pi / 2), 24); [k.box(r * 2, .05, .05, candy(fr), M @ T(0, -.06, 0) @ R('Y', a), .012) for a in (0, pi / 2)]
    k.add([(x, y, z) for x, z in [(r * 1.3 * cos(a), r * 1.24 * sin(a)) for a in np.linspace(pi * .12, pi * .88, 13)] for y in (-.22, .02)] + [(x, y, z) for x, z in [(r * 1.1 * cos(a), r * 1.22 * sin(a) + .16) for a in np.linspace(pi * .14, pi * .86, 13)] for y in (-.18, .02)], [(2 * i, 2 * i + 2, 2 * i + 28, 2 * i + 26) for i in range(12)] + [(26 + 2 * i, 28 + 2 * i, 29 + 2 * i, 27 + 2 * i) for i in range(12)], snow(), M, True)
def arch_door(k, M, c, w=.95, h=1.75):
    """round-topped candy door in a thick snow frame"""
    P = [(-w / 2, 0), (-w / 2, h - w / 2)] + [(w / 2 * cos(a), h - w / 2 + w / 2 * sin(a)) for a in np.linspace(pi, 0, 11)][1:-1] + [(w / 2, h - w / 2), (w / 2, 0)]; n = len(P); k.add([(x, -.10, z) for x, z in P] + [(x, .1, z) for x, z in P], [tuple(range(n))[::-1]], candy(c), M)
    for i in range(n - 1):
        (a, b), (e, f) = P[i], P[i + 1]; L = math.hypot(e - a, f - b); m = max(1, int(L / .26)); [k.box(L / m * .97, .36, .20, ice('#d9f7ff', .12), M @ T(lerp(a, e, (q + .5) / m) * 1.10, -.10, lerp(b, f, (q + .5) / m) + .02) @ R('Y', -math.atan2(f - b, e - a)), .05) for q in range(m)]
    [k.box(.03, .03, h * .86, candy(kit.DARK if 0 else '#ffffff'), M @ T(x, -.115, h * .44), .008) for x in (-w * .2, w * .2)]; k.ball(.055, mat('#ffd23f', .25, metal=.4), M @ T(w * .32, -.16, h * .45), 12); k.lathe([(0, 0), (.17, 0), (.17, .04), (0, .04)], WARM(), M @ T(0, -.10, h * .74) @ R('X', pi / 2), 18, False); k.box(w * 1.5, .62, .16, ice('#d9f7ff', .12), M @ T(0, -.35, .04), .06)
def icicles(k, R0, z, n, seed, a0=0., a1=2 * pi):
    for i in range(n): a = lerp(a0, a1, (i + .6 * rnd(seed + i)) / n); L = .18 + .34 * rnd(seed * 3 + i); k.lathe([(0, -L), (.030, -L * .45), (.052, 0), (0, .02)], ice('#bdf3ff', .22), T(R0 * cos(a), R0 * sin(a), z), 7)
def shingles(k, R0, z0, H, c, seed, n=9, bend=.0):
    """steep pointed roof of rounded candy tiles; the tip bends over like a night cap"""
    for i in range(n):
        u = i / n; r = R0 * (1 - u) ** .92; z = z0 + H * u; q = max(6, int(2 * pi * r / .36)); ox = bend * u * u * H
        for j in range(q): a = (j + .5 * (i % 2)) * 2 * pi / q; k.box(2 * pi * r / q * .97, .09, H / n * 1.55, c[(i + (j % 7 == 0)) % len(c)], T(ox, 0, 0) @ R('Z', a + pi / 2) @ T(0, -r * .97, z + .06) @ R('X', -math.atan2(R0, H) - .10), .04)
    k.lathe([(R0 * .985, z0 - .02), (R0 * .5, z0 + H * .5), (.05, z0 + H * .98)], c[0], T(0, 0, 0), 20); k.ball(.20, snow(), T(bend * H * .98, 0, z0 + H * 1.04), 14)
def house(seed=0, kind='cone', wall=TQ, roof=PK, door=YE):
    """turquoise ice house, new for this episode: 'cone' pointed cap, 'dome' igloo, 'two' two floors, 'twin' tower with a small igloo"""
    def f():
        k = kit.Kit(seed); W = [ice(wall), ice({TQ: '#54dede', '#4fb9f0': '#86d3f7', '#7ad9e8': '#a5eaf2'}.get(wall, wall)), ice(wall)]; S = snow(); R_ = [candy(roof), candy(roof), candy('#ffffff')] if seed % 2 else [candy(roof), candy(dk(roof, .86))]; D = -pi / 2
        if kind == 'dome':
            bricks(k, 1.9, 0, 3, .42, W, seed, [(D, .32, 1.6)])
            for i in range(6): u0 = i / 6 * 1.35; r = 1.9 * cos(u0); q = max(5, int(r * 10)); [k.box(2 * pi * r / q * .95, .26, .46, W[(i + j) % 3], R('Z', (j + .5 * (i % 2)) * 2 * pi / q + pi / 2) @ T(0, -r + .05, 1.26 + 1.75 * sin(u0) + .18) @ R('X', -u0 - .12), .05) for j in range(q) if not (i == 0 and abs(((j + .0) * 2 * pi / q - D + pi) % (2 * pi) - pi) < .3)]
            cap_(k, 1.45, .95, S, T(0, 0, 2.38), seed, drip=.30); M = T(0, -1.95, 0); arch_door(k, M, door); [round_window(k, R('Z', s * .95) @ T(0, -1.90, 1.15) , .27) for s in (-1, 1)]; icicles(k, 1.45, 2.30, 15, seed)
        else:
            h2 = kind == 'two'; bricks(k, 1.7, 0, 6 if h2 else 5, .44, W, seed, [(D, .36, 1.75)]); top = 2.64 if h2 else 2.2
            if h2: k.lathe([(1.66, top), (2.0, top + .04), (2.0, top + .16), (1.4, top + .30)], S, None, 30); icicles(k, 1.92, top + .05, 22, seed); bricks(k, 1.42, top + .16, 4, .44, [ice('#8fe9ef'), ice('#b9f3f6')], seed + 5); [round_window(k, R('Z', s * .62) @ T(0, -1.45, top + 1.05), .30) for s in (-1, 1)]; top += 1.95; r = 1.95; H = 2.7
            else: r = 2.15; H = 3.0
            shingles(k, r, top - .10, H, R_, seed, bend=.10 * (1 if seed % 2 else -1)); icicles(k, r * .97, top - .05, 24, seed); [k.add(np.asarray([(r * 1.0 * (1 - u) ** .92 * cos(a + d) * 1.05 + (.10 * (1 if seed % 2 else -1)) * u * u * H, r * (1 - u) ** .92 * sin(a + d) * 1.05, top + H * u + .10 * (1 - abs(d) * 2)) for u in np.linspace(.02, .55, 7) for d in np.linspace(-w, w, 7)]), [(i * 7 + j, i * 7 + j + 1, i * 7 + j + 8, i * 7 + j + 7) for i in range(6) for j in range(6)], S, None, True) for a, w in ((-1.1, .42), (.5, .5), (2.4, .6), (-2.3, .30))]
            arch_door(k, T(0, -1.72, 0), door); [round_window(k, R('Z', s * .88) @ T(0, -1.72, 1.35), .29) for s in (-1, 1)]; k.box(.42, .42, 1.3, W[1], T(.85, .55, top + H * .42), .05); k.box(.56, .56, .18, S, T(.85, .55, top + H * .42 + .70), .08)
            if kind == 'twin': bricks(k, 1.15, 0, 3, .40, W, seed + 9); q = k; [None]; cap_(k, 1.18, 1.05, S, T(0, 0, 0), seed, drip=.2) if 0 else None
        # a garland of coloured lamps over the door
        for i in range(15): a = D + lerp(-1.15, 1.15, i / 14); z = 2.02 - .22 * abs(sin(i / 14 * 3 * pi)); k.ball(.066, mat((PK, YE, '#7cff4a', '#ffffff', VI)[i % 5], .3, 1.0, name='bulb' + str(i % 5)), T((1.80 if kind != 'dome' else 2.0) * cos(a), (1.80 if kind != 'dome' else 2.0) * sin(a), z), 8)
        for i in range(9): a = D + (1 if i % 2 else -1) * (.55 + .22 * (i // 2)) ; k.lathe([(.50 + .25 * rnd(seed + i), 0), (.40, .2), (.2, .34), (0, .38)], S, T(1.95 * cos(a), 1.95 * sin(a), -.05) @ Sc(1, .7, .8 + .5 * rnd(i)), 12)
        o = bpy.data.objects.new('h', k.mesh('ice_house')); return o
    return once(('ghouse', seed, kind, wall, roof, door), f)
def dk(c, k=.8): return '#' + ''.join('%02x' % int(clamp(int(c[i:i + 2], 16) * k, 0, 255)) for i in (1, 3, 5))
def tree(c='#35cdb8', seed=0, lights=True):
    """round-tiered frosty fir with snow on every tier and glass baubles"""
    def f():
        k = kit.Kit(seed); g, S = mat(c, .55, vary=.14, scale=5.), snow(); k.lathe([(.20, 0), (.16, .6), (0, .6)], mat('#b07ad0', .8), None, 10); z = .45; n = 28
        for i in range(4):
            r = 1.15 - .26 * i; h = .95 - .08 * i; w = lambda a, q: 1 + .09 * abs(sin(a * 3.5 + i + seed)) * q
            V = [(r * s * w(a, q) * cos(a), r * s * w(a, q) * sin(a), z + y) for s, y, q in ((.55, .10, 0), (1.0, -.02, 1), (1.04, .09, 1), (.62, h * .50, .6), (.20, h * .95, 0)) for a in np.arange(n) * 2 * pi / n]; F = lambda m: [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(m - 1) for j in range(n)]; k.add(V, F(5), g, None, True)
            V = [(r * s * w(a, q) * cos(a), r * s * w(a, q) * sin(a), z + y - d * (.10 + .16 * abs(nz(cos(a) * 2 + seed, sin(a) * 2, i)))) for s, y, q, d in ((.90, h * .20, 1, 1), (.93, h * .30, 1, .8), (.62, h * .58, .6, 0), (.16, h * 1.02, 0, 0)) for a in np.arange(n) * 2 * pi / n]; k.add(V, F(4), S, None, True)
            if lights: [k.ball(.075, mat((PK, YE, '#ffffff', VI)[(i + j) % 4], .18, .35, name='bauble' + str((i + j) % 4)), T(r * 1.08 * cos(a), r * 1.08 * sin(a), z + .02), 10) for j in range(7 - i) for a in [(j + .4 * i) * 2 * pi / (7 - i)]]
            z += h * .66
        k.ball(.16, mat('#ffe27a', .3, .8, name='topstar'), T(0, 0, z + .40), 12); return bpy.data.objects.new('t', k.mesh('tree'))
    return once(('gtree', c, seed, lights), f)
def lamp(c=PK):
    """candy-stripe post with a round glass lamp and a hat of snow"""
    def f():
        k = kit.Kit(3); w, p = candy('#ffffff'), candy(c); n = 15
        for i in range(n): k.lathe([(.085, i * .17), (.085, (i + 1) * .17)], (w, p)[i % 2], R('Y', 0), 14)
        k.lathe([(.26, 0), (.24, .14), (.12, .24), (.09, .3)], ice(), None, 16); k.lathe([(.10, 2.5), (.17, 2.56), (.17, 2.62), (.08, 2.64)], mat('#ffd23f', .25, metal=.4), None, 16); k.ball(.24, mat('#fff0b8', .2, 1.3, name='lampglass'), T(0, 0, 2.86), 20); cap_(k, .20, .13, snow(), T(0, 0, 2.98), 4, 20, .07); return bpy.data.objects.new('l', k.mesh('lamp'))
    return once(('glamp', c), f)
def garland(P, sag=.5, n=14, par=None):
    """lights on a string from point to point"""
    k = kit.Kit(1)
    for a, b in zip(P, P[1:]):
        a, b = Vector(a), Vector(b); Q = [a.lerp(b, u) - Vector((0, 0, sag * 4 * u * (1 - u))) for u in np.linspace(0, 1, n + 1)]; k.tube(Q, .014, mat('#5a3fa8', .8), None, 5)
        for i, q in enumerate(Q[1:-1]): k.ball(.062, mat((PK, YE, '#7cff4a', '#ffffff', VI)[i % 5], .3, 1.0, name='bulb' + str(i % 5)), T(*(q - Vector((0, 0, .07)))), 9)
    return k.obj(par)
def fence(a, b, c='#ffffff'):
    """low fence of rounded ice-lolly boards"""
    k = kit.Kit(2); a, b = Vector(a), Vector(b); L = (b - a).length; n = int(L / .30); M = T(*a) @ R('Z', math.atan2(b.y - a.y, b.x - a.x)); cs = (TQ, '#ffffff', PK, '#ffffff', YE, '#ffffff')
    for i in range(n): k.box(.20, .07, .72, candy(cs[i % 6]), M @ T((i + .5) * L / n, 0, .36), .05); k.lathe([(0, .10), (.07, .07), (.105, 0), (0, 0)], candy(cs[i % 6]), M @ T((i + .5) * L / n, 0, .70) @ Sc(1, .4, 1), 12)
    [k.box(L, .05, .08, candy('#c9f4ff'), M @ T(L / 2, .05, z), .02) for z in (.22, .52)]; k.box(L, .18, .07, snow(), M @ T(L / 2, .02, .62), .03) if 0 else None; return k.obj()
def paving(cx, cy, R0, seed=0, hole=0.):
    """mosaic of ice stones with a big snowflake in the middle"""
    k = kit.Kit(seed); r = hole; i = 0; C = [ice('#8fe3f2', .05, .22), ice('#a9ecf5', .05, .22), ice('#c3b4ff', .05, .22), ice('#ffc3e4', .05, .22), ice('#dff8ff', .05, .22)]
    while r < R0:
        w = .46; q = max(6, 6 * round(2 * pi * (r + w / 2) / .58 / 6)); da = 2 * pi / q
        for j in range(q):
            a = (j + rnd(i * 3 + seed)) * da; f = abs((a % (pi / 3)) - pi / 6); c = C[4] if f > pi / 6 - .26 / (r + .5) else C[3] if i % 6 == 4 else C[2] if i % 6 == 1 else C[int(rnd(i * 50 + j) * 2)]; g = .022; h = .012 * rnd(i + j * 7); V = []
            for z, e in ((-.12, 0.), (-.004 + h, 0.), (.018 + h, .028)):      # stones that follow the circle, with a soft edge
                for u, v in ((0, -1), (0, 0), (0, 1), (1, 1), (1, 0), (1, -1)): x = r + g + e + u * (w - 2 * g - 2 * e); y = v * (da / 2 - (g + e) / max(x, .2)); V.append((cx + x * cos(a + y), cy + x * sin(a + y), z))
            k.add(V, [tuple(m * 6 + n for n in t) for m in range(2) for n_ in range(6) for t in [(n_, (n_ + 5) % 6, (n_ + 5) % 6 + 6, n_ + 6)]] + [tuple(range(17, 11, -1))], c)
        r += w; i += 1
    return k.obj()
def statue(par=None, M=None):
    """ice puppy on a plinth: the heart of the square"""
    k = kit.Kit(4); I, J, S = ice('#7fe6f0', .22, .10), ice('#b9a5ff', .15), snow(); k.lathe([(1.5, 0), (1.5, .30), (1.25, .34), (1.25, .42), (0, .42)], J, None, 24, False); k.lathe([(1.0, .42), (.92, 1.0), (1.05, 1.06), (1.05, 1.18), (0, 1.18)], I, None, 20, False); B = lambda c, s, m=I, rx=0., ry=0., n=18: k.ball(1, m, T(*c) @ R('X', rx) @ R('Y', ry) @ Sc(*s), n)
    B((0, .15, 1.75), (.46, .55, .62), rx=-.2); B((0, -.18, 2.62), (.56, .50, .48)); B((0, -.60, 2.48), (.24, .20, .17), ice('#d9f7ff', .2)); B((0, -.78, 2.55), (.08, .06, .06), ice('#7a5cff', .2)); [B((s * .52, -.10, 2.60), (.13, .24, .42), ice('#4fd0e6', .2), 0, -s * .25) for s in (-1, 1)]; [B((s * .26, -.34, 1.40), (.15, .18, .36)) for s in (-1, 1)]; [B((s * .30, -.42, 1.24), (.17, .25, .12)) for s in (-1, 1)]; [B((s * .44, .25, 1.35), (.24, .36, .26)) for s in (-1, 1)]; [B((s * .20, -.62, 2.72), (.07, .05, .10), ice('#4a3aa8', .1)) for s in (-1, 1)]
    B((.1, .78, 1.70), (.14, .17, .42), I, -.6); k.ball(1, S, T(0, -.10, 3.02) @ Sc(.44, .40, .14), 16); [k.ball(1, S, T(1.2 * cos(a), 1.2 * sin(a), .42) @ Sc(.34, .22, .12), 12) for a in (.3, 1.8, 3.4, 5.0)]; return k.obj(par, M)
# ---------- the big things outside the town ----------
def hill(x, y, r, h, seed=0, c='pinksnow', par=None, trees=4, homes=0):
    """a round pink hill with snowy tops"""
    H = snow('pinksnow', '#ffc2e2', '#ff9bd2', .6); n = 48; m = 20; V = []
    for i in range(m):
        u = i / (m - 1)
        for j in range(n): a = j * 2 * pi / n; q = r * u * (1 + .10 * nz(cos(a) * 1.4 + seed, sin(a) * 1.4, 2)); z = h * (cos(u * pi) * .5 + .5) ** .85 + .05 * h * nz(q * cos(a) * 3 / r + seed, q * sin(a) * 3 / r, 1) * (1 - u) - .6 * u; V.append((q * cos(a), q * sin(a), z))
    o = mesh(V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(m - 1) for j in range(n)], H, par, T(x, y, 0), True); e = empty(par, T(x, y, 0)); hz = lambda q, a: h * (cos(q * pi) * .5 + .5) ** .85 - .35
    V = []; N_ = 72
    for i in range(14):      # snow lying on the top, same shape as the hill, wavy edge with long tongues
        for j in range(N_): a = j * 2 * pi / N_; u = (.34 + .13 * nz(cos(a) * 2.2 + seed, sin(a) * 2.2, 7) + .07 * sin(a * 9 + seed)) * min(i, 12) / 12; q = r * u * (1 + .10 * nz(cos(a) * 1.4 + seed, sin(a) * 1.4, 2)); V.append((q * cos(a), q * sin(a), h * (cos(u * pi) * .5 + .5) ** .85 + .05 * h * nz(q * cos(a) * 3 / r + seed, q * sin(a) * 3 / r, 1) * (1 - u) - .6 * u + .035 * h * (1 - (min(i, 12) / 12) ** 6) * (i < 13) - .02 * h * (i == 13)))
    mesh(V, [(i * N_ + j, (i + 1) * N_ + j, (i + 1) * N_ + (j + 1) % N_, i * N_ + (j + 1) % N_) for i in range(13) for j in range(N_)], snow(), e, None, True)
    for i in range(trees): a = -pi / 2 + (rnd(seed * 9 + i) - .5) * 2.8; q = .45 + .42 * rnd(seed * 5 + i * 3); s = (.8 + .5 * rnd(i + seed)) * max(1, r / 9); inst(tree(('#35cdb8', '#7ea8ff', '#ff8fcf', '#b18cff')[int(rnd(seed + i * 7) * 4)], i % 3, r < 14), T(q * r * cos(a), q * r * sin(a), hz(q, a)) @ Sc(s, s, s * 1.1), e)
    for i in range(homes): a = -pi / 2 + (i - (homes - 1) / 2) * .62 + .2 * (rnd(seed + i) - .5); q = .50 + .12 * (i % 2); s = max(.8, r / 13); inst(house(20 + (seed + i) % 4, ('cone', 'dome', 'two')[(i + seed) % 3], TQ, (PK, VI, YE, CRL)[(i + seed) % 4], (YE, PK)[i % 2]), T(q * r * cos(a), q * r * sin(a), hz(q, a)) @ R('Z', a + pi / 2) @ Sc(s, s, s), e)
    return o
def dome(x0=0., y=86., R0=31., z=2., par=None):
    """the glass: a great bright arc, its rim, long reflections, and the darker room outside"""
    G = group_col(); c = lambda o, a: (o.data.color_attributes.new('a', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.repeat(np.asarray(a, 'f'), 4)), setattr(o, 'visible_shadow', False))[0]; A = np.linspace(-.12 * pi, 1.12 * pi, 97); E = empty(par, T(x0, y, z) @ R('X', pi / 2)); 
    def band(r, al, mt, d=0., rng=A):
        V = [(q * cos(a), q * sin(a), d) for q in r for a in rng]; n = len(rng); o = mesh(V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(r) - 1) for j in range(n - 1)], mt, E); c(o, [f(a) if callable(f) else f for f in al for a in rng]); return o
    band([R0 * 1.005, R0 * 1.03, R0 * 1.4, R0 * 3.4], [1, 1, 1, 1], air('outside', '#7d5cf0', 'a'), -1.); band([R0 * .72, R0 * .88, R0 * .96, R0 * 1.0], [0, .10, .34, .80], air('glassglow', '#e9dcff', 'a'), .2)
    o = tube([(R0 * 1.01 * cos(a), R0 * 1.01 * sin(a), 0) for a in A], .42, air('rim', '#ffffff', None, 1.), E, None, 10); o.visible_shadow = False; band([R0 * 1.03, R0 * 1.075, R0 * 1.12], [.85, .35, 0], air('glassglow2', '#a98bff', 'a'), .1)
    for a0, a1, r0, r1, k in ((.60, .80, .80, .925, .75), (.555, .585, .815, .915, .6), (.13, .24, .86, .92, .55), (.27, .29, .865, .915, .45)):      # window-shaped reflections
        g = np.linspace(a0 * pi, a1 * pi, 17); f = lambda a: k * (1 - .45 * (a / pi - a0) / (a1 - a0)); band([R0 * r0, R0 * (r0 + .006), R0 * (r1 - .006), R0 * r1], [0, f, f, 0], air('shine', '#ffffff', 'a'), .5, g)
    for i in range(60):      # soft lights of the room outside
        a = lerp(-.05, 1.05, rnd(i * 3 + 1)) * pi; q = R0 * (1.16 + .75 * rnd(i + 60)); r = .5 + 1.5 * rnd(i + 30); n = 20; m = ('#ffb3e6', '#8fe8ff', '#ffe08a', '#c9b0ff')[i % 4]; o = mesh([(q * cos(a), q * sin(a), -.5)] + [(q * cos(a) + r * s * cos(b), q * sin(a) + r * s * sin(b), -.5) for s in (.8, 1) for b in np.arange(n) * 2 * pi / n], [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + j, 1 + n + j, 1 + n + (j + 1) % n, 1 + (j + 1) % n) for j in range(n)], air('bokeh' + m, m, 'a'), E); al = .16 + .22 * rnd(i + 9); c(o, [al] * (1 + n) + [0.] * n)
def group_col(): return CUR['col']
# ---------- furniture of the places ----------
def banks(P, seed=0, s=1.):
    """soft heaps of snow"""
    k = kit.Kit(seed); [k.lathe([(.62 + .5 * rnd(i + seed), 0), (.52, .22), (.26, .40), (0, .46)], snow(), T(x, y, -.05) @ Sc(1.25 * s, .95 * s, s * (.8 + .6 * rnd(i + 4))), 18) for i, (x, y) in enumerate(P)]; return k.obj()
def strip(x0, x1, y0, y1, seed=0):
    """straight lane of ice stones"""
    k = kit.Kit(seed); C = [ice('#8fe3f2', .05, .22), ice('#a9ecf5', .05, .22), ice('#c3b4ff', .05, .22), ice('#ffc3e4', .05, .22)]; n = int((y1 - y0) / .5); m = int((x1 - x0) / .72)
    for j in range(n):
        for i in range(m + 1): x = x0 + (i + .5 * (j % 2)) * (x1 - x0) / (m + .5); k.box((x1 - x0) / (m + .5) * .95, .475, .10, C[3 if i in (0, m) else 2 if (i + j) % 7 == 0 else int(rnd(i * 9 + j * 31 + seed) * 2)], T(x, y0 + (j + .5) * .5, -.035 + .012 * rnd(i + j * 3)), .03)
    return k.obj()
def slide(M, c=TQ, h=2.2):
    """ice slide with a ladder"""
    k = kit.Kit(7); n = 22; P = [(0, -2.9 * u ** 1.1 - (.7 * max(0, u - .8)), h * (1 - ss(u, 0, .92)) + .12) for u in np.linspace(0, 1, n)]; W = [(-.62, .30), (-.56, .30), (-.50, .05), (0, 0), (.50, .05), (.56, .30), (.62, .30), (.62, -.10), (-.62, -.10)]; V = [(x, y, z + d) for _, y, z in P for x, d in W]; m = len(W); k.add(V, [(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(m)] + [tuple(range((n - 1) * m, n * m))], ice(c, .18, .08), None, True)
    k.box(1.3, 1.0, .14, candy(PK), T(0, .5, h + .05), .05); [k.box(.13, .13, h + (1.0 if y > .5 else .9), candy('#ffffff' if y > .5 else YE), T(x, y, 0), .03, 'b') for x in (-.58, .58) for y in (.05, .95)]; [k.box(1.1, .10, .10, candy(YE), T(0, 1.02, .3 + .32 * i), .03) for i in range(int(h / .32))]; [k.box(.07, 1.0, .09, candy(TQ), T(x, .5, h + .62), .03) for x in (-.58, .58)]; k.lathe([(1.0, 0), (.9, .2), (.5, .55), (0, .8)], candy(VI), T(0, .5, h + .95), 4, False); cap_(k, .62, .34, snow(), T(0, .5, h + 1.38), 3, 24, .10); return k.obj(None, M)
def kennel(M, c=PK, seed=0):
    """little puppy igloo with a round door and a bone sign"""
    k = kit.Kit(seed); W = [ice(), ice('#54dede')]; r0 = .95
    for i in range(5): u = i / 5 * 1.4; r = r0 * cos(u); q = max(6, int(r * 13)); [k.box(2 * pi * r / q * .95, .18, .30, W[(i + j) % 2], R('Z', a + pi / 2) @ T(0, -r, r0 * sin(u) + .13) @ R('X', -u - .12), .04) for j in range(q) for a in [(j + .5 * (i % 2)) * 2 * pi / q] if not (i < 2 and abs((a + pi / 2 + pi) % (2 * pi) - pi) < .5)]
    k.ball(.80, mat('#4a3aa8', .9), T(0, .1, .2), 16); k.lathe([(.44, -.12), (.44, .14), (.60, .14), (.60, -.12)], candy(c), T(0, -.92, .42) @ R('X', pi / 2), 24); cap_(k, .74, .38, snow(), T(0, 0, .80), seed, 28, .16); k.ball(.07, candy('#ffffff'), T(-.16, -.95, 1.14), 10); k.ball(.07, candy('#ffffff'), T(.16, -.95, 1.14), 10); k.box(.34, .09, .10, candy('#ffffff'), T(0, -.95, 1.13), .04); return k.obj(None, M)
def hoop(M, c=YE): k = kit.Kit(1); k.tube([(.62 * cos(a), 0, .78 + .62 * sin(a)) for a in np.linspace(0, 2 * pi, 33)], .065, candy(c), None, 10); [k.ball(.075, candy('#ffffff'), T(.62 * cos(a), 0, .78 + .62 * sin(a)), 10) for a in np.arange(8) * pi / 4]; k.box(.5, .4, .14, ice(), T(0, 0, .07), .05); return k.obj(None, M)
def paw(k, M, s, c): k.ball(1, c, M @ Sc(s * .55, .04, s * .46), 16); [k.ball(1, c, M @ T(x * s, 0, z * s) @ Sc(s * .19, .04, s * .24), 12) for x, z in ((-.56, .42), (-.20, .68), (.20, .68), (.56, .42))]
def board(M, c=PK, w=1.5):
    """sign with a paw"""
    k = kit.Kit(2); [k.box(.12, .12, 2.0, candy('#ffffff'), T(x, 0, 0), .03, 'b') for x in (-w * .42, w * .42)]; k.box(w, .12, .92, candy(c), T(0, -.05, 1.55), .12); k.box(w * .88, .06, .76, candy('#fff6fb'), T(0, -.10, 1.55), .09); paw(k, T(0, -.15, 1.46), .34, candy(VI)); cap_(k, .5, .16, snow(), T(0, -.04, 1.98) @ Sc(w * .95, .28, 1), 5, 30, .14); return k.obj(None, M)
def stall(M, c=PK, seed=0):
    """market stall: striped scalloped roof, counter, things on it"""
    k = kit.Kit(seed); w, d = 3.0, 1.5; [k.box(.13, .13, 2.5, candy('#ffffff'), T(x, y, 0), .04, 'b') for x in (-w / 2, w / 2) for y in (0, d)]; n = 8
    for i in range(n): m = candy(c if i % 2 else '#ffffff'); x = (i - n / 2 + .5) * (w + .3) / n; k.box((w + .3) / n * .985, 2.1, .07, m, T(x, d / 2 - .25, 2.62) @ R('X', .30), .02); k.lathe([(0, 0), (.20, 0), (.20, .05), (0, .05)], m, T(x, -.78, 2.28) @ R('X', pi / 2), 16, False)
    cap_(k, .5, .18, snow(), T(0, d / 2 + .05, 2.80) @ Sc(w * 1.0, 1.15, 1), seed, 40, .12); [k.box(w / 9 * .96, .10, .88, (candy('#d9c2ff') if i % 2 else candy('#efe4ff')), T((i - 4) * w / 9, -.10, .44), .03) for i in range(9)]; k.box(w + .2, .74, .12, ice('#d9f7ff', .12), T(0, .08, .93), .04); return k, M
def cocoa_pot(k, M, s=1.): g = mat('#ff6f9f', .25); k.lathe([(0, 0), (.34 * s, 0), (.44 * s, .18 * s), (.42 * s, .48 * s), (.36 * s, .56 * s), (.38 * s, .60 * s), (.34 * s, .58 * s), (.33 * s, .50 * s)], g, M, 24); k.lathe([(0, .50 * s), (.34 * s, .50 * s)], mat('#7a3f22', .2), M, 24, False); [k.ball(.055 * s, candy('#ffffff'), M @ T(.2 * s * cos(a), .2 * s * sin(a), .52 * s), 8) for a in (0, 1.3, 2.7, 4.1, 5.2)]; [k.tube([(x * .42 * s, 0, .42 * s), (x * .58 * s, 0, .40 * s), (x * .58 * s, 0, .24 * s), (x * .44 * s, 0, .20 * s)], .035 * s, g, M) for x in (-1, 1)]
def cup(k, M, c=TQ, s=1.): k.lathe([(0, 0), (.07 * s, 0), (.085 * s, .15 * s), (.075 * s, .15 * s), (.07 * s, .11 * s)], candy(c), M, 16); k.lathe([(0, .12 * s), (.075 * s, .12 * s)], mat('#7a3f22', .2), M, 16, False); k.ball(.030 * s, candy('#ffffff'), M @ T(.01, 0, .13 * s), 8); k.ball(.026 * s, candy('#ffd6ea'), M @ T(-.03 * s, .01, .13 * s), 8); k.tube([(.08 * s, 0, .12 * s), (.13 * s, 0, .10 * s), (.12 * s, 0, .05 * s), (.08 * s, 0, .04 * s)], .012 * s, candy(c), M)
def folded(k, M, c, n=1):
    """pile of folded blankets"""
    for i in range(n): m = mat(c[i % len(c)], .95, vary=.06, scale=30.); [k.box(.62, .46, .062, m, M @ T(.01 * (i % 2), 0, .035 + .15 * i + .066 * j) @ R('Z', .04 * (rnd(i) - .5)), .03) for j in range(2)]; k.box(.64, .07, .135, mat('#ffffff', .95), M @ T(0, -.10, .068 + .15 * i), .03)
def pillow(M, c=PK): return inst(puff(31, mat(c, .9), .03, 1.6, 4, 3.6), M @ T(0, 0, .15) @ Sc(.42, .36, .15))
def hang(a, b, cs, sag=.18):
    """washing line with blankets"""
    k = kit.Kit(3); a, b = Vector(a), Vector(b); p = lambda u: a.lerp(b, u) - Vector((0, 0, sag * 4 * u * (1 - u))); k.tube([p(u) for u in np.linspace(0, 1, 17)], .016, candy('#ffffff'), None, 6); n = len(cs); yaw = math.atan2(b.y - a.y, b.x - a.x)
    for i, c in enumerate(cs):
        o = p((i + .5) / n); w = (b - a).length / n * .84; h = .95 + .2 * (i % 2); N_, M_ = 13, 9; V = [(w * (u - .5), .05 * sin(u * 12 + i) * v, -h * v) for v in np.linspace(0, 1, M_) for u in np.linspace(0, 1, N_)]; F = [(j * N_ + q, j * N_ + q + 1, (j + 1) * N_ + q + 1, (j + 1) * N_ + q) for j in range(M_ - 1) for q in range(N_ - 1)]; A = [f for f in F if (f[0] // N_) not in (1, 6)]; B = [f for f in F if (f[0] // N_) in (1, 6)]; k.add(V, A, mat(c, .95, vary=.06, scale=30.), T(*o) @ R('Z', yaw), True); k.add(V, B, mat('#ffffff', .95), T(*o) @ R('Z', yaw), True); [k.box(.05, .07, .12, candy(YE), T(*o) @ R('Z', yaw) @ T(x * w * .42, 0, .03), .015) for x in (-1, 1)]
    return k.obj()
def lantern(k, M, c=YE): k.lathe([(0, 0), (.12, .02), (.17, .12), (.17, .24), (.12, .34), (0, .36)], mat({YE: '#ffe08a', PK: '#ffa6d8', TQ: '#9af0f2'}.get(c, '#ffe08a'), .3, 1.0, name='lantern' + c), M @ T(0, 0, -.40), 16); [k.lathe([(.09, z), (.11, z + .03), (.06, z + .05)], candy('#ffffff'), M @ T(0, 0, -.42), 12) for z in (-.02, .36)]
def table(k, M, c): k.lathe([(0, .62), (.55, .62), (.55, .54), (0, .54)], ice(c, .12), M, 24, False); k.lathe([(.28, 0), (.12, .10), (.10, .54)], ice(), M, 16)
class Flakes:
    """glitter snow: four sheets of little flakes that fall for ever round the camera"""
    def __init__(s, n=105, H=11.):
        s.col = group('flakes'); s.H = H; s.o = []
        for q in range(6):
            V, F = [], []; g = np.random.default_rng(q)
            for i in range(n):
                x, y = (g.random(2) - .5) * (15, 17) + (0, 9); z = g.random() * H; r = (.011 + .014 * g.random()) * (1 + .05 * y); a = g.random() * pi; u, v = Vector((cos(a), .3 * sin(a * 3), sin(a))) * r, Vector((-sin(a), .2, cos(a))) * r
                for dz in (0, H):
                    P = Vector((x, y, z + dz)); k = len(V); V += [tuple(P + d) for d in (u, v * .55, -u, -v * .55)] + [tuple(P + d) for d in (v, u * .55, -v, -u * .55)]; F += [(k, k + 1, k + 2, k + 3), (k + 4, k + 5, k + 6, k + 7)]
            o = mesh(V, F, mat(('#ffffff', '#ffe08a', '#ffffff', '#ffc4ee', '#ffffff', '#a8f0ff')[q], .5, .85, name='flake' + str(q))); o.visible_shadow = False; s.o.append(o)
        CUR['col'] = None; s.amt = 1.
    def tick(s, t, P, yaw=0., amt=1.):
        for q, o in enumerate(s.o): v = .42 + .13 * q; z = -((t * v * amt + q * 1.7) % s.H); o.matrix_basis = T(P[0] + .35 * sin(t * .5 + q), P[1] - .3, P[2] - 5.2 + .2 * sin(q)) @ R('Z', yaw) @ T(0, 0, z)
