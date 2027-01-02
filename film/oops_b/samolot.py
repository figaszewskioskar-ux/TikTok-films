"""Nakładka EN 1080x1920 z przezroczystym tłem: bohater w samolociku ciągnie baner z adresem strony. 4 s, 30 kl./s.
python samolot.py szer próbki katalog od do [krok]   (1 jednostka = 100 px przy szer. 1080)"""
import sys, os, time; from odkrywca import *; from PIL import ImageFont
W, SP, KAT, OD, DO = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); KR = int(sys.argv[6]) if len(sys.argv) > 6 else 1; FPS, N = 30, 120
czysto(); ustawienia(W, W * 16 // 9, SP); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; s.render.fps = FPS; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .35
s.render.use_border = True; s.render.use_crop_to_border = False; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = 0, 1, .58, .955
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = hexk('#dfe9ff'); b.inputs[1].default_value = .65
lampa('SUN', (-5, -7, 8), 3.6, '#ffe6c4', .05, (0, 0, 0)); lampa('AREA', (7, 5, 12), 900, '#ffd08a', 4., (2, 0, 5.5)); lampa('AREA', (3, -10, 5), 260, '#cfe0ff', 5., (0, 0, 5.5)); s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = -.15
def sm(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def spr(t, t0, k=5.5, f=2.6): d = t - t0; return 0. if d <= 0 else 1 - math.exp(-k * d * 1.6) * math.cos(2 * pi * f * d)
def TOR(t):
    """tor lotu (x, z): miękkie wyhamowanie, zawis, lekkie cofnięcie i płynny odlot"""
    a = min(1, t / 1.0); b = min(1.2, max(0, (t - 3.02) / .90)); x = -13.2 * (1 - a) ** 3.6 + .16 * math.sin(pi * sm(t, .55, 1.35)) - .20 * math.sin(pi * sm(t, 2.72, 3.52)) + 13.6 * b ** 3; return x, -1.0 * (1 - a) ** 2.4 + 1.5 * b ** 2.6
CALY = pusty('caly'); SA = pusty('sam', CALY, (3.30, 0, 0)); cz, kr, zo, te, ciem = mat('#dc1f18', .42, lak=.08), pl('#fff4dc', .35), pl('#ffc21a', .2), pl('#0b9a82', .3), pl('#3a2a2a', .5)
# ---------- samolot (nos w +x) ----------
blok('kad', 2.3, 1.56, 1.12, cz, SA, (-.05, 0, -.62), f=.22); blok('maska', .55, 1.40, 1.0, zo, SA, (1.28, 0, -.62), f=.20); blok('ogon', 1.1, .80, .62, cz, SA, (-1.40, 0, -.42), (0, .10, 0), f=.16); blok('pasek', 2.1, 1.60, .20, kr, SA, (-.05, 0, -.74), f=.05); blok('rant', 1.66, 1.62, .16, ciem, SA, (-.12, 0, -.06), f=.07)
blok('stat', .55, .16, .95, zo, SA, (-1.78, 0, .12), (0, -.25, 0), f=.07); blok('stp', .50, 1.9, .12, te, SA, (-1.72, 0, -.22), f=.05); blok('skrz', 1.0, 3.5, .17, te, SA, (.18, 0, -1.10), (0, -.04, 0), f=.07); [blok('sko', 1.03, .34, .19, zo, SA, (.18, y, -1.10), (0, -.04, 0), f=.07) for y in (-1.6, 1.6)]
szy = bpy.data.materials.new('szyba'); szy.use_nodes = True; q = szy.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = hexk('#bfe9ff'); q.inputs['Alpha'].default_value = .38; q.inputs['Roughness'].default_value = .1; blok('szyb', .07, 1.25, .46, szy, SA, (.78, 0, .20), (0, -.35, 0), f=.03)
o = bryla('zn', .29, .05, .29, kr, SA, (-.62, -.80, -.60), e=2., k=16); siatka('play', np.array([(-.62 + .17 * math.cos(a), y, -.60 + .17 * math.sin(a)) for y in (-.88, -.82) for a in (0, 2 * pi / 3, 4 * pi / 3)]), [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], pl('#e5251d', .3), gladka=False, rodzic=SA)
for y in (-.50, .50): blok('gol', .08, .08, .42, ciem, SA, (.55, y, -1.30), (0, .2, 0), f=.02); k = toczone('kol', [(0, -.10), (.22, -.10), (.27, -.05), (.27, .05), (.22, .10), (0, .10)], ciem, 28, (.52, y, -1.52), SA); k.rotation_euler = (pi / 2, 0, 0); k = toczone('kol', [(0, -.115), (.12, -.115), (.12, .115), (0, .115)], zo, 20, (.52, y, -1.52), SA); k.rotation_euler = (pi / 2, 0, 0)
SM = pusty('smig', SA, (1.64, 0, -.60)); k = toczone('pia', [(0, .30), (.10, .24), (.17, .10), (.18, -.08), (0, -.08)], pl('#c9ced6', .2), 24, (0, 0, 0), SM); k.rotation_euler = (0, pi / 2, 0); [blok('lop', .06, .22, 1.75, pl('#7a4a22', .4), SM, (.05, 0, 0), (a, 0, 0), f=.03) for a in (0, pi / 2)]
sre = pl('#d9dde4', .2)
for y in (-.79, .79):
    for i in range(8): bryla('nit', .028, .016, .028, zo, SA, (-.98 + .26 * i, y, -.25), e=2., k=5); bryla('nit', .028, .016, .028, zo, SA, (-.98 + .26 * i, y, -1.02), e=2., k=5)
    bryla('okr', .215, .03, .215, zo, SA, (.42, y, -.52), e=2., k=14); bryla('oks', .165, .04, .165, pl('#7fd0f5', .12), SA, (.42, y * 1.012, -.52), e=2., k=14)
for x in (-.45, .05, .55): blok('pas', .07, 3.52, .185, kr, SA, (.18 + (x - .05) * .85, 0, -1.10), (0, -.04, 0), f=.03)
for q in (-.10, .10): blok('wlot', .05, .9, .07, ciem, SA, (1.55, 0, -.62 + q * 2.6), f=.02)
for y in (-.72,): k = toczone('rura', [(0, -.32), (.095, -.32), (.095, .22), (.13, .24), (.13, .34), (.08, .34), (.07, .1), (0, .1)], sre, 20, (.90, y - .12, -.96), SA); k.rotation_euler = (0, -pi / 2 - .15, 0)
blok('sl', .09, 1.2, .10, ciem, SA, (.62, 0, .02), f=.03)
# ---------- bohater ----------
L = odkrywca((-.18, 0, -2.02), .62); L.g.parent = SA; L.g.scale = (1.22,) * 3
skr, szk = pl('#5a3018', .5), pl('#8fdcff', .08)
blok('pgo', 1.40, 1.34, .12, skr, L.gl, (0, .02, .60), (-.10, 0, 0), f=.05)
for q in (-1, 1):
    o = toczone('gog', [(0, 0), (.235, 0), (.25, .03), (.25, .13), (.215, .16), (.19, .12), (0, .10)], pl('#ffc21a', .2), 32, (q * .255, -.70, .66), L.gl); o.rotation_euler = (pi / 2 - .28, 0, 0); o = toczone('szk', [(.195, .115), (.12, .150), (0, .165)], szk, 28, (q * .255, -.70, .66), L.gl); o.rotation_euler = (pi / 2 - .28, 0, 0); k = blok('bly', .035, .02, .14, mat('#ffffff', .3, ems=.8), L.gl, (q * .255 - .07, -.875, .74), (-.28, .6, 0), f=.01)
blok('most', .12, .08, .07, skr, L.gl, (0, -.78, .68), f=.02)
def dz(o): return [o] + [y for x in o.children for y in dz(x)]
for b_, _ in L.nog:
    for o in dz(b_): o.hide_render = True
for o in L.g.children:
    if o.name.split('.')[0] in ('sak', 'sakk', 'kl', 'kl2', 'pas', 'pasb', 'dol') or (o.name.startswith('zat') and sum(v.co.z + o.location.z for v in o.data.vertices) / len(o.data.vertices) < 1.3): o.hide_render = True
WL = {'rura', 'uszy', 'us', 'kont', 'ok', 'oko', 'bl', 'b2', 'pw', 'br', 'bial', 'rz', 'pie'}; M0 = [o for o in bpy.data.objects if o.parent == L.gl and o.name.split('.')[0] in WL]; p0 = set(bpy.data.objects); L.twarz('radosc', um=1.3); M1 = [o for o in bpy.data.objects if o not in p0]
L.reka(-1, (-1.3, -.3, 3.5)); L.reka(1, (1.05, -.9, 1.7))
# ---------- baner: falująca tkanina z napisami ----------
BN = pusty('ban', CALY, (0, 0, -.45)); X0, X1, HB = -5.10, .98, 1.02; FAL = []
def fala(P, t): x = P[:, 0]; u = np.clip((X1 - x) / 2.2, 0, 1); f = 2.1 * x + 9.5 * t; Q = P.copy(); Q[:, 1] += .16 * u * np.sin(f); Q[:, 2] += .055 * u * np.sin(f * .8 + 1.) ; return Q
def faluj(o): me = o.data; n = len(me.vertices); a = np.empty(n * 3); me.vertices.foreach_get('co', a); FAL.append((o, a.reshape(-1, 3)))
def plat(n, x0, x1, z0, z1, y, kol, wciecie=0.):
    u, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 1, 9), indexing='ij'); xl = x0 + wciecie * (1 - np.abs(2 * v - 1)); X = xl + (x1 - xl) * u; Z = z0 + (z1 - z0) * v; P = np.stack([X, np.full_like(X, y), Z], -1).reshape(-1, 3); m = mat(kol, .75, mech=.15, ems=.06) if isinstance(kol, str) else kol; o = siatka(n, P, siec(90, 9), m, rodzic=BN); q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = .05; faluj(o); return o
plat('zlo', X0 - .42, X1 + .05, -HB - .07, HB + .07, .04, '#ffc21a', .45); plat('gor', X0 - .30, X1, .10, HB, 0, '#5b25cf', .36); plat('dol', X0 - .30, X1, -HB, .12, -.02, '#fffaf0', .0)
FT = ImageFont.truetype('fonty/Baloo2Flat.ttf', 200); o_ = tekst('protokolocaleni.online', 1., None, None); bpy.context.view_layer.update(); WSP = FT.getlength('protokolocaleni.online') / 200 / o_.dimensions.x; bpy.data.objects.remove(o_)
def napisz(t, szer, z, m, y, dx=0., dz_=0.):
    o = tekst(t, szer / FT.getlength(t) * 200 * WSP, m, None, (0, 0, 0), gr=.018, faz=.008); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); R = np.array(o.matrix_world.to_3x3()) if 0 else np.array([(1, 0, 0), (0, 0, -1), (0, 1, 0)], float); a = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', a); a = a.reshape(-1, 3) @ R.T; a[:, 0] += (X0 + X1) / 2 + dx; a[:, 1] += y; a[:, 2] += z + dz_; me.vertices.foreach_set('co', a.ravel()); me.update(); bpy.data.objects.remove(o); n = bpy.data.objects.new('nap', me); bpy.context.collection.objects.link(n); n.parent = BN; (me.materials or me.materials.append(m)); faluj(n); return n
cal = FT.getlength('MAKE VIDEOS LIKE THIS!'); w1, w2 = FT.getlength('MAKE VIDEOS') / cal * 5.6, FT.getlength('LIKE THIS!') / cal * 5.6
napisz('MAKE VIDEOS', w1, .545, mat('#fffdf2', .4, lak=.3, ems=.7), -.07, -2.8 + w1 / 2); napisz('LIKE THIS!', w2, .545, mat('#ffcf1a', .4, lak=.3, ems=.55), -.07, 2.8 - w2 / 2); napisz('MAKE VIDEOS LIKE THIS!', 5.60, .545, mat('#26085e', .6), -.045, .035, -.045); napisz('protokolocaleni.online', 5.82, -.47, mat('#14063a', .95, spec=.0) if 0 else mat('#14063a', .95), -.05, -.06)
def scieg(z, kol):
    P, F = [], []
    for i in range(34): x = X0 + .02 + i * .177; n = len(P); P += [(x, -.045, z - .012), (x + .10, -.045, z - .012), (x + .10, -.045, z + .012), (x, -.045, z + .012)]; F.append((n, n + 1, n + 2, n + 3))
    faluj(siatka('sci', np.array(P, float), F, mat(kol, .8, ems=.3), gladka=False, rodzic=BN))
scieg(HB - .075, '#ffc21a'); scieg(-HB + .075, '#5b25cf'); scieg(.055, '#5b25cf')
blok('drag', .09, .09, 2.3, pl('#7a4a22', .5), BN, (X1 + .06, 0, 0), f=.03); lin = mat('#f6ead2', .8)
for z in (-1.05, 1.05): rura('lina', krzywa([(X1 + .06, 0, z - .45), (X1 + .42, 0, z * .55 - .42), (1.62, 0, -.42)], 14), .026, lin, 8, rodzic=CALY)
TA = pusty('tab', BN, (-2.75, -.06, -HB - .02)); [rura('li', [(x, 0, .04), (x * .96, 0, -.30)], .03, lin, 8, rodzic=TA) for x in (-1.15, 1.15)]
blok('tar', 3.15, .16, .74, pl('#ffc21a', .28), TA, (0, 0, -.62), f=.12); blok('tat', 2.98, .17, .57, mat('#e5251d', .4), TA, (0, -.02, -.62), f=.09); tekst('LINK IN BIO', .76, mat('#fffdf2', .4, ems=.7), TA, (0, -.14, -.63), gr=.02, faz=.008); tekst('LINK IN BIO', .76, mat('#5e0808', .6), TA, (.025, -.115, -.665), gr=.015, faz=.008)
for q in (-1, 1): bryla('gwz', .05, .04, .05, pl('#ffc21a', .2), TA, (q * 1.36, -.12, -.62), e=2., k=8)
# ---------- kursor klikający w adres ----------
KU = pusty('kur', CALY, (0, 0, 0)); pk = np.array([(0, 0), (0, -1.0), (.235, -.78), (.40, -1.14), (.56, -1.07), (.40, -.72), (.72, -.70)]) * .78
for sk_, y, m in ((1., 0., mat('#1a1030', .5)), (1., -.05, mat('#ffffff', .3, lak=.6, ems=.5))):
    c = pk if y == 0 else (pk - pk.mean(0)) * .80 + pk.mean(0) + np.array([-.02, .045]); n = len(c); P = np.concatenate([np.column_stack([c[:, 0], np.full(n, y - .06), c[:, 1]]), np.column_stack([c[:, 0], np.full(n, y + .06), c[:, 1]])]); siatka('ku', P, [(0, 1, 2, 6), (2, 3, 4, 5), (2, 5, 6), (13, 9, 8, 7), (12, 11, 10, 9), (13, 12, 9)] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m, gladka=False, rodzic=KU)
KL = pusty('klik', CALY); ry = mat('#ffc21a', .3, ems=1.2)
for a in np.linspace(pi * .62, pi * 1.9, 6) if 0 else (-2.5, -1.9, -1.3, 1.5, 2.0): blok('pro', .055, .05, .20, ry, KL, (.36 * math.sin(a), -.1, .36 * math.cos(a)), (0, a, 0), f=.02)
# ---------- gwiazdki za samolotem ----------
rs = np.random.RandomState(5); GW = []
def gwiazda(r, m, g): a = np.arange(10) * pi / 5; R = np.where(np.arange(10) % 2 == 0, r, r * .48); c = np.stack([R * np.sin(a), R * np.cos(a)], 1); P = np.concatenate([[(0, -.35 * r, 0)], np.column_stack([c[:, 0], 0 * a, c[:, 1]]), [(0, .35 * r, 0)]]); return siatka('gw', P, [(0, 1 + (i + 1) % 10, 1 + i) for i in range(10)] + [(11, 1 + i, 1 + (i + 1) % 10) for i in range(10)], m, gladka=False, rodzic=g)
for i in range(26): o = gwiazda(rs.uniform(.10, .24), mat(('#ffd21f', '#ffffff', '#ff5fa0', '#35d0b0')[i % 4], .3, ems=.35), None); GW.append((o, rs.uniform(-5.0, 4.9), rs.choice([-1, 1]) * rs.uniform(1.25, 1.75) , rs.uniform(0, 6), rs.uniform(-5, 5)))
DY = []; bia = mat('#ffffff', .9, ems=.22, sss=.2)
for i in range(23):
    o = pusty('dym'); [bryla('dy', r_, r_, r_, bia, o, (x_, 0, z_), e=2., k=9) for x_, z_, r_ in ((0, 0, .20), (.17, .05, .15), (-.17, .03, .14), (.04, .15, .14))]; DY.append((o, i * .145 + .05, rs.uniform(-.10, .10), rs.uniform(-.5, .5)))
SX = TOR
Z0 = 5.55; kamera((0, -40, 0), (0, 0, 0), 75, False)
def klatka(t):
    x, z = TOR(t); v = (TOR(t + .02)[0] - TOR(t - .02)[0]) / .04 if t > .02 else 20; sp = math.tanh(v / 16); CALY.scale = (.96,) * 3; CALY.location = (x - .06 + .10 * math.sin(1.7 * (t - .8)) * sm(t, .8, 1.4), 0, Z0 + z + .11 * math.sin(3.3 * t))
    SA.rotation_euler = (.20 + .06 * math.sin(3.3 * t + .8), -.15 * sp + .035 * math.sin(3.3 * t + 1.6), .045 * math.sin(2.3 * t)); SA.location = (3.30, 0, .04 * math.sin(5 * t)); SM.rotation_euler = (t * 31, 0, 0)
    f = 2 * pi * 1.75 * t; L.reka(-1, (-1.35 + .42 * math.sin(f), -.45, 3.6)); L.reka(1, (1.00, -.80, 1.66 + .05 * math.sin(f))); L.gl.rotation_euler = (-.04 + .05 * math.sin(f), .10 * math.sin(f / 2), -.40 + .06 * math.sin(f / 2)); L.szal.rotation_euler = (-.25 + .2 * math.sin(f * 1.3), .45 + .22 * math.sin(f * 1.3 + 1), 0)
    zt = max(.0001, spr(t, .70, 5, 1.8)); TA.scale = (zt * (1 + .05 * math.exp(-((t - 1.70) / .07) ** 2) + .05 * math.exp(-((t - 2.30) / .07) ** 2)),) * 3; TA.rotation_euler = (.10 * math.sin(5 * t), .30 * math.exp(-1.6 * max(0, t - .70)) * math.cos(6 * (t - .70)) + .05 * math.sin(4.2 * t) + .30 * sm(t, 3.15, 3.7), 0)
    u = sm(t, 1.10, 1.58); kl = math.exp(-((t - 1.70) / .06) ** 2) + math.exp(-((t - 2.30) / .06) ** 2); zz = max(.0001, u * (1 - sm(t, 2.62, 2.84))); KU.scale = (zz * (1 - .18 * kl),) * 3; KU.location = (.02 + 1.2 * (1 - u), -.45 + .15 * kl, -1.26 - 1.3 * (1 - u)); kz = max(.0001, max(sm(t, 1.69, 1.80) * (1 - sm(t, 1.90, 2.06)), sm(t, 2.29, 2.40) * (1 - sm(t, 2.50, 2.66)))); KL.scale = (kz * 1.05,) * 3; KL.location = (.02, -.42, -1.26)
    for o, t0_, dz_, ro in DY:
        d = t - t0_; x0_, z0_ = SX(t0_); z = max(.0001, sm(d, 0, .10) * (1 - sm(d, .30, .62)) * (.75 + .9 * max(0, d))) if d > 0 else .0001; o.scale = (z,) * 3; o.location = (x0_ + 3.62 - 1.5 * (1 - math.exp(-3 * max(0, d))), -1.15, Z0 + z0_ - 1.42 + dz_ - .55 * max(0, d)); o.rotation_euler = (0, ro + d, 0)
    for o, gx, gz, r0, vr in GW: op = .15 + (gx + 5) * .045; z = max(.0001, spr(t, op, 5, 2.) * (1 - sm(t, op + .9 + abs(r0) * .16, op + 1.5 + abs(r0) * .16))); z2 = max(.0001, spr(t, 3.12 + (gx + 5) * .040, 6, 2.) * (1 - sm(t, 3.45 + (gx + 5) * .025, 3.93))); z = max(z, z2); o.scale = (z,) * 3; o.location = (gx, .6, Z0 + gz - .25 * max(0, t - op) * .6); o.rotation_euler = (.3, r0 + vr * t, .5 * math.sin(t * 3 + r0))
ob = [CALY, TA, SA, SM, L.gl, L.szal, KU, KL, *[g[0] for g in GW], *[d[0] for d in DY], *L.ram.values()]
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
    s.frame_set(k)
    for o, P in FAL: o.data.vertices.foreach_set('co', fala(P, k / FPS).ravel()); o.data.update()
    zrob(pf); print('KL', k, round(time.time() - t0, 1), flush=True)
print('GOTOWE')
