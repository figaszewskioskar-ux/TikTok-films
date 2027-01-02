"""Blocky cast. Own models: big rounded-block head, tapered body, two-part arms, chunky boots."""
from .core import *
INK = '#2a1b2c'
class Face:
    """flat face decals; redrawn each frame from numbers"""
    N = 28
    def __init__(s, par, y, zc, gap, ew, eh, mz, mw, skin, brow=INK, browh=.03, mouth=True, bo=(.66, .28)):
        s.bo = bo; s.__dict__.update(y=y, zc=zc, gap=gap, ew=ew, eh=eh, mz=mz, mw=mw, browh=browh); n = s.N; fan = [(i, (i + 1) % n, n) for i in range(n)]; z = [(0, 0, 0)] * (n + 1); W, B = mat('#ffffff', .35), mat('#1c1220', .25); H = mat('#ffffff', .4, .6, name='hl'); s.eyes = []
        for sd in (-1, 1): s.eyes.append((sd, mesh(z, fan, W, par), mesh(z, fan, B, par), mesh(z, fan, H, par), mesh([(0, 0, 0)] * 24, [(i, i + 1, i + 13, i + 12) for i in range(11)], mat(INK, .5), par), box(ew * 1.25, .03, browh, mat(brow, .7), par, r=.012)))
        s.m = None
        if mouth:
            C = 17; s.C = C; st = [(i, i + 1, C + i + 1, C + i) for i in range(C - 1)]; f = [tuple(a + 2 * C * k for a in q) for k in range(3) for q in st]; s.m = mesh([(0, 0, 0)] * (6 * C), f, [mat('#5a1426', .6), mat('#ffffff', .4), mat('#f0667c', .6)], par, mi=[k for k in range(3) for _ in st])
    def draw(s, lid=1., tilt=0., look=(0, 0), brow=0., bang=0., mw=1., mo=0., sm=.4, mx=0., pup=1., wob=0.):
        """lid 0..1 open, tilt >0 angry / <0 sad, brow lift, bang brow angle, mo open 0..1, sm smile -1..1"""
        n = s.N; a = np.arange(n) * 2 * pi / n; sq = lambda c: np.sign(c) * np.abs(c) ** .72; cx, cz = sq(np.cos(a)), sq(np.sin(a))
        for sd, w, p, h, l, b in s.eyes:
            zl = lambda x: -s.eh / 2 + s.eh * (.06 + .94 * lid) + np.where(True, tilt * (x * sd - 0) * .9, 0) - abs(tilt) * s.eh * .18 * (lid > .2); X = cx * s.ew / 2; Z = np.minimum(cz * s.eh / 2, zl(X)); o = lambda X, Z, d: np.c_[np.r_[X, X.mean()] + sd * s.gap / 2, np.full(n + 1, s.y - d), np.r_[Z, Z.mean()] + s.zc]
            setv(w, o(X, Z, .004)); pw, ph = s.ew * .31 * pup, s.eh * .34 * pup; px = look[0] * s.ew * .2 - sd * s.ew * .05; pz = look[1] * s.eh * .17; X = np.clip(cx * pw + px, -s.ew * .48, s.ew * .48); Z = np.minimum(cz * ph + pz, zl(X)); Z = np.maximum(Z, -s.eh * .48); setv(p, o(X, Z, .007)); hx, hz = px - pw * .35, pz + ph * .42; X = cx * pw * .34 + hx; Z = np.minimum(cz * pw * .38 + hz, zl(X)); setv(h, o(X, Z, .010))
            x = np.linspace(-1, 1, 12) * s.ew * .53; top = np.minimum(s.eh / 2 * np.sqrt(np.maximum(0, 1 - (np.abs(x) / (s.ew * .531)) ** 2.9)), zl(x)); th = s.eh * .075; setv(l, np.r_[np.c_[x + sd * s.gap / 2, np.full(12, s.y - .012), top + s.zc + th * .6], np.c_[x + sd * s.gap / 2, np.full(12, s.y - .012), top + s.zc - th * .4]])
            b.matrix_basis = T(sd * s.gap / 2, s.y - .006, s.zc + s.eh * (s.bo[0] + s.bo[1] * brow)) @ R('Y', -sd * bang)
        if s.m:
            C = s.C; u = np.linspace(-1, 1, C); W = s.mw * mw * (1 - .25 * mo * (1 - abs(sm))); c = sm * s.mw * .42; base = c * (u ** 2 - .5); H = s.mw * .95 * mo + .016; env = np.sqrt(np.maximum(0, 1 - np.abs(u) ** 2.6)); up = base + env * .012 * (1 + 2 * mo) + .004; lo = base - env * H - .004 * (mo < .05); x = u * W / 2 + mx
            if wob: q = np.sin(u * 4 + wob) * .0025 if wob < 50 else np.sin(u * 7.5 + wob) * s.mw * .055; up = up + q; lo = lo + q
            g = lambda x, z, d: np.c_[x, np.full(C, s.y - d), z + s.mz]; h = np.maximum(0, up - lo); on = float(mo > .22); tt = up - h * .26 * on; tb = lo + h * .32 * on * env; s_ = .97; setv(s.m, np.r_[g(x, up, .004), g(x, lo, .004), g(x * s_, up - .003 * on, .006 if on else .001), g(x * s_, np.minimum(tt, up - .003), .006 if on else .001), g(x * .62, np.maximum(tb, lo), .0065 if on else .001), g(x * .62, lo + .003 * on, .0065 if on else .001)])
def seg(o, a, b, roll=Vector((0, 1, 0))):
    """orient block (origin at top, length along -Z) from a to b"""
    z = (a - b).normalized(); x = roll.cross(z); x = x.normalized() if x.length > 1e-4 else Vector((1, 0, 0)); y = z.cross(x); o.matrix_basis = Matrix(((x[0], y[0], z[0], a[0]), (x[1], y[1], z[1], a[1]), (x[2], y[2], z[2], a[2]), (0, 0, 0, 1)))
REST = dict(pos=(0, 0, 0), yaw=0., lean=0., roll=0., twist=0., head=(0, 0, 0), hl=None, hr=None, legs=(0, 0), spread=0., sq=1., f={})
class Human:
    def __init__(s, n, leg=.46, torso=.40, tw=.46, td=.28, head=(.58, .50, .50), skin='#8d5636', top='#ffc21f', pants='#39407a', shoe='#12c4ba', hair='#2a1a1c', arm=.15, kind='', eye=1., brow=None, coat=False, sleeve=None, browh=.03, sole='#fff6e6'):
        s.n, s.leg, s.torso, s.tw, s.head, s.armw = n, leg, torso, tw, head, arm; s.col = group(n); s.root = empty(); s.body = empty(s.root); s.hd = empty(s.body); hw, hd, hh = head; s.H = leg + torso + hh; sk, tp, pt, sh, hr = mat(skin), mat(top, .8), mat(pants, .8), mat(shoe, .45), mat(hair, .75); s.sk = sk
        box(tw, td, torso + .04, tp, s.body, T(0, 0, -.03), .05, .86, .92, 'b'); box(tw * .97, td * .97, .1, pt, s.body, T(0, 0, -.07), .03, org='b')
        if coat: box(tw * 1.12, td * 1.15, leg * .62, tp, s.body, T(0, 0, .04), .04, .9, org='t')
        s.lg = []; s.lw = tw * .43
        for sd in (-1, 1): l = box(s.lw, td * .72, leg - .06, pt, s.root, r=.035, org='t'); box(s.lw * 1.12, td * 1.15, .13, sh, l, T(0, -td * .16, -leg), .045, org='b'); box(s.lw * 1.16, td * 1.2, .035, mat(sole), l, T(0, -td * .16, -leg - .001), .012, org='b'); s.lg.append((sd, l))
        L = (torso + .1) * .52; s.L = L; s.ar = []; sl = mat(sleeve, .8) if sleeve else tp
        for sd in (-1, 1): s.ar.append((sd, box(arm, arm, L + arm * .5, sl, s.body, r=.04, org='t'), box(arm * .94, arm * .94, L, sl, s.body, r=.04, org='t'), box(arm * 1.04, arm * 1.08, arm * 1.05, sk, s.body, r=.045), box(arm * .34, arm * .42, arm * .6, sk, s.body, r=.02)))
        box(hw * .36, hd * .4, .08, sk, s.body, T(0, 0, torso - .01), .02); box(hw, hd, hh, sk, s.hd, T(0, 0, 0), .085, .97, org='b', seg=4); y = -hd / 2; s.y = y
        e = eye * hw; s.face = Face(s.hd, y, hh * .53, hw * .44, e * .27, e * .34, hh * .205, hw * .36, skin, brow or hair, browh)
        for sd in (-1, 1): box(.035, .09, .11, sk, s.hd, T(sd * hw * .5, .0, hh * .46), .015)
        s.dress(kind, hr, hw, hd, hh, torso, tw, td, top, skin); CUR['col'] = None; s.p = dict(REST); s.seed = sum(map(ord, n)); s.hands = {}
    def dress(s, k, hr, hw, hd, hh, to, tw, td, top, skin):
        h, b = s.hd, s.body; B = lambda x, y, z, sx, sy, sz, m, r=.04, M=None, p=h, **q: box(sx, sy, sz, m, p, T(x, y, z) @ (M or Matrix()), r, **q)
        cap = lambda m, fr=.15, dn=.34: (B(0, .02, hh * .93, hw * 1.07, hd * 1.06, hh * .24, m, .07), B(0, hd * .30, hh * (1 - dn) - .02, hw * 1.07, hd * .52, hh * dn * 1.7, m, .06))
        if k == 'nia':
            cap(hr); [B(sd * hw * .33, -hd * .46, hh * .90, hw * .34, .07, .09, hr, .03, R('Y', sd * .22)) for sd in (-1, 1)]; d = mat('#12c4ba', .5)
            for sd in (-1, 1): ball(.155, hr, h, T(sd * hw * .44, .03, hh * 1.14)); M = T(sd * hw * .36, .03, hh * 1.035) @ R('Y', sd * .6); lathe([(.085, -.02), (.10, 0), (.085, .02)], d, h, M, 16)
            bl = mat('#b0603f'); [B(sd * hw * .36, s.y + .002, hh * .30, .08, .012, .045, bl, .005) for sd in (-1, 1)]; y = mat(top, .8); dk = mat('#f0a80c', .8); B(0, td * .48, to * .90, tw * .74, .13, .17, y, .05, R('X', -.3), b); B(0, -td * .5, to * .24, tw * .52, .03, .13, dk, .012, p=b); w = mat('#ffffff'); [B(sd * .05, -td * .49, to * .74, .016, .016, .13, w, .006, p=b) for sd in (-1, 1)]
        if k == 'otto':
            w = mat('#fbfaf5', .8); tw_ = mat('#7c5b45', .9, vary=.18, scale=30.); B(0, .03, hh * .99, hw * 1.12, hd * 1.14, .13, tw_, .06); B(0, -hd * .58, hh * .945, hw * .86, .20, .04, tw_, .018, R('X', .16)); B(0, 0, hh * 1.07, .05, .05, .03, tw_, .01)
            [B(sd * hw * .50, .07, hh * .60, .07, hd * .55, hh * .34, w, .03) for sd in (-1, 1)]; [B(sd * .085, s.y - .035, hh * .285, .185, .075, .085, w, .035, R('Y', sd * .30)) for sd in (-1, 1)]; B(0, s.y - .03, hh * .40, .10, .09, .09, mat('#e59f78'), .035); g = mat('#3a2a2a', .3)
            for sd in (-1, 1): a = np.arange(25) * 2 * pi / 24; tube([(math.cos(x) * .112 + sd * hw * .22, s.y - .022, math.sin(x) * .112 + hh * .53) for x in a], .010, g, h)
            B(0, s.y - .022, hh * .54, .06, .016, .016, g, .004); [B(0, 0, z, tw * 1.02, td * 1.02, .05, mat('#2f7d45', .85), .02, p=b) for z in (.0,)]; B(0, -td * .47, to * .93, .20, .05, .09, mat('#fff3df'), .02, p=b)
            for x in (-.17, 0, .17): B(x, -td * .495, to * .46, .03, .02, to * .72, mat('#379150', .85), .008, p=b)
        if k == 'crank':
            bk = mat('#2c2838', .6); B(0, .0, hh * .96, hw * 1.35, hd * 1.38, .045, bk, .02); B(0, .0, hh * .97, hw * .98, hd * 1.0, .26, bk, .10, org='b'); B(0, 0, hh * 1.03, hw * 1.0, hd * 1.02, .06, mat('#8c3a55'), .01); gr = mat('#8d8a96', .85); [B(sd * hw * .50, .06, hh * .58, .06, hd * .5, hh * .42, gr, .025) for sd in (-1, 1)]
            B(0, s.y - .06, hh * .385, .10, .15, .15, mat('#e08f7c'), .045); B(0, -td * .5, to * .55, .035, .02, .035, mat('#ffd15a', .3), .01, p=b); B(0, -td * .5, to * .25, .035, .02, .035, mat('#ffd15a', .3), .01, p=b); sc = mat('#c9405a', .9); B(0, 0, to * .93, tw * .86, td * 1.22, .12, sc, .05, p=b); B(.10, -td * .62, to * .66, .11, .05, .30, sc, .02, p=b)
        if k == 'baker':
            cap(hr); ball(.13, hr, h, T(0, hd * .5, hh * .9)); w = mat('#ffffff', .85); B(0, 0, hh * 1.0, hw * .92, hd * .95, .14, w, .03, org='b'); B(0, 0, hh * 1.20, hw * 1.12, hd * 1.15, .22, w, .10, org='b'); B(0, -td * .5, to * .36, tw * .74, .03, to * .78, w, .02, p=b); B(0, -td * .52, to * .30, .15, .02, .10, mat('#ffb4c6'), .01, p=b)
        if k == 'mail': cap(hr); u = mat('#2f63c8', .6); B(0, .02, hh * 1.0, hw * 1.12, hd * 1.12, .15, u, .05); B(0, -hd * .58, hh * .95, hw * .8, .18, .03, mat('#1f3f86', .4), .012); B(0, -hd * .57, hh * 1.03, .11, .02, .08, mat('#ffd15a', .3), .01); B(0, s.y - .02, hh * .29, .22, .045, .05, hr, .02); B(-tw * .52, -.02, .02, .12, td * 1.1, .24, mat('#a8683a', .7), .03, p=b)
        if k == 'bob': cap(hr); [B(sd * hw * .47, .02, hh * .55, .09, hd * .95, hh * .80, hr, .04) for sd in (-1, 1)]; B(0, -hd * .47, hh * .88, hw * .98, .07, .13, hr, .03)
        if k == 'spiky': cap(hr); [B((i - 2) * hw * .22, -.02 + (i % 2) * .08, hh * 1.06, .11, hd * .7, .16, hr, .03, R('Y', (i - 2) * .16)) for i in range(5)]
        if k == 'beard': cap(hr); B(0, s.y + .01, hh * .06, hw * .92, .10, hh * .22, hr, .05); [B(sd * hw * .49, -.08, hh * .25, .05, hd * .6, hh * .55, hr, .02) for sd in (-1, 1)]
        if k == 'pony': cap(hr); B(0, hd * .62, hh * .72, .17, .17, hh * .75, hr, .07, R('X', -.35)); B(0, -hd * .47, hh * .90, hw * .9, .07, .10, hr, .03)
    def M_root(s): p = s.p; return T(*p['pos']) @ R('Z', p['yaw']) @ Sc(2 - p['sq'], 2 - p['sq'], p['sq'])
    def M_body(s): p = s.p; return T(0, 0, s.leg) @ R('Z', p['twist']) @ R('X', p['lean']) @ R('Y', p['roll'])
    def apply(s, t):
        p = s.p; MR = s.M_root(); MB = s.M_body(); s.root.matrix_basis = MR; s.body.matrix_basis = MB; h = p['head']; s.hd.matrix_basis = T(0, 0, s.torso) @ R('Z', h[1]) @ R('X', h[0]) @ R('Y', h[2]); inv = (MR @ MB).inverted(); s.hands = {}
        for (sd, l), a, up in zip(s.lg, p['legs'], p.get('lift', (0, 0))): l.matrix_basis = T(sd * s.tw * .245, 0, s.leg + .02 + up) @ R('Y', -sd * p['spread']) @ R('X', a)
        for (sd, u, f, ha, th), key in zip(s.ar, ('hr', 'hl')):
            q = p[key]; S = Vector((sd * (s.tw * .46 + s.armw * .42), 0, s.torso - s.armw * .55)); L = s.L
            if q is None: q = S + Vector((sd * .05, -.05, -2 * L * .97))
            elif q[0] == 'w': q = inv @ Vector(q[1])
            else: q = Vector(q)
            d = q - S; D = d.length; m = 2 * L * .995
            if D > m: d = d * (m / D); D = m; 
            D = max(D, L * .35); q = S + d.normalized() * D; k = math.sqrt(max(0, L * L - D * D / 4)); pole = Vector((sd * .75, .45, -.8)); ax = d.normalized(); pole = (pole - ax * pole.dot(ax)).normalized(); E_ = S + ax * D / 2 + pole * k
            seg(u, S + (S - E_).normalized() * s.armw * .22, E_); seg(f, E_ + (E_ - q).normalized() * s.armw * .25, q); z = (E_ - q).normalized(); seg(ha, q - z * s.armw * .28, q - z); ha.matrix_basis = ha.matrix_basis; th.matrix_basis = ha.matrix_basis @ T(-sd * s.armw * .5, -s.armw * .25, .0) @ R('Y', sd * .5); s.hands[key] = MR @ MB @ (q - z * s.armw * .3)
        f = dict(p['f']); b = t * .37 + rnd(s.seed); ph = b - math.floor(b); bl = 1 - math.exp(-((ph - .5) / .022) ** 2); f['lid'] = f.get('lid', 1.) * bl; s.face.draw(**f)
    def show(s, v): s.col.hide_render = not v
def make(n):
    D = dict(
        nia=dict(kind='nia'),
        otto=dict(kind='otto', leg=.60, torso=.58, tw=.64, td=.40, head=(.60, .52, .56), skin='#f3bf98', top='#3fa35a', pants='#6b6470', shoe='#7a4a2e', hair='#fbfaf5', arm=.18, eye=.82, browh=.045, sole='#5f3820'),
        crank=dict(kind='crank', leg=.72, torso=.62, tw=.50, td=.32, head=(.52, .48, .60), skin='#f0ae98', top='#6a5796', pants='#3a3550', shoe='#2c2838', hair='#8d8a96', arm=.16, eye=.9, coat=True, browh=.06, sole='#1d1a26'),
        baker=dict(kind='baker', leg=.56, torso=.54, tw=.60, td=.40, head=(.58, .50, .52), skin='#e9a67c', top='#ff8fae', pants='#8a5570', shoe='#ffffff', hair='#b5482a', arm=.17),
        mail=dict(kind='mail', leg=.64, torso=.56, tw=.50, td=.30, head=(.54, .48, .52), skin='#c98a5c', top='#3f78dc', pants='#274a94', shoe='#33261f', hair='#4a2c1c'),
        bob=dict(kind='bob', leg=.58, torso=.52, tw=.48, td=.30, head=(.56, .50, .52), skin='#f6c9a4', top='#ff6f59', pants='#4b5fa8', shoe='#fff0d8', hair='#3b2a5a'),
        kid1=dict(kind='spiky', leg=.40, torso=.36, tw=.42, td=.27, head=(.56, .50, .48), skin='#f5c39c', top='#54c46a', pants='#a8683a', shoe='#e84a4a', hair='#e0752a'),
        beard=dict(kind='beard', leg=.62, torso=.58, tw=.62, td=.38, head=(.58, .50, .54), skin='#9a6240', top='#ff9a3c', pants='#3f5560', shoe='#5a3b2a', hair='#241a1a', arm=.18),
        pony=dict(kind='pony', leg=.60, torso=.52, tw=.46, td=.30, head=(.56, .50, .52), skin='#7a4a30', top='#b06cf0', pants='#f2e3c8', shoe='#b06cf0', hair='#1d1620'),
        kid2=dict(kind='bob', leg=.38, torso=.36, tw=.42, td=.27, head=(.56, .50, .48), skin='#f8d0ae', top='#4fc3f0', pants='#ff8fae', shoe='#ffffff', hair='#f2c14a'))
    return Human(n, **D[n])
CAST = ['nia', 'otto', 'crank', 'baker', 'mail', 'bob', 'kid1', 'beard', 'pony', 'kid2']
class Pigeon:
    def __init__(s):
        s.n = 'biscotti'; s.col = group('biscotti'); g, d, l = mat('#8fb0cf', .7), mat('#6c8fb3', .7), mat('#b9d0e4', .7); s.root = empty(); s.b = empty(s.root); box(.25, .29, .21, g, s.b, T(0, 0, 0), .07, .84, org='b', seg=4); box(.19, .05, .13, l, s.b, T(0, -.125, .07), .024); box(.15, .17, .05, d, s.b, T(0, .19, .12) @ R('X', .35), .02)
        s.w = [box(.05, .22, .15, d, s.b, r=.022, org='t') for _ in (0, 1)]; [box(.052, .08, .02, mat('#54769b'), w, T(0, .05, -.13), .006) for w in s.w]; s.h = empty(s.b); box(.19, .18, .16, g, s.h, T(0, 0, 0), .05, .94, org='b', seg=4); o = mat('#ff9d2e', .5); s.bk = [box(.055, .07, .026, o, s.h, r=.01), box(.045, .055, .018, mat('#e8801a', .5), s.h, r=.007)]; box(.06, .03, .025, l, s.h, T(0, -.09, .077), .01)
        rd = mat('#e5383b', .8); box(.205, .20, .045, rd, s.b, T(0, -.055, .195), .018); mesh([(-.085, 0, 0), (.085, 0, 0), (0, -.02, -.11), (-.085, .012, 0), (.085, .012, 0), (0, -.008, -.11)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], rd, s.b, T(0, -.158, .20)); s.ft = [box(.055, .09, .02, o, s.root, r=.007, org='b') for _ in (0, 1)]; s.lg = [box(.022, .022, .07, o, s.root, r=.005, org='b') for _ in (0, 1)]
        s.face = Face(s.h, -.09, .092, .098, .078, .088, 0, .05, '', '#54769b', .012, False, (.50, .10)); CUR['col'] = None; s.p = {}; s.rest()
    def rest(s): s.p = dict(pos=(0, 0, 0), yaw=0., lean=0., roll=0., head=(0, 0, 0), wings=(0, 0), beak=0., f={}, sq=1.)
    def apply(s, t):
        p = s.p; s.root.matrix_basis = T(*p['pos']) @ R('Z', p['yaw']) @ Sc(1, 1, 1); s.b.matrix_basis = T(0, 0, .06) @ R('X', p['lean']) @ R('Y', p['roll']) @ Sc(2 - p['sq'], 1, p['sq']); h = p['head']; s.h.matrix_basis = T(0, -.06, .20) @ R('Z', h[1]) @ R('X', h[0]) @ R('Y', h[2])
        for sd, w, a, f, l in zip((-1, 1), s.w, p['wings'], s.ft, s.lg): w.matrix_basis = T(sd * .125, .01, .18) @ R('Y', -sd * (.10 + a)); f.matrix_basis = T(sd * .055, -.03, 0); l.matrix_basis = T(sd * .055, 0, 0)
        k = p['beak']; s.bk[0].matrix_basis = T(0, -.115, .052 + .012 * k) @ R('X', -.25 * k); s.bk[1].matrix_basis = T(0, -.108, .034 - .016 * k) @ R('X', .4 * k); f = dict(p['f']); b = t * .31 + .2; ph = b - math.floor(b); f['lid'] = f.get('lid', 1.) * (1 - math.exp(-((ph - .5) / .02) ** 2)); s.face.draw(**f)
    def show(s, v): s.col.hide_render = not v
