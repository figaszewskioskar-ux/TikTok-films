"""Kot siedzący: jedna gładka bryła (bez doklejanych kul) i prawdziwe futro."""
from baza import *
def _bryla(cz, vox=.0055, gl=10):
    """scala bryły w jedną powierzchnię; cz = [(środek, promienie, obrót) | ('r', punkty, promienie)]"""
    OB = []
    for c in cz:
        if c[0] == 'r': OB.append(rura('t', krzywa(c[1], 16), np.interp(np.linspace(0, 1, 16), np.linspace(0, 1, len(c[2])), c[2]), m_zwykly('#888888'), 16))
        else: o = kula('t', 1, m_zwykly('#888888'), None, c[0], c[1], 24); o.rotation_euler = c[2] if len(c) > 2 else (0, 0, 0); OB.append(o)
    bpy.context.view_layer.update(); V_, F_ = [], []; n = 0
    for o in OB:
        m = o.data; v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]; V_.append(v); F_ += [tuple(i + n for i in p.vertices) for p in m.polygons]; n += len(v); bpy.data.objects.remove(o)
    o = siatka('kot', np.vstack(V_), F_, m_zwykly('#888888')); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; k = o.modifiers.new('s', 'SMOOTH'); k.iterations = gl; k.factor = .5; bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3).copy(); F = [tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); return v, F
_K = {}
def kot(x, y, z=0., rot=0., kol='#c9803c', s=1., ile=70000, glowa=0.):
    if not _K:
        A = [((0, .045, .085), (.092, .100, .085)), ((0, .0, .165), (.074, .076, .100)), ((0, -.032, .235), (.056, .054, .070)), ((0, -.066, .338), (.068, .060, .056)), ((0, -.112, .318), (.034, .026, .022)), ((0, -.105, .298), (.024, .022, .014)), ('r', [(0, -.03, .23), (0, -.05, .29), (0, -.06, .33)], (.054, .050, .052))]
        for q in (-1, 1): A += [((q * .074, .030, .068), (.044, .078, .064)), ('r', [(q * .034, -.030, .20), (q * .036, -.062, .11), (q * .036, -.072, .02)], (.034, .024, .021)), ((q * .037, -.090, .014), (.021, .034, .014)), ((q * .080, -.050, .013), (.021, .038, .013)), ((q * .020, -.118, .322), (.020, .018, .016))]
        _K['v'], _K['F'] = _bryla(A)
        _K['og'] = _bryla([('r', [(0, .12, .035), (.06, .165, .026), (.135, .13, .026), (.165, .04, .030), (.150, -.035, .034)], (.030, .027, .025, .023, .015))])
    g = pusty('kot', None, (x, y, z)); g.rotation_euler = (0, 0, rot); g.scale = (s,) * 3; pod = m_zwykly('#a5672f', .9); rs = np.random.RandomState(2)
    c0 = np.array(hexk(kol)[:3]); W = {'r': [], 'c': [], 'b': []}
    for (v, F), il, og in (((_K['v'], _K['F']), ile, 0), (_K['og'], ile // 6, 1)):
        siatka('kotb', v, F, pod, rodzic=g); T = np.array([[f[0], f[1], f[2]] for f in F] + [[f[0], f[2], f[3]] for f in F if len(f) == 4]); a, b, c = v[T[:, 0]], v[T[:, 1]], v[T[:, 2]]; N = np.cross(b - a, c - a); ar = np.linalg.norm(N, axis=1); i = rs.choice(len(T), il, p=ar / ar.sum()); u, w = rs.rand(2, il); f = u + w > 1; u[f], w[f] = 1 - u[f], 1 - w[f]; p = a[i] + u[:, None] * (b[i] - a[i]) + w[:, None] * (c[i] - a[i]); n = N[i] / ar[i, None]
        X, Y, Z = p.T; hd = (Z > .285) & (og == 0); dol_ = np.stack([X * .4, np.where(hd, .9, .25), np.where(hd, .35, -1.)], 1); dol_ += rs.randn(il, 3) * .22; t = dol_ - (dol_ * n).sum(1)[:, None] * n; t /= np.linalg.norm(t, axis=1)[:, None]; l = np.where(hd, .010, .019) * (.7 + .6 * rs.rand(il)); l = np.where((Z < .03) & (og == 0), .008, l); l = np.where(hd & (Y < -.10), .006, l)
        P = np.stack([p - n * .001, p + n * l[:, None] * .22 + t * l[:, None] * .35, p + n * l[:, None] * .30 + t * l[:, None] * .75, p + n * l[:, None] * .22 + t * l[:, None] * 1.15], 1)
        if og: pas = np.sin(np.arctan2(p[:, 1] - .04, p[:, 0]) * 16) > .35; bi = np.zeros(il, bool)
        else: pas = np.where(hd, (np.abs(np.sin(X * 105)) > .72) & (Z > .355) | (np.sin(Z * 210) > .5) & (np.abs(X) > .045), np.sin(Z * 105 + np.abs(X) * 26 + Y * 14) > .42) & (np.abs(X) > .012); bi = ((hd) & (Y < -.098) & (Z < .332)) | ((~hd) & (Y < -.055) & (np.abs(X) < .034) & (Z > .13)) | (Z < .035) & (Y < -.04) | hd & (Z < .305) & (Y < -.05)
        W['b'].append(P[bi]); W['c'].append(P[pas & ~bi]); W['r'].append(P[~pas & ~bi])
    for k, kk, r in (('r', kol, .00050), ('c', '#8a4a1e', .00052), ('b', '#f3ead9', .00048)): wlosy('fut', np.concatenate(W[k]), r, m_wlos(kk, .45), g, .25)
    ucho = m_zwykly(kol, .9, mech=.6); sr = m_zwykly('#d99a8a', .7)
    for q in (-1, 1):
        e = pusty('uch', g, (q * .040, -.058, .378)); e.rotation_euler = (-.10, q * .30, q * -.25); a = np.linspace(-1, 1, 9); L = []; M_ = []
        for h in np.linspace(0, 1, 7): w = .030 * (1 - h) ** .85; L += [(w * t, .016 * (1 - h) * (1 - t * t) * 1.0, .062 * h) for t in a]; M_ += [(w * .72 * t, .016 * (1 - h) * (1 - t * t) - .0035, .003 + .052 * h) for t in a]
        siatka('u', L, siec(7, 9), ucho, rodzic=e, sub=1).modifiers.new('g', 'SOLIDIFY').thickness = .004; siatka('u', M_, siec(7, 9), sr, rodzic=e, sub=1); K = []
        for i in range(2200): h = rs.rand() ** 1.3; t = rs.uniform(-1, 1); w = .030 * (1 - h) ** .85; p = V(w * t, .016 * (1 - h) * (1 - t * t) + .002, .062 * h); d = V(t * .35, .35, .9) + rs.randn(3) * .15; K.append([p, p + d * .004, p + d * .008, p + d * .011])
        wlosy('fu', np.array(K), .00042, m_wlos(kol, .45), e, .25)
        o = pusty('oko', g, (q * .0285, -.1115, .3475)); o.rotation_euler = (-.05, 0, q * .32); kula('b', .0165, m_zwykly('#b9cf4a', .08, lak=1.), o, (0, .004, 0), seg=20); kula('z', 1, m_zwykly('#0b0a08', .08, lak=1.), o, (0, -.0098, 0), (.0052, .0040, .0115), 16); kula('bl', .0022, m_swieci('#ffffff', 2.5), o, (q * .003, -.0142, .0055), seg=8); rura('ob', [(math.cos(w) * .0150, -.0040 - .003 * abs(math.sin(w)), math.sin(w) * .0135) for w in np.linspace(0, 2 * pi, 28)], .0016, m_zwykly('#3a2418', .7), 8, rodzic=o)
        for j in range(5): a = V(q * .024, -.128, .320 - .004 * j); rura('was', krzywa([a, a + V(q * .035, -.012, .008 - .008 * j), a + V(q * .075, .002, .008 - .016 * j)], 8), np.linspace(.00055, .0002, 8), m_zwykly('#f6f2ea', .4), 5, rodzic=g)
    kula('nos', 1, m_zwykly('#d27d7a', .35, lak=.4), g, (0, -.1385, .328), (.0085, .006, .0058), 14); [rura('pysk', krzywa([(0, -.1405, .321), (q * .004, -.1395, .314), (q * .013, -.134, .3125), (q * .020, -.127, .316)], 10), .0011, m_zwykly('#5a2f28', .7), 6, rodzic=g) for q in (-1, 1)]; return g
if __name__ == '__main__':
    czysto(); ustawienia(700, 800, 14); tlo('#7088b0', '#b8c0cc', .7); kot(0, 0, 0, 0); pudlo('p', 3, 3, .02, m_zwykly('#8a8680', .8), (0, 0, -.012)); lampa('AREA', (-.6, -.9, .8), 10, '#fff4ea', .3, (0, 0, .2)); lampa('AREA', (.7, .5, .5), 9, '#9cbcff', .3, (0, 0, .2)); kamera((.30, -1.05, .42), (.02, 0, .195), 80, False); zrob('/tmp/claude-0/s/730368322119/scratchpad/x.png')
