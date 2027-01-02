"""Episode 3, plan v2: the places that were missing (M2 deck, M4 school street, M5 square, M6 market stalls, M8 chain bridge) + moving folk on the far towns"""
from .kit import *
from . import giant as gi, kit, valley as va
SWAY, FOLK = [], []      # (object, rest matrix, axis, amplitude, phase) / little people of the hanging towns
COB = lambda: pbr('cob3', 'stone', '#d9b98c', .6, .7, 1.0, (.7, 1.), .20); GRS = lambda: gi.rock('lawn')
def sway(o, ax='Y', a=.06, ph=0.): SWAY.append((o, o.matrix_basis.copy(), ax, a, ph)); return o
def tick(t):
    for o, M, ax, a, ph in SWAY: o.matrix_basis = M @ R(ax, a * (sin(t * 1.9 + ph) + .35 * sin(t * 3.3 + ph * 2)))
    for o, par, A, B, ph, sp, k in FOLK:      # there and back again, turning at the ends, each with its own rhythm
        q = (t * sp + ph) % 2.; u = ss(q if q < 1 else 2 - q); d = (B - A) * (1 if q < 1 else -1); w = (t * 1.6 + ph * 5) * 2 * pi; on = min(1., 4 * min(q % 1, 1 - q % 1) + .15)
        o.matrix_basis = T(*(A + (B - A) * u)) @ T(0, 0, .10 * k * abs(sin(w)) * on) @ R('Z', math.atan2(d.x, -d.y)) @ R('Y', .10 * sin(w) * on) @ Sc(k, k, k)
def folk(par, r, n, seed, k=1.5):
    """n little people walking on the open front half of a town"""
    W_ = va.parts()['who']
    for i in range(n):
        g = lambda j: rnd(seed * 17 + i * 5 + j); a, b = [Vector((r * .62 * (2 * g(j) - 1), -r * (.18 + .55 * g(j + 1)), .09)) for j in (0, 2)]; a, b = (a, b) if (b - a).length > 2 else (a, a + Vector((3 - 6 * (a.x > 0), .5, 0))); FOLK.append((va.inst(W_[(seed * 3 + i) % 10], T(*a) @ Sc(k, k, k), par), par, a, b, g(4) * 2, 1.1 / max(2., (b - a).length), k))
# ---------- pieces ----------
def tenement(seed, w=3.5, floors=3, wall='#ffd15a', roof='#f0362a', trim='#2f8f5a', shop='#f0523c'):
    """narrow town house: stone foot, shop on the street, coloured floors with a cornice each, timbered gable to the front.  -Y is the street"""
    k = Kit(seed); d, h = 3.4, 2.05; wl = wall_(wall); dk = wood_(DARK); wh = wall_('#fff6e6'); H_ = .42 + 2.45 + h * (floors - 1); stones(k, w + .1, d + .1, .42, stone_()); k.box(w, d, H_ - .42, wl, T(0, 0, .42), .01, 'b')
    for sd in (-1, 1): [k.box(.30, .12, .27, wh, T(sd * (w / 2 - .15), -d / 2 - .03, .58 + i * .34), .03) for i in range(int((H_ - .5) / .34))]
    for i in range(floors): z = .42 + 2.45 + h * i - .05; k.box(w + .24, .26, .15, wh, T(0, -d / 2 - .07, z), .03); k.box(w + .10, .16, .09, wh, T(0, -d / 2 - .05, z - .14), .02)
    sx = 1 if seed % 2 else -1; door(k, T(-sx * w * .27, -d / 2 - .02, .42), .92, 1.75, trim); M = T(sx * w * .20, -d / 2 - .02, 1.55); window(k, M, 1.35, 1.05, None)
    for i in range(8): k.box(.235, .95, .05, mat('#fffaf0' if i % 2 else shop, .95), T(sx * w * .20 + (i - 3.5) * .24, -d / 2 - .46, 2.34) @ R('X', .42), .01); k.box(.21, .03, .16, mat('#fffaf0' if i % 2 else shop, .95), T(sx * w * .20 + (i - 3.5) * .24, -d / 2 - .89, 2.08), .01)
    n = 3 if w > 3.9 else 2
    for f in range(1, floors):
        for i in range(n): window(k, T((i - (n - 1) / 2) * w / n * .98, -d / 2 - .01, .42 + 2.45 + h * (f - 1) + 1.05), .62, 1.0, trim, f == 1 or (i + f) % 2 == 0)
    gable(k, w, d, H_, w * .78, tile_(roof), wl, .26); window(k, T(0, -d / 2 - .05, H_ + w * .26), .5, .62, None, False); chimney(k, w * .26, .5, H_ + w * .28, 1.3); return k.mesh('ten')
def stall(seed, a='#f0523c', goods=('#ff4a3d', '#ffc22e', '#8ccb45', '#ff8a2e')):
    """market stall: counter with sloping crates of fruit, striped roof on four posts"""
    k = Kit(seed); m, d = wood_('#dc9a50'), wood_(DARK); [k.box(.11, .11, 2.35 + .35 * (y > 0), d, T(x, y, 0), .02, 'b') for x in (-1.15, 1.15) for y in (-.5, .5)]; [k.box(2.3, .06, .17, m, T(0, -.52, .14 + .185 * i), .015) for i in range(4)]; k.box(2.45, 1.1, .08, m, T(0, 0, .84), .02)
    for j in range(3):
        Q = T((j - 1) * .76, -.18, 1.0) @ R('X', .35); k.box(.70, .66, .16, d, Q, .02); c = mat(goods[(j + seed) % 4], .6)
        for i in range(12): k.ball(.095, c, Q @ T((i % 4 - 1.5) * .16, (i // 4 - 1) * .19, .12 + .02 * k.g.random()), 9)
    for i in range(10): c = mat('#fffaf0' if i % 2 else a, .95); Q = T((i - 4.5) * .27, 0, 2.52) @ R('X', .33); k.box(.265, 1.6, .05, c, Q, .012); k.box(.24, .035, .20, c, Q @ T(0, -.79, -.10) @ R('X', -.33), .02)
    return k.mesh('stall')
def lamp(h=3.1):
    """-> post mesh, lantern mesh (the lantern hangs from the arm and swings)"""
    k = Kit(9); ir = mat('#2f3a52', .4, metal=.6); k.lathe([(.20, 0), (.20, .10), (.12, .18), (.07, .40), (.05, h), (.08, h + .05), (0, h + .12)], ir, None, 14); k.tube([(0, 0, h - .35), (.22, 0, h - .05), (.45, 0, h + .02), (.58, 0, h - .06)], .03, ir); return k.mesh('post'), lantern()
def lantern():
    k = Kit(10); ir = mat('#2f3a52', .4, metal=.6); k.tube([(0, 0, 0), (0, 0, -.14)], .012, ir, None, 5); k.box(.20, .20, .27, mat('#ffe2a0', .3, 2.4, name='lant3'), T(0, 0, -.33), .02); k.box(.30, .30, .07, ir, T(0, 0, -.17), .02, tap=.4); k.box(.25, .25, .05, ir, T(0, 0, -.48), .01); [k.box(.025, .025, .28, ir, T(x, y, -.33), .005) for x in (-.105, .105) for y in (-.105, .105)]; return k.mesh('lantern')
def flags(a, b, sag=.5, n=14):
    """bunting line; the whole line swings round its ends"""
    a, b = Vector(a), Vector(b); d = b - a; e = empty(None, T(*a) @ R('Z', math.atan2(d.y, d.x))); k = Kit(n); L_ = math.hypot(d.x, d.y); p = lambda u: (L_ * u, 0, d.z * u - 4 * sag * u * (1 - u)); k.tube([p(i / 20) for i in range(21)], .014, mat('#f4ecd8', .9), None, 5)
    for i in range(n): x, y, z = p((i + .5) / n); k.add([(-.13, 0, 0), (.13, 0, 0), (0, .03, -.30)], [(0, 1, 2)], mat(('#ff5d5d', '#ffd93b', '#3fc1e8', '#5fd068', '#ff8ac0', '#ffffff')[i % 6], .9), T(x, y, z))
    return sway(k.obj(e), 'X', .16, a.x)
def fence(k, a, b, c='#fff6e6'):
    a, b = Vector(a), Vector(b); n = max(2, int((b - a).length / .24)); m = wood_(c); z = math.atan2((b - a).y, (b - a).x); [k.beam(a + Vector((0, .03, h)), b + Vector((0, .03, h)), .07, .04, m) for h in (.25, .58)]
    for i in range(n + 1): k.box(.14, .05, .80, m, T(*a.lerp(b, i / n)) @ R('Z', z), .02, 'b', tap=.85)
def flowers(k, x, y, w, d, n, z=0., s=1.):
    lf = mat('#4fae3a', .9)
    for i in range(n): p = (x + w * (k.g.random() - .5), y + d * (k.g.random() - .5), z); k.ball(.12 * s, lf, T(*p) @ T(0, 0, .06), 6); k.ball(.075 * s, mat(FL[i % 5], .9), T(*p) @ T(0, 0, .20 * s), 7)
def pave(k, x0, yc, r0):
    """rings of single setts round the fountain, clipped to the round square; every few rings a red one"""
    a, b = COB(), pbr('cob4', 'stone', '#c98563', .6, .7, 1., (.7, 1.), .16); r = r0
    for q in range(40):
        n = int(2 * pi * r / .47)
        for i in range(n):
            t = (i + .5 * (q % 2)) * 2 * pi / n; x, y = r * sin(t), yc - r * cos(t)
            if x * x + (y - 2.5) ** 2 < 12.4 ** 2 and y < 8.2: k.box(2 * pi * r / n - .03, .30, .10, b if q % 6 == 5 else a, T(x0 + x, y, -.03 + .012 * k.g.random()) @ R('Z', t + .05 * (k.g.random() - .5)), .03)
        r += .325
# ---------- places ----------
def plaza(x0):
    """M5: the mayor's square - coloured town houses in a horseshoe, fountain, lamps, bunting; it hangs on chains like every town"""
    from episodes.ep03_sky import under_sea
    k = Kit(50); st = stone_('#d8cdb8'); k.lathe([(0, -.03), (12.6, -.03)], mat('#8a7458', 1.), T(x0, 2.5, 0), 64, False); pave(k, x0, 3.9, 2.95); k.lathe([(12.5, .05), (12.95, .05), (13.0, -.1), (13.0, -1.2), (12.3, -2.2), (9, -3.6), (0, -4)], st, T(x0, 2.5, 0), 64); [k.box(.62, .45, .2, st, T(x0, 2.5, 0) @ R('Z', i * 2 * pi / 120) @ T(0, -12.6, .05), .05) for i in range(120)]; [k.box(2.3, .34, .09, st, T(x0, 3.9, 0) @ R('Z', i * 2 * pi / 8) @ T(0, -2.75, .03), .03) for i in range(8)]
    C = (('#ffc93a', va.RD, '#2f8f5a', '#f0523c'), ('#ff8fa8', va.TQ, '#3b7fe0', '#2b9fd8'), ('#7fd3c4', va.OR, '#d8402f', '#8a46c9'), ('#fff0d2', va.BL, '#8a46c9', '#35b04a'), ('#ff9a5c', va.VI, '#1fa392', '#f0523c'), ('#b9a2f2', va.YE, '#d8402f', '#ff8a2e'), ('#9fd06a', va.RD, '#3b7fe0', '#ff5f8f'), ('#8ec8f5', va.PK, '#2f8f5a', '#ffb52e'))
    for i, (x, y, r, w, f) in enumerate(((-5.5, 9.3, .12, 3.7, 3), (-1.9, 9.7, .03, 3.4, 2), (5.6, 9.3, -.12, 3.7, 3), (-8.9, 6.4, .95, 3.5, 3), (8.9, 6.4, -.95, 3.5, 2), (-10.1, 2.6, 1.42, 3.5, 2), (10.1, 2.6, -1.42, 3.5, 3))): c = C[i]; va.inst(tenement(50 + i, w, f, *c), T(x0 + x, y, 0) @ R('Z', r))
    va.inst(kit.house(58, va.TQ, '#fff6e6', 'big', va.YE), T(x0 + 1.9, 10.6, 0) @ Sc(1.0, 1.0, 1.12))
    F = T(x0, 3.9, 0); wt = mat('#7fdcff', .08, .25, name='water3'); k.lathe([(1.75, 0), (1.8, .5), (1.62, .56), (1.55, .5), (1.55, .1)], st, F, 32); k.lathe([(1.56, .42), (0, .42)], wt, F, 32); k.lathe([(.34, 0), (.22, .5), (.2, 1.1), (.75, 1.3), (.8, 1.42), (.68, 1.4), (.16, 1.34), (.12, 1.8), (.38, 1.92), (.42, 2.0), (0, 1.96)], st, F, 24)
    [k.tube([tuple(F @ Vector((r1 * u * cos(a), r1 * u * sin(a), z + .5 * u - 1.5 * u * u))) for u in np.linspace(.1, 1, 8)], .035, wt, None, 6) for a in np.arange(9) * 2 * pi / 9 for r1, z in ((1.15, 1.45), (.62, 2.0))]; flowers(k, x0 - 3.6, 6.3, 1.6, .5, 14); flowers(k, x0 + 3.7, 6.3, 1.6, .5, 14); k.obj()
    P, L_ = lamp()
    for x, y, r in ((-3.9, 1.6, 0), (4.0, 1.8, pi), (-4.6, 6.0, 0), (4.8, 6.2, pi)): M = T(x0 + x, y, 0) @ R('Z', r); va.inst(P, M); sway(va.inst(L_, M @ T(.58, 0, 3.04)), 'X', .12, x + y)
    for i, (x, y, r, c) in enumerate(((-6.2, 2.6, .7, '#8a46c9'), (6.3, 2.9, -.7, '#2b9fd8'))): va.inst(stall(80 + i, c), T(x0 + x, y, 0) @ R('Z', r))
    pr = va.parts(); [va.inst(pr[n], T(x0 + x, y, 0) @ R('Z', r)) for n, x, y, r in (('barrel', -7.7, 1.1, 0), ('crate', -7.2, .5, .4), ('barrel2', 7.9, 1.5, 0), ('crate', 7.3, .9, -.3))]; [gi.tree(x0 + x, y, 0, s, i + 3, None, c) for i, (x, y, s, c) in enumerate(((-7.0, 8.2, .62, 3), (7.2, 8.3, .62, None)))]
    flags((x0 - 7.2, 6.3, 5.2), (x0 + .4, 8.6, 5.6), .9, 20); flags((x0 + .6, 8.6, 5.6), (x0 + 7.2, 6.3, 5.0), .9, 18); flags((x0 - 8.6, 2.6, 4.2), (x0 + 8.6, 2.6, 4.2), 1.0, 34)
    for sd in (-1, 1): va.chain(va.curve((x0 + sd * 12.6, 7, -.4), (x0 + sd * 30, 40, 20), 2.), 1.2)
    under_sea(x0)
def lane(x0):
    """M4: grass street, school, cottages with gardens; the giant looks over the roofs"""
    from episodes.ep03_sky import under_sea
    gi.blob(GRS(), T(x0, 5, -3.0) @ Sc(15.5, 14, 3.02), .12, .01, p=6.); k = Kit(44); cb = COB(); P = [(.2, -7), (.1, -2), (.0, 2), (.5, 5.5), (1.9, 9), (4.4, 12.5)]
    for i in range(70):
        u = i / 69 * (len(P) - 1); j = min(int(u), len(P) - 2); a, b = Vector(P[j]), Vector(P[j + 1]); p = a.lerp(b, u - j); z = math.atan2((b - a).y, (b - a).x) - pi / 2
        for q in range(7): k.box(.50 + .10 * k.g.random(), .33 + .07 * k.g.random(), .12, cb, T(x0 + p.x, p.y, .035 + .02 * k.g.random()) @ R('Z', z) @ T((q - 3) * .56 + .26 * (i % 2), 0, 0) @ R('Z', .2 * (k.g.random() - .5)), .04)
    va.inst(kit.house(3, '#2b9fd8', '#fff3df', 'sch', '#d8402f'), T(x0 - 4.7, 7.9, 0) @ R('Z', .42) @ Sc(1.0, 1.0, 1.0))
    for i, (x, y, r, kd, rf, wl, tr) in enumerate(((-7.6, 2.0, 1.15, 'cot', va.RD, '#fff6e6', '#2f8f4a'), (6.0, 2.6, -1.0, 'two', va.YE, '#ffe0d0', '#3b7fe0'), (7.6, 7.3, -.75, 'cot', va.TQ, '#fff6e6', '#d8402f'), (-11, 6.2, .9, 'two', va.VI, '#ffe9c4', '#e8a02e'), (11, 11, -.6, 'two', va.PK, '#f4f1ff', '#8a46c9'), (-.6, 15.2, .1, 'cot', va.OR, '#fff6e6', '#2f8f4a'))): va.inst(kit.house(140 + i, rf, wl, kd, tr), T(x0 + x, y, 0) @ R('Z', r))
    fence(k, (x0 - 3.0, 4.9, 0), (x0 - 2.5, 1.6, 0)); fence(k, (x0 - 2.5, 1.6, 0), (x0 - 4.6, .2, 0)); fence(k, (x0 + 2.7, 4.6, 0), (x0 + 2.8, .6, 0)); fence(k, (x0 + 2.8, .6, 0), (x0 + 5.0, -.4, 0)); [flowers(k, x0 + x, y, w, d, n) for x, y, w, d, n in ((-3.2, 2.9, .7, 2.6, 22), (3.3, 2.5, .6, 3.2, 24), (-2.5, -1.9, .7, 2.2, 14), (2.9, -2.2, .8, 2.2, 14), (-3.1, 5.9, 1.4, .5, 10))]; k.obj()
    [gi.tree(x0 + x, y, 0, s, i, None, c) for i, (x, y, s, c) in enumerate(((-9.3, 9.3, 1.15, 3), (9.6, 4.3, 1.0, None), (3.9, 9.2, .8, 4), (-5.9, -.6, .55, None), (5.9, -1.0, .5, 3), (-12, 1, .9, None)))]; pr = va.parts(); va.inst(pr['sign2'], T(x0 - 2.15, 5.5, 0)); sway(va.inst(pr['laundry'], T(x0 + 4.7, .9, 0) @ R('Z', -.35) @ Sc(.8, .8, .9)), 'Y', .012, 1.); va.inst(pr['barrel'], T(x0 + 3.9, 3.7, 0)); va.inst(pr['crate'], T(x0 - 5.6, 2.2, 0) @ R('Z', .6)); p, l = lamp(2.8); [(va.inst(p, M), sway(va.inst(l, M @ T(.58, 0, 2.74)), 'X', .12, M.translation.y)) for M in (T(x0 - 2.2, .9, 0), T(x0 + 2.4, 5.1, 0) @ R('Z', pi))]; under_sea(x0)
def market(x0):
    """M6: stalls, barrels and bunting for the market under the giant's face"""
    for i, (x, y, r, c) in enumerate(((-3.3, 2.0, .62, '#f0523c'), (3.35, 2.1, -.62, '#2b9fd8'), (-4.9, -.1, 1.0, '#35b04a'), (5.0, .1, -1.0, '#ff8a2e'))): va.inst(stall(70 + i, c), T(x0 + x, y, 0) @ R('Z', r))
    pr = va.parts(); [va.inst(pr[n], T(x0 + x, y, 0) @ R('Z', r)) for n, x, y, r in (('barrel', -2.1, 3.2, 0), ('crate', -4.4, 1.2, .5), ('barrel2', 2.2, 3.2, 0), ('crate', 4.5, 1.3, -.4), ('crate', 2.9, 3.5, .2))]; flags((x0 - 4.5, 3.0, 3.35), (x0 + 4.5, 3.0, 3.35), .55, 26)
def palm(x0):
    """M7: the open hand close up - finer rock than the far giant, fingers curl up round the meadow"""
    fine = pbr('palm', 'rock', '#f0cf98', .22, .60, .9, (.8, 1.), 0, True, ('#3fa01f', '#86d82a', 1.3)); old = MATS['giant']; MATS['giant'] = fine; gi.palm(x0); MATS['giant'] = old; gi.blob(GRS(), T(x0 + .2, 4.2, -.62) @ Sc(7.4, 6.6, .72), .35, .05, p=2.6); nail = gi.rock('nail') if 'nail' in MATS else pbr('nail', 'plaster', '#f7ddb4', .2, .3, .4, (.5, .8), 0); k = Kit(71); flowers(k, x0 - 4.3, 2.2, 1.6, 1.2, 12); flowers(k, x0 + 3.9, 3.6, 1.4, 1.4, 12); k.obj()
    for x, y, h, r in ((-6.9, 4.6, 2.5, .30), (-6.0, 9.2, 3.3, .22), (6.9, 4.9, 2.5, -.30), (6.0, 9.6, 3.3, -.22)): M = T(x0 + x, y, -.6) @ R('Y', r); gi.blob(fine, M @ T(0, 0, h * .45) @ Sc(1.35, 1.4, h * .75), .5, .08, seg=4, p=2.8); M2 = M @ T(0, 0, h * 1.05) @ R('Y', r * .9); gi.blob(fine, M2 @ T(0, 0, h * .32) @ Sc(1.22, 1.28, h * .55), .5, .07, seg=4, p=2.8); gi.blob(nail, M2 @ T(0, -1.08, h * .52) @ Sc(.72, .30, .85), .5, .01, seg=4, p=3.)
DK = Vector((0, -4., 34.5))      # M2: where the deck stands in the valley (feet level, people round y = 0)
def deck():
    """M2: long lookout over the valley. local origin DK"""
    e = empty(None, T(*DK)); k = Kit(66); bd, b2, ps = wood_('#eab268'), wood_('#a8662f'), wood_('#9a5f2c'); far = lambda x: 2.9 - .018 * x * x
    for i in range(-32, 33): x = i * .40; k.box(.385, 9.4 + far(x), .12, bd, T(x, (far(x) - 9.4) / 2, -.06 + .006 * (k.g.random() - .5)), .014)
    A = [(x, far(x) - .1) for x in np.linspace(-12.4, 12.4, 18)]
    for (x, y), (X, Y) in zip(A, A[1:]): k.box(.15, .15, 1.02, ps, T(x, y, 0), .03, 'b'); k.ball(.11, ps, T(x, y, 1.08), 10); [k.beam((x, y, z), (X, Y, z), .07, .09, ps) for z in (.42, .84)]; k.beam((x, y + .12, -.16), (X, Y + .12, -.16), .2, .3, b2)
    for i, x in enumerate((-4.4, 4.2)): k.box(1.9, .36, .30, b2, T(x, far(x) - .42, 0), .03, 'b'); flowers(k, x, far(x) - .42, 1.6, .2, 14, .30, .9)
    k.obj(e); pr = va.parts(); [va.inst(pr[n], T(x, y, 0) @ R('Z', r) @ Sc(.85, .85, .85), e) for n, x, y, r in (('barrel', -6.1, 2.0, 0), ('crate', -6.9, 1.7, .5), ('barrel2', 6.3, 1.9, 0), ('crate', 7.0, 1.5, .2))]; p, l = lamp(2.5); [(va.inst(p, M, e), sway(va.inst(l, M @ T(.58, 0, 2.44), e), 'X', .12, M.translation.x)) for M in (T(-3.1, 2.3, 0), T(3.1, 2.3, 0) @ R('Z', pi))]; return e
BR = [Vector((1.5, -14., 34.6)), Vector((-7.5, 46, 32.4))]      # M8 ends
def bpt(u): a, b = BR; return a.lerp(b, u) - Vector((0, 0, 2.6 * 4 * u * (1 - u)))      # middle of the walkway
def bridge():
    """M8: planks on two thick chains, rope railings, lanterns; runs from us to the next town, the giant behind it"""
    a, b = BR; d = (b - a); d.z = 0; L_ = d.length; d.normalize(); n = Vector((d.y, -d.x, 0)); rz = math.atan2(d.y, d.x) - pi / 2; w = 1.45; k = Kit(77); wd, ps, rp = wood_('#dc9a50'), wood_('#8a4f22'), mat('#e6cf9c', .95); N = int(L_ / .42); hg = lantern()
    for sd in (-1, 1):
        va.chain([bpt(i / 30) + n * sd * 1.15 - Vector((0, 0, .62)) for i in range(31)], .36)
        for z, sg in ((.52, .07), (1.02, .11)): k.tube([tuple(bpt(u) + n * sd * w + Vector((0, 0, z - sg * abs(sin(u * L_ / 2.1 * pi))))) for u in np.linspace(0, 1, int(L_ / .30))], .035, rp, None, 7)
    for i in range(N): p = bpt((i + .5) / N); q = bpt((i + 1) / N) - bpt(i / N); k.box(3.05 + .16 * k.g.random(), .39, .10, wd, T(*p) @ R('Z', rz + .03 * (k.g.random() - .5)) @ R('X', math.atan2(q.z, math.hypot(q.x, q.y))) @ T(0, 0, -.05), .018)
    for i in range(int(L_ / 2.1) + 1):
        for sd in (-1, 1):
            p = bpt(i * 2.1 / L_) + n * sd * w; hi = i % 2 == (sd > 0); k.box(.13, .13, 2.35 if hi else 1.15, ps, T(*p), .025, 'b'); [k.lathe([(.085, z), (.105, z + .05), (.085, z + .1)], rp, T(*p), 10) for z in (.46, .96)]
            if hi: k.beam(p + Vector((0, 0, 2.25)), p + Vector((0, 0, 2.25)) - n * sd * .5, .07, .07, ps); sway(va.inst(hg, T(*(p - n * sd * .46 + Vector((0, 0, 2.2)))) @ R('Z', rz)), 'Y', .14, i * 1.3 + sd); 1 <= i <= 12 and gl(p - n * sd * .5 + Vector((0, 0, 1.75)))
    k.obj(); e, _ = va.town(T(b.x - 6.0, b.y + 8.2, b.z - .1), 10, (va.TQ, va.RD, va.PK, va.YE, va.VI), None, (9, 3, 0), 12, 0, .8, bare=True)
def gl(p): l = bpy.data.lights.new('lant', 'POINT'); l.energy = 26; l.color = hexk('#ffb45a')[:3]; l.shadow_soft_size = .12; put(bpy.data.objects.new('lant', l), None, T(*p))
