"""Wstawka PROMOCJA z przezroczystym tłem, 2,5 s, 30 kl./s. python promo.py szer próbki katalog od do [krok]"""
import sys, os, time; from ludek import *
W, SP, KAT, OD, DO = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); KR = int(sys.argv[6]) if len(sys.argv) > 6 else 1; FPS, N = 30, 75
czysto(); ustawienia(W, W * 5 // 4, SP); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; s.render.fps = FPS; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .35
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = hexk('#dfe9ff'); w.node_tree.nodes['Background'].inputs[1].default_value = .6
lampa('SUN', (-4, -7, 7), 3.6, '#ffe6c4', .05, (0, 0, 2)); lampa('AREA', (5, 3, 6), 420, '#ffd08a', 3., (0, 0, 3)); lampa('AREA', (3, -8, 2), 120, '#cfe0ff', 4., (0, 0, 2.5)); s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = -.25
L = ollie3((0, 0, 0), 0, 0, ((0, 0), (0, 0)), mina='smiech', um=1.2)
# druga i trzecia mina, przełączane widocznością
def nowe(f): p = set(bpy.data.objects); f(); return [o for o in bpy.data.objects if o not in p]
WL = {'rura', 'uszy', 'us', 'kont', 'ok', 'oko', 'bl', 'b2', 'pw', 'br', 'bial', 'rz'}; M0 = [o for o in bpy.data.objects if o.parent == L.gl and o.name.split('.')[0] in WL]
M1 = nowe(lambda: L.twarz('radosc', um=1.35)); M2 = nowe(lambda: L.twarz('szok', um=1.2))
L.reka(-1, (-.80, -.18, 3.28), (1, -.2, .1)); L.reka(1, (.80, -.18, 3.28), (1, -.2, .1))
# szyld
T = pusty('szyld', L.g, (0, -.2, 3.58)); HZ = .66; pudlo('ram', 4.05, .22, 1.36, mat('#ffc21a', .22, lak=1., met=.35), (0, .03, HZ), faz=.16, rodzic=T, seg=5); pudlo('tlo', 3.80, .22, 1.12, mat('#e3202c', .28, lak=.8), (0, -.04, HZ), faz=.12, rodzic=T, seg=5)
LIT = []; slowo = 'PROMOCJA!'; bi, zo = mat('#fffdf2', .25, lak=.8, ems=.75), mat('#c9860a', .3, met=.4)
sz = [.43, .44, .46, .56, .46, .42, .33, .45, .24]; sz = [v * .93 for v in sz]; x = -sum(sz) / 2
for c, q in zip(slowo, sz): p = pusty('lit', T, (x + q / 2, -.20, HZ)); tekst(c, 1.06, bi, p, (0, 0, -.015), gr=.035, faz=.014); tekst(c, 1.06, mat('#6e0812', .5), p, (.03, .06, -.05), gr=.03, faz=.03); LIT.append(p); x += q
# żarówki na ramie (dwie grupy migające na zmianę)
ZM = []
for k in range(2): m = bpy.data.materials.new(f'zar{k}'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = hexk('#fff2b0'); b.inputs['Emission Color'].default_value = hexk('#ffe070'); ZM.append((m, b.inputs['Emission Strength']))
P_ = [(x_, z_) for z_ in (.045, 1.275) for x_ in np.linspace(-1.85, 1.85, 13)] + [(x_, z_) for x_ in (-1.96, 1.96) for z_ in (.30, .55, .80, 1.05)]
for i, (a, b) in enumerate(P_): bryla('zar', .052, .045, .052, ZM[i % 2][0], T, (a, -.10, b), e=2., k=8)
# monety z %
zl, zl2 = mat('#ffb800', .2, met=.6, lak=1.), mat('#7a3a06', .4); MON = []
for i, (x_, z_, r, op) in enumerate(((-1.72, 2.35, .46, .30), (1.74, 2.05, .52, .40), (-1.60, .85, .34, .52), (1.62, .72, .30, .60))):
    p = pusty('mon', None, (x_, -.3, z_)); o = toczone('mo', [(0, -.07), (r * .93, -.07), (r, -.04), (r, .04), (r * .93, .07), (r * .86, .07), (r * .84, .045), (0, .045)], zl, 48, (0, 0, 0), p); o.rotation_euler = (pi / 2, 0, 0); o2 = toczone('mo', [(r * .84, .045), (r * .86, .07), (r * .93, .07)], zl, 48, (0, 0, 0), p); o2.rotation_euler = (-pi / 2, 0, 0); tekst('%', r * 1.95, zl2, p, (0, -.065, 0), gr=.03, faz=.01); tekst('%', r * 1.95, zl2, p, (0, .085, 0), (pi / 2, 0, pi), gr=.03, faz=.01); MON.append((p, (x_, -.3, z_), op))
# konfetti
rs = np.random.RandomState(6); KON = []
for i in range(100):
    q = rs.uniform(.06, .10); u, v = np.meshgrid(np.linspace(-1, 1, 5), (-.6, .6), indexing='ij'); o = siatka('kf', np.stack([u * q, v * q, .5 * q * np.cos(u * 2.4)], -1).reshape(-1, 3), siec(5, 2), mat(('#ff4a4a', '#ffd21f', '#25c26a', '#ffffff', '#2f8cff', '#ff5fb0')[i % 6], .4, ems=.12)); a = rs.uniform(0, 2 * pi); KON.append((o, (np.cos(a) * rs.uniform(1.0, 2.15), rs.uniform(.9, 1.6), 2.9 + np.sin(a) * rs.uniform(1.0, 2.1)), rs.rand(3) * 6, rs.uniform(-9, 9, 3), rs.uniform(.10, .26)))
kamera((0, -13.5, 3.05), (0, 0, 2.58), 76, False)
# ---------- ruch ----------
def sm(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def spr(t, t0, k=5.5, f=2.6): d = t - t0; return 0. if d <= 0 else 1 - math.exp(-k * d * 1.6) * math.cos(2 * pi * f * d)
def klatka(t):
    wyj = sm(t, 2.20, 2.46); sk = max(.0001, spr(t, .02) * (1 - wyj ** 1.5) * (1 + .10 * math.sin(pi * sm(t, 2.08, 2.24)))); skok = .22 * math.sin(pi * min(1, max(0, t / .42))) ** .9; f = 2 * pi * 2.1 * max(0, t - .46); od = sm(t, .42, .60) * (1 - sm(t, 2.1, 2.25)); hop = .20 * abs(math.sin(f / 2)) * od; przy = .10 * math.exp(-((t - .47) / .06) ** 2) + .05 * (1 - abs(math.sin(f / 2))) * od + .12 * math.exp(-((t - 2.17) / .06) ** 2)
    L.g.location = (0, 0, skok + hop + .9 * wyj); L.g.scale = (sk * (1 + .6 * przy), sk * (1 + .6 * przy), sk * (1 - przy)); L.g.rotation_euler = (0, .055 * math.sin(f / 2 + .6) * od, -2 * pi * (1 - sm(t, 0, .44)) + .16 * math.sin(f / 2) * od + 2 * pi * .5 * wyj); L.gl.rotation_euler = (-.05 - .10 * math.sin(f) * od, .10 * math.sin(f / 2) * od, .08 * math.sin(f / 2) * od)
    for (b, k), q in zip(L.nog, (-1, 1)): a = max(0, math.sin(f / 2) * q); tk = math.sin(pi * min(1, max(0, t / .42))); b.rotation_euler = (-(.85 * a * od + .7 * tk * (1 if q > 0 else .3)), 0, 0); k.rotation_euler = (1.25 * a * od + 1.2 * tk, 0, 0)
    d = .07 * math.sin(f + .5) * od; [L.reka(q, (q * .82, -.18, 3.27 + d), (1, -.2, .1)) for q in (-1, 1)]; T.location = (0, -.2, 3.57 + d); T.rotation_euler = (.05 * math.sin(f + 1) * od, .045 * math.sin(f / 2 + 2.) * od, 0)
    for i, p in enumerate(LIT): z = max(.0001, spr(t, .34 + .045 * i, 6, 3.)); fa = math.exp(-((t - 1.30 - .05 * i) / .07) ** 2); p.scale = (z * (1 + .18 * fa),) * 3; p.location.z = HZ + .10 * fa; p.rotation_euler = (0, (1 - min(1, z)) * .8, 0)
    for i, (m, e) in enumerate(ZM): e.default_value = .6 + 5.5 * (int(t * 7) % 2 == i)
    for i, (p, c, op) in enumerate(MON): z = max(.0001, spr(t, op, 5, 2.4) * (1 - sm(t, 2.12 + .03 * i, 2.34 + .03 * i))); p.scale = (z,) * 3; u = sm(t, op, op + .25); p.location = (c[0] * (.3 + .7 * u), c[1], c[2] + .10 * math.sin(4 * t + i * 2)); p.rotation_euler = (0, .12 * math.sin(3 * t + i), (t - op) * 4.2 + i * .9 if i % 2 else -(t - op) * 4.2 + i)
    for o, c, r0, vr, opz in KON: d = max(0, t - .36); u = 1 - math.exp(-5.5 * d); o.scale = (max(.0001, min(1, d * 9) * (1 - sm(t, 1.25 + opz * 2.4, 1.75 + opz * 2.4))),) * 3; o.location = (c[0] * u, c[1], 2.9 + (c[2] - 2.9) * u - .28 * d * d); o.rotation_euler = tuple(r0 + vr * d)
ob = [L.g, L.gl, T, *LIT, *[m[0] for m in MON], *[k[0] for k in KON], *[x for bk in L.nog for x in bk], *L.ram.values()]
for o in L.ram.values(): o.rotation_mode = 'QUATERNION'
pop = {}
for k in range(-1, N + 1):
    klatka(k / FPS)
    for o in ob:
        o.keyframe_insert('location', frame=k); o.keyframe_insert('scale', frame=k)
        if o.rotation_mode == 'QUATERNION':
            q = o.rotation_quaternion.copy(); (o.name in pop and q.make_compatible(pop[o.name])); pop[o.name] = q; o.rotation_quaternion = q; o.keyframe_insert('rotation_quaternion', frame=k)
        else: o.keyframe_insert('rotation_euler', frame=k)
    [e.keyframe_insert('default_value', frame=k) for m, e in ZM]; t = k / FPS; mi = 2 if t < .42 else 0 if t < 1.15 else 1
    for i, G in enumerate((M0, M1, M2)):
        for o in G: o.hide_render = i != mi; o.keyframe_insert('hide_render', frame=k)
for a in bpy.data.actions:
    for c in a.fcurves:
        for p in c.keyframe_points: p.interpolation = 'LINEAR' if 'hide' not in c.data_path else 'CONSTANT'
os.makedirs(KAT, exist_ok=True); t0 = time.time()
for k in range(OD, DO, KR):
    pl = f'{KAT}/{k:04d}.png'
    if os.path.exists(pl): continue
    s.frame_set(k); zrob(pl); print('KL', k, round(time.time() - t0, 1), flush=True)
print('GOTOWE')
