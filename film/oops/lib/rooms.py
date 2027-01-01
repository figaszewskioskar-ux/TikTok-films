"""Indoor sets and party props"""
from .core import *; from .town import B, P, window, lamp
def room(t, name, x, wall, floor, W=7., D=5.5, H=3.3):
    t.c[name] = group(name); [B(x, 2.75 - .5 - j, H, W + .4, 1.01, .1, '#fff3df', None, .001, org='b') for j in range(9)]; f = mat(floor, .5); [B(x - W / 2 + .25 + i * .5, 2.75 - 1.06 - j * 2.125, -.1, .497, 2.12, .1, mat(floor, .5) if i % 3 else mat('#b9733f' if floor == '#c98a4b' else '#c98648', .5), None, .006, org='b') for i in range(int(W / .5)) for j in range(4)]
    B(x, D / 2 + .1, 0, W, .2, H, wall, None, .01, org='b'); [B(x + sd * (W / 2 + .1), -1.5, 0, .2, D + 3, H, wall, None, .01, org='b') for sd in (-1, 1)]; c = mat(P['cream'], .7); B(x, D / 2 - .03, 0, W, .08, .95, c, None, .01, org='b'); [B(x - W / 2 + .35 + i * .7, D / 2 - .08, .47, .56, .04, .66, c, None, .02) for i in range(int(W / .7))]; B(x, D / 2 - .08, 1.0, W, .12, .09, c, None, .02); B(x, D / 2 - .05, H - .12, W, .14, .2, c, None, .03)
    [B(x - W / 2 + .2 + i * .4, D / 2 - .005, 1.0, .13, .02, H - 1.1, mat(wall, .9, vary=.0, name='stripe'), None, .004, org='b') for i in range(0)]
def garden(t, x):
    """birthday in the town square: cobbles, houses, clock tower, hedge, stall, lights"""
    from .town import ground, hills, house, tree, bush; from . import dress as D
    t.c['party'] = group('party'); ground(x, 26, 26); ground(x, 110, 110, cob=False); hills(x); R1, B1, G1 = ('#c8503c', '#d9634a', '#b84434'), ('#3f6fb4', '#4f80c6', '#37639f'), ('#3c8f78', '#4aa389', '#327c68')
    for hx, hy, w, h, c, r, q in ((-3.75, 9.0, 4.0, 5.2, 'pink', 'roof2', B1), (3.95, 8.8, 4.2, 4.6, 'butter', 'roof1', R1), (-8.4, 8.2, 4., 5.0, 'mint', 'roof1', R1), (8.7, 8.4, 4., 5.6, 'lilac', 'roof4', G1)): house(x + hx, hy, 0, w, 4, h, P[c], P[r], .2, lit=(1, 3)); D.facade(x + hx, hy, w, 4, h, q)
    k = empty(None, T(x + .35, 11.2, 0)); B(0, 0, 0, 2.4, 2.4, 6.0, P['cream'], k, .10, org='b'); [B(a * 1.13, -1.16, 0, .2, .16, 6.0, '#b98a5c', k, .03, org='b') for a in (-1, 1)]; B(0, 0, 5.95, 2.9, 2.9, .28, P['roof2'], k, .08); B(0, 0, 6.1, 2.3, 2.3, 2.0, P['peach'], k, .08, org='b'); box(3.0, 3.0, 2.4, mat('#c8503c', .8), k, T(0, 0, 8.05), .05, .05, .05, 'b'); dk = mat('#3a2a3a', .5)
    lathe([(0, 0), (.94, 0), (.94, .08), (0, .08)], mat('#e0a92e', .35), k, T(0, -1.10, 7.1) @ R('X', pi / 2), 36, False); lathe([(0, 0), (.82, 0), (.82, .14), (0, .14)], mat('#fffaf0', .5), k, T(0, -1.10, 7.1) @ R('X', pi / 2), 36, False); B(0, -1.28, 7.32, .09, .04, .48, dk, k, .02); B(.17, -1.28, 7.1, .38, .04, .09, dk, k, .02); [B(math.sin(a) * .68, -1.26, 7.1 + math.cos(a) * .68, .06, .03, .11, dk, k, .01, R('Y', a)) for a in np.arange(12) * pi / 6]; window(k, 0, -1.17, 4.4); window(k, 0, -1.17, 2.3)
    [bush(x + a, 4.3 + .2 * (i % 2), 1.05, c) for i, (a, c) in enumerate(((-3.6, '#ff6f7d'), (-2.4, None), (-1.2, '#ffd15a'), (1.3, '#ffffff'), (2.5, None), (3.7, '#ff6f7d')))]; tree(x - 3.9, 6.0, 1.05); tree(x + 3.9, 6.1, 1.0, 'leaf2'); lamp(x - 2.6, 3.6); lamp(x + 2.7, 3.6)
    sx = x - 2.55; w = mat('#a8633a', .6); B(sx, 2.35, 0, 1.5, .7, .85, w, None, .04, org='b'); B(sx, 2.3, .85, 1.62, .84, .07, '#c98a4b', None, .02); [B(sx + a * .74, 2.35 + b * .32, .85, .07, .07, 1.35, w, None, .02, org='b') for a in (-1, 1) for b in (-1, 1)]; [B(sx - .72 + i * .24, 2.12, 2.28, .24, 1.15, .06, '#f04848' if i % 2 else '#ffffff', None, .015, R('X', .30)) for i in range(7)]
    for i in range(10): c = ('#ff9ec4', '#fff3df', '#8fdcff', '#ffd93b')[i % 4]; q = (sx - .62 + (i % 5) * .31, 2.10 + .30 * (i // 5), .885); lathe([(0, 0), (.07, 0), (.09, .09), (0, .09)], mat('#b9733f', .6), None, T(*q), 12, False); ball(.085, mat(c, .5), None, T(q[0], q[1], q[2] + .11), 12, (1, 1, .8)); ball(.022, mat('#e8333f'), None, T(q[0], q[1], q[2] + .19), 8)
    D.bunting((x - 4.2, 2.9, 3.5), (x + 4.3, 2.9, 3.6), .62, 20); D.bunting((x - 5.5, 6.9, 4.9), (x + 5.5, 6.9, 4.8), .8, 22); D.bunting((x - 2.6, 3.6, 3.1), (x + 2.7, 3.6, 3.1), .30, 0)
    for i in range(19): q = (i + .5) / 19; ball(.055, mat('#ffe2a0', .3, 2.2, name='bulb'), None, T(x - 2.6 + 5.3 * q, 3.6, 3.03 - 1.2 * q * (1 - q)), 10, (1, 1, 1.25))
    for i, (a, b, z, s) in enumerate(((-8, 32, 10.5, 2.3), (8, 35, 13, 2.8), (-.5, 46, 19, 3.0), (19, 38, 10, 2.6), (-20, 38, 12, 2.8))): D.puff(x + a, b, z, s, i + 40)
def build(t):
    x = 80; y = 2.72; garden(t, x)
    lathe([(0, .012), (1.75, .012), (1.75, 0)], mat('#e8485a', .95), None, T(x, -.35, 0), 36); lathe([(0, .018), (1.45, .018)], mat('#ffe7b8', .95), None, T(x, -.35, 0), 36); lathe([(0, .024), (1.2, .024)], mat('#e8485a', .95), None, T(x, -.35, 0), 36)
    for bx, by, bz, c in ((-2.9, 1.9, 2.55, '#ff5d5d'), (-2.55, 2.1, 2.25, '#ffd93b'), (-3.0, 2.2, 2.1, '#3fc1e8'), (1.45, 2.2, 2.55, '#5fd068'), (1.75, 2.3, 2.8, '#ff7fc0')): ball(.22, mat(c, .15), None, T(x + bx, by, bz), 18, (1, 1, 1.18)); tube([(x + bx, by, bz - .25), (x + bx + .04, by, bz - .8), (x + bx * .97, by, .35)], .006, mat('#ffffff'), None, seg=4)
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
        cs = [mat(c, .5) for c in ('#ff5d5d', '#3fc1e8', '#5fd068', '#a66bf0', '#ff9d3c')]; f = mat('#ffa928', .4, 2.6, name='flame'); s.n = len(P_); s.P = P_; order = sorted(range(s.n), key=lambda i: (P_[i][0]))
        for i, p in enumerate(P_): box(.022, .022, .13, cs[i % 5], s.root, T(*p), .005, org='b')
        for i in order: p = P_[i]; s.fl.append((Vector(p) + Vector((0, 0, .165)), lathe([(0, -.036), (.017, -.022), (.021, -.006), (.014, .018), (.005, .042), (0, .052)], f, s.root, T(*p), 8)))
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
