"""Nakładka EN 1080x1920, przezroczyste tło, wersja 2: samolot w ujęciu 3/4, pilot macha, baner z paskiem adresu. 4 s, 30 kl./s.
python samolot2.py szer próbki katalog od do [krok]   (1 jednostka = 100 px przy szer. 1080)"""
import sys, os, time; from odkrywca import *; from PIL import ImageFont
W, SP, KAT, OD, DO = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); KR = int(sys.argv[6]) if len(sys.argv) > 6 else 1; FPS, N = 30, 120
czysto(); ustawienia(W, W * 16 // 9, SP); s = bpy.context.scene; r_ = s.render; r_.threads_mode = 'FIXED'; r_.threads = 4; r_.film_transparent = True; r_.image_settings.color_mode = 'RGBA'; r_.fps = FPS; r_.use_motion_blur = True; r_.motion_blur_shutter = .35
r_.use_border = True; r_.use_crop_to_border = False; r_.border_min_x, r_.border_max_x, r_.border_min_y, r_.border_max_y = 0, 1, .58, .965
s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; s.view_settings.exposure = 0
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = hexk('#cfe0ff'); b.inputs[1].default_value = .55
lampa('SUN', (-4, -8, 8), 3.1, '#fff0d8', .04, (0, 0, 0)); lampa('AREA', (7, 5, 12), 1300, '#ffc46a', 3., (2, 0, 5.5)); lampa('AREA', (-8, 4, 10), 800, '#8fb8ff', 3., (-1, 0, 5.5)); lampa('AREA', (3, -10, 5), 330, '#ffffff', 5., (0, 0, 5.5))
def sm(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def spr(t, t0, k=5.5, f=2.6): d = t - t0; return 0. if d <= 0 else 1 - math.exp(-k * d * 1.6) * math.cos(2 * pi * f * d)
def TOR(t):
    a = min(1, t / 1.0); b = min(1.2, max(0, (t - 3.02) / .90)); x = -13.2 * (1 - a) ** 3.6 + .16 * math.sin(pi * sm(t, .55, 1.35)) - .09 * math.sin(pi * sm(t, 2.72, 3.52)) + 13.6 * b ** 3; return x, -1.0 * (1 - a) ** 2.4 + 1.5 * b ** 2.6
CALY = pusty('caly'); SA = pusty('sam', CALY, (3.30, 0, 0)); SA.scale = (1.13,) * 3
cz, kr, zo, te, ciem, met = mat('#e01812', .28, lak=.6), pl('#fff6e0', .3), pl('#ffbe12', .22), pl('#0a9c84', .3), pl('#2b2230', .45), pl('#d9dde4', .2)
# ---------- kadłub: zaokrąglone przekroje wzdłuż osi x (nos w +x) ----------
def kadlub(n, X, H, B, ZS, m, e=3.2, na=48):
    a = np.arange(na) * 2 * pi / na; ca, sa = sup(a, e); P = np.concatenate([np.column_stack([np.full(na, x), b_ * ca, z + h * sa]) for x, h, b_, z in zip(X, H, B, ZS)]); k = len(X); F = [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for i in range(k - 1) for j in range(na)] + [tuple(range(na))[::-1], tuple((k - 1) * na + j for j in range(na))]; return siatka(n, P, F, m, rodzic=SA)
t_ = np.linspace(0, 1, 40); XK = -2.05 + 3.15 * t_; HK = np.interp(t_, [0, .12, .35, .6, 1], [.16, .24, .44, .56, .55]); HK = np.convolve(np.pad(HK, 4, 'edge'), np.ones(9) / 9, 'valid'); BK = HK * 1.12; ZK = -.62 + (.56 - HK) * .62
kadlub('kad', XK, HK, BK, ZK, cz); Q = slice(4, 40); [kadlub('pas', XK[Q], HK[Q] * .17, BK[Q] * 1.022, ZK[Q] - .02, kr, 2.4) for _ in (0,)]
xm = np.array([1.06, 1.10, 1.16, 1.50, 1.64, 1.72, 1.73]); hm = np.array([.50, .60, .63, .61, .55, .45, .30]); kadlub('maska', xm, hm, hm * 1.10, np.full(7, -.62), zo, 2.8); kadlub('wlot', np.array([1.70, 1.735]), np.array([.40, .40]), np.array([.44, .44]), np.full(2, -.62), ciem, 2.8)
kadlub('kok', np.array([-.72, .78]), np.array([.06, .06]), np.array([.56, .56]), np.array([-.07, -.07]), ciem, 4.)
def plytka(n, K, gr, m, os='y', f=.045):
    """płaski kształt o zaokrąglonych krawędziach: K = obrys (x, z) albo (x, y)"""
    K = np.array(K, float); k = len(K); q = lambda d: np.column_stack([K[:, 0], np.full(k, d), K[:, 1]]) if os == 'y' else np.column_stack([K[:, 0], K[:, 1], np.full(k, d)]); o = siatka(n, np.concatenate([q(-gr), q(gr)]), [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, gladka=False, rodzic=SA); bm = o.modifiers.new('b', 'BEVEL'); bm.width = f; bm.segments = 4; bm.limit_method = 'ANGLE'; o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.modifiers.new('n', 'WEIGHTED_NORMAL'); return o
plytka('stat', [(-2.12, -.35), (-2.34, .52), (-2.22, .66), (-1.86, .66), (-1.66, .48), (-1.22, -.30)], .075, zo); plytka('stat2', [(-2.345, .30), (-2.36, .44), (-1.66, .44), (-1.57, .30)], .082, cz, f=.01)
plytka('stp', [(-2.05, -.80), (-2.05, .80), (-1.70, .80), (-1.42, .2), (-1.42, -.2), (-1.70, -.80)], .055, te, 'z').location = (0, 0, -.33)
sk = [(-.38, -1.95), (-.46, -1.70), (-.46, 1.70), (-.38, 1.95), (.42, 1.95), (.60, 1.70), (.60, -1.70), (.42, -1.95)]; plytka('skrz', sk, .085, te, 'z', .07).location = (.20, 0, -1.0)
for y in (-1.5, 1.5): plytka('sko', [(-.475, y - .2), (-.475, y + .2), (.615, y + .2), (.615, y - .2)], .094, zo, 'z', .02).location = (.20, 0, -1.0)
o = bryla('zn', .27, .04, .27, kr, SA, (-.18, -.66, -.60), e=2., k=18); siatka('play', np.array([(-.17 + .16 * math.cos(a), y, -.60 + .16 * math.sin(a)) for y in (-.715, -.66) for a in (0, 2 * pi / 3, 4 * pi / 3)]), [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], pl('#e5251d', .3), gladka=False, rodzic=SA)
szy = bpy.data.materials.new('szyba'); szy.use_nodes = True; q = szy.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = hexk('#bfe9ff'); q.inputs['Alpha'].default_value = .35; q.inputs['Roughness'].default_value = .08; blok('szyb', .05, .92, .40, szy, SA, (.80, 0, .16), (0, -.40, 0), f=.02); rura('ram', krzywa([(.72, -.47, -.02), (.88, -.47, .32), (.90, 0, .36), (.88, .47, .32), (.72, .47, -.02)], 30), .026, met, 8, rodzic=SA)
for y in (-.52, .52):
    rura('gol', krzywa([(.62, y * .7, -1.02), (.72, y, -1.42)], 8), .05, met, 10, rodzic=SA); k = toczone('kol', [(0, -.12), (.22, -.12), (.28, -.06), (.28, .06), (.22, .12), (0, .12)], ciem, 30, (.72, y, -1.48), SA); k.rotation_euler = (pi / 2, 0, 0); k = toczone('kol', [(0, -.135), (.11, -.135), (.13, -.1), (.13, .1), (.11, .135), (0, .135)], zo, 22, (.72, y, -1.48), SA); k.rotation_euler = (pi / 2, 0, 0)
SM = pusty('smig', SA, (1.76, 0, -.62)); k = toczone('pia', [(0, .36), (.08, .31), (.15, .18), (.17, .02), (.17, -.06), (0, -.06)], met, 28, (0, 0, 0), SM); k.rotation_euler = (0, pi / 2, 0)
dr = pl('#a8662c', .35)
for a in (0, pi / 2): blok('lop', .05, .19, 1.62, dr, SM, (.04, 0, 0), (a, 0, 0), f=.025); [blok('lok', .056, .195, .17, zo, SM, (.04, -math.sin(a) * v, math.cos(a) * v), (a, 0, 0), f=.02) for v in (-.72, .72)]
for i in range(9): x = .95 - .26 * i; j = int(np.clip((x + 2.05) / 3.15 * 39, 0, 39)); bryla('nit', .024, .014, .024, zo, SA, (x, -BK[j] * .985, ZK[j] + HK[j] * .52), e=2., k=5)
k = toczone('rura', [(0, -.30), (.08, -.30), (.08, .20), (.11, .22), (.11, .32), (.07, .32), (.06, .1), (0, .1)], met, 20, (.78, -.60, -.98), SA); k.rotation_euler = (0, -pi / 2 - .15, 0)
# ---------- pilot ----------
L = odkrywca((-.10, .14, -1.80), .42); L.g.parent = SA; L.g.scale = (1.02,) * 3
skr, szk = pl('#5a3018', .5), pl('#7fd4ff', .06)
blok('pgo', 1.40, 1.34, .12, skr, L.gl, (0, .02, .60), (-.10, 0, 0), f=.05)
for q in (-1, 1):
    o = toczone('gog', [(0, 0), (.235, 0), (.25, .03), (.25, .13), (.215, .16), (.19, .12), (0, .10)], pl('#ffc21a', .2), 32, (q * .255, -.70, .66), L.gl); o.rotation_euler = (pi / 2 - .28, 0, 0); o = toczone('szk', [(.195, .115), (.12, .150), (0, .165)], szk, 28, (q * .255, -.70, .66), L.gl); o.rotation_euler = (pi / 2 - .28, 0, 0); blok('bly', .035, .02, .14, mat('#ffffff', .3, ems=.8), L.gl, (q * .255 - .07, -.875, .74), (-.28, .6, 0), f=.01)
blok('most', .12, .08, .07, skr, L.gl, (0, -.78, .68), f=.02)
def dz(o): return [o] + [y for x in o.children for y in dz(x)]
for b_, _ in L.nog:
    for o in dz(b_): o.hide_render = True
for o in L.g.children:
    if o.name.split('.')[0] in ('sak', 'sakk', 'kl', 'kl2', 'pas', 'pasb', 'dol', 'plec', 'plk', 'plz', 'pg', 'koc', 'kre', 'pls', 'kie', 'kla') or (o.name.startswith('zat') and sum(v.co.z + o.location.z for v in o.data.vertices) / len(o.data.vertices) < 1.3): o.hide_render = True
WL = {'rura', 'uszy', 'us', 'kont', 'ok', 'oko', 'bl', 'b2', 'pw', 'br', 'bial', 'rz', 'pie'}; M0 = [o for o in bpy.data.objects if o.parent == L.gl and o.name.split('.')[0] in WL]; p0 = set(bpy.data.objects); L.twarz('radosc', um=1.3); M1 = [o for o in bpy.data.objects if o not in p0]
L.reka(-1, (-2.3, -.3, 3.3)); L.reka(1, (1.05, -.9, 1.7))
# smuklejsze ręce, dłoń z kciukiem
for q, a in L.ram.items(): bo = pusty('sm'); blok('kciuk', .17, .22, .26, L.sk, a, (-q * .30, 0, .99), (0, -q * .45, 0), f=.06)
# ---------- baner ----------
BN = pusty('ban', CALY, (0, 0, -.42)); X0, X1, HB = -5.05, .90, 1.10; FAL = []
def fala(P, t):
    x = P[:, 0]; u = np.clip((X1 - x) / 1.6, 0, 1) * (1 + .35 * np.clip((X1 - x) / 6, 0, 1)); f = 1.75 * x + 8.5 * t; Q = P.copy(); Q[:, 1] += .30 * u * np.sin(f); Q[:, 2] += .085 * u * np.sin(f * .7 + 1.) + .03 * u * P[:, 2] * np.cos(f); return Q
def faluj(o, dyn=None): a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); FAL.append((o, a.reshape(-1, 3), dyn))
def plat(n, x0, x1, z0, z1, y, m, wc=0., r=0., gr=.05):
    """tkanina: wc = wcięcie ogona, r = promień rogów (kształt pigułki)"""
    nu, nv = 110, 25; u, v = np.meshgrid(np.linspace(0, 1, nu), (.5 - .5 * np.cos(np.linspace(0, pi, nv))), indexing='ij'); Z = z0 + (z1 - z0) * v; d = np.maximum(0, np.abs(Z - (z0 + z1) / 2) - ((z1 - z0) / 2 - r)); k = r - np.sqrt(np.maximum(0, r * r - d * d)); xl = x0 + wc * (1 - np.abs(2 * v - 1)) + k; X = xl + (x1 - k - xl) * u; o = siatka(n, np.stack([X, np.full_like(X, y), Z], -1).reshape(-1, 3), siec(nu, nv), m, rodzic=BN); q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = gr; faluj(o); return o
plat('zlo', X0 - .46, X1 + .04, -HB - .075, HB + .075, .05, mat('#ffbe12', .5, ems=.05), .55); plat('tlo', X0 - .32, X1, -HB, HB, 0, mat('#2a1188', .55, mech=.1), .50)
plat('pigc', X0 + .09, X1 - .17, -.89, .115, -.075, mat('#160650', .7), r=.50, gr=.04); plat('pig', X0 + .12, X1 - .20, -.83, .16, -.115, mat('#ffffff', .45, ems=.12), r=.49, gr=.05)
FT = ImageFont.truetype('fonty/Baloo2Flat.ttf', 200); o_ = tekst('protokolocaleni.online', 1., None, None); bpy.context.view_layer.update(); WSP = FT.getlength('protokolocaleni.online') / 200 / o_.dimensions.x; bpy.data.objects.remove(o_)
def napisz(t, szer, x, z, m, y, gr=.03, obr=0., rodz=None, fl=True):
    o = tekst(t, szer / FT.getlength(t) * 200 * WSP, m, None, (0, 0, 0), gr=gr, faz=.010); o.data.offset = obr; o.data.resolution_u = 6; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); R = np.array([(1, 0, 0), (0, 0, -1), (0, 1, 0)], float); a = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', a); a = a.reshape(-1, 3) @ R.T + np.array([x, y, z]); me.vertices.foreach_set('co', a.ravel()); me.update(); bpy.data.objects.remove(o); n = bpy.data.objects.new('nap', me); bpy.context.collection.objects.link(n); n.parent = rodz or BN; (me.materials or me.materials.append(m)); fl and faluj(n); return n
XC = (X0 + X1) / 2 + .0; cal = FT.getlength('MAKE VIDEOS LIKE THIS!'); S_ = 5.50; w1, w2 = FT.getlength('MAKE VIDEOS') / cal * S_, FT.getlength('LIKE THIS!') / cal * S_; obw = mat('#0e0336', .6)
for t, w_, x_, m in (('MAKE VIDEOS', w1, XC - S_ / 2 + w1 / 2, mat('#ffffff', .35, ems=.35)), ('LIKE THIS!', w2, XC + S_ / 2 - w2 / 2, mat('#ffc814', .35, ems=.3))): napisz(t, w_, x_, .62, m, -.11, .045); napisz(t, w_, x_ + .012, .605, obw, -.045, .035, .035)
# pasek adresu: kłódka + adres
def obrys(K, m, y, gr=.03): K = np.array(K, float); k = len(K); o = siatka('ob', np.concatenate([np.column_stack([K[:, 0], np.full(k, y - gr), K[:, 1]]), np.column_stack([K[:, 0], np.full(k, y), K[:, 1]])]), [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, gladka=False, rodzic=BN); faluj(o); return o
ziel = mat('#12a04a', .4, ems=.15); lx, lz = X0 + .50, -.345; obrys([(lx - .155, lz - .20), (lx + .155, lz - .20), (lx + .155, lz + .05), (lx - .155, lz + .05)], ziel, -.145); o = rura('kab', np.array([(lx + .10 * math.cos(a), -.165, lz + .05 + .15 * math.sin(a)) for a in np.linspace(0, pi, 20)]), .032, ziel, 8, rodzic=BN); faluj(o); obrys([(lx - .03, lz - .13), (lx + .03, lz - .13), (lx + .03, lz - .03), (lx - .03, lz - .03)], mat('#ffffff', .4), -.175, .01)
napisz('protokolocaleni.online', 4.72, X0 + .80 + 4.72 / 2, -.365, mat('#1c0a5e', .5), -.145, .03)
bl = plat('blask', 0, .55, -.80, .13, -.150, None, gr=.002); sb = bpy.data.materials.new('bl'); sb.use_nodes = True; q = sb.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = (1, .70, .05, 1); q.inputs['Emission Color'].default_value = (1, .74, .08, 1); q.inputs['Emission Strength'].default_value = .5; q.inputs['Alpha'].default_value = .85; bl.data.materials.clear(); bl.data.materials.append(sb); BP = FAL.pop()[1]
def blask(P, t): u = (t - 1.45) / .55; u = u if 0 < u < 1 else ((t - 2.45) / .5 if 2.45 < t < 2.95 else -1); Q = P.copy(); Q[:, 0] = np.clip(X0 + .2 + P[:, 0] + .35 * (P[:, 2] + .3) + u * 5.6, X0 + .25, X1 - .33) if u >= 0 else X0 + .3; Q[:, 1] = P[:, 1]; return Q
FAL.append((bl, BP, blask))
blok('drag', .10, .10, 2.55, pl('#a8662c', .4), BN, (X1 + .07, 0, 0), f=.035); lin = mat('#fff0cf', .7); [bryla('kul', .10, .10, .10, zo, BN, (X1 + .07, 0, z), e=2., k=12) for z in (-1.28, 1.28)]
LN = [rura('lina', krzywa([(X1 + .07, 0, z - .42), (X1 + .25, 0, z * .5 - .40), (1.35, .1, -.36)], 14), .028, lin, 8, rodzic=CALY) for z in (-1.1, 1.1)]
TA = pusty('tab', BN, (-2.55, -.10, -HB - .02)); [rura('li', [(x, 0, .06), (x * .97, 0, -.26)], .032, lin, 8, rodzic=TA) for x in (-1.2, 1.2)]
blok('tar', 3.35, .17, .80, zo, TA, (0, 0, -.60), f=.17); blok('tat', 3.17, .19, .62, mat('#e01812', .3, lak=.5), TA, (0, -.02, -.60), f=.13); napisz('LINK IN BIO', 2.45, 0, -.61, mat('#ffffff', .35, ems=.35), -.17, .03, rodz=TA, fl=False); napisz('LINK IN BIO', 2.45, .012, -.625, mat('#6b0505', .6), -.125, .02, .03, TA, False); [bryla('gwz', .055, .04, .055, zo, TA, (q * 1.42, -.13, -.60), e=2., k=8) for q in (-1, 1)]
# ---------- obłoczki i iskry zostające za samolotem ----------
rs = np.random.RandomState(4); DY, GW = [], []; bia = mat('#ffffff', .9, ems=.25, sss=.2)
def gwiazda(r, m, g): a = np.arange(8) * pi / 4; R = np.where(np.arange(8) % 2 == 0, r, r * .30); P = np.concatenate([[(0, -.25 * r, 0)], np.column_stack([R * np.sin(a), 0 * a, R * np.cos(a)]), [(0, .25 * r, 0)]]); return siatka('gw', P, [(0, 1 + (i + 1) % 8, 1 + i) for i in range(8)] + [(9, 1 + i, 1 + (i + 1) % 8) for i in range(8)], m, gladka=False, rodzic=g)
T0 = list(np.linspace(3.10, 3.70, 20))
for i, t0_ in enumerate(T0):
    o = pusty('dym'); [bryla('dy', q_, q_, q_, bia, o, (x_, 0, z_), e=2., k=11) for x_, z_, q_ in ((0, 0, .21), (.19, .05, .16), (-.18, .03, .15), (.04, .16, .15))]; DY.append((o, t0_, rs.uniform(-.14, .14), rs.uniform(-.5, .5)))
    for _ in range(1 + (i % 2)): GW.append((gwiazda(rs.uniform(.12, .22), mat(('#ffd21f', '#ffffff', '#ffb400')[len(GW) % 3], .3, ems=.9), None), t0_ + rs.uniform(0, .06), rs.uniform(-.75, .75), rs.uniform(0, 3)))
kamera((0, -40, 0), (0, 0, 0), 75, False); Z0 = 5.50
rs2 = {o.name: float(v) for (o, *_), v in zip(DY, rs.uniform(-.2, .2, len(DY)))}
def klatka(t):
    x, z = TOR(t); v = (TOR(t + .02)[0] - TOR(t - .02)[0]) / .04 if t > .02 else 20; sp = math.tanh(v / 16); CALY.location = (x + .02 + .10 * math.sin(1.7 * (t - .8)) * sm(t, .8, 1.4), 0, Z0 + z + .11 * math.sin(3.3 * t)); CALY.scale = (.96,) * 3
    SA.rotation_euler = (.16 + .07 * math.sin(3.3 * t + .8), -.06 - .13 * sp + .035 * math.sin(3.3 * t + 1.6), -.46 + .05 * math.sin(2.3 * t)); SA.location = (3.02, -.2, .04 * math.sin(5 * t)); SM.rotation_euler = (t * 31, 0, 0)
    f = 2 * pi * 1.75 * t; th = .92 + .40 * math.sin(f); L.reka(-1, (-.93 - 2 * math.sin(th), -.40, 2.40 + 2 * math.cos(th))); L.reka(1, (1.05, -1.10, 1.52 + .05 * math.sin(f))); L.gl.rotation_euler = (-.05 + .05 * math.sin(f), .09 * math.sin(f / 2), -.10 + .07 * math.sin(f / 2)); L.szal.rotation_euler = (-.35 + .2 * math.sin(f * 1.3), .55 + .22 * math.sin(f * 1.3 + 1), 0)
    zt = max(.0001, spr(t, .70, 5, 1.8)); TA.scale = (zt * (1 + .07 * math.exp(-((t - 1.72) / .09) ** 2) + .07 * math.exp(-((t - 2.70) / .09) ** 2)),) * 3; TA.rotation_euler = (.10 * math.sin(5 * t), .30 * math.exp(-1.6 * max(0, t - .70)) * math.cos(6 * (t - .70)) + .04 * math.sin(4.2 * t) + .30 * sm(t, 3.15, 3.7), 0)
    for o, t0_, dz_, ro in DY:
        d = t - t0_; x0_, z0_ = TOR(t0_); z = max(.0001, sm(d, 0, .07) * (1 - sm(d, .10, .28)) * (.85 + 1.2 * max(0, d))) if 0 < d < .28 else .0001; o.scale = (z,) * 3; o.location = (x0_ - 4.75 + rs2[o.name] , 1.4, Z0 + z0_ - .40 + dz_ * 3.2 - .4 * max(0, d)); o.rotation_euler = (0, ro + d, 0)
    for o, t0_, dz_, r0 in GW:
        d = t - t0_; x0_, z0_ = TOR(t0_); z = max(.0001, sm(d, 0, .08) * (1 - sm(d, .12, .27))) if 0 < d < .27 else .0001; o.scale = (z,) * 3; o.location = (x0_ - 4.95, 1.2, Z0 + z0_ - .4 + dz_ * 1.5); o.rotation_euler = (0, r0 + 2 * d, 0)
ob = [CALY, TA, SA, SM, L.gl, L.szal, *[g[0] for g in GW], *[d[0] for d in DY], *L.ram.values()]
for o in L.ram.values(): o.rotation_mode = 'QUATERNION'
pop = {}
for k in range(-1, N + 1):
    klatka(k / FPS)
    for o in ob:
        o.keyframe_insert('location', frame=k); o.keyframe_insert('scale', frame=k)
        if o.rotation_mode == 'QUATERNION':
            q = o.rotation_quaternion.copy(); (o.name in pop and q.make_compatible(pop[o.name])); pop[o.name] = q; o.rotation_quaternion = q; o.keyframe_insert('rotation_quaternion', frame=k)
        else: o.keyframe_insert('rotation_euler', frame=k)
    t = k / FPS; sm_ = 1.75 < t < 2.55
    for i, G in enumerate((M0, M1)):
        for o in G: o.hide_render = sm_ != bool(i); o.keyframe_insert('hide_render', frame=k)
for a in bpy.data.actions:
    for c in a.fcurves:
        for p in c.keyframe_points: p.interpolation = 'LINEAR' if 'hide' not in c.data_path else 'CONSTANT'
os.makedirs(KAT, exist_ok=True); t0 = time.time()
for k in range(OD, DO, KR):
    pf = f'{KAT}/{k:04d}.png'
    if os.path.exists(pf): continue
    s.frame_set(k); t = k / FPS
    for o, P, dyn in FAL: o.data.vertices.foreach_set('co', fala(dyn(P, t) if dyn else P, t).ravel()); o.data.update()
    bl.hide_render = not (1.45 < t < 1.92 or 2.45 < t < 2.86); zrob(pf); print('KL', k, round(time.time() - t0, 1), flush=True)
print('GOTOWE')
