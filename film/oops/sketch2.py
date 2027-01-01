"""Better geometry sketch (numba z-buffer, NOT Blender rendering): soft sun shadow, warm lamps, ambient occlusion."""
import numpy as np, bpy, numba as nb; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
@nb.njit(cache=True)
def rast(X, Z, w, h, zb, ib):
    for i in range(len(X)):
        ax, ay, bx, by, cx, cy = X[i, 0, 0], X[i, 0, 1], X[i, 1, 0], X[i, 1, 1], X[i, 2, 0], X[i, 2, 1]; d = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(d) < 1e-9: continue
        x0 = max(0, int(np.floor(min(ax, bx, cx)))); x1 = min(w - 1, int(np.ceil(max(ax, bx, cx)))); y0 = max(0, int(np.floor(min(ay, by, cy)))); y1 = min(h - 1, int(np.ceil(max(ay, by, cy)))); za, z_b, zc = Z[i]
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px, py = x + .5, y + .5; u = ((px - ax) * (cy - ay) - (cx - ax) * (py - ay)) / d; v = ((bx - ax) * (py - ay) - (px - ax) * (by - ay)) / d
                if u < 0 or v < 0 or u + v > 1: continue
                iz = (1 - u - v) * za + u * z_b + v * zc
                if iz > zb[y, x]: zb[y, x] = iz; ib[y, x] = i
MC = {}
def grab():
    dg = bpy.context.evaluated_depsgraph_get(); hid = {o.name for c in bpy.data.collections if c.hide_render for o in c.objects}; V, C, E = [], [], []
    for o in bpy.context.scene.objects:
        if o.type not in ('MESH', 'FONT') or o.name in hid: continue
        dyn = o.type == 'MESH' and o.data.name[:1] == 'm'; k = o.data.name
        if dyn or k not in MC:
            e = o.evaluated_get(dg); m = e.to_mesh(); n = len(m.vertices)
            if not n: e.to_mesh_clear(); continue
            v = np.empty(n * 3, 'f'); m.vertices.foreach_get('co', v); m.calc_loop_triangles(); t = np.empty(len(m.loop_triangles) * 3, 'i'); m.loop_triangles.foreach_get('vertices', t); mi = np.empty(len(t) // 3, 'i'); m.loop_triangles.foreach_get('material_index', mi); col, em = [], []
            for x in m.materials: b = x.node_tree.nodes.get('Principled BSDF'); col.append(tuple(b.inputs['Base Color'].default_value)[:3]); em.append(min(1., b.inputs['Emission Strength'].default_value))
            mi = np.clip(mi, 0, max(0, len(col) - 1)); MC[k] = (v.reshape(-1, 3)[t.reshape(-1, 3)], np.array(col or [[.5] * 3])[mi], np.array(em or [0.])[mi]); e.to_mesh_clear()
        tv, c, em = MC[k]; M = np.array(o.evaluated_get(dg).matrix_world); V.append(tv @ M[:3, :3].T + M[:3, 3]); C.append(c); E.append(em)
    return np.concatenate(V), np.concatenate(C), np.concatenate(E)
def sketch(w, h, tgt, sun=(.45, -.62, .85), suncol=(1., .93, .78), amb=(.44, .50, .60), lamps=(), sky=((.18, .55, .95), (.75, .92, 1.)), ss=2, R=7.):
    w, h = w * ss, h * ss; V, C, E = grab(); dg = bpy.context.evaluated_depsgraph_get(); cam = bpy.context.scene.camera.evaluated_get(dg); CW = np.array(cam.matrix_world); P = np.array(cam.calc_matrix_camera(dg, x=w, y=h)); VP = P @ np.linalg.inv(CW); cp = CW[:3, 3]; q = np.concatenate([V, np.ones((*V.shape[:2], 1))], 2) @ VP.T; ok = (q[..., 3] > .05).all(1); V, C, E, q = V[ok], C[ok], E[ok], q[ok]; W = q[..., 3]; X = np.stack([(q[..., 0] / W + 1) * w / 2, (1 - q[..., 1] / W) * h / 2], 2); zb = np.zeros((h, w)); ib = np.full((h, w), -1); rast(X, 1 / W, w, h, zb, ib)
    N = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); N /= np.maximum(1e-12, np.linalg.norm(N, axis=1, keepdims=True)); N *= np.sign(((cp - V[:, 0]) * N).sum(1))[:, None]; hit = ib >= 0; d = 1 / np.maximum(zb, 1e-6); xs = ((np.arange(w) + .5) / w * 2 - 1)[None]; ys = (1 - (np.arange(h) + .5) / h * 2)[:, None]; cv = np.stack([(xs / P[0, 0]) * d, (ys / P[1, 1]) * d, -d], 2); pos = cv @ CW[:3, :3].T + cp; n = N[ib]; a = C[ib]; em = E[ib]
    L = np.array(sun) / np.linalg.norm(sun); light = np.ones((h, w, 3)) * amb * (.72 + .28 * n[..., 2:3])
    if sum(suncol) > 0:
        up = np.array([0, 0, 1.]); r = np.cross(up, L); r /= np.linalg.norm(r); u = np.cross(L, r); S = 1100; f = lambda p: ((p - tgt) @ r / R * S / 2 + S / 2, (p - tgt) @ u / R * S / 2 + S / 2, (p - tgt) @ L); sx, sy, sz = f(V); sb = np.full((S, S), -1e9); si = np.full((S, S), -1); rast(np.stack([sx, sy], 2), sz, S, S, sb, si); x, y, z = f(pos + n * .02); lit = np.zeros((h, w))
        for ox, oy in ((0, 0), (2, 1), (-1, 2), (-2, -1), (1, -2)): i, j = np.clip(x + ox, 0, S - 1).astype(int), np.clip(y + oy, 0, S - 1).astype(int); lit += (z > sb[j, i] - .05) / 5
        light += (np.maximum(0, n @ L) * lit)[..., None] * np.array(suncol) * .95
    for lp, lc, g in lamps: v = np.array(lp) - pos; D = np.linalg.norm(v, axis=2, keepdims=True); light += np.maximum(0, (n * v / D).sum(2, keepdims=True) * .75 + .25) * np.array(lc) * g / (.35 + D ** 2)
    ld = np.where(hit, d, 60.); ao = sum((lambda q: np.clip(q / (.10 + .02 * ld), 0, 1) * np.exp(-(np.maximum(0, q - .15) / .22) ** 2))(ld - gf(ld, s * ss)) for s in (3, 7)) / 2.6; col = a * light * (1 - .62 * ao)[..., None]; col = np.where(em[..., None] > 0, np.maximum(col, np.array(a) * (.35 + em[..., None] * .9)), col); g = np.linspace(0, 1, h)[:, None, None]; bg = np.array(sky[0]) * (1 - g) + np.array(sky[1]) * g; im = np.where(hit[..., None], col, bg ** 2.2 if max(sky[1]) <= 1 else bg); im = im.reshape(h // ss, ss, w // ss, ss, 3).mean((1, 3)); gl = np.maximum(0, im - .80); im = im + .55 * np.stack([gf(gl[..., i], 7) for i in range(3)], 2) * 1.6; im = im / (1 + .18 * im) * 1.12
    yy, xx = np.mgrid[-1:1:im.shape[0] * 1j, -1:1:im.shape[1] * 1j]; im *= (1 - .16 * np.clip(xx ** 2 + yy ** 2 - .55, 0, 2))[..., None]; return Image.fromarray((np.clip(im, 0, 1) ** (1 / 2.2) * 255).astype('u1'))
