"""Same picture, far less work for the graphics card.  Once per shot: objects that can neither be seen nor throw a shadow into the picture are
switched off; meshes whose triangles would be smaller than a pixel or two get a lighter copy; far lanterns go out; no see-through shadows.
SZYBKO=0 switches everything off (for comparison)."""
import os, math, time, bpy, numpy as np
from mathutils import Vector
from .core import CUT, ZERO
FAR = 14; ON = os.environ.get('SZYBKO', '1') != '0'; DENS = float(os.environ.get('GESTOSC', .08)); CLOUD = .012; LEV = (.5, .25, .12, .05, .02, .008); MIN = 300
# (collapsing far houses to ~1000 triangles was tried: beams vanish, roofs and decks get holes, 3.1/255 - rejected)
S = {}; LOD = {}
def tris(m): return len(m.loops) - 2 * len(m.polygons)
def lod(m, k):
    """k-th lighter copy of a mesh (made when first needed, from the previous one)"""
    if k == -1: return m
    q = (m.name, k)
    if q not in LOD:
        if k in (-2, -3): from .kit import KITS; LOD[q] = KITS[m['kit']].low(k == -3)
        else:
            from . import cache; ck = f"{m.get('id') or m.name}_{k}_{tris(m)}"; n = cache.get(ck, f'{m.name}_l{k}', list(m.materials))
            if n is None:
                a = lod(m, k - 1) if tris(m) * LEV[k] > MIN and k else m; goal = LEV[k] * tris(m); o = S['tmp']; o.data = a; d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1., goal / max(1, tris(a))); d.use_collapse_triangulate = True
                vl = S['sc'].view_layers[0]; vl.update(); g = vl.depsgraph; n = bpy.data.meshes.new_from_object(o.evaluated_get(g), preserve_all_data_layers=True, depsgraph=g); n.name = f'{m.name}_l{k}'; o.modifiers.clear(); o.data = S['nil']; cache.put(ck, n)
            LOD[q] = n
    return LOD[q]
def whose(m):
    """all objects that show this mesh, also when a lighter copy of it is in use right now"""
    return [o for o, q in zip(S['O'], S['mesh']) if q == m] if S.get('O') else [o for o in bpy.data.objects if o.data == m]
def realize():
    """hanging towns are copies of whole collections: give every copy its own objects (same meshes), so that each one can be judged by its own distance"""
    from . import places as pl; W = {o.name: c for c in bpy.data.collections for o in c.objects}; SW = {q[0].name: q for q in pl.SWAY}; FO = {q[0].name: q for q in pl.FOLK}
    for p in [o for o in bpy.data.objects if o.instance_type == 'COLLECTION' and o.instance_collection]:
        C = list(p.instance_collection.objects); N = {}
        for o in C: n = N[o.name] = o.copy(); W[p.name].objects.link(n)
        for o in C:
            n = N[o.name]; M = o.matrix_parent_inverse.copy()
            if o.parent and o.parent.name in N: n.parent = N[o.parent.name]; n.matrix_parent_inverse = M
            else: n.parent = p
            if o.name in SW: pl.SWAY.append((n, *SW[o.name][1:]))
            if o.name in FO: pl.FOLK.append((n, *FO[o.name][1:]))
        p.instance_type = 'NONE'
    bpy.context.view_layer.update()
def start(st):
    realize()
    S['nil'] = bpy.data.meshes.new('nil'); t = S['tmp'] = bpy.data.objects.new('lod_tmp', S['nil']); c_ = S['sc'] = bpy.data.scenes.new('lod'); c_.collection.objects.link(t)      # a scene of its own: quick to update
    O = S['O'] = [o for o in bpy.data.objects if o.type == 'MESH' and o is not t and o.data and len(o.data.polygons)]; S['all'] = {o.name: i for i, o in enumerate(bpy.data.objects)}; S['n'] = len(bpy.data.objects); S['ix'] = np.array([S['all'][o.name] for o in O]); B = {}
    for o in O:
        if o.data.name not in B: v = np.empty(len(o.data.vertices) * 3, 'f'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a, b = v.min(0), v.max(0); c = (a + b) / 2; B[o.data.name] = (*c, float(np.sqrt(((v - c) ** 2).sum(1).max())), tris(o.data))
    S['loc'] = np.array([B[o.data.name] for o in O], 'f8'); S['mesh'] = [o.data for o in O]; S['one'] = np.array([len(o.data.materials) <= 1 for o in O]); S['mod'] = np.array([bool(o.modifiers) or o.data.shape_keys is not None for o in O]); S['L'] = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'POINT']; W = {o.name: c for c in bpy.data.collections for o in c.objects}; cs = S['cols'] = list({c.name: c for c in W.values()}.values()); ci = {c.name: i for i, c in enumerate(cs)}; S['ci'] = np.array([ci[W[o.name].name] if o.name in W else len(cs) for o in O])
    S['off'] = set(); S['lod'] = {}; S['lit'] = []; S['nm'] = [o.name for o in O]
    for m in bpy.data.materials: m.use_transparent_shadow = False
    for o in O:
        if o.data.name.split('.')[0] == 'cl': o.visible_shadow = False      # clouds are soft and bright anyway: their shadows cost a lot and are hardly seen
    S['sh'] = np.array([o.visible_shadow for o in O])
def world():
    a = np.empty(S['n'] * 16, 'f'); bpy.data.objects.foreach_get('matrix_world', a); M = a.reshape(-1, 4, 4)[S['ix']].transpose(0, 2, 1).astype('f8'); c = S['loc']; p = np.einsum('nij,nj->ni', M[:, :3, :3], c[:, :3]) + M[:, :3, 3]; k = np.sqrt((M[:, :3, :3] ** 2).sum(1)).max(1); return p, k * c[:, 3]
def view():
    s = bpy.context.scene; c = s.camera; M = np.array(c.matrix_world.normalized().inverted()); d = c.data; f = d.lens / d.sensor_height * s.render.resolution_y * s.render.resolution_percentage / 100; return M, f, .5 * s.render.resolution_x * s.render.resolution_percentage / 100 / f, .5 * s.render.resolution_y * s.render.resolution_percentage / 100 / f
def seen(V, p, r):
    """spheres against the camera pyramid; returns inside?, distance to the nearest point"""
    M, f, ax, ay = V; q = p @ M[:3, :3].T + M[:3, 3]; z = -q[:, 2]; e = lambda u, a: (np.abs(u) - z * a) / math.hypot(1, a) < r; return (z > -r) & e(q[:, 0], ax * 1.03) & e(q[:, 1], ay * 1.03), np.maximum(np.sqrt((q ** 2).sum(1)) - r, .3)
def undo():
    """before a new shot: only the lanterns; objects and light meshes are changed later, and only where the new shot differs"""
    for l in S.get('lit', ()): l.hide_render = False
    S['lit'] = []
LODS = True
def shot(st, run, L):
    """run(t) poses everything at time t of the shot; called once at its start"""
    if not ON: return
    if not S.get('O'): start(st)
    t0 = time.time(); T_ = [t0]; nl = len(LOD); O = S['O']; n = len(O); F = []; HID = np.zeros(n, bool); NEV = ~HID; P = []; sun = None
    for u in ((0., .5, 1.) if L < 2.5 else (0., .2, .4, .6, .8, 1.)):
        run(max(0., min(L - .001, L * u))); bpy.context.view_layer.update(); p, r = world(); P.append((p, r)); F.append(view()); h = np.empty(S['n'], bool); bpy.data.objects.foreach_get('hide_render', h); h = h[S['ix']]; h[list(S['off'])] = [CUT[S['nm'][i]] for i in S['off']]; zz = np.array([ZERO.get(k, False) for k in S['nm']]); HID |= h | zz; ch = np.array([c.hide_render for c in S['cols']] + [False])[S['ci']]; HID |= ch; NEV &= h | zz | ch; T_.append(time.time())
    sl = st.sky.l; sun = np.array(sl.matrix_world.to_3x3() @ Vector((0, 0, -1))); spot = getattr(st, 'spot', None); spot = np.array(spot.location) if spot and not spot.hide_render else None
    mv = np.max([np.sqrt(((p - P[0][0]) ** 2).sum(1)) for p, _ in P], 0) + np.max([np.abs(r - P[0][1]) for _, r in P], 0); cam = max(np.sqrt(((F[i + 1][0] - F[i][0]) ** 2).sum()) for i in range(len(F) - 1)); pad = np.where(mv > 1e-3, 1.5, 0) + .15
    keep = np.zeros(n, bool); dist = np.full(n, 1e9); hero = [np.array(st.c['milo'].root.matrix_world.translation)] if 'milo' in st.on else []
    for V, (p, r) in zip(F, P):
        a, d = seen(V, p, r + pad); keep |= a; dist = np.where(a, np.minimum(dist, d), dist); C = np.array(bpy.context.scene.camera.matrix_world.translation)
    see = keep.copy(); near = np.zeros(n, bool)
    for p, r in P[::len(P) // 2]:
        for h in hero: near |= np.sqrt(((p - h) ** 2).sum(1)) - r < 7
    keep |= near; dist = np.where(near, np.minimum(dist, 3.), dist)
    for V, (p, r) in list(zip(F, P))[::len(P) // 2]:      # shadows thrown into the picture
        I = np.nonzero(~see & ~HID & S['sh'])[0]
        for src in [sun] + ([spot] if spot is not None else []):
            d = np.broadcast_to(src, (len(I), 3)) if src is sun else (lambda q: q / np.linalg.norm(q, axis=1)[:, None])(p[I] - src)
            for k in np.arange(0, 160, 2.5): a, e = seen(V, p[I] + d * k, r[I] + pad[I] + 1.3); keep[I] |= a; dist[I] = np.where(a, np.minimum(dist[I], e), dist[I])
    so = keep & ~see & ~near      # only its shadow is in the picture: as fine as the object would be half as far away
    for V, (p, r) in list(zip(F, P))[:1]: q = p @ V[0][:3, :3].T + V[0][:3, 3]; dist = np.where(so, np.maximum(dist, .5 * (np.sqrt((q ** 2).sum(1)) - r)), dist)
    use = {}      # only meshes that matter
    for i in np.nonzero(~HID & keep)[0]: m = S['mesh'][i].name; use[m] = use.get(m, 0) + S['loc'][i, 4]
    vis = ~HID; off = set(np.nonzero(vis & ~keep)[0].tolist()); fpx = max(v[1] for v in F); R = np.max([r for _, r in P], 0) / dist * fpx; want = DENS * math.pi * np.minimum(R, 4000) ** 2; T = S['loc'][:, 4]; LO = []; b = a = 0; BY = {}
    for i in np.nonzero(vis & keep)[0]:
        b += T[i]; x = T[i]
        m = S['mesh'][i]
        if not S['mod'][i] and 'kit' in m:      # houses, people, carts: rounded edges smaller than a pixel -> plain edges
            if .022 * R[i] / S['loc'][i, 3] < .65 or (not see[i] and not near[i]): u_ = R[i] / S['loc'][i, 3]; LO.append((i, m, -3 if u_ < FAR else -2)); x = tris(lod(m, LO[-1][2])) if LODS else x
        elif T[i] > MIN and not S['mod'][i] and S['one'][i] and use[m.name] > 15000:      # clouds, rocks, leaves, chains: one smooth material
            w_ = (want[i] if see[i] or near[i] else want[i] * .1) * (CLOUD / DENS if m.name.startswith('cl') else 1); k = next((k for k in range(len(LEV) - 1, -1, -1) if T[i] * LEV[k] >= max(w_, min(MIN if T[i] < 20000 else 700 if m.name.startswith('cl') else 1700, T[i] * .5))), -1)
            if k >= 0: LO.append((i, m, k)); x = T[i] * LEV[k]
        a += x; BY[S['mesh'][i].name.split('.')[0]] = BY.get(S['mesh'][i].name.split('.')[0], 0) + x
    T_.append(time.time()); run(0.); old = S['off']; off |= {i for i in old if ch[i]}      # the place is away anyway: no need to touch its objects
    for i in old - off: O[i].hide_render = CUT.pop(S['nm'][i])
    for i in off - old: CUT[S['nm'][i]] = O[i].hide_render; O[i].hide_render = True
    if not LODS: LO = []      # a light scene (from ep04 on): hiding what is off screen is enough
    S['off'] = off; now = {i: lod(m, k) for i, m, k in LO}; was = S['lod']
    for i in was.keys() - now.keys():
        if vis[i] and keep[i] or HID[i] and not NEV[i]: O[i].data = S['mesh'][i]
        else: now[i] = was[i]      # not in this picture: leave it as it is
    for i, q in now.items():
        if was.get(i) is not q: O[i].data = q
    S['lod'] = now; T_.append(time.time())
    lit = [l for l in S['L'] if not l.hide_render and not any(seen(V, np.array([l.matrix_world.translation]), np.array([12.]))[0][0] for V in F)]
    for l in lit: l.hide_render = True
    S['lit'] = lit
    if os.environ.get('SZCZEGOLY'): print([(k, round(v / 1e6, 2)) for k, v in sorted(BY.items(), key=lambda q: -q[1])[:9]], 'tylko cien', round(sum(T[i] for i in np.nonzero(vis & keep & ~see & ~near)[0]) / 1e6, 2), 'blisko', round(sum(T[i] for i in np.nonzero(vis & near)[0]) / 1e6, 2), 'dist med', np.median(dist[vis & keep]))
    print(f"\n  ujecie {getattr(st, 'sid', '')}: trojkaty {T[vis].sum() / 1e6:.1f} -> {a / 1e6:.2f} mln, obiekty {int(vis.sum())} -> {int((vis & keep).sum())}, nowe lekkie siatki {len(LOD) - nl}, przygotowanie {time.time() - t0:.1f} s [{' '.join(f'{y - x:.1f}' for x, y in zip(T_, T_[1:]))}]", flush=True)
