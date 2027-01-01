"""Episode 1 direction. Each function: build the shot, then f(t) poses time t. w('word') = when the narrator says it."""
from lib.stage import *; from lib.moves import *
SHOTS = {}; SFX = {}
def shot(i, *sfx):
    def g(f): SHOTS[i] = f; SFX[i] = sfx; return f
    return g
def front(h, d, side=0., z=1.3, tz=1.0, turn=0.):
    """camera in front of a character, turned around it"""
    x, y, _ = h.p['pos']; a = h.p['yaw'] + turn; return (x + math.sin(a) * d + math.cos(a) * side, y - math.cos(a) * d + math.sin(a) * side, z), (x + math.cos(a) * side * .2, y + math.sin(a) * side * .2, tz)
def duo(s, a, b, u, p, yaw, t, k=0., z=.95, gap=.46, za=.06, zb=.24, sway=0., fwd=.26):
    A, B, U = s.c[a], s.c[b], s.u[u]; c, n = cos(yaw), sin(yaw)
    for h, sd in ((A, -1), (B, 1)): h.p['pos'] = (p[0] + sd * gap * c, p[1] + sd * gap * n, h.p['pos'][2]); h.p['yaw'] = yaw - sd * .16
    U.shape(k); U.at((p[0] + n * fwd, p[1] - c * fwd, z), .02 * sin(t * 2), sway + .02 * sin(t * 1.7), yaw); A.p['hl'] = U.grip(za); B.p['hr'] = U.grip(zb); s.shelter(u) if k > .3 else 0
def duowalk(s, a, b, u, p0, p1, t, T_, run=False, **q):
    k = clamp(t / T_); d = (p1[0] - p0[0], p1[1] - p0[1]); yaw = math.atan2(d[0], -d[1]); p = (lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k))
    for n, o in ((a, 0), (b, .9)): h = s.c[n]; walk(h, t + o * .3, (0, 0), d, 1e6, run=run); h.p['hl'] = h.p['hr'] = None; 
    duo(s, a, b, u, p, yaw, t, 1., **q)
    for n, key, sd in ((a, 'hr', -1), (b, 'hl', 1)): h = s.c[n]; h.p[key] = (sd * (h.tw * .5 + .14), -.22 * sin(t * 9), h.torso - 1.5 * h.L)
@shot('01', (0, 'rain_hit', .8), (.25, 'strain', .7), (1.25, 'strain', .7), (2.1, 'creak', .6))
def s01(s, T_, w):
    s.use('square', 'otto', 'biscotti', 'u_otto', 'puddle', rain=1); s.p['puddle'].at((0, -2.15, .012), k=1.25); o = s.c['otto']; b = s.c['biscotti']; u = s.u['otto']
    def f(t): o.p['pos'] = (0, -2, 0); g = wrestle(o, u, t + .25); o.p['f'] = strain(g, t); u.shape(.02 + .05 * g); b.p.update(pos=(.80, -2.5, 0), yaw=-.5, f=dict(look=(-.6, .8)), head=(-.25, .1, .12 * sin(t * 2))); s.shot((.35, -5.2, 1.15), (.10, -2, 1.28), 28, (.25, -4.5, 1.2), (.06, -2, 1.38), t, T_)
    return f
@shot('02', (.0, 'steps', .5), ('pop!', 'pop', 1.), ('pop!', 'sparkle', .5))
def s02(s, T_, w):
    s.use('square', 'mail', 'pony', 'u_x0', rain=1); m, p = s.c['mail'], s.c['pony']; tp = w('pop!'); tg = w('handle,')
    def f(t):
        k = popk(t, tp); e = ss(t, 0, .8); duo(s, 'mail', 'pony', 'x0', (0, -1.6), 0, t, k); q = ss(t, tg - .35, tg); W = Vector(p.p['hr'][1]); rest = Vector((.80 + .9 * (1 - e), -1.75, .70)); p.p['pos'] = (.46 + 1.1 * (1 - e), -1.6, abs(sin(t * 11)) * .03 * (1 - e)); p.p['legs'] = tuple(x * (1 - e) for x in (.5 * sin(t * 11), -.5 * sin(t * 11))); p.p['hr'] = ('w', rest.lerp(W, q)); j = .08 * math.exp(-max(0, t - tp) * 5) * (t > tp)
        for h, sd in ((m, 1), (p, -1)): h.p['f'] = mixf(dict(lid=1, look=(.5 * sd, .1), sm=.5), dict(HAPPY, look=(.2 * sd, .6)), ss(t, tp, tp + .15)); h.p['sq'] = 1 + j; idle(h, t) if 0 else None
        s.burst[0].tick(t - tp, (0, -1.9, 1.9), 1.); s.shot((.1, -6.3, 1.25), (0, -1.6, 1.42), 30, (.05, -5.9, 1.3), None, t, T_)
    return f
@shot('03', (0, 'strain', .6), (1.0, 'slip', .9), (1.28, 'splash', 1.), (1.55, 'splash_s', .8), (1.62, 'boing', .8), (2.12, 'squelch', 1.), (2.3, 'grumble', .6))
def s03(s, T_, w):
    s.use('square', 'otto', 'u_otto', 'puddle', 'fish', rain=1); o, u = s.c['otto'], s.u['otto']; x0, y0 = -2.6, -2.2; s.p['puddle'].at((x0, y0 - .1, .012), k=1.6); tf = 1.28
    def f(t):
        o.p.update(pos=(x0, y0, 0), yaw=-.25)
        if t < 1.: g = wrestle(o, u, t + .6, 1.2); o.p['f'] = strain(g, t)
        else:
            k = clamp((t - 1.) / (tf - 1.)); z = -.50 * k * k + .22 * sin(pi * k) * (k < 1); b = .05 * math.exp(-7 * (t - tf)) * sin(22 * (t - tf)) if t > tf else 0; o.p.update(pos=(x0, y0, z + max(0, b)), legs=(-1.30 * k, -1.38 * k), spread=.16 * k, lean=-.22 * sin(pi * k), sq=1 - .5 * abs(b), head=(.08 * ss(t, 1.5, 1.9), 0, 0), roll=0)
            put_umb(u, local(o, (.44, -.42, .66), .25, .45)); o.p['hl'] = u.grip(.12); o.p['hr'] = (-.44, -.30, .06); o.p['f'] = mixf(SHOCK, dict(GRUMP, look=(0, .0)), ss(t, 1.5, 1.8))
        o.p['f'] = mixf(o.p['f'], dict(GRUMP, lid=.75, look=(0, .95), brow=.1), ss(t, 2.1, 2.25)) if t > 2.1 else o.p['f']
        k = clamp((t - 1.58) / .52); E = on_head(o, .06)
        if k >= 1: sit_fish(s, t, o, 2.1)
        else: e = E.translation; s.p['fish'].show(k > 0); s.p['fish'].at((lerp(x0 + .75, e.x, k), lerp(y0 - .5, e.y, k), lerp(-.1, e.z, k) + 1.5 * k * (1 - k)), 0, 0, 7.5 * k, 1.15)
        u.shape(.02); s.splash.tick(t - tf, (x0, y0 - .3, .1), .9, .8); s.shot((x0 - 1.0, y0 - 4.6, 1.15), (x0, y0, 1.15), 30, None, (x0, y0, .85), t, T_ * .7)
    return f
@shot('04', (0, 'birds', .5), (.55, 'whoosh', .7), ('brand-new', 'sparkle', .9), (1.3, 'giggle', .5))
def s04(s, T_, w):
    s.use('home', 'nia', 'biscotti', 'u_nia'); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']; tr = w('brand-new')
    def f(t):
        k = back(ss(t, tr - .35, tr + .05), 1.5); hop = abs(sin(max(0, t - tr) * 9)) * .09 * (t > tr) * math.exp(-1.2 * max(0, t - tr)); n.p.update(pos=(40, -.4, hop), f=dict(HAPPY, mo=.5 + .3 * k, look=(.25, .6 * k)), head=(-.10 * k, .05, .06 * sin(t * 5)), roll=.05 * sin(t * 5)); put_umb(u, local(n, (.34, -.30 + .1 * k, lerp(.55, 1.06, k)), 0, .25)); u.shape(0); n.p['hl'] = u.grip(.14); n.p['hr'] = (-.40, -.2, .40); b.p.update(pos=(40.80, -.8, abs(sin(t * 7)) * .05), yaw=-.5, f=dict(look=(-.5, .8)), head=(-.25, .1, 0)); s.burst[0].tick(t - tr, (40.55, -.7, 1.7), .7, .8); s.shot((39.8, -5.0, 1.0), (40.1, 0, 1.12), 29, (40, -4.2, 1.05), (40.1, 0, 1.2), t, T_)
    return f
@shot('05', (.1, 'coo', .8), (.75, 'whoosh', .5), (1.1, 'hmph', .8))
def s05(s, T_, w):
    s.use('home', 'nia', 'biscotti', 'u_nia'); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']; tt = w('all')
    def f(t):
        k = ss(t, tt - .2, tt + .25); n.p.update(pos=(39.85, -.4, 0), yaw=.25 - .75 * k, f=mixf(dict(SMUG, look=(.4, -.5)), dict(lid=.08, brow=.5, bang=-.05, sm=1, mw=.8), k), head=(-.12 * k, -.25 * k, .10)); put_umb(u, local(n, (-.16, -.30, .46), .0, .74 + .03 * sin(t * 6))); u.shape(0); n.p['hr'] = u.grip(.16); n.p['hl'] = u.grip(.44); b.p.update(pos=(40.72 - .12 * ss(t, 0, .5), -.75, abs(sin(t * 9)) * .05 * (t < .6)), yaw=-.9, wings=(.5 * (1 - k), .9 * (1 - k)), head=(-.3 + .35 * k, 0, 0), f=mixf(dict(look=(-.3, .8), brow=.3), dict(lid=.6, tilt=-.2, brow=.2, bang=-.3, look=(-.2, -.5)), k)); s.shot((40.1, -3.9, 1.0), (40.12, 0, 1.08), 30, (40.1, -3.5, 1.0), None, t, T_)
    return f
@shot('06', (.1, 'steps', .5), (1.6, 'hmph', .6), ('proud', 'hmph', 1.), (3.3, 'whoosh', .3))
def s06(s, T_, w):
    s.use('square', 'otto', 'baker', 'u_otto'); o, b, u = s.c['otto'], s.c['baker'], s.u['otto']; tp = w('But')
    def f(t):
        k = ss(t, tp, tp + .4); e = ss(t, .2, 1.3); o.p.update(pos=(4.35, 2.5, 0), yaw=.35 - .95 * k, f=mixf(dict(lid=.9, look=(.6, 0), sm=-.1), dict(lid=.07, brow=.55, bang=.05, mw=.7, sm=-.6), k), head=(-.24 * k, -.30 * k, 0), legs=(0, 0)); carry(o, u, -1, .30, -.25, .0, -.12); u.shape(0); o.p['hl'] = (.10, -.42, .28) if k > .5 else None
        walk(b, t, (6.9, 2.6), (5.45, 2.45), 1.2); b.p['yaw'] = lerp(b.p['yaw'], -.55, ss(t, 1., 1.4)); q = ss(t, 1.2, 1.6) * (1 - ss(t, tp + .7, tp + 1.1)); b.p['hr'] = (-.36 - .1 * q, -.10 - .48 * q, .0 + .36 * q); b.p['f'] = mixf(dict(HAPPY, look=(-.5, .1)), dict(SAD, look=(-.4, -.3)), ss(t, tp + .5, tp + .9)); s.shot((4.9, -2.8, 1.35), (4.92, 2.5, 1.30), 31, (4.8, -2.1, 1.35), None, t, T_)
    return f
@shot('07', ('boom!', 'thunder', 1.), ('boom!', 'gasp', .7), (1.75, 'rain_hit', .8))
def s07(s, T_, w):
    s.use('square', 'nia', 'biscotti', 'u_nia', rain=.001); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']; tb = w('boom!')
    def f(t):
        q = t - tb; fl = (math.exp(-9 * q) + .8 * math.exp(-((q - .22) / .05) ** 2)) * (q > 0); k = ss(t, tb - .9, tb + .3); s.weather = ('sun', 'storm', k); s.rain.amt = ss(t, tb + .15, tb + .5) if t > tb + .15 else 0; h = .07 * math.exp(-6 * q) * (q > 0); n.p.update(pos=(-.35, -2, h), f=mixf(dict(lid=1, look=(.1, .9), brow=.3, mw=.5, sm=.2), SHOCK | dict(look=(0, .7)), ss(t, tb, tb + .08)), head=(-.28, .1, 0)); carry(n, u, 1, .42, -.2, 0, .12); u.shape(0); b.p.update(pos=(.62, -2.3, h * 1.5), yaw=-.15, wings=(1.3 * (q > 0) * math.exp(-max(0, q) * 2),) * 2, head=(-.35, 0, 0), f=dict(look=(0, .9), pup=.8 if q > 0 else 1)); s.shot((.1, -5.4, .55), (0, -2, 1.45), 26, (.1, -5.1, .55), None, t, T_, .03 * math.exp(-4 * q) if q > 0 else 0); f.sky = dict(flash=min(1, fl))
    return f
@shot('08', (.05, 'strain_kid', .8), ('pulled.', 'creak', .8), (1.0, 'strain_kid', .6))
def s08(s, T_, w):
    s.use('square', 'nia', 'u_nia', rain=.9); n, u = s.c['nia'], s.u['nia']
    def f(t): n.p.update(pos=(3.2, -2.2, 0), yaw=.45); g = wrestle(n, u, t * 1.3, 1.5, None, .12, .42); n.p['yaw'] = .45; n.p['f'] = strain(g, t); u.shape(.02 + .04 * g); c, q = front(n, 3.3, .1, 1.0, .95, -.15); s.shot(c, q, 30, front(n, 2.9, .1, 1.0, 1., -.15)[0], None, t, T_)
    return f
@shot('09', (.2, 'boing', .7), (.62, 'boing', .7), (1.02, 'splash_s', 1.), (1.1, 'gasp', .7))
def s09(s, T_, w):
    s.use('square', 'nia', 'u_nia', rain=.9); n, u = s.c['nia'], s.u['nia']
    def f(t):
        h = abs(sin(t * 7.4)); n.p.update(pos=(-3.6, -1.6, .20 * h), yaw=-.35, sq=1 - .10 * (1 - h) ** 2, f=dict(strain(h, t), look=(.5, .8)), head=(-.18, 0, 0), legs=(-.25 * h, .25 * h)); put_umb(u, local(n, (.24, -.34, .66 + .06 * h), .02, .42)); u.shape(.03 * h); n.p['hr'] = u.grip(.06); n.p['hl'] = u.grip(.34); e = on_head(n).translation; s.splash.tick(t - 1.0, (e.x + .05, e.y - .38, e.z - .22), .55, .75); n.p['f'] = mixf(n.p['f'], dict(lid=.04, brow=.4, bang=-.25, mw=.8, mo=.1, sm=-.5), ss(t, .98, 1.04)); c, q = front(n, 3.5, 0, .75, 1.05, .15); s.shot(c, q, 29, None, None, t, T_)
    return f
@shot('10', (.15, 'splash_s', .5), ('please.', 'aww', .8))
def s10(s, T_, w):
    s.use('square', 'nia', 'u_nia', 'puddle', rain=.9); n, u = s.c['nia'], s.u['nia']; s.p['puddle'].at((.3, -2.5, .012), k=1.3)
    def f(t): k = ss(t, 0, .25); n.p.update(pos=(-.18, -2.2, -.34 * k), yaw=.75, legs=(1.45 * k, 1.45 * k), hl=(.05, -.40, .30 + .02 * sin(t * 16)), hr=(-.05, -.40, .30 + .02 * sin(t * 16)), f=dict(SAD, lid=1.05, look=(.5, .15), mo=.25 * abs(sin(t * 8)) * (t < 1.35), pup=1.25, tilt=0), head=(-.05, .12, .16 * ss(t, .6, .9)), lean=.08); u.at((.50, -2.72, .03), 0, .06 + .01 * sin(t * 3)); u.shape(0); s.shot((.35, -5.7, .75), (.08, -2.4, .72), 30, (.32, -5.3, .7), None, t, T_)
    return f
@shot('11', ('Biscotti.', 'coo', .9), ('wings', 'creak', .8), ('count.', 'snap', 1.), (3.05, 'sadtrombone', .5))
def s11(s, T_, w):
    s.use('square', 'nia', 'biscotti', 'u_nia', rain=.9); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']; a, c_ = w('wings'), w('count.')
    def f(t):
        k = .42 * ss(t, a - .5, c_ - .08) * (t < c_) ; jit = .03 * sin(t * 40) * (k > .02); n.p.update(pos=(-.48, -2, -.34), yaw=.55, legs=(1.45, 1.45), lean=.05, head=(.05, .1, 0)); u.at((.06, -2.42, .05), 0, .02 + jit); u.shape(k); n.p['hl'] = u.grip(.42); n.p['hr'] = (-.30, -.30, .10); ex = ss(t, a - .6, a - .2) * (t < c_ + .05); n.p['f'] = mixf(mixf(dict(look=(.5, -.4), sm=.4), dict(HAPPY, look=(.3, .3)), ex), dict(lid=.55, look=(0, 0), brow=-.1, sm=-.4, mw=.7), ss(t, c_, c_ + .15)); hop = ss(t, .25, .8); b.p.update(pos=(lerp(1.3, .36, hop), -2.45, .08 * abs(sin(t * 12)) * (t < .8)), yaw=-.45, wings=(lerp(.1, 1.65, ss(t, .8, 1.1)), .25 * (1 - ss(t, c_, c_ + .2))), f=mixf(dict(look=(-.4, .6), brow=.2), dict(lid=.7, tilt=-.15, look=(0, 0), brow=.2, bang=-.3), ss(t, c_, c_ + .2)), head=(-.2 * (t < c_), 0, 0)); s.shot((-.05, -5.4, .62), (-.10, -2.2, .66), 30, (-.05, -5.0, .62), None, t, T_)
    return f
def mopset(s): s.use('square', 'nia', 'u_nia', 'mop', rain=.9); return s.c['nia'], s.u['nia'], s.p['mop']
@shot('12', (.1, 'whoosh', .6), ('mop.', 'ding', .8), ('mop.', 'squelch', .6))
def s12(s, T_, w):
    n, u, m = mopset(s); tm = w('mop.') - .25
    def f(t): n.p.update(pos=(-.42, -2, 0), yaw=.10, f=dict(HAPPY, look=(.5 * (1 - ss(t, tm, tm + .2)), .1), mo=.5), head=(0, .1, -.05), roll=.03 * sin(t * 4)); j = .07 * math.exp(-5 * max(0, t - tm)) * sin(18 * (t - tm)) * (t > tm); m.at((.48, -2.05, .0), -.08, 0, .03 + j); m.face.draw(lid=1, look=(0, 0), sm=.5, mw=1, brow=.1); u.at((.05, -2.42, .50), 0, .04); u.shape(0); n.p['hl'] = u.grip(.14); n.p['hr'] = (-.36, -.14, .02); s.shot((.55, -4.1, 1.2), (-.38, -2, 1.05), 32, (.08, -5.5, 1.0), (.06, -2, .95), ss(t, tm - .6, tm + .15), 1., ease=False)
    return f
@shot('13', (.95, 'creak', .6), (1.55, 'splat', 1.), (1.75, 'splash_s', .6), (2.0, 'crickets', .6))
def s13(s, T_, w):
    n, u, m = mopset(s); ta, tb = .9, 1.55
    def f(t): a = clamp((t - ta) / (tb - ta)) ** 2.6 * 1.50; b = .10 * math.exp(-6 * (t - tb)) * abs(sin(14 * (t - tb))) if t > tb else 0; m.at((.48, -2.05, .0 + .16 * (a / 1.5)), -.08, 0, .03 + a - b); m.face.draw(lid=1, look=(0, 0), sm=.5, mw=1, brow=.1); k = ss(t, 1.2, 1.5); k2 = ss(t, 1.85, 2.0); n.p.update(pos=(-.42, -2, 0), yaw=.10, f=mixf(mixf(dict(HAPPY, mo=.2), dict(lid=1, look=(.7, -.6), sm=-.1), k), dict(lid=.52, look=(0, 0), brow=-.1, sm=-.35, mw=.6), k2), head=(.08 * k * (1 - k2), .30 * k * (1 - k2), 0)); u.at((.05, -2.42, .50), 0, .04); u.shape(0); n.p['hl'] = u.grip(.14); n.p['hr'] = (-.36, -.14, .02); s.splash.tick(t - tb, (1.4, -2.1, .1), .55, .7); s.shot((.10, -5.5, 1.0), (.08, -2, .92), 31, (-.1, -4.6, 1.0), (-.20, -2, .98), t, T_)
    return f
@shot('14', ('worse.', 'thunder', .8), (0, 'rain_hit', 1.), ('Much', 'wind', .8))
def s14(s, T_, w):
    s.use('square', 'nia', 'biscotti', 'u_nia', 'puddle', 'ring', rain=1); s.rainbox = (13., 15., 9.); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']; s.p['puddle'].at((1.6, -3, .012), k=2.2); tb = w('worse.')
    def f(t): q = t - tb; fl = (.8 * math.exp(-9 * q) + .6 * math.exp(-((q - .2) / .05) ** 2)) * (q > 0); n.p.update(pos=(0, -2.2, 0), head=(.1, 0, 0), f=dict(SAD, lid=.35), lean=.10, roll=.04 * sin(t * 9)); carry(n, u, 1, .35, -.2, 0, .2); u.shape(0); z = .05 + .03 * sin(t * 6); b.p.update(pos=(1.0 - .1 * t, -2.9, z), yaw=-.3 + .5 * sin(t * 2), f=SMUG, roll=.1 * sin(t * 5), wings=(.9, .9)); s.p['ring'].at((1.0 - .1 * t, -2.9, z + .13), b.p['yaw'], 0, .1 * sin(t * 5)); s.shot((.6, -8.9, 5.2), (.1, -2.0, .55), 27, (.3, -8.0, 4.4), None, t, T_, .025); f.sky = dict(flash=min(1, fl))
    return f
@shot('15', (0, 'steps_run', 1.), (.7, 'splash_s', .6), (1.3, 'splash_s', .6), (1.9, 'whoosh', .5))
def s15(s, T_, w):
    s.use('square', 'mail', 'pony', 'bob', 'beard', 'kid1', 'kid2', 'nia', 'u_x0', 'u_x3', 'u_x2', 'u_nia', rain=1); n, u = s.c['nia'], s.u['nia']
    def f(t):
        s.rain.sh = []; duowalk(s, 'mail', 'pony', 'x0', (-3.0, -.6), (4.2, -3.6), t, 3.1, True); duowalk(s, 'beard', 'bob', 'x3', (3.6, -.4), (-4.2, -2.6), t, 3.4, True); duowalk(s, 'kid1', 'kid2', 'x2', (-5.4, -2.2), (3.0, -4.1), t, 3.3, True, z=.62, gap=.38)
        for h in ('mail', 'pony', 'bob', 'beard', 'kid1', 'kid2'): s.c[h].p['f'] = dict(HAPPY, mo=.4)
        n.p.update(pos=(0, 1.2, 0), f=dict(SAD, look=(.6 * sin(t * 2.2), 0)), head=(0, .5 * sin(t * 2.2), 0)); carry(n, u, 1, .35, -.2, 0, .2); u.shape(0); s.shot((0, -8.2, 2.0), (0, -1, 1.15), 27, (0, -7.6, 1.8), None, t, T_)
    return f
@shot('16', (.2, 'sad', .8), (1.6, 'coo', .5))
def s16(s, T_, w):
    s.use('square', 'nia', 'biscotti', 'u_nia', 'puddle', 'ring', rain=1); s.p['puddle'].at((.0, -2.6, .012), k=1.9); n, u, b = s.c['nia'], s.u['nia'], s.c['biscotti']
    def f(t): n.p.update(pos=(0, -2, 0), lean=.08, head=(.18, .05, .04 * sin(t * 1.5)), f=dict(SAD, look=(.1, -.6), lid=.75)); carry(n, u, 1, .30, -.2, 0, .18); u.shape(0); b.p.update(pos=(-.72, -2.2, 0), yaw=.5, head=(-.2, 0, .1), f=dict(lid=.9, look=(.5, .7), brow=.2)); z = .05 + .02 * sin(t * 4); x = -1.5 + 1.7 * ss(t, .2, T_) * .55; b.p.update(pos=(x, -2.75, z), yaw=.35, roll=.08 * sin(t * 4), wings=(.9, .9)); s.p['ring'].at((x, -2.75, z + .13), .35, 0, .08 * sin(t * 4)); s.shot((0, -4.6, 1.05), (0, -2, 1.0), 30, (0, -7.6, 1.9), (0, -1, 1.25), t, T_)
    return f
def crank_sit(s, t, **k):
    c, u = s.c['crank'], s.u['crank']; c.p.update(pos=(-39.72, .80, -.20), legs=(-.80, -.86), head=(.05, 0, 0)); c.p.update(k); put_umb(u, local(c, (-.36, -.40, .56), .04, -.26)); u.shape(.0); c.p['hr'] = u.grip(.14); c.p['hl'] = (.24, -.36, .10); return c, u
@shot('17', (.1, 'steps', .5), ('Crank,', 'tuba', .9), ('grumpiest', 'grumble', .9))
def s17(s, T_, w):
    s.use('park', 'nia', 'crank', 'u_crank', 'u_nia', rain=.9); n, un = s.c['nia'], s.u['nia']; tg = w('grumpiest')
    def f(t): g = ss(t, tg - .1, tg + .15); c, u = crank_sit(s, t, f=dict(GRUMP, look=(-.5 * g, 0), bang=.36 + .12 * g, wob=t * 14 * (t > tg)), lean=.05 * g); walk(n, t, (-41.9, -2.9), (-41.05, -1.5), .9); n.p['yaw'] = pi + .42 if 0 else lerp(n.p['yaw'], pi - .55, ss(t, .7, 1.)); carry(n, un, -1, .30, -.1, 0, -.1); un.shape(0); n.p['f'] = dict(look=(0, 0)); s.shot((-40.5, -5.6, 1.45), (-40.25, .6, 1.0), 31, (-40.0, -3.2, 1.2), (-39.8, .8, 1.10), t, T_)
    return f
@shot('18', ('opened', 'creak', .8), ('ten', 'ding_low', .7), (2.5, 'sigh', .7))
def s18(s, T_, w):
    s.use('park', 'crank', 'u_crank', rain=.9); to = w('opened')
    def f(t): c, u = crank_sit(s, t, f=mixf(dict(GRUMP, look=(-.3, -.8)), dict(SAD, lid=.7, look=(-.2, -.7)), ss(t, to + .3, to + .9)), head=(.20, .1, 0)); g = ss(t, to - .2, to + .1) * (1 - ss(t, to + .35, to + .6)); put_umb(u, local(c, (-.36, -.40, .56 + .02 * g * sin(t * 40)), .04, -.26)); c.p['hr'] = u.grip(.14); c.p['hl'] = u.grip(.55 + .10 * g) if t < to + .7 else (.24, -.36, .10); u.shape(.03 * g); s.shot((-39.9, -1.9, 1.15), (-39.84, .6, .90), 33, (-39.9, -2.1, 1.35), (-39.76, .8, 1.25), t, T_)
    return f
@shot('19', (.3, 'sad', 1.), (2.0, 'heart', .6))
def s19(s, T_, w):
    s.use('park', 'crank', 'u_crank', rain=.9)
    def f(t): k = ss(t, .5, 1.1); c, u = crank_sit(s, t, f=dict(SAD, lid=.85, pup=1.15, look=(-.75 * k, -.35)), head=(.10, -.42 * k, -.05)); s.shot((-40.15, -2.9, 1.2), (-40.05, .8, 1.05), 29, (-40.05, -2.2, 1.25), (-39.95, .8, 1.15), t, T_)
    return f
@shot('20', ('dropped', 'whoosh', .5), ('umbrella,', 'clatter', .9), ('held', 'rise', .7))
def s20(s, T_, w):
    s.use('park', 'nia', 'crank', 'u_crank', 'u_nia', rain=.9); n, un = s.c['nia'], s.u['nia']; td = w('dropped'); th = w('held')
    def f(t):
        c, u = crank_sit(s, t, f=mixf(dict(GRUMP, look=(-.7, -.2)), dict(lid=1., brow=.3, bang=-.2, look=(-.7, -.1), sm=-.2, mw=.6), ss(t, td + .1, th)), head=(.08, -.45, 0)); n.p.update(pos=(-41.0, -.45, 0), yaw=pi - .95, f=dict(look=(.2, .2), sm=.6)); k = clamp((t - td) / .32); q = ss(t, th, th + .4); carry(n, un, -1, .30, -.1, 0, -.1); M = un.M.copy()
        if k > 0: a = M.translation; un.at((a.x - .25 * k, a.y - .25 * k, max(.05, a.z * (1 - k * k))), 0, -.1 - 1.47 * k * k, .6); n.p['hr'] = (-.34, -.16, .10)
        un.shape(0); n.p['hr'] = (-.34 + .08 * q, -.16 - .46 * q, .10 + .16 * q) if k > 0 else n.p['hr']; s.shot((-40.2, -5.2, 1.3), (-40.35, .2, 1.0), 31, (-40.2, -4.6, 1.3), (-40.35, .2, 1.05), t, T_)
    return f
@shot('21', (.1, 'heart', .8), (1.0, 'aww', .4))
def s21(s, T_, w):
    s.use('park', 'nia', rain=.9); n = s.c['nia']; s.sky.side(True)
    def f(t): n.p.update(pos=(-40.5, -1.6, 0), yaw=pi - .10, hl=(.40, -.50, .26 + .02 * sin(t * 3)), hr=(-.33, -.08, -.0), f=dict(lid=1.08, pup=1.2, brow=.45, bang=-.22, look=(0, .3), mw=1., mo=jaw(t, w('"Wanna') , w('"Wanna') + .75) * .8, sm=.85), head=(-.08, 0, .12)); s.shot((-40.55, 1.05, 1.28), (-40.48, -1.6, 1.02), 30, (-40.55, .75, 1.28), None, t, T_)
    return f
@shot('22', ('grumbled.', 'grumble', .8), ('sniffled.', 'sniff', 1.), ('then...', 'drumroll', .9))
def s22(s, T_, w):
    s.use('park', 'crank', 'nia', 'u_crank', rain=.9); ts, ta = w('sniffled.') - .1, w('And'); n = s.c['nia']
    def f(t):
        k = ss(t, ts, ts + .25); q = ss(t, ta, ta + .5); sn = abs(sin((t - ts) * 9)) * .05 * (ts < t < ts + .8); c, u = crank_sit(s, t, f=mixf(dict(GRUMP, look=(-.5, -.1), wob=0), dict(SAD, lid=.95, pup=1.25, look=(-.6, -.2)), k) | dict(wob=t * 18 if t < ts else 0), head=(-sn, -.25, .03 * sin(t * 20) * (t < ts)), sq=1 + sn); n.p.update(pos=(-40.72, -.35, 0), yaw=pi - .85, f=dict(sm=.6)); n.p['hl'] = ('w', Vector((-40.20, .30, .93))) if q < .5 else u.grip(.30); c.p['hl'] = (.24, -.36, .10); s.shot((-39.75, -2.7, 1.25), (-39.85, .8, 1.20), 31, (-39.7, -2.1, 1.3), (-39.80, .8, 1.25), t, T_, .006 * q)
    return f
def park_duo(s, t, k):
    n, c, u = s.c['nia'], s.c['crank'], s.u['crank']; n.p.update(pos=(-40.66, -1.2, 0), yaw=.30); c.p.update(pos=(-39.42, -1.1, 0), yaw=-.25); u.shape(k); u.at((-40.06, -1.5, 1.05), .02 * sin(t * 2), .02 * sin(t * 1.7)); n.p['hl'] = u.grip(.05); c.p['hr'] = u.grip(.28); s.rain.sh = []; s.shelter('crank') if k > .3 else 0; return n, c, u
@shot('23', ('Pop!', 'bigpop', 1.2), ('Pop!', 'sparkle', .9), (.3, 'chord', 1.))
def s23(s, T_, w):
    s.use('park', 'nia', 'crank', 'u_crank', rain=.9); tp = w('Pop!') + .03
    def f(t):
        k = popk(t, tp); j = .10 * math.exp(-5 * max(0, t - tp)) * (t > tp); n, c, u = park_duo(s, t, k); q = ss(t, tp, tp + .1); n.p.update(f=mixf(dict(lid=.3, sm=.3), dict(HAPPY, mo=.8, look=(.3, .8)), q), head=(-.18 * q, .15, 0), sq=1 + j); n.p['pos'] = (-40.66, -1.2, .10 * abs(sin((t - tp) * 8)) * math.exp(-1.6 * max(0, t - tp)) * (t > tp)); c.p.update(f=mixf(dict(lid=.2, brow=-.2), dict(SHOCK, mo=.55, look=(-.3, .9)), q), head=(-.14 * q, 0, 0), sq=1 + j)
        for i, d in enumerate((0, .12, .3)): s.burst[i].tick(t - tp - d, (-40.06 + (0, -.8, .8)[i], -1.6, 2.5 - .2 * i), 1.3, 1.2)
        s.shot((-40.0, -4.9, .95), (-40.04, -1.3, 1.50), 30, (-40.0, -6.9, .80), (-40.04, -1.3, 1.72), ss(t, tp, tp + .7), 1., .03 * math.exp(-5 * max(0, t - tp)) if t > tp else 0, ease=False)
    return f
@shot('24', ('smile', 'sparkle', .7), ('smile', 'giggle_m', .7))
def s24(s, T_, w):
    s.use('park', 'nia', 'crank', 'u_crank', rain=.9); ts = w('seen')
    def f(t): n, c, u = park_duo(s, t, 1.); k = ss(t, ts, ts + .7); q = ss(t, w('smile') - .1, w('smile') + .2); c.p.update(f=mixf(dict(lid=.9, look=(-.5, .2), sm=-.3, mw=.6, brow=.2), dict(lid=.95, look=(-.5, -.3), sm=1., mw=1.25, mo=.4 * q, brow=.4, bang=-.12), k), head=(.06, -.25, .07 * sin(t * 4) * q)); n.p.update(f=dict(HAPPY, look=(.6, .6), mo=.6), head=(-.20, .32, 0)); s.shot((-39.9, -5.5, 1.40), (-40.03, -1.2, 1.42), 29, (-39.9, -5.0, 1.45), (-40.0, -1.2, 1.46), t, T_)
    return f
@shot('25', (.2, 'sigh', .7), ('"Fine!', 'hmph', .9), ('help', 'whoosh', .6), (3.3, 'steps_run', .9))
def s25(s, T_, w):
    s.use('square', 'otto', 'baker', 'u_otto', 'puddle', 'fish', rain=.9); o, b, u = s.c['otto'], s.c['baker'], s.u['otto']; tf, tr = w('"Fine!'), w('please'); s.p['puddle'].at((.1, -2.3, .012), k=1.5); te = T_ - .35
    def f(t):
        q = ss(t, tf - .1, tf + .15); tk = jaw(t, tf, w('me?"') + .35, 6.); e = ss(t, te - .25, te); o.p.update(pos=(-.30, -2, 0), yaw=.08, f=mixf(dict(SAD, look=(0, -.6)), dict(lid=1.05, brow=.35, bang=-.25, look=(.3 * sin(t * 3), .2), sm=.1, mw=1.1), q) | dict(mo=tk), head=(.14 * (1 - q) - .12 * q, .22 * sin(t * 3.3) * q * (1 - e), 0), sq=1 - .03 * (1 - q)); put_umb(u, local(o, (.52 - .12 * (1 - q), -.34, .66 + .12 * q), .06, .10)); u.shape(0); o.p['hl'] = u.grip(.08); o.p['hr'] = (-.44, -.34 * q, .05 + .42 * q); sit_fish(s, t, o); walk(b, t - tr, (3.6, -1.7), (.98, -2.0), te - tr, run=True) if t > tr else b.p.update(pos=(3.6, -1.7, 0))
        b.p['yaw'] = lerp(-pi / 2, -.28, ss(t, te - .2, te + .1)); b.p['f'] = dict(HAPPY, look=(-.4, .2)); W = Vector(u.grip(.30)[1]); H0 = b.M_root() @ b.M_body() @ Vector((-.40, -.3, .25)); b.p['hr'] = ('w', H0.lerp(W, e)) if t > tr else None; b.p['legs'] = tuple(x * (1 - e) for x in b.p['legs']); s.shot((.0, -5.9, 1.2), (-.10, -2, 1.28), 31, (.2, -6.6, 1.25), (.22, -2, 1.28), t, T_)
    return f
@shot('26', (0, 'pop', 1.), (1, 'pop', 1.), (2, 'pop', 1.), ('Soon', 'cheer', .7), ('walked', 'steps', .8))
def s26(s, T_, w):
    s.use('square', 'otto', 'baker', 'mail', 'pony', 'kid1', 'kid2', 'bob', 'beard', 'nia', 'crank', 'u_otto', 'u_x0', 'u_x2', 'u_x3', 'u_crank', rain=.9); P = (w(0), w(1), w(2)); tw = w('Soon') + .1
    def f(t):
        s.rain.sh = []; k = ss(t, .8, T_ - .6); s.weather = ('storm', 'after', k); s.rain.amt = .9 * (1 - ss(t, 1., 2.6)); v = max(0, t - tw); D = (('otto', 'baker', 'otto', (0, -2.6), (.5, -7.6), P[0], dict(z=1.14, gap=.52)), ('mail', 'pony', 'x0', (-1.75, -.6), (-2.4, -6.4), P[1], {}), ('kid1', 'kid2', 'x2', (1.65, -1.3), (2.2, -6.6), P[2], dict(z=.62, gap=.38)), ('beard', 'bob', 'x3', (-3.6, 2.2), (-4.0, -4.5), P[1] + .2, {}), ('nia', 'crank', 'crank', (3.1, 1.3), (3.6, -5.0), -9, dict(z=1.05, gap=.58, za=.05, zb=.28)))
        for i, (a, b, u, p0, p1, tp, q) in enumerate(D):
            sp = .78; d = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
            if v > 0: duowalk(s, a, b, u, p0, p1, v, d / sp, **q); 
            else: duo(s, a, b, u, p0, math.atan2(p1[0] - p0[0], -(p1[1] - p0[1])), t, popk(t, tp), **q)
            if v > 0 and t < tp + .4: s.u[u].shape(popk(t, tp))
            for h in (a, b): s.c[h].p['f'] = dict(HAPPY, mo=.5, look=(0, .3)); s.c[h].p['sq'] = 1 + .07 * math.exp(-5 * max(0, t - tp)) * (t > tp)
        for i in range(3): p = ((0, -2.9, 2.2), (-1.75, -.9, 2.2), (1.65, -1.6, 1.8))[i]; s.burst[i].tick(t - P[i], p, 1.)
        s.rainbox = (9., 11., 7.); s.shot((0, -8.4, 1.5), (0, -1.6, 1.35), 28, (.2, -10.2, 4.3), (0, -1.0, 1.0), ss(t, tw, T_), 1., ease=False)
    return f
def tiny(s, t, k, zoom=0):
    b, u, m = s.c['biscotti'], s.u['tiny'], s.p['worm']; x, y = -1.0, -3.2; b.p.update(pos=(x - .20, y, 0), yaw=.28); u.shape(k); u.at((x + .02, y - .17, .05), 0, .02 * sin(t * 2)); b.p['wings'] = (.05, 1.45); m.at((x + .17, y - .20, 0), -.15, k=1.15); return b, u, m, x, y
@shot('27', (.1, 'coo', .9), ('found', 'pop_s', 1.), ('partner.', 'whoosh', .4))
def s27(s, T_, w):
    s.use('square', 'biscotti', 'u_tiny', 'worm', 'puddle', rain=.35, weather='after'); tp = w('found'); s.p['puddle'].at((-1.7, -2.2, .012), k=1.)
    def f(t): s.rain.sh = []; b, u, m, x, y = tiny(s, t, popk(t, tp)); s.shelter('tiny'); b.p.update(f=dict(look=(.1, .3), brow=.3), head=(-.1, .1, .08 * sin(t * 4)), pos=(x - .20, y, .02 * abs(sin(t * 8)) * (t > tp))); props.worm_pose(m, t, -.02, look=(-.5, .5), sm=.1, mw=.8, brow=.2, bang=-.2); q = ss(t, tp + .1, tp + .6); s.burst[0].tick(t - tp, (x, y - .2, .55), .35, .7); s.shot((x - .25, y - 1.35, .34), (x - .16, y, .31), 27, (x + .02, y - 1.45, .30), (x + .0, y, .33), q, 1., ease=False)
    return f
@shot('28', (.1, 'violin', .7), (1.6, 'gulp', 1.), (2.2, 'coo_low', .9), (2.9, 'rain_hit', .5))
def s28(s, T_, w):
    s.use('square', 'biscotti', 'u_tiny', 'worm', rain=.5, weather='after')
    def f(t): s.rain.sh = []; b, u, m, x, y = tiny(s, t, 1.); s.shelter('tiny'); k = ss(t, 1.3, 2.9); b.p.update(f=dict(lid=1.1, look=(.8, -.5), pup=.8 + .3 * k), head=(.10 + .16 * k, .50 + .2 * k, 0), lean=.10 * k, beak=.9 * ss(t, 2.5, 2.9)); c = 1 if (t % 1.5) < .9 or t > 1.7 else 0; props.worm_pose(m, t * (1 + k), -.015 + .05 * k, lid=1.15, look=(-.85 * c, .35 * c), pup=.75, sm=-.5, mw=1.1, mo=.18, brow=.4, bang=-.35); s.shot((x + .08, y - 1.35, .26), (x + .0, y, .28), 27, (x + .10, y - 1.12, .25), (x + .03, y, .28), t, T_)
    return f
