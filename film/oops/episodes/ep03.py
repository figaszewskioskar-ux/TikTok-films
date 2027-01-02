"""Episode 3: the sleeping giant.  Every function sets up one shot and returns f(t) that poses it."""
import lib.bloc, bpy; from lib.stage import *; from lib import props, giant as gi, hero, rooms, valley as va, kit, places as pl, places2 as p2, motion as mo; from lib.moves import *; from lib.motion import *; from lib.core import WEATHER
WHO = ['mayor', 'baker', 'mom', 'teach', 'kbeard', 'boy', 'mail', 'kid1', 'otto', 'nia', 'crank', 'bob', 'pony', 'beard', 'baby', 'kid2']; SHOTS = {}; X0, X1, X4, X5, X9, XG, XP, XY = 1500, 3000, 6000, 4500, 7500, 9000, 10500, 12000; SH = Vector((25, 88.5, 17.2)); HT = 1.585; WIDE, MED, CLOSE = .08, .30, .45
lib.bloc.NEW.update(pony=dict(kind='pony', kid=False, skin='#f0b48c', top='#1fa392', pants='#3a4a78', shoe='#ffffff', hair='#d9a13a'), beard=dict(kind='beard', kid=False, skin='#f0bd98', top='#c8402f', pants='#4b3a2a', shoe='#33261f', hair='#8a3b1a'))      # not the twins of teach and kbeard
import json as _j, os as _o; _p = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'ep03_light.json'); LIGHT = _j.load(open(_p)) if _o.path.exists(_p) else {}      # fill light and exposure of every shot, measured against v6 (light.py)
# DAY is exactly the light of the accepted frame v6
def shot(f): SHOTS[f.__name__[1:]] = f; return f
DAY = dict(sun=(-.50, .42, -.76), col='#fff1dc', en=6.4, wk=.36, sky=('#ffeedd', '#f3e6e0', '#9dc2f6', '#2f8af2'), lamp=14); NIGHT = dict(sun=(-.50, .50, -.60), col='#9db8ff', en=3.3, wk=.62, sky=('#6a6cc0', '#5f66b8', '#3a479c', '#1a2466'), lamp=9); EVE = dict(sun=(-.85, .45, -.34), col='#ffb066', en=4.4, wk=.60, sky=('#ffc79a', '#ffb98a', '#c79ac0', '#4a64c8'), lamp=12)
GLAD = dict(lid=1., brow=.35, mo=.55, sm=.9); JOY = dict(arc=1., brow=.4, mo=.7, sm=.9); WOW = dict(lid=1.15, brow=.55, mo=.8, sm=0., mw=.8, pup=.75); SLY = dict(lid=.7, brow=.2, bang=.2, mo=0., sm=1.); SADF = dict(lid=.9, bang=-.45, brow=.2, mo=0., sm=-.8, mw=.8); HICF = dict(sqz=1, mo=.5, mw=.6, sm=0.); PANIC = dict(lid=1.15, sweat=1., brow=.5, bang=-.5, mo=.75, sm=-.6, pup=.6); WARM = dict(lid=.92, brow=.25, bang=-.12, mo=0., sm=.9); SHH = dict(lid=.9, brow=.3, mo=.22, mw=.35, sm=0.)
def square(x0):
    """Milo's home square: one of the chain-hung wooden towns of the accepted frame, open in the middle so the giant shows"""
    from episodes.ep03_sky import under_sea; va.rocks(); va.town(T(x0, 4.5, 0), 10, (va.TQ, va.RD, va.BL, va.YE, va.TQ), None, (0, 0, 0), 3, 0, .8, bare=True); C = (va.TQ, va.RD, va.YE, va.VI, va.OR, va.PK, va.BL, va.GR)
    for i, (x, y, r, k, q) in enumerate(((-4.7, 4.2, .55, 'two', .80), (-7.6, 1.6, .95, 'cot', .8), (4.9, 4.4, -.55, 'two', .80), (7.7, 1.8, -.95, 'cot', .8), (-3.9, 9.2, .3, 'cot', .8), (4.1, 9.4, -.3, 'cot', .8), (-7.7, 7.6, .5, 'two', .84), (7.9, 7.8, -.5, 'two', .84))): va.inst(kit.house(70 + i, C[i], ('#fff6e6', '#ffe9c4', '#f4f1ff', '#ffe0d0')[i % 4], k, C[(i + 3) % 8]), T(x0 + x, y, 0) @ R('Z', r) @ Sc(q, q, q))
    box(20, 15, .05, mat('#3a2414', 1.), None, T(x0, 4, -.20), .01)
    for sd in (-1, 1): va.chain(va.curve((x0 + sd * 10.6, 6, -.4), (x0 + sd * 27, 34, 15), 2.), 1.1)
    under_sea(x0)
def shoulder(r):
    """Milo's own house, on the giant's shoulder"""
    v = r[2]; e = empty(va.build.G, T(*SH)); gi.blob(gi.rock('lawn'), T(0, 0, -1.2) @ Sc(6.6, 5, 1.4), .3, .05, par=e, p=3.); va.inst(kit.house(91, '#f0362a', '#fff6e6', 'two', '#3b7fe0'), T(1.4, 1.5, 0) @ Sc(.9, .9, .9), e); [gi.tree(x, y, 0, .7, i, e, c) for i, (x, y, c) in enumerate(((-4.6, 2.2, 3), (5.6, 1.6, None)))]; pr = va.parts(); pl.sway(va.inst(pr['laundry'], T(-2.6, .9, 0) @ R('Z', .15) @ Sc(.85, .85, .95), e), 'Y', .012); va.inst(pr['barrel'], T(3.5, .2, 0), e); k = kit.Kit(45); pl.flowers(k, 1.9, -.6, 1.5, .4, 14); pl.flowers(k, 3.9, 1.5, .6, 1.8, 12); k.obj(e); return r
def reg(s, name, f):
    c = group(name); r = f(); CUR['col'] = None; s.town.c[name] = c; c.hide_render = True; return r
MEM = {}
def extra(s):
    bpy.context.scene.camera.data.clip_end = 900; s.p['notes'] = props.Prop(lambda r: None); s.g, s.pier, s.v = reg(s, 'vista', lambda: shoulder(va.living())); s.g2 = reg(s, 'g2', lambda: gi.Giant((X0, 50, -20))); reg(s, 'street', lambda: (square(X0), pl.market(X0))); reg(s, 'lane', lambda: pl.lane(X4)); reg(s, 'plaza', lambda: pl.plaza(X5)); reg(s, 'deck', pl.deck); reg(s, 'bridge', pl.bridge); reg(s, 'class', lambda: pl.classroom(X9)); reg(s, 'classb', lambda: pl.schoolback(X9)); reg(s, 'garden', lambda: p2.garden(XG)); reg(s, 'play', lambda: p2.play(XP)); reg(s, 'yard', lambda: p2.yard(XY)); reg(s, 'palm', lambda: (pl.palm(X1), __import__('episodes.ep03_sky', fromlist=['x']).under_sea(X1))); s.c['milo'] = hero.Hero('milo', 'a'); CUR['col'] = None; s.ride = empty(); s.c['milo'].root.parent = s.ride; s.cam.data.clip_end = 1500; W = gi.wood; P = s.p
    def sign(r):
        w, q = W(), W('post', '#8a4f22', '#cc8640', 2, 1.6); [box(.16, .16, 2.5, q, r.root, T(sd * .95, 0, 0), .03, org='b') for sd in (-1, 1)]; [box(1.9, .10, .30, w, r.root, T(0, -.04, .95 + .31 * i), .02) for i in range(5)]; rf = mat('#d8402f', .8); [box(1.45, .5, .08, rf, r.root, T(sd * .60, 0, 2.72) @ R('Y', sd * .50), .03) for sd in (-1, 1)]; c = mat('#fff6e0', .9); k = mat('#3a2a44', .9); box(.78, .03, .72, c, r.root, T(0, -.11, 1.72), .14)
        [tube([(sd * .18 + .11 * math.cos(a), -.14, 1.80 + .07 * math.sin(a)) for a in np.linspace(pi, 2 * pi, 9)], .02, k, r.root) for sd in (-1, 1)]; tube([(.12 * math.sin(a), -.14, 1.60 - .06 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 9)], .018, k, r.root); text('SHHH!', .36, mat('#fff6e0', .8, .1, name='shh'), r.root, T(0, -.11, 1.14) @ R('X', pi / 2), .02); [text('Z', .15 + .06 * i, mat('#ffc93a', .6, .2, name='zz'), r.root, T(.50 + .12 * i, -.11, 1.92 + .15 * i) @ R('X', pi / 2) @ R('Z', -.2), .02) for i in range(3)]
    def soup(r): lathe([(.10, 0), (.20, .05), (.24, .16), (.22, .16), (.18, .07), (0, .06)], mat('#4fa8e8', .3), r.root, None, 24); r.liq = lathe([(0, .0), (.205, .0), (.19, -.05), (0, -.06)], mat('#ff8a3a', .3), r.root, None, 20); r.drop = [ball(.028 + .012 * (i % 3), mat('#ff8a3a', .3), r.root, None, 12) for i in range(7)] + [box(.06, .06, .06, mat('#6fc24a', .6), r.root, None, .015) for i in range(3)]
    def pillow(r, c='#ffffff'): box(.95, .30, .68, mat(c, .95), r.root, None, .14, seg=5)
    def finger(r): m = kit.pbr('fing', 'plaster', '#b39a78', .25, .5, .5, (.6, .95), 0); [gi.blob(m, T(0, .62 + 1.05 * i, 0) @ Sc(.66 + .04 * i, .80, .66 + .04 * i), .9, .05, par=r.root, p=2.7) for i in range(6)]; gi.blob(kit.pbr('nail', 'plaster', '#f7ddb4', .2, .3, .4, (.5, .8), 0), T(0, .36, .50) @ Sc(.40, .44, .20), .9, .01, par=r.root, p=3., seg=4); [tube([(.70 * math.cos(a), y + .05 * math.sin(3 * a), .70 * math.sin(a)) for a in np.linspace(0, 2 * pi, 25)], .035, mat('#8a7355', .9), r.root) for y in (1.55, 1.68, 2.95, 3.08)]
    def nest(r): m = mat('#9a6a3a', .95, vary=.2, scale=20.); [tube([(1.0 * math.cos(a + .6 * u) * (1 + .12 * rnd(i)), 1.0 * math.sin(a + .6 * u) * (1 + .12 * rnd(i)), .10 + .34 * rnd(i + 9) + .12 * math.sin(u * 3)) for u in np.linspace(0, 2, 9)], .045, m, r.root) for i in range(36) for a in (i * 1.7,)]; lathe([(0, .10), (.8, .12), (1.0, .42), (1.05, .05), (0, 0)], mat('#7a5028', .95), r.root, None, 20); [ball(.20, mat('#bfe6f5', .5), r.root, T(.28 * math.cos(a), .28 * math.sin(a) - .1, .32) @ Sc(.85, .85, 1.1), 16) for a in (0, 2.1, 4.2)]
    def bird(r): b = mat('#3f9df0', .7); ball(.34, b, r.root, T(0, 0, .36) @ Sc(1, 1.1, .95), 24); ball(.25, mat('#fff1d6', .8), r.root, T(0, -.16, .30), 20); ball(.25, b, r.root, T(0, -.08, .74), 24); [ball(.062, mat('#fffdf5', .3), r.root, T(sd * .11, -.285, .79) @ Sc(1, .5, 1.1), 14) for sd in (-1, 1)]; [ball(.036, mat('#1d1a26', .2), r.root, T(sd * .11, -.315, .79) @ Sc(1, .5, 1.1), 12) for sd in (-1, 1)]; lathe([(.06, 0), (0, .15)], mat('#ffb52e', .5), r.root, T(0, -.30, .71) @ R('X', pi / 2), 10); r.wing = [ball(.22, mat('#2b7ccc', .7), r.root, T(sd * .32, .05, .40) @ Sc(.3, 1, .7), 16) for sd in (-1, 1)]; box(.20, .34, .05, mat('#2b7ccc', .7), r.root, T(0, .44, .40) @ R('X', .4), .02); [box(.03, .03, .12, mat('#ffb52e', .5), r.root, T(sd * .1, -.02, -.01), .01) for sd in (-1, 1)]; [ball(.05, b, r.root, T(.03 * i, -.05 + .05 * i, 1.0 + .04 * i) @ Sc(.6, .6, 1.4), 8) for i in range(3)]
    def house(k, sc): return lambda r: [setattr(o, 'parent', r.root) for o in [va.inst(kit.house(k, ('#f0362a', '#2f7cf4')[k % 2], '#fff6e6', 'two', '#35b84a'), T(0, 0, 0) @ Sc(.9, .9, .9))]]
    def school(r): va.inst(kit.house(3, '#2b9fd8', '#fff3df', 'sch', '#d8402f'), T(0, 0, 0) @ Sc(1.1, 1.1, 1.1), r.root)
    def socks(r): r.leg = []; [r.leg.append(e) or [box(.36, .44, .09, mat('#ff5f8f' if i % 2 == j else '#fff6e0', .95), e, T(0, -.02, .10 + .088 * i), .035) for i in range(3)] + [box(.37, .62, .19, mat('#ff5f8f' if j == 0 else '#3fb0e8', .95), e, T(0, -.10, .09), .07)] for j, e in enumerate((empty(r.root), empty(r.root)))]
    def ridge(r):      # the dark mountains in front of somebody
        for q, (c, dz, amp) in enumerate((('#20264f', -3, 1.), ('#39427e', 5, .8))):      # two rows of jagged peaks
            m = mat(c, 1.); m['hz'] = 1; X = np.linspace(-150, 170, 65); H = [dz + amp * (13 * abs(((x / 46. + q * .4) % 1) - .5) * 2 - 6 + 2.6 * (rnd(n * 7 + q) - .5)) for n, x in enumerate(X)]
            V = [(x, 9 * q, h) for n, (x, h) in enumerate(zip(X, H))] + [(x, 9 * q - 14, -110) for x in X]; n_ = len(X); mesh(V, [(a, n_ + a, n_ + a + 1, a + 1) for a in range(n_ - 1)], m, r.root)
    def far(r):      # somebody else, far away behind the mountains
        m = gi.rock('giantB', ('#a8746a', '#c88e78', '#e8ad8c', '#ffcda6'), ('#4a7fa0', '#7fc0c8'), sc=.16, lo=.3, hi=.7); gi.blob(m, T(0, 0, 12) @ Sc(13, 11, 13), .3, .2, par=r.root); gi.blob(m, T(0, 4, -14) @ Sc(20, 11, 18), .3, .2, par=r.root); r.arm = empty(r.root, T(20, 0, -6)); gi.blob(m, T(0, 0, 14) @ Sc(4.6, 4.6, 16), .3, .2, par=r.arm); gi.blob(m, T(0, -.5, 33) @ Sc(6.6, 3.4, 6.4), .3, .15, par=r.arm); [gi.blob(m, T((i - 1.5) * 3.4, -.5, 42 - .5 * abs(i - 1.5) ** 2) @ R('Y', (i - 1.5) * .1) @ Sc(1.6, 1.7, 4.6), .6, .1, par=r.arm, seg=4) for i in range(4)]; gi.blob(m, T(-7.6, -.5, 33) @ R('Y', -.75) @ Sc(1.7, 1.7, 4.), .6, .1, par=r.arm, seg=4); k = mat('#2a2440', 1.); m['hz'] = k['hz'] = 1
        for sd in (-1, 1): tube([(sd * 5 + 2.6 * math.cos(a), -11.3, 13 + 2.0 * math.sin(a)) for a in np.linspace(.1, pi - .1, 11)], .42, k, r.root); ball(1, mat('#ff9ab0', 1.), r.root, T(sd * 8.3, -10.2, 9.6) @ Sc(1.9, .8, 1.1)); [gi.inst(gi.lump(i % 4, gi.leafm('4', '#e07a9a', '#ffb7cc'), 3, .45, 2.2), T(sd * (2 + 3.1 * i), -1, 25.5 - .5 * i) @ Sc(3.2, 3.2, 2.8), r.root) for i in range(4)]
        tube([(4.6 * math.sin(a), -11.3, 8.6 - 2.2 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 15)], .42, k, r.root); gi.inst(gi.lump(1, gi.leafm('5', '#d9861f', '#ffc24a'), 3, .45, 2.2), T(9.5, -8, 22) @ Sc(2.6, 2., 2.6), r.root)
    P.update(rail=props.Prop(lambda r: (box(4.6, .15, .17, W(), r.root, T(0, 0, .92), .04), [box(.17, .17, 1.05, W('post', '#8a4f22', '#cc8640', 2, 1.6), r.root, T(x, 0, 0), .03, org='b') for x in (-2.0, -.95, .95, 2.0)])), sign=props.Prop(sign), soup=props.Prop(soup), pil=props.Prop(pillow), pil2=props.Prop(lambda r: pillow(r, '#ffc7d8')), finger=props.Prop(finger), nest=props.Prop(nest), bird=props.Prop(bird), h1=props.Prop(house(11, 1.3)), h2=props.Prop(house(30, 1.3)), school=props.Prop(school), socks=props.Prop(socks), ridge=props.Prop(ridge), far=props.Prop(far), table=props.Prop(lambda r: (box(1.5, .8, .08, W(), r.root, T(0, 0, .70), .03), [box(.1, .1, .70, W(), r.root, T(x, y, 0), .02, org='b') for x in (-.62, .62) for y in (-.3, .3)])), stars=props.Prop(lambda r: [ball(.55 + .5 * rnd(i), mat('#fff6d8', .5, 2.5, name='star'), r.root, T(lerp(-170, 170, rnd(i * 3)), 330, lerp(45, 230, rnd(i * 3 + 1))), 6) for i in range(90)]), feather=props.Prop(lambda r: setattr(r, 'o', [box(.05, .02, .12, mat('#ffffff', .9), r.root, None, .01) for i in range(26)])))
    D = type('D', (), {})(); D.col = group('dog'); D.root = empty(); rooms.dog(D); CUR['col'] = None; D.show = lambda v: setattr(D.col, 'hide_render', not v); P['dog'] = D
    P.update(rules=props.Prop(pl.rules), poster=props.Prop(pl.poster), counter=props.Prop(pl.counter), bus=props.Prop(p2.bus), bell=props.Prop(p2.bell), hicc=props.Prop(p2.hicc), loaf=props.Prop(p2.loaf), drop=props.Prop(p2.drop), spark=props.Prop(p2.spark), cake=rooms.Cake(9))
    for n, h in s.c.items(): h.root.parent = s.ride
    for o in P.values(): o.show(False)
    gi.haze(430., '#b3c0e5', .72, 120); s.lk = DAY; base = s.finish; rs = s.reset; us = s.use
    def reset(): MEM.clear(); rs(); s.g.reset(); s.g2.reset(); s.v.breathe(0); s.v.wave(0); s.g.h.matrix_basis = s.g.hm; s.lk = DAY; s.town.c['g2'].hide_render = True
    def use(place, *n, **k):      # deck, home and bridge stand inside the valley, in world coordinates
        us(place, *n, **k); inn = place in ('deck', 'home', 'bridge'); s.ride.matrix_basis = s.v.DM if place == 'vista' else Matrix(); s.town.c['g2'].hide_render = place not in ('street', 'palm', 'lane', 'play'); s.town.c['classb'].hide_render = True; [h.socks(place != 'vista') for n, h in s.c.items() if n != 'biscotti']; [setattr(o, 'hide_render', inn) for o in s.v.deck.children_recursive]
        if inn: s.town.c['vista'].hide_render = False
    MEM.clear(); li_ = lambda d: sorted((k, v) for k, v in d.items() if k in ('fill', 'ex'))
    def fin(t, **k):
        base(t); pl.tick(t); L = s.lk; s.spot.hide_render = L is not NIGHT or s.place not in ('vista', 'bridge', 'deck'); LI = LIGHT.get(getattr(s, 'sid', ''), {}); ky = repr((sorted(L.items()), li_(LI), s.sky.last, L is NIGHT, L is EVE)); lamp(s, L['lamp'])
        if ky == MEM.get('ky'): return
        [setattr(e, 'color', c if isinstance(c, tuple) else hexk(c)) for e, c in zip(s.sky.e, L['sky'])]; li = LI; s.sky.k.default_value = L['wk'] * li.get('fill', 1.); bpy.context.scene.view_settings.exposure = li.get('ex', 0.); s.sky.l.data.energy = L['en']; s.sky.l.data.angle = .026; s.sky.l.data.color = L['col'] if isinstance(L['col'], tuple) else hexk(L['col'])[:3]; s.sky.l.rotation_euler = Vector(L['sun']).to_track_quat('-Z', 'Y').to_euler(); z = L.get('z', 1. * (L is NIGHT))
        for m in HZ: m.inputs[0].default_value = tuple(lerp(a, b, z) for a, b in zip(hexk('#ffcfa6' if L is EVE else '#b3c0e5'), hexk('#4a55a0')))
        MEM['ky'] = ky      # only when something changed: writing them every frame sent ~400 materials to the card again
    E = s.sky.e; E[0].position = 0.; E[1].position = .40; E.new(.05); E.new(.16); ld = bpy.data.lights.new('milo', 'AREA'); ld.size = .9; ld.color = hexk('#ffdcae')[:3]; lo = bpy.data.objects.new('milo', ld); bpy.context.scene.collection.objects.link(lo)
    def lamp(s, e):      # the small warm light that keeps Milo's face bright
        m = s.c['milo']; on = 'milo' in s.on and not m.col.hide_render; lo.hide_render = not on; ld.energy = e
        if on: B = s.ride.matrix_basis @ T(*m.p['pos']); D = B.inverted() @ s.cam.location; D.z = 0; D.normalize(); q = B @ (D * 2.3 + Vector((-D.y * .6, D.x * .6, 1.9))); lo.location = q; lo.rotation_euler = ((B @ Vector((0, 0, 1.2))) - q).to_track_quat('-Z', 'Y').to_euler()
    sp = bpy.data.lights.new('town', 'SPOT'); sp.energy = 2.6e5; sp.color = hexk('#ffd6a4')[:3]; sp.spot_size = 1.0; sp.spot_blend = .8; sp.shadow_soft_size = 3.; so = bpy.data.objects.new('town', sp); bpy.context.scene.collection.objects.link(so); so.location = va.build.GM @ Vector((4, -25, 62)); so.rotation_euler = (va.build.GM @ Vector((12, 72, 20)) - so.location).to_track_quat('-Z', 'Y').to_euler(); s.spot = so      # at night the lanterns of the towns light his face and his hand
    HZ = [n for m in bpy.data.materials if m.get('hz') and 'halo' not in m.name for n in m.node_tree.nodes if n.type == 'EMISSION']; s.reset, s.use, s.finish = reset, use, fin

# ---------- camera language: sizes are Milo's height as a share of the frame (reference: wide 6-9 %, medium 27-33 %, closer about 45 %)
def cam(s, t, L, p, fr, fr2=None, az=0., az2=None, h=1.35, h2=None, tz=.98, tz2=None, lens=24, shake=0., dx=0.):
    """camera on an arc round p; fr -> fr2 is the size of a 1.585 m hero, so it always pushes in or pulls out"""
    fr2, az2, h2, tz2 = fr if fr2 is None else fr2, az if az2 is None else az2, h if h2 is None else h2, tz if tz2 is None else tz2; P = lambda f, a, z: (p[0] + HT * lens / (24 * f) * sin(a), p[1] - HT * lens / (24 * f) * cos(a), z); s.shot(P(fr, az, h), (p[0] + dx, p[1], tz), lens, P(fr2, az2, h2), (p[0] + dx, p[1], tz2), t, L, shake, False)
def sky_(s, t, L, a=(0, 0, 0), b=(0, 0, 0), pitch=18., pitch2=None, lens=14, shake=0.):
    """the accepted opening camera plus an offset in metres"""
    q = lambda d, k: (lambda P: (tuple(P), tuple(P + Vector((0, 10, -10 * math.tan(math.radians(k)))))))(va.CAM['pos'] + Vector(d)); (l, g), (l2, g2) = q(a, pitch), q(b, pitch if pitch2 is None else pitch2); s.shot(l, g, lens, l2, g2, t, L, shake, False)
def deck_(s, t, L, fr, fr2, x=0., h=1.55, tz=.92, lens=17):
    """closer look at Milo on the big deck: camera placed in the deck's own space"""
    P = lambda *q: tuple(s.v.DM @ Vector(q)); D = lambda f: HT * lens / (24 * f); s.shot(P(x, -D(fr), h), P(0, 0, tz), lens, P(x * .5, -D(fr2), h), P(0, 0, tz), t, L, 0., False)
def W(s, *p): return va.build.GM @ Vector(p)      # giant's own space -> world
def breathe(s, t, a=1.0, f=.42, t0=0.): b = a * sin((t - t0) * f * 2 * pi); s.v.breathe(b); return b
def near(s, t, br=0., **k): s.g2.place((X0, 50, -20), br, **k)
def both(s, k=1., look=(0, -.4)): s.g2.eye(-1, k, look); s.g2.eye(1, k, (look[0], look[1]))
def hop(t, f=2.6, h=.09): return abs(sin(t * f * pi)) * h
WAVE = dict(yaw=.42, lean=-.04, head=(-.16, .10, 0), hr=(-.50, -.12, .42), hl=(.74, -.06, .95)); OUCH_ = dict(sqz=1, grit=1, bang=.4); HICC = dict(lid=1.15, brow=-.1, mo=.36, mw=.32, sm=0., puff=1.); FEAR = dict(lid=1.06, brow=-.10, bang=-.34, pup=.50, mo=.035, mw=1.45, sm=-.2, wob=53., sweat=1.)
def wv(t, a=.12, f=11): return (.74, -.06, .95 + a * sin(t * f))
# ---------- plan v3: 73 shots, 12 places ----------
VO = lambda s, t: mo.voice('ep03', s.g0 + t)
def mixl(a, b, k):
    """light between two moments of the day"""
    h = lambda c: c if isinstance(c, tuple) else hexk(c); m = lambda x, y: tuple(lerp(p, q, k) for p, q in zip(h(x), h(y))); return dict(sun=tuple(lerp(x, y, k) for x, y in zip(a['sun'], b['sun'])), col=m(a['col'], b['col'])[:3], en=lerp(a['en'], b['en'], k), wk=lerp(a['wk'], b['wk'], k), sky=tuple(m(x, y) for x, y in zip(a['sky'], b['sky'])), lamp=lerp(a['lamp'], b['lamp'], k), z=lerp(a.get('z', a is NIGHT), b.get('z', b is NIGHT), k))
def cm(s, t, L, P, fr, fr2=None, az=0., az2=None, h=1.35, h2=None, tz=1., tz2=None, lens=24, shake=0., dx=0.):
    """like cam(), round any point in space; heights count from that point"""
    fr2, az2, h2, tz2 = fr if fr2 is None else fr2, az if az2 is None else az2, h if h2 is None else h2, tz if tz2 is None else tz2; c = lambda f, a, z: (P[0] + HT * lens / (24 * f) * sin(a), P[1] - HT * lens / (24 * f) * cos(a), P[2] + z); s.shot(c(fr, az, h), (P[0] + dx, P[1], P[2] + tz), lens, c(fr2, az2, h2), (P[0] + dx, P[1], P[2] + tz2), t, L, shake, True)
def sz(h): return h.tw * .5 + h.armw * .48, h.torso - h.armw * .35, h.AL, h.head[2]
def up(h, sd, a=0., out=.45, k=.95): x, z, A, _ = sz(h); return (sd * (x + A * out + a), -A * .16, z + A * k * math.sqrt(max(.1, 1 - out * out)))
def lip(h, sd, x=.05, z=-.20): return (sd * x, -h.td / 2 - .20, h.torso + h.head[2] * z)
def cheek(h, sd): return (sd * (h.head[0] * .5 + .13), -h.td / 2 - .06, h.torso + h.head[2] * .10)
def belt(h, sd, z=.45): return (sd * .15, -h.td / 2 - .20, h.torso * z)
def act(h, t, k):
    """what somebody in the crowd is doing; everyone has an own rhythm"""
    i = h.seed; q = t + rnd(i) * 3; p = h.p; f = p['f']
    def face(**a): p['f'] = dict(a)
    if k == 'idle': face(lid=1., brow=.25, sm=1., mo=.05 + .12 * max(0, sin(q * 2.1))); p['twist'] = .07 * sin(q * 1.4)
    elif k == 'shh': face(lid=1., brow=.35, mo=.18 + .10 * max(0, sin(q * 5)), mw=.34, sm=0.); p['hr'] = lip(h, -1); p['lean'] = .07 + .03 * sin(q * 2.2); p['head'] = (.06, .14 * sin(q * 1.6), 0)
    elif k == 'hush': face(lid=.85, brow=.3, look=(.5, 0), mo=.12 + .30 * abs(sin(q * 7) * sin(q * 2.3)), mw=.6, sm=.5); p['hl'] = (.33, -h.td / 2 - .16, h.torso + h.head[2] * .06); p['lean'] = .08; p['head'] = (.05, .22 * sin(q * 1.1), .08)
    elif k == 'gig': b = abs(sin(q * 9)); face(arc=1., brow=.4, mo=.12 + .2 * b, sm=1., blush=1.); p['hr'], p['hl'] = lip(h, -1, .03, .0), lip(h, 1, .03, .0); p['shr'] = .03 * b; p['sq'] *= 1 - .018 * b; p['head'] = (.10 + .05 * b, 0, .10 * sin(q * 3)); p['lean'] = .06
    elif k == 'gasp': face(lid=1.15, brow=.6, mo=.62 + .12 * sin(q * 6), mw=.72, sm=0., pup=.8); p['hr'], p['hl'] = cheek(h, -1), cheek(h, 1); p['lean'] = -.05
    elif k == 'cover': face(lid=1.13, brow=.55, mo=.1, mw=.5, sm=.2, pup=.85); p['hr'], p['hl'] = lip(h, -1, .03, .0), lip(h, 1, .03, .0); p['head'] = (-.06, .08 * sin(q * 1.9), 0)
    elif k == 'look': face(lid=1.1, brow=.5, look=(.1 * sin(q), .7), mo=.18 + .1 * sin(q * 2), mw=.6, sm=.2); p['head'] = (-.30 + .03 * sin(q * 1.7), .10 * sin(q * .9), 0); p['lean'] = -.05; (rnd(i + 2) > .5) and p.update(hr=lip(h, -1, .15, -.10))
    elif k == 'wave': face(arc=float(sin(q * .9) > .3), lid=1., brow=.4, mo=.45 + .15 * sin(q * 3), sm=.9); p['hl'] = up(h, 1, .10 * sin(q * 10)); p['roll'] = .05 * sin(q * 5); p['lean'] = -.03
    elif k == 'cheer': b = abs(sin(q * 5.2)); face(arc=1., brow=.5, mo=.6 + .15 * b, sm=.9); p['hl'], p['hr'] = up(h, 1, .10 * sin(q * 10.4)), up(h, -1, .10 * sin(q * 10.4 + 1)); p['pos'] = (*p['pos'][:2], p['pos'][2] + .11 * b); p['sq'] *= 1 + .03 * b
    elif k == 'fin': face(lid=1., arc=float(rnd(i) > .6), brow=.4, mo=.12, sm=1.); p['fin'] = 1.; p['hl'], p['hr'] = (sz(h)[0] + .10, -.30, h.torso + .18 + .03 * sin(q * 4)), (-sz(h)[0] - .10, -.30, h.torso + .18 + .03 * sin(q * 4 + 1)); p['roll'] = .05 * sin(q * 3.1)
    elif k == 'sing': face(lid=.9, arc=float(rnd(i + 5) > .5), brow=.4 + .15 * sin(t * 5.2), mo=.10 + .55 * max(0, sin(t * 5.2 + rnd(i) * .6)), mw=.75, sm=.3); p['hr'], p['hl'] = belt(h, -1), belt(h, 1); p['roll'] = .08 * sin(t * 2.6); p['head'] = (-.05, 0, .07 * sin(t * 2.6 + .4))
    elif k == 'nod': face(lid=1., brow=.35, mo=.05, sm=1.); p['head'] = (.13 * sin(q * 5.5), 0, 0)
    elif k == 'ask': face(lid=1.05, brow=.45, look=(0, .5), mo=.15 + .25 * abs(sin(q * 4.1) * sin(q * 1.7)), mw=.8, sm=.5); p['hr'], p['hl'] = (-sz(h)[0] - .05, -.36, h.torso * .72 + .05 * sin(q * 3)), (sz(h)[0] + .05, -.36, h.torso * .72 + .05 * sin(q * 3 + .7)); p['head'] = (-.22, .1 * sin(q), 0)
    elif k == 'sway': face(lid=1., arc=1., brow=.4, mo=.3 + .2 * abs(sin(q * 4)), sm=.9); p['roll'] = .12 * sin(t * 2.4)
    elif k == 'sleep': face(lid=.05, sm=.5); p['head'] = (.2, 0, .1)
def ppl(s, t, L):
    """(name, (x, y, z), yaw, what) stands there; (name, from, to, style, t0) walks"""
    for q in L:
        h = s.c[q[0]]; kid = q[0] in ('bob', 'pony') and len(q) > 5; (kid and h.p.update(k=q[5]))
        if isinstance(q[2], tuple): path(h, t, q[1], q[2], q[3], q[4]); h.p['f'] = dict(lid=1., brow=.3, mo=.16 + .08 * sin(t * 6 + h.seed), mw=.4, sm=.3, look=(.35 * sin(t * 1.3 + h.seed), 0)) if q[3] == 'tip' else dict(GLAD, mo=.15)
        else: h.p.update(pos=tuple(q[1]), yaw=q[2] + .05 * sin(t * .9 + h.seed)); act(h, t, q[3])
def sit(h, x, y, z, yaw=pi): h.p.update(pos=(x, y, z - h.leg * h.p.get('k', 1.)), yaw=yaw, legs=(-1.42, -1.42))
N_ = lambda L: [q[0] for q in L]
def sneak(h, t, x, y, t0=0.): return path(h, t, x, y, 'tip', t0)
AL_ = lambda x0, z=0.: (lambda x, y, dz=0.: (x0 + x, y, z + dz))
A0, A4, A5, A9, AG, AP, AY, A7 = (AL_(x) for x in (X0, X4, X5, X9, XG, XP, XY, X1)); AD = lambda x, y, z=0.: (pl.DK.x + x, pl.DK.y + y, pl.DK.z + z); AH = lambda s, x, y, z=0., b=0.: tuple(W(s, SH.x + x, SH.y + y, SH.z + z) + Vector((0, 0, b)))
def lanegiant(s, **k): s.g2.place((X4 + 5, 50, -21), 0, **k)
# 1-7: the giant, the rule, the eye
def face(s, t, L, a=(0, -15, 12.), b=(0, -9, 12.6), lens=24): s.shot((X0 + a[0], a[1], a[2]), (X0, 38, 14.3), lens, (X0 + b[0], b[1], b[2]), (X0, 38, 14.3), t, L, 0., False)
VC = lambda *d: tuple(va.CAM['pos'] + Vector(d))
@shot
def s1(s, L, w):
    s.use('vista', 'milo'); m = s.c['milo']
    def f(t): breathe(s, t, 1.2, .40); m.p.update(WAVE, hl=wv(t, .13), f=dict(lid=1.06, brow=.4, sm=.9, mo=.18 + .55 * VO(s, t))); sky_(s, t, L, (0, 0, 0), (.04, .55, -.16))
    return f
@shot
def s2(s, L, w):
    s.use('vista')
    def f(t): breathe(s, t + 2, 1.2, .40); s.shot(VC(-9, 26, -13), VC(-22, 72, -22), 22, VC(-1, 30, -12), VC(-13, 74, -21), t, L)
    return f
@shot
def s3(s, L, w):
    P = [('baker', AD(-1.9, 1.5), AD(3, .9), 'tip', -1.2), ('kid2', AD(2.6, .7), AD(-3, 1.1), 'tip', -1.0), ('nia', AD(3.4, 1.5), AD(-3, 1.9), 'tip', -.9), ('otto', AD(-3.0, 2.0), AD(3, 1.8), 'tip', -.5), ('boy', AD(1.25, 1.2), -.5, 'shh')]; s.use('deck', 'milo', *N_(P)); m = s.c['milo']
    def f(t): breathe(s, t, .5); ppl(s, t, P); m.p.update(pos=AD(-.1, -.5), yaw=.04, lean=.10, head=(.05, .08 * sin(t * 3), .03), hr=lip(m, -1, .04), f=dict(SHH, lid=1.05, mo=.10 + .5 * VO(s, t), mw=.5)); cm(s, t, L, AD(0, -.5), .46, .58, .12, .02, 1.55, 1.5, 1.08, 1.12)
    return f
@shot
def s4(s, L, w):
    P = [('kid1', AD(2.2, .7), AD(1.15, .8), 'tip', -.3), ('kid2', AD(3.2, .8), AD(2.0, .9), 'tip', -.3), ('mail', AD(1.75, 1.3), -.35, 'shh'), ('bob', AD(-1.75, 1.35), .4, 'shh')]; s.use('deck', 'rules', *N_(P)); s.p['rules'].root.matrix_basis = T(*AD(0, 2.2, .45)) @ Sc(1.12, 1.12, 1.12)
    def f(t): breathe(s, t, .5); ppl(s, t, P); s.shot(AD(-.55, -3.5, 2.1), AD(-.05, 2.2, 1.55), 20, AD(.35, -3.2, 2.1), AD(.05, 2.2, 1.62), t, L)
    return f
@shot
def s5(s, L, w):
    P = [('otto', AD(-1.9, 1.8), .4, 'shh'), ('boy', AD(2.0, 1.5), -.4, 'gig'), ('nia', AD(2.4, .5), -.6, 'gig'), ('teach', AD(-1.35, 2.3), .2, 'hush')]; s.use('deck', 'milo', 'kbeard', *N_(P)); m, b = s.c['milo'], s.c['kbeard']; c, n = w('W1', 2), w('W1', 3)
    def f(t):
        breathe(s, t, .5); ppl(s, t, P); k = ss(t, c - .1, c + .2); tr = n - .25; q = t - tr      # the bearded man trips over his own sock and balances on his toes
        if q < 0: path(b, t, AD(-2.6, .75), AD(1.1, .75), 'tip', -.4); b.p['f'] = dict(SHH)
        else: a = math.exp(-1.6 * q); b.p.update(pos=AD(-2.6 + .43 * (tr + .4) * 1.28, .75, .05 * min(1, q * 8)), yaw=pi / 2 - 1.1 * ss(q, .2, .6), lean=.50 * a * ss(q, 0, .12) * cos(q * 7), roll=.30 * a * sin(q * 9), legs=(-.55 * a, .5 * a), f=dict(WOW, mo=.6 * a + .05) if q < .9 else dict(SHH), hr=up(b, -1, .1 * sin(q * 20), .85, .5), hl=up(b, 1, .1 * sin(q * 20 + 1), .85, .5))
        m.p.update(pos=AD(.35, -.7), yaw=.1 - .1 * k, twist=0., head=(-.02, .0, .16 * k * (t < n + 1)), f=dict(lid=1., brow=.6, mo=.5 * VO(s, t), sm=.9) if t < c else dict(lid=.72, brow=.45, bang=-.28, look=(.5 * (c + .5 < t < n), .1), mo=.06 + .5 * VO(s, t), mw=.9, sm=.3 if t < n + .6 else .9), shr=.08 * k * (t < n + .9))
        if t > c and t < n + 1.1: m.p.update(hr=(-.62, -.34, .40), hl=(.62, -.34, .40))      # shrug
        cm(s, t, L, AD(.1, -.7), .50, .60, -.10, .04, 1.45, 1.42, 1.08, 1.12)
    return f
def lidcam(s, t, L, a=(-3, 6, 14.9), b=(-4.6, 12, 15.7)): s.shot((X0 + a[0], a[1], a[2]), (X0 - 6, 38, 16.2), 30, (X0 + b[0], b[1], b[2]), (X0 - 6, 38, 16.3), t, L)
@shot
def s6(s, L, w):
    s.use('street'); g = s.g2; la = g.eyes[-1][2]; M0 = [o.matrix_basis.copy() for o in la]
    def f(t):
        near(s, t, .4 * sin(t * 2.5)); tw = max(0, sin(t * 21)) * (ss(t, .25, .4) - ss(t, .62, .72) + ss(t, .85, .95)); g.eye(-1, 0); L0, lo = g.eyes[-1][:2]; lo.matrix_basis = lo.matrix_basis @ T(0, 0, .09 * tw) @ Sc(1, 1, 1 - .05 * tw); [setattr(o, 'matrix_basis', T(0, 0, .30 * tw) @ M) for o, M in zip(la, M0)]; lidcam(s, t, L)
    return f
@shot
def s7(s, L, w):
    P = [('baker', AD(-1.75, .9), pi - .25, 'look'), ('boy', AD(2.0, .7), pi + .3, 'look'), ('nia', AD(1.25, 1.5), pi + .1, 'look'), ('otto', AD(-.9, 1.9), pi, 'look')]; s.use('deck', 'milo', *N_(P)); m = s.c['milo']; o = w('03', 3) - .05; W_ = s.g
    def f(t):
        breathe(s, t, .4); ppl(s, t, P); k = .55 * ss(t, o, o + .3) + .45 * back((t - o - .45) / .35, 1.4) * (t > o + .45); W_.eye(-1, k, (.1, -.4)); m.p.update(pos=AD(-.45, -.2), yaw=pi - .35 * (1 - ss(t, 0, .3)), head=(-.34, 0, 0), lean=-.10, hl=lip(m, 1, .12)); s.shot(AD(.25, -5.4, 2.35), AD(.2, 2, 2.35), 24, AD(.25, -4.4, 2.45), AD(.25, 2, 2.75), t, L)
    return f
# 8-12: home on the shoulder
def soupset(s): r, tb = s.p['soup'], s.p['table']; r.root.parent = tb.root.parent = None; return r, tb
@shot
def s8(s, L, w):
    s.use('home', 'milo', 'mom'); m, o = s.c['milo'], s.c['mom']; c = w('04', 2)
    def f(t):
        b = breathe(s, t, .35); on = path(m, t, AH(s, 1.0, -1.1), AH(s, .5, -2.9), 'walk', -.35, arms=False); m.p['pos'] = (*m.p['pos'][:2], m.p['pos'][2] + b); m.p['yaw'] = lerp(.25, m.p['yaw'], on) if on > .02 else .25; m.p.update(hl=up(m, 1, .10 * sin(t * 11)), f=dict(JOY if t < c else GLAD, mo=.15 + .6 * VO(s, t)))
        o.p.update(pos=AH(s, -2.5, .1, 0, b), yaw=2.6 + .15 * sin(t), hr=up(o, -1, .06 * sin(t * 5), .2, .9), hl=up(o, 1, .06 * sin(t * 5 + 1), .2, .9), f=GLAD); cm(s, t, L, AH(s, .3, -2.9, 0, b), .40, .50, .28, .18, 1.3, 1.3, 1.02, 1.08)
    return f
@shot
def s9(s, L, w):
    s.use('home', 'milo', 'kid1', 'mail', 'baby'); m = s.c['milo']; c = w('04', 7) - .05; P = [('kid1', 1.45, -5.0, pi - .5, 'cheer'), ('mail', -1.05, -4.0, pi - .2, 'wave'), ('baby', .95, -5.3, pi - .3, 'sway')]
    def f(t):
        b = breathe(s, t, .35); ppl(s, t, [(n, AH(s, x, y, 0, b), a, k) for n, x, y, a, k in P]); m.p.update(pos=AH(s, .3, -4.1, 0, b + jump(t - c, .22, .45)), yaw=-.35 + pi * 1.0, hl=(.72, -.30, .62) if t < c else up(m, 1, .1 * sin(t * 11)), hr=None if t < c else up(m, -1, .1 * sin(t * 11)), head=(-.05, .1, 0)); s.shot(AH(s, 1.5, -1.3, 2.3, b), AH(s, -2.0, -9, -.2), 17, AH(s, 1.3, -1.0, 2.6, b), AH(s, -2.6, -9, -.8), t, L)
    return f
@shot
def s10(s, L, w):
    s.use('vista'); u = w('05', 6) - .55
    def f(t): b = 7. * ss(t, u, u + .9) - 1.; s.v.breathe(b); s.shot(VC(15, 28, -16), VC(3, 78, -22), 20, VC(13, 31, -12.5), VC(3, 78, -17), t, L)
    return f
def soup(s, t, b, q):
    """table with a soup bowl in front of the house; q = time since the ground dropped"""
    r, tb = soupset(s); tb.at(AH(s, .2, -3.9, 0, b), .0); z = jump(q, .34, .62); r.at(AH(s, .2, -3.9, .74 + z, b), 0, 0, .18 * sin(q * 15) * (0 < q < .9)); r.liq.matrix_basis = T(0, 0, .12 + .05 * max(0, sin(q * 12)) * (q > 0))
    for i, o in enumerate(r.drop): a = i * 2.4; e = clamp(q - .10, 0, 9); zz = (2.6 + .8 * rnd(i)) * e - 4.9 * e * e; v = e > 0 and zz > -.72; o.matrix_basis = T((.05 + .55 * e) * cos(a), (.05 + .5 * e) * sin(a), .16 + zz) @ R('X', e * 6) @ Sc(*[1.15 if v else .001] * 3)
@shot
def s11(s, L, w):
    s.use('home', 'milo', 'mom', 'kid1', 'table', 'soup'); m = s.c['milo']; d = w('05', 15) - .35
    def f(t):
        g = ss(t, d, d + .45); b = 1.5 * (1 - g); s.v.breathe(b); q = t - d - .05; soup(s, t, b, q); ppl(s, t, [('mom', AH(s, -1.55, -2.4, jump(q, .16, .42), b), .5, 'gasp' if q > 0 else 'idle'), ('kid1', AH(s, 2.2, -2.5, jump(q, .22, .46), b), -.3, 'cheer' if q > 0 else 'idle')]); m.p.update(pos=AH(s, .2, -3.1, jump(q, .2, .5), b), sq=squash(q, .5, .09), yaw=0, f=dict(WOW, look=(0, -.1), mo=.7) if q > 0 else dict(GLAD, mo=.1 + .6 * VO(s, t)), hr=(-.40, -.44, .36 + 1. * jump(q - .05, .22, .6)), hl=(.40, -.44, .36 + 1. * jump(q - .05, .22, .6))); cm(s, t, L, AH(s, .2, -3.3, 0, b), .40, .50, -.22, -.08, 1.75, 1.6, .98, 1.05)
    return f
@shot
def s12(s, L, w):
    s.use('home', 'milo', 'drop', 'table', 'soup'); m = s.c['milo']; h = w('05', 16) + .15; H2 = s.p['drop']; H2.root.parent = m.hd
    def f(t):
        b = breathe(s, t, .2); soup(s, t, b, 9); q = t - h; z = m.head[2]; y = -m.head[1] / 2
        m.p.update(pos=AH(s, .2, -3.1, 0, b), yaw=.03, head=(-.22 if q < 0 else .03, 0, .10 * ss(q, .5, .8)), f=dict(lid=1.1, brow=.5, look=(0, .9), mo=.25, mw=.6, sm=0) if q < 0 else dict(lid=1.12, brow=.3, pup=.8, look=(0, -.55), mo=.05, mw=.6, sm=-.2) if q < .45 else dict(lid=.55, tilt=-.1, brow=-.1, bang=.2, look=(0, -.3), mo=.04 + .5 * VO(s, t), mw=.7, sm=-.6), sq=1 - .05 * math.exp(-((q - .03) / .05) ** 2)); s.cross = q > 0
        H2.root.matrix_basis = T(0, y - .03, z * .36 + (max(0, -q) * 2.6 if q < 0 else -.030 * ss(q, .6, 1.5))) @ R('X', pi / 2 * 0) @ Sc(.72, .55, (.9 if q < 0 else .56 + .1 * sin(q * 18) * math.exp(-4 * q))) if q < .55 else Sc(0, 0, 0)
        cm(s, t, L, AH(s, .2, -3.1, 0, b), .92, 1.10, .05, -.02, 1.32, 1.34, 1.22, 1.27)
    return f
# 13-19: the quiet town
@shot
def s13(s, L, w):
    R_ = [('teach', -.2), ('kid1', .75), ('kid2', 1.45), ('boy', 2.1), ('milo', 2.95), ('mail', 4.1)]; B_ = [('bob', A4(1.2, 1.3), A4(1.0, -6), 'tip', -.4), ('pony', A4(-1.1, 2.6), A4(-.9, -6), 'tip', -.2), ('mom', A4(.9, 4.6), A4(.6, -6), 'tip', 0.)]; s.use('lane', *N_(R_), *N_(B_)); lanegiant(s); both(s, 0)
    def f(t):
        ppl(s, t, B_)
        for n, d in R_: h = s.c[n]; path(h, t, A4(2.3 - d, -3.4 + .08 * d), A4(9, -3.5), 'tip', -.4, v=.85); h.p['yaw'] -= .55; h.p['f'] = dict(SHH, look=(.4 * sin(t * 2 + d), 0), mo=.15 + .1 * sin(t * 6 + d)) if n != 'milo' else dict(SLY, look=(.3, 0), mo=.4 * VO(s, t)); (int(d * 7) % 2 == 0) and h.p.update(hr=lip(h, -1))
        x = -1.1 + .85 * t; s.shot(A4(x + 1.3, -9.3, 1.5), A4(x + 1.0, -2, 1.5), 22, None, None, t, L)
    return f
@shot
def s14(s, L, w):
    s.use('yard', 'milo', 'mom', 'boy', 'otto'); m, o = s.c['milo'], s.c['mom']; c = w('06', 7) + .15; S0 = m.sok[:5]      # one sock is still being pulled on
    def f(t):
        k = ss(t, .15, c); p = AY(-1.15, 1.35); sit(m, p[0] + .0, p[1] - .12, .52, .0); m.p.update(legs=(-1.35 - .10 * sin(t * 8) * (t < c), -1.30), lean=-.10, head=(.20, .15, 0), f=dict(SLY, look=(-.3, -.6), mo=.1 + .5 * VO(s, t)) if t < c + .1 else dict(JOY), hr=(-.45, .05, .06), hl=(.45, .05, .06))
        for o_ in S0: o_.matrix_basis = o_.matrix_basis
        h = 1.15 * (1 - k); [setattr(x, 'matrix_basis', T(0, -.03 * h, -h * .30) @ M) for x, M in zip(S0, MS)]; o.p.update(pos=(p[0] - .62, p[1] - 1.55, 0), yaw=pi - .42, lean=.55, head=(-.25, 0, 0), legs=(.25, -.45), f=GLAD); F = m.M_root() @ T(-m.tw * .245, 0, m.leg) @ R('X', m.p['legs'][0]) @ Vector((0, -.10, -m.leg * .80 - .30 * h)); o.p.update(hr=('w', tuple(F + Vector((-.16, 0, 0)))), hl=('w', tuple(F + Vector((.16, 0, 0)))))
        ppl(s, t, [('otto', AY(4.2, 1.2), -.7, 'nod'), ('boy', AY(1.2, 2.0), -.5, 'gig')]); s.shot(AY(.30, -1.25, .75), AY(-1.22, .75, .60), 30, AY(1.0, -3.3, 1.5), AY(-.75, 1.0, .95), t, L)
    MS = [x.matrix_basis.copy() for x in S0]
    def done(): [setattr(x, 'matrix_basis', M) for x, M in zip(S0, MS)]
    s.undo = done; return f
SEAT = ((-1.85, -.58), (-1.22, -.58), (1.35, -.58), (1.98, -.58), (-2.05, -2.48), (-1.42, -2.48), (1.55, -2.48), (2.18, -2.48))
def pupils(s, N, k=1.):
    for n, (x, y) in zip(N, SEAT): h = s.c[n]; kk = .84 if n in ('bob', 'pony') else 1.; h.p['k'] = kk; sit(h, X9 + x, y, .41, pi)
@shot
def s15(s, L, w):
    N = ('kid1', 'boy', 'milo', 'kid2', 'nia', 'bob', 'pony', 'baby'); s.use('class', *N, 'teach'); s.town.c['classb'].hide_render = False; T_ = s.c['teach']; [setattr(o, 'hide_render', True) for o in pl.WHI]
    def f(t):
        pupils(s, N)
        for i, n in enumerate(N): h = s.c[n]; q = t - .45 - .10 * i; h.p.update(hl=(.16, -.44, h.torso * .55), hr=lip(h, -1) if q > 0 else (-.16, -.44, h.torso * .55), lean=.06, head=(-.06, .12 * sin(t * 1.7 + i), .05 * sin(t * 2 + i)), f=dict(SHH, mo=.30 * (q > .1) * (.5 + .5 * sin(t * 7 + i)), lid=1.05) if q > 0 else dict(GLAD, mo=.05))
        T_.p.update(pos=A9(-.05, -.35), yaw=pi - .1, hr=lip(T_, -1), lean=.10, head=(.08, 0, .05 * sin(t * 4)), f=dict(SHH)); s.shot(A9(-.9, 2.75, 2.25), A9(.75, -1.6, .85), 14, A9(-.55, 2.5, 2.1), A9(.85, -1.6, .85), t, L)
    return f
@shot
def s16(s, L, w):
    N = ('milo', 'baby', 'boy', 'kid2', 'nia'); s.use('class', *N, 'teach'); T_ = s.c['teach']; XS = (-.79, -.45, -.20, .03, .29, .55, .80)
    def f(t):
        pupils(s, N); [s.c[n].p.update(head=(-.12 + .12 * max(0, sin(t * 6 + i)) * (t > .5), .1 * sin(t + i), 0), hl=(.16, -.44, .28), hr=(-.16, -.44, .28)) for i, n in enumerate(N)]; u = clamp((t - .05) / (L - .75)) * 7; n = int(u); [setattr(o, 'hide_render', i >= n + (u - n > .5)) for i, o in enumerate(pl.WHI)]; i = min(6, n); x = lerp(XS[i], XS[min(6, i + 1)], ss(u - n, .6, 1.)) if u < 7 else XS[6]
        T_.p.update(pos=A9(-2.25 + x + .55, 2.62), yaw=pi - .55 if u < 7 else -.3, hl=None, hr=None, f=GLAD); q = (X9 - 2.25 + x, 3.28, 2.05 + .17 * sin(u * 2 * pi) * (u < 7)); T_.p.update(**({'hl': ('w', q)} if u < 7 else {'hr': lip(T_, -1), 'f': SHH})); s.shot(A9(-.9, -2.3, 2.15), A9(-1.78, 3.3, 1.95), 23, A9(-1.0, -1.6, 2.1), A9(-1.80, 3.3, 1.95), t, L)
    return f
@shot
def s17(s, L, w):
    R_ = [('kid1', A4(-1.9, 3.0), A4(.9, -6), 'tip', -.3), ('kid2', A4(-2.3, 4.2), A4(.7, -6), 'tip', -.5), ('boy', A4(-2.6, 5.4), A4(.5, -6), 'tip', -.2), ('nia', A4(-1.2, 1.9), A4(1.3, -6), 'tip', -.1)]; s.use('lane', 'bell', 'crank', 'teach', *N_(R_)); lanegiant(s); both(s, 0); r = s.p['bell']; o = s.c['crank']; r.at(A4(-.75, -.6), 0.)
    def f(t):
        a = .16 * sin(t * 2 * pi * .9); r.ring(a); ppl(s, t, R_ + [('teach', A4(1.5, 2.2), -.6, 'shh')]); g = r.root.matrix_basis @ T(.72, 0, 2.38) @ R('Y', a) @ Vector((.02, -.05, -1.15)); o.p.update(pos=A4(.68, -.35), yaw=-.75, lean=.05, hr=('w', tuple(g)), hl=lip(o, 1), f=dict(SHH, look=(-.3, .6), lid=.9), head=(-.10, .2, 0)); k = ss(t, .8, L); s.shot(A4(-.5, -3.3, 2.05), A4(-.02, -.5, 1.98), 26, A4(-.1, -5.2, 1.75), A4(.05, -.3, 1.62), t - .7, L - .7)
    return f
def busrun(s, t, x0, v=1.45, y=-3.4, amp=1.):
    """the tiptoeing bus with everybody in it; returns its x"""
    r = s.p['bus']; x = x0 + v * t; r.at(A4(x, y)); r.step(t, amp); U = r.root.matrix_basis @ r.up.matrix_basis
    for n, dx, dy in (('mail', 1.75, 0.), ('kid1', .5, -.22), ('mayor', -.1, .35), ('bob', -.72, -.20), ('baker', -1.35, .35), ('nia', -1.90, -.22)):
        if n in s.on: h = s.c[n]; h.p.update(pos=tuple(U @ Vector((dx, dy, .63 + (.35 if n in ('kid1', 'nia') else 0)))), yaw=(pi / 2 - .35) if n == 'mail' else .35 + .2 * sin(t + dx), roll=.07 * sin(t * 2 * pi * 1.25 + dx), head=(0, .15 * sin(t * 1.5 + dx), .05 * sin(t * 5 + dx)), f=dict(SHH) if n in ('mail', 'bob') else dict(GLAD, mo=.1)); n == 'mail' and h.p.update(hr=(-.18, -.42, h.torso * .75), hl=(.18, -.42, h.torso * .75))
    return X4 + x
@shot
def s18(s, L, w):
    P = [('otto', A4(1.9, -5.5), pi + .75, 'wave'), ('kid2', A4(1.15, -5.8), pi + .6, 'wave'), ('mom', A4(2.6, -5.2), pi + .9, 'wave')]; s.use('lane', 'bus', 'mail', 'kid1', 'mayor', 'bob', 'baker', 'nia', *N_(P)); lanegiant(s); both(s, 0); [s.c[n].socks(False) for n in ('mail', 'kid1', 'mayor', 'bob', 'baker', 'nia')]
    def f(t): x = busrun(s, t, -3.2, 1.25) - X4; ppl(s, t, P); s.shot(A4(x * .55 - .3, -12.2, 1.2), A4(x * .8 + .3, -3, 1.45), 24, None, None, t, L)
    return f
@shot
def s19(s, L, w):
    s.use('lane', 'bus', 'mail', 'kid1', 'nia'); lanegiant(s); both(s, 0); [s.c[n].socks(False) for n in ('mail', 'kid1', 'nia')]
    def f(t): x = busrun(s, t + .2, -2.6, 1.05) - X4; s.shot(A4(x + 2.6, -8.6, .75), A4(x + 1.5, -4.0, .55), 27, A4(x + 2.3, -7.8, .6), A4(x + 1.5, -4.0, .5), t, L)
    return f
# 20-23: the quiet birthday
GUEST = [('baker', (-1.75, 1.35), .7), ('kid2', (-.95, 1.45), .3), ('boy', (.95, 1.45), -.3), ('mom', (1.7, 1.4), -.6), ('otto', (-2.35, .2), .9), ('pony', (2.35, .3), -.9), ('bob', (-1.3, 2.25), .2), ('nia', (1.35, 2.2), -.2), ('mayor', (-2.9, 1.9), .6), ('teach', (2.9, 1.8), -.6)]
def kiddo(s, t, **k): h = s.c['kid1']; h.p.update(pos=AG(0, 1.42, .30), yaw=.05 * sin(t)); h.p.update(**k); return h
def cake(s, k, t, bend=0.): s.p['cake'].at(AG(0, .50, .77), 1.55); s.p['cake'].lit(k, t, bend)
def guests(s, t, k, n=10, skip=()): ppl(s, t, [(a, AG(*b), y, k if isinstance(k, str) else k[i % len(k)]) for i, (a, b, y) in enumerate(GUEST[:n]) if a not in skip])
@shot
def s20(s, L, w):
    s.use('garden', 'kid1', 'cake', *N_(GUEST))
    def f(t): cake(s, 9, t); guests(s, t, 'sing'); kiddo(s, t, f=dict(GLAD, arc=1.), roll=.06 * sin(t * 2.6), hr=(-.2, -.35, .35), hl=(.2, -.35, .35)); s.shot(AG(-.8, -6.6, 2.3), AG(0, 1.2, 2.10), 20, AG(.2, -5.0, 2.1), AG(0, 1.2, 2.05), t, L)
    return f
@shot
def s21(s, L, w):
    s.use('garden', 'kid1', 'cake', 'kid2', 'boy', 'mom', 'baker')
    def f(t):
        n = 9 - 9 * ss(t, .55, L - .35); bl = .4 + .1 * sin(t * 14); cake(s, n, t, .25 * (t > .5)); guests(s, t, 'shh', 4); k = kiddo(s, t, lean=.16 + .05 * ss(t, .3, .6), head=(.10, .22 * sin(t * 3.2), 0), f=dict(lid=.75, brow=.35, look=(.5 * sin(t * 3.2), -.4), mo=.22, mw=.28, sm=0., puff=.9), hr=(-.16, -.40, .22), hl=(.16, -.40, .22)); s.shot(AG(.45, -1.75, 1.75), AG(.0, .9, 1.28), 26, AG(-.10, -1.35, 1.65), AG(0, .9, 1.33), t, L)
    return f
@shot
def s22(s, L, w):
    P = [('baby', AG(-4.7, 2.9), pi - .3, 'wave'), ('kid2', AG(-3.9, 2.7), pi - 2.6, 'wave'), ('nia', AG(-3.0, 2.8), pi + .2, 'wave'), ('boy', AG(-2.2, 2.3), .5, 'fin'), ('otto', AG(-4.5, 1.5), .6, 'fin'), ('teach', AG(-1.5, 3.5), .4, 'gig')]; s.use('garden', 'kid1', 'cake', *N_(P))
    def f(t): cake(s, 0, t); ppl(s, t, P); kiddo(s, t, f=JOY); k = ss(t, .35, L); s.shot(AG(-3.5, -1.6, 1.9), tuple(Vector(AG(-3.7, 4.4, 3.15)).lerp(Vector(AG(-3.4, 3.4, 1.55)), k)), 24, AG(-3.1, -3.0, 2.0), None, t, L)
    return f
@shot
def s23(s, L, w):
    s.use('garden', 'milo', 'kid1', 'cake', *[g[0] for g in GUEST[:8]]); m = s.c['milo']; c = w('N5', 7) - .05
    def f(t):
        cake(s, 0, t); guests(s, t, 'fin', 8); kiddo(s, t); act(s.c['kid1'], t, 'fin'); k = ss(t, c - .1, c + .15); z = .60 + .08 * k + .03 * sin(t * 4); m.p.update(pos=AG(-.1, -1.55), yaw=.04, fin=1., hl=(.50, -.34, z), hr=(-.50, -.34, z), roll=.05 * sin(t * 3.4), head=(0, 0, .07 * sin(t * 3.4 + .5)), f=dict(GLAD, arc=float(t > c + .45), brow=.5, mo=.08 + .55 * VO(s, t))); cm(s, t, L, AG(0, -1.55), .46, .62, .10, 0., 1.55, 1.5, 1.06, 1.14)
    return f
# 24-26: the mayor sneezes
def sneeze(s, t, t0, p, t1=-9.):
    m = s.c['mayor']; k = ss(t, t0 - .30, t0); sn = t0 <= t < t0 + .4; q = t - t0; z = 1.50; x, y = p; w_ = ss(q, .55, .95); a = ss(t, 0, t0 - .32); m.p.update(pos=(x, y, .07 * sn * abs(sin(q * 30))), lean=-.20 * a * (1 - k) + .30 * k * (1 - w_), f=dict(sqz=1., mo=.25 + .55 * a, mw=.7, sm=0., brow=.5) if q < .5 else dict(lid=.75, brow=.35, mo=.05, sm=.9, blush=1.), sq=1 - .05 * math.exp(-((q - .05) / .06) ** 2)); yy = y + lerp(-.80, -.55, k); zz = z - .30 - .50 * (1 - k) - .42 * w_; e = .12 * sn * sin(q * 40)
    M = R('Z', 0.); s.p['pil'].at((x, yy, zz), 0, 0, .05 * sin(t * 5), .74 + e * .5); s.p['pil2'].at((x, yy - .22, zz - .03), 0, 0, -.04, (.84 + e * .4) * (popk(t, t1) if t1 > -5 else 1) + .001); m.p.update(hr=('w', (x - .50, yy - .05, zz + .02)), hl=('w', (x + .50, yy - .05, zz + .02)))
    for i, o in enumerate(s.p['feather'].o): a = i * 2.4; e = max(0, q); R_ = 1.5 * (1 - math.exp(-3.2 * e)) * (.45 + rnd(i)); o.matrix_basis = T(x + R_ * cos(a) + .12 * sin(e * 3 + i), yy - .1 + .5 * R_ * sin(a), zz + .25 + 1.1 * (1 - math.exp(-4 * e)) * rnd(i + 3) - .22 * e + .06 * sin(e * 4 + i)) @ R('Y', e * 2.2 + i) @ R('X', .6 * sin(e * 3 + i)) @ Sc(*[1.5 if q > 0 else .001] * 3)
@shot
def s24(s, L, w):
    P = [('crank', (1.15, .5), (2.7, 1.3)), ('pony', (-1.2, .9), (-2.5, 1.7)), ('beard', (1.5, 1.6), (3.0, 2.4)), ('kid2', (.75, 1.3), (1.5, 3.2)), ('mom', (-.8, 1.9), (-1.7, 3.4)), ('kid1', (-1.45, -.1), (-2.7, .5)), ('otto', (.1, 2.2), (.2, 4.0))]; s.use('plaza', 'mayor', 'pil', 'pil2', 'feather', 'dog', *N_(P)); s.p['dog'].root.matrix_basis = T(*A5(1.6, -1.1)) @ R('Z', -.6) @ Sc(.8, .8, .8)
    def f(t):
        for i, (n, a, b) in enumerate(P): h = s.c[n]; path(h, t, A5(*a), A5(*b), 'tip', .12 * (i % 4)); h.p['yaw'] += pi; h.p['f'] = dict(lid=1.1, brow=.5, mo=.3, mw=.6, look=(-.3 if a[0] > 0 else .3, 0))      # they back away, eyes on him
        sneeze(s, t, L + .25, (X5, -.5), .35); s.shot(A5(-.9, -5.6, 1.9), A5(0, .5, 1.55), 22, A5(-.3, -4.4, 1.7), A5(0, .5, 1.5), t, L)
    return f
@shot
def s25(s, L, w):
    P = [('kid2', A5(-.95, .35), .6, 'gig'), ('kid1', A5(1.0, .3), -.6, 'shh'), ('beard', A5(2.3, 1.6), A5(-3, 1.5), 'tip', -.3)]; s.use('plaza', 'poster', *N_(P)); s.p['poster'].root.matrix_basis = T(*A5(0, 1.25, .62)) @ Sc(1.1, 1.1, 1.1); s.p['dog'].show(False)
    def f(t): ppl(s, t, P); s.shot(A5(-.35, -3.0, 2.0), A5(0, 1.2, 1.55), 22, A5(.15, -2.7, 2.1), A5(0, 1.2, 1.68), t, L)
    return f
@shot
def s26(s, L, w):
    P = [('crank', A5(1.7, .9), -.6, 'gig'), ('pony', A5(-1.7, 1.0), .6, 'gig'), ('beard', A5(1.0, 1.9), -.3, 'gig'), ('kid2', A5(-1.0, .5), .5, 'gig'), ('mom', A5(-.7, 2.0), .2, 'gig'), ('kid1', A5(1.25, -.1), -.7, 'gig')]; s.use('plaza', 'mayor', 'pil', 'pil2', 'feather', *N_(P))
    def f(t): ppl(s, t, P); sneeze(s, t, .22, (X5, -.5)); s.shot(A5(.15, -3.5, 1.85), A5(0, -.3, 1.55), 24, A5(-.1, -5.0, 2.0), A5(0, 0, 1.52), t, L, .05 * (.2 < t < .5))
    return f
# 27-30: hiccups on the slide
def hic(h, q, H=.3, d=.42):
    """one hiccup at q = 0: squash, hop, eyes wide, cheeks"""
    hot = -.04 < q < .30; h.p['pos'] = (*h.p['pos'][:2], h.p['pos'][2] + jump(q, H, d)); h.p['sq'] = squash(q, d, .11); hot and h.p.update(f=dict(HICC, mo=.5), hr=(-.58, -.20, .34), hl=(.58, -.20, .34)); return hot
PK = [('kid1', (-3.0, .9), .9), ('boy', (.5, 1.2), -.6), ('nia', (-3.2, -1.0), 1.1), ('kid2', (.9, -.3), -.9), ('mail', (-2.6, 2.6), .6), ('bob', (.35, 2.6), -.3), ('mom', (2.6, .7), -1.0), ('baby', (-2.55, -1.7), 1.1)]
def kids(s, t, k, n=8, **q): ppl(s, t, [(a, AP(*b), y + q.get('dy', 0), k if isinstance(k, str) else k[i % len(k)]) for i, (a, b, y) in enumerate(PK[:n])])
def swings(t, a=.35): [setattr(e, 'matrix_basis', M @ R('X', a * sin(t * 2.6 + i * 1.3))) for i, (e, M) in enumerate(pl.SWG)]
@shot
def s27(s, L, w):
    N = [q[0] for q in PK[:7]]; s.use('play', 'milo', *N); m = s.c['milo']; H1 = w('08', 5) + .05; s.g2.place((XP + 7, 50, -21), 0); both(s, 0); P = (XP - 1.2, 2.85, 2.06)
    def f(t):
        swings(t); q = t - H1; kids(s, t, 'idle' if q < .12 else 'look', 7); m.p.update(pos=P, yaw=.10, hl=up(m, 1, .1 * sin(t * 10)) if q < -.1 else None, f=dict(GLAD, mo=.1 + .6 * VO(s, t)) if q < .3 else dict(WOW, look=(0, -.5), mo=.3, mw=.5)); hic(m, q, .30); q > .3 and m.p.update(hr=lip(m, -1, .08), hl=(.2, -.34, .25)); s.shot(AP(-.3, -2.9, 2.15), AP(-1.1, 2.8, 2.72), 26, AP(-.6, -2.1, 2.3), AP(-1.15, 2.8, 2.80), t, L)
    return f
@shot
def s28(s, L, w):
    N = [q[0] for q in PK[:6]]; s.use('play', 'milo', *N); m = s.c['milo']; H1 = w('08', 9) - .02; go = .10; s.g2.place((XP + 7, 50, -21), 0); both(s, 0)
    def f(t):
        swings(t); u = clamp((t - go) / (H1 - go)); u = u * u * (3 - 2 * u) * .35 + .65 * u ** 1.5; p, a = chute_(u); q = t - H1; kids(s, t, 'look' if q < .1 else 'gasp', 6, dy=0); m.p.update(pos=(XP + p.x, p.y, p.z - m.leg + .20), yaw=0, legs=(-1.32, -1.38), lean=-.25 - a * .5, hr=up(m, -1, .1 * sin(t * 13), .7), hl=up(m, 1, .1 * sin(t * 13 + 1), .7), f=dict(JOY, mo=.7)) if q < 0 else m.p.update(pos=(XP + p.x, p.y - .30 * ss(q, 0, .4), 0), yaw=0, f=dict(WOW))
        q >= 0 and hic(m, q + .0, .55, .5); y = p.y; s.shot(AP(-.2, y - 3.9, 1.1 + p.z * .55), AP(-1.15, y, .55 + p.z * .92), 24, None, None, t, L, .03 * (0 < q < .25))
    return f
chute_ = p2.chute
@shot
def s29(s, L, w):
    N = [q[0] for q in PK[:5]]; s.use('play', 'milo', *N); m = s.c['milo']; s.g2.place((XP + 7, 50, -21), 0); both(s, 0)
    def f(t): swings(t); kids(s, t, 'hush', 5); k = ss(t, .15, L); j = .010 * sin(t * 46) * k; m.p.update(pos=AP(-1.2, -1.5), yaw=.03, hr=lip(m, -1, .02, .05), hl=lip(m, 1, .02, .05), shr=.07 * k, sq=1 + .05 * k, roll=j, f=dict(lid=1.0 + .12 * k, brow=.1 + .4 * k, bang=-.25 * k, look=(.35 * sin(t * 7), 0), puff=1.25 * k, sweat=float(t > .5), mo=0, mw=.5, sm=0)); cm(s, t, L, AP(-1.2, -1.5), .74, .98, .06, -.02, 1.45, 1.4, 1.10, 1.20)
    return f
@shot
def s30(s, L, w):
    N = [q[0] for q in PK]; s.use('play', 'milo', *N); m = s.c['milo']; H1 = w('N6', 6) - .02; s.g2.place((XP + 7, 50, -21), 0); both(s, 0); lk = H1 + 1.15
    def f(t):
        q = t - H1; swings(t, .35 + .35 * (q > 0)); [hic(s.c[n], q - .12, .10, .3) if 0 else None for n in ()]; kids(s, t, 'gasp' if q < 1.0 else 'look', 8, dy=0); [s.c[n].p.update(yaw=s.c[n].p['yaw'] if q < 1. else pi - .28 + .1 * sin(i)) for i, n in enumerate(N)]
        m.p.update(pos=AP(-1.2, -1.5), yaw=.03 if q < 1.05 else -.35, f=dict(WOW, sweat=1.) if q < 1.05 else dict(lid=1.1, brow=.5, bang=-.3, look=(.6, .5), mo=.06 + .4 * VO(s, t), mw=.6, sm=-.1, sweat=1.)); hic(m, q, 1.05, .78) or (0 < q < .8 and m.p.update(hr=up(m, -1, .1 * sin(t * 20), .8), hl=up(m, 1, .1 * sin(t * 20), .8), legs=(.45, -.45))); q > 1.05 and m.p.update(hr=lip(m, -1, .15, -.08), hl=lip(m, 1, .15, -.08))
        k = ss(q, .75, 1.5); s.shot(tuple(Vector(AP(-1.2, -5.0, 1.5)).lerp(Vector(AP(-2.0, -8.8, 1.75)), k)), tuple(Vector(AP(-1.15, -1.4, 1.35)).lerp(Vector(AP(.3, 2, 2.35)), k)), 21, None, None, t, L, .05 * (0 < q < .3))
    return f
# 31-39: the eye and the market
MK = [('baker', (-2.6, .9), .7), ('kbeard', (1.3, .4), -.3), ('bob', (2.3, 1.2), -.6), ('nia', (-1.35, .7), .3), ('otto', (.45, 1.7), 0.), ('mom', (1.7, 2.3), -.2), ('kid1', (-.75, 2.1), .2), ('mail', (-1.9, 2.5), .4), ('crank', (3.0, -.3), -.9), ('pony', (-3.2, -.5), .9)]
def market(s, t, k, n=10, turn=0.): ppl(s, t, [(a, A0(*b), lerp(y, pi + .1 * sin(i * 2), turn), k if isinstance(k, str) else k[i % len(k)]) for i, (a, b, y) in enumerate(MK[:n])])
@shot
def s31(s, L, w):
    s.use('street', 'milo', *N_(MK[:9])); m = s.c['milo']; o = w('09', 3)
    def f(t):
        k = (.45 * ss(t, o, o + .35) + .55 * back((t - o - .55) / .35, 1.5) * (t > o + .55)) if t > o else 0; near(s, t); s.g2.eye(-1, k, (.1, -.3)); market(s, t, 'look', 9, 1.); m.p.update(pos=A0(-.5, -.9), yaw=pi - .25, head=(-.34, 0, 0), hr=lip(m, -1, .15, -.08), hl=lip(m, 1, .15, -.08), roll=.02 * sin(t * 30) * (t > o)); s.shot(A0(.3, -6.4, 1.2), A0(0, 1, 2.05), 18, A0(.0, -5.2, .9), A0(-.15, 1, 2.35), t, L, .03 * (o < t < o + .4))
    return f
def board_(s, d=0.): s.p['counter'].root.matrix_basis = T(*A0(0, 3.0, -.55)) @ R('Y', .012 * d) @ T(.02 * d, 0, 0) @ Sc(.92, .92, .92)
@shot
def s32(s, L, w):
    P = [('kid1', A0(-1.3, .6), pi - .3, 'look'), ('baker', A0(1.45, .9), pi + .3, 'look'), ('boy', A0(-.55, .2), pi, 'look')]; s.use('street', 'counter', *N_(P)); near(s, 0); s.g2.eye(-1, 1, (.1, -.4)); c = s.p['counter']
    def f(t): k = ss(t, L * .35, L); ppl(s, t, P); board_(s, sin(t * 47) * k); c.flip(.035 * k * max(0, sin(t * 31))); s.shot(A0(-.5, -3.6, 1.7), A0(0, 3, 1.72), 22, A0(-.1, -2.3, 1.9), A0(0, 3, 1.78), t, L)
    return f
@shot
def s33(s, L, w):
    P = [('kid1', (-1.6, .9), pi - .4), ('boy', (-.8, .4), pi), ('kbeard', (2.1, .6), pi + .5), ('mom', (-2.4, 1.6), pi - .7), ('otto', (2.5, 1.9), pi + .8)]; s.use('street', 'counter', 'baker', 'loaf', *N_(P)); b = s.c['baker']; c = s.p['counter']; z = w('N7', 12) - .05; tn = z + 1.0
    def f(t):
        near(s, t); s.g2.eye(-1, 1, (.1, -.4)); c.flip(clamp((t - z) / .55)); board_(s, sin(t * 47) * (t < z + .5)); q = t - z - .25; ppl(s, t, [(n, A0(*p), y if t < tn - .2 else -.10 * p[0], 'look' if t < tn - .2 else 'gasp') for n, p, y in P]); b.p.update(pos=A0(1.15, .1), yaw=pi + .3 if t < tn - .3 else -.15, f=dict(WOW, look=(0, -.4)), hr=(-.22, -.46, b.torso * .55 - .06 * (.28 < q < .4)), hl=(.22, -.46, b.torso * .55 - .06 * (.28 < q < .4))); M = b.M_root(); h = b.leg + b.torso * .62 + .10; zl = h + (.55 if q < 0 else max(0, .55 - 4.9 * q * q * 1.3)) - .05 * math.exp(-((q - .38) / .05) ** 2); pp = M @ Vector((0, -.50, zl)); s.p['loaf'].at(tuple(pp), b.p['yaw'], 0, .3 * (q > 0) * cos(q * 9) * math.exp(-2 * max(0, q)))
        k = ss(t, tn - .1, tn + .45); s.shot(tuple(Vector(A0(-.1, -2.3, 1.9)).lerp(Vector(A0(.2, -5.4, 1.9)), k)), tuple(Vector(A0(0, 3, 1.78)).lerp(Vector(A0(0, 2, 1.75)), k)), 23, None, None, t, L)
    return f
@shot
def s34(s, L, w):
    P = [('baker', (-1.9, .6), (-3.9, 2.9)), ('nia', (-1.0, 1.2), (-2.9, 3.6)), ('kid1', (-2.6, -.6), (-5.4, 1.2)), ('mail', (.2, 2.0), (-1.9, 4.0)), ('kbeard', (1.5, .3), (4.5, 2.7)), ('bob', (2.3, -.3), (5.6, 1.5)), ('mom', (1.4, 1.9), (3.6, 3.6)), ('otto', (.5, .9), (2.1, 4.1)), ('crank', (.2, -.4), (-4.3, 3.6))]; s.use('street', 'milo', *N_(P)); m = s.c['milo']
    def f(t):
        near(s, t); s.g2.eye(-1, 1, (.5 * sin(t * 2), -.5))
        for i, (n, a, b) in enumerate(P): h = s.c[n]; path(h, t, A0(*a), A0(*b), 'tip', -.15 - .1 * (i % 3), v=1.35); h.p['head'] = (-.18, .3 * sin(t * 2 + i), 0); h.p['f'] = dict(lid=1.12, brow=.55, mo=.35, mw=.5, sm=0, look=(0, .5))
        m.p.update(pos=A0(0, -1.3), yaw=.3 * sin(t * 2.2), f=dict(FEAR), hr=lip(m, -1, .15, -.08), hl=lip(m, 1, .15, -.08)); s.shot(A0(-2.0, -5.6, 2.0), A0(-.8, 1.5, 1.05), 21, A0(1.4, -5.6, 1.9), A0(.6, 1.5, 1.05), t, L)
    return f
@shot
def s35(s, L, w):
    s.use('vista')
    def f(t): breathe(s, t + 1, .8); s.g.eye(-1, 1., (-.6 * ss(t, 0, L), -.3)); s.shot(VC(-16, 34, -6), VC(1, 88, -12), 24, VC(-11, 40, -7), VC(0, 88, -12), t, L)
    return f
@shot
def s36(s, L, w):
    s.use('street'); l, r = w('10', 2) - .22, w('10', 5) - .22
    def f(t): x = lerp(0, -1., ss(t, l, l + .16)); x = lerp(x, 1., ss(t, r, r + .16)); near(s, t); s.g2.eye(-1, 1. - .9 * math.exp(-((t - r + .16) / .05) ** 2), (x, .05)); lidcam(s, t, L, (-4, 2, 14.5), (-5.6, 7, 15.6))
    return f
@shot
def s37(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; me = w('10', 8) - .10; bk = me + .55
    def f(t): near(s, t); s.g2.eye(-1, 1. + .12 * ss(t, me, me + .2), (lerp(1., .0, ss(t, me, me + .16)), lerp(.05, -.62, ss(t, me, me + .16)))); m.p.update(pos=A0(.28, -1.0), yaw=.05, head=(-.04, .12 * (t < me), 0), lean=-.04, hr=(-.40, -.20, .18), hl=(.40, -.20, .18), f=dict(lid=1.14 if t < bk or t > bk + .14 else .05, brow=.5, look=(-.2, .5) if t < me else (0, .1), mo=.04, mw=.5, sm=-.1, pup=.7)); s.shot(A0(.55, -3.9, 1.05), A0(-.15, 2, 1.95), 19, A0(.35, -3.4, 1.10), A0(-.10, 2, 2.0), t, L)
    return f
@shot
def s38(s, L, w):
    s.use('street', 'milo'); m = s.c['milo']; c = w('W2', 1) - .1
    def f(t): near(s, t); s.g2.eye(-1, 1., (0, -.6)); k = t > c; m.p.update(pos=A0(0, -1.0), yaw=.0, lean=.05 * k, head=(0, -.25 * (t < c), .12 * k), f=dict(lid=1.12, brow=.55, look=(-.6, .3) if t < c else (0, 0), mo=.05 + .55 * VO(s, t), mw=.6, sm=.1) if t < L - .55 else dict(lid=1.15, brow=.7, bang=-.2, mo=.0, mw=.5, sm=-.3), hr=(.02, -.30, .33 + .02 * sin(t * 13)) if k else None); cm(s, t, L, A0(0, -1.0), .62, .80, -.06, .02, 1.4, 1.38, 1.10, 1.17)
    return f
SCR = [('mayor', (-1.0, 1.4)), ('baker', (1.15, 1.3)), ('mom', (.1, 1.9)), ('teach', (-1.75, .3)), ('kbeard', (1.8, .2)), ('mail', (-.6, 2.6)), ('kid1', (-.85, -.3)), ('otto', (.95, 2.6)), ('nia', (.9, -.35)), ('milo', (.05, .0))]
def scream(s, t, N, c, B=A0):
    for i, (n, (x, y)) in enumerate(N):
        h = s.c[n]; v = t < c; a = h.seed * .7; h.p.update(pos=B(x, y, .05 + .05 * abs(sin(t * 9 + a)) * v), yaw=-x * .12)
        if v: h.p.update(f=dict(lid=1.15, brow=.7, bang=-.4, mo=.95, mw=.95, sm=0., pup=.7) if i % 2 else dict(sqz=1, mo=.9, mw=1.1, sm=0), hr=up(h, -1, .06 * sin(t * 24 + a), .25, .6), hl=up(h, 1, .06 * sin(t * 26 + a), .25, .6), roll=.05 * sin(t * 18 + a))
        else: h.p.update(f=dict(lid=1.1, brow=.6, mo=.32 + .14 * sin(t * 13 + a), mw=.38, sm=0, puff=.3), hr=cheek(h, -1), hl=cheek(h, 1), lean=.10, head=(.05, .16 * sin(t * 2.2 + a), 0), sq=.97)
@shot
def s39(s, L, w):
    s.use('street', *N_(SCR)); c = w('11', 2) - .08
    def f(t): near(s, t); s.g2.eye(-1, 1., (.1, -.5)); scream(s, t, SCR, c); s.shot(A0(.2, -4.0, 1.7), A0(0, .6, 1.38), 22, A0(-.2, -4.9, 1.8), A0(0, .6, 1.45), t, L, .025 * (t < c))
    return f
@shot
def s39b(s, L, w):
    N = [('mayor', (-.55, .9)), ('baker', (.62, 1.0)), ('kid1', (.05, .15)), ('otto', (-1.35, 1.9)), ('teach', (1.45, 1.9))]; s.use('street', *N_(N)); 
    def f(t): near(s, t); s.g2.eye(-1, 1., (.1, -.5)); scream(s, t + 2, N, 0); k = ss(t, .8, 1.3); [s.c[n].p.update(hr=lip(s.c[n], -1), hl=None) for n, _ in N if k > .5]; s.shot(A0(-.5, -3.0, 1.6), A0(.05, .7, 1.38), 27, A0(.3, -2.5, 1.55), A0(.05, .7, 1.40), t, L)
    return f
# 40-46: the finger, the tickle, the talk
MP = (.35, -3.0)
def fing(s, tip, b=0., rz=-pi / 2 + .22, rx=.72, k=.52, roll=.85): s.p['finger'].root.matrix_basis = T(*AH(s, *tip, b)) @ R('Z', rz) @ R('X', rx) @ R('Y', roll) @ Sc(k, k, k)      # comes down from the upper right, nail towards us
@shot
def s40(s, L, w):
    P = [('mom', -2.0, -1.7, .9, 'look'), ('kid1', -1.3, -3.7, 1.0, 'look'), ('mail', -2.9, -2.8, 1.1, 'gasp'), ('baby', -.75, -1.6, .8, 'look')]; s.use('home', 'milo', 'finger', *[p[0] for p in P]); m = s.c['milo']; c = w('12', 5) - .3
    def f(t):
        b = breathe(s, t, .3); k = ss(t, .1, 1.1); k2 = ss(t, c, L); ppl(s, t, [(n, AH(s, x, y, 0, b), a, q) for n, x, y, a, q in P]); d = 2.9 - 1.9 * k - .5 * k2; fing(s, (MP[0] + .30 + d * .75, MP[1] - .2, .95 + d * .85 + .1 * sin(t * 3)), b, k=.85); st = path(m, t, AH(s, *MP), AH(s, MP[0] - .55, MP[1] - .03), 'walk', .9, v=.9, arms=False); m.p['pos'] = (*m.p['pos'][:2], m.p['pos'][2] + b); m.p.update(yaw=.95, head=(-.25, 0, .05), f=dict(lid=1.1, brow=.6, look=(.4, .6), mo=.2 + .3 * VO(s, t), mw=.6, sm=.8)); s.shot(AH(s, -.5, -9.2, 1.7, b), AH(s, .9, -2, 1.95, b), 21, AH(s, -.2, -8.0, 1.6, b), AH(s, .9, -2, 1.75, b), t, L)
    return f
@shot
def s41(s, L, w):
    P = [('baker', AD(-1.9, .9), pi - .1, 'cover'), ('boy', AD(1.45, .7), pi + .5, 'cover'), ('nia', AD(.45, 1.5), pi + .9, 'cover'), ('otto', AD(-.9, 1.6), pi - .8, 'cover'), ('kid2', AD(-.35, .3), pi - 1.0, 'gasp'), ('teach', AD(2.3, 1.7), pi + 1.0, 'cover'), ('bob', AD(-2.7, 1.9), pi - 1.0, 'cover'), ('pony', AD(1.2, 2.1), pi, 'cover')]; s.use('deck', *N_(P))
    def f(t): breathe(s, t, .4); s.v.wave(.9, .10 * sin(t * 2.2)); s.g.eye(-1, 1, (.9, -.5)); ppl(s, t, P); s.shot(AD(.3, -5.6, 2.5), AD(.6, 3, 2.45), 21, AD(.3, -4.9, 2.5), AD(.8, 3, 2.7), t, L)
    return f
@shot
def s42(s, L, w):
    s.use('home', 'milo', 'finger'); m = s.c['milo']
    def f(t): b = breathe(s, t, .3); d = .34 + 1.1 * (1 - ss(t, 0, L * .8)) ; fing(s, (MP[0] + .30 + d, MP[1] - .10, .72 + .05 * sin(t * 4)), b); m.p.update(pos=AH(s, *MP, 0, b), yaw=.42, lean=-.16, head=(.10, .25, 0), f=dict(lid=1.14, brow=.55, look=(.75, -.5), mo=.06 + .3 * VO(s, t), mw=.55, sm=.35, pup=.8), hr=(-.46, -.16, .50), hl=(.40, -.10, .66)); cm(s, t, L, AH(s, MP[0] + .30, MP[1], 0, b), .58, .74, .02, -.05, 1.3, 1.25, .98, 1.02)
    return f
@shot
def s43(s, L, w):
    P = [('mom', -1.75, -2.0, .6, 'gig'), ('kid1', -1.05, -1.5, .4, 'sway'), ('boy', 2.0, -1.6, -.5, 'gig'), ('baby', 1.25, -1.35, -.4, 'sway')]; s.use('home', 'milo', 'finger', 'hicc', *[p[0] for p in P]); m = s.c['milo']; t0 = w('13', 2) - .1; c = L - .35
    def f(t):
        b = breathe(s, t, .3); on = ss(t, t0, t0 + .08) * (1 - ss(t, c, c + .15)); ppl(s, t, [(n, AH(s, x, y, 0, b), a, q) for n, x, y, a, q in P]); fing(s, (MP[0] + .36 + .05 * sin(t * 25) * on, MP[1] - .02, .74 + .06 * sin(t * 30) * on), b); m.p.update(pos=AH(s, *MP, .05 * abs(sin(t * 14)) * on, b), yaw=.18, lean=.13 * sin(t * 12) * on, roll=.13 * sin(t * 16) * on, head=(-.14 * on, 0, .12 * sin(t * 14 + .5) * on), f=dict(JOY, mo=.55 + .35 * abs(sin(t * 14)), blush=1.) if t > t0 else dict(lid=1.1, look=(.5, -.6), mo=.1, sm=.5), hr=(-.54, -.16, .52 + .14 * sin(t * 19)), hl=(.44, -.02, .74 + .12 * sin(t * 22)), legs=(.16 * sin(t * 14) * on, -.16 * sin(t * 14) * on)); s.p['hicc'].root.matrix_basis = Sc(.001, .001, .001); cm(s, t, L, AH(s, MP[0] + .20, MP[1], 0, b), .46, .56, .10, -.08, 1.3, 1.35, .96, 1.0)
    return f
@shot
def s43b(s, L, w):
    P = [('mom', -1.75, -2.0, .6, 'wave'), ('kid1', -1.05, -1.5, .4, 'cheer'), ('boy', 2.0, -1.6, -.5, 'wave'), ('baby', 1.25, -1.35, -.4, 'cheer')]; s.use('home', 'milo', 'hicc', *[p[0] for p in P]); m = s.c['milo']
    def f(t):
        b = breathe(s, t, .3); ppl(s, t, [(n, AH(s, x, y, 0, b), a, q) for n, x, y, a, q in P]); k = popk(t, .18); u = ss(t, .35, L + .5); s.p['hicc'].at(AH(s, MP[0] + .52 + .35 * u + .08 * sin(t * 3), MP[1] - .25, 1.25 + 1.0 * u + .04 * sin(t * 6), b), .1, 0, .12 * sin(t * 4), (.10 + .68 * k) * (1 if t > .18 else .01)); m.p.update(pos=AH(s, *MP, 0, b), yaw=.10, head=(-.18 * u, .12 * u, 0), sq=1 - .06 * math.exp(-((t - .2) / .07) ** 2), f=dict(WOW, mo=.7, mw=.6, look=(.2, .3)) if t < .75 else dict(GLAD, look=(.35, .8), mo=.1 + .6 * VO(s, t)), hr=(-.5, -.12, .12), hl=up(m, 1, .1 * sin(t * 10)) if t > 1.0 else (.5, -.12, .12)); cm(s, t, L, AH(s, MP[0] + .1, MP[1], 0, b), .56, .44, -.08, .08, 1.35, 1.4, 1.06, 1.20)
    return f
@shot
def s44(s, L, w):
    s.use('home', 'milo'); m = s.c['milo']
    def f(t): b = breathe(s, t, .3); m.p.update(pos=AH(s, *MP, 0, b), yaw=-.30, lean=.04, head=(-.16, -.05, .10), hr=(-.07, -.36, .40), hl=(.07, -.36, .40), f=dict(lid=.95, bang=-.42, brow=.35, look=(-.35, .55), mo=.04 + .5 * VO(s, t), mw=.62, sm=.0, blush=1.)); cm(s, t, L, AH(s, *MP, 0, b), .78, .92, -.12, -.03, 1.35, 1.35, 1.14, 1.20)
    return f
@shot
def s44b(s, L, w):
    s.use('street')
    def f(t): gsmile(s, t, .9 * (1 - .92 * math.exp(-((t - .8) / .07) ** 2)), .05 * sin(t * 2), (-.05, -.6)); s.g2.talk(0); face(s, t, L, (-3.5, -14, 10.5), (-2.5, -10, 11))
    return f
def gsmile(s, t, k=1., nod=0., look=(0, -.4), turn=0.): near(s, t, .3 * sin(t * 2), nod=nod, turn=turn); both(s, k, look)
@shot
def s45(s, L, w):
    s.use('street'); a = w('15', 1)
    def f(t): bl = 1 - .92 * math.exp(-((t - 1.3) / .07) ** 2); gsmile(s, t, .88 * bl, .03 * sin(t * 2.5), (.05, -.45), .09 * sin(t * 6.5) * (t < a + .1)); s.g2.talk(VO(s, t) * .85); face(s, t, L, (2.5, -7, 11.2), (-.5, 1, 12.4))
    return f
@shot
def s46(s, L, w):
    s.use('home', 'milo'); m = s.c['milo']; c = L * .48
    def f(t): b = breathe(s, t, .3); k = ss(t, c, c + .2); m.p.update(pos=AH(s, *MP, 0, b), yaw=-.25 + .25 * k, head=(-.12 + .12 * k, -.1 * (1 - k), .14 * k), f=dict(lid=1.14, brow=.85, look=(-.4, .5), mo=.34, mw=.5, sm=0., pup=.75) if t < c else dict(lid=1.05, brow=.8, bang=-.1, look=(0, 0), mo=.10 + .05 * sin(t * 5), mw=.55, sm=.1)); cm(s, t, L, AH(s, *MP, 0, b), .74, 1.0, -.05, .03, 1.35, 1.36, 1.13, 1.23)
    return f
# 47-54: the painting comes alive, a hundred years
@shot
def s47(s, L, w):
    N = ('kid1', 'boy', 'kid2', 'nia', 'bob', 'pony', 'baby'); s.use('class', 'milo', 'teach', *N); [setattr(o, 'hide_render', False) for o in pl.WHI]; m, T_ = s.c['milo'], s.c['teach']
    def f(t):
        pupils(s, N); [s.c[n].p.update(hl=(.16, -.44, .28), hr=(-.16, -.44, .28), head=(-.10, .5 * (sin(i * 2.1)) * ss(t, .2 + .1 * i, .6 + .1 * i), .05 * sin(t * 2 + i))) for i, n in enumerate(N)]; path(m, t, A9(.05, -2.9), A9(.35, 2.1), 'walk', -.35); m.p['head'] = (-.15, 0, 0); ppl(s, t, [('teach', A9(1.95, 2.1), -.5, 'idle')]); T_.p.update(hl=None, hr=(-.55, .05, T_.torso * 1.05)); y = m.p['pos'][1]; s.shot(A9(-.55, y - 3.9 - .4, 2.0), A9(.35, 3.2, 1.95), 20, None, None, t, L)
    return f
@shot
def s48(s, L, w):
    s.use('class', 'milo', 'kid1', 'nia'); q = pl.PIC
    def f(t): ppl(s, t, [('kid1', A9(-.35, 1.9), pi - .35, 'look'), ('nia', A9(1.45, 1.95), pi + .35, 'look')]); m = s.c['milo']; m.p.update(pos=A9(.55, 1.55), yaw=pi, head=(-.28, .06 * sin(t * 2), 0)); k = ss(t, .1, L); z = lambda u: u * u * (3 - 2 * u); s.shot((X9 + q.x - .25, -1.7, 1.95), (X9 + q.x, q.y, 2.15), 24, None, None, t, L) if 0 else s.shot(tuple(Vector((X9 + q.x - .25, -1.9, 1.95)).lerp(Vector((X9 + q.x, q.y - pl.PH * .99, q.z)), k)), tuple(Vector((X9 + q.x, q.y, 2.15)).lerp(Vector((X9 + q.x, q.y, q.z)), k)), 24); s.cam.location.y = min(s.cam.location.y, 9)
    return f
def birdpose(s, t, p, yaw=0., fly=0., k=1.): b = s.p['bird']; b.at(p, yaw, .10 * sin(t * 6) * (1 - fly), 0, k); [setattr(o, 'matrix_basis', T(sd * (.32 + .10 * fly), .05, .40 + .06 * fly) @ R('Y', sd * (-.2 + 1.0 * sin(t * 36)) * fly) @ Sc(.3 + .5 * fly, 1, .7 - .4 * fly)) for o, sd in zip(b.wing, (-1, 1))]
MEM = mixl(DAY, dict(DAY, col='#ffd9a0', sky=('#ffe6cc', '#ffdcc0', '#c8c6ea', '#6aa6f0')), .8)
def old(s, t, k=.8, br=.4): s.g2.place((X1, 48, -22), br * sin(t * 1.7)); both(s, k * (1 - .9 * math.exp(-(((t + .4) % 3 - 1.5) / .07) ** 2)), (0, -.7)); s.lk = MEM
def house_(o, k): """grow without touching scale zero"""; return max(.001, k)
@shot
def s49(s, L, w):
    s.use('palm', 'nest', 'bird'); s.p['nest'].at((X1 - .1, -1.6, .05), 0, 0, 0, .95); c = w('16', 4)
    def f(t): old(s, t); k = ss(t, .25, .7); u = ss(t, c - .6, c + .15); a = t * 2.2; fl = k * (1 - ss(t, c, c + .15)); p0 = Vector((X1 - .1, -2.0, .44)); p = p0 + Vector((1.5 * sin(a) * k * (1 - u), -.5 * k * (1 - u), (1.5 + .25 * sin(t * 7)) * k * (1 - u))); birdpose(s, t, tuple(p), .3 + .9 * cos(a) * k * (1 - u), fl); s.shot((X1, -9.4, 3.2), (X1, 3, 3.9), 20, (X1, -6.6, 2.2), (X1, 3, 3.6), t - .15, L)
    return f
@shot
def s50(s, L, w):
    s.use('palm', 'nest', 'bird'); s.p['nest'].at((X1, .2, .12), 0, 0, 0, 1.15)
    def f(t): old(s, t); q = (t * 1.4) % 1; birdpose(s, t, (X1 + .15 * sin(t * 1.4 * 2 * pi / 2), -.30, .50 + .05 * abs(sin(t * 8))), .55 * sin(t * 2.2), 0.); b = s.p['bird'].root; b.matrix_basis = b.matrix_basis @ R('X', .28 * max(0, sin(t * 9))); s.shot((X1 + 1.5, -3.7, 1.9), (X1, .1, .80), 30, (X1 + .5, -3.0, 1.55), (X1, .1, .84), t, L)
    return f
@shot
def s51(s, L, w):
    s.use('palm', 'nest', 'bird'); s.p['nest'].at((X1, .2, .12), 0, 0, 0, 1.15)
    def f(t): old(s, t); k = ss(t, .2, .9); birdpose(s, t * .35, (X1, -.15, .48 - .14 * k), .2, 0.); z = ss(t, 0, L); s.shot((X1 + .3, -4.6, 1.9), (X1, 8, 3.2), 22, (X1 - .2, -12.0, 4.4), (X1, 20, 8.6), t, L)
    return f
@shot
def s52(s, L, w):
    P = [('mom', (-1.7, .6), .4, 'wave'), ('boy', (2.9, .3), -.5, 'wave'), ('teach', (1.35, 1.6), -.2, 'wave'), ('kid2', (-.95, -.6), .3, 'cheer')]; s.use('palm', 'nest', 'bird', 'h1', 'school', 'milo', *N_(P)); A = [w('17', 3) - .15, w('17', 6) - .15, w('17', 8) - .15]; m = s.c['milo']
    def f(t):
        old(s, t); s.p['nest'].at((X1 - 2.6, -1.7, -.10), 0, 0, 0, .8); birdpose(s, t, (X1 - 2.6, -2.0, .24 + .08 * abs(sin(t * 8))), .3, 0, .85); K = [popk(t, p) + .001 for p in A]; s.p['h1'].at((X1 - 2.6, 4.4, 0), .25, 0, 0, K[0] * .85); s.p['school'].at((X1 + 2.4, 5.2, 0), -.2, 0, 0, K[1] * .78); ppl(s, t, [(n, A7(*p), y, k) for n, p, y, k in P])
        for i, (n, *_) in enumerate(P): h = s.c[n]; h.p['k'] = popk(t, (A[0] + .3, A[1] + .15, A[1] + .3, A[0] + .5)[i]) + .001
        m.p.update(pos=A7(.25, -1.9, .1 * abs(sin(t * 7))), k=K[2], yaw=.05, f=dict(JOY), hl=up(m, 1, .1 * sin(t * 12))); s.burst[0].tick(t - A[2], (X1 + .25, -2.0, 1.), .8); s.shot((X1, -6.6, 2.3), (X1, 4, 2.3), 20, (X1 - .2, -8.6, 2.9), (X1, 4, 2.7), t, L)
    return f
GOLD = dict(DAY, col='#ffdcae', wk=.5, sky=('#ffe9d2', '#ffdfd0', '#b9c4f2', '#5a9cf0'))
def days(u):      # a hundred years in four seconds: the sun races over the valley, morning and evening gold, always bright
    a = (u * 2) % 1; x = lerp(.80, -.80, a); L = mixl(DAY, GOLD, abs(2 * a - 1) ** 1.5); L['sun'] = (x, .42, -.35 - .45 * sin(a * pi)); return L
def flight(s, t, L, k): s.shot(VC(-17 + 12 * k, 22 + 12 * k, -3 - 1 * k), VC(-4 + 2 * k, 84, -17 + 2 * k), 21)
@shot
def s53(s, L, w):
    s.use('vista')
    def f(t): u = t / L; breathe(s, t * 3, .5); [s.g.eye(d_, .62, (0, -.35)) for d_ in (-1, 1)]; s.lk = days(u * 1.0); pl.tick(t * 3); flight(s, t, L, .5 * u)
    return f
@shot
def s54(s, L, w):
    s.use('vista')
    def f(t): u = t / L; breathe(s, t * 2, .3); [s.g.eye(d_, .62 * (1 - .95 * math.exp(-((t - .8) / .08) ** 2)), (0, -.35)) for d_ in (-1, 1)]; s.lk = days(1. + u); flight(s, t, L, .5 + .5 * u)
    return f
# 55-61: what do you miss the most?
ASK = [('mayor', (.95, -.9), -.25), ('mom', (-1.7, .1), .5), ('teach', (1.9, .2), -.5), ('kid1', (-.95, .5), .3), ('kid2', (.35, .6), -.1), ('boy', (1.15, 1.2), -.4), ('otto', (-2.2, 1.4), .6), ('kbeard', (-.25, 1.9), .1), ('bob', (2.4, 1.9), -.6), ('nia', (-1.35, 2.3), .3)]
@shot
def s55(s, L, w):
    s.use('lane', 'milo', *N_(ASK)); m = s.c['milo']
    def f(t): lanegiant(s); both(s, .8, (-.5, -.5)); ppl(s, t, [(n, A4(*p), y, ('ask', 'nod', 'nod', 'ask')[i % 4]) for i, (n, p, y) in enumerate(ASK)]); m.p.update(pos=A4(-.15, -1.3), yaw=.15, head=(-.10, .12 * sin(t * 1.4), .04), f=dict(lid=1., brow=.35, mo=.05 + .5 * VO(s, t), mw=.8, sm=.9), hr=belt(m, -1, .7), hl=belt(m, 1, .7)); s.shot(A4(-.5, -6.6, 2.1), A4(.25, 1, 2.35), 20, A4(-.2, -5.3, 1.9), A4(.25, 1, 2.2), t, L)
    return f
@shot
def s56(s, L, w):
    s.use('lane', 'milo', *N_(ASK[:8])); m = s.c['milo']
    def f(t): lanegiant(s, nod=.05 * sin(t * 2), turn=-.10 + .10 * sin(t * 1.3)); both(s, .75, (-.3 + .7 * sin(t * 1.9), .55)); ppl(s, t, [(n, A4(p[0], p[1]), pi - .1 * p[0], 'look') for n, p, y in ASK[:8]]); m.p.update(pos=A4(-.15, -1.3), yaw=pi - .2, head=(-.32, 0, 0), hl=up(m, 1, 0, .5)); s.shot(A4(-.9, -5.0, 1.0), A4(1.1, 5, 3.3), 19, A4(-.7, -4.5, .9), A4(1.2, 5, 3.6), t, L)
    return f
@shot
def s57(s, L, w):
    P = [('kid1', (-.85, -1.1), .55), ('kid2', (-.1, -1.0), -.5), ('boy', (.75, -1.1), .5), ('nia', (1.45, -.9), -.6), ('baby', (-1.6, -.6), .5), ('bob', (.3, .2), .2), ('pony', (-.75, .4), .2)]; s.use('lane', *N_(P)); lanegiant(s); both(s, .8, (-.5, -.5))
    def f(t): ppl(s, t, [(n, A4(*p), y, ('nod', 'nod', 'hush', 'gig', 'nod', 'hush', 'idle')[i]) for i, (n, p, y) in enumerate(P)]); h = s.c['kid2']; h.p.update(hl=up(h, 1, .05 * sin(t * 9), .9, .3), hr=up(h, -1, .05 * sin(t * 9), .9, .3)) if t < L * .5 else None; s.shot(A4(-.7, -5.2, 1.65), A4(0, -.8, 1.2), 25, A4(.5, -4.7, 1.6), A4(.05, -.8, 1.2), t, L)
    return f
@shot
def s58(s, L, w):
    P = [('kid1', (-.95, -.6)), ('kid2', (1.25, -.4)), ('baby', (-.15, -.9)), ('mom', (-2.1, .8)), ('otto', (2.7, 1.2))]; s.use('lane', *N_(P)); a = w('20', 0)
    def f(t): bl = 1 - .9 * math.exp(-((t - a + .12) / .07) ** 2); lanegiant(s, nod=.05 * ss(t, a, a + .5)); both(s, .85 * bl, (-.25, -.45)); s.g2.talk(VO(s, t) * (t < a + .6)); ppl(s, t, [(n, A4(*p), pi - .1 * p[0], 'look') for n, p in P]); s.shot(A4(-.5, -5.2, 2.5), A4(1.5, 5, 3.9), 19, A4(.1, -4.4, 2.6), A4(1.9, 5, 4.2), t, L)
    return f
@shot
def s59(s, L, w):
    s.use('lane', 'milo', 'kid1', 'boy', 'mayor'); m = s.c['milo']; lanegiant(s); both(s, .8, (-.5, -.5)); c = w('W3', 1) - .1
    def f(t): k = ss(t, c, c + .2); ppl(s, t, [('kid1', A4(-1.1, .8), .3, 'wave'), ('boy', A4(1.0, .9), -.3, 'gig'), ('mayor', A4(-.1, 1.9), 0, 'nod')]); m.p.update(pos=A4(0, -1.4), yaw=0, head=(.02, 0, .17 * (1 - 2 * k)), lean=.05 * k, f=dict(lid=1. - .28 * k, brow=.8 - .3 * k, tilt=.0, bang=.16, look=(0, 0), mo=.04 + .5 * VO(s, t), mw=.8, sm=.7), hl=up(m, 1, .09 * sin(t * 9), .55, .75) if t < c + .9 else None); cm(s, t, L, A4(0, -1.4), .70, .90, .05, -.02, 1.42, 1.4, 1.12, 1.20)
    return f
@shot
def s60(s, L, w):
    s.use('palm', 'nest', 'bird'); s.p['nest'].at((X1 + 2.0, .3, .12), 0, 0, 0, 1.); c = w('N9', 6) - .25
    def f(t):
        old(s, t, .7); [s.g2.eye(d, .7, (.75, -.7)) for d in (-1, 1)]; birdpose(s, t * .3, (X1 + 2.0, -.05, .38), .2)
        for i, (e, M, r) in enumerate(pl.FNG): q = t - c - .07 * (i // 2); a = .42 * max(0, sin(q * 7.5)) * (0 < q < 1.25) * (1 - .45 * q); e.matrix_basis = M @ R('Y', -np.sign(r) * a * .6) @ R('X', .55 * a)      # the fingers want to wave ... and stop
        s.shot((X1 + 1.2, -7.6, 3.4), (X1 + 3.5, 4.5, 2.0), 21, (X1 + 1.9, -5.8, 3.0), (X1 + 4.3, 4.5, 1.9), t, L)
    s.undo = lambda: [setattr(e, 'matrix_basis', M) for e, M, r in pl.FNG]; return f
@shot
def s61(s, L, w):
    N = ('mail', 'mom', 'milo', 'kid1', 'boy'); s.use('home', *N); D = (-1.75, -.90, .0, .85, 1.62); c = w('N9', 9) + .25; m = s.c['milo']
    def f(t):
        b = breathe(s, t, .3); P = [AH(s, .1 + d, -3.0 + .10 * abs(d), 0, b) for d in D]; k = ss(t, c, c + .35)
        for i, n in enumerate(N): h = s.c[n]; h.p.update(pos=P[i], yaw=-.12 * D[i], roll=.05 * sin(t * 3.2 + .0) * k); act(h, t, 'nod' if t < c else 'sway')
        m.p.update(f=dict(GLAD, brow=.6, mo=.2 + .4 * abs(sin(t * 6)) if t < c else .5, arc=float(t > c + .4)), hr=(-.55, -.34, .55) if t < c else None, hl=(.55, -.34, .55) if t < c else None)
        for i in range(4):
            a, d = s.c[N[i]], s.c[N[i + 1]]; q = (Vector(P[i]) + Vector(P[i + 1])) / 2 + Vector((0, -.16, .62 + (.50 + .08 * sin(t * 3.2)) * k)); 
            if k > .3: z = lerp(.25, 0, ss(k, .3, 1)); a.p['hl'] = ('w', tuple(q + Vector((-.03, 0, -z)))); d.p['hr'] = ('w', tuple(q + Vector((.03, 0, -z))))
        cm(s, t, L, AH(s, .05, -3.0, 0, b), .46, .38, .12, -.05, 1.45, 1.55, 1.02, 1.05)
    return f
# 62-73: the night of waving
BN = ('milo', 'mayor', 'mom', 'kbeard', 'kid1', 'otto', 'teach', 'baker', 'bob', 'boy', 'pony', 'nia', 'beard')
_a, _b = pl.BR; _d = (_b - _a).normalized(); _n = Vector((_d.y, -_d.x, 0)); BY = math.atan2(_d.x, -_d.y)      # yaw that walks along the bridge, away from us
def BU(u, x, sw=0.): p = pl.bpt(u); return tuple(p + _n * x + Vector((0, 0, sw)))
def rail(h, u, x, sd): """grab the rope railing beside you"""; return ('w', tuple(pl.bpt(u) + _n * (1.42 * sd) + Vector((0, 0, .97)) - _d * .28))
def toward(c, g, F, k): c, g = Vector(c), Vector(g); d = (g - c).normalized().lerp((Vector(F) - c).normalized(), k); return tuple(c + d * 12)      # turn part of the way towards the waving hand
def night(s, extra=()): s.lk = NIGHT; s.p['stars'].at((0, 0, 40))
@shot
def s62(s, L, w):
    s.use('bridge', 'stars', *BN[:12]); night(s)
    def f(t):
        s.g.eye(-1, .8, (0, .1)); s.g.eye(1, .8, (0, .1))
        for i, n in enumerate(BN[:12]): h = s.c[n]; x = (-.62, .60)[i % 2] + .12 * sin(i * 3); u0 = .060 + .0125 * i; path(h, t, BU(u0, x), BU(u0 + .2, x), 'walk', -.5, v=.95); h.p['head'] = (-.05, (.6 if i % 2 else -.6) * max(0, sin(t * 1.5 + i)), 0); i in (0, 4, 9) and h.p.update(hl=up(h, 1, .08 * sin(t * 9)))
        p = pl.bpt(.02); s.shot(tuple(p + Vector((.3, -1.6, 2.6))), tuple(pl.bpt(.16) + Vector((0, 0, 1.6))), 19, tuple(p + Vector((.1, -.6, 2.3))), tuple(pl.bpt(.18) + Vector((-.1, 0, 1.9))), t, L)
    return f
@shot
def s63(s, L, w):
    N = ('mom', 'kid1', 'mayor', 'boy', 'teach', 'kid2', 'otto', 'nia', 'milo', 'kbeard', 'baker', 'pony'); s.use('bridge', 'stars', 'dog', *N); night(s)
    _n = -globals()['_n']
    def f(t):
        s.g.eye(-1, .8, (0, .1)); s.g.eye(1, .8, (0, .1)); q = sin(t * 2.6)
        for i, n in enumerate(N[:10]):
            h = s.c[n]; u = .105 + .0125 * i; h.p.update(pos=BU(u, .72, .02 * q), yaw=BY - pi / 2 + pi + .25, roll=.05 * q, f=dict(GLAD, mo=.05, brow=.6) if i % 2 else dict(lid=1.1, brow=.5, grit=1., mw=.8)); h.p['yaw'] = math.atan2(_n.x, -_n.y) + .30; a = pl.bpt(u) + _n * 1.40 + Vector((0, 0, .98)); h.p.update(hr=('w', tuple(a - _d * .24)), hl=('w', tuple(a + _d * .24)))
        for i, n in enumerate(N[10:]): h = s.c[n]; h.p.update(pos=BU(.125 + .03 * i, -.55, .02 * q), yaw=math.atan2(_n.x, -_n.y) + .2); act(h, t, 'nod')
        d = s.p['dog']; d.root.matrix_basis = T(*BU(.139, .30)) @ R('Z', math.atan2(_n.x, -_n.y)) @ R('X', -.25) @ Sc(.8, .8, .8); u = .095 + .060 * t / L; c = pl.bpt(u) + _n * 4.6 + Vector((0, 0, 2.15)) + _d * 1.2; g = pl.bpt(u + .030) + _n * .7 + Vector((0, 0, 1.10)); s.shot(tuple(c), tuple(g), 24)
    return f
@shot
def s64(s, L, w):
    s.use('vista', 'stars'); night(s)
    def f(t): k = ss(t, 0, L * .8); breathe(s, t, .5); s.v.wave(max(.03, k * .8), .06 * sin(t * 3)); s.g.eye(-1, .85, (.5, .1 + .3 * k)); s.g.eye(1, .85, (.5, .1 + .3 * k)); F = W(s, 13, 64, 27); s.shot(tuple(F + Vector((-12, -86, 6))), tuple(F + Vector((-2, 0, -3))), 19, tuple(F + Vector((-6, -84, 2))), tuple(F + Vector((3, 0, 2))), t, L)
    return f
@shot
def s65(s, L, w):
    s.use('bridge', 'stars', *BN[:12]); night(s); t0 = .25
    def f(t):
        a = .30 * sin((t - t0) * 4.6) * ss(t, t0, t0 + .3); s.v.wave(1., a); s.g.eye(-1, .8, (.2, .1)); s.g.eye(1, .8, (.2, .1)); q = sin(t * 4.6 - .5)
        for i, n in enumerate(BN[:12]): h = s.c[n]; x = (-.95, .92, -.25, .30)[i % 4]; u = .515 + .0062 * i; h.p.update(pos=BU(u, x, .03 * q), yaw=BY + .25 * sin(i * 2)); act(h, t, ('cheer', 'sway', 'wave')[i % 3]); h.p['roll'] += .09 * q
        p = pl.bpt(.440); F = W(s, 27, 58, 33); a_, b_ = p + Vector((-.5, -1.3, 2.5)), p + Vector((-.5, -.5, 2.4)); s.shot(tuple(a_), toward(a_, pl.bpt(.56) + Vector((0, 0, 2.6)), F, .62), 17, tuple(b_), toward(b_, pl.bpt(.56) + Vector((0, 0, 2.6)), F, .74), t, L)
    return f
@shot
def s66(s, L, w):
    s.use('bridge', 'stars', *BN); night(s)
    def f(t):
        s.v.wave(1., .30 * sin(t * 4.6)); s.g.eye(-1, .8, (0, .1)); s.g.eye(1, .8, (0, .1)); q = sin(t * 4.6)
        for i, n in enumerate(BN): h = s.c[n]; x = (.02 if i == 0 else (-.85, .80, -.10)[i % 3] + .1 * sin(i * 5)); u = .520 + .0068 * i; h.p.update(pos=BU(u, x, .02 * q), yaw=BY + pi + .08 * sin(i)); act(h, t, ('cheer', 'wave')[i % 2]); i == 0 and h.p['f'].update(mo=.2 + .6 * VO(s, t))
        p = pl.bpt(.455); F = W(s, 27, 58, 32); a_, b_ = p + Vector((-.2, .2, 2.0)), p + Vector((-.3, -1.0, 2.4)); s.shot(tuple(a_), toward(a_, pl.bpt(.56) + Vector((-.1, 0, 1.0)), F, .42), 16, tuple(b_), toward(b_, pl.bpt(.56) + Vector((-.1, 0, 1.2)), F, .48), t, L)
    return f
@shot
def s67(s, L, w):
    s.use('garden', 'kid1', 'cake', 'stars', *N_(GUEST)); s.lk = NIGHT; s.p['stars'].at((XG, 0, 0))
    def f(t): cake(s, 9, t); guests(s, t, ('cheer', 'wave')); kiddo(s, t); act(s.c['kid1'], t, 'cheer'); s.shot(AG(.9, -5.4, 2.0), AG(0, 1.2, 2.0), 20, AG(-.3, -6.2, 2.2), AG(0, 1.2, 2.15), t, L)
    return f
CF = lambda: Vector(AD(.25, -5.6, 2.35)); FAR = lambda: CF() + Vector((-20, 190, 20)); CH = []
def somebody(s, t, k, a=0., lamp=1., b=0.):
    """clear sky, dark mountains and behind them another giant with a small warm light in his hand; k = how far he has come up"""
    F = FAR(); r = s.p['far']; r.at((F.x, F.y, F.z - 62 + 62 * k), 0, 0, .03 * sin(t * 2), 1.); r.arm.matrix_basis = T(20, 0, -6) @ R('Y', -.10 + a); s.p['ridge'].at((F.x + 4, F.y - 22, F.z + 3), 0, 0, 0, 1.)
    if not CH: m = va.LINK[0].data if hasattr(va.LINK[0], 'data') else va.LINK[0]; CH.extend(o for o in bpy.data.objects if o.data == m)
    [setattr(o, 'hide_render', True) for o in CH]; s.undo = lambda: [setattr(o, 'hide_render', False) for o in CH]
    fl = 1 + .08 * sin(t * 15) + .05 * sin(t * 23); H = r.root.matrix_basis @ r.arm.matrix_basis @ Vector((0, -9, 34)) if b else F + Vector((18, -6, 17)); q = s.p['spark']; q.at(tuple(H), 0, 0, 0, 1.); q.b.matrix_basis = Sc(*[max(.001, 1.5 * lamp * fl)] * 3); [setattr(o, 'matrix_basis', Sc(*[max(.001, 1.5 * lamp * fl * (1 + .06 * sin(t * 5 + i)))] * 3)) for i, o in enumerate(q.g)]; return H
@shot
def s68(s, L, w):
    N = ('milo', 'kid1', 'boy', 'mom', 'mayor'); s.use('vista', 'stars', *N); night(s)
    def f(t): breathe(s, t, .3); s.g.eye(-1, .8, (-.6, .6)); s.g.eye(1, .8, (-.6, .6)); D_ = dict(kid1=(-.85, .30), boy=(1.0, .25), mom=(-1.7, .75), mayor=(1.85, .7)); [s.c[n].p.update(pos=(*p, 0), yaw=pi - .25) for n, p in D_.items()]; [act(s.c[n], t, k) for n, k in zip(D_, ('wave', 'wave', 'look', 'look'))]; m = s.c['milo']; m.p.update(yaw=pi - .30, hl=up(m, 1, .1 * sin(t * 9)), head=(-.08, .1, 0)); sky_(s, t, L, (.15, -1.2, .35), (-.25, .2, .1), 17, 13)
    return f
@shot
def s69(s, L, w):
    s.use('deck', 'stars', 'spark', 'far', 'ridge'); night(s); p0 = w('23', 5) + .30
    def f(t): k = back((t - p0) / .5, 1.8) if t > p0 else 0; H = somebody(s, t, 0, 0, .5 * k); C = CF(); s.shot(tuple(C), tuple(H + Vector((-6, 0, -22))), 52, tuple(C + Vector((0, 8, 0))), tuple(H + Vector((-3, 0, -14))), t, L)
    return f
@shot
def s70(s, L, w):
    N = ('milo', 'kid1', 'boy', 'mom', 'mayor', 'nia'); s.use('deck', 'stars', 'spark', 'far', 'ridge', *N); night(s); c = L * .56
    def f(t):
        breathe(s, t, .3); k = back((t + .25) / .8, 1.1); somebody(s, t, k, .34 * sin(t * 4.4) * ss(t, .1, .5), 1., 1); [s.g.eye(d, .8, (-.5, .6)) for d in (-1, 1)]
        D_ = dict(kid1=(-.95, .9, 'cheer'), boy=(1.35, 1.0, 'wave'), mom=(-1.9, 1.5, 'wave'), mayor=(2.2, 1.6, 'wave'), nia=(.45, 1.7, 'cheer')); ppl(s, t, [(n, AD(x, y), pi, q) for n, (x, y, q) in D_.items()]); m = s.c['milo']; m.p.update(pos=AD(.05, -.1), yaw=pi - .15 if t < c else .05, hl=up(m, 1, .1 * sin(t * 9)), f=dict(JOY, mo=.35, arc=float(t > c + 1.)), head=(-.06, 0, .05 * sin(t * 2))); C = CF(); s.shot(tuple(C + Vector((0, -.5, .1))), tuple(C + Vector((0, 10, .35))), 22, tuple(C + Vector((0, .4, 0))), tuple(C + Vector((0, 10, .25))), t, L)
    return f
