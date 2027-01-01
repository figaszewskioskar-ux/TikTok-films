"""Episode 3 opening world: the whole sleeping giant seen from above, four small towns on him, huge chains, a sea of clouds"""
from .kit import *
from . import giant as gi, kit
from mathutils import noise
def inst(m, M, par=None): return put(bpy.data.objects.new('i', m), par, M)
def rocks():
    """replace the painted rock of giant.py by CC0 photo texture + moss"""
    gr = ('#3fa01f', '#86d82a'); pbr('giant', 'rock', '#f0cf98', .075, .62, .9, (.8, 1.), 0, True, (*gr, 1.08)); pbr('giant2', 'rock', '#f4dcae', .075, .7, .8, (.8, 1.), 0, True, (*gr, 1.3)); pbr('cliff', 'rock', '#f6d6a0', .05, .55, 1., (.8, 1.), 0, True, (*gr, .76)); pbr('lawn', 'grass', '#6fd028', .25, .5, .8, (.9, 1.), 0, True)
def cloudm():
    if 'cloud2' in MATS: return MATS['cloud2']
    m = bpy.data.materials.new('cloud2'); m.use_nodes = True; t = m.node_tree; L = t.links.new; b = t.nodes['Principled BSDF']; N = lambda x: t.nodes.new('ShaderNode' + x); b.inputs['Base Color'].default_value = hexk('#c3cde4'); b.inputs['Roughness'].default_value = 1.; b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Color'].default_value = hexk('#b1b6c9'); b.inputs['Emission Strength'].default_value = .22
    f, n, g, a, r, tr, mx = N('LayerWeight'), N('TexNoise'), N('NewGeometry'), N('Math'), N('MapRange'), N('BsdfTransparent'), N('MixShader'); n.inputs['Scale'].default_value = .8; n.inputs['Detail'].default_value = 6; L(g.outputs['Position'], n.inputs[0]); a.operation = 'MULTIPLY_ADD'; L(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = .9; L(f.outputs['Facing'], a.inputs[2]); r.inputs[1].default_value = .92; r.inputs[2].default_value = 1.34; L(a.outputs[0], r.inputs[0]); o = t.nodes['Material Output']; L(r.outputs[0], mx.inputs[0]); L(b.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); MATS['cloud2'] = m; return m
CL = []
def cloud(i):
    """cauliflower cloud ~2 units wide, flat underneath"""
    if CL: return CL[i % len(CL)]
    for k in range(5):
        g = np.random.default_rng(k + 20); B = []
        for j in range(8): a = g.random() * 6.28; q = g.random() ** .6 * .72; B.append((Vector((q * 1.15 * cos(a), q * .8 * sin(a), .10 + .30 * (1 - q) * g.random())), .30 + .20 * (1 - q)))
        for c, r in list(B):
            for j in range(13):
                d = Vector((g.normal(), g.normal(), abs(g.normal()) * .9 + .05)).normalized(); r1 = r * (.30 + .20 * g.random()); c1 = c + d * r * .86; B.append((c1, r1))
                for i_ in range(5): e_ = (d * .8 + Vector((g.normal(), g.normal(), g.normal())) * .7).normalized(); B.append((c1 + e_ * r1 * .84, r1 * (.30 + .20 * g.random())))
        b = bmesh.new(); [bmesh.ops.create_icosphere(b, subdivisions=3 if r > .28 else 2, radius=r, matrix=T(*c)) for c, r in B]; m = bpy.data.meshes.new('cl'); b.to_mesh(m); b.free(); o = put(bpy.data.objects.new('cl', m)); d = o.modifiers.new('r', 'REMESH'); d.mode = 'VOXEL'; d.voxel_size = .022; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = 4; e = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(e)); bpy.data.objects.remove(o); m2.polygons.foreach_set('use_smooth', np.ones(len(m2.polygons), bool)); m2.materials.clear(); m2.materials.append(cloudm()); m2.update(); CL.append(m2)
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
def town(M, r, roofs, landmark, n=(10, 5), seed=0, people=5, sc=1., col=3, tower=None):
    P = parts(); e = empty(None, M); K = Kit(seed); bd, b2, ps = wood_('#eab268'), wood_('#a8662f'), wood_('#9a5f2c'); R0 = r * .47; rr = r + .7; N = max(14, int(2 * pi * r / 2.1))
    for i in range(int(2 * rr / .52)): x = -rr + (i + .5) * .52; h = (rr ** 2 - x * x) ** .5 if abs(x) < rr else 0; (h > .4) and K.box(.49, 2 * h, .14, bd, T(x, 0, -.07), .018)
    for z, q, h, w in ((-.34, rr + .05, .42, .26), (-.95, rr * .93, .36, .4), (-1.5, rr * .80, .34, .4)):
        for i in range(N): a = i * 2 * pi / N; K.box(2 * q * math.tan(pi / N) + .08, w, h, b2, R('Z', a) @ T(0, -q, z), .035)
    for i in range(N): a = (i + .5) * 2 * pi / N; K.beam(R('Z', a) @ Vector((0, -rr * .98, -.4)), R('Z', a) @ Vector((0, -rr * .62, -2.1)), .26, .26, b2)
    K.lathe([(rr * .62, -2.1), (rr * .97, -.3)], wood_('#7a4a24'), None, N, False)
    for i in range(N):
        a, b = [j * 2 * pi / N for j in (i, i + 1)]; A, B = [Vector((rr * .98 * cos(x), rr * .98 * sin(x), 0)) for x in (a, b)]; K.box(.18, .18, 1.1, ps, T(*A), .025, 'b'); K.ball(.13, ps, T(*A) @ T(0, 0, 1.16), 8); [K.beam(A + Vector((0, 0, z)), B + Vector((0, 0, z)), .09, .11, ps) for z in (.48, .92)]
    K.obj(e); V = [kit.house(seed * 9 + i, roofs[i % len(roofs)], ('#fff6e6', '#ffe9c4', '#f4f1ff', '#ffe0d0')[i % 4], ('two', 'cot', 'tow', 'cot', 'two')[i % 5], ('#2f8f4a', '#d8402f', '#e8a02e', '#3b7fe0', '#8a46c9')[i % 5]) for i in range(5)]; c = 0
    for ring, m in zip((.83, .56, .30), n):
        for i in range(m): a = lerp(-.42, pi + .42, (i + .5) / m) if ring > .6 else lerp(-.05, pi + .05, (i + .5) / m) if ring > .5 else lerp(.5, pi - .5, (i + .5) / m); q = r * ring; yaw = -cos(a) * .75 + (rnd(seed + i * 7) - .5) * .5; inst(V[(c * 3 + i) % 5], T(q * cos(a), q * sin(a) * (.98 if ring > .6 else .8), 0) @ R('Z', yaw + (pi / 2 if (i + seed) % 4 == 1 else 0)) @ Sc(*[sc * (.86 + .22 * rnd(seed * 3 + c))] * 3), e); c += 1
    if landmark: inst(landmark, T(0, r * .02 - .6, 0) @ Sc(1.15 * sc, 1.15 * sc, 1.15 * sc), e); c += 1
    if tower: inst(tower, T(r * .05, r * .42, 0) @ Sc(1.25 * sc, 1.25 * sc, 1.25 * sc), e); c += 1
    for i, (nm, a, q) in enumerate((('barrel', -2.6, .62), ('barrel2', -2.5, .69), ('crate', -2.35, .60), ('crate', -.7, .66), ('barrel', -.55, .60), ('sign', -1.0, .80), ('sign2', -2.2, .84), ('laundry', -1.57, .90), ('barrel2', -.35, .74), ('crate', -2.9, .76))): inst(P[nm], T(r * q * cos(a), r * q * sin(a), .05) @ R('Z', i * .7 * (nm != 'laundry')), e)
    for i in range(7): a = lerp(-.9, pi + .9, i / 6) + .17; hedge(e, r * .97 * cos(a), r * .97 * sin(a), .55 + .25 * rnd(i + seed), i + seed, col if i % 2 else None)
    for i in range(people): a = rnd(seed * 5 + i) * 6.28; q = R0 * .85 * rnd(seed + i * 3 + 1) ** .5; inst(P['who'][(seed * 3 + i) % 10], T(q * cos(a), -r * .36 + q * sin(a), .09) @ R('Z', rnd(i + seed) * 2 - 1) @ Sc(1.5, 1.5, 1.5), e)
    k2 = Kit(seed + 5); gm = mat('#4fae3a', .9)
    for i in range(22): a = -pi / 2 + (rnd(i * 3 + seed) - .5) * 3.6; q = r * (.90 + .07 * rnd(i + 9)); M_ = T(q * cos(a), q * sin(a), .05); k2.ball(.13, gm, M_, 6); k2.ball(.09, mat(FL[i % 5], .9), M_ @ T(0, 0, .14), 6)
    k2.obj(e); return e, c
BASE = Vector((0, 90, -12))
def limb(m, a, b, r0, r1, k=.35):
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return gi.blob(m, T(*((a + b) / 2)) @ q @ Sc(r0, r1, d.length / 2 * 1.12), k, .22)
def body():
    """sitting, legs in the clouds, both palms open; head from giant.Giant"""
    g = gi.Giant(BASE); [bpy.data.objects.remove(o, do_unlink=True) for o in list(g.e.children) if o not in (g.h, g.w)]; [bpy.data.objects.remove(o, do_unlink=True) for o in (*g.fore.children, *g.w.children, g.w)]; m = gi.rock('giant'); B = gi.blob
    B(m, T(0, 97, -16) @ Sc(25, 14, 29), .3, .25); B(m, T(0, 84, -19) @ Sc(20, 12, 17), .3, .22, p=2.8)
    for sd in (-1, 1):
        B(m, T(sd * 26, 93, 5) @ R('Y', sd * .22) @ Sc(11, 10.5, 9.5), .35, .2); limb(m, (sd * 33, 92, 3), (sd * 42, 77, -3), 7.4, 7.8); B(m, T(sd * 42, 76, -2) @ Sc(8.6, 8.6, 8.2), .35, .2); limb(m, (sd * 41, 76, -1), (sd * 24, 57, 7.5), 6.6, 6.4); hand(m, sd)
    return g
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
LAND = Vector((-3.15, -.15, 38.3))
def landing():
    """small round wooden landing in the near corner: Milo's look-out, tied to the left hand by a chain with a plank path"""
    L_ = LAND; K = Kit(61); bd, b2, ps = wood_('#eab268'), wood_('#a8662f'), wood_('#9a5f2c'); rr = 1.62; N = 12
    for i in range(int(2 * rr / .30)): x = -rr + (i + .5) * .30; h = (max(0, rr ** 2 - x * x)) ** .5; (h > .2) and K.box(.285, 2 * h, .09, bd, T(x, 0, -.045), .014)
    for z, q, h, w in ((-.20, rr + .02, .24, .14), (-.52, rr * .86, .18, .2)):
        for i in range(N): K.box(2 * q * math.tan(pi / N) + .04, w, h, b2, R('Z', i * 2 * pi / N) @ T(0, -q, z), .025)
    K.lathe([(rr * .4, -1.2), (rr * .97, -.15)], wood_('#7a4a24'), None, N, False)
    for i in range(N):
        a, b = [(j - .5) * 2 * pi / N for j in (i, i + 1)]; A, B = [Vector((rr * .95 * cos(x), rr * .95 * sin(x), 0)) for x in (a, b)]; K.box(.11, .11, .62, ps, T(*A), .018, 'b'); K.ball(.075, ps, T(*A) @ T(0, 0, .65), 8); (i not in (2,)) and [K.beam(A + Vector((0, 0, z)), B + Vector((0, 0, z)), .05, .06, ps) for z in (.28, .52)]
    K.obj(None, T(*L_)); inst(parts()['barrel'], T(L_.x - 1.0, L_.y + .55, L_.z) @ Sc(.72, .72, .72)); inst(parts()['crate'], T(L_.x - 1.05, L_.y - .35, L_.z) @ R('Z', .4) @ Sc(.7, .7, .7)); chain(curve(L_ + Vector((.45, 1.9, -.95)), (-HAND.x + 4, HAND.y - 12, HAND.z + 1.2), 1.5), .42, True, 1.1)
def sea():
    """a thick floor of cumulus up to the horizon; the giant rises out of it"""
    mesh([(-900, -60, -22), (900, -60, -22), (900, 1400, -22), (-900, 1400, -22)], [(0, 1, 2, 3)], mat('#dfe6f6', 1., .25, name='floor')); c = 0
    for y0, y1, st, s0, s1, z in ((-2, 130, 12.5, 11, 16, -17), (130, 300, 26, 22, 32, -18), (300, 640, 52, 44, 66, -18), (640, 1300, 110, 90, 140, -20)):
        y = y0
        while y < y1:
            hw = 26 + .62 * (y + 9) + st; x = -hw + st * rnd(c)
            while x < hw:
                c += 1; s = lerp(s0, s1, rnd(c * 3)); px, py = x + st * .4 * (rnd(c + 7) - .5), y + st * .4 * (rnd(c + 9) - .5); inst(cloud(c), T(px, py, z + s * .22 * (rnd(c * 5) - .5) - (5 if py < 34 else 0)) @ R('Z', c * 1.9) @ Sc(s, s, s * lerp(.55, .95, rnd(c + 31)))); x += st
            y += st * .8
    for i in range(7): s = 30 + 26 * rnd(i + 900); inst(cloud(i), T(lerp(-300, 300, (i + .5 * rnd(i)) / 6.5), 480 + 90 * rnd(i + 4), 118 + 70 * rnd(i + 2)) @ Sc(s, s * .8, s * .55))
def mountains():
    for a in ((-104, 210, 17, 66, 1), (112, 235, 20, 84, 2), (-62, 330, 19, 76, 5), (78, 380, 24, 96, 6), (-190, 400, 34, 104, 10), (200, 430, 34, 112, 11), (14, 520, 30, 92, 9)): gi.cliff(*a, z0=-60, tr=12 if a[1] < 260 else 9)
    gi.fall(-88, 200, 56, 6, 110); gi.fall(94, 226, 72, 7, 130)
def build():
    rocks(); g = body(); n = 0; sch = kit.house(3, '#2b9fd8', '#fff3df', 'sch', '#d8402f'); bak = kit.house(4, '#ff9a1f', '#ffe9c4', 'bak', '#8a5228'); mil = kit.house(21, '#35b04a', '#fff6e6', 'two', '#d8402f')
    for x in list(g.h.children):            # the forest on his head makes room for a town
        if x.type == 'EMPTY' and x.matrix_basis.translation.z > 20: [bpy.data.objects.remove(c, do_unlink=True) for c in list(x.children)]
    TQ, RD, PK, VI, OR, YE, GR = '#12c2bc', '#f0362a', '#ff3f8e', '#9a48ee', '#ff8418', '#ffbe1e', '#35b84a'; W_ = lambda c, t, q: kit.house(q, c, '#fff3df', 'big', t); hp = HAND + Vector((0, 0, 1.9))
    for a in ((T(-hp.x, hp.y, hp.z), HR, (TQ, RD, '#2f7cf4', YE, TQ), sch, (14, 6), 1, 8, .86, None, W_(RD, '#ffbe1e', 31)), (T(hp.x, hp.y, hp.z), HR, (PK, OR, VI, RD, YE), bak, (14, 6), 2, 8, .86, 3, W_(VI, '#12c2bc', 32)), (T(27.5, 90, 17.2), 8.6, (VI, TQ, PK, OR, '#2f7cf4'), mil, (10, 4), 4, 5, .74, 3, W_(TQ, '#f0362a', 33)), (T(0, 88, 41.2), 10.2, (RD, YE, TQ, PK, VI), None, (11, 5), 3, 5, .80, 4, W_(OR, '#2f7cf4', 34))): n += town(*a)[1]
    hx, hy, hz = hp; PR = [0, 0, 0]
    for A, B, sag, k, w in (((-hx + 12, hy + 1, hz - 1.9), (hx - 12, hy + 1, hz - 1.9), .5, 1.0, 2.6), ((-33, 85, 15), (-hx - 8, hy + 9.5, hz - .9), 2.2, 1.4, 0), ((29, 81.5, 15.8), (hx + 7, hy + 10.5, hz - 1.), 2.2, 1.25, 2.4), ((10.6, 86, 40), (24, 84, 17.), 3.4, 1.15, 0), ((-10.6, 85, 40), (-30, 84, 15.5), 5., 1.25, 0), ((-hx + 7.5, hy - 10.4, hz - 1.2), (hx - 7.5, hy - 10.4, hz - 1.2), 3.6, 1.05, 0)): at = chain(curve(A, B, sag), k, bool(w), w or 2)
    landing(); sea(); mountains(); return g, at, n
