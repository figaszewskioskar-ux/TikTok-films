"""Small own path tracer (numba): sun, sky light, bounced light, gloss, depth of field.  For covers and look tests, not for films."""
import numpy as np, bpy, math, numba as nb; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
KIND = (('cob', 1), ('#8fd672', 2), ('grass', 2), ('roof', 3), ('puff', 4))
def grab():
    dg = bpy.context.evaluated_depsgraph_get(); hid = {o.name for c in bpy.data.collections if c.hide_render for o in c.objects}; A = [[], [], [], [], [], []]; MC = {}
    for o in bpy.context.scene.objects:
        if o.type not in ('MESH', 'FONT') or o.name in hid: continue
        k = o.data.name; e = o.evaluated_get(dg)
        if any(x and x.name.startswith('cloud') for x in o.data.materials): continue
        if k not in MC:
            m = e.to_mesh(); m.calc_loop_triangles(); nt = len(m.loop_triangles)
            if not nt: MC[k] = None; continue
            v = np.empty(len(m.vertices) * 3, 'f'); m.vertices.foreach_get('co', v); t = np.empty(nt * 3, 'i'); m.loop_triangles.foreach_get('vertices', t); l = np.empty(nt * 3, 'i'); m.loop_triangles.foreach_get('loops', l); cn = np.empty(len(m.loops) * 3, 'f'); m.corner_normals.foreach_get('vector', cn); mi = np.empty(nt, 'i'); m.loop_triangles.foreach_get('material_index', mi); P = []
            for x in m.materials: b = x.node_tree.nodes.get('Principled BSDF'); P.append((*tuple(b.inputs['Base Color'].default_value)[:3], b.inputs['Emission Strength'].default_value, b.inputs['Roughness'].default_value, next((n for s, n in KIND if s in x.name), 0)))
            P = np.array(P or [[.5, .5, .5, 0, .8, 0]], 'f')[np.clip(mi, 0, max(0, len(P) - 1))]; MC[k] = (v.reshape(-1, 3)[t].reshape(-1, 3, 3), cn.reshape(-1, 3)[l].reshape(-1, 3, 3), P); e.to_mesh_clear()
        if MC[k] is None: continue
        v, n, P = MC[k]; M = np.array(e.matrix_world); N = n @ np.linalg.inv(M[:3, :3] + np.eye(3) * 1e-9); A[0].append(v @ M[:3, :3].T + M[:3, 3]); A[1].append(N / np.maximum(1e-9, np.linalg.norm(N, axis=2, keepdims=True))); A[2].append(P)
    return [np.concatenate(x).astype('f4') for x in A[:3]]
@nb.njit(cache=True)
def build(lo, hi):
    n = len(lo); I = np.arange(n); BL = np.zeros((2 * n, 3), np.float32); BH = np.zeros((2 * n, 3), np.float32); L = np.zeros(2 * n, np.int32); C = np.zeros(2 * n, np.int32); st = [(0, 0, n)]; nn = 1; ce = (lo + hi) * .5; NB = 16
    while st:
        k, a, b = st.pop(); cl = np.full(3, 1e9); ch = np.full(3, -1e9); BL[k] = 1e9; BH[k] = -1e9
        for q in range(a, b):
            i = I[q]
            for d in range(3): BL[k, d] = min(BL[k, d], lo[i, d]); BH[k, d] = max(BH[k, d], hi[i, d]); cl[d] = min(cl[d], ce[i, d]); ch[d] = max(ch[d], ce[i, d])
        d = int(np.argmax(ch - cl)); m = b - a
        if m <= 3 or ch[d] - cl[d] < 1e-7:
            if m <= 8: L[k] = a; C[k] = m; continue
            mid = (a + b) // 2
        else:
            ct = np.zeros(NB); bl = np.full((NB, 3), 1e9); bh = np.full((NB, 3), -1e9); s = NB / (ch[d] - cl[d]) * .9999
            for q in range(a, b):
                i = I[q]; g = int((ce[i, d] - cl[d]) * s); ct[g] += 1
                for e in range(3): bl[g, e] = min(bl[g, e], lo[i, e]); bh[g, e] = max(bh[g, e], hi[i, e])
            best = 1e30; bi = NB // 2; ra = np.zeros(NB); l = np.full(3, 1e9); h = np.full(3, -1e9); c = 0.
            for g in range(NB - 1, 0, -1):
                for e in range(3): l[e] = min(l[e], bl[g, e]); h[e] = max(h[e], bh[g, e])
                c += ct[g]; x = np.maximum(h - l, 0); ra[g] = c * (x[0] * x[1] + x[1] * x[2] + x[0] * x[2]) if c else 0
            l[:] = 1e9; h[:] = -1e9; c = 0.
            for g in range(NB - 1):
                for e in range(3): l[e] = min(l[e], bl[g, e]); h[e] = max(h[e], bh[g, e])
                c += ct[g]
                if c == 0 or c == m: continue
                x = np.maximum(h - l, 0); co = c * (x[0] * x[1] + x[1] * x[2] + x[0] * x[2]) + ra[g + 1]
                if co < best: best = co; bi = g
            i, j = a, b - 1
            while i <= j:
                if int((ce[I[i], d] - cl[d]) * s) <= bi: i += 1
                else: I[i], I[j] = I[j], I[i]; j -= 1
            mid = i
            if mid == a or mid == b: mid = (a + b) // 2
        L[k] = nn; st.append((nn, a, mid)); st.append((nn + 1, mid, b)); nn += 2
    return I, BL[:nn], BH[:nn], L[:nn], C[:nn]
J = dict(cache=True, fastmath=True)
@nb.njit(**J)
def box(o, v, l, h, tm):
    a = 0.; b = tm
    for d in range(3):
        x = (l[d] - o[d]) * v[d]; y = (h[d] - o[d]) * v[d]
        if x > y: x, y = y, x
        if x > a: a = x
        if y < b: b = y
    return a if a <= b else 1e30
@nb.njit(**J)
def hit(o, d, tm, any_, V, BL, BH, L, C, out):
    v = np.empty(3)
    for i in range(3): v[i] = 1 / d[i] if abs(d[i]) > 1e-12 else 1e12
    st = np.empty(64, np.int32); sp = 1; st[0] = 0; r = -1
    while sp:
        sp -= 1; k = st[sp]
        if box(o, v, BL[k], BH[k], tm) >= tm: continue
        if C[k]:
            for i in range(L[k], L[k] + C[k]):
                p = V[i]; e0 = p[1, 0] - p[0, 0]; e1 = p[1, 1] - p[0, 1]; e2 = p[1, 2] - p[0, 2]; f0 = p[2, 0] - p[0, 0]; f1 = p[2, 1] - p[0, 1]; f2 = p[2, 2] - p[0, 2]; h0 = d[1] * f2 - d[2] * f1; h1 = d[2] * f0 - d[0] * f2; h2 = d[0] * f1 - d[1] * f0; a = e0 * h0 + e1 * h1 + e2 * h2
                if abs(a) < 1e-13: continue
                a = 1 / a; s0 = o[0] - p[0, 0]; s1 = o[1] - p[0, 1]; s2 = o[2] - p[0, 2]; u = a * (s0 * h0 + s1 * h1 + s2 * h2)
                if u < 0 or u > 1: continue
                q0 = s1 * e2 - s2 * e1; q1 = s2 * e0 - s0 * e2; q2 = s0 * e1 - s1 * e0; w = a * (d[0] * q0 + d[1] * q1 + d[2] * q2)
                if w < 0 or u + w > 1: continue
                t = a * (f0 * q0 + f1 * q1 + f2 * q2)
                if 1e-4 < t < tm:
                    tm = t; r = i; out[0] = t; out[1] = u; out[2] = w
                    if any_: return r
        else:
            a, b = L[k], L[k] + 1; x = box(o, v, BL[a], BH[a], tm); y = box(o, v, BL[b], BH[b], tm)
            if x > y: a, b = b, a; x, y = y, x
            if y < tm: st[sp] = b; sp += 1
            if x < tm: st[sp] = a; sp += 1
    return r
@nb.njit(**J)
def h1(x, y): s = math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - math.floor(s)
@nb.njit(**J)
def noise(x, y):
    i, j = math.floor(x), math.floor(y); u, v = x - i, y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return (h1(i, j) * (1 - u) + h1(i + 1, j) * u) * (1 - v) + (h1(i, j + 1) * (1 - u) + h1(i + 1, j + 1) * u) * v
@nb.njit(**J)
def cob(x, y):      # uneven paving stones: returns edge distance, stone id
    i, j = math.floor(x), math.floor(y); a = b = 9.; c = 0.
    for p in range(-1, 2):
        for q in range(-1, 2):
            u = i + p + .5 + .62 * (h1(i + p, j + q) - .5); v = j + q + .5 + .62 * (h1(i + p + 57, j + q + 13) - .5); d = math.sqrt((x - u) ** 2 + (y - v) ** 2)
            if d < a: b = a; a = d; c = h1(i + p + 9, j + q + 31)
            elif d < b: b = d
    return b - a, c
@nb.njit(**J)
def sky(d, sun, top, hor):
    k = max(0., d[2]) ** .55; g = hor * (1 - k) + top * k; c = d[0] * sun[0] + d[1] * sun[1] + d[2] * sun[2]; return g + np.array([1., .8, .5]) * (.35 * max(0., c) ** 24)
@nb.njit(**J)
def unit(v): return v / math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2)
@nb.njit(**J)
def around(n, k):   # cosine-power lobe
    z = n if abs(n[2]) < .9 else n; a = np.array([0., 0., 1.]) if abs(n[2]) < .9 else np.array([1., 0., 0.]); t = unit(np.cross(a, n)); b = np.cross(n, t); u, p = np.random.random(), np.random.random() * 2 * math.pi; c = u ** (1 / (k + 1)); s = math.sqrt(1 - c * c); return t * (s * math.cos(p)) + b * (s * math.sin(p)) + n * c
@nb.njit(parallel=True, **J)
def trace(w, h, y0, y1, spp, cp, CR, CU, CF, tx, ty, ap, fo, V, N, P, BL, BH, L, C, sun, sunc, top, hor, amb, lamps, bounces, seed, bg, aov):
    im = np.zeros((y1 - y0, w, 3))
    for y in nb.prange(y0, y1):
        np.random.seed(seed + y * 7919); out = np.zeros(3); o2 = np.zeros(3)
        for x in range(w):
            acc = np.zeros(3)
            for s in range(spp):
                fx = np.random.random() + np.random.random() - .5; fy = np.random.random() + np.random.random() - .5; d = CF + CR * (((x + fx) / w * 2 - 1) * tx) + CU * ((1 - (y + fy) / h * 2) * ty); r = ap * math.sqrt(np.random.random()); a = np.random.random() * 2 * math.pi; lo = CR * (r * math.cos(a)) + CU * (r * math.sin(a)); o = cp + lo; d = unit(d * fo - lo); T = np.ones(3); col = np.zeros(3)
                for b in range(bounces + 1):
                    i = hit(o, d, 1e9, False, V, BL, BH, L, C, out)
                    if i < 0: col += T * sky(d, sun, top, hor) * (bg if b == 0 else amb); break
                    t, u, v = out[0], out[1], out[2]; p = o + d * t; n = np.empty(3); g = np.cross((V[i, 1] - V[i, 0]).astype(np.float64), (V[i, 2] - V[i, 0]).astype(np.float64)); g = unit(g)
                    for e in range(3): n[e] = N[i, 0, e] * (1 - u - v) + N[i, 1, e] * u + N[i, 2, e] * v
                    n = unit(n)
                    if g[0] * d[0] + g[1] * d[1] + g[2] * d[2] > 0: g = -g
                    if n[0] * g[0] + n[1] * g[1] + n[2] * g[2] < 0: n = -n
                    al = np.array([float(P[i, 0]), float(P[i, 1]), float(P[i, 2])]); ro = P[i, 4]; kd = int(P[i, 5]); z = noise(p[0] * 9 + p[2] * 7, p[1] * 9 + p[2] * 5)
                    if kd == 1:
                        e, c = cob(p[0] * 1.55, p[1] * 1.55); m = min(1., max(0., (e - .05) / .07)); al = (np.array([.60, .44, .30]) * (.72 + .42 * c) + np.array([.0, .03, .07]) * c) * (.88 + .2 * z) * m + np.array([.20, .13, .09]) * (1 - m); ro = .55
                        if .04 < e < .22: E1, _ = cob(p[0] * 1.55 + .02, p[1] * 1.55); E2, _ = cob(p[0] * 1.55, p[1] * 1.55 + .02); q = (.22 - e) / .18; n = unit(np.array([-(E1 - e) * 16 * q, -(E2 - e) * 16 * q, 1.]))
                    elif kd == 2: z2 = noise(p[0] * 2.2, p[1] * 2.2); al = np.array([.13, .40, .05]) * (.65 + .5 * z2 + .3 * z)
                    elif kd == 4: pass
                    else: al = al * (.95 + .10 * z)
                    if aov == 1: col += al + (.5 if P[i, 3] > 0 else 0.); break
                    if aov == 2: col += n * .5 + .5; break
                    if P[i, 3] > 0 and kd != 4: col += T * al * min(4., P[i, 3] * 1.6) * (1. if b == 0 else .6)
                    c = -(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]); F = .04 + .5 * (1 - min(1., max(0., c))) ** 5; F *= max(0., 1.15 - ro); q = p + g * 1e-3
                    if np.random.random() < F: d = around(unit(d + n * (2 * c)), 2 / max(.02, ro * ro * .5) ** 1.0); o = q; continue
                    T = T * al; sd = around(sun, 900.); c = n[0] * sd[0] + n[1] * sd[1] + n[2] * sd[2]
                    if c > 0 and sunc[0] > 0 and hit(q, sd, 1e9, True, V, BL, BH, L, C, o2) < 0: col += T * sunc * c
                    if kd == 4: col += T * np.array([.95, 1.15, 1.5]) * (1.0 + .2 * n[2]); break
                    for j in range(len(lamps)):
                        lp = lamps[j, :3] + around(np.array([0., 0., 1.]), .0) * lamps[j, 6] - q; D = math.sqrt(lp[0] ** 2 + lp[1] ** 2 + lp[2] ** 2); lp /= D; c = n[0] * lp[0] + n[1] * lp[1] + n[2] * lp[2]
                        if c > 0 and hit(q, lp, D, True, V, BL, BH, L, C, o2) < 0: col += T * lamps[j, 3:6] * (c / (.3 + D * D))
                    d = around(n, 1.); o = q
                    if d[0] * g[0] + d[1] * g[1] + d[2] * g[2] <= 0: break
                for e in range(3): acc[e] += min(3.5, col[e])
            im[y - y0, x] = acc / spp
    return im
def render(w, h, spp=48, ap=.02, focus=None, sun=(-.55, -.62, .62), sunc=(4.2, 3.35, 2.35), top=(.07, .27, .78), hor=(.50, .76, 1.), amb=.95, lamps=(), bounces=3, ex=1., seed=1, bg=1., aov=0):
    V, N, P = grab(); c = bpy.context.scene.camera; M = np.array(c.matrix_world); ok = ((V - M[:3, 3].astype('f4')) @ -M[:3, 2].astype('f4')).max(1) > -1.; V, N, P = V[ok], N[ok], P[ok]; I, BL, BH, L, C = build(V.min(1), V.max(1)); V, N, P = V[I].astype("f8"), N[I].astype("f8"), P[I].astype("f8"); c = bpy.context.scene.camera; M = np.array(c.matrix_world); ty = 12 / c.data.lens; A = lambda x: np.array(x, float); cp = M[:3, 3].copy(); s = A(sun); s /= np.linalg.norm(s); lm = A(lamps).reshape(-1, 7)
    im = trace(w, h, 0, h, spp, cp, M[:3, 0].copy(), M[:3, 1].copy(), -M[:3, 2].copy(), ty * w / h, ty, ap, focus or 4., V, N, P, BL, BH, L, C, s, A(sunc), A(top), A(hor), amb, lm, bounces, seed, bg, aov); return im * ex
@nb.njit(parallel=True, **J)
def joint(I, A, N, L, r, st, sc):
    h, w = L.shape; O = np.zeros_like(I)
    for y in nb.prange(h):
        for x in range(w):
            c = np.zeros(3); W = 0.
            for j in range(-r, r + 1):
                for i in range(-r, r + 1):
                    yy, xx = y + j * st, x + i * st
                    if yy < 0 or xx < 0 or yy >= h or xx >= w: continue
                    d = 0.
                    for e in range(3): d += 260 * (A[y, x, e] - A[yy, xx, e]) ** 2 + 55 * (N[y, x, e] - N[yy, xx, e]) ** 2
                    d += sc * (L[y, x] - L[yy, xx]) ** 2 / (.03 + L[y, x] ** 2) + .10 * (i * i + j * j); k = math.exp(-d); W += k
                    for e in range(3): c[e] += k * I[yy, xx, e]
            O[y, x] = c / W
    return O
def clean(im, w, h, **q):
    """feature-guided denoiser (albedo + normals)"""
    for k in ('ex', 'seed'): q.pop(k, None)
    A = render(w, h, 24, aov=1, seed=77, **q); N = render(w, h, 24, aov=2, seed=78, **q); D = np.maximum(A, .03); I = im / D
    for st, sc in ((1, 1.5), (2, 3.), (4, 6.)): L = gf(I.mean(2), 1.2); I = joint(I, A, N, L, 3, st, sc)
    return I * D
def finish(im, bloom=.12, sat=1.04, con=1.6, film=1.):
    k = im.shape[0] / 1920; b = np.maximum(0, im - .95); im = im + bloom * sum(np.stack([gf(b[..., i], s * k) for i in range(3)], 2) for s in (8, 30, 80)); x = im * .82; x = np.where(x > .6, .6 + .4 * (1 - np.exp(-(x - .6) / .4)), x); l = (x @ np.array([.3, .59, .11]))[..., None]; x = np.clip(l + (x - l) * sat, 0, 1) ** (1 / 2.2); x = x + con * .10 * (x - .5) * (1 - np.abs(2 * x - 1)); h, w = x.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; d = ((xx / w - .5) ** 2 * 1.1 + (yy / h - .5) ** 2) * 2; g = np.array([1.03, 1.0, .93]); x = x * (1 - film * .30 * d[..., None] ** 1.4) * (1 + film * (g - 1)) + film * .006 * np.random.default_rng(3).normal(size=(h, w, 1)); return Image.fromarray((np.clip(x, 0, 1) * 255 + .5).astype('u1'))
