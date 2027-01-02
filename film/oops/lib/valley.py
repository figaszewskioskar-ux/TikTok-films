"""Episode 3 opening world: the whole sleeping giant seen from above, four small towns on him, huge chains, a sea of clouds"""
from .kit import *
from . import giant as gi, kit, cache
from mathutils import noise
def inst(m, M, par=None): return put(bpy.data.objects.new('i', m), par, M)
def rocks():
    """replace the painted rock of giant.py by CC0 photo texture + moss"""
    gr = ('#3fa01f', '#86d82a'); pbr('giant', 'rock', '#f0cf98', .075, .62, .9, (.8, 1.), 0, True, (*gr, 1.08)); pbr('giant2', 'rock', '#f4dcae', .075, .7, .8, (.8, 1.), 0, True, (*gr, 1.3)); pbr('cliff', 'rock', '#f6d6a0', .05, .55, 1., (.8, 1.), 0, True, (*gr, .76)); pbr('lawn', 'grass', '#6fd028', .25, .5, .8, (.9, 1.), 0, True)
def cloudm():
    """cumulus: white sunlit tops, blue-grey belly, rim that melts into the air"""
    if 'cloud2' in MATS: return MATS['cloud2']
    m = bpy.data.materials.new('cloud2'); m.use_nodes = True; t = m.node_tree; L = t.links.new; b = t.nodes['Principled BSDF']; N = lambda x: t.nodes.new('ShaderNode' + x); b.inputs['Roughness'].default_value = 1.; b.inputs['Specular IOR Level'].default_value = 0
    c, sp, g, n, ad, cr, lw, al, tr, mx, bu = N('TexCoord'), N('SeparateXYZ'), N('NewGeometry'), N('TexNoise'), N('Math'), N('ValToRGB'), N('LayerWeight'), N('Math'), N('BsdfTransparent'), N('MixShader'), N('Bump'); mr = N('MapRange')
    L(c.outputs['Object'], sp.inputs[0]); n.inputs['Scale'].default_value = 7.; n.inputs['Detail'].default_value = 3; L(c.outputs['Object'], n.inputs[0]); ad.operation = 'MULTIPLY_ADD'; L(n.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .22; L(sp.outputs[2], ad.inputs[2])
    e = cr.color_ramp.elements; e[0].position = .12; e[0].color = hexk('#6c86c8'); e[1].position = .98; e[1].color = hexk('#c2cce4'); q = e.new(.52); q.color = hexk('#9cb1de'); L(ad.outputs[0], cr.inputs[0]); L(cr.outputs[0], b.inputs['Base Color']); L(cr.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .10
    bu.inputs['Strength'].default_value = .6; bu.inputs['Distance'].default_value = .5; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], b.inputs['Normal'])
    lw.inputs[0].default_value = .5; al.operation = 'MULTIPLY_ADD'; L(n.outputs[0], al.inputs[0]); al.inputs[1].default_value = .7; L(lw.outputs['Facing'], al.inputs[2]); mr.inputs[1].default_value = .98; mr.inputs[2].default_value = 1.26; L(al.outputs[0], mr.inputs[0]); L(mr.outputs[0], mx.inputs[0]); L(b.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], t.nodes['Material Output'].inputs[0]); MATS['cloud2'] = m; return m
CL = []
def cloud(i):
    """big rounded cumulus ~2 units wide: a few large domes carrying smaller ones"""
    if CL: return CL[i % len(CL)]
    for k in range(6):
        m2 = cache.get(f'cloud{k}', 'cl', [cloudm()])
        if m2: m2['id'] = f'cloud{k}'; CL.append(m2); continue
        g = np.random.default_rng(k + 40); B = []; n0 = 6 + k % 3
        for j in range(n0): a = j * 6.28 / n0 + g.random(); q = (.25 + .55 * g.random()) * (j > 0); B.append((Vector((q * 1.1 * cos(a), q * .75 * sin(a), .16 + .34 * (1 - q) * (.5 + .5 * g.random()))), .27 + .20 * (1 - q)))
        for c, r in list(B):
            for j in range(8):
                d = Vector((g.normal(), g.normal(), abs(g.normal()) * 1.1 + .05)).normalized(); r1 = r * (.40 + .24 * g.random()); c1 = c + d * r * .80; B.append((c1, r1))
                for i_ in range(3): e_ = (d + Vector((g.normal(), g.normal(), g.normal())) * .6).normalized(); B.append((c1 + e_ * r1 * .84, r1 * (.34 + .2 * g.random())))
        b = bmesh.new(); [bmesh.ops.create_icosphere(b, subdivisions=3 if r > .2 else 2, radius=r, matrix=T(*c)) for c, r in B]; m = bpy.data.meshes.new('cl'); b.to_mesh(m); b.free(); o = put(bpy.data.objects.new('cl', m)); d = o.modifiers.new('r', 'REMESH'); d.mode = 'VOXEL'; d.voxel_size = .024; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = 5; e = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(e)); bpy.data.objects.remove(o); m2.polygons.foreach_set('use_smooth', np.ones(len(m2.polygons), bool)); m2.materials.clear(); m2.materials.append(cloudm()); m2.update(); m2['id'] = f'cloud{k}'; cache.put(f'cloud{k}', m2); CL.append(m2)
    return CL[i % len(CL)]
LINK = []
def chain(P, k=1.2, walk=False, w=2.2):
    """huge links along a hanging curve; walk = plank path with rope rails on top"""
    LINK or LINK.append(kit.link()); P = [Vector(p) for p in P]; D = [0]
    for a, b in zip(P, P[1:]): D.append(D[-1] + (b - a).length)
    def at(s):
        s = max(0, min(D[-1], s)); i = next((i for i in range(len(P) - 1) if s <= D[i + 1]), len(P) - 2); return P[i].lerp(P[i + 1], (s - D[i]) / (D[i + 1] - D[i]))
    p = 3.14 * k; n = int(D[-1] / p)
    for i in range(n + 1): a, b = at(i * p - .6), at(i * p + .6); q = (b - a).to_track_quat('X', 'Z').to_matrix().to_4x4(); inst(LINK[0], T(*at(i * p)) @ q @ R('X', (pi / 2) * (i % 2) + .06 * (rnd(i) - .5)) @ Sc(k, k, k))
    if walk:
        K = Kit(12); wd = wood_('#dc9a50'); ps = wood_('#8a4f22'); rp = mat('#e6cf9c', .95); up = 1.62 * k; N = int(D[-1] / .46); F = lambda s: (at(s), (at(s + .3) - at(s - .3)).to_track_quat('X', 'Z').to_matrix().to_4x4())
        for i in range(N): c, q = F(i * .46); K.box(.41, w + .14 * rnd(i), .09, wd, T(*c) @ q @ T(0, 0, up) @ R('Z', .05 * (rnd(i + 3) - .5)), .014)
        for sd in (-1, 1):
            K.tube([(lambda c, q: c + q @ Vector((0, sd * w * .42, up - .12)))(*F(s)) for s in np.arange(0, D[-1], .8)], .07, ps, None, 6); [K.tube([(lambda c, q: c + q @ Vector((0, sd * w / 2, up + h - .10 * abs(sin(pi * s / 2.3)))))(*F(s)) for s in np.arange(0, D[-1], .38)], .035, rp, None, 6) for h in (.55, 1.0)]
            for s in np.arange(0, D[-1], 2.3): c, q = F(s); K.box(.11, .11, 1.12, ps, T(*c) @ q @ T(0, sd * w / 2, up), .02, 'b')
        K.obj()
    return at
def curve(a, b, sag=4., n=24): a, b = Vector(a), Vector(b); return [a.lerp(b, i / n) - Vector((0, 0, sag * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]
SET = {}
def parts():
    if SET: return SET
    SET.update(barrel=kit.barrel(), barrel2=kit.barrel('#2f8f4a'), crate=kit.crate(), laundry=kit.laundry(), sign=kit.signpost(), sign2=kit.signpost('book'), sign3=kit.signpost('bed')); H_ = ['#7a4426', '#2b211d', '#f0c04a', '#c8502a', '#fff6e6']; S_ = ['#f2c39b', '#8a5a3c', '#ffd9b8', '#5e3c2a']; C_ = ['#e8452f', '#3b7fe0', '#ffc22e', '#8a46c9', '#54c46a', '#ff8a3a', '#ff6fa8', '#1fa392']; SET['who'] = [kit.person(C_[i % 8], ['#3a4a78', '#7a4a28', '#4a4456'][i % 3], S_[i % 4], H_[i % 5]) for i in range(10)]; return SET
def hedge(par, x, y, s, k=0, col=None): gi.tree(x, y, 0, s, k, par, col)
def town(M, r, roofs, landmark, n=(10, 5), seed=0, people=5, sc=1., col=3, tower=None, bare=False):
    P = parts(); e = empty(None, M); K = Kit(seed); bd, b2, ps = wood_('#eab268'), wood_('#a8662f'), wood_('#9a5f2c'); R0 = r * .47; rr = r + .7; N = max(14, int(2 * pi * r / 2.1))
    for i in range(int(2 * rr / .52)): x = -rr + (i + .5) * .52; h = (rr ** 2 - x * x) ** .5 if abs(x) < rr else 0; (h > .4) and K.box(.49, 2 * h, .14, bd, T(x, 0, -.07), .018)
    for z, q, h, w in ((-.34, rr + .05, .42, .26), (-.95, rr * .93, .36, .4), (-1.5, rr * .80, .34, .4)):
        for i in range(N): a = i * 2 * pi / N; K.box(2 * q * math.tan(pi / N) + .08, w, h, b2, R('Z', a) @ T(0, -q, z), .035)
    for i in range(N): a = (i + .5) * 2 * pi / N; K.beam(R('Z', a) @ Vector((0, -rr * .98, -.4)), R('Z', a) @ Vector((0, -rr * .62, -2.1)), .26, .26, b2)
    K.lathe([(rr * .62, -2.1), (rr * .97, -.3)], wood_('#7a4a24'), None, N, False)
    for i in range(N):
        if bare and sin((i + .5) * 2 * pi / N) < -.35: continue      # open towards the camera
        a, b = [j * 2 * pi / N for j in (i, i + 1)]; A, B = [Vector((rr * .98 * cos(x), rr * .98 * sin(x), 0)) for x in (a, b)]; K.box(.18, .18, 1.1, ps, T(*A), .025, 'b'); K.ball(.13, ps, T(*A) @ T(0, 0, 1.16), 8); [K.beam(A + Vector((0, 0, z)), B + Vector((0, 0, z)), .09, .11, ps) for z in (.48, .92)]
    K.obj(e); V = [kit.house(seed * 9 + i, roofs[i % len(roofs)], ('#fff6e6', '#ffe9c4', '#f4f1ff', '#ffe0d0')[i % 4], ('two', 'cot', 'tow', 'cot', 'two')[i % 5], ('#2f8f4a', '#d8402f', '#e8a02e', '#3b7fe0', '#8a46c9')[i % 5]) for i in range(5)]; c = 0
    for ring, m in zip((.83, .56, .30), n):
        for i in range(m): a = lerp(-.42, pi + .42, (i + .5) / m) if ring > .6 else lerp(-.05, pi + .05, (i + .5) / m) if ring > .5 else lerp(.5, pi - .5, (i + .5) / m); q = r * ring; yaw = -cos(a) * .75 + (rnd(seed + i * 7) - .5) * .5; inst(V[(c * 3 + i) % 5], T(q * cos(a), q * sin(a) * (.98 if ring > .6 else .8), 0) @ R('Z', yaw + (pi / 2 if (i + seed) % 4 == 1 else 0)) @ Sc(*[sc * (.86 + .22 * rnd(seed * 3 + c))] * 3), e); c += 1
    if landmark: inst(landmark, T(0, r * .02 - .6, 0) @ Sc(1.15 * sc, 1.15 * sc, 1.15 * sc), e); c += 1
    if tower: inst(tower, T(r * .05, r * .42, 0) @ Sc(1.25 * sc, 1.25 * sc, 1.25 * sc), e); c += 1
    for i, (nm, a, q) in enumerate((('barrel', -2.6, .62), ('barrel2', -2.5, .69), ('crate', -2.35, .60), ('crate', -.7, .66), ('barrel', -.55, .60), ('sign', -1.0, .80), ('sign2', -2.2, .84), ('laundry', -1.57, .90), ('barrel2', -.35, .74), ('crate', -2.9, .76))[:0 if bare else None]): inst(P[nm], T(r * q * cos(a), r * q * sin(a), .05) @ R('Z', i * .7 * (nm != 'laundry')), e)
    for i in range(7): a = lerp(-.9, pi + .9, i / 6) + .17; hedge(e, r * .97 * cos(a), r * .97 * sin(a), .55 + .25 * rnd(i + seed), i + seed, col if i % 2 else None)
    for i in range(people): a = rnd(seed * 5 + i) * 6.28; q = R0 * .85 * rnd(seed + i * 3 + 1) ** .5; inst(P['who'][(seed * 3 + i) % 10], T(q * cos(a), -r * .36 + q * sin(a), .09) @ R('Z', rnd(i + seed) * 2 - 1) @ Sc(1.5, 1.5, 1.5), e)
    k2 = Kit(seed + 5); gm = mat('#4fae3a', .9)
    for i in range(0 if bare else 22): a = -pi / 2 + (rnd(i * 3 + seed) - .5) * 3.6; q = r * (.90 + .07 * rnd(i + 9)); M_ = T(q * cos(a), q * sin(a), .05); k2.ball(.13, gm, M_, 6); k2.ball(.09, mat(FL[i % 5], .9), M_ @ T(0, 0, .14), 6)
    bare or k2.obj(e); return e, c
BASE = Vector((0, 90, -12))
def limb(m, a, b, r0, r1, k=.35):
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return gi.blob(m, T(*((a + b) / 2)) @ q @ Sc(r0, r1, d.length / 2 * 1.12), k, .22)
def body():
    """sitting, legs in the clouds, both palms open; head from giant.Giant"""
    g = gi.Giant(BASE); [bpy.data.objects.remove(o, do_unlink=True) for o in list(g.e.children) if o not in (g.h, g.w)]; [bpy.data.objects.remove(o, do_unlink=True) for o in (*g.fore.children, *g.w.children, g.w)]; m = gi.rock('giant'); B = gi.blob
    B(m, T(0, 97, -16) @ Sc(25, 14, 29), .3, .25); B(m, T(0, 84, -19) @ Sc(20, 12, 17), .3, .22, p=2.8)
    for sd in (-1, 1):
        B(m, T(sd * 26, 93, 5) @ R('Y', sd * .22) @ Sc(11, 10.5, 9.5), .35, .2); limb(m, (sd * 33, 92, 3), (sd * 42, 77, -3), 7.4, 7.8); B(m, T(sd * 42, 76, -2) @ Sc(8.6, 8.6, 8.2), .35, .2); b4 = set(bpy.context.scene.objects); limb(m, (sd * 41, 76, -1), (sd * 24, 57, 7.5), 6.6, 6.4); hand(m, sd); ARM[sd] = [o for o in bpy.context.scene.objects if o not in b4]
    return g
ARM = {}; LOOSE = []
HAND = Vector((16.3, 47, 13.)); HR = 11.4
def hand(m, sd):
    """open palm; four fingers and a thumb curl up around the town"""
    C = Vector((sd * HAND.x, HAND.y, HAND.z)); skin = gi.rock('giant2'); gi.blob(m, T(C.x, C.y + 1, C.z - 5.2) @ Sc(12.9, 12.5, 4.6), .35, .18, p=3.); nail = pbr('nail', 'plaster', '#f7ddb4', .2, .3, .4, (.5, .8), 0)
    for a, l, w in ((-118, 1.0, 2.75), (-93, 1.12, 2.85), (-68, 1.06, 2.75), (-42, .92, 2.5), (-166, .86, 3.0)):
        q = math.radians(a if sd < 0 else -180 - a); d = Vector((cos(q), sin(q), 0)); up = Vector((0, 0, 1)); p0, p1, p2 = C + d * 9.9 - up * 4.2, C + d * (9.9 + 5.4 * l) - up * 3.4, C + d * (9.9 + 7.9 * l) + up * 2.4 * l
        for x, y, r0 in ((p0, p1, w), (p1, p2, w * .93)): v = y - x; z = v.normalized(); yy = z.cross(d.cross(up)).normalized(); R_ = Matrix((d.cross(up).normalized(), yy, z)).transposed().to_4x4(); gi.blob(skin, T(*((x + y) / 2)) @ R_ @ Sc(r0, r0 * .92, v.length / 2 + r0 * .62), .5, .10, seg=4, p=2.7)
        gi.blob(nail, T(*(p2 + d * (w * .78) + up * .2)) @ R_ @ Sc(w * .58, w * .30, w * .62), .5, .01, seg=4, p=3.)
def far_houses():
    V = [kit.house(90 + i, c, '#fff6e6', k) for i, (c, k) in enumerate((('#e8452f', 'cot'), ('#2b9fd8', 'two'), ('#ffb52e', 'cot')))]; return V
def sea():
    """a thick floor of cumulus up to the horizon; the giant rises out of it"""
    mesh([(-900, -60, -22), (900, -60, -22), (900, 1400, -22), (-900, 1400, -22)], [(0, 1, 2, 3)], mat('#9db4e2', 1., .1, name='floor')); c = 0
    for y0, y1, st, s0, s1, z in ((-2, 70, 10, 8, 15, -17.5), (70, 130, 16, 13, 22, -19), (130, 300, 32, 24, 42, -20), (300, 640, 60, 46, 78, -46), (640, 1300, 120, 80, 120, -62)):
        y = y0
        while y < y1:
            hw = 26 + .62 * (y + 9) + st; x = -hw + st * rnd(c)
            while x < hw:
                c += 1; s = lerp(s0, s1, rnd(c * 3)); px, py = x + st * .4 * (rnd(c + 7) - .5), y + st * .4 * (rnd(c + 9) - .5); inst(cloud(c), T(px, py, z + s * .22 * (rnd(c * 5) - .5) - (6 if py < 34 else 13 if abs(px) < 62 and 82 < py < 165 else 2 if py < 80 else 0)) @ R('Z', c * 1.9) @ Sc(s, s, s * lerp(.75, 1.15, rnd(c + 31)))); x += st
            y += st * .8
    for x, y, z, s in ((-150, 430, 150, 74), (-60, 620, 205, 60), (165, 470, 172, 88), (70, 700, 150, 52), (262, 640, 120, 80), (-265, 640, 112, 70)): i = int(abs(x)); inst(cloud(i), T(x, y, z) @ R('Z', i) @ Sc(s, s * .8, s * .72)); inst(cloud(i + 2), T(x + s * .8, y + 20, z - s * .08) @ Sc(s * .55, s * .5, s * .42))
CAM = dict(pos=Vector((0, -8.5, 48)), pitch=18., f=1120.)
def at(px, py, t):
    """world point that shows up at pixel (px, py) of a 1080x1920 frame, t metres deep"""
    a = math.radians(CAM['pitch']); u, v = (px - 540) / CAM['f'], (960 - py) / CAM['f']; return CAM['pos'] + Vector((u, cos(a) + v * sin(a), -sin(a) + v * cos(a))) * t
def proto(f):
    """build something once, off stage; show it many times"""
    c = bpy.data.collections.new('proto'); old = CUR['col']; CUR['col'] = c; f(); CUR['col'] = old; return c
def show(c, M): o = put(bpy.data.objects.new('p', None), None, M); o.instance_type = 'COLLECTION'; o.instance_collection = c; return o
TQ, RD, PK, VI, OR, YE, GR, BL = '#12c2bc', '#f0362a', '#ff3f8e', '#9a48ee', '#ff8418', '#ffbe1e', '#35b84a', '#2f7cf4'
# px, py, depth, radius, colour set
NET = dict(n1=(5, 1235, 60, 10, 0), n2=(1020, 1420, 50, 8.5, 1), m1=(70, 905, 112, 10.5, 2), m2=(1015, 1020, 90, 9.5, 3), m3=(985, 745, 150, 12.5, 4), m4=(95, 665, 165, 12.5, 5), f1=(318, 585, 215, 15, 1), f2=(790, 600, 225, 16, 0), f3=(1000, 520, 300, 19, 2), f4=(130, 500, 320, 19, 3),
    g1=(440, 488, 390, 21, 4), g2=(655, 492, 400, 22, 5), g3=(868, 462, 450, 23, 1), g4=(285, 448, 500, 25, 0), g5=(548, 425, 560, 27, 3), g6=(745, 412, 600, 27, 4), g7=(40, 425, 520, 25, 2), g8=(960, 405, 660, 30, 5), g9=(400, 395, 700, 30, 1))
LINKS = (('n1', 'm1', 1.5, 1), ('m1', 'm4', 1.9, 0), ('m4', 'f1', 2.2, 0), ('n2', 'm2', 1.35, 1), ('m2', 'm3', 1.6, 1), ('m3', 'f2', 2.2, 0), ('f2', 'f3', 2.6, 0), ('f1', 'f4', 2.6, 0), ('f1', 'g1', 3.0, 0), ('g1', 'g2', 3.4, 0), ('f2', 'g2', 3.2, 0), ('f3', 'g3', 3.4, 0), ('f4', 'g7', 3.6, 0), ('g1', 'g4', 3.6, 0), ('g2', 'g5', 4, 0), ('g3', 'g6', 4, 0), ('g3', 'g8', 4.4, 0), ('g4', 'g9', 4.6, 0))
SPIRES = ((15, 270, 262, 30, 1), (1085, 215, 285, 30, 2), (262, 330, 520, 26, 5), (860, 300, 560, 32, 6), (590, 350, 800, 36, 9), (-60, 420, 480, 40, 10), (1150, 430, 560, 40, 11))
def rim(a, b, r): d = (b - a); d.z = 0; d.normalize(); return a + d * (r + .3) - Vector((0, 0, .7))
def ladder(a, b, w=.9):
    K = Kit(33); ps = wood_('#c98a45'); d = (b - a).normalized(); x = d.cross(Vector((0, 0, 1))).normalized() * w / 2; [K.beam(a + x * s, b + x * s, .16, .16, ps) for s in (-1, 1)]; n = int((b - a).length / .55); [K.beam(a + d * .55 * i - x, a + d * .55 * i + x, .12, .09, ps) for i in range(1, n)]; K.obj()
def pier():
    """the big wooden deck Milo stands on: runs out of frame left, right and below; only its far edge shows, a gentle curve with a railing along it.
    local frame: he stands at the origin and looks along -y"""
    e = empty(); rr = 2.5; cx, cy = .36, .80 - rr; C = T(cx, cy, 0); K = Kit(61); bd, b2, ps = wood_('#eab268'), wood_('#a8662f'), wood_('#9a5f2c'); P = parts(); pt = lambda q, a, z=0.: Vector((q * cos(a), q * sin(a), z)); far = lambda x: max(0, rr ** 2 - x * x) ** .5
    K.lathe([(.001, -.06), (rr - .02, -.06)], wood_('#5f3a1c'), C, 72, False); w = .40; n = int(rr / w)
    for i in range(-n, n + 1):       # straight planks running away from us, far ends cut to the curve
        x0, x1 = (i - .5) * w + .011, (i + .5) * w - .011; x0, x1 = max(x0, -rr + .05), min(x1, rr - .05); z = .007 * (rnd(i * 5 + 90) - .5); xs = [x0, x0 + .012] + [lerp(x0 + .012, x1 - .012, u / 6) for u in range(1, 6)] + [x1 - .012, x1]; m = len(xs); V = []
        for k, x in enumerate(xs): e_ = -.012 * (k in (0, m - 1)); V += [(x, -rr * .55, z + e_), (x, far(x) - .03, z + e_)]
        V += [(x0, -rr * .55, -.055), (x0, far(x0) - .03, -.055), (x1, -rr * .55, -.055), (x1, far(x1) - .03, -.055)]; q = 2 * m
        K.add(V, [(2 * k, 2 * k + 2, 2 * k + 3, 2 * k + 1) for k in range(m - 1)] + [(q, 0, 1, q + 1), (q + 3, 2 * m - 1, 2 * m - 2, q + 2)], bd, C)
    K.lathe([(rr - .035, -.02), (rr + .01, .014), (rr + .07, -.01), (rr + .085, -.06), (rr + .085, -.20), (rr + .05, -.24), (rr - .05, -.25)], b2, C, 144); K.lathe([(rr - .06, -.24), (rr - .02, -.25), (rr - .02, -.42), (rr - .4, -.5)], wood_('#8a5228'), C, 144)
    da = .62 / rr; A = [pi / 2 + da * (i - .5) for i in range(-4, 6)]
    for a in A: M_ = C @ T(*pt(rr - .09, a)) @ R('Z', a); K.box(.115, .115, .60, ps, M_, .02, 'b'); K.ball(.08, ps, M_ @ T(0, 0, .645), 14)
    for z, q in ((.28, .030), (.51, .040)): K.tube([C @ pt(rr - .09, lerp(A[0], A[-1], i / 90), z) for i in range(91)], q, ps, None, 10)
    K.obj(e); K = Kit(62)
    for i in range(7): a = math.radians(81.5 - i * 2.5); M_ = C @ T(*pt(rr - .28, a)) @ R('Z', a); K.box(.17, .135, .13, b2, M_, .015, 'b'); K.ball(.066, mat('#4fae3a', .9), M_ @ T(0, 0, .17), 8); K.ball(.058, mat(FL[i % 5], .9), M_ @ T(-.02, 0, .26 + .02 * (i % 3)), 8)
    K.obj(e); inst(P['barrel'], T(-1.0, .13, 0) @ Sc(.50, .50, .50), e); inst(P['crate'], T(1.72, -.02, 0) @ R('Z', -.45) @ Sc(.42, .42, .42), e); return e
def build():
    rocks(); CO = CUR['col'] or bpy.context.scene.collection; old = set(CO.objects); n = 0
    sets = ((TQ, RD, BL, YE, TQ), (PK, OR, VI, RD, YE), (VI, TQ, PK, OR, BL), (RD, YE, TQ, PK, VI), (BL, PK, OR, GR, VI), (OR, VI, RD, TQ, YE)); tw = (RD, TQ, YE, VI, OR, PK); wl = ('#ffe9c4', '#fff6e6', '#f4f1ff', '#ffe0d0', '#fff3df', '#ffe9c4'); sch = kit.house(3, '#2b9fd8', '#fff3df', 'sch', '#d8402f'); bak = kit.house(4, '#ff9a1f', '#ffe9c4', 'bak', '#8a5228'); mil = kit.house(21, '#35b04a', '#fff6e6', 'two', '#d8402f'); lm = (sch, bak, mil, None, mil, bak); W_ = [kit.house(31 + i, tw[i], wl[i], 'big', YE if i % 2 else BL) for i in range(6)]; cnt = []
    from .places import folk; crowd = lambda o, n_, sd_: folk(o, 10, n_, sd_)
    PR = [proto(lambda i=i: cnt.append(town(T(0, 0, 0), 10, sets[i], lm[i], (13, 6, 2), i + 1, 0, .80, (3, None, 4)[i % 3], W_[i])[1])) for i in range(6)]
    # the sleeping giant, middle distance
    g = body(); g.h.matrix_basis = T(0, 0, 6) @ g.h.matrix_basis; gi.blob(gi.rock('giant'), T(0, 92, 8) @ Sc(13, 10, 11), .35, .2); hp = HAND + Vector((0, 0, 1.9)); s = HR / 10; [ARM[sd].append(show(PR[i], T(sd * hp.x, hp.y, hp.z) @ Sc(s, s, s))) or crowd(ARM[sd][-1], 9, 40 + i) for i, sd in ((0, -1), (1, 1))]; n += cnt[0] + cnt[1]
    G = empty(); G.name = 'GIANT'; [setattr(o, 'parent', G) for o in list(CO.objects) if o not in old and o.parent is None and o is not G]; GM = T(*(at(553, 765, 138) - Vector((0, 88, 24)))); G.matrix_basis = GM
    Q = {k: (at(*v[:3]), v[3]) for k, v in NET.items()}
    for i, (k, v) in enumerate(NET.items()): q = v[3] / 10; o = show(PR[v[4]], T(*Q[k][0]) @ R('Z', .5 * (rnd(i * 7) - .5)) @ Sc(q, q, q)); k in ('n1', 'n2', 'm1', 'm2', 'm3', 'm4') and crowd(o, 12 if k[0] == 'n' else 9, i); n += cnt[v[4]]
    for a, b, k, w in LINKS: (A, ra), (B, rb) = Q[a], Q[b]; p, q = rim(A, B, ra), rim(B, A, rb); chain(curve(p, q, (q - p).length * .10), k, bool(w), 2.4)
    H = lambda x, y, z: GM @ Vector((x, y, z))
    LOOSE[:] = []
    # the giant is part of the net: wrists and shoulders hold chains, a plank path between his hands
    for p, q, k, sag, w in ((rim(Q['m1'][0], H(-16, 47, 14), 10.5), H(-29, 50, 13.6), 1.6, 3, 1), (rim(Q['m2'][0], H(16, 47, 14), 10), H(29, 47, 13.6), 1.5, 4, 0), (H(-7.6, 48, 13), H(7.6, 48, 13), 1.1, .6, 1), (rim(Q['m3'][0], H(30, 90, 15), 11), H(31, 90, 14), 2.0, 5, 0), (rim(Q['m4'][0], H(-30, 90, 15), 11), H(-31, 90, 14), 2.0, 5, 0)): b4 = set(bpy.context.scene.objects); chain(curve(p, q, sag), k, bool(w), 2.6); LOOSE.append([o for o in bpy.context.scene.objects if o not in b4])
    # giant chains across the sky, bolted to the spires, and the ones the towns hang on
    for p, q, k, sag in ((at(-60, 300, 70), at(1140, 215, 88), 1.0, 7), (at(-60, 400, 150), at(1060, 330, 260), 1.9, 16), (at(1140, 560, 70), Q['m2'][0] + Vector((7, 3, -.5)), 1.6, 3), (at(-80, 760, 58), Q['n1'][0] + Vector((4, 8, -.5)), 1.5, 2), (at(1160, 1130, 46), Q['n2'][0] + Vector((2, 7, -.5)), 1.35, 1.5), (at(30, 380, 250), Q['f1'][0] + Vector((-6, -5, -1)), 2.8, 6), (at(1040, 330, 270), Q['f2'][0] + Vector((7, -6, -1)), 2.8, 8), (at(-60, 1560, 40), at(310, 2000, 30), 1.2, 1)): chain(curve(p, q, sag), k)
    ladder(Q['n2'][0] + Vector((-5.5, -6.8, -.6)), at(790, 2000, 34)); ladder(Q['n1'][0] + Vector((6, 7.5, -.5)), Q['m1'][0] + Vector((-3, -11, -.8))) if 0 else None
    sea()
    for px, py, t, r, k in SPIRES: p = at(px, py, t); gi.cliff(p.x, p.y, r, p.z, k, z0=-60, tr=16)
    for px, t, r, dx, w in ((15, 262, 30, .55, 8), (1085, 285, 30, -.5, 7), (860, 560, 32, .2, 10)): p = at(px, 400, t); z = at(px, {15: 270, 1085: 215, 860: 300}[px], t).z; gi.fall(p.x + dx * r, p.y - r * 1.02, z - 3, w, z + 30)
    build.G = G; build.GM = GM; return g, pier(), n

def living():
    """valley + handles for animation -> (giant, deck, V).  V.breathe(b), V.wave(k, a), V.cam(...)"""
    g, p, _ = build(); g.hm = T(0, 0, 6) @ g.hm; g.wave = lambda *a: None; G, GM = build.G, build.GM; c = CUR['col'] or bpy.context.scene.collection
    class V: pass
    v = V(); v.deck = p; v.DM = T(*at(415, 1835, 3.35)) @ R('X', math.radians(-27)); el = Vector((41, 76, -1)); v.arm = empty(G, T(*el)); wr = Vector((20, 52, 9)); v.hand = empty(v.arm, T(*(wr - el)))
    for o in ARM[1][:1]: o.parent = v.arm; o.matrix_basis = T(*-el) @ o.matrix_basis
    for o in ARM[1][1:]: o.parent = v.hand; o.matrix_basis = T(*-wr) @ o.matrix_basis
    def breathe(b): G.matrix_basis = T(0, 0, b) @ GM; p.matrix_basis = T(0, 0, b * .035) @ v.DM
    def wave(k, a=0.):
        q = .62 * k; v.arm.matrix_basis = T(el.x - 1. * k, el.y - 4. * k, el.z + 15. * k) @ R('Y', q + a * .35) ; v.hand.matrix_basis = T(*(wr - el)) @ R('Y', -q * .9 + a) @ Sc(1 + .30 * k, 1 + .30 * k, 1 + .30 * k); [hid(o, k > .02) for i in (1, 2) for o in LOOSE[i]]
    v.breathe, v.wave = breathe, wave; breathe(0); return g, p, v
