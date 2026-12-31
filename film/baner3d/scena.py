"""baner kanału w 3D: scena.py A|B pion|poziom [skala] [próbki] -> tmp/<nazwa>.png + _maski.png"""
import sys, os, math; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../blend3d'); from sety import *
import baza; VER, UKL = sys.argv[1], sys.argv[2]; SK = float(sys.argv[3]) if len(sys.argv) > 3 else .4; PR = int(sys.argv[4]) if len(sys.argv) > 4 else 12
PI = UKL == 'pion'; W, H = (1080, 1920) if PI else (2560, 1440); AS = W / H; T_ = D + '/tex/'; czysto(); ustawienia(int(W * SK), int(H * SK), PR, 5); s = bpy.context.scene; s.cycles.use_light_tree = True; s.cycles.denoising_quality = 'HIGH'; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('TR', 2)); s.cycles.sample_clamp_direct = 0
MM, HZ = (28, .80) if VER == 'A' and PI else (28, .74) if VER == 'A' else (35, .90) if PI else (35, .86); KZ = 1.7
cam = kamera((0, 0, KZ), (0, 50, KZ), MM, False); cam.data.shift_y = HZ - .5; hd = lambda d: 36 / MM * d
def P(u, v, d): return V((u - .5) * AS * hd(d), d, KZ + (HZ - v) * hd(d))
def grupa(o, mgla=1., napis=0.): 
    for q in ([o] if not isinstance(o, (list, tuple)) else o): q.color = (0, mgla, napis, 1)
    return o
def fasada(plik, x, y, z, w, h, ob=0., gl=11., sw=2.2, dach=True):
    g = pusty('bl', None, (x, y, z)); g.rotation_euler = (0, 0, ob); m = M('fas'); a = m.obraz(T_ + plik + '.png'); e = m.obraz(T_ + plik + '_e.png'); m.pb(kol=a.outputs[0], szor=.85, em=e.outputs[0], ems=sw, norm=m.bump(a.outputs[0], .35, .05)); O = []
    O.append(plaszcz('f', [(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], m.m, rodzic=g)); k = m_tynk('#6d6763')
    for q in (-1, 1): m2 = M('bok'); a = m2.obraz(T_ + 'el3.png'); e = m2.obraz(T_ + 'el3_e.png'); m2.pb(kol=a.outputs[0], szor=.9, em=e.outputs[0], ems=sw); pt = [(q * w / 2, 0, 0), (q * w / 2, gl, 0), (q * w / 2, gl, h), (q * w / 2, 0, h)]; O.append(plaszcz('b', pt, m2.m, rodzic=g))
    O.append(pudlo('dach', w + .5, gl + .5, .7, k, (0, gl / 2, h + .2), faz=.05, rodzic=g)); O.append(pudlo('kom', 3, 3, 2, k, (w * .22, gl / 2, h + 1.4), faz=.05, rodzic=g))
    if dach:
        c = m_zwykly('#15110f', .5, met=.6)
        for i in range(int(w / 3.2)): X = -w / 2 + 1.5 + i * 3.1 + hsh(i + x) * 1.4; hh = 1.6 + 1.6 * hsh(i * 3 + y); O.append(rura('an', [(X, 1.2, h), (X, 1.2, h + hh)], .035, c, 6, rodzic=g)); O += [rura('an', [(X - .7 + j * .1, 1.2, h + hh - j * .28), (X + .7 - j * .1, 1.2, h + hh - j * .28)], .025, c, 5, rodzic=g) for j in range(4)]
    return grupa(O)
def oko(c, r, plik, sz=1.22, mgla=.12, sw=.7, ob=(0, 0)):
    nt, np_ = 90, 128; th = np.linspace(0, pi, nt)[:, None]; fi = np.linspace(0, 2 * pi, np_, endpoint=False)[None]; q = 1 if plik == 'okoL' else -1; ix, iy = q * .04, .05; u = np.sin(th) * np.cos(fi); w = np.sin(th) * np.sin(fi); y = -np.cos(th) * np.ones_like(fi); a = np.minimum(th / (pi / 2), 1.) * .5; U = a * np.cos(fi); W_ = a * np.sin(fi)
    b = np.hypot(U - ix, W_ + iy) / .155; k = 1 + .085 * np.sqrt(np.clip(1 - (b / 1.12) ** 2, 0, 1)); v = np.stack([u * k * r, y * k * r, w * k * r * sz], -1).reshape(-1, 3); f = siec(nt, np_, zv=True); m = M('ok'); t = m.obraz(T_ + plik + '.png'); e = m.obraz(T_ + plik + '_e.png'); m.pb(kol=t.outputs[0], szor=.32, lak=1., lakr=.03, sss=.08, ssss=r * .08, sssr=(1, .3, .2), em=e.outputs[0], ems=sw, norm=m.bump(t.outputs[0], .25, r * .02))
    o = siatka('oko', v, f, m.m, uv=np.stack([.5 + U, .5 + W_], -1).reshape(-1, 2)); o.location = c; o.rotation_euler = (ob[0] + math.atan2(c[2] - KZ, c[1]) * .93, 0, ob[1] - math.atan2(c[0], c[1]) * .8); return grupa(o, mgla)
def litery(t, u0, u1, v0, v1, d, mat, gr=.5, mgla=.0, bok=None, sr=False):
    f = bpy.data.fonts.load(D + '/Anton-Regular.ttf', check_existing=True); c = bpy.data.curves.new('n', 'FONT'); c.body = t; c.font = f; c.align_x = 'LEFT'; c.extrude = .10; c.bevel_depth = .007; c.bevel_resolution = 3; c.offset = .003; c.space_character = 1.10; o = bpy.data.objects.new('nap', c); bpy.context.collection.objects.link(o); c.materials.append(mat); c.body = 'H'; bpy.context.view_layer.update(); kap = np.array(o.bound_box)[:, 1].max(); c.body = t; bpy.context.view_layer.update(); b = np.array(o.bound_box); x0, y0 = b[:, 0].min(), b[:, 1].min(); x1 = b[:, 0].max()
    a, z = P(u0, v1, d), P(u1, v0, d); kx = (z[0] - a[0]) / (x1 - x0); kz = (z[2] - a[2]) / kap; o.rotation_euler = (pi / 2, 0, 0); o.scale = (kx, kz, gr / .12); o.location = (a[0] - x0 * kx, d, a[2]); return grupa(o, mgla, 1.)
def bialy(): m = M('bia'); n = m.szum(4, 8, rough=.7); k = m.mix(m.rampa(n, (.36, '#a59a90'), (.50, '#f6f0e6')), '#ffffff', '#ffffff', 'MULTIPLY'); m.pb(kol=k, szor=.35, lak=.5, lakr=.15, em=hexk('#fff2e6'), ems=.22, norm=m.bump(n, .18, .02)); return m.m
def czerw(): m = M('cze'); n = m.szum(4, 8, rough=.7); k = m.rampa(n, (.34, '#6a040c'), (.50, '#d00414')); m.pb(kol=k, szor=.45, spec=.25, lak=.25, lakr=.10, em=hexk('#ff0f22'), ems=.42, norm=m.bump(n, .18, .02)); return m.m
def postac(x, y, h, typ, i=0, obr=0.):
    """czarna sylwetka 3D (własne postacie kanału)"""
    m = m_zwykly('#0b0708', .75, szumk=.2); g = pusty('po', None, (x, y, 0)); g.scale = (h,) * 3; g.rotation_euler = (0, 0, obr); O = []; A = O.append; oc = m_zwykly('#ff2a20', .3, ems=9.)
    def noga(q, r=.034, z=.48): A(rura('n', krzywa([(q * .055, 0, z), (q * .06, -.01 * q, z / 2), (q * .062, 0, .02)], 10), np.linspace(r, r * .7, 10), m, 10, rodzic=g)); A(kula('b', 1, m, g, (q * .064, -.03, .018), (.03, .06, .02), 10))
    def reka(P_, r=.022): A(rura('r', krzywa(P_, 16), np.linspace(r, r * .7, 16), m, 10, rodzic=g)); e = V(*P_[-1]); k = e - V(*P_[-2]); k = k / np.linalg.norm(k); [A(rura('pal', [e, e + k * .05 + V((j - 1.5) * .012, 0, 0), e + k * .10 + V((j - 1.5) * .020, 0, 0)], [.007, .005, .001], m, 5, rodzic=g)) for j in range(4)]
    def oczy(z, dx=.022, y=-.06, r=.0065): [A(kula('o', r, oc, g, (q * dx, y, z), seg=8)) for q in (-1, 1)]
    if typ == 'kapelusz': A(toczone('p', [(0, .10), (.125, .10), (.11, .40), (.075, .62), (.085, .74), (.05, .80), (.028, .83)], m, 24, rodzic=g)); [noga(q, .022, .3) for q in (-1, 1)]; A(kula('g', 1, m, g, (0, 0, .87), (.045, .05, .058), 18)); A(toczone('k', [(.17, .905), (.16, .915), (.062, .915), (.052, .985), (0, .995)], m, 28, rodzic=g)); [reka([(q * .08, 0, .76), (q * .12, -.02, .55), (q * .11, -.05, .34)]) for q in (-1, 1)]; oczy(.875)
    elif typ == 'rogi':
        [noga(q, .03, .46) for q in (-1, 1)]; A(toczone('p', [(0, .40), (.075, .42), (.06, .52), (.10, .70), (.09, .77), (.03, .80)], m, 20, rodzic=g)); A(kula('g', 1, m, g, (0, -.02, .835), (.04, .055, .055), 16)); [reka([(q * .09, 0, .74), (q * .17, -.02, .52), (q * .15, -.06, .24)], .02) for q in (-1, 1)]; oczy(.845, .018, -.066)
        for q in (-1, 1): A(rura('ro', krzywa([(q * .02, 0, .88), (q * .07, 0, .94), (q * .08, 0, 1.02), (q * .06, 0, 1.10)], 14), np.linspace(.012, .003, 14), m, 8, rodzic=g)); [A(rura('ro', krzywa(k, 8), np.linspace(.008, .002, 8), m, 6, rodzic=g)) for k in ([(q * .066, 0, .935), (q * .11, 0, .95), (q * .14, 0, 1.0)], [(q * .08, 0, 1.0), (q * .11, 0, 1.03), (q * .12, 0, 1.08)])]
    elif typ == 'wlosy': A(toczone('p', [(0, .0), (.20, .01), (.15, .20), (.09, .50), (.085, .68), (.05, .76), (.03, .80)], m, 26, rodzic=g)); A(toczone('w', [(.10, .52), (.105, .70), (.085, .88), (.05, .955), (0, .97)], m, 20, rodzic=g)); [reka([(q * .07, 0, .72), (q * .19, -.04, .74), (q * .31, -.08, .70)], .02) for q in (-1, 1)]; oczy(.86, .024, -.092)
    elif typ == 'worek': [noga(q) for q in (-1, 1)]; A(toczone('p', [(0, .36), (.10, .38), (.09, .55), (.115, .72), (.06, .80), (.03, .82)], m, 22, rodzic=g)); A(kula('g', 1, m, g, (0, -.02, .865), (.045, .05, .055), 16)); A(toczone('k', [(.12, .895), (.11, .905), (.055, .91), (.045, .965), (0, .97)], m, 24, rodzic=g)); A(kula('wor', 1, m, g, (.17, .06, .56), (.13, .12, .17), 20)); reka([(.10, 0, .74), (.17, -.05, .72), (.16, -.02, .70)]); reka([(-.10, 0, .74), (-.15, -.03, .55), (-.13, -.06, .40)]); oczy(.868)
    else: [noga(q, .05, .4) for q in (-1, 1)]; A(toczone('p', [(0, .28), (.17, .30), (.16, .55), (.13, .68), (.06, .74)], m, 22, rodzic=g)); A(kula('g', 1, m, g, (0, .01, .86), (.115, .12, .135), 22)); [A(rura('r', krzywa([(q * .13, 0, .66), (q * .19, 0, .48), (q * .17, -.03, .32)], 10), .042, m, 10, rodzic=g)) for q in (-1, 1)]; oczy(.85, .042, -.112, .013)
    return grupa(O, .6)
def palec(x, y, z, L, r, wz, k):
    """szpon wczepiony w krawędź dachu"""
    pt = [V(x, y + L * .8, z + r * 1.0), V(x, y + L * .15, z + r * 2.3 + L * .16), V(x, y - r * 1.4, z + r * 1.0), V(x + wz, y - r * 1.9, z - L * .42)]; q = krzywa(pt, 40); f = np.linspace(0, 1, 40); R = r * (1.06 - .38 * f + .20 * np.exp(-((f - .34) / .07) ** 2) + .16 * np.exp(-((f - .66) / .06) ** 2)); o = rura('pal', q, R, k[0], 20, sub=1); e = q[-1]; pz = rura('paz', krzywa([e + V(0, -r * .3, r * .5), e + V(wz * .1, -r * .8, -r * 1.0), e + V(wz * .2, -r * .25, -r * 2.6)], 14), np.linspace(r * .56, r * .03, 14), k[1], 12, sy=.6); return grupa([o, pz], .25)
SKM = M('skpot'); n = SKM.szum(1.1, 10, rough=.74, dist=.9); n2 = SKM.w('TexVoronoi'); n2.feature = 'DISTANCE_TO_EDGE'; n2.inputs['Scale'].default_value = 1.7; SKM.t.links.new(SKM.w('TexCoord').outputs['Object'], n2.inputs['Vector']); SKM.pb(kol=SKM.rampa(n, (.3, '#070304'), (.7, '#241213')), szor=SKM.rampa(n, (.3, (.3,) * 3 + (1,)), (.7, (.65,) * 3 + (1,))), spec=.5, norm=SKM.bump(SKM.math('MINIMUM', n2.outputs[0], .12), 1., 1.2, SKM.bump(n, 1., .7))); SKM = SKM.m
PAZ = m_zwykly('#1a0f0c', .22, lak=.8)
def ziemia(mokro=.12):
    m = M('zie'); a = m.szum(.35, 6, rough=.6); b = m.szum(9, 4); r = m.rampa(a, (.42, (.03,) * 3 + (1,)), (.62, (.42,) * 3 + (1,))); m.pb(kol=m.rampa(b, (.3, '#0b0a0c'), (.7, '#221e20')), szor=r, spec=.6, norm=m.bump(b, .22, .02)); return grupa(plaszcz('zi', [(-160, -3, 0), (160, -3, 0), (160, 200, 0), (-160, 200, 0)], m.m))
def latarnia_(x, y, q, h=6.2, moc=260):
    k = m_zwykly('#141112', .5, met=.5); O = [rura('l', krzywa([(x, y, 0), (x, y, h * .8), (x + q * .3, y, h), (x + q * 1.3, y, h + .15)], 24), np.linspace(.10, .05, 24), k, 10), pudlo('kl', .75, .3, .14, k, (x + q * 1.6, y, h + .15), faz=.04), kula('za', 1, m_zwykly('#ffc27a', .3, ems=30.), None, (x + q * 1.6, y, h + .05), (.26, .12, .06), 12)]; lampa('SPOT', (x + q * 1.6, y, h), moc * 6, '#ffb060', .15, (x + q * 1.6, y, 0), kat=1.9); return grupa(O)
w_ = bpy.data.worlds.new('w'); s.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = hexk('#3a0a16'); w_.node_tree.nodes['Background'].inputs[1].default_value = .55; ziemia()
if VER == 'A':   # oczy nad ulicą między blokami
    if PI: dE = 62; e1, e2 = P(.262, .245, dE), P(.738, .245, dE); r = .225 * AS * hd(dE)
    else: dE = 62; r = .127 * hd(dE); e1, e2 = P(.2715, .492, dE), P(.2715 + .1445, .492, dE)
    oko(e1, r, 'okoL', ob=(.03, .06)); oko(e2, r, 'okoP', ob=(.03, -.06)); m = (e1 + e2) / 2
    if PI: L = [('el1', -14.2, 25, 14, 16, .95), ('el2', 14.2, 24, 14, 17, -.95), ('el2', -17, 44, 18, 18, .6), ('el1', 17, 43, 18, 19, -.6), ('el1', -30, 74, 34, 15, 0), ('el2', 4, 78, 30, 13, 0), ('el1', 34, 74, 34, 16, 0)]
    else: L = [('el1', -28, 24, 17, 22, .85), ('el2', 28, 24, 17, 23, -.85), ('el2', -52, 44, 24, 24, .5), ('el1', 42, 43, 24, 25, -.5), ('el1', -58, 80, 40, 17, 0), ('el2', -14, 82, 40, 11, 0), ('el1', 28, 80, 40, 14, 0), ('el2', 70, 78, 36, 20, 0)]
    for i, (p, x, y, b, h, ob) in enumerate(L): fasada(p, x, y, 0, b, h, ob, 9, 2.6)
    if PI: dT = 13; litery('PROTOKÓŁ', .045, .955, .468, .598, dT, bialy(), .16); litery('OCALENI', .045, .955, .614, .757, dT, czerw(), .16)
    else: dT = 13; litery('PROTOKÓŁ', .497, .799, .380, .497, dT, bialy(), .09); litery('OCALENI', .497, .799, .514, .640, dT, czerw(), .09)
    if PI: F = [(-3.05, 11.2, 2.35, 'kapelusz'), (3.05, 11.2, 2.2, 'rogi'), (-1.62, 10.0, 1.75, 'wlosy'), (1.55, 9.8, 1.8, 'worek'), (-.38, 9.2, 1.22, 'dziecko'), (.42, 9.0, 1.08, 'dziecko')]
    else: F = [(-9.3, 12.5, 4.1, 'kapelusz'), (9.4, 12.5, 4.0, 'rogi'), (-6.4, 11, 2.0, 'wlosy'), (6.4, 11, 2.0, 'worek'), (-1.0, 9.6, 1.2, 'dziecko'), (-.1, 9.4, 1.06, 'dziecko'), (3.4, 11, 1.7, 'kapelusz'), (-3.5, 11, 1.8, 'rogi')]
    [postac(*f, i=i) for i, f in enumerate(F)]; latarnia_(-4.6 if PI else -14.5, 17, 1); latarnia_(4.8 if PI else 12, 27, -1)
    lampa('AREA', m + V(-r * 1.3, -r * 3.2, r * 2.2), 21000 * (r / 9.7) ** 2, '#fff0e4', r * 1.6, m); lampa('AREA', m + V(r * 3.6, r * .5, -r * 1.2), 9000 * (r / 9.7) ** 2, '#ff1828', r * 2, m).visible_glossy = False; lampa('AREA', m + V(-r * 3.6, r * .5, -r * .9), 9000 * (r / 9.7) ** 2, '#ff1828', r * 2, m).visible_glossy = False
    lampa('AREA', (0, 48, 14), 9000, '#ff1c2c', 22, (0, 12, 0)).visible_glossy = False; lampa('AREA', (-1.5, 2.5, 10), 800, '#ffe6d2', 4, P(.5 if PI else .66, .6, 13)); lampa('AREA', (0, 30, 2.5), 1300, '#ff2234', 9, (0, 9, 1)).visible_glossy = False
else:            # potwór zagląda zza dachu
    dB = 40; vR = .455 if PI else .655; roof = P(.5, vR, dB)[2]; zD = 0
    if PI: dE = 46.5; r = .213 * AS * hd(dE); e1, e2 = P(.285, .285, dE), P(.715, .285, dE)
    else: dE = 46.5; r = .127 * hd(dE); e1, e2 = P(.2730, .500, dE), P(.2730 + .1445, .500, dE)
    oko(e1, r, 'okoL', ob=(.10, .08), mgla=.05); oko(e2, r, 'okoP', ob=(.10, -.08), mgla=.05); m = (e1 + e2) / 2; sze = abs(e2[0] - e1[0]) / 2 + r
    v, f = [], None; g = kula('leb', 1, SKM, None, m + V(0, r * 1.15, r * .1), (sze * 1.22, r * 1.25, r * 1.95), 64); grupa(g, .35)
    for c in (e1, e2):   # powieki
        nt, np_ = 30, 60; th = np.linspace(.0, 1.22, nt)[:, None]; fi = np.linspace(0, 2 * pi, np_, endpoint=False)[None]; R = r * 1.075; v = np.stack([R * np.sin(th) * np.cos(fi), R * np.sin(th) * np.sin(fi), R * 1.22 * np.cos(th) * np.ones_like(fi)], -1).reshape(-1, 3); q = 1 if c[0] < m[0] else -1; ca, sa = math.cos(q * .16), math.sin(q * .16); v = v @ np.array([[ca, 0, -sa], [0, 1, 0], [sa, 0, ca]]); o = siatka('pow', v, siec(nt, np_, zv=True), SKM, sub=1); mo = o.modifiers.new('g', 'SOLIDIFY'); mo.thickness = r * .05; o.location = c; o.rotation_euler = (.30 + math.atan2(c[2] - KZ, c[1]) * .9, 0, 0); grupa(o, .1)
    hB = roof; wB = hB / 7 * 20 * 1.02
    for k in (-1, 0, 1): fasada('elB', k * (wB + 3.2), dB, 0, wB, hB, 0, 10, 2.0)
    zd = r * .16
    for q in (-1, 1):
        X0 = m[0] + q * (sze * (.80 if PI else .98 if q < 0 else .74))
        for j in range(4): palec(X0 + (j - 1.5) * zd * (2.6 if PI or q < 0 else 2.0), dB - .2, roof + .35, r * ((.62 if PI else .52 if q < 0 else .42) - .05 * abs(j - 1.5)), zd, (j - 1.5) * zd * .35, (SKM, PAZ))
    if PI: dT = 37; litery('PROTOKÓŁ', .055, .945, .520, .650, dT, bialy(), .5); litery('OCALENI', .055, .945, .667, .803, dT, czerw(), .5)
    else:
        dT = 39; litery('PROTOKÓŁ', .503, .799, .372, .488, dT, bialy(), .5); litery('OCALENI', .503, .799, .505, .630, dT, czerw(), .5); k = m_zwykly('#1c1614', .5, met=.7); a, b = P(.500, .66, dT + 1.4), P(.803, .368, dT + 1.4); O = [rura('st', [(x, dT + 1.4, a[2]), (x, dT + 1.4, b[2])], .09, k, 6) for x in np.linspace(a[0], b[0], 9)] + [rura('st', [(a[0], dT + 1.4, z), (b[0], dT + 1.4, z)], .08, k, 6) for z in np.linspace(a[2], b[2], 6)] + [rura('st', [(x, dT + 1.4, a[2]), (x, dT + 5, a[2]), (x, dT + 1.5, b[2])], .07, k, 6) for x in np.linspace(a[0], b[0], 5)]; grupa(O, .2)
    if PI: F = [(-6.9, 28, 4.6, 'kapelusz'), (6.9, 28, 4.4, 'rogi'), (-4.0, 27, 3.3, 'wlosy'), (4.0, 27, 3.3, 'worek'), (-1.0, 25, 2.1, 'dziecko'), (.9, 25, 1.9, 'dziecko')]
    else: F = [(-17, 24, 4.4, 'kapelusz'), (17, 24, 4.4, 'rogi'), (-11, 23, 2.9, 'wlosy'), (11, 23, 2.9, 'worek'), (-3.4, 22, 1.9, 'dziecko'), (-1.4, 22, 1.7, 'dziecko'), (5, 23, 2.6, 'kapelusz')]
    [postac(*f, i=i) for i, f in enumerate(F)]; [latarnia_(x, 33, q, 5.5, 420) for x, q in (() if PI else ((-24, 1), (-8, 1), (9, -1), (25, -1)))]
    lampa('AREA', m + V(-r * .8, -r * 4.2, r * 1.6), 19000 * (r / 9) ** 2, '#fff0e4', r * 1.5, m); lampa('AREA', m + V(r * 3.2, -r * .9, -r * .3), 15000 * (r / 9) ** 2, '#ff1828', r * 1.6, m); lampa('AREA', m + V(-r * 3.2, -r * .9, -r * .3), 15000 * (r / 9) ** 2, '#ff1828', r * 1.6, m); lampa('AREA', m + V(0, r * 5, r * 3.2), 90000 * (r / 9) ** 2, '#ff2030', r * 3, m)
    tx = P(.5 if PI else .684, .69 if PI else .5, dT); lampa('AREA', tx + V(-6, -14, 9), 4200, '#ffe8d8', 5, tx); lampa('AREA', tx + V(0, 1.0, -1.5), 1800, '#ff1424', 14, tx + V(0, 8, -1.5), rozy=6); lampa('AREA', (0, 36, 3.5), 6500, '#ff2234', 16, (0, 24, 1.5), rozy=4).visible_glossy = False; lampa('AREA', (0, 10, 24), 7000, '#ff5058', 20, (0, 40, 8))
O_ = D + f'/tmp/{VER}_{UKL}'; zrob(O_ + '.png')
# ---- maski: R głębia, G podatność na mgłę, B napis
M_ = M('mas'); c = M_.w('CameraData'); o = M_.w('ObjectInfo'); sp = M_.w('SeparateColor'); M_.t.links.new(o.outputs['Color'], sp.inputs[0]); cb = M_.w('CombineColor'); M_.t.links.new(M_.math('MULTIPLY', c.outputs['View Z Depth'], 1 / 120), cb.inputs[0]); M_.t.links.new(sp.outputs[1], cb.inputs[1]); M_.t.links.new(sp.outputs[2], cb.inputs[2]); em = M_.w('Emission'); M_.t.links.new(cb.outputs[0], em.inputs[0]); M_.t.links.new(em.outputs[0], M_.o.inputs[0])
s.view_layers[0].material_override = M_.m; s.cycles.use_denoising = False; s.cycles.samples = 8; s.cycles.use_adaptive_sampling = False; w_.node_tree.nodes['Background'].inputs[1].default_value = 1; w_.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 0, 1); s.view_settings.view_transform = 'Raw'; s.view_settings.look = 'None'; s.view_settings.exposure = 0; s.render.image_settings.color_depth = '16'; s.sequencer_colorspace_settings.name = 'sRGB'; zrob(O_ + '_m.png')
