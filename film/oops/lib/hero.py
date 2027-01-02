"""The new main character: broad block body, small head, tousled hair, traveller's outfit with a pack.  Three own designs: a, b, c."""
from .bloc import *; from . import bloc, cast; import bmesh
from mathutils import noise
DES = dict(
 a=dict(skin='#f3bd94', hair=('#6a3517', '#8a4a20', '#a85f2c'), jacket='#12a594', trim='#ffc93a', shirt='#fff3dc', pants='#7a4a2a', shoe='#4a2c1a', glove='#8a5228', iris='#3f8f4a', scarf='#e8402f'),
 b=dict(skin='#c98d60', hair=('#221716', '#35231e', '#4a322a'), jacket='#ffb81f', trim='#3a4f9c', shirt='#3a4f9c', pants='#35509a', shoe='#e8402f', glove='#ffe3a8', iris='#7a4a22', goggles='#e8402f'),
 c=dict(skin='#f7cba6', hair=('#c98a1f', '#eab03a', '#ffd163'), jacket='#ff7f2a', trim='#fff3dc', shirt='#2b3f86', cap_='#2b3f86', pants='#4f6b3a', shoe='#ffffff', glove='#f7cba6', iris='#2f7fd0', stripes=1, cap=1))
HK = .365 / .44
def tuft(P, d, ln, w, m, par, tw_=0.):
    """one chunky pointed lock: wide root, soft tip, slightly bent"""
    ln *= HK; w *= HK; d = Vector(d).normalized(); q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); e = empty(par, T(*P) @ q @ R('Z', tw_)); V = []; n = 7
    for i in range(n + 1):
        u = i / n; s_ = w * 1.42 * (1 - .80 * u ** 2.6) * (.92 + .16 * math.sin(pi * min(1, u * 1.4))); b = .30 * ln * u * u
        for a in np.arange(8) * pi / 4 + pi / 8: V.append((s_ * .62 * math.cos(a) * (1.25 if abs(math.cos(a)) > .8 else 1), s_ * .42 * math.sin(a) + b, ln * u))
    F = [(i * 8 + j, i * 8 + (j + 1) % 8, (i + 1) * 8 + (j + 1) % 8, (i + 1) * 8 + j) for i in range(n) for j in range(8)] + [tuple(range(n * 8, n * 8 + 8))]; mesh(V, F, m, e, None, True)
class Hero(Bloc):
    def __init__(s, n='milo', des='a'):
        s.D_ = D = DES[des]; s.des = des; iris0 = None
        super().__init__(n, True, 'hero', D['skin'], D['jacket'], D['pants'], D['shoe'], D['hair'][1], None, dict(leg=.55, torso=.55, tw=.55, td=.275, head=(.365, .345, .345), arm=.272, al=.444))      # measured on the reference: torso = legs = arms, arm = half a torso, head 1.3 of an arm
        h, b = s.hd, s.body; cc = CUR['col']; CUR['col'] = s.col; s.hairp = empty(h); s.tail_ = T(s.tw * .165, -s.td / 2 - .07, s.torso * .95); s.tail = empty(b); CUR['col'] = cc      # curls and the loose scarf ends hang on their own pivots
        for o in list(h.children):
            if o.data is None and o is not s.hairp and o.children and o.location.z > s.head[2] * .80: o.parent = s.hairp
        for o in list(b.children):
            q = o.matrix_basis.translation
            if o.data is not None and s.tw * .1 < q.x < s.tw * .30 and q.y < -s.td / 2 - .055 and s.torso * .5 < q.z < s.torso * .88: o.parent = s.tail
    def detail(s, *a): pass
    def dress(s, k, hr, hw, hd, hh, to, tw, td, top, skin):
        D = s.D_; h, b = s.hd, s.body; B = lambda x, y, z, sx, sy, sz, m, r=.02, M=None, p=b, **q: box(sx, sy, sz, m, p, T(x, y, z) @ (M or Matrix()), r, **q); rn = lambda i: rnd(i * 7 + 3) - .5; J = mat(D['jacket'], .95, vary=.08, scale=30.); JD = mat(dk(D['jacket'], .74), .95); G = mat(D['trim'], .5); S = mat(D['shirt'], .95); le = mat('#6b3d1e', .7, vary=.12, scale=14.); led = mat('#4a2913', .7); go = mat('#ffc93a', .25, metal=.5); F = -td / 2; th = mat('#f6e3bd', .95); H3 = [mat(c, .7, name='hr' + c) for c in D['hair']]
        # ---- hair: a base cap and three layers of chunky locks
        capz = .80 if not D.get('cap') else .74; B(0, .022, hh * capz, hw * 1.05, hd * .97, hh * .36, H3[0], .09, None, h); B(0, hd * .25, hh * .56, hw * 1.07, hd * .56, hh * .74, H3[0], .08, None, h); i = 0
        if not D.get('cap'):
            for ring, (N, rr, up, ln, w) in enumerate(((16, 1.0, .05, .125, .085), (15, .86, .42, .135, .090), (11, .58, .80, .135, .092), (6, .24, 1.2, .125, .090))):
                for j in range(N):
                    i += 1; a = (j + .5 * (ring % 2)) * 2 * pi / N + rn(i) * .2; ca, sa = math.cos(a), math.sin(a); front = sa < -.35
                    if ring == 0 and front: continue
                    z = hh * (.84 + .085 * ring); wind = Vector((.62, -.22, 0)) * (.5 + .34 * ring); d = Vector((ca, sa * .9, up + rn(i + 40) * .5)) + wind; tuft((ca * hw * .48 * rr, .02 + sa * hd * .47 * rr, z), d, ln * (.85 + .4 * rnd(i + 11)), w * (.9 + .25 * rnd(i + 5)), H3[1 + (i + ring) % 2], h, rn(i) * 1.2)
        for j in range(7 if not D.get('cap') else 5): n_ = (7 if not D.get('cap') else 5) - 1; u = j / n_ * 2 - 1; tuft((u * hw * .46, -hd * .44, hh * (.97 if not D.get('cap') else .86)), (.45 + u * .35 + rn(j) * .5, -.62, -.50 - .25 * abs(u) + .25 * (j % 2)), .100 + .028 * (j % 3), .078, H3[1 + j % 2], h, rn(j))      # fringe (short enough to leave the brows free), swept to one side
        for sd in (-1, 1):
            for j in range(3): tuft((sd * hw * .50, -hd * .22 + .085 * j, hh * .84), (sd * .22, -.10, -1), .15 + .03 * (j % 2), .070, H3[1 + j % 2], h, pi / 2)
            for j in range(0): pass
        for j in range(6): u = j / 5 * 2 - 1; tuft((u * hw * .44, hd * .50, hh * .42), (u * .35, .45, -.9), .13 + .03 * (j % 2), .085, H3[1 + j % 2], h)
        f = mat(dk(D['skin'], .80), .9); [B(sd * hw * (.25 + .075 * q), s.y + .003, hh * (.345 - .03 * (q % 2)), .012, .008, .012, f, .005, None, h) for sd in (-1, 1) for q in range(3)]; [B(sd * hw * .505, .01, hh * .46, .045, .085, .095, mat(D['skin']), .02, None, h) for sd in (-1, 1)]
        # ---- jacket: open front, lapels, trim, hem
        B(0, F + .002, to * .5, tw * .42, .02, to * .98, S, .006)
        if D.get('stripes'): [B(0, F - .010, to * (.12 + .18 * q), tw * .41, .014, to * .085, mat('#fff3dc', .95), .004) for q in range(5)]
        else: [B(0, F - .010, to * (.34 + .17 * q), .026, .012, .026, go if des_a(D) else G, .008) for q in range(4)]
        for sd in (-1, 1):
            B(sd * tw * .335, F - .014, to * .575, tw * .345, .050, to * .80, J, .018); B(sd * tw * .170, F - .030, to * .575, .024, .034, to * .81, G, .008); B(sd * tw * .27, F - .030, to * .90, tw * .21, .046, tw * .17, JD, .014, R('Y', sd * .42)); B(sd * tw * .345, F - .046, to * .36, tw * .22, .018, to * .20, J, .012); B(sd * tw * .345, F - .054, to * .445, tw * .235, .016, to * .065, JD, .008); B(sd * tw * .345, F - .064, to * .435, .024, .012, .024, go, .007)
        B(0, td * .02, .100, tw * 1.075, td * 1.20, .080, J, .022) if not des_b(D) else None; B(0, td * .02, .062, tw * 1.085, td * 1.22, .022, G, .008)
        # ---- belt with buckle and pouches
        B(0, 0, .030, tw * 1.05, td * 1.13, .060, led, .014); B(0, F - .035, .030, .085, .03, .078, go, .012); B(0, F - .050, .030, .045, .02, .040, led, .006); [(B(sd * tw * .37, F - .050, .000, .12, .065, .12, le, .018), B(sd * tw * .37, F - .060, .040, .128, .065, .045, led, .012), B(sd * tw * .37, F - .096, .025, .022, .012, .022, go, .006)) for sd in (-1, 1)]
        # ---- sleeves: folded cuff, trim, shoulder cap; gloves
        for sd, u, cu, ha, _ in s.ar:
            A = s.armw; L = s.AL; B(0, 0, -.045, A * 1.07, A * 1.09, .10, JD, .03, None, u); B(0, 0, -.100, A * 1.08, A * 1.10, .018, G, .006, None, u); B(0, 0, -L * .655, A * 1.10, A * 1.12, L * .13, JD, .022, None, u); B(0, 0, -L * .585, A * 1.105, A * 1.125, .016, G, .006, None, u)
            if des_a(D): B(0, 0, -.012, A * 1.06, A * 1.08, L * .14, mat(D['glove'], .8), .02, None, ha); B(0, -A * .55, -L * .07, A * .5, .012, .020, led, .004, None, ha)
        # ---- trousers and laced boots
        for sd, l in s.lg:
            w = s.lw; lg = s.leg; sh = mat(D['shoe'], .6); so = mat('#f3e6c8', .8) if not des_a(D) else mat('#2c1a10', .8); B(0, -.018, -lg + .030, w * 1.10, td * 1.20, .060, so, .016, None, l); B(0, -.020, -lg + .115, w * 1.07, td * 1.14, .125, sh, .032, None, l); B(0, 0, -lg + .195, w * 1.09, td * 1.08, .048, mat(dk(D['pants'], .78), .95), .014, None, l); [B(0, -td * .60, -lg + .095 + .032 * q, w * .48, .014, .013, th, .004, R('Y', .22 * (-1) ** q), l) for q in range(3)]
            B(sd * w * .0, -td * .505, -lg * .50, w * .62, .014, w * .55, mat(dk(D['pants'], 1.22), .95), .008, None, l); bits(sq(0, -td * .505 - .009, -lg * .50, w * .47), th, l)
        # ---- backpack: wooden frame, flap, bedroll, lantern
        y = td / 2; B(0, y + .115, to * .50, tw * .74, .21, to * .78, le, .045); B(0, y + .125, to * .84, tw * .78, .235, to * .20, led, .04); B(0, y + .235, to * .36, tw * .46, .07, to * .34, le, .028); B(0, y + .245, to * .50, tw * .48, .075, to * .09, led, .018); B(0, y + .288, to * .46, .045, .014, .055, go, .008); [(B(sd * tw * .20, y + .246, to * .80, .038, .02, to * .30, mat('#c98a4b', .8), .008), B(sd * tw * .20, y + .258, to * .70, .052, .014, .040, go, .008)) for sd in (-1, 1)]
        rl = mat({'a': D.get('scarf'), 'b': '#35509a', 'c': '#4f6b3a'}.get(s.des), .95, vary=.08, scale=30.); box(tw * .96, .165, .165, rl, b, T(0, y + .12, to * 1.055), .070, seg=5); [B(sd * tw * .30, y + .12, to * 1.055, .036, .178, .178, led, .072) for sd in (-1, 1)]; [B(sd * (tw * .485), y + .12, to * 1.055, .010, .10, .10, mat('#fff3dc', .9), .045) for sd in (-1, 1)]
        for sd in (-1, 1): B(sd * tw * .335, F - .046, to * .70, .055, .018, to * .56, led, .008); B(sd * tw * .335, 0, to * .995, .055, td * 1.16, .022, led, .008); B(sd * tw * .335, F - .058, to * .60, .066, .014, .036, go, .006)
        # ---- one signature piece each
        if D.get('scarf'):
            q = mat(D['scarf'], .95, vary=.10, scale=36.); B(0, -.005, to * 1.005, tw * .66, td * 1.28, .105, q, .045); B(0, -.02, to * 1.055, tw * .54, td * 1.18, .07, q, .035); B(tw * .17, F - .070, to * .80, .105, .040, to * .40, q, .018, R('Y', -.10)); B(tw * .16, F - .080, to * .945, .125, .065, .085, q, .025); [B(tw * .15 + .026 * j, F - .070, to * .575, .016, .024, .05, mat('#fff3dc', .95), .005) for j in range(4)]; B(tw * .165, F - .092, to * .66, .108, .006, .022, mat('#fff3dc', .95), .003, R('Y', -.10))
        if D.get('goggles'):
            q = mat(D['goggles'], .5); B(0, .01, hh * .92, hw * 1.16, hd * 1.16, .050, led, .018, None, h); [(lathe([(0, .0), (.074, 0), (.080, .02), (.078, .060), (.060, .066), (.056, .05), (0, .05)], q, h, T(sd * hw * .215, -hd * .55, hh * .93) @ R('X', pi / 2 + .18) @ Sc(HK, HK, HK), 20), ball(.058, mat('#6fe0ff', .08, .25, name='glass'), h, T(sd * hw * .215, -hd * .55 - .046, hh * .935) @ R('X', .18) @ Sc(HK, .35 * HK, HK), 18)) for sd in (-1, 1)]; B(0, -hd * .60, hh * .93, .045, .03, .026, q, .008, None, h); B(0, td * .15, to * 1.02, tw * .74, td * 1.1, .10, JD, .04)
        if D.get('cap'):
            q = mat(D['cap_'], .9); w = mat('#ffc93a', .9); box(hw * 1.16, hd * 1.16, hh * .36, q, h, T(0, .012, hh * .86), .10, .84, .84, 'b', 5); B(0, -hd * .70, hh * .895, hw * .92, .17, .034, q, .016, R('X', .16), h); B(0, 0.012, hh * .885, hw * 1.17, hd * 1.17, .036, w, .012, None, h); ball(.030, w, h, T(0, .012, hh * 1.235), 12); mesh([(-.085, 0, -.045), (.085, 0, -.045), (.03, 0, .06), (0, 0, .02), (-.03, 0, .085), (0, -.012, -.02)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5)], w, h, T(0, -hd * .575, hh * 1.05) @ R('X', -.14) @ Sc(HK, HK, HK)); B(0, td * .2, to * 1.03, tw * .70, td * 1.05, .12, JD, .05)
def des_a(D): return 'scarf' in D
def des_b(D): return 'goggles' in D
