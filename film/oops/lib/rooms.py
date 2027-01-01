"""Indoor sets and party props"""
from .core import *; from .town import B, P, window, lamp
def room(t, name, x, wall, floor, W=7., D=5.5, H=3.3):
    t.c[name] = group(name); [B(x, 2.75 - .5 - j, H, W + .4, 1.01, .1, '#fff3df', None, .001, org='b') for j in range(9)]; f = mat(floor, .5); [B(x - W / 2 + .25 + i * .5, 2.75 - 1.06 - j * 2.125, -.1, .497, 2.12, .1, mat(floor, .5) if i % 3 else mat('#b9733f' if floor == '#c98a4b' else '#c98648', .5), None, .006, org='b') for i in range(int(W / .5)) for j in range(4)]
    B(x, D / 2 + .1, 0, W, .2, H, wall, None, .01, org='b'); [B(x + sd * (W / 2 + .1), -1.5, 0, .2, D + 3, H, wall, None, .01, org='b') for sd in (-1, 1)]; c = mat(P['cream'], .7); B(x, D / 2 - .03, 0, W, .08, .95, c, None, .01, org='b'); [B(x - W / 2 + .35 + i * .7, D / 2 - .08, .47, .56, .04, .66, c, None, .02) for i in range(int(W / .7))]; B(x, D / 2 - .08, 1.0, W, .12, .09, c, None, .02); B(x, D / 2 - .05, H - .12, W, .14, .2, c, None, .03)
    [B(x - W / 2 + .2 + i * .4, D / 2 - .005, 1.0, .13, .02, H - 1.1, mat(wall, .9, vary=.0, name='stripe'), None, .004, org='b') for i in range(0)]
def build(t):
    x = 80; room(t, 'party', x, '#2f9c95', '#c98a4b'); y = 2.72
    [B(x - 3.3 + i * .55, y - .0, 1.05, .2, .02, 2.1, '#38aaa2', None, .004, org='b') for i in range(13)]; window(None, x - 1.75, y - .03, 2.0, 1.2, 1.35); cu = mat('#ffb52e', .9); [B(x - 1.75 + sd * .86, y - .17, 1.05, .34, .16, 1.85, cu, None, .07, org='b') for sd in (-1, 1)]; [B(x - 1.75 + sd * (.76 + .1 * i), y - .25, 1.05, .05, .08, 1.85, cu, None, .02, org='b') for sd in (-1, 1) for i in range(3)]; B(x - 1.75, y - .2, 2.92, 2.3, .09, .09, P['wood'], None, .03)
    for i, c in enumerate(('#ff5d5d', '#ffd93b', '#5fd068', '#3fc1e8', '#ff7fc0', '#ff9d3c') * 2): q = (i - 5.5) / 5.5; mesh([(-.14, 0, 0), (.14, 0, 0), (0, 0, -.27)], [(0, 1, 2)], mat(c, .9), None, T(x + q * 3.1, y - .32, 3.0 - .30 * (1 - q * q) + .0)); B(x + q * 3.1, y - .33, 3.0 - .30 * (1 - q * q), .56, .012, .012, '#ffffff', None, .003, R('Y', -q * .11))
    for bx, bz, s, c in ((.1, 2.0, .46, '#ff7fc0'), (.72, 2.12, .36, '#3fc1e8'), (.62, 1.56, .34, '#ffd93b')): B(x + bx, y - .08, bz, s, .05, s * 1.15, P['wood'], None, .02); B(x + bx, y - .11, bz, s - .09, .03, s * 1.15 - .09, c, None, .01); ball(.07, mat('#f7cba6'), None, T(x + bx, y - .13, bz + .03), 12, (1, .4, 1)); B(x + bx, y - .14, bz - .10, .17, .02, .11, '#3a86ff', None, .01)
    sh = mat(P['wood'], .7); B(x + 2.35, y - .28, 0, 1.35, .45, 1.75, sh, None, .04, org='b'); [B(x + 2.35, y - .32, z, 1.2, .42, .42, '#7a4a2a', None, .01) for z in (.42, .92, 1.42)]
    for i in range(24): B(x + 1.84 + (i % 8) * .145, y - .47, .24 + .5 * (i // 8), .10 + .03 * rnd(i), .22, .24 + .10 * rnd(i + 9), ('#ff5d5d', '#ffd93b', '#5b7cf0', '#5fd068', '#a66bf0')[i * 7 % 5], None, .01, org='b')
    B(x + 2.0, y - .3, 1.75, .25, .25, .22, '#e8705f', None, .05, org='b'); ball(.24, mat('#4aa95c', .9), None, T(x + 2.0, y - .3, 2.12), 14); B(x + 2.75, y - .3, 1.75, .34, .26, .38, P['peach'], None, .05, org='b'); lathe([(0, 0), (.13, 0)], mat('#ffffff'), None, T(x + 2.75, y - .44, 1.95) @ R('X', pi / 2), 20, False)
    lathe([(0, .012), (1.75, .012), (1.75, 0)], mat('#e8485a', .95), None, T(x, -.35, 0), 36); lathe([(0, .018), (1.45, .018)], mat('#ffe7b8', .95), None, T(x, -.35, 0), 36); lathe([(0, .024), (1.2, .024)], mat('#e8485a', .95), None, T(x, -.35, 0), 36)
    so = mat('#f2784b', .95, vary=.08, scale=30.); B(x - 2.75, .7, .12, .95, 2.0, .42, so, None, .09, org='b'); B(x - 3.15, .7, .3, .3, 2.1, .85, so, None, .1, org='b'); [B(x - 2.72, yy, .2, .95, .24, .62, so, None, .09, org='b') for yy in (-.3, 1.7)]; B(x - 2.85, .35, .62, .2, .42, .42, '#ffd93b', None, .09, R('Y', -.3))
    for bx, by, bz, c in ((-2.9, 1.9, 2.55, '#ff5d5d'), (-2.55, 2.1, 2.25, '#ffd93b'), (-3.0, 2.2, 2.1, '#3fc1e8'), (1.45, 2.2, 2.55, '#5fd068'), (1.75, 2.3, 2.8, '#ff7fc0')): ball(.22, mat(c, .15), None, T(x + bx, by, bz), 18, (1, 1, 1.18)); tube([(x + bx, by, bz - .25), (x + bx + .04, by, bz - .8), (x + bx, by, 0.9)], .006, mat('#ffffff'), None, seg=4)
    pa = [('#ffffff', '#ff5d5d'), ('#ffe7b8', '#3fc1e8')]; [B(x - 1.5 + (i * .83) % 3.1, -.1 - 1.9 * rnd(i), .028, .07, .04, .006, ('#ff5d5d', '#3fc1e8', '#ffd93b', '#5fd068', '#ff7fc0')[i % 5], None, .001, R('Z', i)) for i in range(40)]
    wd = mat('#a8633a', .5); B(x, -.55, .66, 1.9, .95, .08, wd, None, .03); [B(x + a * .82, -.55 + b * .36, 0, .11, .11, .66, wd, None, .02, org='b') for a in (-1, 1) for b in (-1, 1)]; B(x, -.55, .745, .62, .99, .012, '#fff3df', None, .004)
    for i, c in enumerate(('#ff5d5d', '#3fc1e8', '#ffd93b')): a = (-.72, .70, .52)[i]; B(x + a, -.45 - .2 * (i == 2), .74, .26, .22, .2, c, None, .02, org='b'); B(x + a, -.45 - .2 * (i == 2), .74, .05, .23, .205, '#ffffff', None, .005, org='b')
    x = -80; room(t, 'class', x, '#f4c95d', '#d99a5b'); B(x, y - .05, 1.95, 3.2, .1, 1.35, P['wood'], None, .03); B(x, y - .11, 1.95, 3.0, .04, 1.15, '#2e6b57', None, .01); text('1 + 1 = 11', .48, mat('#ffffff', .9), None, T(x, y - .15, 2.05) @ R('X', pi / 2), .006); window(None, x - 2.6, y - .03, 2.0, 1., 1.3); lathe([(0, 0), (.27, 0)], mat('#ffffff'), None, T(x + 2.5, y - .1, 2.5) @ R('X', pi / 2), 24, False); [B(x + 2.1 + i * .3, y - .1, 1.5, .24, .02, .3, c, None, .01) for i, c in enumerate(('#ff7fc0', '#3fc1e8', '#5fd068'))]
    for dx, dy in ((-.62, -.75), (.62, -.75), (-2.0, .5), (2.0, .5)): B(x + dx, dy, .60, .95, .55, .06, '#c98a4b', None, .02); [B(x + dx + a * .4, dy + b * .2, 0, .06, .06, .6, '#4a5068', None, .01, org='b') for a in (-1, 1) for b in (-1, 1)]; B(x + dx - .2, dy, .63, .26, .2, .05, ('#ff5d5d', '#3a86ff')[dx > 0], None, .01, org='b')
    for n, x, y0 in (('square', 0, 0), ('home', 40, 0), ('park', -40, 0)):      # checkered toy lawn
        CUR['col'] = t.c[n]; k = 40; g = (np.arange(k + 1) - k / 2) * 2.; V = [(a, b, 0) for b in g for a in g]; F = [(j * (k + 1) + i, j * (k + 1) + i + 1, (j + 1) * (k + 1) + i + 1, (j + 1) * (k + 1) + i) for j in range(k) for i in range(k)]; mesh(V, F, [mat('#7ed957', .95), mat('#6cc94a', .95)], None, T(x, y0, -.008), False, [(i + j) % 2 for j in range(k) for i in range(k)])
    CUR['col'] = t.c['park']; cs = ('#ff5d5d', '#ff9d3c', '#ffd93b', '#5fd068', '#3fc1e8', '#5b7cf0', '#a66bf0')
    for i, c in enumerate(cs): B(-37.4 + i * .62, 9.5 + i * .25, .0, .6, 1.3, .45 + i * .42, mat(c, .3), None, .03, org='b')
    for a in (0, 1): [B(-44.9 + a * 1.5, 8.2 + b * 1.5, 0, .2, .2, 2.9, mat('#e8333f', .3), None, .02, org='b') for b in (0, 1)]
    B(-44.15, 8.95, 1.5, 1.7, 1.7, .14, mat('#ffd93b', .3), None, .02); box(2.1, 2.1, .9, mat('#3a86ff', .3), None, T(-44.15, 8.95, 2.9), .02, .05, .05, 'b'); B(-44.15, 7.2, .78, .9, 2.5, .09, mat('#5fd068', .3), None, .02, R('X', .58)); [B(-44.15 + q * .45, 7.2, .90, .07, 2.5, .2, mat('#3fc15a', .3), None, .02, R('X', .58)) for q in (-1, 1)]
    CUR['col'] = None
class Cake:
    """n candles; lit(k) shows k flames"""
    def __init__(s, n=70, big=1.):
        s.col = group('cake'); s.root = empty(); s.fl = []; ic = mat('#ffd3e4', .5); ch = mat('#ffffff', .5); lay = ((.46, .20, '#ff9ec4'), (.34, .17, '#fff3df'), (.22, .14, '#ffd93b')) if n > 30 else ((.24, .16, '#8fdcff'),); z = 0; P_ = []; lathe([(0, 0), (lay[0][0] + .08, 0), (lay[0][0] + .10, .02), (0, .02)], mat('#c9d6ea', .2), s.root, None, 32)
        for i, (r, h, c) in enumerate(lay):
            lathe([(0, z), (r, z), (r + .012, z + .02), (r + .012, z + h - .03), (r - .01, z + h), (0, z + h)], mat(c, .5), s.root, None, 36); [ball(.032, ch, s.root, T(math.cos(a) * r, math.sin(a) * r, z + h - .005), 10) for a in np.arange(int(r * 48)) * 2 * pi / int(r * 48)]; [ball(.022, mat(('#ff5d5d', '#3fc1e8', '#5fd068')[j % 3]), s.root, T(math.cos(a) * (r + .012), math.sin(a) * (r + .012), z + h * .42), 8) for j, a in enumerate(np.arange(12) * pi / 6)]; z += h
            m = [34, 22, 14][i] if n > 30 else n; r0 = r - .045; q = lay[i + 1][0] + .035 if i + 1 < len(lay) else 0.
            for j in range(m):
                if q: a = j * 2 * pi / (m / 2) + (j % 2) * .2; rr = r0 if j % 2 else (r0 + q) / 2 + .0
                else: a = j * 2.39996; rr = r0 * math.sqrt((j + .5) / m)
                P_.append((math.cos(a) * rr, math.sin(a) * rr, z))
        cs = [mat(c, .5) for c in ('#ff5d5d', '#3fc1e8', '#5fd068', '#a66bf0', '#ff9d3c')]; f = mat('#ffc23a', .4, 5., name='flame'); s.n = len(P_); s.P = P_; order = sorted(range(s.n), key=lambda i: (P_[i][0]))
        for i, p in enumerate(P_): box(.022, .022, .13, cs[i % 5], s.root, T(*p), .005, org='b')
        for i in order: p = P_[i]; s.fl.append((Vector(p) + Vector((0, 0, .165)), ball(.021, f, s.root, T(*p), 8, (1, 1, 1.9))))
        CUR['col'] = None; s.M = Matrix()
    def at(s, pos, k=1., ry=0., rz=0.): s.M = T(*pos) @ R('Z', rz) @ R('Y', ry) @ Sc(k, k, k); s.root.matrix_basis = s.M
    def lit(s, k, t=0., bend=0.):
        for i, (p, o) in enumerate(s.fl): g = clamp(k - i); j = 1 + .15 * math.sin(t * 17 + i * 2.1); o.matrix_basis = T(p[0], p[1] + bend * .05, p[2]) @ R('X', -bend) @ Sc(g, g, g * j) if g > .02 else T(0, 0, -50)
    def show(s, v): s.col.hide_render = not v
def bus(r):
    r = r.root
    y = mat('#ffb81f', .4); k = mat('#2c2838', .5); g = mat('#8fd8f5', .1); w = mat('#ffffff'); box(1.9, 4.2, 1.75, y, r, T(0, 0, .35), .16, org='b'); box(1.93, 4.24, .12, k, r, T(0, 0, .85), .02); box(1.6, .05, .75, g, r, T(0, -2.11, 1.45), .05); [box(.05, .62, .6, g, r, T(sd * .95, -1.3 + i * .85, 1.5), .04) for sd in (-1, 1) for i in range(4)]; [ball(.14, mat('#fff3b0', .2, 2., name='lit'), r, T(sd * .68, -2.1, .68), 12, (1, .4, 1)) for sd in (-1, 1)]; box(1.0, .06, .26, k, r, T(0, -2.12, 1.98), .03); text('OOPS', .24, mat('#ffd93b', .5, .6), r, T(0, -2.16, 1.98) @ R('X', pi / 2), .005); [lathe([(0, -.13), (.34, -.13), (.34, .13), (0, .13)], k, r, T(sd * .85, yy, .34) @ R('Y', pi / 2), 18, False) for sd in (-1, 1) for yy in (-1.35, 1.35)]; box(1.9, .12, .16, k, r, T(0, -2.13, .42), .03)
def dog(s):
    c = mat('#e8b06a', .9, vary=.1, scale=20.); w = mat('#fff3df', .9); k = mat('#2c1c1c', .3); r = s.root; box(.40, .85, .38, c, r, T(0, 0, .36), .09, org='b'); box(.41, .5, .14, w, r, T(0, -.05, .34), .05, org='b'); h = empty(r, T(0, -.48, .74)); box(.42, .36, .36, c, h, None, .08); box(.24, .22, .18, w, h, T(0, -.24, -.07), .05); ball(.05, k, h, T(0, -.36, -.01), 10); box(.10, .03, .12, mat('#ff7f8f'), h, T(0, -.33, -.19), .02); [box(.12, .12, .26, mat('#b9783a', .9), h, T(sd * .22, .02, .02) @ R('Y', -sd * .3), .04) for sd in (-1, 1)]; [(ball(.045, mat('#ffffff'), h, T(sd * .10, -.18, .08), 10, (1, .4, 1.2)), ball(.026, k, h, T(sd * .10, -.197, .075), 8, (1, .4, 1.2))) for sd in (-1, 1)]; s.legs = [box(.12, .13, .38, c, r, r=.03, org='t') for _ in range(4)]; s.tail = box(.08, .08, .34, c, r, r=.03, org='b'); s.hd = h
def note(r): r = r.root;  box(.52, .02, .66, mat('#fff8e0', .9), r, None, .01); t = mat('#3a2a5a', .9); [text(x, z, mat(c, .9), r, T(0, -.022, y) @ R('X', pi / 2), .001) for x, y, z, c in (('THINGS TO DO', .23, .075, '#e8333f'), ('WITH MILO', .155, .075, '#e8333f'), ('1. climb trees', .04, .065, '#3a2a5a'), ('2. puddles!!!', -.05, .065, '#3a2a5a'), ('3. ice cream', -.14, .065, '#3a2a5a'), ('4. everything', -.23, .065, '#3a2a5a'))]
def arch(r):
    r = r.root
    w = mat('#ffffff', .6); [box(.12, .12, 2.3, w, r, T(sd * 1.0, 0, 0), .03, org='b') for sd in (-1, 1)]
    for i in range(23): a = pi * i / 22; ball(.13 + .05 * rnd(i), mat(('#ff9ec4', '#ffffff', '#5fd068', '#ffd93b')[i % 4], .9), r, T(math.cos(a) * 1.0, -.03 * (i % 2), 2.2 + math.sin(a) * .55), 10)
    box(1.1, 5., .01, mat('#e8485a', .95), r, T(0, -1.6, .012), .002)
