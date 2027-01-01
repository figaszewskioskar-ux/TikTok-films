"""Episode 3: the sleeping giant.  Every function sets up one shot and returns f(t) that poses it."""
import lib.bloc, bpy; from lib.stage import *; from lib import props, giant as gi, hero, rooms; from lib.moves import *; from lib.core import WEATHER
WHO = ['mayor', 'baker', 'mom', 'teach', 'kbeard', 'boy', 'mail', 'kid1']; SHOTS = {}; X0, X1 = 300, 600
def shot(f): SHOTS[f.__name__[1:]] = f; return f
DAY = dict(sun=(.80, .50, -.52), col='#ffe2b0', en=4.8, wk=.72, top='#2b8df0', hor='#fbe6c8'); NIGHT = dict(sun=(.55, .62, -.50), col='#9db8ff', en=2.5, wk=.55, top='#1a2466', hor='#5a5fae'); EVE = dict(sun=(.9, .45, -.30), col='#ffb066', en=4.4, wk=.60, top='#4a64c8', hor='#ffb98a')
GLAD = dict(lid=1., brow=.35, mo=.55, sm=.9); JOY = dict(arc=1., brow=.4, mo=.7, sm=.9); WOW = dict(lid=1.15, brow=.55, mo=.8, sm=0., mw=.8, pup=.75); SLY = dict(lid=.7, brow=.2, bang=.2, mo=0., sm=1.); SADF = dict(lid=.9, bang=-.45, brow=.2, mo=0., sm=-.8, mw=.8); HICF = dict(sqz=1, mo=.5, mw=.6, sm=0.); PANIC = dict(lid=1.15, sweat=1., brow=.5, bang=-.5, mo=.75, sm=-.6, pup=.6); WARM = dict(lid=.92, brow=.25, bang=-.12, mo=0., sm=.9); SHH = dict(lid=.9, brow=.3, mo=.22, mw=.35, sm=0.)
def reg(s, name, f):
    c = group(name); r = f(); CUR['col'] = None; s.town.c[name] = c; c.hide_render = True; return r
def extra(s):
    bpy.context.scene.camera.data.clip_end = 900; s.p['notes'] = props.Prop(lambda r: None); s.g, s.t = reg(s, 'vista', gi.build); s.g2 = reg(s, 'g2', lambda: gi.Giant((X0, 50, -20))); reg(s, 'street', lambda: gi.street(X0)); reg(s, 'palm', lambda: gi.palm(X1)); s.c['milo'] = hero.Hero('milo', 'a'); CUR['col'] = None; W = gi.wood; P = s.p
    def sign(r):
        w, q = W(), W('post', '#8a4f22', '#cc8640', 2, 1.6); [box(.16, .16, 2.5, q, r.root, T(sd * .95, 0, 0), .03, org='b') for sd in (-1, 1)]; [box(1.9, .10, .30, w, r.root, T(0, -.04, .95 + .31 * i), .02) for i in range(5)]; rf = mat('#d8402f', .8); [box(1.45, .5, .08, rf, r.root, T(sd * .60, 0, 2.72) @ R('Y', sd * .50), .03) for sd in (-1, 1)]; c = mat('#fff6e0', .9); k = mat('#3a2a44', .9); box(.78, .03, .72, c, r.root, T(0, -.11, 1.72), .14)
        [tube([(sd * .18 + .11 * math.cos(a), -.14, 1.80 + .07 * math.sin(a)) for a in np.linspace(pi, 2 * pi, 9)], .02, k, r.root) for sd in (-1, 1)]; tube([(.12 * math.sin(a), -.14, 1.60 - .06 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 9)], .018, k, r.root); text('SHHH!', .36, mat('#fff6e0', .8, .1, name='shh'), r.root, T(0, -.11, 1.14) @ R('X', pi / 2), .02); [text('Z', .15 + .06 * i, mat('#ffc93a', .6, .2, name='zz'), r.root, T(.50 + .12 * i, -.11, 1.92 + .15 * i) @ R('X', pi / 2) @ R('Z', -.2), .02) for i in range(3)]
    def soup(r): lathe([(.10, 0), (.20, .05), (.24, .16), (.22, .16), (.18, .07), (0, .06)], mat('#4fa8e8', .3), r.root, None, 24); r.liq = lathe([(0, .0), (.205, .0), (.19, -.05), (0, -.06)], mat('#ff8a3a', .3), r.root, None, 20); r.drop = [ball(.028 + .012 * (i % 3), mat('#ff8a3a', .3), r.root, None, 12) for i in range(7)] + [box(.06, .06, .06, mat('#6fc24a', .6), r.root, None, .015) for i in range(3)]
    def pillow(r, c='#ffffff'): box(.95, .30, .68, mat(c, .95), r.root, None, .14, seg=5)
    def finger(r): m = gi.rock('giant'); gi.blob(m, T(0, 3.3, 0) @ Sc(.66, 3.4, .66), .9, .07, par=r.root, p=2.7); gi.blob(gi.rock('giant2'), T(0, .40, .47) @ Sc(.38, .40, .13), .9, .03, par=r.root, p=2.6, seg=4); [gi.inst(gi.lump(i % 4, gi.leafm('1', '#2f7d2a', '#66b53a'), 3, .45, 2.2), T((i % 3 - 1) * .3, 2.2 + .55 * i, .55) @ Sc(.42, .42, .26), r.root) for i in range(6)]
    def nest(r): m = mat('#9a6a3a', .95, vary=.2, scale=20.); [tube([(1.0 * math.cos(a + .6 * u) * (1 + .12 * rnd(i)), 1.0 * math.sin(a + .6 * u) * (1 + .12 * rnd(i)), .10 + .34 * rnd(i + 9) + .12 * math.sin(u * 3)) for u in np.linspace(0, 2, 9)], .045, m, r.root) for i in range(36) for a in (i * 1.7,)]; lathe([(0, .10), (.8, .12), (1.0, .42), (1.05, .05), (0, 0)], mat('#7a5028', .95), r.root, None, 20); [ball(.20, mat('#bfe6f5', .5), r.root, T(.28 * math.cos(a), .28 * math.sin(a) - .1, .32) @ Sc(.85, .85, 1.1), 16) for a in (0, 2.1, 4.2)]
    def bird(r): b = mat('#3f9df0', .7); ball(.34, b, r.root, T(0, 0, .36) @ Sc(1, 1.1, .95), 24); ball(.25, mat('#fff1d6', .8), r.root, T(0, -.16, .30), 20); ball(.25, b, r.root, T(0, -.08, .74), 24); [ball(.062, mat('#fffdf5', .3), r.root, T(sd * .11, -.285, .79) @ Sc(1, .5, 1.1), 14) for sd in (-1, 1)]; [ball(.036, mat('#1d1a26', .2), r.root, T(sd * .11, -.315, .79) @ Sc(1, .5, 1.1), 12) for sd in (-1, 1)]; lathe([(.06, 0), (0, .15)], mat('#ffb52e', .5), r.root, T(0, -.30, .71) @ R('X', pi / 2), 10); r.wing = [ball(.22, mat('#2b7ccc', .7), r.root, T(sd * .32, .05, .40) @ Sc(.3, 1, .7), 16) for sd in (-1, 1)]; box(.20, .34, .05, mat('#2b7ccc', .7), r.root, T(0, .44, .40) @ R('X', .4), .02); [box(.03, .03, .12, mat('#ffb52e', .5), r.root, T(sd * .1, -.02, -.01), .01) for sd in (-1, 1)]; [ball(.05, b, r.root, T(.03 * i, -.05 + .05 * i, 1.0 + .04 * i) @ Sc(.6, .6, 1.4), 8) for i in range(3)]
    def house(k, sc): return lambda r: [setattr(o, 'parent', r.root) for o in [gi.cottage(0, 0, 0, 0, sc, k)]]
    def school(r): e = gi.cottage(0, 0, 0, 0, 1.75, 22, r.root); box(1.5, .10, .42, W(), r.root, T(0, -2.28, 3.5), .03); text('SCHOOL', .30, mat('#fff6e0', .8, .1, name='shh'), r.root, T(0, -2.35, 3.5) @ R('X', pi / 2), .015)
    def socks(r): r.leg = []; [r.leg.append(e) or [box(.36, .44, .09, mat('#ff5f8f' if i % 2 == j else '#fff6e0', .95), e, T(0, -.02, .10 + .088 * i), .035) for i in range(5)] + [box(.37, .62, .19, mat('#ff5f8f' if j == 0 else '#3fb0e8', .95), e, T(0, -.10, .09), .07)] for j, e in enumerate((empty(r.root), empty(r.root)))]
    def far(r):      # somebody else, far away behind the mountains
        m = gi.rock('giantB', ('#6f6a8a', '#8a84a6', '#a59fbd', '#bdb8d0'), ('#4a7fa0', '#7fc0c8'), sc=.16, lo=.3, hi=.7); gi.blob(m, T(0, 0, 12) @ Sc(13, 11, 13), .3, .2, par=r.root); gi.blob(m, T(0, 4, -14) @ Sc(20, 11, 18), .3, .2, par=r.root); r.arm = empty(r.root, T(20, 0, -6)); gi.blob(m, T(0, 0, 14) @ Sc(4.6, 4.6, 16), .3, .2, par=r.arm); gi.blob(m, T(0, -.5, 33) @ Sc(6.6, 3.4, 6.4), .3, .15, par=r.arm); [gi.blob(m, T((i - 1.5) * 3.4, -.5, 42 - .5 * abs(i - 1.5) ** 2) @ R('Y', (i - 1.5) * .1) @ Sc(1.6, 1.7, 4.6), .6, .1, par=r.arm, seg=4) for i in range(4)]; gi.blob(m, T(-7.6, -.5, 33) @ R('Y', -.75) @ Sc(1.7, 1.7, 4.), .6, .1, par=r.arm, seg=4); k = mat('#2a2440', 1.)
        for sd in (-1, 1): tube([(sd * 5 + 2.6 * math.cos(a), -11.3, 13 + 2.0 * math.sin(a)) for a in np.linspace(.1, pi - .1, 11)], .42, k, r.root); ball(1, mat('#ff9ab0', 1.), r.root, T(sd * 8.3, -10.2, 9.6) @ Sc(1.9, .8, 1.1)); [gi.inst(gi.lump(i % 4, gi.leafm('4', '#e07a9a', '#ffb7cc'), 3, .45, 2.2), T(sd * (2 + 3.1 * i), -1, 25.5 - .5 * i) @ Sc(3.2, 3.2, 2.8), r.root) for i in range(4)]
        tube([(4.6 * math.sin(a), -11.3, 8.6 - 2.2 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 15)], .42, k, r.root); gi.inst(gi.lump(1, gi.leafm('5', '#d9861f', '#ffc24a'), 3, .45, 2.2), T(9.5, -8, 22) @ Sc(2.6, 2., 2.6), r.root)
    P.update(rail=props.Prop(lambda r: (box(4.6, .15, .17, W(), r.root, T(0, 0, .92), .04), [box(.17, .17, 1.05, W('post', '#8a4f22', '#cc8640', 2, 1.6), r.root, T(x, 0, 0), .03, org='b') for x in (-2.0, -.95, .95, 2.0)])), sign=props.Prop(sign), soup=props.Prop(soup), pil=props.Prop(pillow), pil2=props.Prop(lambda r: pillow(r, '#ffc7d8')), finger=props.Prop(finger), nest=props.Prop(nest), bird=props.Prop(bird), h1=props.Prop(house(11, 1.3)), h2=props.Prop(house(30, 1.3)), school=props.Prop(school), socks=props.Prop(socks), far=props.Prop(far), table=props.Prop(lambda r: (box(1.5, .8, .08, W(), r.root, T(0, 0, .70), .03), [box(.1, .1, .70, W(), r.root, T(x, y, 0), .02, org='b') for x in (-.62, .62) for y in (-.3, .3)])), stars=props.Prop(lambda r: [ball(.55 + .5 * rnd(i), mat('#fff6d8', .5, 2.5, name='star'), r.root, T(lerp(-170, 170, rnd(i * 3)), 330, lerp(45, 230, rnd(i * 3 + 1))), 6) for i in range(90)]), feather=props.Prop(lambda r: setattr(r, 'o', [box(.05, .02, .12, mat('#ffffff', .9), r.root, None, .01) for i in range(26)])))
    for o in P.values(): o.show(False)
    gi.haze(800., '#cfe6f5', .40); s.lk = DAY; base = s.finish; rs = s.reset; us = s.use
    def reset(): rs(); s.g.reset(); s.g2.reset(); s.t.matrix_basis = Matrix(); s.lk = DAY; s.town.c['g2'].hide_render = True
    def use(place, *n, **k): us(place, *n, **k); s.town.c['g2'].hide_render = place not in ('street', 'palm')
    def fin(t, **k):
        base(t); L = s.lk; s.sky.last = None; s.sky.e[1].color = hexk(L['top']); s.sky.e[0].color = hexk(L['hor']); s.sky.k.default_value = L['wk']; s.sky.l.data.energy = L['en']; s.sky.l.data.color = hexk(L['col'])[:3]; s.sky.l.data.angle = .04; s.sky.l.rotation_euler = Vector(L['sun']).to_track_quat('-Z', 'Y').to_euler(); z = L is NIGHT
        for m in HZ: m.inputs[0].default_value = hexk('#4a55a0' if z else '#ffcfa6' if L is EVE else '#cfe6f5')
    HZ = [n for m in bpy.data.materials if m.get('hz') for n in m.node_tree.nodes if n.type == 'EMISSION']; s.reset, s.use, s.finish = reset, use, fin
def breathe(s, t, a=1.2, f=.42, t0=0.): b = a * sin((t - t0) * f * 2 * pi); s.g.place(s.g.base, b); s.t.matrix_basis = T(0, 0, b); return b
def back_(s, t, x=-.55, yaw=pi + .22, **k): s.c['milo'].p.update(pos=(x, .15, 0), yaw=yaw, hr=(-.44, -.16, -.02), hl=(.44, -.10, -.03), **k)
def near(s, t, br=0., **k): s.g2.place((X0, 50, -20), br, **k)
@shot
def s01(s, L, w):
    s.use('vista', 'milo')
    def f(t): breathe(s, t, .5); back_(s, t); s.shot((-.1, -6.9, 1.25), (-.1, 3.1, 2.45), 21, (-.1, -5.9, 1.35), (-.1, 4.1, 2.55), t, L)
    return f
@shot
def s02(s, L, w):
    s.use('street', 'milo', 'sign'); m = s.c['milo']; s.p['sign'].at((X0 + .55, 1.3, 0), 0, 0, 0, .88); c = w('Never,')
    def f(t):
        near(s, t); p = (X0 - .95, .35, 0)
        if t < c: m.p.update(pos=p, yaw=.10, f=dict(GLAD, mo=jaw(t, 0, c)), hl=(.62, -.30, .52 + .03 * sin(t * 9))); s.shot((X0 + .1, -4.7, 1.25), (X0 - .05, .6, 1.52), 38, (X0 + .1, -4.3, 1.25), (X0 - .05, .6, 1.52), t, c)
        else: q = t - c; m.p.update(pos=p, yaw=0., lean=.10, head=(.05, .16 * sin(q * 9) * (q > .2), 0), f=dict(SHH, mo=jaw(t, c, L - .2) * .6, bang=.2, lid=1.05)); s.shot((X0 - .95, -2.3, 1.24), (X0 - .95, 0, 1.27), 42, (X0 - .95, -1.9, 1.24), (X0 - .95, 0, 1.28), q, L - c)
    return f
@shot
def s03(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; t0 = w('opened') + .05
    def f(t): near(s, t); k = back((t - t0) / .35, 1.5) if t > t0 else 0; s.g2.eye(-1, k, (.15, -.3)); m.p.update(pos=(X0 + .5, 0, 0), yaw=pi - .1); s.shot((X0 + .25, -4.4, .9), (X0 - .8, 30, 11.5), 25, (X0 + .1, -3.9, .9), (X0 - 2.2, 30, 13.0), t, L, .02 * (0 < t - t0 < .4))
    return f
@shot
def s04(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; c = w('My')
    def f(t):
        near(s, t); m.p.update(pos=(X0 - 2.7, 1.5, hop(t, 2, .05) * (t > w('Best'))), yaw=.12, f=dict(GLAD, mo=jaw(t, 0, L)) if t < w('Best') else JOY, hl=(.55, -.25, .85 + .14 * sin(t * 13)) if t < c + .3 else (.60, .10, .75), hr=None if t < w('Best') else (-.55, -.1, .95))
        if t < c: s.shot((X0 - 2.7, -1.0, 1.25), (X0 - 2.7, 1.5, 1.27), 40, (X0 - 2.7, -.7, 1.25), (X0 - 2.7, 1.5, 1.27), t, c)
        else: s.shot((X0 - 1.3, -4.3, 1.5), (X0 - 2.9, 3., 2.0), 26, (X0 - 1.4, -5.6, 1.8), (X0 - 2.3, 3., 2.5), t - c, L - c)
    return f
@shot
def s05(s, L, w):
    s.use('vista', 'milo', 'table', 'soup'); m = s.c['milo']; c = w('My') - .05; u, d = w('up.') - .7, w('down.') - .6; r = s.p['soup']
    def f(t):
        g = ss(t, u, u + .6) - 2 * ss(t, d, d + .55); b = 5. * g; s.g.place(s.g.base, b, -.05 * g); s.t.matrix_basis = T(0, 0, b); v = t >= c; [s.p[x].show(v) for x in ('table', 'soup')]; m.show(True)
        if not v: back_(s, t, -.5, lean=-.08 * g); s.shot((.5, -5.2, 1.5), (.2, 10, 3.3), 25, None, None, t, L)
        else:
            q = t - c; z = .74 + max(0, sin(min(q * 5.2, pi))) * .16; s.p['table'].at((0, -.55, 0)); r.at((0, -.68, z), 0, 0, .12 * sin(q * 14)); m.p.update(pos=(0, .12, 0), yaw=0., f=dict(WOW, look=(0, .4)) if q < .55 else dict(lid=.5, brow=-.3, mo=0., sm=-.7), hr=(-.50, -.35, .30), hl=(.50, -.35, .30)); h = max(0, 1.75 * q * 3 - 4.9 * (q * 1.9) ** 2 * .5); r.liq.matrix_basis = T(0, 0, .12)
            for i, o in enumerate(r.drop): a = i * 2.4; e = max(0, q - .05 * rnd(i)); zz = 2.9 * e - 4.6 * e * e; o.matrix_basis = T((.06 + .28 * min(e, .8)) * math.cos(a), (.05 + .2 * min(e, .8)) * math.sin(a) * .6 - .08, max(.10, .1 + zz * (.8 + .4 * rnd(i + 4)))) @ R('X', e * 5) @ Sc(*[1. if e < 1.2 else .01] * 3)
            s.shot((.0, -3.5, 1.35), (0, 0, 1.22), 40, (.0, -3.1, 1.32), (0, 0, 1.2), q, L - c)
    return f
@shot
def s06(s, L, w):
    s.use('street', 'milo', 'kbeard', 'teach', 'socks'); a, b, m = s.c['kbeard'], s.c['teach'], s.c['milo']; c = w('We') - .03; r = s.p['socks']; c2 = [x for x in (c,)][0]
    def f(t):
        near(s, t); v = t >= c2; a.show(not v); b.show(not v); r.show(v); m.show(v)
        if not v: a.p.update(pos=(X0 - .42, .2, 0), yaw=pi / 2 - .5, lean=.14, f=dict(SHH, mo=.15 + .15 * abs(sin(t * 9))), hl=(.30, -.42, .50)); b.p.update(pos=(X0 + .42, .2, 0), yaw=-pi / 2 + .5, lean=.10, f=dict(WOW, mo=.2 + .5 * ss(t, .5, .8)), hr=(-.3, -.35, .45) if t > .5 else None); s.shot((X0, -3.4, 1.15), (X0, .2, 1.1), 36, (X0, -3.0, 1.15), (X0, .2, 1.1), t, c)
        else:
            q = t - c; x = X0 - .9 + q * 1.0; ph = q * 2 * pi * 1.5; A = .5; m.p.update(pos=(x, 0, .05 + .04 * abs(sin(ph))), yaw=pi / 2 - .45, legs=(A * sin(ph), -A * sin(ph)), lean=.10, hr=(-.45, -.25, .15), hl=(.45, -.25, .15), f=dict(SLY, look=(.3, -.2)))
            M = m.M_root()
            for (sd, l), e, sg in zip(m.lg, r.leg, (1, -1)): e.matrix_basis = M @ T(sd * m.tw * .25, 0, m.leg) @ R('X', A * sin(ph) * sg) @ T(0, 0, -m.leg - .01)
            r.root.matrix_basis = Matrix(); s.shot((X0 + .1, -4.0, .55), (X0 - .1, 0, .82), 36, (X0 + .5, -3.3, .5), (X0 + .3, 0, .62), q, L - c)
    return f
@shot
def s07(s, L, w):
    s.use('street', 'mayor', 'pil', 'pil2', 'feather'); m = s.c['mayor']; t0 = w('pillow.') + .15; t1 = w('Inside') - .05
    def f(t):
        near(s, t); k = ss(t, t0 - .30, t0); sn = t0 <= t < t0 + .4; q = t - t0; z = 1.52; m.p.update(pos=(X0, .2, .05 * (sn) * abs(sin(q * 30))), lean=(-.16 * ss(t, 0, t0 - .3)) * (1 - k) + .26 * k, f=dict(HICF, mo=.3 + .5 * ss(t, 0, t0 - .3)) if t < t0 + .5 else dict(lid=.7, brow=.3, mo=0., sm=.6), hr=('w', (X0 - .46, -.30 - .2 * (1 - k), z - .22 - .5 * (1 - k))), hl=('w', (X0 + .46, -.30 - .2 * (1 - k), z - .22 - .5 * (1 - k)))); y = lerp(-.62, -.36, k) if t < t0 + .5 else -.62; e = .10 * (1 if sn else 0) * sin(q * 40)
        s.p['pil'].at((X0, y, z - .28 - .62 * ss(t, t0 + .5, t0 + .8) - .55 * (1 - k) * (t < t0)), 0, 0, 0, .72 + e * .5); s.p['pil2'].show(t >= t1); s.p['pil2'].at((X0, y - .20, z - .28 - .62 * ss(t, t0 + .5, t0 + .8)), 0, 0, 0, .80 * popk(t, t1) + .001)
        for i, o in enumerate(s.p['feather'].o): a = i * 2.4; e = max(0, q); R_ = 1.2 * (1 - math.exp(-4 * e)); o.matrix_basis = T(X0 + R_ * math.cos(a) * (.4 + rnd(i)), -.5 + .3 * math.sin(a), z + .1 + .8 * (1 - math.exp(-5 * e)) * rnd(i + 3) - .30 * e + .05 * sin(e * 6 + i)) @ R('Y', e * 3 + i) @ Sc(*[1. if q > 0 else .001] * 3)
        s.shot((X0, -3.5, 1.5), (X0, .2, 1.45), 38, (X0, -3.0, 1.5), (X0, .2, 1.42), t, L, .03 * sn)
    return f
@shot
def s08(s, L, w):
    s.use('street', 'milo', 'kbeard', 'mom'); m, a, b = s.c['milo'], s.c['kbeard'], s.c['mom']; H = [w('hiccups.') + .02, w('big') + .1, w('Hic!')]
    def f(t):
        near(s, t); last = max([h for h in H if t >= h], default=-9); n = sum(t >= h for h in H); q = t - last; k = (0, .16, .34, .75)[n]; z = k * max(0, sin(min(q / (.34 + .12 * n), 1) * pi)); hot = q < .32; br = near(s, t, -1.2 * z)
        m.p.update(pos=(X0, 0, z), sq=1 + .12 * (q < .15) * n * .5, f=dict(HICF) if hot else dict(WOW, sweat=1.) if n else dict(WARM, look=(.2, 0)), hr=(-.5, -.15, .1 + .5 * hot), hl=(.5, -.15, .1 + .5 * hot)); [x.p.update(pos=(X0 + sx, 1.0, 0), yaw=-sx * .35, f=WOW if n else GLAD, hr=(-.35, -.3, .75) if n > 1 else None, hl=(.35, -.3, .75) if n > 1 else None) for x, sx in ((a, -1.35), (b, 1.35))]; s.burst[0].tick(t - H[2], (X0, -.1, .3), .5)
        s.shot((X0, -4.1, 1.2), (X0, 0, 1.28), 40, (X0, -3.4, 1.2), (X0, 0, 1.38), t, L, .035 * (hot and n > 1))
    return f
@shot
def s09(s, L, w):
    s.use('vista', 'milo'); t0 = w('opened')
    def f(t): k = (.35 * ss(t, t0, t0 + .25) + .65 * back((t - t0 - .45) / .3, 1.6) * (t > t0 + .45)) if t > t0 else 0; s.g.place(s.g.base, .6 * ss(t, t0, t0 + .4)); s.g.eye(-1, k, (.0, -.5)); back_(s, t, -.35, yaw=pi + .05); s.shot((.2, -4.6, 1.35), (-.5, 8, 4.0), 27, (.2, -3.8, 1.4), (-1.0, 8, 4.6), t, L, .03 * (0 < t - t0 < .3))
    return f
@shot
def s10(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; l, r, me = w('left.') - .25, w('right.') - .25, w('at') - .1
    def f(t):
        x = lerp(0, -1., ss(t, l, l + .16)); x = lerp(x, 1., ss(t, r, r + .16)); x = lerp(x, .1, ss(t, me, me + .14)); near(s, t); s.g2.eye(-1, 1. + .12 * ss(t, me, me + .2), (x, -.5 * ss(t, me, me + .14)))
        if t < me + .55: s.shot((X0 - 6, 4, 15.4), (X0 - 6, 38, 16.4), 36, (X0 - 6, 12, 15.4), (X0 - 6, 38, 16.4), t, L)
        else: q = t - me - .55; m.p.update(pos=(X0, 0, 0), f=dict(PANIC, look=(0, .5)), hr=(-.33, -.34, .42), hl=(.33, -.34, .42), roll=.02 * sin(t * 50)); s.shot((X0, -2.3, 1.4), (X0, 0, 1.25), 42, (X0, -1.8, 1.4), (X0, 0, 1.27), q, .6)
    return f
@shot
def s11(s, L, w):
    N = ('mayor', 'baker', 'mom', 'teach', 'kbeard', 'mail', 'milo'); s.use('street', *N); c = w('Very,') - .05; PX = ((-1.5, 1.5), (1.5, 1.6), (.55, 1.9), (-1.35, .2), (1.35, .1), (-.55, 2.1), (0, .1))
    def f(t):
        near(s, t); s.g2.eye(-1, 1., (.1, -.5)); v = t < c; q = t - c
        for i, (n, (x, y)) in enumerate(zip(N, PX)): h = s.c[n]; j = hop(t + i * .13, 3, .12) if v else 0; h.p.update(pos=(X0 + x, y, j), yaw=-x * .12, f=(dict(HICF, mo=.95, mw=1.2) if i % 2 else dict(PANIC, mo=.95)) if v else dict(SHH, mo=.16 + .08 * sin(t * 12 + i), lid=1.1), hr=(-.42, -.1, h.torso + .42 + .06 * sin(t * 22 + i)) if v else (-.16, -.42, h.torso * .86), hl=(.42, -.1, h.torso + .42 + .06 * sin(t * 24 + i)) if v else (.16, -.42, h.torso * .86), roll=.06 * sin(t * 16 + i) * v)
        s.shot((X0, -5.4, 1.9), (X0, .6, 1.25), 25, (X0, -4.9, 1.8), (X0, .6, 1.22), t, L, .03 * v)
    return f
def belly(s, t, d, wob=0.): s.p['finger'].root.matrix_basis = T(X0 + .36 + d, -.16, .80 + wob) @ R('Z', -pi / 2 - .10) @ R('X', -.14)
@shot
def s12(s, L, w):
    s.use('street', 'milo', 'finger'); m = s.c['milo']; K = [w('closer.') - .15, next(i for i in [w('closer.')]) + .75, w('closer!') - .1]
    def f(t):
        near(s, t); s.g2.eye(-1, 1., (.1, -.5)); D = 4.6 - 1.4 * ss(t, .1, K[0]) - 1.0 * ss(t, K[0], K[0] + .3) - 1.0 * ss(t, K[1], K[1] + .3) - .85 * ss(t, K[2], K[2] + .3); n = ss(t, 0, L); belly(s, t, D, .02 * sin(t * 5)); m.p.update(pos=(X0 - .0, 0, 0), yaw=.30, lean=-.12 * n, roll=-.10 * n + .012 * sin(t * 55), f=dict(PANIC, look=(.8, -.1)) if t < K[2] else dict(OUCH_), hr=(-.38, -.28, .48), hl=(.38, -.28, .48)); s.shot((X0 + 1.1, -5.6, 1.5), (X0 + 1.1, 0, 1.25), 24, (X0 + .45, -3.7, 1.3), (X0 + .45, 0, 1.12), t, L)
    return f
OUCH_ = dict(sqz=1, grit=1, bang=.4)
@shot
def s13(s, L, w):
    s.use('street', 'milo', 'finger'); m = s.c['milo']; t0 = w('tickled') - .1; c = w('My')
    def f(t):
        near(s, t); s.g2.eye(-1, .8, (.1, -.5)); on = t0 < t < c + .1; belly(s, t, (.06 * sin(t * 26) if on else 0) + 1.6 * ss(t, c + .1, c + .6), .07 * sin(t * 31) if on else 0)
        m.p.update(pos=(X0, 0, .05 * abs(sin(t * 15)) * on + hop(t, 2.2, .10) * (t > c)), yaw=.2 if on else .05, lean=.12 * sin(t * 13) * on, roll=.12 * sin(t * 17) * on, head=(-.15 * on, 0, .1 * sin(t * 15) * on), f=dict(JOY, mo=.6 + .3 * abs(sin(t * 15))) if t > t0 else OUCH_, hr=(-.50, -.2, .55 + .15 * sin(t * 20)) if on else (-.45, -.1, .95) if t > c else None, hl=(.50, -.1, .75 + .15 * sin(t * 23)) if on else (.45, -.1, .95) if t > c else None); s.shot((X0 + .35, -3.7, 1.2), (X0 + .35, 0, 1.12), 28, (X0 + .15, -3.2, 1.25), (X0 + .12, 0, 1.2), t, L)
    return f
@shot
def s14(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; c = w('"Did')
    def f(t):
        near(s, t); s.g2.eye(-1, 1., (.1, -.5)); s.g2.eye(1, 1. * ss(t, .2, .5), (-.1, -.5)); v = t < c
        if v: m.p.update(pos=(X0, 0, 0), yaw=-.1, head=(-.12, 0, .06), f=dict(SADF, mo=jaw(t, 0, c) * .6, look=(.1, .5)), hr=(-.12, -.40, .22), hl=(.12, -.40, .22)); s.shot((X0 + .1, -2.2, 1.4), (X0, 0, 1.24), 42, (X0 + .05, -2.0, 1.42), (X0, 0, 1.24), t, c)
        else: m.p.update(pos=(X0 + .35, 0, 0), yaw=pi, head=(-.3, 0, 0), hr=(-.5, -.1, .1), hl=(.5, -.1, .1)); s.shot((X0 + .3, -4.6, 1.0), (X0, 30, 11.), 22, (X0 + .2, -4.9, 1.0), (X0, 30, 11.3), t - c, L - c)
    return f
def face(s, t, L, a=(0, -15, 12.), b=(0, -9, 12.6), lens=33): s.shot((X0 + a[0], a[1], a[2]), (X0, 38, 14.3), lens, (X0 + b[0], b[1], b[2]), (X0, 38, 14.3), t, L)
def both(s, k=1., look=(0, -.4)): s.g2.eye(-1, k, look); s.g2.eye(1, k, (look[0], look[1]))
@shot
def s15(s, L, w):
    s.use('street')
    def f(t): near(s, t, 0, turn=.10 * sin(t * 6) * (t < .7), nod=.03 * sin(t * 3)); both(s, .86); s.g2.talk(jaw(t, .05, L - .45, 5)); face(s, t, L)
    return f
@shot
def s16(s, L, w):
    s.use('palm', 'nest', 'bird'); s.p['nest'].at((X1, .2, .12), 0, 0, 0, 1.15); c = w('I') - .03; c2 = w('So') - .03; b = s.p['bird']
    def f(t):
        s.g2.place((X1, 48, -22), .25 * sin(t * 2)); s.g2.eye(-1, .8, (.1, -.7)); s.g2.eye(1, .8, (-.1, -.7)); z = 3.2 * (1 - ss(t, .1, 1.0)); fl = z > .05; b.at((X1 + .9 * (1 - ss(t, .1, 1.0)) * 2, -.35 - .5 * z, .52 + z + .08 * abs(sin(t * 7)) * (not fl)), -.35 * (1 - ss(t, .1, 1.)) + .5 * sin(t * 1.7) * (not fl)); [setattr(o, 'matrix_basis', T(sd * (.32 + .10 * fl), .05, .40 + .06 * fl) @ R('Y', sd * (-.2 + 1.0 * sin(t * 40)) * fl) @ Sc(.3 + .5 * fl, 1, .7 - .4 * fl)) for o, sd in zip(b.wing, (-1, 1))]
        if t < c: s.shot((X1 + .3, -5.0, 2.2), (X1, .2, .9), 40, (X1 + .1, -4.0, 1.9), (X1, .2, .85), t, c)
        elif t < c2: s.shot((X1, -16, 13.5), (X1, 36, 12.0), 32, (X1, -11, 12.5), (X1, 36, 11.6), t - c, c2 - c)
        else: s.shot((X1, -7.5, 2.6), (X1, 20, 7.5), 25, (X1, -9.5, 3.4), (X1, 20, 8.0), t - c2, L - c2)
    return f
@shot
def s17(s, L, w):
    s.use('palm', 'nest', 'bird', 'h1', 'school', 'milo', 'h2'); P = [w('house.') - .15, w('school.') - .15, w('you."') - .15]; m = s.c['milo']
    def f(t):
        s.g2.place((X1, 48, -22), 0); both(s, .8, (0, -.7)); s.p['nest'].at((X1 - 1.5, -1.6, .12), 0, 0, 0, .8); s.p['bird'].at((X1 - 1.5, -2.0, .45 + .08 * abs(sin(t * 8))), .3, 0, 0, .85); K = [popk(t, p) + .001 for p in P]; s.p['h1'].at((X1 - 2.2, 4.4, 0), .25, 0, 0, K[0] * .8); s.p['school'].at((X1 + 2.3, 5.4, 0), -.2, 0, 0, K[1] * .72); s.p['h2'].at((X1 - .1, 10.5, 0), 0, 0, 0, popk(t, P[1] + .3) * .8 + .001); m.show(t >= P[2]); m.p.update(pos=(X1 + .1, -1.6, hop(t, 2.4, .10)), k=K[2], f=JOY, hl=(.52, -.15, .95 + .1 * sin(t * 15))); s.burst[0].tick(t - P[2], (X1 + .1, -1.7, 1.), .8)
        s.shot((X1, -10.5, 3.2), (X1, 4, 3.6), 25, (X1, -8.4, 2.3), (X1, 4, 2.9), t, L)
    return f
@shot
def s18(s, L, w):
    s.use('street', 'milo'); s.lk = EVE; m = s.c['milo']; c = w('He') - .03; c2 = w('Because') - .05
    def f(t):
        near(s, t); both(s, .8, (0, -.4))
        if t < c or t >= c2: q = t if t < c else t - c2; e = t >= c2; m.p.update(pos=(X0, 0, 0), head=(-.10, 0, .04), f=dict(SADF, lid=1., look=(0, .4), sm=-.2 if not e else .5, mo=0., blush=.6 * e), hr=(-.14, -.36, .32), hl=(.14, -.36, .32)); s.shot((X0, -2.6, 1.42), (X0, 0, 1.27), 42, (X0, -2.2, 1.40), (X0, 0, 1.28), q, 1.2)
        else: m.p.update(pos=(X0 + .5, 0, 0), yaw=pi, head=(-.3, 0, 0)); s.shot((X0 + .3, -5.0, 1.), (X0, 30, 11.0), 22, (X0 + .3, -5.8, 1.), (X0, 30, 11.0), t - c, c2 - c)
    return f
@shot
def s19(s, L, w):
    N = ('milo', 'mom', 'mayor', 'teach', 'kbeard'); s.use('street', *N); s.lk = EVE
    def f(t):
        near(s, t); both(s, .85)
        for i, (n, x, y) in enumerate(zip(N, (0, -1.0, 1.05, -.62, 1.7), (-.3, .9, .9, 1.9, 2.0))): s.c[n].p.update(pos=(X0 + x, y, 0), yaw=-x * .15, head=(-.14 + .04 * sin(t * 3 + i), 0, .05 * sin(t * 2 + i)), f=dict(GLAD, look=(0, .7), mo=jaw(t, 0, L) if i == 0 else .1))
        s.c['milo'].p.update(hl=(.42, -.38, .70), hr=(-.42, -.38, .70)); s.shot((X0 + .25, -4.7, 2.4), (X0 + .25, .4, 1.2), 25, (X0 + .2, -4.2, 2.6), (X0 + .2, .4, 1.22), t, L)
    return f
@shot
def s20(s, L, w):
    s.use('street'); s.lk = EVE
    def f(t): near(s, t, 0, nod=.06 * ss(t, .2, .9)); both(s, .72, (-.3 + .3 * ss(t, .6, 1.), .35 * (1 - ss(t, .5, .9)))); s.g2.talk(jaw(t, .1, .75, 5)); face(s, t, L, (2, -12, 11.5), (1, -6, 12.2), 35)
    return f
@shot
def s21(s, L, w):
    N = ('milo', 'mayor', 'mom', 'teach', 'kbeard'); s.use('street', *N, 'stars', 'rail'); s.p['rail'].at((X0, -.52, 0)); s.lk = NIGHT; s.p['stars'].at((X0, 0, 0))
    def f(t):
        near(s, t); both(s, .8); k = sin(t * 7) * .05
        for i, (n, x, y) in enumerate(zip(N, (0, -.62, .62, -1.24, 1.24), (-.25, -.1, -.1, .1, .1))): h = s.c[n]; h.p.update(pos=(X0 + x, y, 0), yaw=-x * .1, roll=k, f=dict(OUCH_) if i % 2 else dict(GLAD, brow=.6, lid=1.1), hr=('w', (X0 + x - .36, y - .30, 1.0)), hl=('w', (X0 + x + .36, y - .30, 1.0)))
        s.shot((X0, -4.7, 1.6), (X0, 0, 1.25), 26, (X0, -4.1, 1.55), (X0, 0, 1.25), t, L)
    return f
@shot
def s22(s, L, w):
    s.use('vista', 'milo', 'stars'); s.lk = NIGHT; s.p['stars'].at((0, 0, 0)); t0 = w('giant') - .3
    def f(t): q = t - t0; k = ss(t, .5, t0 + .25); s.g.wave(max(.001, k), .30 * sin(q * 4.6) * (q > 0)); b = .7 * sin(q * 4.6) * (q > 0); s.g.place(s.g.base, b); s.t.matrix_basis = T(0, 0, b) @ R('Y', .006 * sin(q * 4.6) * (q > 0)); s.g.eye(-1, .8, (.1, 0)); s.g.eye(1, .8, (.1, 0)); back_(s, t, -.45, roll=.04 * sin(q * 9) * (q > 0)); s.shot((.3, -6.6, 1.2), (.9, 3.4, 3.6), 21, (.4, -7.4, 1.2), (1.4, 2.6, 4.2), t, L, .015 * (q > 0))
    return f
@shot
def s23(s, L, w):
    s.use('vista', 'milo', 'stars', 'far'); s.lk = NIGHT; r = s.p['far']; r.at((0, 0, 0)); t0 = w('somebody') - .15; m = s.c['milo']; s.g.place((0, 92, -300)); s.t.matrix_basis = T(0, 0, -300)
    def f(t):
        q = t - t0; k = ss(t, t0 - .5, t0 + .5); r.at((-2, 118, -30 + 44 * k), 0, 0, 0, .66); r.arm.matrix_basis = T(20, 0, -6) @ R('Y', .12 + .28 * sin(q * 5)); back_(s, t, -.55); m.p['hl'] = (.50, .05, 1.0) if q < .8 else (.50 + .16 * sin(q * 12), .05, 1.02)
        if q > 1.75: m.p.update(yaw=.12, head=(0, 0, 0), f=dict(JOY) if q > 2.3 else dict(WOW), hr=(-.5, -.1, .95) if q > 2.3 else None); s.shot((-.5, -2.5, 1.3), (-.5, .15, 1.30), 40, (-.5, -2.2, 1.3), (-.5, .15, 1.30), q - 1.75, 1.)
        else: s.shot((.1, -6.5, 1.25), (.1, 3.5, 2.35), 23, (.1, -5.4, 1.4), (.1, 4.6, 2.75), t, L)
    return f
def hop(t, f=2.6, h=.09): return abs(sin(t * f * pi)) * h
