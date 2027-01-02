"""Episode 4: the snow globe.  Every function sets up one shot and returns f(t) that poses it."""
import lib.bloc, bpy; from lib.core import *; from lib import core, props, hero, kit, cast, globe as gb, pups as pu, motion as mo; from lib.globe import snow, ice, inst, house, tree, lamp, garland, fence, TQ, PK, VI, YE, MI, CRL; from lib.motion import *
WHO = ['pip', 'tomo', 'flake', 'cocoa', 'tot', 'lina', 'oli', 'greg']; PUPS = dict(w1='white', bl='blue', cr='cream', pk='pink', ye='yellow', w2='white2', w3='white3'); SHOTS = {}; HT = 1.585
from lib import fast as _f; _f.LODS = False
import json as _j, os as _o; _p = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'ep04_light.json'); LIGHT = _j.load(open(_p)) if _o.path.exists(_p) else {}
def shot(f): SHOTS[f.__name__[1:]] = f; return f
DAY = dict(sun=(-.42, .52, -.74), col='#ffeeda', en=3.7, wk=.50, sky=('#ffe3f4', '#f3c4f2', '#b48cf2', '#7247dc'), lamp=14); EVE = dict(sun=(-.70, .50, -.50), col='#ffd2c0', en=4.0, wk=.66, sky=('#ffc9ea', '#d79cf0', '#8f63e6', '#5531bd'), lamp=16)
GLAD = dict(lid=1., brow=.35, mo=.55, sm=.9); JOY = dict(arc=1., brow=.4, mo=.7, sm=.9); WOW = dict(lid=1.15, brow=.55, mo=.8, sm=0., mw=.8, pup=.75); WARM = dict(lid=.92, brow=.25, bang=-.12, mo=0., sm=.9); HMM = dict(lid=.94, brow=.30, bang=-.30, mo=0., sm=-.35, mw=.80)
# ---------- places ----------
def back(s):
    """far things, the same behind every place: snow plain, hills with little homes, the glass"""
    E = s.bk = empty(); f = lambda x, y: -.25 - .9 * ss(math.hypot(x, y - 6), 20, 46) + 1.3 * gb.nz(x * .07, y * .07, 4) * ss(math.hypot(x, y - 4), 17, 30); gb.grid(f, (-70, 70), (-30, 84), 150, 130, snow(), None, E)
    for a in ((-25, 47, 15, 13, 1, 4, 3), (21, 52, 17, 11, 2, 5, 3), (-4, 66, 20, 16, 3, 4, 3), (-46, 62, 22, 18, 4, 4, 2), (43, 64, 21, 17, 5, 4, 2), (-34, 20, 10, 6, 6, 5, 0), (36, 22, 11, 7, 7, 5, 0)): gb.hill(*a[:5], par=E, trees=a[5], homes=a[6])
    gb.dome(0, 84, 31, 1., E)
def square():
    """K1: round square with the ice puppy"""
    gb.grid(lambda x, y: -.07 + .55 * ss(math.hypot(x, y - 3.5), 10.2, 13.5) + .22 * gb.nz(x * .35, y * .35, 1) * ss(math.hypot(x, y - 3.5), 9.5, 12), (-22, 22), (-14, 24), 150, 130, snow()); gb.paving(0, 3.5, 9.6, 3); gb.statue(None, T(0, 9.2, 0))
    H = [('cone', TQ, PK, YE), ('two', '#4fb9f0', VI, PK), ('dome', TQ, PK, CRL), ('cone', '#7ad9e8', YE, VI), ('two', TQ, CRL, YE), ('cone', '#4fb9f0', PK, '#7cd95a'), ('dome', '#7ad9e8', VI, YE), ('two', TQ, VI, PK)]
    for i, (a, r, q) in enumerate(((2.62, 11.6, .98), (2.18, 13.2, 1.0), (1.86, 16.8, 1.05), (1.28, 16.6, 1.02), (.96, 13.2, 1.0), (.52, 11.6, .98), (3.02, 11.4, .9), (.12, 11.4, .9))): k, w, ro, d = H[i]; inst(house(1 + i, k, w, ro, d), T(r * cos(a), 3.5 + r * sin(a), .05) @ R('Z', a + pi / 2 + pi) @ R('Z', pi) @ Sc(q, q, q))
    for i, (x, y, q, c) in enumerate(((-7.9, 8.6, 1.0, '#35cdb8'), (7.9, 8.8, 1.0, '#35cdb8'), (-4.6, 17.5, 1.25, '#7ea8ff'), (4.4, 18.0, 1.3, '#ff8fcf'), (-10.6, 1.5, 1.1, '#ff8fcf'), (10.6, 1.8, 1.1, '#7ea8ff'), (-2.2, 21.5, 1.5, '#35cdb8'), (2.0, 23, 1.5, '#b18cff'), (-13.5, 11, 1.3, '#35cdb8'), (13.5, 11, 1.3, '#35cdb8'))): inst(tree(c, i % 3), T(x, y, .1) @ Sc(q, q, q * 1.1))
    L = [(-5.9, 1.2), (-5.6, 6.6), (-2.7, 11.9), (2.7, 11.9), (5.6, 6.6), (5.9, 1.2)]
    for i, (x, y) in enumerate(L): inst(lamp((PK, TQ)[i % 2]), T(x, y, 0))
    garland([(x, y, 2.66) for x, y in L], .42, 15)
    k = kit.Kit(9); [k.lathe([(.6 + .5 * rnd(i), 0), (.5, .22), (.25, .40), (0, .46)], snow(), T(9.9 * cos(a), 3.5 + 9.9 * sin(a), -.05) @ Sc(1.2, .9, .8 + .5 * rnd(i + 4)), 16) for i in range(26) for a in [i * 2 * pi / 26 + .05]]; k.obj()
def ground(f=None, X=(-26, 26), Y=(-12, 30), n=150): gb.grid(f or (lambda x, y: 0.), X, Y, n, n, snow())
ROWS = [('cone', TQ, PK, YE), ('two', '#4fb9f0', VI, PK), ('dome', TQ, PK, CRL), ('cone', '#7ad9e8', YE, VI), ('two', TQ, CRL, YE), ('cone', '#4fb9f0', PK, '#7cd95a'), ('dome', '#7ad9e8', VI, YE), ('two', TQ, VI, PK)]
def home(i, x, y, yaw, q=1.): k, w, r, d = ROWS[i % 8]; return inst(house(1 + i % 8, k, w, r, d), T(x, y, .03) @ R('Z', yaw) @ Sc(q, q, q))
def lane():
    """K2: narrow ice lane between turquoise houses"""
    ground(lambda x, y: -.07 + .35 * ss(abs(x), 2.6, 4.2) + .15 * gb.nz(x * .4, y * .4, 2) * ss(abs(x), 2.3, 3.5)); gb.strip(-2.25, 2.25, -9, 26, 4)
    for j, y in enumerate((0.4, 5.6, 11, 16.6)): home(j * 2, -4.9, y, pi / 2 - .18, .95); home(j * 2 + 3, 4.9, y + 1.6, -pi / 2 + .18, .95)
    [inst(lamp((PK, TQ)[j % 2]), T(sd * 2.6, -1.8 + 5.4 * j + 1.2 * (sd > 0), .05)) for j in range(4) for sd in (-1, 1)]; [garland([(-3.4, y, 3.5), (3.4, y + .8, 3.6)], .22, 18) for y in (.8, 6.2, 11.6)]; gb.banks([(sd * (2.75 + .3 * rnd(i)), -3 + 2.3 * i) for i in range(12) for sd in (-1, 1)], 5, .8); [inst(tree(c, i), T(x, y, .2) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-3.6, 3.0, .7, '#ff8fcf'), (3.7, 4.6, .7, '#35cdb8'), (-3.6, 8.5, .8, '#7ea8ff'), (3.6, 10, .8, '#ff8fcf'), (0, 24, 2.0, '#35cdb8')))]
def park():
    """K3: puppy park with ice slides, hoops and kennels"""
    ground(lambda x, y: -.03 + .05 * gb.nz(x * .5, y * .5, 2) + .9 * ss(math.hypot(x, y - 5), 9, 15)); gb.slide(T(-2.9, 5.2, 0) @ R('Z', .30)); gb.slide(T(3.1, 7.4, 0) @ R('Z', -.35), '#9ab8ff', 1.7); [gb.kennel(T(x, y, 0) @ R('Z', r), c, i) for i, (x, y, r, c) in enumerate(((.2, 9.6, 0, PK), (-5.6, 7.6, .5, YE), (5.9, 4.6, -.7, VI)))]; [gb.hoop(T(x, y, 0) @ R('Z', r), c) for x, y, r, c in ((.5, 4.6, .4, YE), (1.9, 3.6, .2, PK))]; gb.board(T(-.9, 11.6, 0), PK, 2.2)
    [fence((x0, y0, 0), (x1, y1, 0)) for x0, y0, x1, y1 in ((-8, 11.5, -2.5, 12.6), (.8, 12.6, 8, 11.5), (-8.2, 4.2, -8, 11.5), (8, 11.5, 8.2, 4.2))]; [inst(lamp((PK, TQ)[i % 2]), T(x, y, 0)) for i, (x, y) in enumerate(((-4.6, 10.6), (4.6, 10.6), (-6.6, 2.6), (6.6, 2.6)))]; garland([(-6.6, 2.6, 2.7), (-4.6, 10.6, 2.7), (4.6, 10.6, 2.7), (6.6, 2.6, 2.7)], .5, 20); [home(i, x, y, r, 1.05) for i, x, y, r in ((1, -6, 18, .2), (2, 0, 19, 0), (3, 6.4, 18, -.2))]; [inst(tree(c, i), T(x, y, .1) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-9.5, 9, 1.2, '#ff8fcf'), (9.6, 9, 1.2, '#35cdb8'), (-2.8, 15, 1.2, '#35cdb8'), (3, 15.5, 1.3, '#7ea8ff')))]; gb.banks([(-3.9, 1.6), (4.3, 1.9), (-1.6, 7.9), (2.0, 10.9)], 8, 1.1)
def yard():
    """K4: Milo's house and yard"""
    ground(lambda x, y: -.03 + .07 * gb.nz(x * .45, y * .45, 6) + .5 * ss(math.hypot(x, y - 3), 8, 13)); inst(house(8, 'two', TQ, '#ff5a4d', '#35c45a'), T(1.9, 5.8, 0) @ R('Z', -.14) @ Sc(1.05, 1.05, 1.05)); gb.strip(.7, 2.0, -6, 3.9, 3); fence((-7.4, 7.6, 0), (-.4, 8.0, 0)); fence((4.6, 8, 0), (8, 7.4, 0)); fence((-7.4, 1.0, 0), (-7.4, 7.6, 0)); [inst(tree(c, i), T(x, y, 0) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-3.4, 6.2, 1.15, '#35cdb8'), (-5.7, 4.2, .8, '#ff8fcf'), (5.6, 5.2, 1.0, '#7ea8ff'), (-6.5, 12, 1.5, '#b18cff')))]; inst(lamp(TQ), T(-1.1, 4.6, 0)); inst(lamp(PK), T(4.5, 3.4, 0)); garland([(-3.4, 5.6, 2.6), (-1.1, 4.6, 2.7), (.9, 4.7, 2.9)], .35, 12); garland([(3.0, 4.5, 2.9), (4.5, 3.4, 2.7), (7.0, 5.0, 2.9)], .35, 12); [home(i, x, y, r, 1.) for i, x, y, r in ((2, -3.4, 14.5, .1), (5, 7, 14.5, -.3), (3, -10.5, 11.5, .5))]
    k = kit.Kit(6); [k.box(1.7, .16, .09, gb.candy((PK, '#ffffff', PK)[i]), T(-3.0, 3.1 + .18 * i, .48), .04) for i in range(3)]; [k.box(1.7, .07, .16, gb.candy((PK, '#ffffff')[i]), T(-3.0, 3.62, .72 + .2 * i), .03) for i in range(2)]; [k.box(.12, .5, .48, ice(), T(-3.0 + x, 3.3, 0), .03, 'b') for x in (-.7, .7)]; k.box(.10, .10, 1.0, gb.candy('#ffffff'), T(3.3, 3.0, 0), .03, 'b'); k.box(.34, .52, .32, gb.candy('#ff5a4d'), T(3.3, 3.0, 1.14), .12); k.box(.36, .54, .10, snow(), T(3.3, 3.0, 1.33), .05); k.obj(); gb.banks([(-4.6, 1.7), (3.3, 2.2), (5.6, 1.0), (-1.9, 7.2), (.0, 5.6)], 3, .9)
def market():
    """K5: cocoa market"""
    ground(lambda x, y: -.07 + .6 * ss(math.hypot(x, y - 4), 8.5, 13)); gb.paving(0, 3, 8.2, 8); cs = (TQ, PK, YE, VI, CRL)
    k, M = gb.stall(T(0, 3.4, 0), PK, 11); gb.cocoa_pot(k, T(-.78, .1, .98), .95); [gb.cup(k, T(-.05 + .24 * (i % 5), -.10 + .22 * (i // 5), .99), cs[i % 5], 1.15) for i in range(10)]; k.obj(None, M)
    k, M = gb.stall(T(-4.3, 4.6, 0) @ R('Z', .42), TQ, 12); [k.ball(.13, gb.candy(('#ffffff', '#ffd6ea')[(i + j) % 2]), T(-1.1 + .27 * i, .0 + .24 * j, 1.08 + .10 * (i % 2)), 12) for i in range(9) for j in range(2)]; k.obj(None, M)
    k, M = gb.stall(T(4.4, 4.8, 0) @ R('Z', -.42), YE, 13); [k.lathe([(.10, 0), (.13, .22), (.05, .40), (0, .44)], gb.candy(cs[i % 5]), T(-1.1 + .32 * i, .05, .99), 14) for i in range(8)]; k.obj(None, M)
    k = kit.Kit(3); [gb.table(k, T(x, y, 0), c) for x, y, c in ((-2.9, .9, '#c3b4ff'), (3.0, 1.2, '#ffc3e4'))]; [gb.cup(k, T(x, y, .62), c, 1.2) for x, y, c in ((-3.1, .8, TQ), (-2.7, 1.0, YE), (2.8, 1.1, PK), (3.2, 1.3, VI))]; k.obj(); [inst(lamp((PK, TQ)[i % 2]), T(x, y, 0)) for i, (x, y) in enumerate(((-2.3, 5.6), (2.3, 5.6), (-5.2, 1.0), (5.2, 1.0)))]; garland([(-5.2, 1.0, 2.7), (-2.3, 5.6, 3.3), (2.3, 5.6, 3.3), (5.2, 1.0, 2.7)], .35, 18); [home(i, x, y, r, 1.05) for i, x, y, r in ((0, -5.9, 11.6, .3), (4, 0, 12.6, 0), (6, 6, 11.8, -.3))]; [inst(tree(c, i), T(x, y, 0) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-2.9, 10.4, 1.1, '#ff8fcf'), (3.0, 10.4, 1.1, '#35cdb8'), (-8.4, 7, 1.2, '#35cdb8'), (8.5, 7, 1.2, '#7ea8ff')))]
def cabin():
    """K6: Grandma Flake's blanket house"""
    ground(lambda x, y: -.03 + .06 * gb.nz(x * .5, y * .5, 9) + .6 * ss(math.hypot(x, y - 3), 8, 13)); inst(house(3, 'dome', '#7ad9e8', VI, PK), T(0, 5.6, 0) @ Sc(1.15, 1.15, 1.15)); gb.strip(-.7, .7, -6, 3.2, 5); W = (PK, TQ, '#ffe27a', '#c9b0ff', '#ff9a8a'); [gb.hang(a, b, c) for a, b, c in (((-6.2, 3.0, 2.3), (-2.5, 4.3, 2.3), W[:4]), ((2.5, 4.3, 2.3), (6.2, 3.0, 2.3), (TQ, PK, '#c9b0ff', '#ffe27a')))]
    k = kit.Kit(8); [k.box(.13, .13, 2.45, gb.candy('#ffffff'), T(x, y, 0), .04, 'b') for x, y in ((-6.2, 3.0), (-2.5, 4.3), (2.5, 4.3), (6.2, 3.0))]
    for sd in (-1, 1): k.box(1.5, .62, .10, gb.candy('#d9c2ff'), T(sd * 2.3, 2.3, .62), .03); [k.box(.10, .5, .60, gb.candy('#ffffff'), T(sd * 2.3 + x, 2.3, 0), .03, 'b') for x in (-.62, .62)]; gb.folded(k, T(sd * 2.3 - .36, 2.3, .67), W[:3] if sd < 0 else W[1:4], 4); gb.folded(k, T(sd * 2.3 + .36, 2.3, .67), W[2:5] if sd < 0 else W[:2], 3)
    [k.ball(r, mat(c, .95, vary=.15, scale=40.), T(x, y, r), 16) for x, y, r, c in ((-1.45, 1.75, .17, PK), (-1.15, 1.55, .13, TQ), (1.4, 1.6, .16, YE), (1.7, 1.45, .12, VI))]; k.obj(); [home(i, x, y, r, 1.) for i, x, y, r in ((4, -6.4, 12, .3), (0, 6.4, 12, -.3))]; [inst(tree(c, i), T(x, y, 0) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-4.4, 7.4, 1.2, '#35cdb8'), (4.4, 7.4, 1.2, '#ff8fcf'), (0, 13, 1.7, '#7ea8ff'), (-8.6, 6, 1.2, '#b18cff'), (8.6, 6, 1.2, '#35cdb8')))]; gb.banks([(-3.9, 1.6), (3.9, 1.5), (-1.3, 3.6), (1.35, 3.6)], 3, .8); garland([(-2.5, 4.3, 2.5), (0, 3.2, 3.1), (2.5, 4.3, 2.5)], .25, 16)
def bridge():
    """K7: arched ice bridge over the frozen river"""
    z = lambda x: 1.35 * max(0, cos(clamp(x / 4.6, -1, 1) * pi / 2)) ** 1.0; ground(lambda x, y: -.05 - 1.35 * (1 - ss(abs(x + .8 * sin(y * .22)), 2.6, 4.4)) + .10 * gb.nz(x * .5, y * .5, 3) + .5 * ss(abs(x), 6, 12)); o = gb.grid(lambda x, y: -1.02, (-6, 6), (-14, 32), 8, 24, mat('#3cc3ee', .08, .22, vary=.16, scale=.9, name='river')); k = kit.Kit(5); n = 27; A, B, C = ice('#8fe3f2', .14), ice('#b9f3f6', .14), ice('#ffc3e4', .10)
    for i in range(n):
        x = (i - n / 2 + .5) * 9.2 / n; dz = (z(x + .1) - z(x - .1)) / .2; Q = T(x, 0, z(x)) @ R('Y', -math.atan(dz)); [k.box(.335, .58, .26, (A, B, C)[2 if j in (0, 3) else (i + j) % 2], Q @ T(0, (j - 1.5) * .6, -.13), .04) for j in range(4)]; [k.box(.335, .24, .30, B if i % 2 else A, Q @ T(0, sd * 1.28, .12), .05) for sd in (-1, 1)]
        if i % 4 == 3: [(k.lathe([(.07, 0), (.07, .55)], gb.candy('#ffffff'), T(x, sd * 1.28, z(x) + .25), 10), k.ball(.14, mat('#fff0b8', .2, 1.3, name='lampglass'), T(x, sd * 1.28, z(x) + .88), 14)) for sd in ((1,) if i in (11, 15) else (-1, 1))]; [k.lathe([(0, -L), (.05, -L * .4), (.085, 0)], ice('#bdf3ff', .22), T(x + .1 * q, -1.36, z(x) - .22), 8) for q, L in ((-1, .5), (1, .32), (3, .42))]
    for sd in (-1, 1): k.tube([(x, sd * 1.28, z(x) + .74) for x in np.linspace(-4.1, 4.1, 25)], .05, gb.candy(PK), None, 8); [k.box(.5, .5, .42, A if (i + j) % 2 else B, T(sd * (3.1 + .5 * j), -1.15 + 0 * i, -1.0 + .42 * i), .05) for i in range(3) for j in range(3) if z(3.1 + .5 * j) > -1 + .42 * i + .3]
    k.obj(); gb.banks([(sd * (5.0 + .5 * rnd(i)), -3 + 2.6 * i) for i in range(6) for sd in (-1, 1)], 2, 1.1); [inst(tree(c, i), T(x, y, .1) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-5.6, 4.2, 1.1, '#35cdb8'), (5.5, 4.0, 1.2, '#ff8fcf'), (-5.0, 9, 1.2, '#7ea8ff'), (5.2, 9.5, 1.3, '#35cdb8'), (-6.6, -1.9, .8, '#ff8fcf'), (6.4, -1.8, .8, '#b18cff')))]; [home(i, x, y, r, 1.) for i, x, y, r in ((1, -7.4, 14, .3), (6, 7.4, 14, -.3), (3, -2.6, 20, .1), (4, 3.4, 21, -.1))]
HZ = lambda x, y: 5.2 * ss(y, -4, 17) + .35 * gb.nz(x * .25, y * .25, 5) * ss(abs(x - PX(y)), .9, 3) + .55 * ss(abs(x - PX(y)), 1.3, 5); PX = lambda y: 1.9 * sin(y * .42)
def slope():
    """K8: winding path up the pink hill"""
    gb.grid(HZ, (-22, 22), (-9, 30), 170, 150, snow('pinksnow', '#ffc2e2', '#ff9bd2', .6)); k = kit.Kit(4); [k.box(1.55, .62, .16, (ice('#dff8ff', .08), ice('#8fe3f2', .08))[i % 2], T(PX(y), y, HZ(PX(y), y) + .03) @ R('Z', .42 * 1.9 * cos(y * .42) * -.5), .06) for i in range(30) for y in [-7 + .78 * i]]; k.obj(); [inst(lamp((PK, TQ)[i % 2]), T(PX(y) + sd * 1.25, y, HZ(PX(y) + sd * 1.25, y) - .05) @ Sc(.8, .8, .8)) for i, (y, sd) in enumerate(((-2.5, -1), (1.2, 1), (5, -1), (8.8, 1), (12.6, -1)))]
    [inst(tree(c, i % 3), T(x, y, HZ(x, y) - .1) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-4.2, 1.5, 1.0, '#35cdb8'), (4.6, 3.6, 1.1, '#ffffff'), (-5.4, 7, 1.2, '#7ea8ff'), (5.3, 9, 1.2, '#35cdb8'), (-3.6, 12, 1.1, '#ffffff'), (4.4, 15, 1.2, '#b18cff'), (-7.8, 3.5, 1.3, '#35cdb8'), (8.2, 6, 1.3, '#7ea8ff')))]; k = kit.Kit(7); [k.lathe([(.5 + .4 * rnd(i), 0), (.42, .18), (.2, .32), (0, .37)], snow(), T(x, y, HZ(x, y) - .14) @ R('X', .28) @ Sc(.85, .7, 1.25), 18) for i in range(26) for y in [-5 + .85 * i] for x in [PX(y) + (1.5 + 1.8 * rnd(i + 7)) * (1 if i % 2 else -1)]]; k.obj()
TOP = lambda x, y: -.02 + .03 * gb.nz(x * .6, y * .6, 5) - 4.5 * ss(math.hypot(x, y - 2), 6.6, 15)
def top():
    """K9: the top of the hill, lanterns and a circle of pillows"""
    gb.grid(TOP, (-24, 24), (-14, 26), 150, 130, snow('pinksnow', '#ffc2e2', '#ff9bd2', .6)); k = kit.Kit(4); P = [(-4.4, -.6), (-3.7, 4.2), (0, 6.3), (3.7, 4.2), (4.4, -.6)]; [k.lathe([(.07, j * .22), (.07, (j + 1) * .22)], gb.candy(('#ffffff', PK)[j % 2]), T(x, y, 0), 12) for x, y in P for j in range(14)]; [k.ball(.13, gb.candy(YE), T(x, y, 3.15), 12) for x, y in P]
    for (x0, y0), (x1, y1) in zip(P, P[1:]): Q = [Vector((lerp(x0, x1, u), lerp(y0, y1, u), 3.05 - .55 * 4 * u * (1 - u))) for u in np.linspace(0, 1, 15)]; k.tube(Q, .016, gb.candy('#ffffff'), None, 5); [gb.lantern(k, T(*q), (YE, PK, TQ)[i % 3]) for i, q in enumerate(Q[1::3])]
    k.obj(); [gb.pillow(T(2.75 * cos(a), 2.0 + 2.5 * sin(a), 0) @ R('Z', a + pi / 2) @ R('X', .1), (PK, TQ, '#ffe27a', '#c9b0ff', '#ffffff')[i % 5]) for i in range(13) for a in [i * 2 * pi / 13 + .24] if abs((a + pi / 2 + pi) % (2 * pi) - pi) > .38]; gb.banks([(5.6 * cos(a), 2 + 5.6 * sin(a)) for a in np.linspace(-.3, pi + .3, 13)], 4, .8); gb.banks([(-2.6, -2.5), (2.9, -3.1), (-3.6, -4.6), (3.6, -1.2), (1.7, -5.4)], 9, .5); [inst(tree(c, i), T(x, y, TOP(x, y)) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-6.2, 6.5, .9, '#35cdb8'), (6.2, 6.5, .9, '#ffffff'), (-8.5, 2, .9, '#7ea8ff'), (8.5, 2, .9, '#35cdb8')))]
    [home(i, x, y, r, 1.) for i, x, y, r in ()]
def below():
    """the town seen from the top of the hill"""
    for i, (x, y) in enumerate(((-13, 24), (-7, 29), (0, 31), (7, 29), (13, 24), (-10, 36), (10, 36), (-3, 39), (4, 40))): home(i, x, y, .05 * x * -.3, 1.).location.z = -5.6
# ---------- stage ----------
class Stage:
    """only what this episode needs; nothing of the old towns is built"""
    def __init__(s, w=1080, h=1920, samples=16, who=None):
        setup(w, h, samples); s.cam = camera(); s.cam.data.clip_end = 400; s.sky = Sky(); s.c = {'milo': hero.Hero('milo', 'a')}; s.c.update({n: pu.Kin(n) for n in who or WHO}); s.d = {n: pu.Pup(n, f) for n, f in PUPS.items()}; s.ride = empty(); s.p = {}; s.u = {}; s.col = {}; s.org = {}; s.on = []; s.undo = None; s.rain = type('N', (), dict(amt=0, sh=[], col=None))(); s.town = type('N', (), dict(c=s.col, tick=lambda q, t: None))()
    def place(s, n, f, org=(0, 0, 0)):
        c = group(n); f(); CUR['col'] = None
        if any(org): [setattr(o, 'matrix_basis', T(*org) @ o.matrix_basis) for o in c.objects if o.parent is None]
        s.col[n] = c; s.org[n] = Vector(org); c.hide_render = True
    def reset(s):
        [o.show(False) for o in (*s.c.values(), *s.d.values(), *s.p.values())]; [hidc(c, True) for c in s.col.values()]; s.on = []; s.pon = []; s.lk = DAY; s.amt = 1.
        for c in s.c.values(): c.p = dict(cast.REST, f={})
    def use(s, place, *names):
        s.pl = place; [hidc(c, n not in (place, 'back')) for n, c in s.col.items()]; O = s.org[place]; s.bk.matrix_basis = T(O.x, O.y, {'k7': -1.7, 'k8': -2.5, 'k9': -5.6}.get(place, 0.)); s.ride.matrix_basis = T(*O); s.on = [n for n in names if n in s.c]; s.pon = [n for n in names if n in s.d]; [(s.c.get(n) or s.d.get(n) or s.p[n]).show(True) for n in names]; hidc(s.fl.col, False)
    def shot(s, loc, tgt, lens=40, loc2=None, tgt2=None, t=0., T_=1., shake=0.):
        k = clamp(t / max(T_, .01)); L = lambda a, b: a if b is None else tuple(lerp(x, y, k) for x, y in zip(a, b)); l, g = L(loc, loc2), L(tgt, tgt2); q = .012 + shake; O = s.org[s.pl]; aim(s.cam, tuple(x + q * sin(t * f + i) for i, (x, f) in enumerate(zip(Vector(l) + O, (1.3, 1.1, 1.7)))), Vector(g) + O, lens); s.tgt = Vector(g) + O
    def finish(s, t, **k):
        [s.c[n].apply(t) for n in s.on]; [s.d[n].apply(t) for n in s.pon]; c = s.cam.location; d = Vector(s.tgt) - c; s.fl.tick(t, c, math.atan2(-d.x, d.y), s.amt); L = s.lk; li = LIGHT.get(getattr(s, 'sid', ''), {}); m = s.c['milo']; on = 'milo' in s.on; hid(s.lo, not on)
        if on: B = s.ride.matrix_basis @ T(*m.p['pos']); D = c - B.translation; D.z = 0; D.normalize(); q = B @ (D * 2.3 + Vector((-D.y * .6, D.x * .6, 1.9))); s.lo.location = q; s.lo.rotation_euler = ((B @ Vector((0, 0, 1.2))) - q).to_track_quat('-Z', 'Y').to_euler()
        ky = repr((sorted(L.items()), sorted((a, b) for a, b in li.items() if a in ('fill', 'ex'))))
        if ky == s.ky: return
        s.ky = ky; s.lo.data.energy = L['lamp']; [setattr(e, 'color', hexk(x)) for e, x in zip(s.sky.e, L['sky'])]; s.sky.k.default_value = L['wk'] * li.get('fill', 1.); bpy.context.scene.view_settings.exposure = li.get('ex', 0.); l = s.sky.l; l.data.energy = L['en']; l.data.angle = .03; l.data.color = hexk(L['col'])[:3]; l.rotation_euler = Vector(L['sun']).to_track_quat('-Z', 'Y').to_euler()
def extra(s):
    P = s.p; p = lambda f: props.Prop(f); s.ky = None; s.fl = gb.Flakes(); s.place('back', lambda: back(s)); s.place('k1', square); [s.place(n, f, (400 * (i + 1), 0, 0)) for i, (n, f) in enumerate((('k2', lane), ('k3', park), ('k4', yard), ('k5', market), ('k6', cabin), ('k7', bridge), ('k8', slope), ('k9', lambda: (top(), below())), ('kp', pips)))]
    P.update(ball=p(lambda r: pu.snowball(r, True)), b1=p(pu.snowball), b2=p(pu.snowball), b3=p(pu.snowball), e1=p(lambda r: pu.snowball(r, ears='blue')), e2=p(lambda r: pu.snowball(r, ears='pink')), pop=p(lambda r: pu.pop(r, 1)), pop2=p(lambda r: pu.pop(r, 5)), cy=p(lambda r: pu.blanket(r)), cp=p(lambda r: pu.blanket(r, '#ff7fc4')), ct=p(lambda r: pu.blanket(r, TQ)))
    P['flock'] = pu.Flock(crowd1(), 1); P.update({k: f() for k, f in FL.items()}); P.update({n: p(getattr(pu, f)) for n, f in (('bed', 'bed'), ('glow', 'glowball'), ('sleigh', 'sleigh'), ('storm', 'storm'), ('cups', 'cups'))}); P['stack'] = p(lambda r: pu.stack(r, 8)); P['pil'] = p(lambda r: inst(gb.puff(31, mat('#ffe27a', .9), .03, 1.6, 4, 3.6), T(0, 0, .15) @ Sc(.42, .36, .15), r.root))
    [setattr(o.root, 'parent', s.ride) for o in (*s.c.values(), *s.d.values(), *P.values()) if hasattr(o, 'root')]; [setattr(e, 'parent', s.ride) for q in P.values() if hasattr(q, 'hop') for e in q.e]
    E = s.sky.e; E[0].position = 0.; E[1].position = .42; E.new(.06); E.new(.20); ld = bpy.data.lights.new('milo', 'AREA'); ld.size = .9; ld.color = hexk('#ffdcae')[:3]; s.lo = bpy.data.objects.new('milo', ld); bpy.context.scene.collection.objects.link(s.lo); HAZE(210., '#d9b8f6', .62, 24); s.reset()
def HAZE(far, col, mx, near):
    """air: far things take the lilac colour of the sky"""
    for m in bpy.data.materials:
        if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes: continue
        t = m.node_tree; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; r, e, x = N('MapRange'), N('Emission'), N('MixShader'); r.inputs[1].default_value = near; r.inputs[2].default_value = far; r.inputs[4].default_value = mx; L(N('CameraData').outputs['View Distance'], r.inputs[0]); e.inputs[0].default_value = hexk(col); L(r.outputs[0], x.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
# ---------- acting ----------
def pup(s, n, pos, yaw=0., **k): z = pos[2] if len(pos) > 2 else 0.; s.d[n].p = dict(s.d[n].REST, pos=(pos[0], pos[1], z), yaw=yaw, **k)
def hands(h, x, y, z, dz=0.): h.p['hr'] = (-x, y, z); h.p['hl'] = (x, y, z + dz)
def inhand(h, P, q, r, dy=0.): P.root.matrix_basis = h.M_root() @ h.M_body() @ T(*q) @ R('X', dy) @ Sc(r, r, r)
W_ = lambda t, a, b: ss(t, a, b)
def M0(s, pos=(0, 0, 0), yaw=0., f=GLAD, **k): h = s.c['milo']; h.p.update(pos=pos if len(pos) == 3 else (*pos, 0.), yaw=yaw, f=dict(f)); h.p.update(**k); return h
def hold(s, t=0., z=.24, r=.205, jig=0., hop=0., tilt=-.10, sq=0.):
    """Milo keeps his snowball in both hands"""
    h = s.c['milo']; j = jig * sin(t * 46); hands(h, .235, -.42, z - .11); s.p['ball'].root.matrix_basis = h.M_root() @ h.M_body() @ T(.02 * j, -.50, z + hop) @ R('X', tilt) @ R('Y', .22 * j) @ Sc(r * (1 + sq), r * (1 + sq), r * (1 - sq))
def ride(s, t=0., pk=0.): h = s.c['milo']; s.p['ball'].root.matrix_basis = h.M_root() @ h.M_body() @ T(0, .46, .50 + .05 * abs(sin(t * 6)) + pk) @ R('Y', .10 * sin(t * 5)) @ R('Z', pi) @ Sc(.20, .20, .20)
def kid(s, n, pos, yaw=0., f=GLAD, arms=None, **k):
    h = s.c[n]; h.p.update(pos=pos if len(pos) == 3 else (*pos, 0.), yaw=yaw, f=dict(f)); h.p.update(**k)
    if arms == 'up': h.p['hr'] = (-.50, -.10, .84); h.p['hl'] = (.50, -.10, .84)
    elif arms == 'clap': h.p['hr'] = (-.16, -.42, .34); h.p['hl'] = (.16, -.42, .34)
    elif arms == 'fwd': h.p['hr'] = (-.24, -.44, .20); h.p['hl'] = (.24, -.44, .20)
    return h
def carry(s, t, n, c):
    """puppy n holds blanket c in its mouth"""
    s.d[n].apply(t); k = s.d[n].p['k'] * 1.18; s.p[c].root.matrix_basis = s.d[n].mouth() @ R('X', .05 * sin(t * 9) - .15) @ T(0, -.02, .0) @ Sc(.62, .62, .62)
def trot(s, t, n, a, b, u, yaw=None, z=None, v=2.4, **k):
    """puppy walks from a to b; u = 0..1"""
    x, y = lerp(a[0], b[0], u), lerp(a[1], b[1], u); d = math.hypot(b[0] - a[0], b[1] - a[1]); pup(s, n, (x, y, z(x, y) if z else 0.), math.atan2(b[0] - a[0], a[1] - b[1]) if yaw is None else yaw, go=1. if 0 < u < 1 else 0., ph=u * d * 1.9 + rnd(len(n)), **k)
def ring(n, r, c=(0, 2.), a0=0.): return [(c[0] + r * cos(a0 + i * 2 * pi / n), c[1] + r * sin(a0 + i * 2 * pi / n), a0 + i * 2 * pi / n) for i in range(n)]
def along(h, t, a, b, T_, style='walk', z=None, arms=True):
    u = clamp(t / T_); x, y = lerp(a[0], b[0], u), lerp(a[1], b[1], u); d = math.hypot(b[0] - a[0], b[1] - a[1]); h.p['pos'] = (x, y, z(x, y) if z else 0.); h.p['yaw'] = math.atan2(b[0] - a[0], a[1] - b[1]); gait(h, u * d, style, 1., arms=arms)
@shot
def s1(s, L, w):
    s.use('k1', 'milo', 'pip', 'tomo', 'lina', 'oli', 'tot', 'greg', 'flake', *PUPS, 'ball', 'b1', 'e1', 'e2', 'pop', 'pop2')
    def f(t):
        C = s.c; P = s.p; m = C['milo']; pat = abs(sin(t * 7.)); q = sin(t * 2.2)
        fly = 1 - (1 - clamp(t / 1.7)) ** 3; m.p.update(pos=(-.28, -4.35, 0), yaw=.06 + .05 * q, head=(.05, .10 * sin(t * 1.4) - .04, -.10), roll=-.02, f=dict(lid=1., brow=.60, bang=-.30, mo=0., sm=.10 if t > 1.5 else .35, mw=.80, mx=.016, look=(.0, -.45 if t < 1.5 else 0.))); hands(m, .235, -.42, .17, .01); inhand(m, P['ball'], (0, -.50, .30), .215, -.10)
        # the rule, left to right: pat ... ears ... pop ... hug
        o = C['oli']; o.p.update(pos=(-2.0, -.05, 0), yaw=.25, lean=.28, head=(.10, 0, 0), f=dict(GLAD, mo=.3)); o.p['hr'] = (-.24, -.36, .18 + .16 * pat); o.p['hl'] = (.24, -.36, .18 + .16 * (1 - pat)); o.p['f'] = dict(GLAD if t < 1.65 else JOY); P['b1'].at((-1.80, -.73, .38), 0, k=.38 if t < 1.0 else 1e-3); P['e2'].at((-1.80, -.73, .40), 0, 0, .07 * sin(t * 40), k=.40 if 1.0 <= t < 1.65 else 1e-3)
        h = C['tomo']; h.p.update(pos=(-.92, .55, 0), yaw=.08, lean=.22 if t < .55 else 0., f=dict(WOW) if t < .55 else dict(JOY)); h.p['hr'] = (-.36, -.34, .30 + .10 * pat); h.p['hl'] = (.36, -.34, .30 + .10 * pat); P['e1'].at((-.86, -.22, .42 + .03 * pat), .05, 0, .05 * sin(t * 30), k=.40 if t < .55 else 1e-3); Q = (-.86, -.26, .30) if t < 1.45 else (-1.80, -.76, .30); a = .5 if t < 1.45 else 1.6; P['pop2'].at(Q, k=1. if a <= t < a + .8 else 1e-3); P['pop2'].go(clamp((t - a) / .8))
        h = C['pip']; h.p.update(pos=(.98, .65, 0), yaw=-.10, sq=1 + .01 * q, f=dict(GLAD, mo=.7)); h.p['hr'] = (-.52, -.10, .78 + .05 * q); h.p['hl'] = (.52, -.10, .80 - .05 * q); u = .55 + .06 * sin(t * 6); pup(s, 'w1', (.62, -.45, .20 + .10 * abs(sin(t * 5))), -.15, pitch=-.50, paw=.9, mo=1., ears=.9, go=.35, ph=.2); P['pop'].at((.62, -.1, .22), k=1e-3); P['pop'].go(u)
        h = C['lina']; h.p.update(pos=(2.05, -.1, 0), yaw=-.22, head=(.02, .1, .12), f=dict(GLAD, mo=.35)); h.p['hr'] = (-.22, -.44, .16); h.p['hl'] = (.22, -.44, .12); pup(s, 'cr', (1.93, -.64, .42), -.15, sit=.35, mo=.8, head=(0, .1, -.1), k=.82)
        h = C['tot']; h.p.update(pos=(1.62, 4.9, 0), yaw=-.1, f=dict(JOY)); h.p['hr'] = (-.40, -.1, .58); h.p['hl'] = (.40, -.1, .58); 0; 
        h = C['greg']; h.p.update(pos=(-2.75, 4.9, 0), yaw=.35, f=dict(GLAD)); h.p['hl'] = (.62, -.12, 1.05 + .1 * q); h = C['flake']; h.p.update(pos=(-1.15, 5.4, 0), yaw=.1, f=dict(JOY, mo=.3)); h.p['hr'] = (-.28, -.36, .46); h.p['hl'] = (.28, -.36, .46)
        pup(s, 'pk', (.68, -3.7), -.55, sit=1., head=(-.28, .25, .14), mo=.8); pup(s, 'bl', (-1.62, -2.9), .6, go=.8, ph=t * 2.2, mo=.9); pup(s, 'ye', (1.70, -2.7), -.9, go=.8, ph=t * 2.2 + .4, mo=.6); B = lambda a: 1 + .30 * math.exp(-5 * max(0, t - a)) * sin((t - a) * 16); pup(s, 'w2', (-.1, 3.3), .5, sit=1.) if t < .55 else pup(s, 'w2', (-.86, -.45, .40 * max(0, sin(min(1, (t - .55) / .5) * pi))), .05, k=1.1, sq=B(.55), mo=1., ears=.8, sit=.3, head=(-.1, 0, .1)); pup(s, 'w3', (2.75, 3.6), -.5, go=.7, ph=t * 2., mo=1.) if t < 1.65 else pup(s, 'w3', (-1.80, -.95, .40 * max(0, sin(min(1, (t - 1.65) / .5) * pi))), .15, k=1.1, sq=B(1.65), mo=1., ears=.8, sit=.3, head=(-.1, 0, -.1))
        s.shot((.0, lerp(-9.9, -8.75, fly), lerp(4.1, 2.85, fly)), (.0, -.2, lerp(1.30, 1.08, fly)), 21.5)
    return f
def crowd1():
    """all over the square, the statue, the snow banks and between the houses"""
    W = [(x, y, 0., None, 1.0 + .25 * rnd(i)) for i in range(1500) for x, y in [((rnd(i * 2) - .5) * 19, -6 + 19 * rnd(i * 2 + 1))] if math.hypot(x, y - 3.5) < 9.8 and math.hypot(x + .2, y + 3.0) > 1.55 and not (abs(x + .2) < .75 and -3 < y < -.4) and math.hypot(x, y - 9.2) > 1.8]; K = []
    for w in W:
        if all((w[0] - u[0]) ** 2 + (w[1] - u[1]) ** 2 > .70 ** 2 for u in K): K.append(w)
    return K + [(1.35 * cos(a), 9.2 + 1.35 * sin(a), .42, a + pi / 2, .9) for a in np.linspace(-pi * .95, -.05 * pi, 7)] + [(10.2 * cos(a), 3.5 + 10.2 * sin(a), .30, None, 1.1) for a in np.linspace(-.35, pi + .35, 34)]
@shot
def s2(s, L, w):
    s.use('k1', 'milo', 'ball', 'flock')
    def f(t): m = s.c['milo']; m.p.update(pos=(-.2, -3.0, 0), yaw=.05, k=1., head=(-.30, .25 * sin(t * 1.6), 0), f=dict(WOW, look=(.3 * sin(t * 1.6), .3))); hands(m, .285, -.37, .24); inhand(m, s.p['ball'], (0, -.50, .33), .225, -.3); s.p['flock'].hop(t); s.shot((0, -9.4, 5.9), (0, 2., 2.15), 18, (0, -10.6, 7.0), (0, 2., 2.2), t, L)
    return f
# ---------- hook ----------
GOLD = ('#fff6d8', '#ffe08a')
@shot
def s3(s, L, w):
    s.use('k1', 'milo', 'ball', 'pk', 'w2', 'cr', 'ye')
    def f(t): M0(s, (0, -4.9), .04, dict(HMM, sm=.05, look=(0, -.8)), head=(.20, 0, .10 * W_(t, .2, .6))); hold(s, t, .20, .20); pup(s, 'pk', (-.78, -4.5), .5, sit=1., head=(-.2, -.2, 0), mo=1.); pup(s, 'w2', (.80, -4.4), -.5, sit=1., head=(-.2, .2, 0), mo=1.); pup(s, 'cr', (-1.1, -3.2), .3, sit=1.); pup(s, 'ye', (1.2, -3.1), -.3, go=1., ph=t * 2); s.shot((0, -7.7, 1.25), (0, -4.9, 1.12), 27, (0, -7.2, 1.15), (0, -4.9, 1.08), t, L)
    return f
def almost(place, kind, pos=(0, -1.2), pups=('w1', 'bl', 'pk', 'ye', 'cr'), loc=(0, -4.6, 1.45), tgt=(0, -1.2, .98), lens=29, z=0.):
    """the refrain: the ball nearly changes"""
    def g(s, L, w):
        s.use(place, 'milo', 'ball', 'pop', *pups)
        def f(t):
            a = .55; k = W_(t, .15, .4) * (1 - W_(t, a + .55, a + .75)); up = 0.
            if kind == 'hop': up = .34 * max(0, sin(clamp((t - .5) / .5) * pi)) + .15 * max(0, sin(clamp((t - 1.) / .35) * pi)); k *= .5
            e = dict(WOW, look=(0, -.8), sm=.3) if t < 1.6 else dict(HMM, sm=.35, look=(0, -.6)); M0(s, (*pos, z), .0, e, head=(.14 - .5 * up, 0, 0), sq=1 + .03 * k); hold(s, t, .22, .215, jig=k, hop=up, sq=.10 * k * sin(t * 30) + (.16 * max(0, 1 - abs(t - .47) / .10) if kind == 'hop' else 0))
            P = s.p['pop']; u = (t - a) / .8; B = s.p['ball'].root.matrix_basis.translation; P.root.matrix_basis = T(B.x, B.y - .02, B.z - .12) @ Sc(*[(.62 if kind != 'twitch' else .42) if 0 < u < 1 else 1e-3] * 3); P.go(clamp(u))
            for i, n in enumerate(pups): q = ((-.95, .15), (.95, .10), (-1.35, 1.0), (1.35, .9), (-.5, 1.25))[i]; pup(s, n, (pos[0] + q[0], pos[1] + q[1], z), -.45 * (1 if q[0] > 0 else -1), sit=1., head=(-.25, .2 * (1 if q[0] > 0 else -1), .15 * sin(t * 2 + i)), ears=.8 * k, mo=.9)
            s.shot(loc, tgt, lens, (loc[0], loc[1] + .35, loc[2]), tgt, t, L)
        return f
    return g
SHOTS['4'] = almost('k1', 'twitch', (0, -3.6), loc=(0, -6.9, 1.45), tgt=(0, -3.6, .98))
# ---------- the neighbours' puppies ----------
def storm_(s, t, x, y, z): s.p['storm'].root.matrix_basis = T(x, y, z + .03 * sin(t * 2)); [setattr(o, 'matrix_basis', R('Z', t * (2.2 + .5 * i)) @ T(0, 0, -.14 * ((t * 1.6 + i / 3) % 1))) for i, o in enumerate(s.p['storm'].sw)]
@shot
def s5(s, L, w):
    s.use('k6', 'flake', 'milo', 'ball', 'w1', 'storm', 'pk')
    def f(t): kid(s, 'flake', (-1.05, .2), .35, JOY, 'clap'); pup(s, 'w1', (.35, -.7), -.1, k=1.75, sit=1., head=(-.05, .2 * sin(t * 2), .2 * sin(t * 3)), mo=1., ears=.5 + .5 * sin(t * 12)); storm_(s, t, .35, -.75, 1.95); M0(s, (1.55, .3), -.45, dict(WOW, look=(-.5, .4))); hold(s, t); pup(s, 'pk', (-1.7, -1.3), .7, sit=1., head=(-.3, .2, 0), mo=1.); s.shot((.1, -5.9, 1.9), (.15, .4, 1.50), 23.5, (.1, -5.3, 1.8), (.15, .4, 1.45), t, L)
    return f
@shot
def s6(s, L, w):
    s.use('k6', 'flake', 'w1', 'storm')
    def f(t): sh = W_(t, .2, .4) * (1 - W_(t, .9, 1.1)); pup(s, 'w1', (0, -.7), 0, k=1.75, sit=1., head=(.1, .5 * sh * sin(t * 26), .35 * sh * sin(t * 26)), mo=1., ears=.4 + .9 * sh); storm_(s, t, 0, -.75, 1.95); kid(s, 'flake', (-.95, .9), .2, JOY, 'up', head=(.1, 0, .1 * sin(t * 4))); s.shot((.1, -3.8, 1.25), (0, -.5, 1.18), 25, (.0, -3.5, 1.2), (0, -.5, 1.16), t, L)
    return f
@shot
def s7(s, L, w):
    s.use('k2', 'tomo', 'bl', 'sleigh', 'milo', 'ball', 'ye', 'cr')
    def f(t): [setattr(o, 'hide_render', False) for o in s.p['sleigh'].rope]; x = lerp(-.35, .45, t / L); q = .9 + 0 * x; y = lerp(1.6, .7, t / L); s.p['sleigh'].root.matrix_basis = T(x, y, .02 * abs(sin(t * 9))) @ R('Z', .30) @ Sc(1.25, 1.25, 1.25); pup(s, 'bl', (x + .02, y + .15, .50), .25, k=3.1, sit=1., sq=1 + .03 * sin(t * 9), head=(-.05, .2 * sin(t * 1.7), .12 * sin(t * 2.3)), mo=1.); h = s.c['tomo']; kid(s, 'tomo', (x + .95, y - 2.75), .30, dict(GLAD, sweat=.0)); gait(h, t * .9, 'walk', 1., arms=False); h.p['hr'] = (-.18, .30, .36); h.p['hl'] = (.18, .30, .36); h.p['lean'] += .12; M0(s, (-1.55, -.9), .55, dict(WOW, look=(.5, .5))); hold(s, t); pup(s, 'ye', (1.9, .6), -.6, sit=1., mo=1., head=(-.3, .2, 0)); pup(s, 'cr', (1.7, -1.1), -.7, sit=1., mo=1., head=(-.3, -.2, 0)); s.shot((.1, -6.9, 1.75), (.05, .5, 1.62), 23.5, (.1, -6.3, 1.7), (.05, .5, 1.6), t, L)
    return f
@shot
def s8(s, L, w):
    s.use('k2', 'tomo', 'bl', 'sleigh')
    def f(t): [setattr(o, 'hide_render', t >= 0) for o in s.p['sleigh'].rope]; s.p['sleigh'].root.matrix_basis = T(.35, 1.0, 0) @ R('Z', .15) @ Sc(1.25, 1.25, 1.25); b = 1 - (1 - clamp((t - .35) / .35)) ** 2; pup(s, 'bl', (.35, 1.1, .5), .1, k=3.1, sit=1., head=(.35 * b, .35 * b, .25 * b), mo=1. + .9 * b, lid=1 - .5 * b); kid(s, 'tomo', (-.75, -.75), .15, dict(JOY) if t > .6 else dict(WOW, look=(.5, .5)), 'up' if t > .6 else None, head=(-.1, -.2, .12 * sin(t * 6) * b)); s.shot((.1, -4.6, 1.35), (.05, .6, 1.62), 23, (.1, -4.3, 1.35), (.05, .6, 1.6), t, L)
    return f
def heap():
    """a mountain of puppies in front of Pip's door"""
    R_ = []
    for z, n, r in ((0, 15, 1.75), (0, 9, 1.05), (.40, 11, 1.25), (.42, 5, .55), (.80, 8, .85), (1.18, 5, .50), (1.52, 2, .22), (1.86, 1, 0.)): R_ += [(r * cos(a), 1.35 + .62 * r * sin(a), z, None, 1.02) for i in range(n) for a in [i * 2 * pi / n + z * 3]]
    return R_ + [(x, y, 0, None, 1.) for i in range(30) for x, y in [((rnd(i * 2 + 9) - .5) * 7.5, -1.3 + 4.5 * rnd(i * 2 + 10))] if abs(x) > 2.0]
def pips():
    """Pip's yellow house with the door buried"""
    ground(lambda x, y: -.03 + .07 * gb.nz(x * .45, y * .45, 6) + .5 * ss(math.hypot(x, y - 3), 8, 13)); home(3, 0, 4.1, 0, 1.15); gb.strip(-.75, .75, -6, 2.0, 5); [home(i, x, y, r, 1.) for i, x, y, r in ((2, -6.4, 8.5, .3), (4, 6.4, 8.5, -.3))]; [inst(tree(c, i), T(x, y, 0) @ Sc(q, q, q)) for i, (x, y, q, c) in enumerate(((-3.6, 5.2, 1.1, '#35cdb8'), (3.7, 5.2, 1.1, '#ff8fcf'), (0, 12, 1.7, '#7ea8ff')))]; [inst(lamp((PK, TQ)[i]), T(x, 2.6, 0)) for i, x in enumerate((-2.9, 2.9))]; garland([(-2.9, 2.6, 2.7), (0, 2.5, 3.2), (2.9, 2.6, 2.7)], .25, 16); gb.banks([(-4.4, 1.0), (4.5, 1.2)], 3, 1.)
@shot
def s9(s, L, w):
    s.use('kp', 'pip', 'milo', 'ball', 'heap')
    def f(t): s.p['heap'].hop(t, .07, 2.); kid(s, 'pip', (-1.35, -1.9), pi - .5, WOW, None, head=(0, .5 * sin(t * 3), 0)); h = s.c['pip']; h.p['hr'] = (-.40, -.2, .78 + .05 * sin(t * 8)); h.p['hl'] = (.40, -.2, .78 - .05 * sin(t * 8)); M0(s, (1.45, -1.7), -.5, dict(GLAD, look=(-.4, .3))); hold(s, t); s.shot((0, -7.6, 2.3), (0, 1.2, 1.62), 24, (0, -6.9, 2.2), (0, 1.2, 1.6), t, L)
    return f
@shot
def s10(s, L, w):
    s.use('kp', 'pip', 'heap', 'w1')
    def f(t): s.p['heap'].hop(t, .07, 2.); u = W_(t, .15, .55); kid(s, 'pip', (0, .55, lerp(.5, 1.35, u)), 0, dict(JOY, mo=.9), 'up', head=(-.05, 0, .12 * sin(t * 5))); pup(s, 'w1', (0, .5, lerp(1.75, 2.62, u)), 0, k=.75, curl=.4, mo=1.); s.shot((0, -4.4, 2.3), (0, .8, 1.9), 25, (0, -3.9, 2.3), (0, .8, 2.0), t, L)
    return f
# ---------- Milo's yard ----------
B3 = (('w1', 'cy'), ('bl', 'ct'), ('pk', 'cp'))
def parade(s, t, L, y0=-.6, dy=1.35, sp=.9, x=(-1.1, 1.0, -.25, 1.6, -1.8)):
    for i, n in enumerate(('w1', 'bl', 'pk', 'cr', 'ye')):
        a = (x[i] * 1.25, y0 + 2.4 + dy * i * .6); u = clamp(t * sp / 3.2); trot(s, t, n, a, (x[i], a[1] - 3.2), u, yaw=0., mo=0., head=(-.12, 0, .06 * sin(t * 6 + i)))
        if i < 3: carry(s, t, n, B3[i][1])
@shot
def s11(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk', 'cr', 'ye', 'cy', 'ct', 'cp')
    def f(t): M0(s, (-.72, -1.5), pi * .30, dict(WOW, look=(.3, -.3)), head=(.1, .1 * sin(t * 2), 0)); hold(s, t); parade(s, t, L, -.6, 1.2, .95, (.45, 1.35, .9, .1, 1.8)); s.shot((.1, -5.8, 2.0), (.1, -.4, 1.12), 25, (.1, -5.4, 1.9), (.1, -.4, 1.08), t, L)
    return f
@shot
def s12(s, L, w):
    s.use('k4', 'w1', 'bl', 'pk', 'cr', 'ye', 'cy', 'ct', 'cp')
    def f(t): parade(s, t, L, -.6, 1.0, .8, (-.50, .50, 0., 1.05, -1.05)); s.shot((.1, -3.2, .95), (.1, 0, .80), 25, (0, -3.9, .85), (0, -.6, .70), t, L)
    return f
@shot
def s13(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk', 'ye')
    def f(t): h = M0(s, (-.35, -1.6), .1, GLAD, head=(-.05, .1 * sin(t * 2), .05)); h.p['hl'] = (.55, -.15, .82 + .07 * sin(t * 9)); h.p['hr'] = (-.46, -.16, .30); s.p['ball'].at((.42, -2.0, .24), 0, k=.24); pup(s, 'w1', (-1.2, -1.9), .4, sit=1., head=(-.3, -.2, 0), mo=1.); pup(s, 'bl', (1.5, -1.2), -.5, sit=1., head=(-.2, .2, 0), mo=1.); pup(s, 'pk', (-1.5, -.4), .3, go=1., ph=t * 2.); pup(s, 'ye', (1.3, .4), -.3, sit=1.); s.shot((0, -5.5, 1.55), (0, -1.2, 1.28), 26, (0, -5.0, 1.45), (0, -1.2, 1.22), t, L)
    return f
@shot
def s14(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk', 'ye', 'cr', 'w2', 'w3')
    def f(t): h = M0(s, (-.1, .1), 0, dict(HMM, sm=.2, look=(.6 * sin(t * 2.4), -.5)), head=(.1, .35 * sin(t * 2.4), 0)); hold(s, t); [pup(s, n, (x, y), a, sit=1., head=(-.3, .15 * sin(t * 2 + i), .15 * sin(t * 3 + i)), mo=1.) for i, (n, x, y, a) in enumerate((('w1', -1.05, -.5, .5), ('bl', 1.0, -.5, -.5), ('pk', -.55, -1.25, .2), ('ye', .55, -1.25, -.2), ('cr', -1.5, .5, .6), ('w2', 1.5, .5, -.6), ('w3', .0, -1.75, 0)))]; s.shot((0, -5.4, 2.1), (0, -.2, 1.15), 25, (0, -5.0, 2.0), (0, -.2, 1.1), t, L)
    return f
@shot
def s15(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1')
    def f(t): M0(s, (0, -1.4), 0, dict(HMM, sm=.15, look=(0, -.8 if t < 1.1 else .1)), head=(.18 * (1 - W_(t, 1., 1.3)), 0, .12)); hold(s, t, .21); pup(s, 'w1', (.85, -1.5), -.5, sit=1., head=(-.35, .3, .2), mo=1.); s.shot((0, -4.2, 1.25), (0, -1.4, 1.08), 28, (0, -3.85, 1.2), (0, -1.4, 1.06), t, L)
    return f
# ---------- every morning ----------
@shot
def s16(s, L, w):
    s.use('k1', 'milo', 'ball', 'pip', 'tomo', 'pk', 'cr', 'w3')
    def f(t): h = M0(s, (0, -3.9), 0, GLAD, head=(-.04, .08 * sin(t * 2), .08 * sin(t * 4))); h.p['hr'] = (-.58, -.14, .86 + .10 * sin(t * 13)); h.p['hl'] = (.30, -.34, .22); s.p['ball'].root.matrix_basis = h.M_root() @ h.M_body() @ T(.40, -.30, .34) @ R('Z', .2) @ Sc(.19, .19, .19); kid(s, 'pip', (1.35, -1.7), -.3, JOY, 'up'); kid(s, 'tomo', (-1.45, -1.6), .3, GLAD, 'clap'); pup(s, 'pk', (-1.0, -3.9), .4, sit=1., mo=1.); pup(s, 'cr', (1.15, -3.6), -.5, sit=1., mo=1.); pup(s, 'w3', (.5, -.6), 0, go=1., ph=t * 2); s.shot((0, -7.6, 1.55), (0, -3.6, 1.26), 26, (0, -7.1, 1.45), (0, -3.6, 1.2), t, L)
    return f
@shot
def s17(s, L, w):
    s.use('k1', 'oli', 'lina', 'tot', 'b1', 'b2', 'b3', 'w2')
    def f(t):
        for n, b, x, y, v in (('oli', 'b1', -1.0, -2.2, 1.), ('lina', 'b2', .95, -1.2, .85), ('tot', 'b3', -.1, .6, .7)): d = t * v * .75; h = kid(s, n, (x + .3 * d, y - d), .20, GLAD); gait(h, d, 'walk', 1., arms=False); h.p['lean'] += .22; r = .30 + .05 * t; h.p['hr'] = (-.20, -.46, .20); h.p['hl'] = (.20, -.46, .20); k = .66 + .1 * t if n != 'tot' else .52; s.p[b].root.matrix_basis = T(x + .3 * d + .16 * k, y - d - .72, r) @ R('Z', .2) @ R('X', d / r) @ Sc(r, r, r)
        pup(s, 'w2', (1.9, -2.6 - t * .5), .1, go=1., ph=t * 2, mo=1.); s.shot((.2, -7.3, 1.9), (0, -1.6, 1.15), 25, (.2, -7.4, 1.7), (0, -2., 1.05), t, L)
    return f
@shot
def s18(s, L, w):
    s.use('k1', 'oli', 'b1', 'e1', 'pop', 'bl', 'pip', 'w1')
    def f(t): a = .95; pat = max(0, sin(clamp(t / a) * 2 * pi * 2 - pi / 2)) if t < a else 0; h = kid(s, 'oli', (0, -2.3), 0, GLAD if t < a else JOY, lean=.22 if t < a else 0.); k = W_(t, a, a + .2); h.p['hr'] = (-.26, -.40, .34 - .16 * pat) if t < a else (-.5, -.1, .82); h.p['hl'] = (.26, -.40, .34 - .16 * pat) if t < a else (.5, -.1, .82); e = t > .55; s.p['b1'].at((0, -3.05, .36), 0, k=.36 if not e else 1e-3); s.p['e1'].at((0, -3.05, .36), 0, 0, .06 * sin(t * 40), k=.38 if e and t < a else 1e-3); s.p['pop'].at((0, -2.7, .30), k=1.05 if a <= t < a + .8 else 1e-3); s.p['pop'].go(clamp((t - a) / .8)); pup(s, 'bl', (0, -3.05, .45 * max(0, sin(clamp((t - a) / .5) * pi))), 0, k=1.15 if t >= a else 1e-3, sit=.5, mo=1., ears=1 - W_(t, a + .3, a + .6), head=(-.1, 0, .15 * sin(t * 6))); kid(s, 'pip', (1.3, -1.3), -.3, JOY, 'clap'); pup(s, 'w1', (-1.1, -2.2), .4, sit=1., mo=1.); s.shot((0, -6.3, 1.45), (0, -2.6, .98), 26.5, (0, -5.9, 1.4), (0, -2.6, .96), t, L)
    return f
@shot
def s19(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'cr')
    def f(t): d = t * .8; h = M0(s, (-.35 + .25 * d, -.6 - d), .22, GLAD); gait(h, d, 'walk', 1., arms=False); h.p['lean'] += .22; h.p['hr'] = (-.2, -.46, .2); h.p['hl'] = (.2, -.46, .2); r = .40; s.p['ball'].root.matrix_basis = T(-.35 + .25 * d + .17, -.6 - d - .78, r) @ R('Z', .2) @ R('X', d / r - 1.5) @ Sc(r, r, r); pup(s, 'w1', (1.1, -.9 - d * .9), .2, go=1., ph=d * 2, mo=1.); pup(s, 'cr', (-1.35, -1.6), .5, sit=1., head=(-.2, -.3 + .2 * t, 0), mo=1.); s.shot((.2, -5.9, 1.7), (.1, -1.2, 1.15), 25.5, (.2, -5.7, 1.6), (.1, -1.5, 1.08), t, L)
    return f
@shot
def s20(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'pk')
    def f(t): a = 1.0; h = M0(s, (0, -1.3), 0, GLAD if t < a else dict(WARM, brow=.6, bang=-.35, sm=.7), lean=.16); q = max(0, sin(t * 4 * pi - pi / 2)) if t < a else 0; h.p['hr'] = (-.24, -.42, .40 - .14 * q) if t < a else (-.075, -.40, .44); h.p['hl'] = (.24, -.42, .40 - .14 * q) if t < a else (.075, -.40, .44); s.p['ball'].at((0, -2.15, .37), 0, k=.37); pup(s, 'w1', (-1.0, -1.7), .5, sit=1., head=(-.1, -.3, 0)); pup(s, 'pk', (1.0, -1.7), -.5, sit=1., head=(-.1, .3, .1 * sin(t * 4))); s.shot((0, -5.3, 1.45), (0, -1.5, 1.02), 27, (0, -4.9, 1.4), (0, -1.5, 1.0), t, L)
    return f
SHOTS['21'] = almost('k4', 'sneeze', (0, -1.3), loc=(0, -4.6, 1.45), tgt=(0, -1.3, .98))
@shot
def s22(s, L, w):
    s.use('k4', 'milo', 'ball')
    def f(t): M0(s, (0, -1.3), 0, dict(HMM, sm=-.05, lid=.8, look=(0, -.9)), head=(.28, 0, 0)); hold(s, t, .17, .215); s.shot((0, -3.5, 1.2), (0, -1.4, 1.0), 31, (0, -3.2, 1.15), (0, -1.4, 1.0), t, L)
    return f
@shot
def s23(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk')
    def f(t): h = M0(s, (-.45, -1.2), .25, dict(HMM, sm=.3, brow=.6, look=(.5, -.6) if t < 1.1 else (0, .05)), head=(.05, .1, .14)); h.p['hr'] = (-.30, -.20, .10); h.p['hl'] = (.30, -.20, .10); s.p['ball'].at((.55, -1.75, .38), -.1, k=.38); [pup(s, n, (x, y), a, sit=1., head=(.1, .2 * sin(t * 3 + i), .3 * sin(t * 2 + i))) for i, (n, x, y, a) in enumerate((('w1', 1.35, -1.5, -1.0), ('bl', .9, -.6, -.3), ('pk', -1.35, -1.4, .7)))]; s.shot((0, -5.0, 1.5), (0, -1.3, 1.05), 27, (0, -4.6, 1.4), (0, -1.3, 1.02), t, L)
    return f
# ---------- blankets ----------
@shot
def s24(s, L, w):
    s.use('k2', 'w1', 'cy', 'pip', 'greg')
    def f(t): trot(s, t, 'w1', (.2, .6), (-.1, -3.0), t / 3.3, yaw=.02); carry(s, t, 'w1', 'cy'); kid(s, 'pip', (-1.5, .6), .25, JOY, 'clap'); kid(s, 'greg', (1.6, 1.8), -.2, GLAD); s.c['greg'].p['hr'] = (-.55, -.12, .95 + .08 * sin(t * 9)); s.shot((0, -3.6, .95), (0, .4, .98), 25, (0, -5.0, .95), (0, -.9, .88), t, L)
    return f
@shot
def s25(s, L, w):
    s.use('k2', 'w1', 'cy')
    def f(t): d = t * .8; pup(s, 'w1', (0, -d), .25, go=1., ph=d * 1.9, head=(-.1, .1 * sin(t * 2), .08 * sin(t * 5))); carry(s, t, 'w1', 'cy'); s.shot((.45, -2.9 - d, .72), (0, -.1 - d, .56), 28, (.3, -2.7 - d, .66), (0, -.1 - d, .54), t, L)
    return f
@shot
def s26(s, L, w):
    s.use('k2', 'bl', 'ct', 'tomo')
    def f(t): trot(s, t, 'bl', (.3, .2), (-.2, -2.6), t / 2.8, yaw=0.); carry(s, t, 'bl', 'ct'); kid(s, 'tomo', (-1.3, .5), .3, JOY, 'up'); s.shot((.3, -3.4, .85), (-.1, .1, .85), 26, (.3, -4.4, .85), (-.1, -.9, .78), t, L)
    return f
@shot
def s27(s, L, w):
    s.use('k2', 'pk', 'ye', 'cr', 'w2', 'cp', 'cy', 'ct', 'lina')
    def f(t):
        for i, (n, c, x) in enumerate((('pk', 'cp', 0.), ('ye', 'cy', -1.0), ('cr', 'ct', 1.0))): trot(s, t, n, (x * 1.15, 1.0 + .8 * (i > 0)), (x, -2.4 + .6 * (i > 0)), t / 3.6, yaw=0.); carry(s, t, n, c)
        trot(s, t, 'w2', (.45, 3.4), (.4, .2), t / 3.6, yaw=0., mo=1.); kid(s, 'lina', (-1.9, 1.8), .3, JOY, 'clap'); s.shot((0, -3.6, 1.1), (0, .4, .85), 24, (0, -4.9, 1.05), (0, -.6, .78), t, L)
    return f
@shot
def s28(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk', 'cr', 'cy', 'ct', 'cp')
    def f(t):
        h = M0(s, (0, -.4), 0, dict(WOW, look=(0, -.8)), head=(.22, .25 * sin(t * 2), 0)); hold(s, t, .40); k = W_(t, .7, .95)
        for i, (n, c, x, a) in enumerate((('w1', 'cy', -.62, .35), ('bl', 'ct', .62, -.35), ('pk', 'cp', 0., 0.))):
            y = -1.75 - (.35 if i == 2 else 0); pup(s, n, (x * 1.45, y + .0), pi - a * 2.2 if i < 2 else pi, sit=0., head=(.25 * sin(clamp(t / .95) * pi), 0, 0), mo=k, wag=1.5); s.d[n].apply(t)
            M1 = s.d[n].mouth() @ Sc(.62, .62, .62); s.p[c].root.matrix_basis = M1 if k < .05 else T(x * .8, -1.15 - .12 * (i == 2), .09 + .22 * (1 - k)) @ R('Z', x) @ R('X', -pi / 2 * k) @ Sc(.66, .66, .66)
        pup(s, 'cr', (-1.5, .2), .5, sit=1., mo=1.); s.shot((.9, -5.0, 2.1), (0, -.8, .98), 26, (.7, -4.7, 2.0), (0, -.8, .95), t, L)
    return f
@shot
def s29(s, L, w):
    s.use('k4', 'milo', 'w1', 'bl', 'pk', 'stack', 'ball')
    def f(t): q = sin(t * 15); M0(s, (0, -.3), pi + .30 * q * W_(t, .5, .7), GLAD, lean=.10, roll=.10 * q, head=(-.05, .55, 0)); s.c['milo'].p['hr'] = (-.50, 0, .25); s.c['milo'].p['hl'] = (.50, 0, .25); s.p['ball'].at((1.45, .75, .24), 0, k=.24); [pup(s, n, (x, y), pi + a, wag=1.8, roll=.07 * sin(t * 15 + i), head=(-.1, .5 * (1 if x < 0 else -1), 0), mo=1.) for i, (n, x, y, a) in enumerate((('w1', -1.0, -.9, .15), ('bl', 1.0, -.9, -.15), ('pk', -1.5, .1, .3)))]; s.p['stack'].root.matrix_basis = T(-1.5, 1.0, 0) @ Sc(.8, .8, .8); s.shot((0, -5.2, 1.7), (0, -.5, 1.08), 26, (0, -4.9, 1.6), (0, -.5, 1.05), t, L)
    return f
@shot
def s30(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'cy', 'pk')
    def f(t): h = M0(s, (-.55, -1.1), .55, GLAD, lean=.30, head=(.15, -.1, 0)); k = W_(t, .3, .8); h.p['hr'] = (-.16, -.50, .12); h.p['hl'] = (.16, -.50, .12); s.p['cy'].root.matrix_basis = h.M_root() @ h.M_body() @ T(0, -.60, .14) @ Sc(.66, .66, .66); pup(s, 'w1', (.45, -1.95), -pi * .62, head=(-.25, 0, .25 * sin(t * 4)), mo=1. - k, wag=1.6); s.p['ball'].at((-1.35, -1.4, .24), .2, k=.24); pup(s, 'bl', (1.3, -1.0), -.8, sit=1., mo=1.); pup(s, 'pk', (1.0, .2), -.4, sit=1., mo=1.); s.shot((0, -5.0, 1.5), (0, -1.2, .98), 27, (0, -4.7, 1.4), (0, -1.2, .95), t, L)
    return f
@shot
def s31(s, L, w):
    s.use('k4', 'milo', 'stack', 'w1', 'bl', 'pk', 'cr', 'ye')
    def f(t):
        n = 1 + int(clamp(t / 1.7) * 7.99); M0(s, (-.15, -.2), 0, dict(WOW, look=(0, -.5), sm=.4) if t < 1.3 else dict(JOY), head=(.1 - .1 * W_(t, 1.2, 1.5), 0, .08 * sin(t * 7)), hr=(-.50, -.12, .62 + .2 * W_(t, 1.2, 1.5)), hl=(.50, -.12, .62 + .2 * W_(t, 1.2, 1.5))); S = s.p['stack']; S.root.matrix_basis = T(-.15, -1.25, 0) @ Sc(1.05, 1.05, 1.05)
        for i, o in enumerate(S.b): u = clamp(t / 1.7 * 8 - i); o.matrix_basis = T(.05 * (rnd(i) - .5) + .03 * sin(t * 6) * i * .2, .04 * (rnd(i + 3) - .5), .118 * i + .5 * (1 - u) ** 2) @ R('Z', .35 * (rnd(i + 7) - .5)) @ Sc(*[1. if u > 0 else 1e-3] * 3)
        for i, (q, a) in enumerate(zip(('w1', 'bl', 'pk', 'cr', 'ye'), (-2.55, -.60, .75, .12, 3.05))): x, y = -.15 + 1.45 * cos(a), -1.1 + .85 * sin(a); pup(s, q, (x, y), math.atan2(-(-.15 - x) * -1, y + 1.1) if 0 else a - pi / 2 + pi * 0, go=1., ph=t * 2.4 + i * .3, mo=1., wag=1.6, lift=.05 * abs(sin(t * 8 + i)))
        s.shot((.0, -5.6, 2.1), (0, -.8, 1.05), 25, (0, -5.1, 2.0), (0, -.8, 1.02), t, L)
    return f
@shot
def s32(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl')
    def f(t): h = M0(s, (0, -1.5), 0, dict(GLAD, brow=.5, bang=.25, sm=.8), head=(-.04, .06 * sin(t * 3), .08)); k = W_(t, .35, .6); h.p['hl'] = (.42, -.26, lerp(.25, .86, k)); h.p['hr'] = (-.30, -.34, .20); s.p['ball'].root.matrix_basis = h.M_root() @ h.M_body() @ T(-.40, -.30, .32) @ Sc(.19, .19, .19); pup(s, 'w1', (-1.0, -1.2), .4, sit=1., head=(-.35, -.3, 0), mo=1.); pup(s, 'bl', (1.0, -1.1), -.4, sit=1., head=(-.35, .3, 0), mo=1.); s.shot((0, -4.8, 1.35), (0, -1.4, 1.18), 28, (0, -4.3, 1.3), (0, -1.4, 1.14), t, L)
    return f
@shot
def s33(s, L, w):
    s.use('k4', 'milo', 'ball', 'w1', 'bl', 'pk', 'ye', 'stack')
    def f(t): M0(s, (-.6, -.6), .35, dict(GLAD, look=(.5, -.4)), hl=(.56, -.34, .44 + .03 * sin(t * 6)), hr=(-.32, -.30, .15)); s.p['ball'].at((.25, -1.55, .36), .05, k=.36); s.p['stack'].root.matrix_basis = T(1.25, -.6, 0) @ Sc(.95, .95, .95); [pup(s, n, (x, y), a, curl=.0, sit=1., head=(-.1, .2 * sin(t * 2 + i), .15), mo=.8) for i, (n, x, y, a) in enumerate((('w1', -.55, -2.0, .5), ('bl', 1.1, -1.9, -.5), ('pk', .55, -.2, -.2), ('ye', -1.5, -1.1, .6)))]; s.shot((.1, -5.5, 2.0), (.1, -.9, 1.02), 26, (.1, -5.0, 1.9), (.1, -.9, 1.), t, L)
    return f
# ---------- the plane flies over (70-74 s): open sky in the upper third, faces low ----------
@shot
def s34(s, L, w):
    s.use('k5', 'milo', 'cocoa', 'greg', 'lina', 'w1', 'bl', 'pk', 'ball')
    def f(t): k = W_(t, .5, 1.0); h = M0(s, (-.25, -1.9), .15, dict(GLAD, look=(0, .9 * k)), head=(-.30 * k, 0, 0)); h.p['hr'] = (-.56, -.14, .62 + .06 * sin(t * 11)); h.p['hl'] = (.34, -.2, .2); ride(s, t); kid(s, 'cocoa', (.05, 4.0, .28), 0, JOY, 'up'); kid(s, 'greg', (-2.0, .3), .2, GLAD, head=(-.3 * k, 0, 0)); kid(s, 'lina', (1.75, -.2), -.3, JOY, 'up', head=(-.25 * k, 0, 0)); pup(s, 'w1', (.65, -2.1), -.3, sit=1., head=(-.4 * k - .1, 0, 0), mo=1.); pup(s, 'bl', (-1.25, -1.5), .3, sit=1., head=(-.4 * k - .1, 0, 0), mo=1.); pup(s, 'pk', (1.3, -1.2), -.5, sit=1., head=(-.3, .2, 0), mo=1.); s.shot((0, -7.6, 1.55), (0, .6, 2.95), 20.5, (0, -7.3, 1.5), (0, .6, 2.95), t, L)
    return f
@shot
def s35(s, L, w):
    s.use('k5', 'milo', 'cocoa', 'cups', 'w1', 'cr', 'lina')
    def f(t): k = W_(t, .3, .9); kid(s, 'cocoa', (-.62, 1.6), .55, JOY, 'fwd'); h = M0(s, (.55, .9), -.95, GLAD, head=(.1, 0, 0)); h.p['hr'] = (-.24, -.46, .22); h.p['hl'] = (.24, -.46, .22); A = s.c['cocoa'].M_root() @ s.c['cocoa'].M_body() @ T(0, -.62, .20); s.p['cups'].root.matrix_basis = T(lerp(-.25, .12, k), lerp(1.0, 1.0, k), .88 + .02 * sin(t * 4)) @ R('Z', .1) @ Sc(.85, .85, .85); pup(s, 'w1', (-.9, .1), .5, sit=1., head=(-.4, -.3, 0), mo=1.); pup(s, 'cr', (1.45, .0), -.5, sit=1., head=(-.35, .3, 0), mo=1.); kid(s, 'lina', (2.0, 2.2), -.4, JOY, 'clap'); s.shot((0, -4.6, 1.35), (0, 1.8, 2.55), 21.5, (0, -4.3, 1.35), (0, 1.8, 2.5), t, L)
    return f
# ---------- grandma Flake ----------
@shot
def s36(s, L, w):
    s.use('k6', 'milo', 'flake', 'stack', 'pk', 'bl', 'ball')
    def f(t): kid(s, 'flake', (-.75, .3), .55, WARM, 'fwd'); h = M0(s, (.75, .1), -.6, GLAD); h.p['hr'] = (-.26, -.46, .14); h.p['hl'] = (.26, -.46, .14); ride(s, t); k = W_(t, .5, 1.2); S = s.p['stack']; A = h.M_root() @ h.M_body() @ T(0, -.56, .06); a = T(-.35, -.35, .62); S.root.matrix_basis = T(*a.translation.lerp(A.translation, k)) @ R('Z', -.4) @ Sc(.62, .62, .62); pup(s, 'pk', (-1.5, -.8), .5, sit=1., mo=1.); pup(s, 'bl', (1.7, -.6), -.5, sit=1., mo=1.); s.shot((0, -5.5, 1.6), (0, .4, 1.35), 24, (0, -5.1, 1.5), (0, .4, 1.3), t, L)
    return f
@shot
def s37(s, L, w):
    s.use('k6', 'milo', 'flake', 'stack', 'w1', 'ball')
    def f(t): h = M0(s, (.1, -1.1), 0, dict(arc=.8, brow=.4, mo=0., sm=.95), head=(.08, 0, .16)); h.p['hr'] = (-.30, -.42, .10); h.p['hl'] = (.30, -.42, .10); ride(s, t); s.p['stack'].root.matrix_basis = h.M_root() @ h.M_body() @ T(0, -.54, .02) @ Sc(.60, .60, .60); kid(s, 'flake', (-1.05, .5), .25, JOY, 'clap'); pup(s, 'w1', (.95, -1.2), -.5, sit=1., head=(-.35, .3, 0), mo=1.); s.shot((0, -4.6, 1.4), (0, -.9, 1.14), 27, (0, -4.3, 1.35), (0, -.9, 1.12), t, L)
    return f
# ---------- ice bridge ----------
BZ = lambda x: 1.35 * max(0, cos(clamp(x / 4.6, -1, 1) * pi / 2))
@shot
def s38(s, L, w):
    s.use('k7', 'milo', 'ball', 'stack', 'w1', 'bl', 'pk')
    def f(t):
        x = lerp(-1.7, -.2, t / L); h = M0(s, (x, 0, BZ(x)), .9, dict(WOW, sm=.5, mo=.3), roll=.16 * sin(t * 7)); gait(h, x + 2, 'walk', 1., arms=False); h.p['hr'] = (-.28, -.44, .12); h.p['hl'] = (.28, -.44, .12); ride(s, t, .05 * sin(t * 7)); s.p['stack'].root.matrix_basis = h.M_root() @ h.M_body() @ T(0, -.56, .02) @ R('Y', .08 * sin(t * 7)) @ Sc(.55, .55, .55)
        for i, n in enumerate(('w1', 'bl', 'pk')): q = x - 1.25 - .8 * i if i else x + 1.5; pup(s, n, (q, .1 * (-1) ** i, BZ(q)), pi / 2 - .5, go=1., ph=t * 2.2 + i * .3, mo=1.)
        s.shot((-.8, -5.0, 2.5), (-.8, .2, 1.95), 24, (.2, -4.7, 2.5), (.1, .2, 2.05), t, L)
    return f
@shot
def s39(s, L, w):
    s.use('k7', 'milo', 'ball', 'w1', 'pk')
    def f(t): k = W_(t, .35, .75); h = M0(s, (.0, 0, BZ(0)), pi - .55, dict(GLAD), roll=.05 * sin(t * 6), head=(0, .9 * k, 0)); ride(s, t, .16 * k); pup(s, 'w1', (-1.15, .0, BZ(-1.15)), 1.1, sit=1., head=(-.4, 0, 0), mo=1.); pup(s, 'pk', (1.25, .1, BZ(1.25)), -1.1, sit=1., head=(-.4, 0, 0), mo=1.); s.shot((.1, -3.5, 2.75), (0, .1, 2.28), 27, (.05, -3.1, 2.7), (0, .1, 2.30), t, L)
    return f
SHOTS['40'] = almost('k7', 'hop', (0, 0), ('w1', 'bl'), loc=(0, -3.6, 2.75), tgt=(0, 0, 2.33), z=1.35)
# ---------- pink hill ----------
@shot
def s41(s, L, w):
    s.use('k8', 'milo', 'ball', 'w1', 'bl', 'pk', 'ye', 'cr')
    def f(t):
        y = lerp(-2.6, -.6, t / L); z = lambda x, y: HZ(x, y) + .10; h = M0(s, (PX(y), y, z(PX(y), y)), pi - .2, GLAD, lean=.05); gait(h, y + 3, 'walk', 1.); ride(s, t)
        for i, n in enumerate(('w1', 'bl', 'pk', 'ye', 'cr')): q = y + (-1.3, -2.1, 1.3, 2.2, 3.2)[i]; x = PX(q) + (.35, -.3, .25, -.25, .2)[i]; pup(s, n, (x, q, z(x, q) + .02), pi - .5 * cos(q * .42), go=1., ph=t * 2.3 + i * .3, mo=1., pitch=-.2, head=(-.2, .6 if i % 2 else -.6, 0))
        s.shot((-.5, -7.6, 2.7), (-.7, 1.6, 2.35), 24, (-.2, -6.0, 3.1), (-.2, 2.4, 2.7), t, L)
    return f
@shot
def s42(s, L, w):
    s.use('k8', 'milo', 'ball', 'w1', 'ye')
    def f(t): d = t * .7; y = 1.0 + d; x = PX(y); z = lambda x, y: HZ(x, y) + .10; h = M0(s, (x, y, z(x, y)), pi, GLAD, head=(0, .25 * sin(t * 2), 0)); gait(h, d, 'walk', 1.); ride(s, t); q = y - .5; pup(s, 'w1', (x - .85, q, z(x - .85, q)), pi - .2, go=1., ph=d * 2, head=(-.3, .8, 0), mo=1.); pup(s, 'ye', (x + .85, q, z(x + .85, q)), pi + .2, go=1., ph=d * 2 + .3, head=(-.3, -.8, 0), mo=1.); H_ = z(x, y); s.shot((x + .5, y - 3.3, H_ + 1.35), (x, y + .2, H_ + 1.02), 27)
    return f
# ---------- top of the hill ----------
def rim(s, t, N, r=2.2, sit=1., c=(0, 2.), a0=.2, **k):
    for i, n in enumerate(N): a = a0 + i * 2 * pi / len(N); pup(s, n, (c[0] + r * cos(a), c[1] + r * sin(a)), a - pi / 2, sit=sit, head=(-.15, .15 * sin(t * 2 + i), .12 * sin(t * 3 + i)), mo=.9, **k)
@shot
def s43(s, L, w):
    s.use('k9', 'milo', 'ball', 'w1', 'pk', 'bl', 'ye')
    def f(t): h = M0(s, (-2.9, 2.9), pi * .86, GLAD, lean=-.06, head=(-.35, .5, 0)); h.p['hr'] = (-.20, -.30, 1.02 + .03 * sin(t * 5)); h.p['hl'] = (.20, -.30, 1.02 + .03 * sin(t * 5)); s.p['ball'].at((0, 2., .46), 0, k=.46); [pup(s, n, (x, y), a, sit=1., head=(-.35, .2, 0), mo=1.) for n, x, y, a in (('w1', -1.9, 1.9, .9), ('pk', 1.6, 1.2, -.4), ('bl', -1.0, .2, .2), ('ye', 1.1, 2.9, -.3))]; s.shot((-.9, -3.6, 2.1), (-1.9, 2.6, 1.62), 23, (-1.0, -3.1, 2.0), (-1.9, 2.6, 1.6), t, L)
    return f
@shot
def s44(s, L, w):
    s.use('k9', 'milo', 'ball', 'pil', 'w1', 'cr', 'w2')
    def f(t): k = W_(t, .7, 1.1); h = M0(s, (-.1, -1.5), .0, dict(GLAD, look=(.0, -.5)), lean=.10 + .25 * k, head=(.1, 0, 0)); h.p['hr'] = (-.34, -.42, .26 - .2 * k); h.p['hl'] = (.34, -.42, .26 - .2 * k); A = (h.M_root() @ h.M_body() @ T(0, -.62, .25)).translation; s.p['pil'].root.matrix_basis = T(A.x, A.y, lerp(A.z, .02, k)) @ Sc(.95, .95, .95); s.p['ball'].at((0, 2.2, .46), 0, k=.46); pup(s, 'w1', (1.1, -1.9), -.5, sit=1., head=(-.2, .3, 0), mo=1.); pup(s, 'cr', (-1.35, -1.2), .5, sit=1., head=(-.2, -.3, 0), mo=1.); pup(s, 'w2', (1.9, 1.), -.5, curl=.6); s.shot((0, -5.6, 2.1), (0, -.4, 1.05), 25, (0, -5.2, 2.0), (0, -.4, 1.0), t, L)
    return f
DUSK = dict(EVE)
@shot
def s45(s, L, w):
    s.use('k9', 'milo', 'ball'); s.lk = EVE; s.amt = 2.2
    def f(t): h = M0(s, (-.1, .1), pi - .1, GLAD, head=(-.30, .3 * sin(t), 0)); h.p['hr'] = (-.46, -.25, .60); h.p['hl'] = (.46, -.25, .60); s.p['ball'].at((.9, 1.6, .42), 0, k=.42); s.shot((0, -5.2, 2.0), (0, 2., 2.2), 21.5, (0, -5.5, 2.3), (0, 2., 2.35), t, L)
    return f
@shot
def s46(s, L, w):
    s.use('k9', 'milo', 'ball'); s.lk = EVE; s.amt = 2.2
    def f(t): M0(s, (0, -1.5), 0, dict(WARM, mo=.35, look=(0, .8)), head=(-.24, .15 * sin(t * 1.5), .05)); hold(s, t, .32); s.shot((0, -4.6, 1.2), (0, -1.4, 1.22), 28, (0, -4.3, 1.15), (0, -1.4, 1.2), t, L)
    return f
# ---------- where are the puppies ----------
@shot
def s47(s, L, w):
    s.use('k3', 'milo'); s.lk = EVE
    def f(t): h = M0(s, (0, -2.2), pi + .0, HMM, head=(0, .6 * sin(t * 3.2), 0)); h.p['hr'] = (-.55, -.2, .30); h.p['hl'] = (.55, -.2, .30); s.shot((0, -7.2, 2.5), (0, 2., 1.62), 21.5, (0, -6.6, 2.3), (0, 2., 1.6), t, L)
    return f
@shot
def s48(s, L, w):
    s.use('k3', 'milo', 'ball'); s.lk = EVE
    def f(t): h = M0(s, (-.3, 2.6), .1, dict(HMM, look=(.8 * sin(t * 3), .1), brow=.5), head=(-.02, .45 * sin(t * 3), 0)); hold(s, t); s.shot((.1, -.9, 1.35), (.0, 2.7, 1.12), 26, (.1, -.5, 1.3), (.0, 2.7, 1.1), t, L)
    return f
@shot
def s49(s, L, w):
    s.use('k9', 'milo', 'ball', 'w1', 'flup'); s.lk = EVE
    def f(t): k = W_(t, .2, .5); h = M0(s, (0, -.6), 0, dict(WOW, mo=.9 * k, look=(0, -.1))); hold(s, t, .30, hop=.05 * k); pup(s, 'w1', (.95, -1.0), -.5, sit=1., mo=1., wag=1.7); s.p['flup'].hop(t, .10, 2., (0, 0, -2.)); s.shot((0, -4.0, 1.35), (0, -.6, 1.12), 27, (0, -3.5, 1.3), (0, -.6, 1.1), t, L)
    return f
@shot
def s50(s, L, w):
    s.use('k8', 'flhill'); s.lk = EVE
    def f(t): s.p['flhill'].hop(t, .14, 2., (0, -1.1 + .55 * t, .2 * t - .25)); s.shot((.3, -6.6, 4.1), (0, 2.6, 2.5), 22, (.3, -6.2, 4.4), (0, 3.0, 2.7), t, L)
    return f
@shot
def s51(s, L, w):
    s.use('k9', 'milo', 'ball', 'flup'); s.lk = EVE
    def f(t): h = M0(s, (0, .9), 0, dict(WOW, mo=.9, look=(.5 * sin(t * 3), 0)), head=(0, .4 * sin(t * 3), 0)); hold(s, t, .34, hop=.03 * abs(sin(t * 9))); s.p['flup'].hop(t, .20, 2., (0, 0, 0)); s.shot((0, -7.4, 4.4), (0, 1.8, 1.55), 21, (0, -8.2, 5.2), (0, 1.8, 1.6), t, L)
    return f
@shot
def s52(s, L, w):
    s.use('k9', 'milo', 'ball', *PUPS, 'flring'); s.lk = EVE
    def f(t): r = .80; s.p['ball'].at((0, 1.2, r), 0, k=r); M0(s, (1.42, 2.3), -.6, dict(WOW, sm=.4), 
        hr=(-.3, -.35, .5), hl=(.3, -.35, .5)); [pup(s, n, (1.55 * cos(a) * (1.0 if sin(a) < 0 else 1.05), 1.2 + 1.35 * sin(a)), a - pi / 2 + 0 * t + pi * 0, go=1., ph=t * 2 + i * .2, head=(-.2, 0, 0), mo=1.) for i, n in enumerate(PUPS) for a in [-2.9 + i * .44 + .15 * t]]; s.p['flring'].hop(t, .10, 1.8); s.shot((0, -5.7, 2.5), (0, 1.2, 1.12), 24, (0, -5.1, 2.3), (0, 1.2, 1.1), t, L)
    return f
@shot
def s53(s, L, w):
    s.use('k9', 'ball', 'w1', 'bl', 'pk', 'ye', 'flring'); s.lk = EVE
    def f(t): k = abs(sin(t * 4)); r = .80; s.p['ball'].root.matrix_basis = T(.06 * sin(t * 4), 1.2, r * (1 - .05 * k)) @ R('Y', .08 * sin(t * 4)) @ Sc(r * (1 + .04 * k), r, r * (1 - .05 * k)); [pup(s, n, (x * (1.0 - .05 * k), y), a, go=.5, ph=t * 1.6 + i * .2, head=(.10, 0, 0), wag=1.5, pitch=.05) for i, (n, x, y, a) in enumerate((('w1', -1.22, 1.0, pi / 2), ('bl', 1.22, 1.0, -pi / 2), ('pk', -.95, .25, pi * .72), ('ye', .95, .25, -pi * .72)))]; s.p['flring'].hop(t, .08, 1.5); s.shot((0, -3.2, 1.5), (0, 1.0, .80), 26, (0, -2.9, 1.4), (0, 1.0, .78), t, L)
    return f
@shot
def s54(s, L, w):
    s.use('k9', 'ball', 'bed', 'pop', 'milo', 'w1', 'bl', 'pk', 'ye', 'flring'); s.lk = EVE
    def f(t):
        a = .75; k = W_(t, .30, a); r = .80; q = 1 - .55 * k; s.p['ball'].root.matrix_basis = T(0, 1.2, r * q) @ Sc(r * (1 + .55 * k), r * (1 + .55 * k), r * q) @ (Sc(1, 1, 1) if t < a else Sc(1e-3, 1e-3, 1e-3)); b = 1 + .16 * math.exp(-4 * max(0, t - a)) * sin((t - a) * 17); s.p['bed'].root.matrix_basis = T(0, 1.2, 0) @ (Sc(1, 1, b) if t >= a else Sc(1e-3, 1e-3, 1e-3)); s.p['pop'].at((0, .3, .55), k=1.7 if a - .05 < t < a + .9 else 1e-3); s.p['pop'].go(clamp((t - a + .05) / .95)); M0(s, (1.25, 3.2), -.35, dict(WOW, mo=1.) if t < 1.3 else JOY, hr=(-.5, -.1, .8), hl=(.5, -.1, .8)); j = .35 * max(0, sin(clamp((t - a) / .45) * pi)); [pup(s, n, (x, y, j), c, mo=1., ears=j * 2, head=(-.1, 0, 0), sit=.3) for n, x, y, c in (('w1', -1.95, .8, 1.2), ('bl', 1.95, .8, -1.2), ('pk', -1.1, -.75, pi * .8), ('ye', 1.1, -.75, -pi * .8))]; s.p['flring'].hop(t, .10, 1.8); s.shot((0, -5.2, 2.3), (0, 1.3, .98), 24.5, (0, -5.0, 2.25), (0, 1.3, .95), t, L)
    return f
BED = lambda s, y=1.2: setattr(s.p['bed'].root, 'matrix_basis', T(0, y, 0))
@shot
def s55(s, L, w):
    s.use('k9', 'bed', 'milo', 'w1', 'bl', 'pk', 'ye', 'cr', 'flring'); s.lk = EVE
    def f(t): BED(s); h = M0(s, (1.55, 2.5), -.5, dict(JOY, mo=.8), hr=(-.3, -.42, .2 + .08 * sin(t * 12)), hl=(.3, -.42, .2 - .08 * sin(t * 12)), lean=.1); j = abs(sin(t * 5)); pup(s, 'w1', (-.25, 1.15, .20 + .55 * j), .1, mo=1., ears=j, sit=.2); [pup(s, n, (x, y), c, sit=1., mo=1., head=(-.2, 0, .2 * sin(t * 4 + i))) for i, (n, x, y, c) in enumerate((('bl', 1.75, .4, -.7), ('pk', -1.85, .5, .7), ('ye', -1.5, 2.3, .6), ('cr', .9, -.7, -.2)))]; s.p['flring'].hop(t, .12, 2.); s.shot((0, -5.6, 2.7), (0, 1.3, 1.0), 24, (0, -5.1, 2.5), (0, 1.3, 1.), t, L)
    return f
@shot
def s56(s, L, w):
    s.use('k9', 'milo', 'bed', 'w1'); s.lk = EVE
    def f(t): BED(s, 2.9); M0(s, (0, .1), 0, dict(WARM, mo=.2, look=(.1, -.1)), head=(0, .08 * sin(t * 2), .06), hr=(-.10, -.34, .40), hl=None); pup(s, 'w1', (.85, -.1), -.5, sit=1., head=(-.35, .3, .1)); s.shot((0, -3.2, 1.3), (0, .1, 1.15), 28, (0, -2.75, 1.25), (0, .1, 1.14), t, L)
    return f
@shot
def s57(s, L, w):
    s.use('k9', 'milo', 'bed', 'w1', 'bl', 'pk', 'flring'); s.lk = EVE
    def f(t): BED(s); M0(s, (-1.30, 2.0), .7, dict(WARM, look=(.5, -.5)), lean=.22, hr=(-.15, -.46, .02), hl=(.25, -.48, .02)); k = W_(t, .4, 1.1); pup(s, 'w1', (.1, 1.2, .2), -.9, curl=k, head=(.1 * k, 0, .1)); pup(s, 'bl', (1.5, .2), -.7, sit=1., mo=1.); pup(s, 'pk', (-.9, -.7), .4, sit=1., mo=1.); s.p['flring'].hop(t, .06, 1.2); s.shot((.3, -5.0, 2.3), (-.1, 1.2, .95), 25.5, (.2, -4.6, 2.2), (-.1, 1.2, .92), t, L)
    return f
@shot
def s58(s, L, w):
    s.use('k9', 'bed', *PUPS, 'flring'); s.lk = EVE
    def f(t):
        BED(s)
        for i, n in enumerate(PUPS): a = -2.7 + i * .78; u = clamp((t - .12 * i) / .9); r = lerp(2.3, .78 if i < 6 else 0., ss(u)); z = .20 * ss(u, .5, 1) + .55 * sin(clamp(u) * pi) * (u < 1); pup(s, n, (r * cos(a), 1.2 + r * sin(a), z), a + pi * .5 - pi if u < 1 else .3 * cos(a), go=1. if u < 1 else 0., ph=t * 2.5, mo=1., ears=.6 * (u < 1), curl=.8 * W_(u, .98, 1.) * W_(t, 1.4, 2.))
        s.p['flring'].hop(t, .10, 1.6); s.shot((0, -5.3, 3.1), (0, 1.2, .78), 25, (0, -4.9, 3.0), (0, 1.2, .76), t, L)
    return f
SLP = (('w1', -.55, .75, .3), ('bl', .15, .62, -.2), ('pk', .72, 1.0, -.6), ('ye', -.78, 1.45, .8), ('cr', -.05, 1.35, .1), ('w2', .55, 1.75, -.9), ('w3', -.15, 2.0, 2.6))
def sleepers(s, t, k=1.): [pup(s, n, (x, y, .17), a, curl=1., lid=.08, wag=.0, head=(.12 + .02 * sin(t * 2 + i), .2, .22), sq=1 + .02 * sin(t * 2.2 + i)) for i, (n, x, y, a) in enumerate(SLP)]
def night(s, t, kids=True):
    BED(s); sleepers(s, t)
    if kids: [kid(s, n, (x, y), a, dict(arc=1., brow=.2, mo=0., sm=.9) if n != 'greg' else WARM, 'fwd', head=(.1, 0, .14 * (1 if x < 0 else -1) + .03 * sin(t * 1.6 + x))) for n, x, y, a in (('pip', -1.95, 2.3, .5), ('tomo', 1.95, 2.3, -.5), ('flake', -.75, 3.5, .1), ('cocoa', .75, 3.6, -.1))]
@shot
def s59(s, L, w):
    s.use('k9', 'bed', *PUPS, 'milo', 'flring'); s.lk = EVE
    def f(t): BED(s); sleepers(s, t); M0(s, (-1.0, 2.75), .35, WARM, head=(.18, -.1, 0), hr=(-.25, -.44, .2), hl=(.3, -.44, .1)); s.p['flring'].hop(t, .0, 1.); s.shot((0, -3.9, 2.9), (0, 1.35, .72), 27, (0, -3.5, 2.8), (0, 1.35, .7), t, L)
    return f
@shot
def s60(s, L, w):
    s.use('k9', 'bed', 'milo', 'w1', 'bl', 'pk', 'ye'); s.lk = EVE
    def f(t): BED(s, 2.4); b = abs(sin(t * 6)) * .06; h = M0(s, (-.15, -.2, b), .08, dict(JOY, mo=.8), head=(-.08, 0, .08 * sin(t * 6))); h.p['hr'] = (-.52, -.1, .88); h.p['hl'] = (.52, -.1, .88); [pup(s, n, (x, y, .2), a, curl=1., lid=.1, head=(.1, .2, .2)) for n, x, y, a in (('w1', -.5, 2.0, .3), ('bl', .45, 1.9, -.3), ('pk', .0, 2.6, 0))]; pup(s, 'ye', (1.0, -.5), -.5, sit=1., head=(-.3, .3, 0), mo=1.); s.shot((0, -4.1, 1.5), (0, .1, 1.18), 26.5, (0, -3.7, 1.4), (0, .1, 1.16), t, L)
    return f
@shot
def s61(s, L, w):
    s.use('k9', 'bed', 'milo', *PUPS); s.lk = EVE
    def f(t): a = .32; [pup(s, n, (x, y - .2, .19 + .05 * max(0, sin(clamp((t - a) / .28) * pi))), yw, curl=1., lid=.08 if t < a + .2 or n != 'w1' else 1., wag=0., head=(.0, .2, .2)) for n, x, y, yw in SLP]; q = max(0, sin(clamp((t - a) / .28) * pi)); s.p['bed'].root.matrix_basis = T(0, 1.0, 0) @ Sc(1 + .05 * q, 1 + .05 * q, 1 + .22 * q); k = W_(t, a + .15, a + .3); M0(s, (-.1, 2.35), 0, dict(WOW, mo=.3, look=(0, -.9)) if t > a + .1 else dict(JOY), lean=.26 * k, head=(.20 * k, 0, 0), hr=(-.5, -.15, .55), hl=(.5, -.15, .55)); s.shot((0, -3.5, 2.15), (0, 1.35, .98), 26.5)
    return f
@shot
def s62(s, L, w):
    s.use('k9', 'bed', *PUPS, 'pip', 'tomo', 'flake', 'cocoa', 'milo', 'slp'); s.lk = EVE
    def f(t): night(s, t); M0(s, (-1.42, -.05), 1.0, dict(WARM, look=(.4, -.5)), head=(.1, 0, .1)); s.shot((0, -6.4, 3.4), (0, 1.5, 1.25), 23, (0, -5.9, 3.2), (0, 1.5, 1.2), t, L)
    return f
@shot
def s63(s, L, w):
    s.use('k9', 'bed', *PUPS, 'pip', 'tomo', 'flake', 'cocoa', 'slp'); s.lk = EVE
    def f(t): night(s, t); s.shot((-.9, -2.6, 1.9), (-.2, 1.5, .85), 26, (.7, -2.6, 1.9), (.2, 1.5, .85), t, L)
    return f
@shot
def s64(s, L, w):
    s.use('k9', 'bed', 'milo', 'w1', 'bl', 'pk', 'ye', 'cr', 'w2', 'w3', 'slp'); s.lk = EVE
    def f(t): BED(s, 2.9); M0(s, (0, .1), 0, dict(WARM, mo=.2, sm=.95), head=(.0, .05 * sin(t * 2), .08)); [pup(s, n, (x, y + 1.7, .17), a, curl=1., lid=.08, wag=0., head=(.12, .2, .2)) for n, x, y, a in SLP if n != 'w1']; h = s.c['milo']; hands(h, .22, -.40, .16); pup(s, 'w1', (0, 0, 0), 0); A = h.M_root() @ h.M_body() @ T(0, -.44, .12); pup(s, 'w1', (A.translation.x, A.translation.y, A.translation.z - .03), .9, k=.85, curl=.9, lid=.08, wag=0., head=(.1, .2, .2)); s.shot((0, -3.3, 1.35), (0, .1, 1.12), 27.5, (0, -2.9, 1.3), (0, .1, 1.1), t, L)
    return f
@shot
def s65(s, L, w):
    s.use('k9', 'bed', *PUPS, 'pip', 'tomo', 'flake', 'cocoa', 'milo', 'slp'); s.lk = EVE
    def f(t): night(s, t); M0(s, (-1.55, .2), .8, dict(arc=W_(t, 1., 1.4), brow=.2, mo=0., sm=.95), head=(.1, 0, .2)); s.shot((0, -5.6, 4.6), (0, 1.6, .75), 24, (0, -6.5, 5.9), (0, 1.9, .8), t, L)
    return f
@shot
def s66(s, L, w):
    s.use('k9', 'bed', 'milo', *PUPS, 'glow', 'slp'); s.lk = EVE
    def f(t): BED(s, .3); [pup(s, n, (x, y - .9, .17), a, curl=1., lid=.08, wag=0., head=(.12, .2, .2)) for n, x, y, a in SLP]; s.p['slp'].hop(t, .0, 1., (0, -.9, 0)); M0(s, (-.85, 2.15), pi - 1.15, dict(HMM, sm=.3), head=(-.05, .2, .1)); g = .5 + .5 * sin(t * 5); s.p['glow'].at((1.35, 4.3, 1.78 + .05 * g), 0, 0, 0, k=.36 + .05 * g); s.shot((0, -5.2, 2.2), (.1, 2.2, 1.35), 24, (.2, -4.3, 2.0), (.5, 2.8, 1.3), t, L)
    return f
@shot
def s67(s, L, w):
    s.use('k9', 'bed', *PUPS, 'pip', 'tomo', 'flake', 'cocoa', 'milo', 'glow', 'slp'); s.lk = EVE
    def f(t): night(s, t); M0(s, (-1.42, -.05), 1.0, dict(WARM, arc=1.), head=(.15, 0, .2)); g = .5 + .5 * sin(t * 5 + 2); s.p['glow'].at((1.55, 4.3, 2.45 + .05 * g), 0, 0, 0, k=.36 + .05 * g); s.shot((0, -5.8, 2.9), (0, 1.9, 1.3), 23.5, (0, -6.1, 3.1), (0, 1.9, 1.35), t, L)
    return f
def spots(n, r0, r1, c, seed=0, gap=.62, z=0., skip=None):
    K = []
    for i in range(n * 12):
        a = rnd(i * 2 + seed) * 2 * pi; r = math.sqrt(lerp(r0 * r0, r1 * r1, rnd(i * 2 + 1 + seed))); x, y = c[0] + r * cos(a), c[1] + r * sin(a)
        if (skip and skip(x, y)) or any((x - u[0]) ** 2 + (y - u[1]) ** 2 < gap * gap for u in K): continue
        K.append((x, y, TOP(x, y) + .01, None, 1.05))
        if len(K) >= n: break
    return K
FL = dict(heap=lambda: pu.Flock(heap(), 2), flup=lambda: pu.Flock([w for w in spots(230, 1.3, 7.2, (0, 2.), 3, skip=lambda x, y: y < .9 and abs(x) < .75 and y > -.3 or (abs(x) < 1.1 and y < -.1 and y > -3.4))], 3), flhill=lambda: pu.Flock([(x, y, HZ(x, y) + .02, None, 1.) for i in range(260) for x, y in [((rnd(i * 2) - .5) * 9, -3.5 + 15 * rnd(i * 2 + 1))]], 4), flring=lambda: pu.Flock([w for w in spots(120, 3.0, 6.4, (0, 2.), 5, skip=lambda x, y: y < .4 and abs(x) < 2.2)], 5), slp=lambda: pu.Flock([w for w in spots(120, 2.55, 6.4, (0, 2.), 7, .72, skip=lambda x, y: y < -.8 and abs(x) < 1.3 or (abs(abs(x) - 1.95) < .5 and abs(y - 2.3) < .5) or (abs(x) < 1.4 and 2.9 < y < 4.2))], 7, 12, True))
# every place once, for checking: milo for scale
def _look(place, loc, tgt, lens=21.5, z=0., lk=None):
    def g(s, L, w):
        s.use(place, 'milo', 'w1', 'bl', 'ball'); s.lk = lk or DAY
        def f(t): m = s.c['milo']; m.p.update(pos=(-.5, -1.2, z), yaw=.1, f=dict(GLAD)); hands(m, .285, -.37, .20); inhand(m, s.p['ball'], (0, -.50, .285), .225, -.10); pup(s, 'w1', (.6, -1.0, z), -.3, sit=1., mo=1.); pup(s, 'bl', (1.5, .3, z), -.6, go=1., ph=t * 2); s.shot(loc, tgt, lens, None, None, t, L)
        return f
    return g
for _n in ('k2', 'k3', 'k4', 'k5', 'k6', 'k7'): SHOTS[_n] = _look(_n, (0, -7.2, 2.6), (0, 2, 1.75), z=1.33 if _n == 'k7' else 0.)
SHOTS['k8'] = _look('k8', (0, -8.6, 2.6), (0, 2, 2.6)); SHOTS['k9'] = _look('k9', (0, -7.2, 3.2), (0, 2, 1.35)); SHOTS['k9w'] = _look('k9', (0, -7.2, 3.2), (0, 2, 1.35), lk=EVE)
