"""Uliczka Oops Town w górach, złota godzina. Ulica biegnie wzdłuż +y i wznosi się."""
from ludek import *; import miasto; from miasto import dom, girlanda, wieza, pusty
def H(y): y = np.asarray(y, float); return .0042 * np.clip(y - 4, 0, None) ** 2 * np.where(y > 4, 1, 0) + 0.
@raz
def asfalt():
    m = M('asf'); c = m.w('TexCoord'); k = []
    mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (8.5, 6., 6.); m.t.links.new(c.outputs['Object'], mp.inputs[0])
    for f in ('DISTANCE_TO_EDGE', 'F1'): v = m.w('TexVoronoi'); v.feature = f; v.inputs['Scale'].default_value = 1.; v.inputs['Randomness'].default_value = .62; m.t.links.new(mp.outputs[0], v.inputs['Vector']); k.append(v)
    s = m.w('SeparateColor'); m.t.links.new(k[1].outputs['Color'], s.inputs[0]); e = m.rampa(k[0].outputs[0], (.0, (0, 0, 0, 1)), (.13, (1, 1, 1, 1))); b = m.szum(.35, 5); q = m.mix(s.outputs[0], hexk('#a8917a'), hexk('#8c7764')); q = m.mix(m.math('MULTIPLY', b.outputs[0], .7), q, hexk('#bda486')); m.pb(kol=m.mix(e, hexk('#6f5e4f'), q), szor=.85, norm=m.bump(e, .45, .012, m.bump(m.szum(40, 3), .3, .01))); return m.m
@raz
def mur(kol):
    m = M('mur'); n = m.szum(1.3, 6); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], s.inputs[0]); k = hexk(kol)[:3]; q = m.mix(m.rampa(n, (.35, (0, 0, 0, 1)), (.75, (1, 1, 1, 1))), (*k, 1), tuple(x * .66 for x in k) + (1,)); m.pb(kol=q, szor=.95, norm=m.bump(m.szum(14, 6), .35, .03)); return m.m
def listki(n, P, rozm, kol, rs, g=None):
    """chmura drobnych listków/płatków (każdy = mały romb), losowe odcienie"""
    N = len(P); a, b = rs.randn(N, 3), rs.randn(N, 3); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(a, b); b /= np.linalg.norm(b, axis=1, keepdims=True); r = rozm * rs.uniform(.6, 1.3, (N, 1)); V4 = np.stack([P - a * r, P + b * r * .55, P + a * r, P - b * r * .55], 1).reshape(-1, 3); F = [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(N)]; K = np.array([hexk(k)[:3] for k in kol])[rs.randint(0, len(kol), N)] * rs.uniform(.6, 1.25, (N, 1)); return siatka(n, V4, F, lismat(), gladka=False, kol=np.repeat(K, 4, 0).clip(0, 1), rodzic=g)
@raz
def lismat(): m = M('lism'); a = m.w('VertexColor'); a.layer_name = 'kol'; m.pb(kol=a.outputs[0], szor=.6, sss=.15, ssss=.05); return m.m
def kula_lisci(c, R, n, rs): D = rs.randn(n, 3); D /= np.linalg.norm(D, axis=1, keepdims=True); return V(*c) + D * R * (rs.rand(n, 1) ** .25)
ZIEL = ('#3f7a2c', '#5a9a34', '#2f6426', '#78b040')
def krzew(x, y, z, s, kw=('#e0389a', '#f060b8', '#c02080'), rs=None, czesc=.75):
    rs = rs or np.random.RandomState(int(abs(x * 31 + y * 7)) + 1); P = np.concatenate([kula_lisci((x + rs.uniform(-.5, .5) * s, y + rs.uniform(-.6, .6) * s, z + rs.uniform(-.5, .6) * s), np.array([.45, .5, .42]) * s, 420, rs) for _ in range(6)]); i = rs.rand(len(P)) < czesc; listki('kwi', P[i], .060 * s ** .5, kw, rs); listki('zie', P[~i], .075 * s ** .5, ZIEL, rs)
def drzewko(x, y, z, s=1., rs=None):
    rs = rs or np.random.RandomState(int(abs(x * 13 + y * 5)) + 2); rura('pie', krzywa([(x, y, z), (x + .1, y, z + 1.2 * s), (x - .05, y, z + 2.2 * s)], 10), .13 * s, mat('#5a4030', .9), 8); listki('kor', np.concatenate([kula_lisci((x + rs.uniform(-.8, .8) * s, y + rs.uniform(-.8, .8) * s, z + (2.5 + rs.uniform(-.3, .9)) * s), np.array([.7, .7, .5]) * s, 700, rs) for _ in range(6)]), .10 * s ** .5, ZIEL, rs)
def doniczka(x, y, z, s=.3, kw=('#e0389a', '#ff5a4a', '#ffd23f')): toczone('do', [(0, 0), (s * .62, 0), (s * .95, s * 1.3), (s * 1.08, s * 1.3), (s * 1.08, s * 1.55), (s * .85, s * 1.5)], mat('#b8623a', .85), 24, (x, y, z)); rs = np.random.RandomState(int(abs(x * 50 + y * 9))); P = kula_lisci((x, y, z + s * 2.2), np.array([1.2, 1.2, 1.]) * s, 260, rs); i = rs.rand(260) < .45; listki('k', P[i], .07, kw, rs); listki('l', P[~i], .09, ZIEL, rs)
def gory():
    """góry: skała z zielonymi zboczami"""
    from numpy import sin, cos; rs = np.random.RandomState(5); u, v = np.meshgrid(np.linspace(-90, 90, 150), np.linspace(58, 150, 80), indexing='ij'); h = np.zeros_like(u)
    for i in range(9): f = .028 * 1.75 ** i; a = rs.rand() * 6.28; h += 15 * .56 ** i * (1 - np.abs(sin((u * cos(a) + v * sin(a)) * f + rs.rand() * 9 + .8 * sin((u * sin(a) - v * cos(a)) * f * .7)))) ** 1.6
    z = 9 + 1.55 * h * np.clip((v - 58) / 38, 0, 1) ** .9 * (1.05 + .35 * sin(u * .035 + 1.9)) + 4; m = M('gor'); c = m.w('NewGeometry'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Normal'], s.inputs[0]); n = m.szum(.35, 7); nach = m.math('ADD', s.outputs[2], m.math('MULTIPLY', m.math('SUBTRACT', n.outputs[0], .5), .9)); m.pb(kol=m.mix(m.rampa(nach, (.48, (0, 0, 0, 1)), (.66, (1, 1, 1, 1))), m.mix(n.outputs[0], hexk('#a8713e'), hexk('#7a5836')), m.mix(m.szum(1.5, 5).outputs[0], hexk('#44702c'), hexk('#8a9a3c'))), szor=1., norm=m.bump(n, .8, 1.2)); siatka('gory', np.stack([u, v, z], -1).reshape(-1, 3), siec(150, 80), m.m)
def wioska():
    """drobne białe domki pod górami"""
    rs = np.random.RandomState(8); P, F, K = [], [], []; n = 0; W_, D_ = np.array([.93, .86, .74]), np.array([.66, .25, .10])
    for _ in range(170):
        x, y = rs.uniform(-34, 34), rs.uniform(46, 66); z = float(H(44)) + (y - 46) * .75 + rs.uniform(-.3, .3); a, b, h = rs.uniform(1.3, 2.1), rs.uniform(1.2, 1.8), rs.uniform(1.6, 2.8); w = rs.uniform(-.4, .4); c, s = np.cos(w), np.sin(w); q = np.array([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h), (-a * 1.1, 0, h + .9), (a * 1.1, 0, h + .9), (-a * 1.1, -b * 1.15, h - .05), (a * 1.1, -b * 1.15, h - .05), (a * 1.1, b * 1.15, h - .05), (-a * 1.1, b * 1.15, h - .05)]); q = np.stack([x + q[:, 0] * c - q[:, 1] * s, y + q[:, 0] * s + q[:, 1] * c, z + q[:, 2] - 1], 1); P.append(q); F += [tuple(n + i for i in f) for f in ((0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (10, 11, 9, 8), (12, 13, 8, 9), (4, 5, 9 - 1))]; f_ = rs.uniform(.8, 1.05); K += [W_ * f_] * 8 + [D_ * f_ * 1.1] * 6; n += 14
        for i in (-.5, .5): o = np.array([(x + i * a * c + dx * c + .03 * s * 0, y + i * a * s - (b + .03) * c + dx * s, z + h * .45 + dz - .6) for dx, dz in ((-.18, -.25), (.18, -.25), (.18, .25), (-.18, .25))]); P.append(o); F.append(tuple(range(n, n + 4))); K += [np.array([.20, .26, .30])] * 4; n += 4
    siatka('wio', np.concatenate(P), F, lismat(), gladka=False, kol=np.array(K).clip(0, 1)); listki('wdr', np.concatenate([kula_lisci((rs.uniform(-34, 34), y, float(H(44)) + (y - 46) * .75 + .6), np.array([1.1, 1., .9]), 130, rs) for y in rs.uniform(44, 68, 110)]), .28, ZIEL, rs)
def niebo2(sila=.85):
    """wieczorne niebo z chmurami z szumu"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; c, s, r, b, o = N('TexCoord'), N('SeparateXYZ'), N('ValToRGB'), N('Background'), N('OutputWorld'); L(c.outputs['Generated'], s.inputs[0]); L(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].position = 0; e[0].color = hexk('#ffdcae'); e[1].position = .8; e[1].color = hexk('#3a78ba'); q = e.new(.14); q.color = hexk('#d9dfd6'); q = e.new(.36); q.color = hexk('#6fa8d8'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (1., 1., 2.3); L(c.outputs['Generated'], mp.inputs[0]); n = N('TexNoise'); n.inputs['Scale'].default_value = 3.1; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .55; n.inputs['Distortion'].default_value = .2; L(mp.outputs[0], n.inputs['Vector']); k = N('ValToRGB'); k.color_ramp.elements[0].position = .49; k.color_ramp.elements[1].position = .66; L(n.outputs[0], k.inputs[0]); mx = N('Mix'); mx.data_type = 'RGBA'; L(k.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = hexk('#fff3e0'); L(mx.outputs[2], b.inputs[0]); b.inputs[1].default_value = sila; L(b.outputs[0], o.inputs[0])
def ulica():
    miasto.tynk = mur; rs = np.random.RandomState(3); u, v = np.meshgrid(np.linspace(-3.2, 3.2, 9), np.linspace(-14, 46, 80), indexing='ij'); siatka('jez', np.stack([u, v, H(v) - .012 * u ** 2], -1).reshape(-1, 3), siec(9, 80), asfalt())
    for q in (-1, 1): X, Y = np.meshgrid(np.array([2.5, 2.5, 2.6, 4.0]), np.linspace(-14, 46, 80), indexing='ij'); zz = np.array([-.1, .20, .22, .24])[:, None] + H(Y); F = siec(4, 80); siatka('cho', np.stack([q * X, Y, zz], -1).reshape(-1, 3), F if q > 0 else [f[::-1] for f in F], mur('#cbb89c'))
    siatka('tr', np.array([(-90, 40, H(40) - 2), (90, 40, H(40) - 2), (90, 66, H(44) + 14), (-90, 66, H(44) + 14)], float), [(0, 1, 2, 3)], mat('#6d8a3a', .95)); SC = ('#fbf3e2', '#fff8ec', '#f7e6c4', '#fdf0da', '#f3dcae'); OK = ('#2f6b46', '#2f62a0', '#b5482f', '#3a8a8a'); DA = ('#c65a2a', '#b84e26', '#d06a34')
    for q in (-1, 1):
        y = -3.0 if q < 0 else -2.0; i = 0
        while y < 42: w = rs.uniform(4.0, 5.2); h = rs.uniform(4.6, 6.4); g = dom(q * 5.3, y + w / 2, w - .08, h, SC[rs.randint(5)], DA[rs.randint(3)], -q * pi / 2, 2, OK[(i + (q > 0)) % 4], swiat=((1, 1),) if i % 3 == 0 else (), drzwi=OK[(i + 2) % 4]); g.location.z = float(H(y + w / 2)) + .18; y += w; i += 1
    for q, y, s, k in ((-1, 2.2, 1.5, 0), (1, 3.4, 1.35, 0), (-1, 12., 1.6, 1), (1, 11.5, 1.5, 0), (1, 21, 1.6, 1), (-1, 22, 1.5, 0)): krzew(q * 3.55, y, float(H(y)) + 1.9, s, (('#e0389a', '#f060b8', '#c02080'), ('#ff8a3a', '#ffb52e', '#e85a2a'))[k])
    for q, y in ((-1, -.6), (-1, 4.6), (1, .6), (1, 6.4), (-1, 7.4), (1, 8.6), (-1, 15), (1, 16)): doniczka(q * 3.15, y, float(H(y)) + .23, .30)
    KG = ('#e0452e', '#f4b72a', '#2f8f5a', '#fff3dc', '#2f74b8')
    for y, z, d in ((3.5, 5.0, .7), (7.5, 5.3, .6), (12, 5.6, .8), (16.5, 5.6, .7), (22, 5.8, .9), (28, 5.8, .9), (34, 6., 1.)): girlanda((-3.8, y - .6, z - .5 + H(y)), (3.8, y + .7, z + .25 + H(y)), d, 17, K=KG, s=.50)
    rura('prz', [(-5.6, -1, 8.2), (0, 14, 7.6), (5.6, 30, 10)], .018, mat('#1c1a1a', .8), 5); rura('prz', [(5.6, -2, 7.6), (0, 10, 7.3), (-5.6, 24, 9.4)], .018, mat('#1c1a1a', .8), 5)
    wz = wieza(-5.2, 43, 11, 3.0); wz.location.z = float(H(43)) - .5; drzewko(-4.4, 27, H(27), 1.5); drzewko(4.5, 30, H(30), 1.6); drzewko(-3.5, 41, H(41), 1.9); drzewko(6, 42, H(42), 2.); wioska(); gory()
def ciastko(g, loc, s=1.):
    """mały tort urodzinowy na talerzu: 10 świeczek"""
    from miasto import swieca, plomien; t = pusty('cia', g, loc); t.scale = (s,) * 3; toczone('ta', [(.52, 0), (.55, .03), (0, .03)], mat('#f4efe2', .4), 40, (0, 0, 0), t); toczone('ci', [(.42, .03), (.43, .08), (.42, .36), (.38, .41), (0, .42)], mat('#f3b6cb', .6, sss=.1), 40, (0, 0, 0), t); a = np.arange(200) * 2 * pi / 200; v = np.linspace(0, 1, 7)[:, None]; d = .10 + .09 * np.abs(np.sin(a * 5)); siatka('po', np.concatenate([np.stack([.01 * np.cos(a), .01 * np.sin(a), 0 * a + .435], -1)[None], np.stack([(.40 + .05 * np.sin(v * pi * .5)) * np.cos(a), (.40 + .05 * np.sin(v * pi * .5)) * np.sin(a), .435 - v * d], -1)]).reshape(-1, 3), siec(8, 200, zv=True), mat('#fff6ea', .5, sss=.1), rodzic=t)
    for i in range(10): w = i * 2 * pi / 10; p = (.28 * np.cos(w), .28 * np.sin(w), .43); swieca(t, p, .20, ('#e0452e', '#2f74b8', '#f4b72a', '#2f8f5a')[i % 4], .026); plomien(t, (p[0], p[1], .68), .9)
    return t
def swiatlo():
    lampa('SUN', (4.6, -7.6, 6.0), 5.2, '#ffc680', .018, (0, 0, 0)); lampa('AREA', (-3, -9, 3.5), 60, '#ffe8d0', 5., (0, 0, 1.6)); lampa('AREA', (0, -4, 8), 260, '#ffe2c0', 9., (0, 3, 0)); s = bpy.context.scene; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .0
