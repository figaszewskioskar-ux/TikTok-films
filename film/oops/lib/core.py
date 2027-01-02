"""Oops Town library: geometry, materials, light, EEVEE settings. Metres; characters face -Y; +Z up."""
import bpy, bmesh, math, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
pi = math.pi
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
def ss(x, a=0., b=1.): x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x)
def back(x, s=2.2): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2      # ease-out with overshoot
def rnd(i): x = math.sin(i * 127.1 + 311.7) * 43758.5453; return x - math.floor(x)
def hexk(h):
    c = [int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.,)
T = lambda *v: Matrix.Translation(Vector(v))
def R(ax, a): return Matrix.Rotation(a, 4, ax)
def Sc(*s): return Matrix.Diagonal((*s, 1.))
MATS = {}
def vivid(c, k=1.06):
    r, g, b, a = hexk(c); l = .3 * r + .6 * g + .1 * b; return tuple(clamp(l + (x - l) * k) for x in (r, g, b)) + (a,)
def mat(col, rough=.62, emit=0., spec=.35, metal=0., vary=0., scale=6., name=None, twoside=True):
    if rough < .92: rough = min(rough, .44); spec = max(spec, .5)      # glossy toy-block plastic
    k = (col, rough, emit, spec, metal, vary, scale, name)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(name or 'm' + col); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = vivid(col); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = hexk(col); b.inputs['Emission Strength'].default_value = emit
    if vary:
        c = t.nodes.new('ShaderNodeTexCoord'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 1; r = t.nodes.new('ShaderNodeValToRGB'); h = vivid(col); e = r.color_ramp.elements; e[0].position = .35; e[1].position = .65
        e[0].color = tuple(x * (1 - vary) for x in h[:3]) + (1,); e[1].color = tuple(min(1, x * (1 + vary)) for x in h[:3]) + (1,); t.links.new(c.outputs['Object'], n.inputs[0]); t.links.new(n.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color'])
    if name == 'rain': b.inputs['Alpha'].default_value = .42; m.surface_render_method = 'BLENDED'; m.use_transparency_overlap = False
    MATS[k] = m; return m
def put(o, par=None, M=None, col=None):
    (col or CUR['col'] or bpy.context.scene.collection).objects.link(o)
    if par is not None: o.parent = par
    if M is not None: o.matrix_basis = M
    return o
CUR = dict(col=None)
def group(name):
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); CUR['col'] = c; return c
def empty(par=None, M=None): return put(bpy.data.objects.new('e', None), par, M)
def mesh(v, f, mats, par=None, M=None, smooth=False, mi=None):
    m = bpy.data.meshes.new('m'); m.from_pydata([tuple(map(float, x)) for x in v], [], [tuple(map(int, q)) for q in f])
    for x in (mats if isinstance(mats, (list, tuple)) else [mats]): m.materials.append(x)
    if mi is not None: m.polygons.foreach_set('material_index', np.asarray(mi, 'i'))
    if smooth: m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool))
    m.update(); return put(bpy.data.objects.new('o', m), par, M)
CUT = {}
def hid(o, v):
    """switch an object off or on - only when that is a change (writing the same value still makes Blender sort the whole scene again)"""
    v = bool(v)
    if CUT and o.name in CUT: CUT[o.name] = v; return      # switched off by lib/fast.py for this shot: only remember the wish
    if o.hide_render != v: o.hide_render = v
ZERO = {}; PINV = {}
def blink(o, v):
    """parts that come and go inside a shot (lashes, fingers, a mouth): shrunk to nothing instead of switched off - a switch makes Blender sort all 9500 objects again (0.6 s)"""
    v = bool(v)
    if ZERO.get(o.name) is v: return
    if o.parent is None: return hid(o, v)
    if not v: hid(o, False)
    PINV.setdefault(o.name, o.matrix_parent_inverse.copy()); ZERO[o.name] = v; o.matrix_parent_inverse = Matrix.Diagonal((1e-5, 1e-5, 1e-5, 1)) @ PINV[o.name] if v else PINV[o.name]
WAIT = None
def later():
    """between two shots everything is switched off and on again; only the final state is written (every switch of a collection = the whole scene sorted again, ~1 s)"""
    global WAIT; WAIT = {}
def flush():
    global WAIT; w, WAIT = WAIT, None
    for c, v in (w or {}).values(): hidc(c, v)
def hidc(c, v):
    v = bool(v)
    if WAIT is not None: WAIT[c.name] = (c, v); return
    if c.hide_render != v: c.hide_render = v
CO = {}
def setv(o, v):
    """new shape of a small mesh - only when it really changed (an eye that looks the same need not go to the card again)"""
    v = np.asarray(v, 'f').ravel(); w = CO.get(o.data.name)
    if w is not None and w.size == v.size and np.abs(w - v).max() < 1e-6: return
    CO[o.data.name] = v.copy(); o.data.vertices.foreach_set('co', v); o.data.update()
BOX = {}
def box(sx, sy, sz, mt, par=None, M=None, r=.03, top=1., topy=None, org='c', seg=3):
    """bevelled block; top = taper of the upper end; org 'c' centre, 'b' bottom, 't' top"""
    k = (round(sx, 4), round(sy, 4), round(sz, 4), r, top, topy, org, seg, mt.name); 
    if k not in BOX:
        b = bmesh.new(); z0 = {'c': -sz / 2, 'b': 0, 't': -sz}[org]; ty = top if topy is None else topy; q = []
        for z, a, c in ((z0, 1, 1), (z0 + sz, top, ty)): q += [b.verts.new((x * sx / 2 * a, y * sy / 2 * c, z)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): b.faces.new([q[i] for i in f])
        r2 = min(r, min(sx, sy, sz) * .48 * min(1, top, ty))
        if r2 > .001: bmesh.ops.bevel(b, geom=b.edges[:] + b.verts[:], offset=r2, segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
        m = bpy.data.meshes.new('box'); b.to_mesh(m); b.free(); m.materials.append(mt); ar = np.zeros(len(m.polygons)); m.polygons.foreach_get('area', ar); m.polygons.foreach_set('use_smooth', np.ones(len(ar), bool)); m.update()
        # flat faces keep flat normals (weighted by area)
        V = np.zeros((len(m.vertices), 3)); nf = np.zeros(len(ar) * 3); m.polygons.foreach_get('normal', nf); nf = nf.reshape(-1, 3)
        for p, a, n in zip(m.polygons, ar, nf):
            for i in p.vertices: V[i] += n * a ** 2
        V /= np.maximum(1e-12, np.linalg.norm(V, axis=1, keepdims=True)); m.normals_split_custom_set_from_vertices(V.tolist()); BOX[k] = m
    return put(bpy.data.objects.new('b', BOX[k]), par, M)
def ball(r, mt, par=None, M=None, seg=20, sk=(1, 1, 1)):
    k = ('ball', r, seg, sk, mt.name)
    if k not in BOX:
        b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=seg, v_segments=seg // 2 + 1, radius=r); bmesh.ops.scale(b, vec=sk, verts=b.verts); m = bpy.data.meshes.new('ball'); b.to_mesh(m); b.free(); m.materials.append(mt); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); BOX[k] = m
    return put(bpy.data.objects.new('s', BOX[k]), par, M)
def lathe(prof, mt, par=None, M=None, seg=24, smooth=True):
    v = [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in np.arange(seg) * 2 * pi / seg]; f = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(len(prof) - 1) for j in range(seg)]; return mesh(v, f, mt, par, M, smooth)
def tube(P, r, mt, par=None, M=None, seg=8):
    P = np.asarray(P, float); v = []; n = len(P)
    for i in range(n):
        t = Vector(P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); q = t.to_track_quat('Z', 'Y'); v += [tuple(Vector(P[i]) + q @ Vector((r * math.cos(a), r * math.sin(a), 0))) for a in np.arange(seg) * 2 * pi / seg]
    f = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)] + [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]; return mesh(v, f, mt, par, M, True)
def text(s, size, mt, par=None, M=None, depth=.02, font=None):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = depth; c.bevel_depth = depth * .3; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', font or 'Baloo2Flat.ttf'), check_existing=True); c.materials.append(mt); return put(bpy.data.objects.new('t', c), par, M)
# ---------- light / sky ----------
def lerpc(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
#           sky top    horizon    world  sun  sun colour  exposure
WEATHER = dict(sun=('#2f9cf4', '#bfeaff', .68, 3.7, '#fff0d2', .0), storm=('#3f74c4', '#a6d0f2', .66, 2.7, '#f1efff', .0), after=('#42a8f5', '#ffe3b0', .68, 3.6, '#ffdfae', .0))
class Sky:
    def __init__(s):
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x)
        c, q, r, b, o = N('TexCoord'), N('SeparateXYZ'), N('ValToRGB'), N('Background'), N('OutputWorld'); t.links.new(c.outputs['Generated'], q.inputs[0]); t.links.new(q.outputs[2], r.inputs[0]); lp, mx = N('LightPath'), N('Mix'); mx.inputs[3].default_value = 1.; t.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); t.links.new(mx.outputs[0], b.inputs[1]); t.links.new(r.outputs[0], b.inputs[0]); t.links.new(b.outputs[0], o.inputs[0]); s.k = mx.inputs[2]; s.e = r.color_ramp.elements; s.e[0].position = .02; s.e[1].position = .55; s.b = b
        d = bpy.data.lights.new('sun', 'SUN'); d.angle = .12; s.l = bpy.data.objects.new('sun', d); bpy.context.scene.collection.objects.link(s.l); s.l.rotation_euler = Vector((-.45, .62, -.85)).to_track_quat('-Z', 'Y').to_euler(); s.last = None
    def side(s, back): s.l.rotation_euler = Vector((-.45, -.62 if back else .62, -.85)).to_track_quat('-Z', 'Y').to_euler()
    def set(s, a, b='', k=0., flash=0.):
        A = WEATHER[a]; B = WEATHER[b or a]; key = (a, b, round(k, 3), round(flash, 2))
        if key == s.last: return
        s.last = key; m = lambda i: lerpc(hexk(A[i]), hexk(B[i]), k); n = lambda i: lerp(A[i], B[i], k); s.e[1].color = lerpc(m(0), (1, 1, 1, 1), flash * .6); s.e[0].color = m(1); s.k.default_value = n(2) + flash * 1.2; s.l.data.energy = n(3) + flash * 3; s.l.data.color = m(4)[:3]; bpy.context.scene.view_settings.exposure = n(5)
def camera():
    d = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', d); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; d.sensor_fit = 'VERTICAL'; d.sensor_height = 24; d.clip_start = .03; d.clip_end = 200; return o
def aim(o, loc, tgt, lens, roll=0.):
    o.location = loc; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), roll); o.data.lens = lens
def setup(w=1080, h=1920, samples=12):
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); BOX.clear(); CUR['col'] = None; s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE_NEXT'; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.use_persistent_data = True; e = s.eevee; e.taa_render_samples = samples; e.use_shadows = True; e.shadow_ray_count = 1; e.shadow_step_count = 4
    e.use_raytracing = True; e.ray_tracing_method = 'SCREEN'; o = e.ray_tracing_options; o.resolution_scale = '8'; o.trace_max_roughness = .25; e.use_fast_gi = True; e.fast_gi_method = 'GLOBAL_ILLUMINATION'; e.fast_gi_resolution = '4'; e.fast_gi_ray_count = 2; e.fast_gi_step_count = 6; e.fast_gi_distance = 1.5
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 96; s.render.fps = 24; s.render.use_compositing = False; s.render.use_sequencer = False
