"""Klatka 1: Milo na urodzinach dziadka Otto. python klatka1.py szer próbki plik [x0 x1 y0 y1]"""
import sys; from miasto import *; from klocki import *; import klocki
W = int(sys.argv[1]); SP = int(sys.argv[2]); PL = sys.argv[3]; czysto(); ustawienia(W, W * 16 // 9, SP); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; niebo(.85)
if len(sys.argv) > 4: a = list(map(float, sys.argv[4:8])); r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = a
gront(); KADR = os.environ.get('KADR', 'hak')
# ---- miasteczko ----
piekarnia(4.1, 9.6, -.30); wieza(-.9, 15.5, 11.2); dom(-5.0, 10.0, 4.2, 5.0, '#8fd0e8', '#e8743a', .32, 2, '#f0a030', swiat=((1, 0),)); dom(-9.2, 13.5, 4.2, 5.6, '#ffb3a0', '#5a78c8', .3, 2); dom(9.6, 13.5, 4.4, 5.8, '#c8b0f0', '#3fa88a', -.3, 2, '#e85a7a'); dom(2.6, 19.5, 4.6, 5.6, '#ffe08a', '#d8503a', 0, 2); dom(-4.9, 20.0, 4.2, 6.4, '#bfe6a8', '#8a5ac8', 0, 2)
wzgorze()
for x, y, z in ((-2.9, 11.0, 1.05), (1.25, 12.6, 1.15), (7.6, 10.8, 1.1), (-7.4, 9.4, 1.0), (.4, 17.5, 1.3)): drzewo(x, y, z, ('#6cc24f', '#8ccf4a', '#55ab50')[int(abs(x * 3)) % 3])
for x, y, z, q in ((-6, 40, 21, 2.4), (8, 46, 27, 2.8), (-14, 44, 30, 2.2), (1, 50, 33, 2.)): chmura(x, y, z, q)
girlanda((-5.5, 5.5, 6.6), (5.0, 6.6, 6.0), .9, 17, s=.42); girlanda((-4.6, 2.4, 5.6), (4.4, 3.2, 6.3), .55, 20, True); girlanda((-5.5, 9.0, 6.2), (3.0, 8.4, 7.4), .8, 18, s=.38); latarnia(-3.25, 6.6); latarnia(3.5, 6.9)
# ---- stół i tort ----
ob = tkan('#4fc0c6', 20, .3); TX_, TY_ = .85, -.35; n = 160; a = np.arange(n) * 2 * pi / n; v = np.linspace(0, 1, 14)[:, None]; R = 1.95 + .10 * v + (.02 + .13 * v) * np.cos(a * 15) * v; zz = 1.02 - .95 * v; P = np.stack([R * np.cos(a), R * np.sin(a), zz + 0 * a], -1); top = np.stack([.01 * np.cos(a), .01 * np.sin(a), 0 * a + 1.03], -1)[None]; o = siatka('obr', np.concatenate([top, P]).reshape(-1, 3), siec(15, n, zv=True), ob); o.location = (TX_, TY_, 0); rura('lam', np.stack([2.055 * np.cos(a) + TX_, 2.055 * np.sin(a) + TY_, 0 * a + .22], 1), .03, mat('#fff6e0', .6), 10)
tg, H = tort((TX_, TY_, 1.13))
# ---- dziadek: stoi za tortem na podeście, pochylony, dmucha ----
ot = dziadek((1.05, 1.45, 1.10), -.12, usta='dmucha', patrz=(-.2, -.8), brwi=(.4, .1)); ot.g.scale = (1.18,) * 3; ot.g.rotation_euler = (.17, 0, -.12); ot.gl.rotation_euler = (.08, .05, 0); ot.reka(-1, (-1.25, -1.0, 1.55)); ot.reka(1, (1.30, -.9, 1.60))
# ---- Milo z przodu ----
mi = milo((-.72, -2.7, 0), .16, usta='wow', patrz=(.1, .05), brwi=(.8, .05)); mi.gl.rotation_euler = (-.03, -.07, .05); mi.reka(1, (1.42, -.30, 3.4)); mi.reka(-1, (-1.30, -.35, 3.4))
# ---- goście ----
exec(open(TU + '/goscie.py').read())
for x, y, w, h, k, k2, a in ((1.62, -3.0, .50, .46, '#35b6c8', '#ffd23f', .2), (1.30, -2.42, .42, .36, '#8d5bd8', '#ff8fc0', -.25), (-.05, -2.7, .46, .38, '#ffd23f', '#e5395a', -.1), (-2.5, -2.0, .7, .6, '#ff6f91', '#fff6e0', .3)):
    g = pusty('pr', None, (x, y, 0)); g.rotation_euler = (0, 0, a); pudlo('p', w, w, h, mat(k, .45, lak=.3), (0, 0, h / 2), faz=.03, rodzic=g); pudlo('w', w + .06, w + .06, .12, mat(k, .45, lak=.3), (0, 0, h - .02), faz=.03, rodzic=g); wm = mat(k2, .3, lak=.6); pudlo('t1', .10, w + .08, h + .06, wm, (0, 0, h / 2 + .02), faz=.01, rodzic=g); pudlo('t2', w + .08, .10, h + .06, wm, (0, 0, h / 2 + .02), faz=.01, rodzic=g)
    for q in (-1, 1): rura('ko', krzywa([(0, 0, h + .05), (q * .16, -.02, h + .22), (q * .26, 0, h + .14), (q * .12, .02, h + .05), (0, 0, h + .05)], 24), .045, wm, 12, sy=.5, rodzic=g)
[L.zrob_rece() for L in klocki.WSZ]
# ---- konfetti ----
rs = np.random.RandomState(9); K = ['#ff5a5f', '#ffd23f', '#35c0c8', '#8d5bd8', '#7ccf4f', '#ff8fc0']
for i in range(110):
    p = (rs.uniform(-3.6, 3.8), rs.uniform(-3.2, 6), rs.uniform(1.5, 7.)); 
    if abs(p[0] + .86) < 1.0 and p[1] < -1.2 and p[2] < 3.7: continue
    w = rs.uniform(.035, .06); u, vv = np.meshgrid(np.linspace(-1, 1, 5), (-.6, .6), indexing='ij'); o = siatka('kf', np.stack([u * w, vv * w, .35 * w * np.cos(u * 2.4)], -1).reshape(-1, 3), siec(5, 2), mat(K[i % 6], .45)); o.location = p; o.rotation_euler = rs.rand(3) * 6
lampa('SUN', (-6, -5.5, 7.0), 4.6, '#ffdca0', .03, (0, 0, 1.5)); lampa('AREA', (1.5, -9, 4.5), 85, '#fff0e0', 4., (-.5, -2, 2.4)); lampa('AREA', (5., 4.0, 6.0), 300, '#ffc070', 2., (0, 0, 2.6)); lampa('POINT', (TX_, TY_ + .2, 1.13 + H + .6), 14, '#ffb060', .3)
if KADR == 'hak': kamera((.02, -9.6, 3.6), (.16, 0, 3.0), 34, (-.72, -3.1, 2.8), 2.2)
else: kamera((.6, -13.5, 6.6), (.3, 4, 3.6), 30, (.6, 0, 2.6), 4.5)
s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = -.02
import time; t = time.time(); zrob(PL); print('GOTOWE', time.time() - t)
