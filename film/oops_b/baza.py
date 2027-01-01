"""Blender (bpy) bez okna: materiały, siatki, światło i render. Wszystko w metrach, przód postaci = -Y, góra = +Z."""
import bpy, math, os, numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion
TX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
pi = math.pi
V = lambda *a: np.array(a, float)
nrm = lambda v: v / np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))
lerp = lambda a, b, k: a + (b - a) * k
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
def gladko(x): x = clamp(x); return x * x * (3 - 2 * x)
def hsh(i): x = math.sin(i * 127.1 + 311.7) * 43758.5453; return x - math.floor(x)
def hexk(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.,)

def czysto():
    globals().get('MATY', {}).clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------- siatki ----------
def siatka(n, v, f, mat=None, gladka=True, uv=None, kol=None, rodzic=None, sub=0, attr=None):
    m = bpy.data.meshes.new(n); m.from_pydata([tuple(x) for x in v], [], [tuple(int(i) for i in q) for q in f]); 
    if uv is not None:
        u = m.uv_layers.new(name='UV'); li = np.empty(len(m.loops), int); m.loops.foreach_get('vertex_index', li); u.data.foreach_set('uv', np.asarray(uv, float)[li].ravel())
    if kol is not None:
        a = m.color_attributes.new('kol', 'FLOAT_COLOR', 'POINT'); k = np.asarray(kol, float); k = np.c_[k, np.ones(len(k))] if k.shape[1] == 3 else k; a.data.foreach_set('color', k.ravel())
    if gladka: m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool))
    m.update(); o = bpy.data.objects.new(n, m); bpy.context.collection.objects.link(o)
    if mat is not None: m.materials.append(mat)
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    if rodzic is not None: o.parent = rodzic
    return o
def ustaw(o, v): o.data.vertices.foreach_set('co', np.asarray(v, float).ravel()); o.data.update()
def pusty(n, rodzic=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(n, None); bpy.context.collection.objects.link(o); o.location = loc
    if rodzic is not None: o.parent = rodzic
    return o
def siec(nu, nv, zu=False, zv=False):
    """indeksy czworokątów siatki nu×nv (zu/zv = zamknięta)"""
    F = []
    for i in range(nu if zu else nu - 1):
        for j in range(nv if zv else nv - 1):
            a, b, c, d = i * nv + j, ((i + 1) % nu) * nv + j, ((i + 1) % nu) * nv + (j + 1) % nv, i * nv + (j + 1) % nv; F.append((a, b, c, d))
    return F
def kula(n, r=1, mat=None, rodzic=None, loc=(0, 0, 0), sk=(1, 1, 1), seg=32, rot=(0, 0, 0)):
    nu, nv = seg // 2 + 1, seg; u = np.linspace(0, pi, nu)[:, None]; w = np.arange(nv)[None] * 2 * pi / nv
    v = np.stack([np.sin(u) * np.cos(w), np.sin(u) * np.sin(w), np.cos(u) * np.ones_like(w)], -1).reshape(-1, 3) * r * np.array(sk)
    uv = np.stack([(w / 2 / pi) * np.ones_like(u), 1 - u / pi * np.ones_like(w)], -1).reshape(-1, 2)
    o = siatka(n, v, siec(nu, nv, zv=True), mat, uv=uv, rodzic=rodzic); o.location = loc; o.rotation_euler = rot; return o
def pudlo(n, sx, sy, sz, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), faz=.006, rodzic=None, seg=2):
    x, y, z = sx / 2, sy / 2, sz / 2
    P = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    m = bpy.data.meshes.new(n); m.from_pydata(P, [], F); u = m.uv_layers.new(name='UV'); q = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for p in m.polygons:
        for k, l in enumerate(p.loop_indices): u.data[l].uv = q[k]
    o = bpy.data.objects.new(n, m); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if mat: m.materials.append(mat)
    if faz: b = o.modifiers.new('b', 'BEVEL'); b.width = min(faz, min(sx, sy, sz) * .45); b.segments = seg; m.polygons.foreach_set('use_smooth', np.ones(6, bool)); o.modifiers.new('w', 'WEIGHTED_NORMAL')
    if rodzic is not None: o.parent = rodzic
    return o
def toczone(n, prof, mat=None, seg=40, loc=(0, 0, 0), rodzic=None, rot=(0, 0, 0), sub=0):
    """bryła obrotowa: prof = [(promień, z), …]"""
    p = np.array(prof, float); w = np.arange(seg) * 2 * pi / seg; v = np.stack([p[:, :1] * np.cos(w), p[:, :1] * np.sin(w), p[:, 1:] * np.ones(seg)], -1).reshape(-1, 3)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; uv = np.stack([np.tile(w / 2 / pi, (len(p), 1)), np.tile((L / max(L[-1], 1e-6))[:, None], (1, seg))], -1).reshape(-1, 2)
    o = siatka(n, v, siec(len(p), seg, zv=True), mat, uv=uv, rodzic=rodzic, sub=sub); o.location = loc; o.rotation_euler = rot; return o
def krzywa(P, n):
    """gładka krzywa (Catmull-Rom) przez punkty"""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); s = np.linspace(0, len(P) - 1 - 1e-6, n); i = s.astype(int); t = (s - i)[:, None]
    a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
def ramki(P, gora=(0, 0, 1)):
    T = nrm(np.gradient(P, axis=0)); u = np.array(gora, float); 
    if abs(T[0] @ u) > .95: u = np.array([0, -1., .2])
    N = np.zeros_like(P); n = nrm(np.cross(T[0], u)); 
    for k in range(len(P)): n = nrm(n - (n @ T[k]) * T[k]); N[k] = n
    return T, N, np.cross(T, N)
def rura_v(P, R, seg=16, sy=1., gora=(0, 0, 1)):
    P = np.asarray(P, float); T, N, B = ramki(P, gora); R = np.broadcast_to(np.asarray(R, float), (len(P),)); w = np.arange(seg) * 2 * pi / seg
    return (P[:, None] + R[:, None, None] * (np.cos(w)[None, :, None] * N[:, None] + sy * np.sin(w)[None, :, None] * B[:, None])).reshape(-1, 3)
def rura(n, P, R, mat=None, seg=16, sy=1., rodzic=None, zam=True, sub=0, gora=(0, 0, 1)):
    P = np.asarray(P, float); v = rura_v(P, R, seg, sy, gora); F = siec(len(P), seg, zv=True); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    uv = np.stack([np.tile(np.arange(seg) / seg, (len(P), 1)), np.tile(L[:, None], (1, seg))], -1).reshape(-1, 2)
    if zam: F += [tuple(range(seg)), tuple(range((len(P) - 1) * seg, len(P) * seg))[::-1]]
    return siatka(n, v, F, mat, uv=uv, rodzic=rodzic, sub=sub)
def wlosy(n, K, r, mat, rodzic=None, zwez=.25):
    """K: (ile, punkty, 3); r: grubość przy nasadzie"""
    K = np.asarray(K, float); N, M = K.shape[:2]; h = bpy.data.hair_curves.new(n); h.add_curves([M] * N); h.position_data.foreach_set('vector', K.astype('f').ravel())
    a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.linspace(1, zwez, M)[None] * np.broadcast_to(np.asarray(r, float).reshape(-1, 1), (N, 1))).astype('f').ravel())
    o = bpy.data.objects.new(n, h); bpy.context.collection.objects.link(o); h.materials.append(mat)
    if rodzic is not None: o.parent = rodzic
    return o

# ---------- materiały ----------
class M:
    """mały budowniczy węzłów"""
    def __init__(s, n):
        s.m = bpy.data.materials.new(n); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.o = s.w('OutputMaterial')
    def w(s, typ, **k):
        n = s.t.nodes.new('ShaderNode' + typ)
        for a, b in k.items():
            if hasattr(n, a) and a not in n.inputs: setattr(n, a, b)
            else: s.we(n, a, b)
        return n
    def we(s, n, a, b):
        i = n.inputs[a]
        if isinstance(b, bpy.types.NodeSocket): s.t.links.new(b, i)
        elif isinstance(b, bpy.types.Node): s.t.links.new(b.outputs[0], i)
        else: i.default_value = b
    def pb(s, **k):
        n = s.w('BsdfPrincipled'); 
        for a, b in k.items(): s.we(n, {'kol': 'Base Color', 'szor': 'Roughness', 'met': 'Metallic', 'sss': 'Subsurface Weight', 'sssr': 'Subsurface Radius', 'ssss': 'Subsurface Scale', 'norm': 'Normal', 'lak': 'Coat Weight', 'lakr': 'Coat Roughness', 'alfa': 'Alpha', 'prz': 'Transmission Weight', 'ior': 'IOR', 'em': 'Emission Color', 'ems': 'Emission Strength', 'mech': 'Sheen Weight', 'mechr': 'Sheen Roughness', 'mechk': 'Sheen Tint', 'spec': 'Specular IOR Level'}[a], b)
        s.t.links.new(n.outputs[0], s.o.inputs[0]); return n
    def szum(s, sk, det=3, wsp='Object', dist=0, rough=.5):
        c = s.w('TexCoord'); n = s.w('TexNoise'); n.inputs['Scale'].default_value = sk; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dist; n.inputs['Roughness'].default_value = rough; s.t.links.new(c.outputs[wsp], n.inputs['Vector']); return n
    def rampa(s, fac, *st):
        r = s.w('ValToRGB'); s.t.links.new(fac if isinstance(fac, bpy.types.NodeSocket) else fac.outputs[0], r.inputs[0]); e = r.color_ramp.elements
        while len(e) < len(st): e.new(.5)
        for q, (p, k) in zip(e, st): q.position = p; q.color = k if not isinstance(k, str) else hexk(k)
        return r.outputs[0]
    def mix(s, f, a, b, tryb='MIX'):
        n = s.w('Mix'); n.data_type = 'RGBA'; n.blend_type = tryb
        for i, x in ((0, f), (6, a), (7, b)):
            if isinstance(x, bpy.types.NodeSocket): s.t.links.new(x, n.inputs[i])
            else: n.inputs[i].default_value = hexk(x) if isinstance(x, str) else x
        return n.outputs[2]
    def bump(s, h, sila=.3, odl=.01, norm=None):
        b = s.w('Bump'); b.inputs['Strength'].default_value = sila; b.inputs['Distance'].default_value = odl; s.t.links.new(h if isinstance(h, bpy.types.NodeSocket) else h.outputs[0], b.inputs['Height'])
        if norm: s.t.links.new(norm, b.inputs['Normal'])
        return b.outputs[0]
    def obraz(s, plik, uv='UV', sk=None, wyd='REPEAT', kolor=True):
        c = s.w('TexCoord'); t = s.w('TexImage'); t.image = bpy.data.images.load(os.path.join(TX, plik), check_existing=True); t.extension = wyd
        if not kolor: t.image.colorspace_settings.name = 'Non-Color'
        if sk: mp = s.w('Mapping'); mp.inputs['Scale'].default_value = sk if len(sk) == 3 else (*sk, 1); s.t.links.new(c.outputs[uv], mp.inputs[0]); s.t.links.new(mp.outputs[0], t.inputs[0])
        else: s.t.links.new(c.outputs[uv], t.inputs[0])
        return t
    def math(s, op, a, b=0.):
        n = s.w('Math'); n.operation = op
        for i, x in ((0, a), (1, b)):
            if isinstance(x, bpy.types.NodeSocket): s.t.links.new(x, n.inputs[i])
            else: n.inputs[i].default_value = x
        return n.outputs[0]
MATY = {}
def raz(f):
    def g(*a, **k):
        q = (f.__name__, a, tuple(sorted(k.items())))
        if q not in MATY or MATY[q].name not in bpy.data.materials: MATY[q] = f(*a, **k)
        return MATY[q]
    return g
@raz
def m_zwykly(kol, szor=.6, met=0., lak=0., szumk=.08, bump=.0, sk=40., ems=0., mech=0.):
    m = M('zw'); n = m.szum(sk, 4); k = m.mix(m.rampa(n, (.3, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))), tuple(x * (1 - szumk) for x in hexk(kol)[:3]) + (1,), tuple(min(1, x * (1 + szumk)) for x in hexk(kol)[:3]) + (1,)); d = dict(kol=k, szor=szor, met=met, lak=lak)
    if bump: d['norm'] = m.bump(n, bump, .004)
    if ems: d.update(em=hexk(kol), ems=ems)
    if mech: d.update(mech=mech, mechr=.4)
    m.pb(**d); return m.m
@raz
def m_tkanina(kol, splot=900., sila=.35, mech=.4, plik=None, sk=(1, 1), uv='UV', szor=.85):
    m = M('tk'); c = m.w('TexCoord'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (splot / 100,) * 3; m.t.links.new(c.outputs['Object'], mp.inputs[0])
    w1 = m.w('TexWave'); w1.inputs['Scale'].default_value = 10; w1.bands_direction = 'X'; w2 = m.w('TexWave'); w2.inputs['Scale'].default_value = 10; w2.bands_direction = 'Z'
    for q in (w1, w2): m.t.links.new(mp.outputs[0], q.inputs[0])
    h = m.math('MAXIMUM', w1.outputs[1], w2.outputs[1]); f = m.szum(9, 3, dist=.4); nn = m.bump(f, .5, .02); k = hexk(kol) if not plik else m.obraz(plik, uv, sk).outputs[0]
    k = m.mix(m.math('MULTIPLY', f.outputs[0], .35), k, (.02, .015, .03, 1)); m.pb(kol=k, szor=szor, mech=mech, mechr=.5, norm=m.bump(h, sila, .0012, nn)); return m.m
@raz
def m_szklo(kol='#ffffff', szor=.02):
    m = M('sz'); g = m.w('BsdfGlass'); g.inputs[0].default_value = hexk(kol); g.inputs['Roughness'].default_value = szor; g.inputs['IOR'].default_value = 1.45; tr = m.w('BsdfTransparent'); lp = m.w('LightPath'); x = m.w('MixShader')
    m.t.links.new(m.math('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray']), x.inputs[0]); m.t.links.new(g.outputs[0], x.inputs[1]); m.t.links.new(tr.outputs[0], x.inputs[2]); m.t.links.new(x.outputs[0], m.o.inputs[0]); return m.m
@raz
def m_szyba(kol='#ffffff', odb=.10):
    """cienka szyba bez załamania: odbicie + przezroczystość"""
    m = M('szy'); g = m.w('BsdfGlossy'); g.inputs['Roughness'].default_value = .02; tr = m.w('BsdfTransparent'); tr.inputs[0].default_value = hexk(kol); x = m.w('MixShader'); f = m.w('Fresnel'); f.inputs[0].default_value = 1.35
    m.t.links.new(m.math('ADD', f.outputs[0], odb * .2), x.inputs[0]); m.t.links.new(tr.outputs[0], x.inputs[1]); m.t.links.new(g.outputs[0], x.inputs[2]); m.t.links.new(x.outputs[0], m.o.inputs[0]); return m.m
@raz
def m_swieci(kol, sila=5.):
    m = M('sw'); e = m.w('Emission'); e.inputs[0].default_value = hexk(kol); e.inputs[1].default_value = sila; m.t.links.new(e.outputs[0], m.o.inputs[0]); return m.m
@raz
def m_obraz(plik, szor=.7, sk=None, alfa=False, ems=0., lak=0., bump=0., uv='UV'):
    m = M('ob'); t = m.obraz(plik, uv, sk); d = dict(kol=t.outputs[0], szor=szor, lak=lak)
    if alfa: d['alfa'] = t.outputs[1]
    if ems: d.update(em=t.outputs[0], ems=ems)
    if bump: d['norm'] = m.bump(t.outputs[0], bump, .003)
    m.pb(**d); return m.m
@raz
def m_wlos(kol, szor=.35, jas=.0):
    m = M('wl'); i = m.w('HairInfo'); k = m.mix(i.outputs['Random'], tuple(x * .72 for x in hexk(kol)[:3]) + (1,), tuple(min(1, x * 1.15 + jas) for x in hexk(kol)[:3]) + (1,)); m.pb(kol=k, szor=szor, spec=.4); return m.m
@raz
def m_skora(sila_sss=.14):
    """kolor z atrybutu wierzchołków, drobne nierówności i podpowierzchniowe światło"""
    m = M('sk'); a = m.w('VertexColor'); a.layer_name = 'kol'; n = m.szum(5, 4); k = m.mix(m.rampa(n, (.35, (0, 0, 0, 1)), (.65, (.22, .22, .22, 1))), a.outputs[0], '#b8583f', 'MULTIPLY'); p = m.szum(70, 2)
    m.pb(kol=k, szor=.48, sss=sila_sss, sssr=(1., .35, .18), ssss=.12, norm=m.bump(p, .10, .02), spec=.38, lak=.04, lakr=.35); return m.m

# ---------- światło, kamera, render ----------
def chlodz(kol, k=.62):
    """ciepłe barwy lamp przesunięte ku neutralnej bieli (mniej pomarańczy na skórze)"""
    c = [int(kol[i:i + 2], 16) for i in (1, 3, 5)]; n = (255, 243, 226); return kol if c[0] - c[2] < 24 else '#%02x%02x%02x' % tuple(int(a + (b - a) * k) for a, b in zip(c, n))
def lampa(typ, loc, moc, kol='#ffffff', roz=1., cel=None, rozy=None, kat=None, miek=None, rodzic=None):
    kol = chlodz(kol)
    d = bpy.data.lights.new('l', typ); d.energy = moc; d.color = hexk(kol)[:3]
    if typ == 'AREA': d.size = roz; 
    if typ == 'AREA' and rozy: d.shape = 'RECTANGLE'; d.size_y = rozy
    if typ in ('POINT', 'SPOT'): d.shadow_soft_size = roz
    if typ == 'SPOT': d.spot_size = kat or 1.; d.spot_blend = miek if miek is not None else .6
    if typ == 'SUN': d.angle = roz
    o = bpy.data.objects.new('l', d); bpy.context.collection.objects.link(o); o.location = loc
    if cel is not None: o.rotation_euler = (Vector(cel) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if rodzic is not None: o.parent = rodzic
    return o
def kamera(loc, cel, mm=50, ostrosc=None, f=2.8, roll=0.):
    s = bpy.context.scene; c = s.camera
    if c is None: d = bpy.data.cameras.new('k'); c = bpy.data.objects.new('k', d); bpy.context.collection.objects.link(c); s.camera = c
    c.location = loc; q = (Vector(cel) - Vector(loc)).to_track_quat('-Z', 'Y'); c.rotation_euler = (q @ Quaternion((0, 0, 1), roll)).to_euler(); d = c.data; d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = mm; d.clip_end = 900; d.clip_start = .01
    d.dof.use_dof = ostrosc is not False; 
    if ostrosc is not False: d.dof.focus_distance = (Vector(ostrosc if ostrosc is not None else cel) - Vector(loc)).length; d.dof.aperture_fstop = f
    return c
def tlo(gora='#26406e', dol='#f0a878', sila=1.):
    """niebo o zmierzchu: gradient z ciepłym horyzontem"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x)
    c = N('TexCoord'); s = N('SeparateXYZ'); r = N('ValToRGB'); b = N('Background'); o = N('OutputWorld'); t.links.new(c.outputs['Generated'], s.inputs[0]); t.links.new(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements
    st = [(0, dol), (.06, dol), (.22, '#b07a92'), (.5, gora), (1, '#0f1c3e')]
    while len(e) < len(st): e.new(.5)
    for q, (p, k) in zip(e, st): q.position = p; q.color = hexk(k)
    t.links.new(r.outputs[0], b.inputs[0]); b.inputs[1].default_value = sila; t.links.new(b.outputs[0], o.inputs[0])
def ustawienia(w=720, h=1280, probki=24, odbicia=4):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = probki; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.adaptive_min_samples = 6; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'; c.seed = 7; c.denoising_quality = os.environ.get('DQ', 'FAST')
    c.max_bounces = odbicia; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 10; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 8; c.use_light_tree = True
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.use_persistent_data = True; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .25; s.render.image_settings.file_format = 'PNG'
    s.cycles_curves.shape = 'RIBBONS'; s.render.use_motion_blur = False
def zrob(plik):
    s = bpy.context.scene; s.render.filepath = plik; bpy.ops.render.render(write_still=True)
