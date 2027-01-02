"""Detailed building kit: one mesh per object, every board / tile / stone is its own chamfered piece, CC0 textures (lib/tex)"""
import os, zlib
from .core import *
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); sin, cos = math.sin, math.cos; IMG = {}
def img(k, kind):
    if (k, kind) not in IMG:
        i = bpy.data.images.load(f'{H}/{k}_{kind}.jpg', check_existing=True); m = (1, 1, 1)
        if kind == 'col': a = np.empty(len(i.pixels), 'f'); i.pixels.foreach_get(a); a = a.reshape(-1, 4)[:, :3]; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); m = tuple(float(x) for x in a.mean(0))
        else: i.colorspace_settings.name = 'Non-Color'
        IMG[k, kind] = i, m
    return IMG[k, kind]
def pbr(name, tex, tint, scale=1., con=.7, nor=.8, rough=(.45, .95), jit=.16, tri=False, moss=None, obj=None, grime=0., emit=0., rust=None):
    """texture detail over a clean bright colour.  tri = box projection (rock), moss = colour on top faces, rust = tint for the rusty parts"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; L = t.links.new; b = t.nodes['Principled BSDF']; N = lambda x: t.nodes.new('ShaderNode' + x)
    def math_(op, a, v): n = N('Math'); n.operation = op; L(a, n.inputs[0]); (L(v, n.inputs[1]) if hasattr(v, 'links') else setattr(n.inputs[1], 'default_value', v)); return n.outputs[0]
    mp = N('Mapping'); mp.inputs['Scale'].default_value = (scale,) * 3; c = N('TexCoord')
    if tri: c.object = obj; L(c.outputs['Object'] if obj else N('NewGeometry').outputs['Position'], mp.inputs[0])
    else: L(c.outputs['UV'], mp.inputs[0])
    def im(kind):
        n = N('TexImage'); n.image = img(tex, kind)[0]; L(mp.outputs[0], n.inputs[0])
        if tri: n.projection = 'BOX'; n.projection_blend = .3
        return n.outputs[0]
    col = im('col'); mean = img(tex, 'col')[1]; dv = N('MixRGB'); dv.blend_type = 'DIVIDE'; dv.inputs[0].default_value = 1; L(col, dv.inputs[1]); dv.inputs[2].default_value = (*mean, 1); bw = N('RGBToBW'); L(dv.outputs[0], bw.inputs[0]); k = math_('MINIMUM', math_('ADD', math_('MULTIPLY', bw.outputs[0], con), 1 - con), 1.45)
    at = N('VertexColor'); at.layer_name = 'j'; sx = N('SeparateColor'); L(at.outputs[0], sx.inputs[0])
    if jit: k = math_('MULTIPLY', k, math_('ADD', math_('MULTIPLY', sx.outputs[0], 2 * jit), 1 - jit))
    mu = N('MixRGB'); mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; mu.inputs[1].default_value = hexk(tint); L(k, mu.inputs[2]); out = mu.outputs[0]
    if rust:
        s = N('SeparateColor'); s.mode = 'HSV'; L(col, s.inputs[0]); mr = N('MapRange'); mr.inputs[1].default_value = .35; mr.inputs[2].default_value = .9; mr.inputs[4].default_value = .5; L(s.outputs[1], mr.inputs[0]); nz = N('TexNoise'); nz.inputs['Scale'].default_value = .55; L(N('NewGeometry').outputs['Position'], nz.inputs[0]); m2 = N('MapRange'); m2.inputs[1].default_value = .48; m2.inputs[2].default_value = .62; L(nz.outputs[0], m2.inputs[0]); x = N('MixRGB'); L(math_('MULTIPLY', mr.outputs[0], m2.outputs[0]), x.inputs[0]); L(out, x.inputs[1]); x.inputs[2].default_value = hexk(rust); out = x.outputs[0]
    if moss:
        g = N('NewGeometry'); z = N('SeparateXYZ'); L(g.outputs['Normal'], z.inputs[0]); nz = N('TexNoise'); nz.inputs['Scale'].default_value = .16; nz.inputs['Detail'].default_value = 6; L(g.outputs['Position'], nz.inputs[0]); mr = N('MapRange'); mr.inputs[1].default_value = moss[2]; mr.inputs[2].default_value = moss[2] + .14; L(math_('ADD', math_('MULTIPLY', nz.outputs[0], 1.1), math_('MULTIPLY', z.outputs[2], .62)), mr.inputs[0]); r = N('ValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65; r.color_ramp.elements[0].color = hexk(moss[0]); r.color_ramp.elements[1].color = hexk(moss[1]); n2 = N('TexNoise'); n2.inputs['Scale'].default_value = .9; n2.inputs['Detail'].default_value = 5; L(g.outputs['Position'], n2.inputs[0]); L(n2.outputs[0], r.inputs[0]); x = N('MixRGB'); L(mr.outputs[0], x.inputs[0]); L(out, x.inputs[1]); L(r.outputs[0], x.inputs[2]); out = x.outputs[0]
    L(out, b.inputs['Base Color']); nm = N('NormalMap'); nm.inputs['Strength'].default_value = nor; n = im('nor'); L(n, nm.inputs['Color'])
    if tri: bu = N('Bump'); bu.inputs['Strength'].default_value = nor; bu.inputs['Distance'].default_value = .35 / scale * .1; L(bw.outputs[0], bu.inputs['Height']); L(bu.outputs[0], b.inputs['Normal'])
    else: L(nm.outputs[0], b.inputs['Normal'])
    rr = N('MapRange'); rr.inputs[3].default_value = rough[0]; rr.inputs[4].default_value = rough[1]; L(im('rgh'), rr.inputs[0]); L(rr.outputs[0], b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value = .35
    MATS[name] = m; return m
def wood_(c='#b9793c'): return pbr('w' + c, 'wood', c, .55, .55, .7)
def tile_(c): return pbr('t' + c, 'plaster', c, .9, .9, 1.1, (.35, .7), .20)
def wall_(c='#fff3df'): return pbr('p' + c, 'plaster', c, .35, .55, .9, (.8, 1.), .03)
def stone_(c='#b9b4ac'): return pbr('s' + c, 'stone', c, .7, .8, 1., (.7, 1.), .22)
def metal_(): return pbr('chain', 'rust', '#a3adc4', .22, .30, .5, (.28, .55), .06, rust='#b9744a')
# ---------- chamfered box template ----------
_S = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; _V = [(s, k) for s in _S for k in range(3)]
def _tmpl():
    """24 points, 26 faces"""
    P = lambda s, k: _V.index((s, k)); F = []
    for k in range(3):
        for d in (-1, 1): a, b = [i for i in range(3) if i != k]; q = []; [q.append(P(tuple(d if i == k else (u if i == a else v) for i in range(3)), k)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F.append(q)
    for k in range(3):
        a, b = [i for i in range(3) if i != k]
        for u in (-1, 1):
            for v in (-1, 1): s0, s1 = [tuple(w if i == k else (u if i == a else v) for i in range(3)) for w in (-1, 1)]; F.append([P(s0, a), P(s1, a), P(s1, b), P(s0, b)])
    for s in _S: F.append([P(s, 0), P(s, 1), P(s, 2)])
    pts = np.array([[c * (1 if i == k else .8) for i, c in enumerate(s)] for s, k in _V]); o = []
    for f in F: n = np.cross(pts[f[1]] - pts[f[0]], pts[f[2]] - pts[f[0]]); o.append(f if n @ pts[f].mean(0) > 0 else f[::-1])
    return o
_F = _tmpl(); _SG = np.array([s for s, _ in _V], float); _IN = np.array([[0. if i == k else 1. for i in range(3)] for _, k in _V])
_C8 = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float); _F8 = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; KITS = []
_O6 = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]; _O8 = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
_DIR = [np.array((cos(i * 2.39996) * math.sqrt(1 - z * z), sin(i * 2.39996) * math.sqrt(1 - z * z), z)) for i in range(26) for z in [1 - 2 * (i + .5) / 26]]
SEEN = {}
def _see(save=False):
    """which faces of the far houses are hidden: worked out once, kept in lib/ukryte.bin (delete it after changing a house; it is made again)"""
    import pickle; p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ukryte.bin')
    if save:
        if os.environ.get('UKRYTE'): pickle.dump(SEEN, open(p, 'wb'))
    elif not SEEN and os.path.exists(p): SEEN.update(pickle.load(open(p, 'rb')))
    return SEEN
class Kit:
    def __init__(s, seed=0): s.v, s.f, s.m, s.j, s.uo, s.mats, s.n, s.g, s.lc, s.sm = [], [], [], [], [], [], 0, np.random.default_rng(seed), [], []; s.nf, s.bx = [], {}
    def add(s, v, f, mt, M=None, smooth=False, grain=None):
        v = np.asarray(v, float); loc = v; mi = s.mats.index(mt) if mt in s.mats else (s.mats.append(mt) or len(s.mats) - 1)
        if M is not None: A = np.array(M); v = v @ A[:3, :3].T + A[:3, 3]
        s.v.append(v); s.f += [[i + s.n for i in q] for q in f]; s.n += len(v); k = len(f); s.nf.append(k); s.m += [mi] * k; s.j += [s.g.random()] * k; s.sm += [smooth] * k; e = np.ptp(loc, 0); s.lc.append((loc, f, int(np.argmax(e)) if grain is None else grain, s.g.random(2) * 9))
    def box(s, sx, sy, sz, mt, M=None, r=.015, org='c', tap=1.):
        h = np.array([sx, sy, sz]) / 2; v = _SG * (h - min(r, h.min() * .45) * _IN); v[:, 2] += {'c': 0, 'b': sz / 2, 't': -sz / 2}[org]
        if tap != 1: u = _SG[:, 2] > 0; v[u, :2] *= tap
        s.add(v, _F, mt, M); c = _C8 * h; c[:, 2] += {'c': 0, 'b': sz / 2, 't': -sz / 2}[org]
        if tap != 1: c[_C8[:, 2] > 0, :2] *= tap
        A = None if M is None else np.array(M); s.bx[len(s.lc) - 1] = (c, c if A is None else c @ A[:3, :3].T + A[:3, 3], r)
    def low(s, far=False):
        """the same parts for far away: boxes without the tiny rounded edges (12 triangles instead of 44) and without the faces nobody can ever see
        (pressed against a wall or under the roof).  far: also little balls become 8 triangles and edges thinner than half a pixel go"""
        from mathutils.bvhtree import BVHTree
        P = []
        for n, (loc, f, gr, o) in enumerate(s.lc):
            V, L, F_ = s.v[n], loc, f
            if n in s.bx: L, V, _ = s.bx[n]; F_ = _F8
            elif far and len(f) > 12 and np.ptp(V, 0).max() < .45:
                a, b = loc.min(0), loc.max(0); c, h = (a + b) / 2, (b - a) / 2; L = np.array([c + h * d for d in _O6]); A = np.linalg.lstsq(np.c_[loc, np.ones(len(loc))], V, rcond=None)[0]; V = np.c_[L, np.ones(6)] @ A; F_ = _O8
            P.append((np.asarray(V), L, F_, gr, o))
        v = np.concatenate([p[0] for p in P]); ky = f'{int(far)}_{len(P)}_{len(v)}_{round(float(np.abs(v).sum()))}'; SEE = _see(); done = ky in SEE; bits = iter(np.unpackbits(np.frombuffer(SEE[ky], 'u1')).tolist()) if done else None; out = []; off = np.cumsum([0] + [len(p[0]) for p in P]); B = None if done else BVHTree.FromPolygons(v.tolist(), [[a + k for a in x] for p, k in zip(P, off) for x in p[2]]); H = Vector(np.ptp(v, 0)).length
        def hidden(Q, c):
            if done: return next(bits) == 1
            out.append(test(Q, c)); return out[-1]
        def test(Q, c):
            n = np.cross(Q[1] - Q[0], Q[2] - Q[0]); k = np.linalg.norm(n)
            if k < 1e-12: return True
            n /= k; n = n if n @ (Q.mean(0) - c) > 0 else -n; m = Q.mean(0)
            e0, e1 = np.linalg.norm(Q[1] - Q[0]), np.linalg.norm(Q[2] - Q[1]); G = [m] + [m + (q - m) * .92 for q in Q]
            if max(e0, e1) > 1.2 and min(e0, e1) > .25: return False      # walls and floors always stay
            if len(Q) == 4:      # a point every 8 cm: a wall between beams is not hidden
                a, b = [max(2, min(16, int(e / .08) + 1)) for e in (e0, e1)]; G += [(1 - v) * ((1 - u) * Q[0] + u * Q[1]) + v * ((1 - u) * Q[3] + u * Q[2]) for u in np.linspace(.04, .96, a) for v in np.linspace(.04, .96, b)]
            for p in G:
                for d in _DIR:
                    d = d if d @ n > 0 else -d; d = d + n * .05
                    if B.ray_cast(Vector(p + n * 2e-3), Vector(d), H)[0] is None: return False
            return True
        q = Kit(); i = 0; q.mats = s.mats
        for n, (V, L, F_, gr, o) in enumerate(P):
            c = V.mean(0); F_ = [x for x in F_ if not (far and len(x) == 4 and n in s.bx and min(np.linalg.norm(V[x[1]] - V[x[0]]), np.linalg.norm(V[x[2]] - V[x[1]])) < .06) and not hidden(V[list(x)], c)]; k = len(F_)
            if k: q.v.append(V); q.f += [[a + q.n for a in x] for x in F_]; q.n += len(V); q.m += [s.m[i]] * k; q.j += [s.j[i]] * k; q.sm += [s.sm[i]] * k; q.lc.append((L, F_, gr, o)); q.nf.append(k)
            i += s.nf[n]
        if not done: SEE[ky] = np.packbits(np.array(out, 'u1')).tobytes(); _see(True)
        return q.mesh('low', False)
    def beam(s, a, b, w, d, mt, r=.02):
        a, b = Vector(a), Vector(b); s.box(w, d, (b - a).length, mt, T(*((a + b) / 2)) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4(), r)
    def lathe(s, prof, mt, M=None, seg=20, smooth=True):
        s.add([(r * cos(a), r * sin(a), z) for r, z in prof for a in np.arange(seg) * 2 * pi / seg], [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(len(prof) - 1) for j in range(seg)], mt, M, smooth)
    def ball(s, r, mt, M=None, seg=10, sm=True): n = seg // 2; s.lathe([(max(.001, r * sin(pi * i / n)), -r * cos(pi * i / n)) for i in range(n + 1)], mt, M, seg, sm)
    def tube(s, P, r, mt, M=None, seg=8):
        P = [Vector(p) for p in P]; v = []; n = len(P)
        for i in range(n): q = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).to_track_quat('Z', 'Y'); v += [tuple(P[i] + q @ Vector((r * cos(a), r * sin(a), 0))) for a in np.arange(seg) * 2 * pi / seg]
        s.add(v, [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)], mt, M, True)
    def mesh(s, name='kit', rec=True):
        m = bpy.data.meshes.new(name); m.from_pydata(np.concatenate(s.v).tolist(), [], s.f); [m.materials.append(x) for x in s.mats]; m.polygons.foreach_set('material_index', np.array(s.m, 'i')); m.polygons.foreach_set('use_smooth', np.array(s.sm, bool))
        # flat photo mapping of every face along its main direction, all faces at once
        V = np.concatenate([x[0] for x in s.lc]); ln = np.array([len(q) for q in s.f]); lp = np.fromiter((a for q in s.f for a in q), 'i8', int(ln.sum())); st = np.cumsum(ln) - ln; nf = [len(x[1]) for x in s.lc]; gr = np.repeat([x[2] for x in s.lc], nf); of = np.repeat(np.array([x[3] for x in s.lc]), nf, 0)
        p0, p1, p2 = V[lp[st]], V[lp[st + 1]], V[lp[st + 2]]; a, b = p1 - p0, p2 - p0; n = np.abs(np.c_[a[:, 1] * b[:, 2] - a[:, 2] * b[:, 1], a[:, 2] * b[:, 0] - a[:, 0] * b[:, 2], a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]]); k = n.argmax(1)
        ax = np.array([(1, 2), (0, 2), (0, 1)])[k]; sw = ax[:, 0] == gr; ax[sw] = ax[sw][:, ::-1]; ax = np.repeat(ax, ln, 0); uv = V[lp[:, None], ax] + np.repeat(of, ln, 0)
        m.uv_layers.new(name='UVMap').data.foreach_set('uv', uv.astype('f').ravel()); c = m.color_attributes.new('j', 'FLOAT_COLOR', 'CORNER'); J = np.repeat(np.array(s.j, 'f'), ln); c.data.foreach_set('color', np.c_[J, J, J, np.ones_like(J)].astype('f').ravel()); m.update(); rec and len(s.bx) > 8 and (KITS.append(s), m.__setitem__('kit', len(KITS) - 1)); return m
    def obj(s, par=None, M=None): return put(bpy.data.objects.new('kit', s.mesh()), par, M)
# ---------- parts ----------
GLASS = lambda: mat('#ffd98a', .2, .55, name='glass'); DARK = '#5f3a20'; FL = ('#ff5f8f', '#ffffff', '#ffc22e', '#a95bff', '#ff4a3d')
def window(k, M, w=.62, h=.8, sh='#2f7d4a', box_=True):
    """frame, 2x3 panes, shutters with slats, sill, flower box.  local: -Y is outside"""
    f = wood_('#f4ead8'); d = wood_(DARK); k.box(w, .04, h, GLASS(), M @ T(0, -.02, 0), .005)
    for sd in (-1, 1): k.box(.07, .11, h + .14, d, M @ T(sd * (w / 2 + .03), -.05, 0)); k.box(w + .2, .11, .07, d, M @ T(0, -.05, sd * (h / 2 + .03)))
    k.box(.04, .06, h, f, M @ T(0, -.05, 0), .008); [k.box(w, .06, .035, f, M @ T(0, -.05, z), .008) for z in (-h / 6, h / 6)]; k.box(w + .34, .2, .07, d, M @ T(0, -.10, -h / 2 - .06))
    if sh:
        c = wood_(sh)
        for sd in (-1, 1):
            Q = M @ T(sd * (w / 2 + .08), -.07, 0) @ R('Z', -sd * .22) @ T(sd * .19, 0, 0); [k.box(.05, .05, h + .06, c, Q @ T(x, 0, 0), .01) for x in (-.16, .16)]; [k.box(.34, .05, .06, c, Q @ T(0, 0, z), .01) for z in (-h / 2, 0, h / 2)]; [k.box(.28, .03, .07, c, Q @ T(0, 0, -h / 2 + (i + .5) * h / 8) @ R('X', .5), .008) for i in range(8)]
    if box_:
        k.box(w + .2, .24, .17, d, M @ T(0, -.24, -h / 2 - .17)); lf = mat('#4fae3a', .9)
        for i in range(7): x = (i / 6 - .5) * (w + .06); k.ball(.085, lf, M @ T(x, -.24 - .05 * (i % 2), -h / 2 - .07), 7); k.ball(.055, mat(FL[int(k.g.integers(5))], .9), M @ T(x + .03, -.29 + .07 * (i % 2), -h / 2 + .01), 6)
def door(k, M, w=.95, h=1.75, c='#2f9c5a', lamp=True):
    """frame, boards, two raised panels, hinges, knob, step, lantern"""
    d = wood_(DARK); p = wood_(c); ir = mat('#3a3f52', .4, metal=.6); n = 4; [k.box(w / n - .015, .07, h, p, M @ T((i - n / 2 + .5) * w / n, -.03, h / 2), .012) for i in range(n)]; [k.box(w * .62, .05, h * .3, p, M @ T(0, -.085, h * z), .03) for z in (.27, .70)]
    for sd in (-1, 1): k.box(.12, .18, h + .1, d, M @ T(sd * (w / 2 + .06), -.05, h / 2 + .05))
    k.box(w + .36, .22, .15, d, M @ T(0, -.06, h + .08)); [k.box(w * .5, .03, .05, ir, M @ T(-w * .2, -.08, h * z), .006) for z in (.12, .88)]; k.ball(.05, mat('#ffc93a', .3, metal=.6), M @ T(w * .34, -.12, h * .48), 8); st = stone_(); [k.box(w + .5 - .2 * i, .34, .13, st, M @ T(0, -.42 + .22 * i, -.25 + .13 * i), .03) for i in range(2)]
    if lamp: k.beam(M @ Vector((w / 2 + .24, -.02, h * .92)), M @ Vector((w / 2 + .24, -.28, h * .97)), .04, .04, ir, .008); Q = M @ T(w / 2 + .24, -.28, h * .84); k.box(.13, .13, .18, mat('#ffe7a8', .3, 1.4, name='lant2'), Q, .01); k.box(.19, .19, .04, ir, Q @ T(0, 0, .11), .01, tap=.5); k.box(.16, .16, .03, ir, Q @ T(0, 0, -.10), .008)
def tiles(k, W, L_, mt, M, tw=.34, th=.38):
    """single tiles in overlapping rows. local: x across, y up the slope, z out"""
    n = max(2, round(L_ / (th * .72))); ps = L_ / n
    for r in range(n):
        m = max(2, round(W / tw)); pw = W / m; of = .5 * (r % 2)
        for i in range(m + (r % 2)):
            x = (i + .5 - of) * pw; w = pw - .02
            if x - w / 2 < 0: w = x + w / 2; x = w / 2
            if x + w / 2 > W: w = W - x + w / 2; x = W - w / 2
            if w > .05: g = k.g.random(3) - .5; k.box(w, th, .05, mt, M @ T(x - W / 2, r * ps + th / 2 - .05, .045 + .012 * g[0]) @ R('X', -.10 + .03 * g[1]) @ R('Z', .05 * g[2]), .014)
def stones(k, w, d, h, mt, z=0., s=.42):
    """loose stone base: irregular blocks with open joints on a dark core"""
    k.box(w - .08, d - .08, h, mat('#5c5650', 1.), T(0, 0, z), .01, 'b'); rows = max(1, round(h / .28)); rh = h / rows
    for r in range(rows):
        for (X, Y, l, a) in ((0, -d / 2, w, 0), (w / 2, 0, d, pi / 2), (0, d / 2, w, pi), (-w / 2, 0, d, -pi / 2)):
            x = -l / 2 - (r % 2) * s * .3
            while x < l / 2 - .06: q = s * (.65 + .7 * k.g.random()); x0, x1 = max(x, -l / 2 - .04), min(x + q, l / 2 + .04); x += q; (x1 - x0 > .07) and k.box(x1 - x0 - .03, .16 + .05 * k.g.random(), rh - .03, mt, T(X, Y, z + (r + .5) * rh) @ R('Z', a) @ T((x0 + x1) / 2, .02, 0) @ R('Y', .05 * (k.g.random() - .5)), .035)
def gable(k, w, d, z, H_, rf, wl, ov=.38, sh=None):
    """steep tiled roof, timber gables, barge boards, ridge"""
    a = math.atan2(H_, w / 2); S = math.hypot(H_, w / 2) + ov; dk = wood_(DARK); W2 = w / 2; k.add([(-W2, -d / 2, 0), (W2, -d / 2, 0), (0, -d / 2, H_), (-W2, d / 2, 0), (W2, d / 2, 0), (0, d / 2, H_)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2)], wl, T(0, 0, z))
    for sd in (-1, 1):
        M = T(0, 0, z + H_) @ R('Z', pi / 2 * sd) @ R('X', a) @ T(0, -S, .03); k.box(d + 2 * ov, S, .07, dk, M @ T(0, S / 2, -.02), .01); tiles(k, d + 2 * ov, S, rf, M)
        for y in (-d / 2 - ov, d / 2 + ov): k.beam((sd * (W2 + ov * cos(a)), y, z - ov * sin(a)), (0, y, z + H_ + .04), .10, .2, dk)
    k.box(.3, d + 2 * ov + .1, .12, rf, T(0, 0, z + H_ + .10), .05); n = int(d / .4); [k.box(.34, .36, .10, rf, T(0, (i - n / 2 + .5) * (d + 2 * ov) / n, z + H_ + .16), .05) for i in range(n)]
    for y in (-d / 2 - .03, d / 2 + .03): k.beam((0, y, z), (0, y, z + H_ * .95), .13, .1, dk); [k.beam((sd * W2 * .55, y, z), (0, y, z + H_ * .55), .11, .09, dk) for sd in (-1, 1)]
def chimney(k, x, y, z, h):
    b = stone_('#c0694a'); k.box(.42, .42, h, mat('#6b4436', 1.), T(x, y, z), .01, 'b'); n = int(h / .15)
    for i in range(n):
        for j, (X, Y, a) in enumerate(((0, -.22, 0), (.22, 0, 1), (0, .22, 0), (-.22, 0, 1))): [k.box(.22, .07, .125, b, T(x + X, y + Y, z + (i + .5) * .15) @ R('Z', a * pi / 2) @ T(u + .05 * (i % 2), 0, 0), .012) for u in (-.13, .11)]
    k.box(.62, .62, .10, stone_(), T(x, y, z + h), .02); k.lathe([(.12, 0), (.15, .28), (.11, .28), (.09, .05)], b, T(x, y, z + h + .05), 10)
def house(seed, roof, wall='#fff3df', kind='cot', trim='#2f8f5a', w=None, sign=None):
    """-> mesh.  cot = cottage, two = two floors with jetty, tow = round stone tower, sch = school, bak = bakery"""
    k = Kit(seed); g = k.g; rf = tile_(roof); wl = wall_(wall); dk = wood_(DARK); st = stone_()
    if kind in ('tow', 'big'):
        big = kind == 'big'; r, h = (1.75, 8.2) if big else (1.45, 4.2); k.lathe([(r - .07, 0), (r - .07, h)], mat('#6d665e', 1.), None, 20); nr = int(h / .34)
        for i in range(nr):
            n = 15; [k.box(2 * pi * r / n * (.8 + .18 * g.random()), .16 + .06 * g.random(), .31, st, R('Z', (j + .5 * (i % 2)) * 2 * pi / n) @ T(0, -r + .04, (i + .5) * .34), .04) for j in range(n)]
        door(k, T(0, -r - .02, .28), .85, 1.6, trim); [window(k, R('Z', a) @ T(0, -r - .06, z), .5, .7, None) for a, z in (((0, 3.4), (.5, 5.0), (-.5, 5.0), (0, 7.1), (1., 7.1), (-1., 7.1)) if big else ((0, 3.25), (.95, 2.5), (-.95, 2.6)))]; R1, H1 = r + (.75 if big else .5), 4.4 if big else 2.6;
        if big:       # balcony under the top windows, gold rim
            for i in range(18): q = R('Z', i * 2 * pi / 18); k.box(.72, .85, .12, wood_('#dc9a50'), q @ T(0, -r - .32, 6.05), .02); k.box(.1, .1, .8, dk, q @ T(0, -r - .70, 6.1), .015, 'b'); k.box(.80, .08, .09, dk, q @ R('Z', pi / 18) @ T(0, -r - .70, 6.9), .015); (i % 3 == 0) and k.beam(q @ Vector((0, -r, 5.3)), q @ Vector((0, -r - .6, 6.0)), .12, .12, dk)
        S = math.hypot(R1, H1); n = round(S / .27); k.lathe([(R1 - .05, h - .1), (.02, h + H1 - .05)], dk, None, 20)
        for i in range(n):
            u = i / n; q = R1 * (1 - u); m = max(5, round(2 * pi * q / .36)); [k.box(2 * pi * q / m * .97, .38, .05, rf, T(0, 0, h - .1 + H1 * u) @ R('Z', (j + .5 * (i % 2)) * 2 * pi / m) @ T(0, -q, 0) @ R('X', math.atan2(H1, R1) - .10) @ T(0, .15, .04), .014) for j in range(m)]
        k.ball(.16, mat('#ffc93a', .3, metal=.6), T(0, 0, h + H1 + .1), 10); k.beam((0, 0, h + H1), (0, 0, h + H1 + 1.), .05, .05, dk); k.add([(0, 0, 0), (.75, .03, -.18), (0, 0, -.4)], [(0, 1, 2)], mat(trim, .9), T(.03, 0, h + H1 + .98)); return k.mesh('tow')
    big = kind in ('sch', 'bak'); w = w or (4.6 if big else 3.1 + .5 * g.random()); d = 3.4 if big else 2.9; h = 2.35; stones(k, w + .12, d + .12, .42, st); k.box(w, d, h, wl, T(0, 0, .40), .01, 'b'); z0, z1 = .42, .40 + h
    def frame(w, d, z0, z1, mid=True):
        for X in (-1, 1):
            for Y in (-1, 1): k.box(.2, .2, z1 - z0, dk, T(X * w / 2, Y * d / 2, z0), .025, 'b')
        for z in (z0 + .08, z1 - .08):
            for Y in (-1, 1): k.box(w, .14, .17, dk, T(0, Y * (d / 2 + .02), z), .02); k.box(.14, d, .17, dk, T(Y * (w / 2 + .02), 0, z), .02)
        for X in (-1, 1): k.beam((X * (w / 2 + .02), -d / 2, z0 + .2), (X * (w / 2 + .02), -d * .12, z1 - .2), .11, .12, dk); k.beam((X * (w / 2 + .02), d / 2, z0 + .2), (X * (w / 2 + .02), d * .12, z1 - .2), .11, .12, dk)
    frame(w, d, z0, z1); dx = 0 if kind == 'sch' else -w * .22; door(k, T(dx, -d / 2 - .02, .42), 1.15 if kind == 'sch' else .92, 1.72, trim)
    for x in ((-w * .33, w * .33) if kind == 'sch' else (w * .24,)): window(k, T(x, -d / 2 - .01, 1.72), .95 if kind == 'bak' else .62, .85, None if kind == 'bak' else trim)
    for sd in (-1, 1): window(k, T(sd * (w / 2 + .01), 0, 1.72) @ R('Z', sd * pi / 2), .62, .8, None)
    if kind in ('two', 'sch', 'bak'):
        w2, d2, h2 = w + .44, d + .44, 1.95; k.box(w2, d2, h2, wl, T(0, 0, z1), .01, 'b'); frame(w2, d2, z1, z1 + h2); [k.beam((X * w * .46, -d / 2, z1 - .45), (X * w * .46, -d2 / 2, z1 - .02), .12, .12, dk) for X in (-1, 0, 1)]
        for x in ((-w * .32, 0, w * .32) if big else (-w * .24, w * .24)): window(k, T(x, -d2 / 2 - .01, z1 + 1.0), .58, .8, trim if not big else None)
        for sd in (-1, 1): window(k, T(sd * (w2 / 2 + .01), 0, z1 + 1.0) @ R('Z', sd * pi / 2), .58, .75, None)
        w, d, z1 = w2, d2, z1 + h2
    Hr = w * .62; gable(k, w, d, z1, Hr, rf, wl); (kind == 'sch') or chimney(k, w * .27, d * .1, z1 + Hr * .25, 1.35); (w > 3.6) and window(k, T(0, -d / 2 - .04, z1 + Hr * .36), .5, .6, None, False)
    if kind == 'sch':
        for X in (-1, 1):
            for Y in (-1, 1): k.box(.14, .14, 1.15, dk, T(X * .48, Y * .48 - .2, z1 + Hr - .45), .02, 'b')
        gold = mat('#ffc93a', .3, metal=.6); k.lathe([(.36, 0), (.30, .12), (.20, .34), (.10, .44), (0, .46)], gold, T(0, -.2, z1 + Hr + .05), 16); [tiles(k, 1.5, .95, rf, T(0, -.2, z1 + Hr + .66) @ R('Z', a) @ T(0, -.72, 0) @ R('X', .75)) for a in np.arange(4) * pi / 2]; k.ball(.11, gold, T(0, -.2, z1 + Hr + 1.42), 8); k.lathe([(.46, 0), (.46, .08), (0, .08)], mat('#fffaf0', .9), T(0, -d / 2 - .1, z1 + Hr * .66) @ R('X', pi / 2), 24); k.lathe([(.46, 0), (.53, .05), (.46, .1)], gold, T(0, -d / 2 - .1, z1 + Hr * .66) @ R('X', pi / 2), 24); [k.beam((0, -d / 2 - .2, z1 + Hr * .66), (x, -d / 2 - .2, z1 + Hr * .66 + z), .05, .02, mat('#2b2438', .9), .004) for x, z in ((0, .34), (.22, .06))]
    if kind == 'bak':
        for i in range(9): k.box(w / 9 * .96, 1.0, .05, mat('#fffaf0' if i % 2 else '#f0523c', .95), T((i - 4) * w * .95 / 9, -3.4 / 2 - .5, 2.52) @ R('X', .38), .01)
        br = pbr('bread', 'plaster', '#e39a3c', .8, .8, .8); [k.ball(.34, br, T(x, -d / 2 - .34, z1 + .55) @ Sc(1.25, .7, .8), 14) for x in (-.5, 0, .5)]; k.ball(.5, br, T(0, -d / 2 - .30, z1 + .58) @ Sc(1.7, .6, .7), 14); [k.beam((x - .12, -d / 2 - .66, z1 + .5), (x + .12, -d / 2 - .66, z1 + .82), .07, .05, mat('#fff0c9', .95), .01) for x in (-.4, 0, .4)]
    return k.mesh(kind)
def barrel(c='#a8642e'):
    k = Kit(3); m = wood_(c); ir = mat('#4a5064', .4, metal=.7); n = 12
    for i in range(n): a = i * 2 * pi / n; [k.beam((r0 * cos(a), r0 * sin(a), z0), (r1 * cos(a), r1 * sin(a), z1), .165, .05, m, .012) for r0, z0, r1, z1 in ((.27, 0, .34, .42), (.34, .42, .27, .84))]
    [k.lathe([(r, z), (r + .015, z + .03), (r, z + .07)], ir, None, 20) for r, z in ((.325, .12), (.365, .30), (.365, .50), (.325, .66))]; k.lathe([(.26, .80), (0, .80)], m, None, 12); return k.mesh('barrel')
def crate(c='#c98a4b'):
    k = Kit(4); m = wood_(c)
    for a in np.arange(4) * pi / 2: [k.box(.66, .05, .14, m, R('Z', a) @ T(0, -.33, .10 + .16 * i), .012) for i in range(4)]; k.beam(R('Z', a) @ Vector((-.27, -.365, .08)), R('Z', a) @ Vector((.27, -.365, .58)), .09, .03, m, .008)
    k.box(.6, .6, .5, mat('#5b3a1f', 1.), T(0, 0, .3)); [k.ball(.12, mat(c_, .8), T(.2 * ((i % 3) - 1), .2 * (i // 3 - 1), .62), 8) for i, c_ in enumerate(('#ff4a3d', '#ffc22e', '#ff4a3d', '#8ccb45', '#ff7a2e', '#ff4a3d', '#ffc22e', '#8ccb45', '#ff4a3d'))]; return k.mesh('crate')
def laundry(L_=4.):
    k = Kit(5); m = wood_(DARK); [k.box(.1, .1, 2.1, m, T(sd * L_ / 2, 0, 0), .02, 'b') for sd in (-1, 1)]; f = lambda u: 2.0 - .22 * 4 * u * (1 - u); k.tube([(L_ * (u - .5), 0, f(u)) for u in np.linspace(0, 1, 13)], .015, mat('#f4ecd8', .9), None, 5)
    for i, c in enumerate(('#ffffff', '#ff6f7d', '#4fc3f0', '#ffd15a', '#ffffff', '#54c46a')): u = (i + .7) / 6.4; w, h = .44, .5 + .2 * (i % 2); k.add([(x * w / 2, .05 * sin(x * 4 + i) * (z < 0), z * h) for z in (0, -.5, -1) for x in (-1, -.33, .33, 1)], [(r * 4 + c_, r * 4 + c_ + 1, r * 4 + c_ + 5, r * 4 + c_ + 4) for r in range(2) for c_ in range(3)], mat(c, .95), T(L_ * (u - .5), 0, f(u)), True)
    return k.mesh('laundry')
def signpost(shape='bread'):
    k = Kit(6); m = wood_(DARK); k.box(.12, .12, 2.3, m, None, .02, 'b'); k.beam((0, 0, 2.15), (.9, 0, 2.15), .09, .09, m); k.box(.72, .06, .5, wood_('#e9c48c'), T(.55, 0, 1.75)); [k.box(.02, .02, .18, mat('#3a3f52', .4), T(x, 0, 2.05), .004) for x in (.3, .8)]; k.ball(.17, mat({'bread': '#d9822b', 'book': '#3b7fe0', 'bed': '#ff5f8f'}.get(shape, '#54c46a'), .8), T(.55, -.05, 1.75) @ Sc(1.2, .4, .8), 10); return k.mesh('sign')
def link(L_=5.2, W=3.1, r=.52):
    """one huge chain link, lying along X; rivets on the sides"""
    k = Kit(7); m = metal_(); s = (L_ - W) / 2; P = [(s + (W / 2 - r) * cos(a), (W / 2 - r) * sin(a), 0) for a in np.linspace(-pi / 2, pi / 2, 15)] + [(-s + (W / 2 - r) * cos(a), (W / 2 - r) * sin(a), 0) for a in np.linspace(pi / 2, 3 * pi / 2, 15)]; P.append(P[0]); D = []
    for a, b in zip(P, P[1:]): n = max(1, int((Vector(b) - Vector(a)).length / .45)); D += [tuple(Vector(a).lerp(Vector(b), i / n)) for i in range(n)]
    i = min(range(len(D)), key=lambda i: abs(D[i][0]) + 9 * (D[i][1] < 0)); D = D[i:] + D[:i]; D.append(D[0]); k.tube(D, r, m, None, 22)      # the seam hides under a collar
    for sd in (-1, 1):       # welded collar with rivets
        y = sd * (W / 2 - r); k.lathe([(r + .01, -.42), (r + .09, -.38), (r + .09, .38), (r + .01, .42)], m, T(0, y, 0) @ R('Y', pi / 2), 22); [k.ball(.085, m, T(x, y, 0) @ R('X', a) @ T(0, 0, r + .09), 8) for x in (-.25, .25) for a in np.arange(8) * pi / 4]
    return k.mesh('link')
def person(c1, c2, skin, hair):
    k = Kit(8); s = mat(skin, .9); a, b, h = mat(c1, .9), mat(c2, .9), mat(hair, .9); k.box(.5, .27, .5, a, T(0, 0, .48), .04, 'b'); [k.box(.235, .26, .48, b, T(sd * .125, 0, 0), .03, 'b') for sd in (-1, 1)]; [(k.box(.2, .24, .36, a, T(sd * .37, 0, .62), .03, 'b'), k.box(.19, .22, .15, s, T(sd * .37, 0, .47), .03, 'b')) for sd in (-1, 1)]; k.box(.36, .34, .34, s, T(0, 0, .99), .05, 'b'); k.box(.40, .38, .14, h, T(0, .01, 1.25), .04, 'b'); k.box(.40, .10, .26, h, T(0, .16, 1.06), .03, 'b'); [k.box(.05, .02, .08, mat('#1d1a26', .5), T(sd * .08, -.175, 1.17), .01) for sd in (-1, 1)]; return k.mesh('person')
