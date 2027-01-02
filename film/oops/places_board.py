"""board of the 8 places of episode 3 (plan v2): POSES[name](s, t) puts people and the camera; frames are made by the preview server or on the PC"""
from episodes.ep03 import *; import math
S_ = lambda t, i, f=2.4: math.sin(t * f + i * 1.7)
TIP = lambda t, i: dict(legs=(.30 * S_(t, i, 9), -.30 * S_(t, i, 9)), lean=.10, hr=(-.36, -.34, .62), hl=(.36, -.34, .62))
ARMS = (dict(hl=(.10, -.40, .50)), dict(hr=(-.50, -.12, .45), hl=(.62, -.05, .95)), dict(hr=(-.34, -.30, .22), hl=(.34, -.30, .22)), dict(hr=(-.10, -.38, .48)), dict(hl=(.46, -.10, .10), hr=(-.46, -.16, .30)), dict(hr=(-.60, -.08, 1.0)))
FACES = (SHH, GLAD, dict(GLAD, mo=.1, sm=1.), SHH, dict(GLAD, mo=0.), JOY)
def crowd(s, L, t, look=0.):
    """L = (name, x, y, yaw[, pose index]) in world metres + base"""
    for i, q in enumerate(L):
        n, p, yaw = q[0], q[1], q[2]; c = s.c[n]; k = q[3] if len(q) > 3 else i
        if n == 'biscotti': c.p.update(pos=p, yaw=yaw, head=(0, .3 * S_(t, i), 0)); continue
        st_ = .16 * S_(t, i, 5); c.p.update(dict(legs=(st_, -st_), **ARMS[k % 6]), pos=p, yaw=yaw, head=(look + .05 * S_(t, i), .16 * S_(t, i, 1.3), .04 * S_(t, i, 1.7)), lean=.03, f=dict(FACES[k % 6]))
def M1(s, t):
    s.use('vista', 'milo'); breathe(s, t); s.c['milo'].p.update(WAVE, hl=wv(t), f=dict(JOY)); sky_(s, 0, 1, (.0, .0, .0))
def M2(s, t):
    O = pl.DK; A = lambda x, y: (O.x + x, O.y + y, O.z); L = [('milo', A(-.75, -.3), .15, 3), ('baker', A(-1.75, .9), .6, 1), ('boy', A(1.15, .7), -.5, 0), ('nia', A(.35, 1.6), -.3, 3), ('otto', A(-2.7, 1.9), 1.1, 2), ('kid2', A(-.95, 1.7), .3, 0)]; s.use('deck', 'rules', *[q[0] for q in L]); crowd(s, L, t); s.p['rules'].root.matrix_basis = T(*A(2.15, 2.0)) @ R('Z', -.30) @ Sc(.95, .95, .95); s.c['milo'].p.update(f=dict(SHH), hr=(-.10, -.40, .50)); s.shot(A(.2, -5.9)[:2] + (O.z + 2.3,), A(.2, 0)[:2] + (O.z + 2.15,), 19)
CAM3 = {7: ((4.0, -10.0, 2.6), (-2.7, 0, 3.7), 14), 1: ((5.5, -19, 5.0), (-7, 0, 5.5), 19), 2: ((1.5, -24, 7.), (-9, 0, 6), 19), 3: ((3.2, -15, 3.0), (-5., 0, 5.5), 15)}
def M3(s, t):
    G = lambda x, y, z=.0: tuple(W(s, SH.x + x, SH.y + y, SH.z + z)); L = [('milo', G(.9, -2.9), .55, 1), ('mom', G(-2.6, .2), .7, 5), ('kid1', G(3.0, -.9), .2, 1), ('mail', G(-1.6, -2.2), .9, 3)]; s.use('home', *[q[0] for q in L]); crowd(s, L, t); (lambda c, g, l: s.shot(G(*c), G(*g), l))(*CAM3[int(t * 10) % 10])
def M4(s, t):
    A = lambda x, y: (X4 + x, y, 0.); L = [('teach', A(.55, -1.0), .35), ('kid1', A(.15, .3), .3), ('kid2', A(-.35, 1.3), .3), ('boy', A(.5, 2.3), .25), ('milo', A(-.95, -1.2), .15), ('bob', A(1.25, 1.6), .1), ('mail', A(-1.35, 2.6), .3), ('pony', A(1.9, 3.6), .1)]; s.use('lane', *[q[0] for q in L]); s.g2.place((X4 + 5, 50, -21), 0); both(s, 0); crowd(s, [q + (1,) for q in L], t); [s.c[q[0]].p.update(TIP(t, i), f=dict(SHH if i % 2 else SLY)) for i, q in enumerate(L)]; s.shot((X4 - .2, -6.3, 1.8), (X4 + .25, 1, 2.35), 19)
def M5(s, t):
    A = lambda x, y: (X5 + x, y, 0.); L = [('mayor', A(0, -.6), 0., 2), ('milo', A(-1.15, .15), .4, 1), ('crank', A(1.5, .5), -.5, 0), ('kbaker', A(0, 0), 0, 0), ('pony', A(-2.2, 1.3), .8, 3), ('beard', A(2.5, 1.5), -.9, 1), ('kid2', A(.85, 1.2), -.2, 5), ('mom', A(-1.3, 2.0), .3, 0)]; L = [q for q in L if q[0] in s.c]; s.use('plaza', 'dog', 'poster', *[q[0] for q in L]); s.p['poster'].root.matrix_basis = T(X5 - 2.0, 2.2, .75) @ R('Z', .16) @ Sc(1.05, 1.05, 1.05); 'dog' in s.p and setattr(s.p['dog'].root, 'matrix_basis', T(X5 + 1.0, -1.1, 0) @ R('Z', .6) @ Sc(.8, .8, .8)); crowd(s, L, t); s.shot((X5 - .6, -6.9, 2.8), (X5 + .05, 1, 2.45), 19)
def M6(s, t):
    A = lambda x, y: (X0 + x, y, 0.); L = [('milo', A(-.5, -.5), .1, 5), ('baker', A(-2.6, .9), .7, 2), ('kbeard', A(1.0, .2), -.3, 1), ('bob', A(2.3, 1.0), -.6, 0), ('nia', A(-1.35, .7), .3, 5), ('otto', A(.35, 1.7), 0, 3), ('mom', A(1.5, 2.4), -.2, 4), ('kid1', A(-.6, 2.6), .2, 1), ('mail', A(-1.9, 2.5), .4, 3)]; s.use('street', 'biscotti', 'counter', *[q[0] for q in L]); s.p['counter'].root.matrix_basis = T(X0 + 1.75, 2.9, .10) @ R('Z', -.12) @ Sc(.74, .74, .74); s.p['counter'].flip(0.); near(s, t); crowd(s, L + [('biscotti', A(.3, -1.0), .4)], t, -.12); s.g2.eye(-1, 1., (.1, -.4)); s.shot((X0 + .2, -6.2, 1.25), (X0, 1, 2.15), 18)
def M7(s, t):
    s.use('palm', 'nest', 'bird', 'h1', 'milo', 'boy', 'mom'); s.g2.place((X1, 48, -22), 0); both(s, .8, (0, -.7)); A = lambda x, y: (X1 + x, y, 0.); s.p['nest'].at(A(-1.0, -1.6)[:2] + (-.16,), 0, 0, 0, .8); s.p['bird'].at(A(-1.0, -2.0)[:2] + (.19,), .3, 0, 0, .85); s.p['h1'].at(A(-2.6, 4.4), .25, 0, 0, .8); crowd(s, [('milo', A(.85, -1.4), -.15, 1), ('mom', A(1.95, .2), -.3, 3), ('boy', A(.2, .6), .1, 5)], t); s.shot((X1 - .5, -10.0, 4.6), (X1, 3, 3.3), 19)
def M8(s, t):
    N = ('milo', 'mayor', 'mom', 'kbeard', 'kid1', 'otto', 'teach', 'baker', 'bob', 'boy', 'pony', 'nia', 'beard'); s.use('bridge', 'stars', *N); s.lk = NIGHT; s.p['stars'].at((0, 0, 40)); a, b = pl.BR; d = (b - a).normalized(); n = Vector((d.y, -d.x, 0)); U = lambda u, x: tuple(pl.bpt(u) + n * x); y0 = .175
    crowd(s, [(q, U(y0 + .0095 * i + .006 * (i // 2), (-.78, .74)[i % 2] * (1 if i else .9) * (.35 if i in (5, 8, 11) else 1)), (.45, -.45)[i % 2] + .1, (1, 2, 5, 4)[i % 4]) for i, q in enumerate(N)], t); s.g.eye(-1, .8, (0, .1)); s.g.eye(1, .8, (0, .1)); p = pl.bpt(y0 - .078); s.shot(tuple(p + Vector((.1, -.6, 2.9))), tuple(pl.bpt(y0 + .08) + Vector((-.1, 0, 1.75))), 18)
def M9(s, t):
    A = lambda x, y: (X9 + x, y, 0.); N = ('teach', 'milo', 'boy', 'kid1', 'kid2'); s.use('class', *N); crowd(s, [('teach', A(1.72, 1.9), -.35, 1), ('milo', A(-.92, .9), .25, 1), ('boy', A(-2.5, 1.0), .6, 4), ('kid1', A(2.55, 1.1), -.5, 4), ('kid2', A(-1.72, 1.8), .5, 2)], t); s.shot((X9 - .15, -4.7, 2.0), (X9 + .05, 2, 2.15), 19)
def PAIN(s, t):      # what is painted on the picture = first frame of the memory; 3:4, same camera height
    s.use('palm', 'nest', 'bird'); s.g2.place((X1, 48, -22), 0); both(s, .8, (0, -.7)); s.p['nest'].at((X1 - .1, -1.6, .05), 0, 0, 0, .95); s.p['bird'].at((X1 - .1, -2.0, .44), .3, 0, 0, 1.); s.shot((X1, -9.4, 3.2), (X1, 3, 3.9), 20)
def M9P(s, t): s.use('class'); q = pl.PIC; s.shot((X9 + q.x, q.y - pl.PH * .99, q.z), (X9 + q.x, q.y, q.z), 24)      # end of the push-in: the painting fills the frame
def M7P(s, t): PAIN(s, t)      # ... and the same view comes alive
def R1(s, t): M2(s, t); [c.show(False) for c in s.c.values()]; s.on = []; B = s.p['rules'].root.matrix_basis; s.shot(tuple(B @ Vector((.1, -4.3, 1.75))), tuple(B @ Vector((0, 0, 1.72))), 24)
def R2(s, t): M5(s, t); [c.show(False) for n, c in s.c.items()]; s.on = []; s.p['dog'].show(False); B = s.p['poster'].root.matrix_basis; s.shot(tuple(B @ Vector((.2, -3.3, 1.6))), tuple(B @ Vector((0, 0, 1.62))), 24)
def R3(s, t): M6(s, t); [c.show(False) for n, c in s.c.items()]; s.on = []; B = s.p['counter'].root.matrix_basis; s.p['counter'].flip(0. if t < .75 else .52 if t < .85 else 1.); s.shot(tuple(B @ Vector((-.1, -5.9, 2.5))), tuple(B @ Vector((0, 0, 2.75))), 24)
def CAST(s, t):
    N = ['milo', 'mayor', 'baker', 'mom', 'teach', 'kbeard', 'mail', 'otto', 'nia', 'crank', 'bob', 'pony', 'beard', 'boy', 'kid1', 'kid2', 'baby']; s.use('plaza', 'dog', 'biscotti', *N); crowd(s, [(n, (X5 - 2.75 + 1.1 * (i % 6), -1.2 + 1.5 * (i // 6), .95 * (i // 6)), 0., i) for i, n in enumerate(N)] + [('biscotti', (X5 - 1.0, -2.0, 0), .3)], t); 'dog' in s.p and setattr(s.p['dog'].root, 'matrix_basis', T(X5 + 1.2, -2.0, 0) @ R('Z', .5) @ Sc(.8, .8, .8)); s.shot((X5, -10.5, 2.6), (X5, 0, 1.9), 17)
POSES = {k: v for k, v in globals().items() if k in ('M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M9P', 'M7P', 'PAIN', 'R1', 'R2', 'R3', 'CAST')}
