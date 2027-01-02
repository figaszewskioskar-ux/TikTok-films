"""People of episode 5, their thought bubbles and the things inside (all new; the jointed block body comes from bloc.py)."""
from .bloc import *; from . import bloc, cast, kit; from .globe import inst, once; from .sea import *; from .hero import tuft
FOLK = dict(
 coral=dict(kid=True, skin='#b87748', top='#ffb81f', top2='#ffffff', pants='#ffb81f', shoe='#ffffff', hair='#3a1f1a', iris='#1f9a96', style='braids', hat='shell', skirt=True),
 mayor=dict(kid=False, skin='#f6cdb0', top='#7a4fd8', top2='#ffc93a', pants='#4a3aa0', shoe='#3a2a5a', hair='#8a5a3a', iris='#4a7ad0', style='tache', hat='tall', sash='#ff6f6a'),
 tilly=dict(kid=False, skin='#8a5636', top='#19b3b0', top2='#ffffff', pants='#0f8a92', shoe='#ff8a3a', hair='#241618', iris='#6a3f1f', style='bun', hat=None, skirt=True, specs='#ffd23f'),
 finn=dict(kid=True, skin='#f9d2b2', top='#ffffff', top2='#2f7cf4', pants='#2b4fb0', shoe='#ff6f6a', hair='#f0a030', iris='#3f8fd0', style='spikes', hat=None, stripes=True, bib='#3f6fe0'),
 pearl=dict(kid=True, skin='#7a4a30', top='#ff8fc4', top2='#fff3e2', pants='#8a63e8', shoe='#ffd23f', hair='#2a1a1c', iris='#7a4a22', style='curls', hat=None, dots=True),
 rey=dict(kid=False, skin='#e9b48c', top='#ff7a4a', top2='#fff3e2', pants='#2a6a8a', shoe='#5a3a2a', hair='#3a2620', iris='#4a7a3a', style='beard', hat='cap', bib='#2a8aa8'),
 nori=dict(kid=True, skin='#f3c49a', top='#8fd84a', top2='#ffffff', pants='#ff8a3a', shoe='#19b3b0', hair='#1f1a28', iris='#5a3a1f', style='bob', hat=None, stripes=True))
class Folk(Bloc):
    def __init__(s, n): s.D_ = D = FOLK[n]; s.seed = sum(map(ord, n)); super().__init__(n, D['kid'], 'folk', D['skin'], D['top'], D['pants'], D['shoe'], D['hair'], None, D.get('fix'))
    def detail(s, *a): pass
    def dress(s, k, hr, hw, hd, hh, to, tw, td, top, skin):
        D = s.D_; h, b = s.hd, s.body; B = lambda x, y, z, sx, sy, sz, m, r=.03, M=None, p=b, **q: box(sx, sy, sz, m, p, T(x, y, z) @ (M or Matrix()), r, **q); F = -td / 2; rn = lambda i: rnd(i * 7 + s.seed) - .5; J, K, W = mat(D['top'], .5), mat(D['top2'], .5), mat('#ffffff', .5); g = mat('#ffc93a', .25, metal=.4); z = hh
        B(0, 0, to * .5, tw * 1.07, td * 1.14, to * 1.0, J, .06, seg=5)
        if D.get('stripes'): [B(0, 0, to * (.16 + .22 * i), tw * 1.08, td * 1.155, to * .10, K, .012) for i in range(4)]
        if D.get('dots'): [ball(.034, K, b, T(x * tw, F - .022, to * v) @ Sc(1, .35, 1), 12) for x, v in ((-.36, .2), (-.12, .38), (.14, .18), (.36, .42), (-.34, .62), (.10, .66), (.36, .84), (-.14, .88))]
        if D.get('skirt'): B(0, 0, .05, tw * 1.28, td * 1.50, s.leg * .58, J, .06, org='t', top=.80, seg=5); [B(0, 0, .05 - s.leg * (.44 + .09 * i), tw * (1.27 - .03 * i), td * (1.49 - .03 * i), .035, K, .012) for i in range(2)]
        if D.get('bib'): q = mat(D['bib'], .55); B(0, F - .030, to * .42, tw * .66, .045, to * .62, q, .03); B(0, 0, to * .08, tw * 1.10, td * 1.18, to * .20, q, .03); [B(sd * tw * .28, F - .026, to * .84, .07, .05, to * .42, q, .02) for sd in (-1, 1)]; [ball(.030, g, b, T(sd * tw * .28, F - .060, to * .68) @ Sc(1, .5, 1), 12) for sd in (-1, 1)]; B(0, F - .058, to * .36, tw * .34, .018, to * .26, mat(dk(D['bib'], .8), .6), .02)
        if D.get('sash'): B(0, 0, to * .55, tw * .17, td * 1.22, to * 1.22, mat(D['sash'], .5), .02, R('Y', .62)); inst(starfish('#ffc93a'), T(tw * .22, F - .09, to * .40) @ R('X', pi / 2) @ Sc(.22, .22, .22), b); [B(0, F - .032, to * v, .035, .02, .035, g, .01) for v in (.2, .75)]; B(0, 0, to * .0, tw * 1.14, td * 1.22, .07, mat('#ffc93a', .3), .02)
        B(0, 0, to * 1.0, tw * .56, td * 1.12, .07, K, .03)
        for sd, u, cu, ha, _ in s.ar: A, L = s.armw, s.AL; B(0, 0, -L * .16, A * 1.16, A * 1.16, L * .40, J, .05, None, u, seg=5); B(0, 0, -L * .36, A * 1.19, A * 1.19, .045, K, .016, None, u)
        for sd, l in s.lg: w, lg = s.lw, s.leg; B(0, -.02, -lg, w * 1.14, td * 1.28, lg * .24, mat(D['shoe'], .5), .045, None, l, org='b', seg=4); B(0, -.02, -lg - .004, w * 1.18, td * 1.34, .045, W, .014, None, l, org='b'); B(0, 0, -lg * .66, w * 1.05, td * 1.05, .06, W, .02, None, l)
        # hair and hats
        hm = mat(D['hair'], .7, vary=.12, scale=9.); st = D['style']; tf = lambda P, d, ln, w_, r=0.: tuft(P, d, ln, w_, hm, h, r); B(0, .022, z * .86, hw * 1.06, hd * .99, z * .34, hm, .08, None, h); B(0, hd * .27, z * .58, hw * 1.08, hd * .54, z * .74, hm, .07, None, h)
        fr = lambda n, w_=.075, ln=.10: [tf((u * hw * .45, -hd * .45, z * .96), (.25 + u * .5 + .4 * rn(j), -.6, -.5 - .2 * abs(u)), ln + .02 * (j % 2), w_, rn(j)) for j in range(n) for u in [j / (n - 1) * 2 - 1]]
        if st != 'curls': fr(6)
        if st == 'spikes': [tf((hw * (-.40 + .2 * i), hd * (-.22 + .24 * j), z * 1.0), (rn(i * 5 + j) * .8 + .3, -.3 + .25 * j, .9), .17 + .05 * rnd(i + j), .09, rn(i)) for i in range(5) for j in range(3)]
        if st == 'curls': [ball(.075 + .02 * rnd(i), hm, h, T(hw * .56 * cos(a) * q, hd * .10 + hd * .50 * sin(a) * q, z * zz), 14) for i, (a, q, zz) in enumerate([(j * .72, .62, 1.10) for j in range(9)] + [(j * .48 - .1, 1., .96) for j in range(13)] + [(.2 + j * .46, 1.05, .74) for j in range(7)] + [(.1 + j * .49, 1.05, .50) for j in range(7)] + [(0, 0, 1.18)])]; B(hw * .30, -hd * .50, z * 1.04, .13, .05, .09, mat('#19c3c9', .4), .03, R('Y', .4), h); B(hw * .52, -hd * .48, z * 1.07, .13, .05, .09, mat('#19c3c9', .4), .03, R('Y', -.4), h)
        if st == 'braids': [[ball(1, hm, h, T(sd * (hw * .55 + .012 * i), -.05, z * .46 - .078 * i) @ Sc(.062 - .003 * i, .062 - .003 * i, .052), 14) for i in range(6)] + [inst(starfish('#ff6f6a'), T(sd * (hw * .55 + .06), -.11, z * .46 - .45) @ R('X', pi / 2) @ Sc(.16, .16, .16), h)] for sd in (-1, 1)]
        if st == 'bun': ball(.13, hm, h, T(0, .06, z * 1.20), 18); ball(.05, g, h, T(.09, -.02, z * 1.28), 12); [tf((sd * hw * .50, -.06 + .06 * i, z * .84), (sd * .3, -.1, -1), .15, .07, 1.5) for sd in (-1, 1) for i in range(3)]
        if st == 'bob': [B(sd * hw * .54, .03, z * .46, .075, hd * .86, z * .84, hm, .035, None, h) for sd in (-1, 1)]; B(0, hd * .46, z * .42, hw * 1.06, .11, z * .80, hm, .05, None, h)
        if st in ('beard', 'tache'):
            [B(sd * hw * .49, -hd * .16, z * .48, .05, hd * .50, z * .30, hm, .02, None, h) for sd in (-1, 1)]; [tube([(sd * (.012 + .30 * hw * u), s.y - .030 + .01 * u, z * .30 - .045 * math.sin(u * 2.2) + .075 * u ** 3) for u in np.linspace(0, 1, 9)], .026 if st == 'tache' else .020, hm, h, None, 10) for sd in (-1, 1)]
            if st == 'beard': B(0, s.y + .006, z * .045, hw * .98, .085, z * .16, hm, .04, None, h)
        if D.get('specs'): gl = mat(D['specs'], .3); [tube([(math.cos(x) * hw * .225 + sd * hw * .25, s.y - .026, math.sin(x) * hw * .225 + z * .47) for x in np.arange(25) * 2 * pi / 24], .011, gl, h) for sd in (-1, 1)]; B(0, s.y - .026, z * .50, .03, .014, .014, gl, .004, None, h)
        ht = D.get('hat')
        if ht == 'shell':      # Coral's huge hat: a wide fan-shell brim; nothing ever comes out from under it
            k = kit.Kit(4); A, Q = mat('#ff8f9e', .4), mat('#ffe0e0', .4); n = 18; N_ = n * 6; V = []
            for r, zz in ((.0, .0), (.55, .0), (.80, -.015), (1.0, -.055)):
                for j in range(N_): a = j * 2 * pi / N_; w = (.5 + .5 * cos(a * n)) ** .7; e = (.94 + .10 * w if r == 1. else 1.); V.append((.50 * r * e * cos(a), .47 * r * e * sin(a), zz + .030 * r * w))
            for dz, fl in ((0., 1), (-.035, -1)): k.add([(x, y, q + dz) for x, y, q in V], [tuple((i * N_ + j, (i + 1) * N_ + j, (i + 1) * N_ + (j + 1) % N_, i * N_ + (j + 1) % N_)[::fl]) for i in range(3) for j in range(N_)], A, None, True)
            [rope(k, [(.50 * u * cos(a), .47 * u * sin(a), .034 + .004 - .055 * max(0, u - .55) / .45) for u in (.5, .7, .85, .98)], [.008, .013, .017, .020], Q, None, 7) for a in np.arange(n) * 2 * pi / n]
            k.lathe([(.245, 0), (.25, .10), (.215, .20), (.12, .265), (.001, .28)], A, Sc(1, .95, 1), 30); k.lathe([(.256, .03), (.258, .085)], mat('#19c3c9', .4), Sc(1, .95, 1), 30); inst(ob(k, 'hat').data, T(0, .0, z * .93) @ R('X', -.06) @ R('Y', .05), h); inst(starfish('#ffc93a'), T(.13, -.24, z * .93 + .085) @ R('X', pi / 2 - .1) @ Sc(.20, .20, .20), h)
        if ht == 'tall': k = kit.Kit(4); m = mat('#5a3fc0', .4); k.lathe([(.34, 0), (.35, .03), (.22, .05), (.20, .36), (.215, .40), (.0, .41)], m, None, 30); k.lathe([(.222, .06), (.220, .13)], mat('#ffc93a', .3), None, 30); inst(ob(k, 'hat').data, T(0, .01, z * .96), h); ball(.055, mat('#fff6ff', .12, spec=.8), h, T(0, -.225, z * .96 + .10), 16)
        if ht == 'cap': B(0, .01, z * .98, hw * 1.14, hd * 1.12, z * .28, mat('#ffffff', .5), .08, None, h, seg=5); B(0, -.01, z * .88, hw * 1.16, hd * 1.16, z * .11, mat('#2a6a8a', .5), .03, None, h); B(0, -hd * .68, z * .85, hw * .9, .16, .035, mat('#2a3a5a', .4), .016, R('X', .18), h); ball(.045, g, h, T(0, -hd * .60, z * .99), 12)
# ---------- things people think about; each fits in a ball of radius 1 ----------
def _k(name, f):
    def g(): k = kit.Kit(2); f(k); return ob(k, name)
    return once(('th', name), g)
def cake(k, cs=('#ffb0d6', '#fff6ea', '#8fe6df'), cn=5):
    z = -.72; k.lathe([(.01, 0), (.86, 0), (.90, .05), (.01, .06)], mat('#ffffff', .2), T(0, 0, z - .05), 36)
    for i, (r, h) in enumerate(((.66, .46), (.47, .40), (.29, .32))):
        m = mat(cs[i], .55); k.lathe([(r, 0), (r, h - .04), (r - .04, h), (0, h)], m, T(0, 0, z), 40); n = int(2 * pi * r / .17); [k.ball(.062, mat('#ffffff', .5), T(r * cos(a), r * sin(a), z + .03), 10) for a in np.arange(n) * 2 * pi / n]; w = mat(('#ffffff', '#ff8fc4', '#ffffff')[i], .45); k.lathe([(0, 0), (r * .99, 0), (r + .035, -.03), (r + .035, -.08), (r, -.09)][::-1], w, T(0, 0, z + h + .015), 40)
        for j in range(n): a = (j + .5) * 2 * pi / n; k.lathe([(.055, 0), (.050, -.09 - .09 * rnd(j + i * 9)), (.001, -.14 - .09 * rnd(j + i * 9))], w, T((r + .008) * cos(a), (r + .008) * sin(a), z + h - .02), 9)
        [k.ball(.030, mat(('#ffd23f', '#ff5f6a', '#3fb8ff', '#58d08a')[(j + i) % 4], .4), T((r + .012) * cos(a), (r + .012) * sin(a), z + h * .42 + .05 * (j % 2)), 8) for j in range(n) for a in [(j + .3) * 2 * pi / n]]; z += h
    for j in range(cn): a = j * 2 * pi / cn - .3; x, y = .17 * cos(a), .17 * sin(a); [k.lathe([(.030, .05 * q), (.030, .05 * (q + 1))], mat(('#ffffff', '#ff5f6a')[q % 2], .4), T(x, y, z), 10) for q in range(5)]; k.lathe([(.001, 0), (.042, .05), (.030, .09), (.001, .16)], mat('#ffb52e', .3, 1.6, name='flame5'), T(x, y, z + .27), 10)
def pizza(k):
    k.add([(-.62, 0, .55), (.62, 0, .55), (0, 0, -.72), (-.62, .12, .55), (.62, .12, .55), (0, .12, -.72)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], mat('#ffcf4a', .45)); rope(k, [(-.70, .06, .56), (-.35, .04, .66), (0, .03, .69), (.35, .04, .66), (.70, .06, .56)], [.11, .135, .14, .135, .11], mat('#e0954a', .6), None, 14); [k.lathe([(0, 0), (r, 0), (r, .05), (r * .9, .07), (0, .07)][::-1], mat('#e8483f', .45), T(x, -.0, z) @ R('X', pi / 2), 20) for x, z, r in ((-.27, .28, .15), (.24, .30, .16), (.0, -.08, .14), (-.02, .42, .11))]; [rope(k, [(x, -.03, .5 - abs(x) * .4), (x, -.04, z)], [.05, .065], mat('#ffcf4a', .45), None, 10) for x, z in ((-.45, .02), (.42, .06), (.16, -.50))]; [k.ball(.05, mat('#58b04a', .5), T(x, -.05, z) @ Sc(1, .5, .7), 9) for x, z in ((-.05, .22), (.36, .10), (-.16, .02), (.06, -.34))]
def icecream(k):
    k.lathe([(.01, -.85), (.33, .02), (.30, .05)], mat('#e8a04a', .6), None, 20); [rope(k, [(.335 * u * cos(a + s * u * 1.1), .335 * u * sin(a + s * u * 1.1), -.85 + .87 * u) for u in np.linspace(.15, 1, 9)], [.012] * 9, mat('#c97f2e', .6), None, 6) for a in np.arange(8) * pi / 4 for s in (-1, 1)]; [k.ball(r, mat(c, .6), T(x, y, z), 22) for r, c, x, y, z in ((.34, '#ff9ccb', -.17, -.05, .22), (.34, '#8fe6df', .20, .0, .25), (.32, '#fff0b8', 0, -.05, .58))]; k.ball(.11, mat('#ff3f4f', .2), T(.02, -.08, .93), 14); [k.ball(.032, mat(c, .4), T(x, -.34, z), 8) for c, x, z in (('#ffffff', -.2, .3), ('#ffd23f', .2, .33), ('#ff5f6a', .05, .62), ('#3fb8ff', -.1, .7))]
def duck(k):
    y, o = mat('#ffd52e', .25), mat('#ff8a2e', .35); k.ball(.56, y, T(.08, 0, -.30) @ Sc(1.15, .85, .78), 26); k.ball(.38, y, T(-.28, 0, .36), 24); k.lathe([(.22, 0), (.10, .26), (.01, .40)], y, T(.55, 0, -.18) @ R('Y', .75), 14); k.ball(.15, o, T(-.64, 0, .30) @ Sc(1.2, 1.1, .45), 14); [(k.ball(.070, mat('#ffffff', .3), T(-.50, sd * .24, .46), 12), k.ball(.048, mat('#1c1220', .2), T(-.545, sd * .27, .46), 10)) for sd in (-1, 1)]; [k.ball(.30, y, T(.20, sd * .42, -.25) @ Sc(1.1, .35, .7), 16) for sd in (-1, 1)]
def sock(k):
    P = [(-.08, 0, .72), (-.08, 0, .35), (-.06, 0, .0), (.02, 0, -.30), (.22, 0, -.50), (.50, 0, -.56), (.66, 0, -.54)]; c = ('#ff6f6a', '#ffffff'); Q = [Vector(p) for p in P]; F = [Q[min(int(u), 5)].lerp(Q[min(int(u), 5) + 1], u - min(int(u), 5)) for u in np.linspace(0, 6, 25)]; rr = [.255] * 12 + [.27, .285, .29, .29, .285, .275, .27, .26, .25, .235, .205, .15, .05]; [rope(k, F[i * 3:i * 3 + 4], rr[i * 3:i * 3 + 4], mat(c[i % 2], .9), None, 20) for i in range(8)]; k.lathe([(.27, 0), (.30, .04), (.30, .17), (.26, .20), (.20, .18)], mat('#ffd23f', .9), T(-.08, 0, .66), 24)
def cookie(k): k.lathe([(.01, -.10), (.60, -.10), (.69, -.03), (.68, .05), (.58, .11), (.01, .13)], mat('#e8a85a', .7, vary=.1, scale=5.), R('X', pi / 2), 34); [k.ball(.095, mat('#5a2f1c', .4), T(x, -.11, z) @ Sc(1, .6, 1), 12) for x, z in ((-.3, .3), (.1, .42), (.42, .12), (-.05, .05), (-.46, -.08), (.2, -.28), (-.2, -.42), (.45, -.3), (-.14, .56))]
TH = dict(cake=cake, pizza=pizza, icecream=icecream, duck=duck, sock=sock, cookie=cookie)
class Thought:
    """a glossy bubble with a thing inside and two small ones that lead to the head"""
    def __init__(s, what):
        s.col = group('th'); s.root = empty(); s.b = empty(s.root); s.what = what; s.it = empty(s.b); inst(_k(what, TH[what]), None, s.it); s.sk = ball(1., soap(), s.b, None, 48); s.sk.visible_shadow = False; w = mat('#ffffff', .2, 1.1, name='shine5')
        for a0, a1, r, q in ((.60, .86, .84, .050), (.905, .945, .84, .045), (1.72, 1.80, .86, .030)): o = tube([(r * .98 * cos(a), -.45, r * .98 * sin(a)) for a in np.linspace(a0 * pi, a1 * pi, 15)], q, w, s.b, None, 8); o.visible_shadow = False
        s.sm = [ball(1., soap('soap2', fill=.30), s.root, None, 24) for _ in range(2)]; [setattr(o, 'visible_shadow', False) for o in s.sm]; CUR['col'] = None
    def at(s, head, pos, r, t=0., spin=0., tilt=0., k=.78):
        """head = top of the head, pos = centre of the bubble, both in the world of the ride"""
        a, p = Vector(head), Vector(pos); w = 1 + .018 * sin(t * 3.1); s.b.matrix_basis = T(*(p + Vector((.02 * sin(t * 1.3), 0, .03 * sin(t * 1.9))))) @ Sc(r * w, r * w, r / w); s.it.matrix_basis = R('X', tilt) @ R('Z', spin) @ Sc(k, k, k); d = p - a; L = d.length; e = a + d * max(0., (L - r) / L); [setattr(o, 'matrix_basis', T(*(a.lerp(e, u) + Vector((.05 * r * sin(t * 2 + i), 0, 0)))) @ Sc(q * r, q * r, q * r)) for i, (o, u, q) in enumerate(zip(s.sm, (.28, .72), (.10, .17)))]
    def show(s, v): hidc(s.col, not v)
def crab():
    """Pinch, the little town crab (always thinking about cookies)"""
    def f():
        k = kit.Kit(6); c, d = mat('#ff5f4a', .3), mat('#ffb09a', .4); k.ball(.34, c, T(0, 0, .30) @ Sc(1.25, .9, .78), 26); k.ball(.30, d, T(0, -.06, .22) @ Sc(1.1, .86, .6), 20)
        for sd in (-1, 1):
            [rope(k, [(sd * .30, .12 - .14 * i, .22), (sd * (.50 + .03 * i), .14 - .17 * i, .26), (sd * (.58 + .03 * i), .14 - .20 * i, .02)], [.05, .042, .026], c, None, 9) for i in range(3)]; rope(k, [(sd * .34, -.14, .34), (sd * .52, -.26, .44), (sd * .56, -.30, .58)], [.06, .055, .06], c, None, 10); M = T(sd * .58, -.32, .74) @ R('Y', sd * .2); k.ball(.17, c, M @ Sc(1, .7, 1.05), 18); [k.lathe([(.085, 0), (.06, .13), (.005, .22)], c, M @ T(sd * x, 0, .09) @ R('Y', sd * a), 12) for x, a in ((-.07, -.25), (.09, .35))]
            rope(k, [(sd * .13, -.16, .48), (sd * .15, -.20, .62)], [.032, .028], c, None, 9); k.ball(.105, mat('#ffffff', .3), T(sd * .15, -.21, .69), 16); k.ball(.066, mat('#241428', .2), T(sd * .145, -.285, .70), 14); k.ball(.022, mat('#ffffff', .3, .6, name='glint5'), T(sd * .145 - .02, -.342, .725), 8); k.ball(.05, mat('#ff9ccb', .6), T(sd * .26, -.265, .28) @ Sc(1, .4, .7), 10)
        rope(k, [(.09 * cos(a), -.325, .30 + .06 * sin(a)) for a in np.linspace(pi * 1.1, pi * 1.9, 9)], [.013] * 9, mat('#3a1420', .4), None, 7); return ob(k, 'crab')
    return once('crab5', f)
