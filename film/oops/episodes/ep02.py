"""Episode 2: candles.  Every function sets up one shot and returns f(t) that poses it."""
import lib.bloc; from lib.stage import *; from lib import rooms, props; from lib.moves import *
WHO = ['milo', 'otto', 'baby', 'boy', 'mom', 'teach', 'kbeard', 'beard', 'baker', 'kbaker', 'mayor', 'bmilo', 'bob', 'pony', 'mail', 'kid1', 'crank']; SHOTS = {}
def shot(f): SHOTS[f.__name__[1:]] = f; return f
def extra(s):
    rooms.build(s.town); s.p.update(c70=rooms.Cake(70), c11=rooms.Cake(11), bus=props.Prop(rooms.bus), note=props.Prop(rooms.note), arch=props.Prop(rooms.arch)); D = type('D', (), {})(); D.col = group('dog'); D.root = empty(); rooms.dog(D); D.show = lambda v: setattr(D.col, 'hide_render', not v); s.p['dog'] = D; CUR['col'] = None
    def hat(r): k = mat('#2c2838', .5); lathe([(0, 0), (.30, 0), (.30, .03), (.19, .03), (.20, .30), (0, .30)], k, r.root, None, 20, False); lathe([(.196, .035), (.20, .09)], mat('#e8333f'), r.root, None, 20, False)
    def tears(r): m = mat('#7fdcff', .1, .2, name='sweat'); [ball(.022, m, r.root, T(sd * .085, -.012, z), 10, (.8, .6, 1.5)) for sd in (-1, 1) for z in (0, -.05)]
    def notes(r): r.ch = [(text(c, .30, mat(q, .4, .5, name='nt'), r.root, None, .02), i) for i, (c, q) in enumerate((('LA', '#ffd93b'), ('laa', '#ff7fc0'), ('LAA!', '#3fc1e8'), ('la?', '#5fd068')))]
    s.p.update(hat=props.Prop(hat), tears=props.Prop(tears), notes=props.Prop(notes))
    from lib import dress; dress.dress(s.town); dress.more(s.town); light(s)
    for o in s.p.values(): o.show(False)
IN = dict(amb=(.50, .55, .66), suncol=(1.05, .95, .76), sun=(-.45, -.85, .46), eev=(3.60, .66)); CL = dict(amb=(.62, .62, .62), suncol=(.7, .66, .55), sun=(-.5, -.9, .6), lamps=[((-80, -2.5, 2.6), (1, .95, .85), 2.6), ((-78.3, .6, 2.7), (1, .9, .75), 1.6)], eev=(2.40, .95)); OUT = dict(amb=(.50, .55, .66), suncol=(1.05, .95, .76), sun=(-.45, -.85, .46), eev=(3.60, .66)); DUSK = dict(amb=(.30, .27, .44), suncol=(.25, .13, .07), lamps=[((80, -.55, 1.75), (1, .58, .22), 1.9), ((78.6, -1.6, 2.5), (1, .6, .3), .8)], sky=((.10, .09, .34), (1., .48, .36)), sun=(-.7, -.6, .22), eev=(.9, .42))
GLAD = dict(lid=1., brow=.35, mo=.55, sm=.9); JOY = dict(arc=1., brow=.4, mo=.6, sm=.9); WOW = dict(lid=1.15, brow=.5, mo=.75, sm=0., mw=.8, pup=.8); SLY = dict(lid=.7, brow=.2, bang=.2, mo=0., sm=1.); SADF = dict(lid=.9, bang=-.45, brow=.2, mo=0., sm=-.9, mw=.9); BLOW = dict(lid=.35, mo=.5, mw=.32, sm=0., brow=.3); OUCH = dict(sqz=1, grit=1, bang=.5); PANIC = dict(lid=1.15, sweat=1., brow=.5, bang=-.5, mo=.75, sm=-.2, mw=.8); YELL = dict(sqz=1., brow=.3, bang=.35, mo=1., sm=.1, mw=1.25)
def notes(s, pos, t, k=1.):
    r = s.p['notes']; r.show(True); r.root.matrix_basis = T(*pos)
    for o, i in r.ch: q = (t * .9 + i * .27) % 1; o.matrix_basis = T((-.5 + .33 * i) * (.5 + q) * k, -.1, q * .75 * k) @ R('X', pi / 2) @ R('Z', .4 * sin(t * 6 + i)) @ Sc(*[k * sin(pi * q) ** .5] * 3)
def face_at(h, p, z=0., x=0.): return h.M_root() @ h.M_body() @ T(0, 0, h.torso) @ R('Z', h.p['head'][1]) @ R('X', h.p['head'][0]) @ R('Y', h.p['head'][2]) @ T(x, h.y, h.head[2] * .42 + z)
def hop(t, f=2.6, h=.09): return abs(sin(t * f * pi)) * h
def flash(s, t, t0, pos, k=1.): s.burst[0].tick(t - t0, pos, k) if t >= t0 else None
@shot
def s01(s, L, w):
    s.use('party', 'beard', 'kbeard', 'c11'); b, k, c = s.c['beard'], s.c['kbeard'], s.p['c11']; c.at((80, -.85, .752), 1.25); s.lk = IN; P = [w('candle') - .1, w('blow'), w('one'), w('younger.') - .05]
    def f(t):
        n = sum(t >= p for p in P); last = max([p for p in P if t >= p], default=-9); q = t - last; kid = n >= 4; b.show(not kid); k.show(kid); pf = math.exp(-q * 7) if q >= 0 else 0
        b.p.update(pos=(80, .10, 0), k=(1, .93, .86, .80, .8)[n] * (1 + .10 * pf), lean=.16 * (1 - pf) + .1 * pf, f=(GLAD if n == 0 and t < P[0] - .3 else BLOW) if q < .25 or n == 0 else WOW); k.p.update(pos=(80, .02, .12 + hop(q, 3, .12)), f=WOW if q < .45 else GLAD, hr=(-.5, -.1, .75), hl=(.5, -.1, .75)); c.lit(11 - 2.75 * n if n < 4 else 0, t, .5 * pf)
        if n: flash(s, t, last, (80, -.2, 1.35), 1. if kid else .5)
        s.shot((80.0, -3.5, 1.35), (80, -.1, 1.28), 34, (80, -2.9, 1.2), (80, -.1, 1.15), t, L)
    return f
@shot
def s02(s, L, w):
    s.use('square', 'baker', 'kbaker', 'c11', 'kid1'); a, b = s.c['baker'], s.c['kbaker']; s.lk = OUT; t0 = w('twenty.') + .15
    def f(t):
        kid = t > t0; a.show(not kid); b.show(kid); q = t - t0; h = b if kid else a; g = ss(t, t0 - .5, t0); h.p.update(pos=(4.5, 4.2, 0), f=mixf(GLAD, BLOW, g) if not kid else dict(mo=.6, sm=-.3, lid=1.), lean=.1 * g if not kid else 0)
        if kid: a_ = .5 * sin(t * 5); b.p.update(yaw=a_, pos=(4.5 + .35 * sin(t * 2.5), 4.2, hop(t, 2, .03)), hr=(-.35, -.5, .35), hl=(.35, -.5, .35), roll=.08 * sin(t * 5))
        h0 = .98 if kid else 1.0; c = s.p['c11']; c.at((4.5 if not kid else 5.5, 3.75, h0 if not kid else .0), .9); c.lit(0 if kid else 11, t); a.p.update(hr=('w', (4.35, 3.8, 1.0)), hl=('w', (4.65, 3.8, 1.0))); s.c['kid1'].p.update(pos=(5.9, 4.9, 0), yaw=-.6, f=JOY if kid else GLAD, hr=('w', (5.4, 4.4, 1.0)) if kid else None); flash(s, t, t0, (4.5, 3.9, 1.1)); s.shot((4.3, -1.2, 1.1), (4.8, 4.3, 1.25 if not kid else .95), 34, t=t, T_=L)
    return f
@shot
def s03(s, L, w):
    s.use('class', 'teach', 'milo', 'pony', 'bob'); a, b, m = s.c['pony'], s.c['teach'], s.c['milo']; s.lk = CL; t0 = w('thirty.') + .2
    def f(t):
        kid = t > t0; a.show(not kid); b.show(kid); m.p.update(pos=(-79.38, -.30, 0), yaw=.45 * ss(t, t0, t0 + .4), f=GLAD if not kid else dict(lid=1., bang=-.2, sm=0, mo=.0, look=(.6, 0)), hl=('w', (-79.1, -.9, .68)), hr=('w', (-79.7, -.9, .68))); a.p.update(pos=(-80.35, 1.6, 0), f=GLAD if t < t0 - .4 else BLOW, hr=('w', (-80.9, 1.1, 1.5))); b.p.update(pos=(-80.62, -.30, hop(t, 2.4, .06)), yaw=-.25, f=JOY, hl=('w', (-80.2, -.8, 1.3 + .12 * sin(t * 15)))); s.c['bob'].p.update(pos=(-77.9, 1.0, 0), yaw=.5, f=GLAD); flash(s, t, t0, (-80.5, .5, 1.1))
        if kid: s.shot((-80, -5.3, 1.3), (-80, -.3, .95), 38, (-80, -4.8, 1.25), None, t - t0, L - t0)
        else: s.shot((-80, -4.6, 1.5), (-80.2, 1., 1.45), 34, t=t, T_=L)
    return f
@shot
def s04(s, L, w):
    s.use('party', 'milo', 'otto', 'c70', 'mom'); m, o, c = s.c['milo'], s.c['otto'], s.p['c70']; s.lk = IN; t0 = w('And'); c.at((80, -.55, .752)); tt = w('ten.')
    def f(t):
        c.lit(70, t); two = t > t0
        if not two: n = ss(t, tt - .1, tt + .1); m.p.update(pos=(79.84, -1.85, hop(t, 2, .04)), yaw=.16, f=JOY if n > .5 else GLAD, hr=(-.40, -.16, .80 + .05 * sin(t * 14)), hl=(.42, -.12, .80) if n > .5 else None, head=(0, 0, .08 * sin(t * 5))); o.p.update(pos=(80.74, .30, 0), yaw=-.22, f=JOY, hl=(.62, -.15, .95 + .06 * sin(t * 9))); s.c['mom'].p.update(pos=(78.3, .9, 0), yaw=.4, f=GLAD); s.shot((79.96, -5.2, 1.02), (79.98, -1.9, 1.24), 33, (79.97, -4.75, 1.05), (79.96, -1.9, 1.26), t, t0)
        else: q = t - t0; o.p.update(pos=(80, .25, hop(q, 1.6, .08)), yaw=0, f=JOY, hr=(-.75, -.15, 1.05 + .1 * sin(q * 9)), hl=(.75, -.15, 1.05 - .1 * sin(q * 9))); m.p.update(pos=(80.92, -.30, 0), yaw=-.35, f=GLAD); s.c['mom'].p.update(pos=(79., .3, 0), yaw=.5, f=GLAD); flash(s, t, w('seventy.'), (80, 0, 2.1)); s.shot((80.1, -3.9, 1.95), (80.16, 0, 1.36), 31, (80.12, -3.4, 2.0), None, q, L - t0)
    return f
@shot
def s05(s, L, w):
    s.use('party', 'milo', 'otto', 'c70', 'mom'); c = s.p['c70']; c.at((80, -.55, .752)); s.lk = IN; t0 = w('Mom'); o, m = s.c['otto'], s.c['mom']
    def f(t):
        c.lit(70 * ss(t, 0, .5), t); o.p.update(pos=(80, .45, 0), f=WOW if t < t0 else dict(SLY, look=(-.8, 0))); m.p.update(pos=(79.1, .0, 0), yaw=.55, f=dict(GLAD, mo=jaw(t, t0, L - .2), bang=-.2)); s.c['milo'].p.update(pos=(80.95, .1, 0), yaw=-.5, f=WOW)
        if t < t0: s.shot((80.5, -1.95, 1.12), (80.02, -.45, 1.20), 30, (79.5, -1.95, 1.3), None, t, t0)
        else: m.p['hl'] = ('w', (79.55, -.45, 1.18 + .05 * sin(t * 12))); s.shot((80.0, -3.6, 1.5), (79.6, .1, 1.45), 36, t=t, T_=L)
    return f
@shot
def s06(s, L, w):
    s.use('party', 'otto', 'c70', 'milo'); o, c = s.c['otto'], s.p['c70']; c.at((80, -.62, .752)); s.lk = IN; t0 = w('big,')
    def f(t): g = ss(t, t0, L - .15); c.lit(70, t, -.25 * g); j = sin(t * 30) * .006 * g; o.p.update(pos=(80 + j, .35, 0), k=1 + .07 * g, lean=-.22 * g, sq=1 + .05 * g, head=(-.12 * g, 0, 0), f=mixf(GLAD, dict(lid=1.15, brow=.6, mo=.35, mw=.5, sm=0.), ss(t, t0, t0 + .2))); s.c['milo'].p.update(pos=(81.0, .2, 0), yaw=-.6, f=WOW); s.shot((80, -3.2, 1.30), (80, .2, 1.45), 36, (80, -2.35, 1.35), (80, .2, 1.58), t, L)
    return f
@shot
def s07(s, L, w):
    s.use('party', 'otto', 'baby', 'c70', 'milo', 'mom'); o, b, c, m = s.c['otto'], s.c['baby'], s.p['c70'], s.c['milo']; c.at((80, -.62, .752)); s.lk = IN; t1 = .38
    def f(t):
        g = ss(t, 0, .3); c.lit(70 * (1 - g), t, .9); kid = t > t1; o.show(not kid); b.show(kid); o.p.update(pos=(80, .30, 0), lean=.34 * g, k=1.06 - .35 * g, f=BLOW); q = t - t1; b.p.update(pos=(80.52, -.72, .76 + hop(q, 3, .10) * math.exp(-q * 2)), yaw=-.12, f=WOW if q < .6 else dict(lid=1., mo=0, sm=.5), hr=(-.3, -.15, .30), hl=(.3, -.15, .30)); m.p.update(pos=(81.15, .05, 0), yaw=-.5, f=WOW, hr=('w', (80.86, -.3, 1.02)), hl=('w', (81.34, -.35, 1.02)), lean=-.08); s.c['mom'].p.update(pos=(79.0, .1, 0), yaw=.5, f=WOW, hr=('w', (78.8, -.35, 1.55)), hl=('w', (79.25, -.35, 1.55))); flash(s, t, t1, (80.3, -.5, 1.3), 1.4); s.shot((80.2, -4.6, 1.45), (80.25, 0, 1.2), 34, (80.25, -3.9, 1.35), None, t, L)
    return f
@shot
def s08(s, L, w):
    s.use('party', 'baby', 'c70', 'milo'); b = s.c['baby']; c = s.p['c70']; c.at((79.45, -.45, .752)); s.lk = IN; t0 = w('With')
    def f(t): c.lit(0); g = ss(t, t0, t0 + .15); b.p.update(pos=(80.05, -.75, .752), yaw=.05, head=(0, .25 * sin(t * 3) * (1 - g), .15 * sin(t * 2.2)), f=dict(WOW if t < t0 else SLY, brow=.3 + .5 * g * abs(sin(t * 9))), hr=(-.24, -.15, .20), hl=(.24, -.15, .20 + .18 * g)); s.c['milo'].p.update(pos=(80.9, .3, 0), yaw=-.5, f=WOW); z = ss(t, t0 - .05, t0 + .1); s.shot((80.03, lerp(-2.5, -2.15, z), 1.15), (80.06, -.7, lerp(1.08, 1.15, z)), 40)
    return f
@shot
def s09(s, L, w):
    s.use('square', 'baby', 'mayor', 'hat'); b, m, h = s.c['baby'], s.c['mayor'], s.p['hat']; s.lk = OUT; t0 = w('hat.') - .15
    def f(t):
        k = ss(t, 0, .35); e = t > t0; m.p.update(pos=(.45, .6, 0), yaw=-.15, f=WOW if t > .35 else GLAD, hr=('w', (.15, .1, 1.95)) if t > .4 else None, hl=('w', (.85, .1, 1.95)) if t > .4 else None); H = on_head(m); b.p.update(pos=(-.40, -.35, .0), yaw=.2, k=1.15, f=dict(arc=1., mo=.55 * abs(sin(t * 16)), sm=.3) if e else GLAD); p = b.M_root() @ Vector((.0, -.36, .50)); q = ss(t, .15, .5); z = H.translation; r = 1 - .55 * ss(t, t0, L); h.root.matrix_basis = T(lerp(z.x, p.x, q), lerp(z.y, p.y, q), lerp(z.z, p.z, q) + .6 * q * (1 - q)) @ R('X', 1.0 * q) @ Sc(r, r, r); b.p['hr'] = ('w', tuple(p + Vector((-.17 * r, .03, 0)))) ; b.p['hl'] = ('w', tuple(p + Vector((.17 * r, .03, 0)))); s.shot((-.1, -4.3, .9), (.02, .1, 1.05), 33, (-.2, -3.4, .85), (-.12, .1, .92), t, L)
    return f
@shot
def s10(s, L, w):
    s.use('square', 'baby', 'milo', 'dog'); b, m, d = s.c['baby'], s.c['milo'], s.p['dog']; s.lk = OUT
    def f(t):
        x = -2.2 + 3.1 * t; z = hop(t, 3.2, .16); d.root.matrix_basis = T(x, -1.2, z) @ R('Z', pi / 2) @ R('X', .16 * sin(t * 20)); d.hd.matrix_basis = T(0, -.48, .74) @ R('X', .2 * sin(t * 20 + 1)); d.tail.matrix_basis = T(0, .42, .68) @ R('X', -.7) @ R('Y', .6 * sin(t * 25))
        for i, l in enumerate(d.legs): l.matrix_basis = T((-1) ** i * .13, -.30 if i < 2 else .30, .40) @ R('X', .8 * sin(t * 20 + (0 if i < 2 else 2.4)))
        b.p.update(pos=(x - .05, -1.2, .70 + z * 1.15), yaw=pi / 2 - .6, k=1.1, f=JOY, hr=(-.35, -.05, .48 + .08 * sin(t * 18)), hl=(.22, -.25, .15), roll=.12 * sin(t * 20)); walk(m, t, (-3.5, -.7), (-3.5 + 3.1 * L, -.7), L, 2.2, run=True); m.p['f'] = YELL; m.p['hr'] = (-.3, -.6, .5); m.p['hl'] = (.3, -.6, .5); s.shot((x - .1, -6.9, .62), (x - .38, -1., 1.32), 33)
    return f
@shot
def s11(s, L, w):
    s.use('square', 'baby', 'milo', 'bus'); b, m = s.c['baby'], s.c['milo']; s.lk = OUT
    def f(t): y = 3.2 - 2.7 * t; j = .05 * abs(sin(t * 18)); s.p['bus'].root.matrix_basis = T(.2 * sin(t * 3), y, j) @ R('Z', .10 * sin(t * 3)) @ R('Y', .05 * sin(t * 6)); b.p.update(pos=(.2 * sin(t * 3), y - 1.2, 2.12 + j), k=1.35, f=JOY if t < .9 else WOW, hr=(-.34, -.1, .50 + .07 * sin(t * 17)), hl=(.34, -.1, .50 - .07 * sin(t * 17))); walk(m, t, (1.7, 4.6), (1.7, 4.6 - 2.7 * L), L, 2.2, run=True); m.p['f'] = YELL; m.p['hr'] = (-.3, -.55, .6); m.p['hl'] = (.3, -.55, .6); s.shot((-.5, -7.6, .6), (.35, 0, 1.75), 30, shake=.01)
    return f
@shot
def s12(s, L, w):
    s.use('home', 'milo', 'c70', 'biscotti'); m, c, b = s.c['milo'], s.p['c70'], s.c['biscotti']; s.lk = OUT; t0 = w('sing.') - .1
    def f(t): on = t > t0; c.at((40, -.92, .58 + .02 * sin(t * 3)), .5); m.p.update(pos=(40, -.35, 0), f=YELL if on else dict(SADF, look=(0, -.6)) if t < 1.6 else dict(WOW, mo=.2), hr=('w', (39.72, -.85, .70)), hl=('w', (40.28, -.85, .70)), head=(-.18 if on else .08, 0, .05 * sin(t * 4))); c.lit(1 * ss(t, t0 + .15, t0 + .3), t); b.p.update(pos=(41.1, -.8, 0), yaw=-.5, f=dict(lid=1., look=(-.7, .4)), head=(-.2, 0, .1 * sin(t * 3))); on and notes(s, (40, -.6, 1.55), t, .8); s.shot((40.25, -4.0, 1.1), (40.15, -.4, 1.02), 35, (40.2, -3.4, 1.15), None, t, L)
    return f
@shot
def s13(s, L, w):
    s.use('home', 'milo', 'biscotti', 'mail', 'mayor'); m, b = s.c['milo'], s.c['biscotti']; s.lk = OUT
    def f(t):
        q = clamp(t - w('badly.'), 0, 9); j = .02 * sin(t * 40); m.p.update(pos=(39.85, -1.0, 0), f=YELL, head=(-.22 + j, .1 * sin(t * 6), .18 * sin(t * 5)), hr=(-.6, -.2, .75), hl=(.6, -.2, .75), sq=1 + .03 * sin(t * 20)); notes(s, (39.85, -1.1, 1.45), t * 1.3, 1.0)
        for n, x, y in (('mail', 38.75, .7), ('mayor', 41.0, .8)): h = s.c[n]; z = h.leg + h.torso + .22; h.p.update(pos=(x, y, 0), yaw=.3 if x < 40 else -.3, f=dict(sqz=1, grit=1, bang=.5), hr=(-.42, -.06, h.torso + .22), hl=(.42, -.06, h.torso + .22), roll=.06 * sin(t * 14))
        b.p.update(pos=(40.75, -1.1, 0), roll=1.5 * ss(q, 0, .15), yaw=-.3, f=dict(lid=.15), wings=(.9, .9)); s.shot((39.9, -5.8, 1.15), (39.95, -.8, 1.15), 34, (39.9, -5.0, 1.15), None, t, L)
    return f
@shot
def s14(s, L, w):
    s.use('party', 'baby', 'c70', 'milo'); b, c, m = s.c['baby'], s.p['c70'], s.c['milo']; c.at((79.55, -.6, .752), .9); s.lk = IN; P = [w('One') + .15, w('Two') + .15, w('Three!')]; t0 = w('Now')
    def f(t): n = sum(t > p for p in P); last = max([p for p in P if t > p], default=-9); c.lit(sum(ss(t, p, p + .12) for p in P), t); g = math.exp(-(t - last) * 8) if n else 0; x = 80.15 + .25 * ss(t, t0, L); b.p.update(pos=(x, -.75, .752 + hop(t - t0, 3, .05) * (t > t0)), k=1 + .05 * n + .12 * g, f=WOW if t < t0 else JOY, legs=(.5 * sin(t * 16), -.5 * sin(t * 16)) if t > t0 else (0, 0), hr=(-.3, -.12, .3), hl=(.3, -.12, .3), roll=.14 * sin(t * 8) * (t > t0)); m.p.update(pos=(81.0, .15, 0), yaw=-.45, f=YELL if (t - last) < .35 else GLAD); n and flash(s, t, last, (x, -.8, 1.3), .5); s.shot((79.95, -4.1, 1.4), (79.95, -.5, 1.15), 35, (80.05, -3.7, 1.35), None, t, L)
    return f
@shot
def s15(s, L, w):
    s.use('home', 'baby', 'milo', 'mom'); b, m = s.c['baby'], s.c['milo']; s.lk = OUT; t0 = w('Now') - .1
    def f(t):
        if t < t0: m.p.update(pos=(40, -.6, 0), f=WOW, hr=('w', (39.75, -1.0, 1.15)), hl=('w', (40.25, -1.0, 1.15))); b.show(False); s.shot((40, -2.5, 1.2), (40, -.6, 1.15), 42)
        else: b.show(True); q = t - t0; T2 = L - t0; walk(b, q, (40.2, 1.0), (40.0, -3.6), T2, 3.2, run=True); b.p.update(k=1.3, f=JOY, hr=(-.4, -.1, .42), hl=(.4, -.1, .42)); walk(m, q, (40.9, 2.0), (40.8, -1.2), T2, 2.3, run=True); m.p['f'] = YELL; m.p['hr'] = (-.3, -.55, .55); m.p['hl'] = (.3, -.55, .55); s.shot((39.75, -5.4, .30), (40.15, 0, .85), 28, shake=.008)
    return f
@shot
def s16(s, L, w):
    a, b_ = w('fountain.') - .75, w('wedding!') - .75; s.use('square', 'baby', 'milo', 'c70', 'baker', 'bob', 'pony', 'arch', 'hat'); b, m, c = s.c['baby'], s.c['milo'], s.p['c70']; s.lk = OUT
    def f(t):
        k = 0 if t < a else 1 if t < b_ else 2; place = ('square', 'square', 'park')[k]; s.town.use(place); [s.c[n].show(n == 'baker' and k == 0 or k == 2 and n != 'baker') for n in ('baker', 'bob', 'pony')]; s.p['arch'].show(k == 2); s.p['hat'].show(k == 2); q = t - (0, a, b_)[k]; T2 = (a, b_ - a, L - b_)[k]; S, E, S2, E2, cam, tg, le = (((2.9, 5.1), (6.7, 4.9), (1.5, 5.4), (5.4, 5.2), (3.6, .4, 1.1), (3.4, 5.2, 1.15), 32), ((-2.4, 1.6), (2.4, 1.3), (-3.9, 1.8), (.9, 1.6), (.2, -2.8, .8), (.1, 2.5, 1.1), 30), ((-40.0, 1.8), (-40.15, -2.9), (-39.7, 3.4), (-39.6, -1.0), (-40.0, -6.6, 1.0), (-40, 0, 1.45), 30))[k]
        walk(b, q, S, E, T2, 3.2, run=True); b.p.update(k=1.45, f=JOY); b.p['hr'] = (-.4, -.1, .42); b.p['hl'] = (.4, -.1, .42); walk(m, q, S2, E2, T2, 2.3, run=True); m.p['f'] = YELL; m.p['hr'] = (-.3, -.5, .36); m.p['hl'] = (.3, -.5, .36); p = m.M_root() @ Vector((0, -.66, .74)); c.at(tuple(p), .55); c.lit(5 + k, t)
        if k == 0: s.c['baker'].p.update(pos=(2.6, 6.1, 0), f=WOW, hr=(-.6, -.1, 1.), hl=(.6, -.1, 1.), yaw=.2 * sin(t * 9))
        if k == 1: s.splash.tick((q * 1.6) % .8, (b.p['pos'][0], b.p['pos'][1], .15), .9, 1.)
        if k == 2: B_, P_ = s.c['bob'], s.c['pony']; B_.p.update(pos=(-40.95, -.3, 0), yaw=.5, f=WOW, hl=('w', (-40.6, -.7, 1.7))); P_.p.update(pos=(-39.0, -.3, 0), yaw=-.5, f=JOY); s.p['hat'].root.matrix_basis = on_head(B_, .05); s.p['arch'].root.matrix_basis = T(-40, .2, 0)
        k == 1 and (cam := (b.p['pos'][0] - .7, -4.4, 1.0), tg := (b.p['pos'][0] - .85, 2.5, 1.10)); k == 0 and (cam := (b.p['pos'][0] - .6, -1.2, 1.1), tg := (b.p['pos'][0] - .75, 5.2, 1.12)); s.shot(cam, tg, le, shake=.006)
    return f
@shot
def s17(s, L, w):
    s.use('home', 'baby', 'boy', 'c70', 'milo'); b, y, c, m = s.c['baby'], s.c['boy'], s.p['c70'], s.c['milo']; s.lk = OUT; P = [w('Eight!'), w('Nine!'), w('Ten!')]
    def f(t): n = sum(t > p for p in P); last = max([p for p in P if t > p], default=-9); g = math.exp(-(t - last) * 8) if n else 0; big = n == 3; b.show(not big); y.show(big); c.at((39.45, -.95, .60), .5); c.lit(7 + sum(ss(t, p, p + .1) for p in P), t); b.p.update(pos=(40.45, -.8, hop(t, 3, .1)), k=1.5 + .22 * n + .15 * g, f=WOW); y.p.update(pos=(40.45, -.8, 0), k=1 + .1 * g, f=WOW); m.p.update(pos=(39.35, -.35, 0), yaw=.25, f=YELL, hr=('w', (39.1, -.85, .72)), hl=('w', (39.6, -.85, .72)), head=(-.15, .3, 0)); n and flash(s, t, last, (40.45, -.9, 1.2), .6 + .5 * big); s.shot((39.95, -5.3, 1.2), (39.97, -.6, 1.02), 35, shake=.004)
    return f
@shot
def s18(s, L, w):
    s.use('home', 'boy', 'milo', 'c70'); y, m, c = s.c['boy'], s.c['milo'], s.p['c70']; s.lk = OUT; t0, t1 = w('He'), w('Just')
    def f(t):
        c.at((39.1, -1.6, .0), .6); c.lit(10, t); y.p.update(pos=(40.38, -.7, 0), yaw=-.55, f=dict(lid=1., mo=0, sm=.7) if t < t1 else JOY, head=(0, 0, .05)); m.p.update(pos=(39.55, -.7, 0), yaw=.55, f=WOW if t < t1 else GLAD)
        if t < t0: s.shot((40.3, -2.9, 1.2), (40.38, -.7, 1.13), 42, (40.3, -2.6, 1.2), None, t, t0)
        else: z = ss(t, t1, t1 + .3); s.shot((39.97, -5.0, 1.2), (39.97, -.6, 1.0), 38, (39.97, -4.4, 1.2), None, t - t0, L - t0)
    return f
@shot
def s19(s, L, w):
    s.use('home', 'boy', 'milo', 'c70'); y, m = s.c['boy'], s.c['milo']; s.lk = OUT
    def f(t): s.p['c70'].at((39.45, -1.2, .64), .55); s.p['c70'].lit(10, t); q = ss(t, 0, .2); y.p.update(pos=(40.2, -.7, 0), yaw=-.15, f=dict(lid=1., bang=-.35, brow=.3, mo=jaw(t, .1, L - .2), sm=.2), hl=('w', (40.62, lerp(-.9, -1.3, q), lerp(.8, 1.25, q))), head=(0, -.1, .06)); m.p.update(pos=(39.45, -.5, 0), yaw=.5, f=WOW, hr=('w', (39.25, -1., .7)), hl=('w', (39.65, -1., .7))); s.shot((40.1, -3.0, 1.2), (40.08, -.7, 1.1), 40, (40.15, -2.5, 1.25), (40.17, -.7, 1.15), t, L)
    return f
@shot
def s20(s, L, w):
    s.use('home', 'boy', 'milo', 'note'); y, m, n = s.c['boy'], s.c['milo'], s.p['note']; s.lk = OUT; t0 = w('note')
    def f(t): q = ss(t, t0, t0 + .5); j = sin(t * 28) * .04 * (1 - q); p = (39.95 + j, -1.15, .42 + .78 * q); y.p.update(pos=(40.1, -.7, 0), f=dict(lid=.6, look=(-.2, -1), mo=.0, sm=.4) if q < .5 else JOY, roll=.10 * sin(t * 13) * (1 - q), hr=('w', (p[0] - .03, p[1] + .10, p[2] - .12)), head=(.18 * (1 - q), 0, 0)); n.root.matrix_basis = T(*p) @ R('Y', .1 * sin(t * 4)) @ Sc(*[.2 + .55 * q] * 3); m.p.update(pos=(39.25, -.3, 0), yaw=.5, f=WOW); s.shot((40.0, -4.5, 1.1), (39.85, -.7, .97), 38, (40, -4.0, 1.1), None, t, L)
    return f
@shot
def s21(s, L, w):
    s.use('home', 'boy', 'milo', 'note'); m, n, y = s.c['milo'], s.p['note'], s.c['boy']; s.lk = OUT
    def f(t): n.root.matrix_basis = T(40, -1.2, 1.12) @ R('Y', .04 * sin(t * 2)) @ R('X', -.06); m.p.update(pos=(39.6, -.3, 0), yaw=.2, f=dict(lid=1., look=(.4, -.5), mo=0, sm=.2), hr=('w', (39.71, -1.13, 1.0))); y.p.update(pos=(40.5, -.3, 0), yaw=-.2, f=dict(lid=1., look=(-.4, -.4), sm=.7), hl=('w', (40.29, -1.13, 1.0))); s.shot((40, -3.0, 1.1), (40, -1.0, .98), 40, (40, -2.7, 1.08), (40, -1.0, .96), t, L)
    return f
@shot
def s22(s, L, w):
    s.use('home', 'boy', 'milo', 'tears'); m, y = s.c['milo'], s.c['boy']; s.lk = OUT; t0 = w('He') + .1
    def f(t):
        h = ss(t, t0 + .2, t0 + .6); m.p.update(pos=(39.78 + .02 * h, -.7, 0), yaw=.1 + .75 * h, f=dict(lid=1.0, bang=-.5, brow=.4, mo=0., sm=-.5 + 1.3 * ss(t, t0, t0 + .3), arc=1. if h > .6 else 0.), head=(0, 0, .12 * h)); y.p.update(pos=(40.75 - .45 * h, -.62, 0), yaw=-.9, f=JOY, head=(0, 0, -.12 * h))
        if h > .1: m.p['hl'] = ('w', (40.35, -1.0, .88)); y.p['hr'] = ('w', (39.75, -1.02, .80)); y.p['hl'] = ('w', (39.9, -.4, .9))
        s.p['tears'].root.matrix_basis = face_at(m, 0, -.045 - .03 * ((t * .8) % 1)); z = ss(t, t0, t0 + .4); s.shot((lerp(39.8, 40, z), lerp(-2.1, -3.9, z), 1.2), (lerp(39.8, 40, z), -.7, 1.1), 40)
    return f
@shot
def s23(s, L, w):
    s.use('park', 'boy', 'milo', 'puddle', 'biscotti'); m, y = s.c['milo'], s.c['boy']; s.lk = OUT; t0 = w('We') - .05
    def f(t):
        for h, x, dx in ((m, -44.0, -40.45), (y, -43.2, -39.55)):
            if t < t0: h.p.update(pos=(x, 2.9, 3.72 + hop(t + x, 2, .05)), legs=(1.35, 1.35), f=JOY, hr=(-.6, -.1, .8 + .1 * sin(t * 12 + x)), hl=(.6, -.1, .8 - .1 * sin(t * 12 + x)))
            else: q = (t - t0) / max(.1, L - t0); j = abs(sin((t - t0) * 4.2 + (.5 if h is y else 0))); h.p.update(pos=(dx, -1.6, .75 * j), legs=(.5 * j, -.5 * j), f=JOY, hr=(-.65, -.1, .7 + .25 * j), hl=(.65, -.1, .7 + .25 * j), roll=.1 * sin(t * 6 + x))
        if t < t0: s.p['puddle'].show(False); s.c['biscotti'].p.update(pos=(-43.6, 2.6, 4.5), wings=(1.2 + .5 * sin(t * 25),) * 2, f=GLAD and dict(lid=1.1)); s.shot((-43.5, -2.2, 3.4), (-43.6, 3, 4.2), 32, (-43.3, -1.8, 3.9), None, t, t0)
        else: s.p['puddle'].show(True); s.p['puddle'].at((-40, -1.9, .02), k=1.9); s.splash.tick(((t - t0) * 1.34 + .35) % .75, (-40, -1.9, .05), 1.3, 1.); s.c['biscotti'].p.update(pos=(-38.5, -1.5, 0), yaw=-.5, f=dict(lid=1.1, look=(-.5, .3))); s.shot((-40, -6.0, .65), (-40, -1.5, 1.12), 33, t=t, T_=L)
    return f
@shot
def s24(s, L, w):
    s.use('party', 'boy', 'otto', 'milo', 'c70'); y, o, m, c = s.c['boy'], s.c['otto'], s.c['milo'], s.p['c70']; c.at((80, -.62, .752), .85); s.lk = DUSK; t1 = L - .75
    def f(t): k = ss(t, .6, t1); old = t > t1; y.show(not old); o.show(old); c.lit(10 + 60 * k, t); q = t - t1; y.p.update(pos=(80.72, .25, 0), yaw=-.2, k=1 + .28 * k, f=dict(arc=1., mo=0, sm=.8), head=(0, 0, .08 * sin(t * 2))); o.p.update(pos=(80.72, .35, 0), yaw=-.2, k=1 + .08 * math.exp(-q * 6), f=JOY); m.p.update(pos=(79.3, .2, 0), yaw=.25, f=dict(YELL, mo=.35 + .4 * abs(sin(t * 3))) if not old else GLAD, head=(-.1, 0, .1 * sin(t * 2.4))); not old and notes(s, (79.5, -.1, 1.5), t * .5, .7); flash(s, t, t1, (80.6, -.1, 1.5), .9); s.shot((80, -4.9, 1.6), (80.02, 0, 1.2), 33, (80, -4.1, 1.55), (80.02, 0, 1.25), t, L)
    return f
@shot
def s25(s, L, w):
    s.use('party', 'otto', 'milo', 'c70'); o, m, c = s.c['otto'], s.c['milo'], s.p['c70']; c.at((80.9, .1, .752), .8); s.lk = DUSK | dict(lamps=[((80.7, -1.6, 1.9), (1, .62, .28), 1.7), ((79, -2.6, 2.4), (1, .6, .35), 1.1)])
    def f(t): c.lit(70, t); h = ss(t, .1, .5); o.p.update(pos=(80.22, -1.5, 0), yaw=-.25, f=dict(JOY, mo=jaw(t, 0, 1.0)), lean=.06 * h, hr=('w', (79.80, -2.0, .92)) , head=(.05, -.1, .12 * h)); m.p.update(pos=(79.42, -1.75, 0), yaw=.35, f=dict(arc=1., mo=0, sm=1.), hl=('w', (79.85, -2.1, .80)), head=(0, .1, .22 * h)); s.shot((79.85, -5.4, 1.35), (79.86, -1.5, 1.15), 38, (79.85, -4.9, 1.35), None, t, L)
    return f
@shot
def s26(s, L, w):
    s.use('party', 'otto', 'milo', 'c11', 'mom'); c = s.p['c11']; c.at((80, -.85, .752), 1.15); s.lk = IN; m = s.c['milo']
    def f(t): c.lit(11, t); m.p.update(pos=(80, .02, .14 + hop(t, 2.2, .06)), f=GLAD, hr=(-.5, -.15, .75), hl=(.5, -.15, .75)); s.c['otto'].p.update(pos=(80.95, .5, 0), yaw=-.3, f=JOY, hr=('w', (80.6, 0, 1.2)), hl=('w', (80.9, 0, 1.2 + .08 * sin(t * 16)))); s.c['mom'].p.update(pos=(79.1, .5, 0), yaw=.3, f=JOY, hl=('w', (79.4, 0, 1.2))); s.shot((80, -5.0, 1.35), (80, 0, 1.2), 33, (80, -4.3, 1.3), None, t, L)
    return f
@shot
def s27(s, L, w):
    s.use('party', 'otto', 'milo', 'c11', 'mom'); c = s.p['c11']; c.at((80, -.85, .752), 1.15); s.lk = IN; m, o, t0 = s.c['milo'], s.c['otto'], w('big,')
    def f(t): g = ss(t, t0, L - .1); c.lit(11, t, -.25 * g); m.p.update(pos=(80 + .006 * sin(t * 32) * g, .02, .14), k=1 + .09 * g, lean=-.2 * g, head=(-.1 * g, 0, 0), f=mixf(GLAD, dict(lid=1.15, brow=.6, mo=.35, mw=.5, sm=0.), ss(t, t0, t0 + .2))); o.p.update(pos=(80.95, .45, 0), yaw=-.3, f=GLAD if g < .2 else WOW, hr=(-.66, -.10, 1.02 + .08 * sin(t * 20) if g > .2 else .4), hl=(.66, -.10, 1.02 - .08 * sin(t * 20) if g > .2 else .4)); s.c['mom'].p.update(pos=(79.1, .5, 0), yaw=.3, f=GLAD if g < .3 else WOW); s.shot((80, -3.2, 1.2), (80, 0, 1.25), 34, (80, -2.3, 1.25), (80.05, 0, 1.32), t, L)
    return f
@shot
def s28(s, L, w):
    s.use('party', 'otto', 'milo', 'bmilo', 'c11', 'mom'); c = s.p['c11']; c.at((79.72, -.75, .752), 1.15); s.lk = IN; m, o, b = s.c['milo'], s.c['otto'], s.c['bmilo']; t1 = .40
    def f(t): kid = t > t1; g = ss(t, 0, .3); m.show(not kid); b.show(kid); c.lit(11 * (1 - g), t, .9); q = t - t1; m.p.update(pos=(80, .02, .14), lean=.3 * g, k=1.08 - .4 * g, f=BLOW); z = ss(q, .8, 1.); b.p.update(pos=(80.22, -.80, .752 + hop(q, 3, .1) * math.exp(-q * 2)), k=1.12, f=WOW if q < .9 else dict(lid=1., mo=0., sm=.9, bang=-.3, brow=.3), head=(0, 0, .14 * z), hr=(-.26, -.12, .25), hl=(.26, -.12, .25 + .28 * z)); o.p.update(pos=(80.95, .45, 0), yaw=-.3, f=WOW, hr=('w', (80.65, 0, 1.62)), hl=('w', (81.2, 0, 1.62))); s.c['mom'].p.update(pos=(79.1, .5, 0), yaw=.3, f=WOW, hr=('w', (78.9, .05, 1.6)), hl=('w', (79.35, .05, 1.6))); flash(s, t, t1, (80.2, -.6, 1.3), 1.2); s.shot((80.05, -3.3, 1.25), (80.1, -.1, 1.22), 34, (80.15, -2.4, 1.15), (80.18, -.6, 1.12), max(0, q - .3), L - t1 - .3)
    return f
# id: (start word/second, camera, target, lens, camera at the end) ; None = back to the main camera
CUTS = {'01': [('one', (81.0, -2.5, 1.5), (80.05, -.1, 1.2), 38, (80.7, -2.3, 1.45)), ('younger.', None)], '02': [(0., (3.25, .55, 1.15), (3.3, 2.6, 1.14), 40, (3.28, .95, 1.17)), ('The', None), ('Now', (4.5, .7, .95), (4.5, 4.2, .98), 34, (4.5, 1.1, .97))], '03': [('me.', (-79.75, -2.3, 1.2), (-79.4, -.3, 1.14), 42, (-79.7, -2.1, 1.2))], '04': [('seventy.', (80.5, -2.5, 2.05), (80.02, .2, 1.52), 34, (80.3, -2.2, 2.05))],
 '06': [('breath...', (80, -1.85, 1.62), (80, .2, 1.62), 42, (80, -1.55, 1.62))], '07': [(.85, (81.0, -2.4, 1.3), (81.1, .05, 1.22), 42, (81.0, -2.2, 1.3))], '12': [('And', (39.75, -2.5, 1.35), (40, -.35, 1.12), 42, (39.85, -2.3, 1.3)), ('sing.', None)], '13': [('badly.', (39.5, -2.2, 1.7), (38.8, .7, 1.55), 36, (39.4, -2.0, 1.65))],
 '17': [('Ten!', (40.35, -2.9, 1.2), (40.45, -.8, 1.05), 38, (40.4, -2.6, 1.2))], '24': [('sixty', (78.9, -1.9, 1.55), (79.35, .2, 1.28), 38, (79.0, -1.8, 1.5)), ('Very,', (80.7, -2.5, 1.5), (80, -.6, 1.3), 38, (80.4, -2.4, 1.45)), ('slowly.', None)], '25': [('said', (80.0, -3.7, 1.55), (80.2, -1.5, 1.55), 42, (80.05, -3.5, 1.55))], '26': [('Eleven', (80.7, -2.9, 1.25), (80, -.6, 1.15), 36, (80.4, -2.7, 1.2))], '27': [('breath...', (81.0, -2.3, 1.6), (80.97, .45, 1.55), 36, (81.0, -2.0, 1.6))]}
# id: (who, x, y, yaw, face, cheering)
CROWD = {'01': [('mail', 79.05, 1.35, .3, JOY, 1), ('milo', 80.72, .62, -.35, JOY, 1), ('bob', 78.4, 2.2, .3, JOY, 1), ('mayor', 81.75, 2.1, -.3, GLAD, 1)], '02': [('milo', 3.3, 2.6, .10, dict(SLY, mo=.3, blush=1.), 0), ('mail', 2.6, 6.2, .3, JOY, 1), ('pony', 6.9, 5.7, -.4, JOY, 1)], '04': [('mail', 78.35, 1.6, .3, JOY, 1), ('pony', 81.75, 1.6, -.3, JOY, 1)], '09': [('bob', -1.7, 2.2, .3, WOW, 0), ('pony', 1.9, 2.0, -.3, WOW, 0), ('mail', 2.9, 2.6, -.4, JOY, 0)], '10': [('kid1', -3.4, 1.3, .2, JOY, 1), ('pony', -1.5, 1.5, .1, JOY, 1), ('bob', .7, 1.3, -.1, WOW, 1), ('mayor', 2.3, 1.5, -.2, WOW, 1), ('beard', 3.9, 1.4, -.2, JOY, 1)], '11': [('beard', -2.1, 2.5, .5, WOW, 1), ('pony', -2.9, 1.4, .6, WOW, 1), ('kid1', 2.6, 1.0, -.5, WOW, 1)], '15': [('mail', 38.5, 1.1, .3, WOW, 1), ('pony', 41.95, 1.0, -.3, WOW, 1)], '26': [('mail', 78.35, 1.6, .3, JOY, 1), ('pony', 81.75, 1.6, -.3, JOY, 1)], '27': [('mail', 78.35, 1.6, .3, JOY, 0), ('pony', 81.75, 1.6, -.3, JOY, 0)], '28': [('mail', 78.35, 1.6, .3, WOW, 1), ('pony', 81.75, 1.6, -.3, WOW, 1)]}
def wrap(i, g):
    def start(s, L, w):
        f = g(s, L, w); cr = [c for c in CROWD.get(i, []) if c[0] not in s.on]; ct = [(w(c[0]) - .04 if isinstance(c[0], str) else c[0], *c[1:]) for c in CUTS.get(i, [])]
        for c in cr: s.on.append(c[0]); s.c[c[0]].show(True)
        def h(t):
            f(t)
            for k, (n, x, y, yaw, fc, ch) in enumerate(cr): o = s.c[n]; z = o.torso * 1.25; a = .10 * sin(t * 13 + k * 2); o.p.update(pos=(x, y, hop(t + k * .17, 2.4, .10) if ch else 0), yaw=yaw, f=fc, hr=(-.50, -.14, z + a) if ch else None, hl=(.50, -.14, z - a) if ch else None, head=(0, 0, .07 * sin(t * 4 + k)))
            b = max([k for k, c in enumerate(ct) if t >= c[0]], default=-1)
            if b >= 0 and ct[b][1]: c = ct[b]; e = ct[b + 1][0] if b + 1 < len(ct) else L; s.shot(c[1], c[2], c[3], c[4], None, t - c[0], e - c[0])
        return h
    return start
SHOTS.update({i: wrap(i, g) for i, g in list(SHOTS.items())})
def light(s):
    """same light in Blender as in the cover: warm low sun, blue sky, warm lamps, shallow focus"""
    o = s.finish; s.lk = OUT; P = []
    for i in range(2): d = bpy.data.lights.new('lamp', 'POINT'); d.shadow_soft_size = .18; q = bpy.data.objects.new('lamp', d); bpy.context.scene.collection.objects.link(q); P.append(q)
    def fin(t, **k):
        o(t, **k); q = s.lk; en, wk = q['eev']; s.sky.last = None; s.sky.l.data.energy = en; s.sky.l.data.color = (1, .85, .64); s.sky.l.data.angle = .05; s.sky.l.rotation_euler = (-Vector(q.get('sun', (-.4, -.8, .5)))).to_track_quat('-Z', 'Y').to_euler(); s.sky.k.default_value = wk
        if 'sky' in q: s.sky.e[1].color = (*q['sky'][0], 1); s.sky.e[0].color = (*q['sky'][1], 1)
        L = q.get('lamps', [])
        for i, p in enumerate(P):
            p.hide_render = i >= len(L)
            if i < len(L): p.location = L[i][0]; p.data.color = L[i][1]; p.data.energy = 60 * L[i][2]
        c = s.cam; M = c.matrix_basis if c.parent is None else c.matrix_world; E = c.location; F = c.rotation_quaternion @ Vector((0, 0, -1)); D = [d for n in s.on if n in ('milo', 'otto', 'baby', 'boy', 'bmilo', 'kbeard', 'beard', 'baker', 'kbaker') for d in [(Vector((s.c[n].p['pos'][0], s.c[n].p['pos'][1] - .2, E.z)) - E).dot(F)] if d > .8] if s.on else []
        c.data.dof.use_dof = True; c.data.dof.focus_distance = min(D) if D else 2.; c.data.dof.aperture_fstop = 2.8; s.focus = c.data.dof.focus_distance
    s.finish = fin
SFX = {'01': [('candle', 'whoosh', .5), ('blow', 'whoosh', .5), ('one', 'whoosh', .5), ('younger.', 'pop', 1.)], '02': [('twenty.', 'pop', 1.), ('big.', 'boing', .8)], '03': [('thirty.', 'pop', 1.), ('me.', 'giggle', .8)], '04': [(0, 'whoosh', .4), ('ten.', 'ding', .7), ('seventy.', 'cheer', .7)], '05': [(0, 'sparkle', .9)], '06': [('big,', 'rise', .7), ('breath...', 'drumroll', .8)], '07': [(0, 'whoosh', 1.), (.38, 'bigpop', 1.2), (.8, 'gasp', .8)], '08': [('With', 'boing', .9), ('mustache.', 'giggle', .8)], '09': [(0, 'gulp', .7), ('hat.', 'squelch', 1.)], '10': [(0, 'steps_run', 1.), ('dog.', 'giggle', .7)], '11': [(0, 'tuba', 1.), ('bus!', 'wind', .8)], '12': [(0, 'sad', .6), ('sing.', 'ding', .9)], '13': [(0, 'violin', 1.), ('badly.', 'splat', .8)], '14': [('One', 'ding', .9), ('Two', 'ding', .9), ('Three!', 'chord', .8), ('Now', 'steps', .9)], '15': [(0, 'gasp', .9), ('run!', 'steps_run', 1.)], '16': [(0, 'steps_run', .9), ('fountain.', 'splash', 1.), ('wedding!', 'cheer', .8)], '17': [('Eight!', 'ding', .9), ('Nine!', 'ding', .9), ('Ten!', 'bigpop', 1.)], '18': [('Just', 'sparkle', .6)], '19': [(0, 'hmph', .7)], '20': [('pulled', 'creak', .7), ('pants.', 'pop_s', .8)], '21': [(0, 'heart', .7)], '22': [('He', 'heart', 1.)], '23': [(0, 'giggle', .8), ('jumped', 'splash', 1.), ('puddle.', 'splash', .9)], '24': [(0, 'crickets', .5), (1.5, 'sparkle', .7), ('slowly.', 'pop', .9)], '25': [(0, 'aww', .6)], '26': [(0, 'cheer', .7)], '27': [('big,', 'rise', .7), ('breath...', 'drumroll', .9)], '28': [(0, 'whoosh', 1.), (.4, 'bigpop', 1.2), (1.4, 'giggle', 1.)]}
