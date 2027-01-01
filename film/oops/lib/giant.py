"""World of episode 3: a town on the hands and shoulders of a sleeping stone giant.  Cliffs, clouds, houses, bridges, deck."""
import bpy, math, bmesh
from mathutils import Vector, noise
from .core import *
sin, cos = math.sin, math.cos
def _nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; return m, t, t.nodes['Principled BSDF'], lambda x: t.nodes.new('ShaderNode' + x)
def ramp(t, N, src, stops):
    r = N('ValToRGB'); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for q, (p, c) in zip(e, stops): q.position = p; q.color = hexk(c)
    t.links.new(src, r.inputs[0]); return r.outputs[0]
def rock(name, cols=None, moss=('#3f8f2e', '#86cc3c'), band=.35, sc=.22, lo=.25, hi=.62):
    """stone with horizontal layers; everything that faces up grows moss"""
    if name in MATS: return MATS[name]
    m, t, b, N = _nodes(name); L = t.links.new; g, c = N('NewGeometry'), N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (sc * .35, sc * .35, sc * 2.2); L(g.outputs['Position'], mp.inputs[0]); n = N('TexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 5; L(mp.outputs[0], n.inputs[0]); col = ramp(t, N, n.outputs[0], list(zip((.30, .44, .55, .70), cols)))
    n2 = N('TexNoise'); n2.inputs['Scale'].default_value = sc * 2.2; n2.inputs['Detail'].default_value = 4; L(g.outputs['Position'], n2.inputs[0]); mc = ramp(t, N, n2.outputs[0], ((.35, moss[0]), (.65, moss[1]))); sp = N('SeparateXYZ'); L(g.outputs['Normal'], sp.inputs[0]); a = N('Math'); a.operation = 'MULTIPLY_ADD'; L(n2.outputs[0], a.inputs[0]); a.inputs[1].default_value = 1.5; a.inputs[2].default_value = -.75; s = N('Math'); L(a.outputs[0], s.inputs[0]); L(sp.outputs[2], s.inputs[1])
    mr = N('MapRange'); mr.inputs[1].default_value = lo; mr.inputs[2].default_value = hi; L(s.outputs[0], mr.inputs[0]); mx = N('MixRGB'); L(mr.outputs[0], mx.inputs[0]); L(col, mx.inputs[1]); L(mc, mx.inputs[2]); L(mx.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9; bu = N('Bump'); bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .5; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], b.inputs['Normal']); MATS[name] = m; return m
def wood(name='deck', a='#a8662c', b_='#eba654', ax=1, sc=1.6):
    if name in MATS: return MATS[name]
    m, t, b, N = _nodes(name); L = t.links.new; c, o = N('TexCoord'), N('ObjectInfo'); mp = N('Mapping'); v = [sc * 7] * 3; v[ax] = sc * .5; mp.inputs['Scale'].default_value = v; L(c.outputs['Object'], mp.inputs[0]); L(o.outputs['Random'], mp.inputs['Location']) if 0 else None
    ad = N('VectorMath'); cm = N('CombineXYZ'); ml = N('Math'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = 37; L(o.outputs['Random'], ml.inputs[0]); [L(ml.outputs[0], cm.inputs[i]) for i in range(3)]; L(mp.outputs[0], ad.inputs[0]); L(cm.outputs[0], ad.inputs[1]); n = N('TexNoise'); n.inputs['Detail'].default_value = 4; n.inputs['Scale'].default_value = 1; n.inputs['Distortion'].default_value = .6; L(ad.outputs[0], n.inputs[0])
    col = ramp(t, N, n.outputs[0], ((.30, a), (.66, b_))); h = N('HueSaturation'); mr = N('MapRange'); mr.inputs[3].default_value = .78; mr.inputs[4].default_value = 1.18; L(o.outputs['Random'], mr.inputs[0]); L(mr.outputs[0], h.inputs['Value']); L(col, h.inputs['Color']); L(h.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55; bu = N('Bump'); bu.inputs['Strength'].default_value = .25; bu.inputs['Distance'].default_value = .02; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], b.inputs['Normal']); MATS[name] = m; return m
def haze(far=800., col='#cfe6f5', mx=.40, near=0.):
    """air: everything fades to the colour of the sky with distance (works in EEVEE and Cycles)"""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('hz') or 'Principled BSDF' not in m.node_tree.nodes: continue
        t = m.node_tree; o = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'), None); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; c, p, q, e, x = N('CameraData'), N('Math'), N('Math'), N('Emission'), N('MixShader'); p.operation = 'DIVIDE'; p.inputs[1].default_value = far; sb = N('Math'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = near; sb.use_clamp = False; L(c.outputs['View Distance'], sb.inputs[0]); mxn = N('Math'); mxn.operation = 'MAXIMUM'; mxn.inputs[1].default_value = 0; L(sb.outputs[0], mxn.inputs[0]); L(mxn.outputs[0], p.inputs[0]); q.operation = 'MINIMUM'; q.inputs[1].default_value = mx; L(p.outputs[0], q.inputs[0]); e.inputs[0].default_value = hexk(col); e.inputs[1].default_value = .95; src = o.inputs[0].links[0].from_socket; L(q.outputs[0], x.inputs[0]); L(src, x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m['hz'] = 1
def lump(key, mt, seg=4, amp=.28, f=1.6, sq=1.):
    k = ('lump', key, mt.name)
    if k not in BOX:
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=seg, radius=1)
        for v in b.verts: d = v.co.normalized(); v.co = d * (1 + amp * (1.2 * noise.noise(d * f + Vector((key * 7.3, 0, 0))) + .9 * abs(noise.noise(d * f * 2.6 + Vector((0, key * 3.1, 0)))) )) ; v.co.z *= sq
        m = bpy.data.meshes.new('lump'); b.to_mesh(m); b.free(); m.materials.append(mt); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); BOX[k] = m
    return BOX[k]
def inst(me, M, par=None): return put(bpy.data.objects.new('i', me), par, M)
def leafm(n, a, b): return rock('leaf' + n, (a, a, b, b), (b, b), sc=1.2)
def tree(x, y, z, s=1., k=0, par=None, col=None):
    A = [('1', '#2f7d2a', '#66b53a'), ('2', '#3c8f2f', '#8ccb45'), ('3', '#26704a', '#4fae62'), ('4', '#e07a9a', '#ffb7cc'), ('5', '#d9861f', '#ffc24a')][int(rnd(k) * 3) if col is None else col]; m = leafm(*A); e = empty(par, T(x, y, z) @ R('Z', k * 1.7) @ Sc(s, s, s)); tube([(0, 0, -.3), (.05, 0, 1.0), (0, .05, 2.2)], .16, mat('#6f4526', .95), e)
    for i, (X, Y, Z, r) in enumerate(((0, 0, 2.9, 1.15), (.75, .2, 2.3, .8), (-.7, -.25, 2.4, .85), (.1, -.65, 2.1, .7), (-.1, .7, 2.5, .8))): inst(lump((k + i) % 4, m, 3, .45, 2.2), T(X, Y, Z) @ R('Z', i + k) @ Sc(r, r, r * .88), e)
ROOF = ('#d8402f', '#2f86d6', '#8a46c9', '#1fa392', '#ef8b22', '#d93a86', '#4aa83a'); WALL = ('#fff1d6', '#ffe0a8', '#f7f4ea', '#ffd2bd', '#d9ecf5')
def cottage(x, y, z, rot=0., s=1., k=0, par=None, h=None):
    """small timber house with a steep pointed roof"""
    e = empty(par, T(x, y, z) @ R('Z', rot) @ Sc(s, s, s)); w, d, h = 2.6 + .6 * rnd(k), 2.4, h or 2.2 + 1.6 * rnd(k + 5); q = mat('#6b3f22', .9); c = mat(WALL[int(rnd(k + 2) * 5)], .9); rf = mat(ROOF[int(rnd(k + 9) * 7)], .8); lit = mat('#ffd36a', .3, 1.1, name='lit2'); box(w, d, h + .8, c, e, T(0, 0, -.8), .05, org='b')
    for X in (-1, 1):
        for Y in (-1, 1): box(.18, .18, h + .8, q, e, T(X * w / 2, Y * d / 2, -.8), .02, org='b')
    for zz in (h * .5, h - .05): box(w + .16, d + .16, .15, q, e, T(0, 0, zz), .02)
    H = 1.7 + .9 * rnd(k + 3); W, D = w / 2 + .35, d / 2 + .35
    if k % 4 == 0: lathe([(0, H * 1.5), (.25, H * 1.05), (W * .6, H * .45), (W * 1.15, -.05), (W * 1.05, -.12), (0, -.1)], rf, e, T(0, 0, h), 8, False)
    else:
        mesh([(-W, -D, 0), (W, -D, 0), (W, D, 0), (-W, D, 0), (0, -D * 1.05, H), (0, D * 1.05, H)], [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5), (3, 2, 1, 0)], rf, e, T(0, 0, h))
        for sd in (-1, 1):
            for i in range(5): u = (i + .5) / 5; box(.10, D * 2.12, .07, mat(dk2(ROOF[int(rnd(k + 9) * 7)], .8), .85), e, T(sd * W * (1 - u), 0, h + H * u + .03) @ R('Y', sd * math.atan2(H, W)), .02)
    box(.62, .08, 1.15, mat('#8a5228', .8), e, T(0, -d / 2 - .04, 0), .04, org='b'); [box(.44, .06, .5, lit, e, T(sd * w * .31, -d / 2 - .04, h * .76), .02) for sd in (-1, 1)]; [box(.06, .44, .5, lit, e, T(sd * (w / 2 + .03), 0, h * .7), .02) for sd in (-1, 1)]; box(.34, .34, 1.1, mat('#b9a58f', .9), e, T(w * .28, .3, h + H * .35), .04, org='b'); return e
def dk2(h, k): return '#' + ''.join('%02x' % min(255, int(int(h[i:i + 2], 16) * k)) for i in (1, 3, 5))
def tower(x, y, z, s=1.):
    e = empty(None, T(x, y, z) @ Sc(s, s, s)); c = mat('#fff3dc', .9); q = mat('#6b3f22', .9); r = mat('#1fa392', .8); g = mat('#ffc93a', .3, .25, name='gold')
    for i, (R0, z0, h) in enumerate(((2.9, 0, 3.2), (2.2, 4.1, 2.8), (1.5, 7.8, 2.4))):
        lathe([(R0, z0 - 1), (R0 * .97, z0 + h), (0, z0 + h)], c, e, None, 8, False); [box(.17, .17, h + 1, q, e, T(R0 * cos(a), R0 * sin(a), z0 - 1), .02, org='b') for a in np.arange(8) * pi / 4]; lathe([(R0 * .62, z0 + h + 1.05), (R0 * 1.0, z0 + h + .35), (R0 * 1.42, z0 + h - .05), (R0 * 1.36, z0 + h - .18), (0, z0 + h - .1)], r, e, None, 8, False); lathe([(R0 * 1.44, z0 + h - .12), (R0 * 1.44, z0 + h + .02)], g, e, None, 8, False); [box(.55, .1, .85, mat('#ffd36a', .3, 1.1, name='lit2'), e, R('Z', a + pi / 8) @ T(0, -R0 * .93, z0 + h * .5), .03) for a in np.arange(8) * pi / 4]
    lathe([(1.75, 10.9), (.9, 12.3), (.3, 14.2), (0, 15.6)], mat('#d8402f', .8), e, None, 8, False); lathe([(1.5, 10.0), (1.9, 10.75), (1.75, 10.9)], g, e, None, 8, False); ball(.28, g, e, T(0, 0, 15.7)); box(1.5, .1, 1.5, mat('#fffdf5', .8), e, T(0, -2.28, 5.6) @ R('Y', 0), .3)
def blob(mt, M, f=.5, amp=.12, sq=None, par=None, seg=5, p=4.):
    """super-ellipsoid stone block: blocky but worn by a thousand years"""
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=seg, radius=1)
    S = M.to_scale()
    for v in b.verts:
        d = v.co.normalized(); r = (abs(d.x) ** p + abs(d.y) ** p + abs(d.z) ** p) ** (-1 / p); q = d * r; w = Vector((q.x * S.x, q.y * S.y, q.z * S.z)); k = amp * (noise.noise(w * f * .35) * 1.3 + .6 * noise.noise(w * f) + .25 * noise.noise(w * f * 2.6)); v.co = q + Vector((d.x / S.x, d.y / S.y, d.z / S.z)) * k * 4
    m = bpy.data.meshes.new('blob'); b.to_mesh(m); b.free(); m.materials.append(mt); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); return put(bpy.data.objects.new('blob', m), par, M)
def cliff(x, y, r, h, k=0, z0=-70, tr=6):
    m = rock('cliff', ('#7d6a58', '#a58d73', '#c9ae8c', '#e0caa6')); n, s = 56, 72; V = []; 
    for i in range(n + 1):
        u = i / n; z = z0 + (h - z0) * u; st = 1 + .035 * sin(z * .34 + k * 2) + .018 * sin(z * .9 + k); R0 = r * st * (1.12 - .20 * u) * (1 if u < .97 else .86)
        for j in range(s): a = j * 2 * pi / s; d = Vector((cos(a), sin(a), 0)); q = d * R0; g = noise.noise(Vector((q.x * .11 + k * 9, q.y * .11, z * .025))) * .55 + .22 * abs(noise.noise(Vector((q.x * .4, q.y * .4 + k, z * .09)))); w = R0 * (1 + g); V.append((w * cos(a), w * sin(a), z + 1.5 * noise.noise(Vector((q.x * .2, q.y * .2, k)))))
    V.append((0, 0, h + 1.2)); F = [(i * s + j, i * s + (j + 1) % s, (i + 1) * s + (j + 1) % s, (i + 1) * s + j) for i in range(n) for j in range(s)] + [(n * s + j, n * s + (j + 1) % s, (n + 1) * s) for j in range(s)]; mesh(V, F, m, None, T(x, y, 0), True)
    for i in range(tr): a = rnd(k * 20 + i) * 6.28; q = r * .72 * rnd(k * 20 + i + 7) ** .5; tree(x + q * cos(a), y + q * sin(a), h - .2, 1.5 + 1.3 * rnd(i + k), k * 5 + i)
    for i in range(tr * 2): a = -pi / 2 + (rnd(k * 31 + i) - .5) * 2.6; zz = lerp(-12, h * .95, rnd(k * 17 + i * 3)); inst(lump(i % 4, leafm('1', '#2f7d2a', '#66b53a'), 3, .45, 2.2), T(x + r * 1.02 * cos(a), y + r * 1.02 * sin(a), zz) @ Sc(1.5, 1.2, 1.1 + rnd(i)))
def fall(x, y, z, w, h):
    """waterfall: a curved ribbon with foam"""
    k = 'water'
    if k not in MATS:
        m, t, b, N = _nodes(k); L = t.links.new; g = N('NewGeometry'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (1.8, 1.8, .06); L(g.outputs['Position'], mp.inputs[0]); n = N('TexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 3; L(mp.outputs[0], n.inputs[0]); c = ramp(t, N, n.outputs[0], ((.35, '#7cc9f2'), (.6, '#ffffff'))); L(c, b.inputs['Base Color']); L(c, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .35; b.inputs['Roughness'].default_value = .5; MATS[k] = m
    V = []; F = []; n = 30
    for i in range(n + 1): u = i / n; V += [(X * w / 2 * (1 + .5 * u), -2.2 * min(1, (u * 5)) ** .5 - .8 * (1 - abs(X)), -h * u) for X in (-1, -.5, 0, .5, 1)]
    for i in range(n): F += [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for j in range(4)]
    mesh(V, F, MATS[k], None, T(x, y, z), True)
def clouds(seed, X, Y, Z, n, s):
    m = mat('#edf3fb', 1., .04, name='cloud')
    for i in range(n):
        u, v, w = rnd(seed + i), rnd(seed + i + 500), rnd(seed + i + 900); x, y = lerp(*X, u), lerp(*Y, v); q = s * (.6 + .8 * w); z = lerp(*Z, rnd(seed + i + 77))
        for j in range(7): a = j * 1.9 + i; r = q * (1. if j == 0 else .45 + .35 * rnd(i * 9 + j)); inst(lump(j % 4, m, 4, .42, 1.9), T(x + (0 if j == 0 else q * 1.15 * cos(a)), y + (0 if j == 0 else q * .7 * sin(a)), z + (.25 * q if j == 0 else q * .25 * rnd(j + i) - q * .1)) @ R('Z', a) @ Sc(r, r, r * .72))
def bridge(a, b, sag=3., w=1.6, n=None):
    a, b = Vector(a), Vector(b); L = (b - a).length; n = n or int(L / .8); p = lambda u: a.lerp(b, u) - Vector((0, 0, sag * 4 * u * (1 - u))); yaw = math.atan2(b.y - a.y, b.x - a.x); m = wood('plank', '#9a6230', '#d79a55', 1, 1.); rp = mat('#e6cf9c', .95)
    for i in range(n): q = p((i + .5) / n); box(.5, w, .10, m, None, T(*q) @ R('Z', yaw), .02)
    for sd in (-1, 1):
        o = Vector((-sin(yaw), cos(yaw), 0)) * sd * w / 2; tube([p(i / 24) + o + Vector((0, 0, 1.0)) for i in range(25)], .06, rp); [box(.10, .10, 1.05, m, None, T(*(p((i + .5) / (n // 3)) + o)), .02, org='b') for i in range(n // 3)]
def flower(x, y, z, c, s=1., k=0):
    e = empty(None, T(x, y, z) @ R('Z', k) @ R('X', .15 * sin(k * 3)) @ Sc(s, s, s)); tube([(0, 0, 0), (.02, 0, .2), (0, 0, .36)], .012, mat('#3f9a34', .8), e); m = mat(c, .7); [ball(.055, m, e, T(.075 * cos(a), .075 * sin(a), .38) @ Sc(1, 1, .5), 12) for a in np.arange(6) * pi / 3]; ball(.045, mat('#ffd23c', .6), e, T(0, 0, .40), 10)
    for sd in (-1, 1): ball(.07, mat('#4fb03c', .8), e, T(sd * .07, 0, .12) @ R('Y', sd * .7) @ Sc(1, .4, .25), 10)
G = Vector((0, 92, 0))
class Giant:
    """the giant, asleep behind the valley.  eye(sd, k, look) opens an eye, talk(k) moves the mouth, wave(k, a) lifts his right arm"""
    def __init__(s, pos=G):
        m = rock('giant', ('#7b6f6a', '#a3958a', '#c2b3a0', '#dccdb6'), ('#4a9a34', '#8fd044'), sc=.16, lo=.30, hi=.70); dark = mat('#3d3f4a', 1.); s.base = Vector(pos); s.e = e = empty(None, T(*pos)); s.arm = []; s.eyes = {}
        blob(m, T(0, 8, -6) @ Sc(24, 13, 30), .30, .22, par=e)
        for sd in (-1, 1):
            A = [blob(m, T(sd * 23.5, 3, 15) @ R('Y', sd * .18) @ Sc(8.5, 10, 9.5), .35, .2, par=e), blob(m, T(sd * 25.5, -5, -1) @ R('X', -.30) @ Sc(6.6, 7, 15), .35, .2, par=e), blob(m, T(sd * 18, -20, -7) @ R('Z', sd * .62) @ R('X', .10) @ Sc(6, 15, 5.5), .35, .2, par=e)]
            A += [blob(m, T(sd * (2.6 + i * 3.9), -38.2 + i * 1.5, -7.0 + .25 * i) @ R('Z', sd * (.10 + .17 * i)) @ R('X', -.30) @ Sc(1.85, 3.4, 4.0), .6, .12, par=e, seg=4) for i in range(4)]; blob(m, T(sd * 10.5, -27, -7.5) @ Sc(11, 12, 4.6), .35, .2, par=e)
            if sd > 0: s.arm = A[1:]
        s.hm = T(0, -3, 24) @ R('X', .10); s.h = h = empty(e, s.hm); blob(m, T(0, 0, 12.5) @ Sc(14.5, 12, 13), .30, .20, par=h); F = -12.2; lid = rock('giant2', ('#8a7d76', '#b0a294', '#cbbca8', '#dfd1bb'), ('#4a9a34', '#8fd044'), sc=.2, lo=.9, hi=1.3); lf = leafm('1', '#2f7d2a', '#66b53a'); W, I, P, H = mat('#fffdf5', .35), mat('#6fae3a', .3), mat('#1d2a1c', .25), mat('#ffffff', .2, .6, name='gsh')
        for sd in (-1, 1):
            L = T(sd * 6.0, F + .7, 12.6); lo = blob(lid, L @ Sc(3.7, 1.7, 2.7), .5, .05, par=h, seg=4, p=2.3); Q = [(sd * 6.0 + 3.7 * cos(a), F - 1.15 + .5 * abs(cos(a)) ** 2, 12.1 + 1.7 * sin(a)) for a in np.linspace(pi * 1.02, pi * 1.98, 15)]; la = [tube(Q, .34, dark, h)] + [tube([Q[i], (Q[i][0] + (Q[i][0] - sd * 6) * .22, Q[i][1] - .4, Q[i][2] - 1.15)], .22, dark, h) for i in (2, 5, 9, 12)]
            wb = ball(1, W, h, L @ Sc(3.5, 1.35, 3.1), 32); ir = ball(1, I, h, L, 28); pu = ball(1, P, h, L, 24); sh = ball(1, H, h, L, 14); s.eyes[sd] = (L, lo, la, wb, ir, pu, sh)
            for j in range(5): inst(lump(j % 4, lf, 3, .45, 2.2), T(sd * (3.2 + j * 1.5), F - .3, 17.6 - .22 * (j - 1.6) ** 2) @ Sc(1.35, 1.0, .85), h)
            blob(m, T(sd * 15., 0, 11) @ Sc(2.3, 3.4, 4), .5, .12, par=h, seg=4, p=2.6); ball(1, mat('#e8a58e', 1.), h, T(sd * 9.3, F + .9, 8.2) @ Sc(2.0, .9, 1.1))
        blob(m, T(0, F - .9, 9.6) @ Sc(2.3, 2.6, 2.5), .5, .08, par=h, seg=4, p=2.6); s.smile = tube([(5.2 * sin(a), F - .55 + .6 * abs(sin(a)) ** 2, 6.1 - 2.0 * cos(a) + .9) for a in np.linspace(-1.15, 1.15, 17)], .36, dark, h); s.mouth = ball(1, mat('#5a2530', .7), h, None, 28); s.tongue = ball(1, mat('#e07a78', .6), h, None, 20)
        for r in range(3):
            for i in range(13 - 3 * r): n = 12 - 3 * r; a = (i - n / 2) / (n / 2); inst(lump((i + r) % 4, lf, 3, .45, 2.2), T((10.5 - 2.3 * r) * a, F + .9 - .9 * (1 - a * a) - .3 * r, 1.3 - 2.5 * r + 3.6 * a * a * (1 - .3 * r)) @ R('Z', i * 1.3) @ Sc(1.9, 1.3, 1.9), h)
        for i in range(24): a = rnd(i) * 6.28; q = 12.2 * rnd(i + 40) ** .5; tree(q * cos(a), q * sin(a) * .8, 24.6 - .010 * q * q, 1.5 + .9 * rnd(i + 3), i, h, 4 if i % 11 == 3 else None)
        s.w = empty(e); blob(m, T(0, 0, 11) @ Sc(5.6, 5.6, 12), .35, .2, par=s.w); s.fore = empty(s.w, T(0, 0, 21)); blob(m, T(0, 0, 9) @ Sc(5.0, 5.0, 11), .35, .2, par=s.fore); blob(m, T(0, -.5, 23.5) @ Sc(7.2, 3.6, 6.8), .4, .16, par=s.fore); [blob(m, T((i - 1.5) * 3.7, -.5, 33 - .5 * abs(i - 1.5) ** 2) @ R('Y', (i - 1.5) * .10) @ Sc(1.75, 1.9, 5.0), .6, .12, par=s.fore, seg=4) for i in range(4)]; blob(m, T(-8.4, -.5, 23.5) @ R('Y', -.75) @ Sc(1.9, 1.9, 4.4), .6, .12, par=s.fore, seg=4)
        s.reset()
    def reset(s): s.place(s.base); s.eye(-1, 0); s.eye(1, 0); s.talk(0); s.wave(0)
    def place(s, pos, br=0., nod=0., turn=0.): s.e.matrix_basis = T(pos[0], pos[1], pos[2] + br); s.h.matrix_basis = s.hm @ R('Z', turn) @ R('X', nod)
    def eye(s, sd, k, look=(0., 0.), happy=0.):
        L, lo, la, wb, ir, pu, sh = s.eyes[sd]; op = k > .02
        lo.matrix_basis = L @ T(0, .1 * k, 2.55 * k) @ R('X', -.25 * k) @ Sc(3.75, 1.75, 2.7 * (1 - .68 * k)); [setattr(o, 'hide_render', op) for o in la]; [setattr(o, 'hide_render', not op) for o in (wb, ir, pu, sh)]
        X, Z = look[0] * 1.35, look[1] * .9 - .15; y = -1.30 * math.sqrt(max(.05, 1 - (X / 3.5) ** 2 - (Z / 3.1) ** 2)); ir.matrix_basis = L @ T(X, y * .86, Z) @ Sc(1.55, .42, 1.6); pu.matrix_basis = L @ T(X, y * .86 - .30, Z) @ Sc(.88, .25, .92); sh.matrix_basis = L @ T(X + .55, y * .86 - .50, Z + .62) @ Sc(.36, .14, .40)
    def talk(s, k): s.mouth.hide_render = s.tongue.hide_render = k < .03; s.smile.hide_render = k >= .03; s.mouth.matrix_basis = T(0, -12.2 + .25, 5.0 - .6 * k) @ Sc(3.6 - .7 * k, .95, .5 + 1.5 * k); s.tongue.matrix_basis = T(0, -12.2 - .35, 4.2 - 1.3 * k) @ Sc(1.8, .5, .35 + .5 * k)
    def wave(s, k, a=0.): [setattr(o, 'hide_render', k > 0) for o in s.arm]; [setattr(o, 'hide_render', k <= 0) for o in (*s.w.children, *s.fore.children)]; s.w.matrix_basis = T(25, 0, 12 - 30 * (1 - k)) @ R('Y', .30); s.fore.matrix_basis = T(0, 0, 21) @ R('Y', -.25 + a)
def giant(br=0.): return Giant(G)
def town():
    from .dress import bunting
    [bunting((sd * 15, 79, 26), (sd * 1.5, 70, 14), 2.5, 16) for sd in (-1, 1)]
    gx, gy = G.x, G.y; top = -2.9; gr = rock('lawn', ('#4a9a34', '#63b53c', '#7cc746', '#8fd24e'), ('#57a838', '#93d850'), sc=.5); blob(gr, T(gx, gy - 25, top - 2.1) @ Sc(17.5, 12.5, 3.2), .4, .10, p=2.6); tower(gx, gy - 21, top + .6, 1.18); k = 0
    for ring, n in ((7.6, 8), (11.8, 11), (15.4, 13)):
        for i in range(n):
            a = -pi / 2 + (i + .5 * (ring > 8) - n / 2 + .5) * 2 * pi / n; x, y = gx + ring * cos(a), gy - 24 + ring * .74 * sin(a); k += 1
            if rnd(k + 60) > .18: cottage(x, y, top + .9 - .010 * ring * ring, math.atan2(x - gx, -(y - gy + 24)) * .7, 1.25 + .35 * rnd(k), k)
            else: tree(x, y, top + .8 - .01 * ring * ring, 1.0, k, None, 3)
    for sd in (-1, 1):
        for i in range(9): x = gx + sd * (19 + 9.5 * rnd(i + 3 * sd)); y = gy - 4 + 10 * rnd(i * 3 + sd + 9); cottage(x, y, 24.0 - .03 * (x - sd * 23) ** 2, sd * .2, 1.25 + .3 * rnd(i), 50 + i + 9 * (sd > 0))
        [tree(gx + sd * (18 + 11 * rnd(i + 70)), gy - 5 + 11 * rnd(i + 90), 23.8, 1.1, i + 30 * sd, None, [None, 3][i % 2]) for i in range(5)]
def valley():
    for a in ((-46, 118, 17, 52, 1), (47, 122, 18, 60, 2), (-30, 48, 9, 9, 3), (33, 55, 10, 15, 4), (-62, 175, 24, 84, 5), (18, 210, 26, 72, 6), (66, 185, 26, 92, 7), (-20, 225, 24, 92, 8)): cliff(*a, tr=12 if a[2] > 12 else 7)
    fall(-36, 103, 46, 4.5, 110); fall(38, 106, 53, 5, 120); clouds(3, (-70, 70), (30, 85), (-30, -24), 34, 11); clouds(40, (-90, 90), (95, 170), (-20, -10), 30, 15); clouds(90, (-80, 80), (165, 240), (2, 30), 14, 13); clouds(300, (-75, 75), (190, 250), (62, 96), 9, 11); clouds(140, (-22, 22), (24, 46), (-15, -11), 16, 5); clouds(200, (-34, 34), (44, 58), (-19, -14), 12, 6)
    for i, (x, y) in enumerate(((-32, 44), (-27, 47), (-30, 51), (-35, 48), (31, 51), (36, 53), (32, 57), (28, 55))): cottage(x, y, 9 if x < 0 else 15, .5 * (1 if x < 0 else -1), 1.15, 80 + i)
    bridge((-22, 50, 9.3), (-10.5, 59, -.8), 2.4); bridge((24, 56, 15.2), (11.5, 60, -.8), 3.); bridge((-38, 108, 50), (-27, 92, 25.5), 3); bridge((40, 110, 57), (27, 92, 25.5), 4)
def deck():
    w = wood(); w2 = wood('post', '#8a4f22', '#cc8640', 2, 1.6)
    for i in range(13): box(.46, 7.6, .12, w, None, T((i - 6) * .475, -1.9, -.06), .018)
    box(6.1, 7.5, .05, mat('#3a2414', 1.), None, T(0, -1.9, -.17), .01)
    box(6.3, .22, .34, w2, None, T(0, 1.85, -.22), .03); box(.3, .3, 9, w2, None, T(-2.6, 1.6, -4.7), .03); box(.3, .3, 9, w2, None, T(2.6, 1.6, -4.7), .03)
    for x in (-2.95, -1.5, 1.5, 2.95): box(.17, .17, 1.02, w2, None, T(x, 1.72, 0), .03, org='b'); box(.23, .23, .08, w2, None, T(x, 1.72, 1.04), .03)
    for z in (.45, .90): [box(1.5, .09, .11, w2, None, T(sd * 2.22, 1.72, z) @ R('Y', .012 * sd), .03) for sd in (-1, 1)]; box(2.95, .09, .11, w2, None, T(0, 1.72, z), .03)
    for sd in (-1, 1): [box(.17, .17, 1.02, w2, None, T(sd * 2.98, y, 0), .03, org='b') for y in (.3, -1.2)]; [box(.09, 3.2, .11, w2, None, T(sd * 2.98, .2, z), .03) for z in (.45, .90)]
    box(.20, .20, 2.5, w2, None, T(1.62, 1.35, 0), .04, org='b'); tube([(1.62, 1.35, 2.35), (1.45, 1.3, 2.5), (1.2, 1.25, 2.48)], .035, mat('#3a3f52', .4)); box(.26, .26, .34, mat('#ffdf8a', .3, 2.2, name='lant'), None, T(1.2, 1.25, 2.20), .05); box(.34, .34, .07, mat('#3a3f52', .4), None, T(1.2, 1.25, 2.41), .03); box(.30, .30, .05, mat('#3a3f52', .4), None, T(1.2, 1.25, 2.02), .02)
    for sx, sy, n in ((1.35, -.55, 11), (-1.5, 1.15, 8)):
        box(1.0 if sx > 0 else .9, .42, .30, w2, None, T(sx, sy, 0), .03, org='b'); box(.9, .34, .06, mat('#4a2f1c', 1.), None, T(sx, sy, .29), .02)
        for i in range(n): flower(sx + (rnd(i + sx) - .5) * .85, sy + (rnd(i + 20 + sx) - .5) * .28, .28, ('#ff5f8f', '#ffffff', '#ffb52e', '#a95bff', '#ff4a3d')[i % 5], .8 + .45 * rnd(i + 3), i)
def under(f):
    """build f and hang everything it made on one empty"""
    b = set(bpy.context.scene.objects); f(); n = [o for o in bpy.context.scene.objects if o not in b]; e = empty(); [setattr(o, 'parent', e) for o in n if o.parent is None]; return e
def street(x0):
    """a small square in the giant's hands: lawn, path, houses, tree, lamps, flags"""
    from .dress import bunting; gr = rock('lawn', ('#4a9a34', '#63b53c', '#7cc746', '#8fd24e'), ('#57a838', '#93d850'), sc=.5); blob(gr, T(x0, 6, -3.0) @ Sc(26, 20, 3.0), .25, .05, p=5.); st = rock('slab', ('#c9b593', '#d9c7a6', '#e2d2b4', '#ecdfc6'), ('#d6c4a2', '#eadcc0'), sc=.8)
    for i in range(46): a = rnd(i) * 6.28; q = 3.6 * rnd(i + 60) ** .5; k = .30 + .16 * rnd(i + 5); lathe([(k, -.08), (k, .0), (k * .9, .022), (k * .55, .034), (.004, .04)], st, None, T(x0 + q * cos(a) * 1.1, .6 + q * sin(a) * .9, .0) @ R('Z', a) @ Sc(1, .8 + .3 * rnd(i + 8), 1), 9)
    for i, (x, y, r, s_) in enumerate(((-4.9, 6.2, .45, 1.0), (-7.6, 3.2, .8, 1.0), (4.9, 6.4, -.45, 1.0), (7.8, 3.4, -.8, 1.0), (-2.9, 12.5, .2, .95), (3.3, 13.0, -.2, .95), (-7.4, 11.0, .3, 1.1), (7.8, 11.2, -.3, 1.1))): cottage(x0 + x, y, 0, r, s_, 11 + i)
    for i, (x, y, k) in enumerate(((-2.7, 8.2, None), (2.9, 8.6, 3), (-5.4, 2.6, 3), (5.6, 2.8, None), (-6.4, 7.6, None))): tree(x0 + x, y, 0, .62, i, None, k)
    for i in range(34): a = rnd(i + 7) * 6.28; q = 4.3 + 1.6 * rnd(i + 90); flower(x0 + q * cos(a) * 1.1, .8 + q * sin(a) * .85, 0, ('#ff5f8f', '#ffffff', '#ffb52e', '#a95bff', '#ff4a3d')[i % 5], 1.1, i)
    bunting((x0 - 4.8, 4., 4.2), (x0 + 4.9, 4.2, 4.3), .7, 16); bunting((x0 - 8, 2.2, 4.1), (x0 - 4.6, 4., 4.2), .4, 8); bunting((x0 + 8, 2.4, 4.1), (x0 + 4.9, 4.2, 4.3), .4, 8)
def palm(x0):
    m = rock('giant'); gr = rock('lawn'); blob(MATS['giant'], T(x0, 4, -3.2) @ Sc(15, 11, 3.3), .35, .12, p=3.); [blob(MATS['giant'], T(x0 + (-15.5, -10., 10., 15.5)[i], 12.5, -.6) @ R('X', .45) @ Sc(2.5, 2.8, 5.2), .6, .12, seg=4) for i in range(4)]
def build():
    """-> giant, town root (breathes with him)"""
    valley(); g = Giant(G); t = under(town); deck(); return g, t
