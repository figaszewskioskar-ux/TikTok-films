"""Episode 3, plan v3: birthday garden with the clock tower (M10), playground (M11), Milo's yard (M12) + bus on socks, school bell in a scarf, soft little things"""
from .places import *
from . import places as pl
def turf(x0, w=15.5, d=14): gi.blob(GRS(), T(x0, 5, -3.0) @ Sc(w, d, 3.02), .12, .01, p=6.)
def trail(k, x0, P, w=5):
    """winding cobbled path through points"""
    cb = COB(); n = int(sum((Vector(b) - Vector(a)).length for a, b in zip(P, P[1:])) / .36)
    for i in range(n):
        u = i / max(1, n - 1) * (len(P) - 1); j = min(int(u), len(P) - 2); a, b = Vector(P[j]), Vector(P[j + 1]); p = a.lerp(b, u - j); z = math.atan2((b - a).y, (b - a).x) - pi / 2
        for q in range(w): k.box(.50 + .10 * k.g.random(), .33 + .07 * k.g.random(), .12, cb, T(x0 + p.x, p.y, .035 + .02 * k.g.random()) @ R('Z', z) @ T((q - (w - 1) / 2) * .56 + .26 * (i % 2), 0, 0) @ R('Z', .2 * (k.g.random() - .5)), .04)
def clock(x, y, h=7.2):
    """the town's clock tower: stone foot, cream shaft with timber, four faces, red pointed roof"""
    k = Kit(61); wl, dk, wh = wall_('#ffe9c4'), wood_(DARK), wall_('#fff6e6'); stones(k, 2.7, 2.7, 1.0, stone_()); k.box(2.4, 2.4, h - 1, wl, T(0, 0, 1), .02, 'b'); [k.box(.24, .24, h - 1, dk, T(a * 1.14, b * 1.14, 1), .03, 'b') for a in (-1, 1) for b in (-1, 1)]; [k.box(2.75, 2.75, .2, wh, T(0, 0, z), .04) for z in (3.0, h)]; k.box(2.6, 2.6, 2.3, wall_('#ffb38a'), T(0, 0, h + .1), .04, 'b'); [k.box(.26, .26, 2.3, dk, T(a * 1.2, b * 1.2, h + .1), .03, 'b') for a in (-1, 1) for b in (-1, 1)]; k.box(3.1, 3.1, .18, wh, T(0, 0, h + 2.45), .04); k.box(3.3, 3.3, 3.0, tile_(va.RD), T(0, 0, h + 2.5), .05, 'b', tap=.04); k.ball(.16, mat('#ffc93a', .3, metal=.5), T(0, 0, h + 5.55), 12)
    window(k, T(0, -1.22, 4.6), .7, 1.1, '#2f8f5a', True); door(k, T(0, -1.22, .9), 1., 1.8, '#3b7fe0'); M = T(0, -1.32, h + 1.3) @ R('X', pi / 2); k.lathe([(0, 0), (1.02, 0), (1.02, .09), (.90, .12), (0, .12)], mat('#e0a92e', .35, metal=.4), M, 36, False); k.lathe([(0, .125), (.88, .125)], mat('#fffaf0', .6), M, 36, False); ink = mat('#3a2a3a', .6)
    [k.box(.08, .03, .15, ink, T(.72 * sin(a), -1.47, h + 1.3 + .72 * cos(a)) @ R('Y', a), .01) for a in np.arange(12) * pi / 6]; k.beam((0, -1.48, h + 1.25), (0, -1.48, h + 1.85), .09, .03, ink); k.beam((-.05, -1.48, h + 1.3), (.40, -1.48, h + 1.48), .09, .03, ink); return va.inst(k.mesh('clock'), T(x, y, 0))
def balloon(c, k=1.):
    q = Kit(3); q.ball(.30 * k, mat(c, .2), T(0, 0, .30 * k) @ Sc(1, 1, 1.2), 20); q.lathe([(.05 * k, -.10 * k), (.02 * k, -.04 * k), (.03 * k, 0)], mat(c, .3), None, 8); q.ball(.05 * k, mat('#ffffff', .3), T(-.12 * k, -.22 * k, .46 * k) @ Sc(.8, .5, 1.4), 8); return q.mesh('balloon')
BC = ('#ff5d5d', '#ffd93b', '#3fc1e8', '#5fd068', '#ff8ac0', '#a66bf0', '#ff9d3c')
def garden(x0):
    """M10: long table with the cake, banner, balloons tied to the fence, clock tower behind"""
    from episodes.ep03_sky import under_sea
    turf(x0); k = Kit(60); trail(k, x0, [(-.2, -7), (0, -2.6), (.3, 2.2), (2.2, 6.0), (2.9, 8.6)], 5); clock(x0 + 3.3, 11.2)
    for i, (x, y, r, kd, rf, wl, tr) in enumerate(((-5.2, 9.4, .35, 'two', va.TQ, '#fff6e6', '#d8402f'), (-9.6, 5.6, .95, 'cot', va.OR, '#fff6e6', '#2f8f4a'), (9.3, 6.6, -.85, 'two', va.VI, '#ffe9c4', '#e8a02e'), (-1.0, 14.2, .1, 'cot', va.PK, '#f4f1ff', '#8a46c9'), (9.0, 13.2, -.4, 'cot', va.BL, '#fff6e6', '#d8402f'))): va.inst(kit.house(160 + i, rf, wl, kd, tr), T(x0 + x, y, 0) @ R('Z', r))
    fence(k, (x0 - 5.2, 4.4, 0), (x0 - .9, 4.9, 0)); fence(k, (x0 + 1.7, 4.9, 0), (x0 + 5.6, 4.3, 0)); [flowers(k, x0 + x, y, w, d, n) for x, y, w, d, n in ((-3.1, 5.3, 4.0, .5, 30), (3.9, 5.1, 3.2, .5, 24), (-3.6, -1.0, .9, 2.6, 18), (3.7, -.6, .9, 2.6, 18))]
    w = wood_('#dc9a50'); [k.box(.16, .16, 3.55, wood_('#8a4f22'), T(x0 + x, 2.9, 0), .03, 'b') for x in (-2.5, 2.5)]      # banner poles
    tb = T(x0, .55, 0); k.box(2.9, 1.05, .08, w, tb @ T(0, 0, .70), .03); k.box(2.96, 1.12, .03, mat('#fff6ee', .95), tb @ T(0, 0, .755), .01); [k.box(.21, .03, .18, mat('#fff6ee' if i % 2 else '#ff8ac0', .95), tb @ T(-1.37 + i * .2105, -.57, .67), .02) for i in range(14)]; [k.box(.12, .12, .68, w, tb @ T(a * 1.25, b * .36, 0), .02, 'b') for a in (-1, 1) for b in (-1, 1)]
    for i, x in enumerate((-1.15, -.82, .86, 1.18)): c = ('#ff5d5d', '#3fc1e8', '#5fd068', '#ffc22e')[i]; z = .22 + .05 * (i % 2); k.box(.27, .27, z, mat(c, .7), tb @ T(x, .22 * (-1) ** i, .77), .02, 'b'); [k.box(a, b, z + .006, mat('#ffffff', .8), tb @ T(x, .22 * (-1) ** i, .77), .004, 'b') for a, b in ((.06, .276), (.276, .06))]
    for i in range(12): a = i * 2 * pi / 12; [k.lathe([(0, 0), (.06, 0), (.075, .08), (0, .08)], mat('#b9733f', .7), tb @ T(x + .11 * cos(a), .30 * sin(a), .77), 10, False) or k.ball(.07, mat(BC[i % 7], .6), tb @ T(x + .11 * cos(a), .30 * sin(a), .88) @ Sc(1, 1, .8), 8) for x in ((-.5, .5)[i % 2],)]
    k.obj(); pr = va.parts(); va.inst(pr['barrel'], T(x0 - 4.5, 2.4, 0)); va.inst(pr['crate'], T(x0 + 4.7, 2.2, 0) @ R('Z', .4)); [gi.tree(x0 + x, y, 0, s, i, None, c) for i, (x, y, s, c) in enumerate(((-7.4, 8.6, 1.0, 3), (6.6, 9.4, .9, None), (-6.6, 1.0, .6, None), (6.9, 1.2, .6, 3)))]
    b = Kit(62); b.box(4.7, .03, .78, mat('#fffaf0', .95), T(0, 0, 0), .02); [b.box(4.7, .034, .07, mat(c, .9), T(0, 0, z), .01) for z, c in ((.36, '#ff5f8f'), (-.36, '#3fb0e8'))]; bn = b.obj(None, T(x0, 2.86, 3.02)); words('HAPPY BIRTHDAY', .60, '#d8332a', bn, T(0, -.025, .0)); sway(bn, 'X', .035, .4)
    st = mat('#ffffff', .8)
    for i, (x, y, z, s) in enumerate(((-4.6, 4.3, 1.75, 1.), (-4.05, 4.4, 2.25, 1.1), (-3.45, 4.45, 1.85, .95), (-2.9, 4.5, 2.35, 1.05), (2.9, 4.6, 2.2, 1.05), (3.5, 4.5, 1.75, .95), (4.1, 4.4, 2.3, 1.1), (4.7, 4.3, 1.85, 1.))):      # every balloon on its own string, tied to the fence
        e = empty(None, T(x0 + x, y, .62)); q = Kit(i); q.tube([(0, 0, 0), (.03 * (-1) ** i, 0, z * .4), (0, 0, z - .1)], .010, st, None, 5); q.obj(e); va.inst(balloon(BC[i % 7], s), T(0, 0, z), e); sway(e, 'Y', .085, i * 1.1); sway(e.children[1], 'X', .10, i)
    flags((x0 - 6.5, 6.2, 4.6), (x0 + 6.5, 6.2, 4.5), .9, 30); flags((x0 - 5.6, 2.2, 4.0), (x0 - 2.5, 2.9, 3.5), .35, 9); flags((x0 + 2.5, 2.9, 3.5), (x0 + 5.6, 2.2, 4.0), .35, 9); P, L_ = lamp(2.9)
    for x, y, r in ((-4.9, -.6, 0), (5.0, -.4, pi)): M = T(x0 + x, y, 0) @ R('Z', r); va.inst(P, M); sway(va.inst(L_, M @ T(.58, 0, 2.84)), 'X', .12, x)
    for sd in (-1, 1): va.chain(va.curve((x0 + sd * 13.5, 7, -.6), (x0 + sd * 31, 40, 20), 2.), 1.2)
    under_sea(x0)
SL = [Vector((-1.2, 3.25, 2.10)), Vector((-1.2, 2.55, 2.10)), Vector((-1.2, -.25, .42)), Vector((-1.2, -1.15, .34))]      # the chute: platform, top edge, bottom, lip
def chute(u):
    """point and pitch on the slide for u 0..1 (from the edge to the lip)"""
    a, b, c = SL[1:]; L1, L2 = (b - a).length, (c - b).length; d = u * (L1 + L2); return (a.lerp(b, d / L1), .54) if d < L1 else (b.lerp(c, min(1.3, (d - L1) / L2)), .08)
def play(x0):
    """M11: big slide, swings, seesaw, sand pit, hopscotch; the giant looks over the trees"""
    from episodes.ep03_sky import under_sea
    turf(x0); k = Kit(63); X = lambda x, y=0., z=0.: T(x0 + x, y, z); rd, yl, bl, gn = (mat(c, .4) for c in ('#ef4136', '#ffc22e', '#2f8ff0', '#3fbf5f')); sand = pbr('sand', 'plaster', '#f2d59a', .5, .5, .9, (.9, 1.), .1); w = wood_('#dc9a50'); ps = wood_('#8a4f22')
    k.lathe([(0, .03), (3.1, .03), (3.25, 0)], sand, X(-1.2, .4) @ Sc(.95, 1., 1), 40); [k.box(.52, .22, .16, w, X(-1.2, .4) @ Sc(.95, 1, 1) @ R('Z', i * 2 * pi / 36) @ T(0, -3.2, .05), .05) for i in range(36)]
    [k.box(.16, .16, 3.9 if y > 3 else 3.9, rd, X(-1.2 + a * .78, y), .03, 'b') for a in (-1, 1) for y in (2.55, 4.0)]; k.box(1.7, 1.6, .12, yl, X(-1.2, 3.28, 2.0), .03); [k.box(.07, 1.45, .09, bl, X(-1.2 + a * .78, 3.28, z), .02) for a in (-1, 1) for z in (2.55, 2.95)]; [k.box(1.5, .07, .09, bl, X(-1.2, 4.0, z), .02) for z in (2.55, 2.95)]
    for sd in (-1, 1): k.box(1.15, 2.3, .09, tile_(va.TQ), X(-1.2 + sd * .48, 3.28, 4.15) @ R('Y', sd * .55), .03)
    a, b, c = SL[1:]; O = Vector((x0, 0, 0)); [(k.beam(O + p, O + q, .98, .07, gn), [k.beam(O + p + Vector((s * .50, 0, .12)), O + q + Vector((s * .50, 0, .12)), .07, .28, yl) for s in (-1, 1)]) for p, q in ((a, b), (b, c))]; [k.box(.12, .12, .36, ps, X(-1.2 + s * .4, -.9), .02, 'b') for s in (-1, 1)]
    [k.box(.9, .09, .08, yl, X(-1.2, 4.15 + .11 * (5 - i), .35 + .33 * i), .02) for i in range(6)]; [k.beam((x0 - 1.2 + s * .45, 4.75, 0), (x0 - 1.2 + s * .45, 4.05, 2.6), .09, .09, bl) for s in (-1, 1)]
    for x in (1.1, 4.3): [k.beam((x0 + x, 2.6 + s * .9, 0), (x0 + x, 2.6, 3.0), .14, .14, bl) for s in (-1, 1)]
    k.beam((x0 + .9, 2.6, 3.0), (x0 + 4.5, 2.6, 3.0), .16, .16, rd); k.beam((x0 + 2.6, -.9, .42), (x0 + 5.0, -1.9, .78), .34, .08, yl); k.box(.3, .3, .55, rd, X(3.8, -1.4), .05, 'b', tap=.5)
    for i in range(7): k.box(.55, .55, .05, mat(BC[i % 7], .8), X(1.05 + (.3 if i in (2, 5) else 0), -2.6 - .6 * i + (.0), .012), .03)
    [flowers(k, x0 + x, y, a_, d, n) for x, y, a_, d, n in ((-5.5, 1.5, 1.2, 4, 26), (5.9, 3.6, 1.2, 3, 22), (.4, 5.6, 3.4, .6, 18))]; fence(k, (x0 - 6.5, 6.4, 0), (x0 - .9, 7.1, 0), '#ffd7e6'); fence(k, (x0 + .9, 7.1, 0), (x0 + 6.8, 6.3, 0), '#ffd7e6'); k.obj()
    for i, x in enumerate((1.95, 3.45)):
        e = empty(None, X(x, 2.6, 2.95)); q = Kit(i + 5); [q.tube([(s * .28, 0, 0), (s * .28, 0, -2.25)], .022, mat('#8d97ad', .4, metal=.5), None, 6) for s in (-1, 1)]; q.box(.72, .30, .07, yl if i else gn, T(0, 0, -2.28), .03); q.obj(e); pl.SWG.append((e, e.matrix_basis.copy()))
    for i, (x, y, r, kd, rf, wl, tr) in enumerate(((-7.9, 9.2, .5, 'two', va.RD, '#fff6e6', '#2f8f4a'), (8.0, 9.6, -.55, 'cot', va.YE, '#ffe0d0', '#3b7fe0'), (-11.2, 4.6, 1.0, 'cot', va.BL, '#fff6e6', '#d8402f'), (11.2, 4.8, -1., 'two', va.GR, '#fff6e6', '#8a46c9'))): va.inst(kit.house(180 + i, rf, wl, kd, tr), X(x, y) @ R('Z', r))
    [gi.tree(x0 + x, y, 0, s, i + 7, None, c) for i, (x, y, s, c) in enumerate(((-4.6, 8.6, .8, 3), (4.7, 8.8, .8, None), (-8.2, 1.4, .8, None), (8.3, 1.6, .8, 4)))]; flags((x0 - 6.6, 5.6, 4.4), (x0 - 1.9, 3.9, 4.5), .5, 14); flags((x0 - .5, 3.9, 4.5), (x0 + 6.6, 5.6, 4.4), .7, 18); under_sea(x0)
def yard(x0):
    """M12: front yard of a family house: step, path, little gate, apple tree, washing line"""
    from episodes.ep03_sky import under_sea
    turf(x0); k = Kit(64); trail(k, x0, [(1.9, -7), (1.9, -2), (1.3, 1.5), (.9, 3.6)], 3); va.inst(kit.house(191, va.RD, '#fff6e6', 'two', '#3b7fe0'), T(x0 - .2, 6.9, 0) @ Sc(1.1, 1.1, 1.1)); va.inst(kit.house(193, va.TQ, '#ffe9c4', 'cot', '#d8402f'), T(x0 + 8.0, 7.6, 0) @ R('Z', -.5)); va.inst(kit.house(194, va.YE, '#fff6e6', 'cot', '#2f8f4a'), T(x0 - 8.2, 7.2, 0) @ R('Z', .5)); va.inst(kit.house(195, va.VI, '#fff6e6', 'two', '#e8a02e'), T(x0 + 4.5, 15, 0) @ R('Z', -.1))
    fence(k, (x0 - 5.5, 1.0, 0), (x0 - 4.9, 5.2, 0)); fence(k, (x0 + 3.3, 4.6, 0), (x0 + 3.3, 1.9, 0)); fence(k, (x0 + 3.3, .7, 0), (x0 + 3.3, -3.0, 0)); [k.box(.16, .16, 1.15, wood_('#8a4f22'), T(x0 + 3.3, y, 0), .03, 'b') for y in (.65, 1.95)]; [k.ball(.13, mat('#ffc93a', .5), T(x0 + 3.3, y, 1.22), 10) for y in (.65, 1.95)]; [flowers(k, x0 + x, y, w, d, n) for x, y, w, d, n in ((-3.0, 4.6, 3.4, .6, 26), (2.8, 3.6, .7, 1.6, 12), (4.0, -1.2, .7, 3.4, 20), (-4.4, 2.6, .6, 2.4, 14))]
    k.box(1.5, .5, .09, wood_('#dc9a50'), T(x0 - 1.15, 1.35, .44), .03); [k.box(.10, .40, .42, wood_(DARK), T(x0 - 1.15 + a * .6, 1.35, 0), .02, 'b') for a in (-1, 1)]; k.lathe([(0, 0), (.34, 0), (.42, .36), (.38, .36), (.32, .05), (0, .05)], wood_('#c98a4b'), T(x0 - 2.45, 1.0, 0), 20); [k.box(.16, .30, .09, mat(c, .95), T(x0 - 2.45 + .11 * cos(a), 1.0 + .11 * sin(a), .33 + .03 * i) @ R('Z', a), .04) for i, (a, c) in enumerate(((0, '#ff5f8f'), (1.5, '#3fb0e8'), (2.9, '#ffe27a'), (4.2, '#8ccb45')))]; k.obj()
    [gi.tree(x0 + x, y, 0, s, i + 2, None, c) for i, (x, y, s, c) in enumerate(((-6.6, 4.4, .85, None), (6.2, 3.2, .8, 3), (-4.6, 11.5, .9, 4)))]; pr = va.parts(); sway(va.inst(pr['laundry'], T(x0 - 3.1, 3.4, 0) @ R('Z', .25) @ Sc(.8, .8, .9)), 'Y', .012, .6); va.inst(pr['barrel'], T(x0 + 2.5, 5.2, 0)); under_sea(x0)
# ---------- props ----------
def sock(par, a, b, k=1.):
    """one huge fluffy sock, toe along +X"""
    A, B_ = pbr('fa' + a, 'plaster', a, 1.2, .5, 1.6, (.95, 1.), .1), pbr('fa' + b, 'plaster', b, 1.2, .5, 1.6, (.95, 1.), .1); q = Kit(7); [q.ball(.36, A if i % 2 else B_, T(0, 0, .40 + .135 * i) @ Sc(1., .86, .36), 18) for i in range(4)]; q.ball(.40, A, T(.16, 0, .22) @ Sc(1.25, .88, .58), 20); q.ball(.27, B_, T(.52, 0, .20) @ Sc(.92, 1.06, .76), 16); q.ball(.26, B_, T(-.20, 0, .20) @ Sc(.9, 1.1, .76), 16)
    for i in range(26): t = i * 2.39996; q.ball(.05, B_ if i % 2 else A, T(.35 * cos(t), .30 * sin(t), .90 + .03 * sin(i)), 6)
    o = q.obj(par); o.scale = (k, k, k); return o
def bus(r):
    """yellow open-window bus (drives to +X) standing on four fluffy socks; floor at .62; r.step(t, amp) makes it tiptoe"""
    e = r.root; r.up = u = empty(e); k = Kit(8); y, d, c = mat('#ffb81f', .4), mat('#2c2838', .5), mat('#fff3d6', .6); L_, W_ = 5.0, 1.9
    k.box(L_, W_, .14, d, T(0, 0, .56), .04); [k.box(L_, .10, .98, y, T(0, s * W_ / 2, .55), .045, 'b') for s in (-1, 1)]; [k.box(.10, W_, .98, y, T(s * L_ / 2, 0, .55), .045, 'b') for s in (-1, 1)]; [k.box(L_ + .03, .13, .10, d, T(0, s * W_ / 2, .98), .02) for s in (-1, 1)]; k.box(.62, W_ * .94, .72, y, T(L_ / 2 + .28, 0, .50), .12, 'b')
    for x in (-2.45, -1.28, -.10, 1.08, 2.3): [k.box(.12, .10, 1.15, y, T(x, s * W_ / 2, 1.5), .02, 'b') for s in (-1, 1)]
    k.box(L_ + .18, W_ + .16, .20, y, T(-.03, 0, 2.72), .09); k.box(L_ * .7, W_ * .6, .10, c, T(-.1, 0, 2.86), .05); [k.ball(.15, mat('#fff3b0', .2, 2., name='lit'), T(L_ / 2 + .58, s * .62, .92) @ Sc(.5, 1, 1), 12) for s in (-1, 1)]; k.box(.12, W_, .16, d, T(L_ / 2 + .58, 0, .58), .04); k.box(1.5, .05, .34, d, T(-.1, -W_ / 2 - .07, 2.46), .03); k.obj(u); text('OOPS TOWN', .25, mat('#ffd93b', .5, .5), u, T(-.1, -W_ / 2 - .105, 2.46) @ R('X', pi / 2), .005)
    r.sk = [(x, s * .58, sock(empty(e), *(('#ff5f8f', '#fff6e0') if (x > 0) == (s > 0) else ('#3fb0e8', '#fff6e0')), 1.05)) for x in (-1.65, 1.60) for s in (-1, 1)]
    def step(t, amp=1., f=1.25):
        z = 0.
        for i, (x, y_, o) in enumerate(r.sk):
            q = (t * f + (0, .5, .5, 0)[i]) % 1; lift = .26 * sin(pi * min(1, q / .5)) * (q < .5) * amp; sq = 1 - .24 * amp * math.exp(-((q - .58) / .07) ** 2) + .05 * (q < .5) * amp; dx = (.20 * (-cos(pi * q / .5)) if q < .5 else .20 - .40 * (q - .5) / .5) * amp; o.parent.matrix_basis = T(x + dx, y_, lift) @ R('Y', .30 * amp * sin(pi * min(1, q / .5)) * (q < .5)) @ Sc(1 + (1 - sq) * .7, 1 + (1 - sq) * .7, sq)
        u.matrix_basis = T(0, 0, .05 * amp * abs(sin(2 * pi * t * f)) + .03) @ R('X', .022 * amp * sin(2 * pi * t * f)) @ R('Y', .010 * amp * sin(4 * pi * t * f))
    r.step = step; step(0, 0)
def bell(r):
    """school bell on its post, wrapped in a knitted scarf; r.ring(a) tilts it"""
    k = Kit(9); p = wood_('#8a4f22'); k.box(.17, .17, 2.55, p, T(0, 0, 0), .03, 'b'); k.beam((0, 0, 2.45), (.95, 0, 2.45), .13, .13, p); k.beam((0, 0, 1.95), (.45, 0, 2.42), .09, .09, p); [k.box(.6 - .2 * i, .6 - .2 * i, .09, stone_(), T(0, 0, .09 * i), .02, 'b') for i in range(2)]; k.obj(r.root); e = empty(r.root, T(.72, 0, 2.38)); g = mat('#e8b23a', .28, metal=.6); a, b = mat('#e8333f', .95, vary=.1, scale=40.), mat('#fff3dc', .95)
    lathe([(0, 0), (.10, -.01), (.16, -.06), (.20, -.20), (.235, -.42), (.33, -.56), (.33, -.60), (.28, -.60)], g, e, None, 28); ball(.075, g, e, T(0, 0, -.63), 14)
    for z, rr in ((-.25, .255), (-.35, .27)): tube([(rr * cos(t), rr * sin(t), z + .02 * sin(3 * t)) for t in np.linspace(0, 2 * pi, 25)], .065, a, e, None, 10)
    for i in range(5): box(.14, .055, .09, a if i % 2 == 0 else b, e, T(-.10, -.30, -.42 - .088 * i) @ R('Y', .08), .02)
    box(.16, .10, .15, a, e, T(-.07, -.30, -.31), .04); tube([(0, 0, -.66), (.0, -.02, -.95), (.02, -.05, -1.25)], .018, mat('#f4ecd8', .9), e, None, 6); ball(.05, mat('#e8333f', .8), e, T(.02, -.05, -1.27), 10); r.grip = lambda q: r.root.matrix_basis @ T(.72, 0, 2.38) @ R('Y', q) @ Vector((.02, -.05, -1.15)); r.ring = lambda q: setattr(e, 'matrix_basis', T(.72, 0, 2.38) @ R('Y', q))
def hicc(r):
    """a hiccup: tiny surprised cloud"""
    w = mat('#eaf6ff', .9, .25); [ball(s, w, r.root, T(x, y, z), 18) for x, y, z, s in ((0, 0, 0, .20), (-.17, .02, -.04, .14), (.18, .02, -.03, .15), (.05, .03, .12, .14), (-.08, .03, .10, .12))]; d = mat('#2a2030', .5); [ball(.026, d, r.root, T(s * .07, -.195, .03) @ Sc(1, .5, 1.3), 10) for s in (-1, 1)]; ball(.028, mat('#ff7f8f', .6), r.root, T(0, -.20, -.05) @ Sc(1, .5, 1.1), 10)
def loaf(r):
    c = mat('#d9924a', .7, vary=.12, scale=12.); box(.46, .24, .20, c, r.root, None, .09, seg=5); [box(.04, .20, .03, mat('#f2c98a', .8), r.root, T(x, 0, .10) @ R('Z', .5), .012) for x in (-.13, 0, .13)]
def drop(r): lathe([(0, -.05), (.035, -.035), (.045, -.01), (.03, .03), (.012, .06), (0, .08)], mat('#ff8a3a', .2), r.root, None, 16)
def spark(r):
    """the small warm light far behind the mountains"""
    mat('#ffa63a', .5, 1.9, name='sparkB')['hz'] = 1
    r.b = ball(1, mat('#ffa63a', .5, 1.9, name='sparkB'), r.root, None, 24); r.g = []
    for i, (k, a) in enumerate(((2.3, .9), (4.6, .42))):      # soft warm halo round it
        m = bpy.data.materials.new('halo%d' % i); m.use_nodes = True; m['hz'] = 1; t = m.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode' + x); o, x, e, c, w, p = N('OutputMaterial'), N('MixShader'), N('Emission'), N('BsdfTransparent'), N('LayerWeight'), N('MapRange')
        e.inputs[0].default_value = (1., .36, .05, 1); e.inputs[1].default_value = 1.6; w.inputs[0].default_value = .5; p.inputs['From Min'].default_value = 1.; p.inputs['From Max'].default_value = .1; p.inputs['To Max'].default_value = a; L = t.links.new; L(w.outputs['Facing'], p.inputs['Value']); L(p.outputs[0], x.inputs[0]); L(c.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); r.g.append(ball(k, m, r.root, None, 24))
