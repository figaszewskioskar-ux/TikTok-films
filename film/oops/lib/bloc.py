"""Second look: straight toy-block bodies (single-piece arms), sculpted hair, layered clothes.  Importing this module restyles the whole cast."""
from .core import *; from . import cast
from .cast import Human, Face, seg
def locks(L, m, par):
    """many tapered hair locks in one mesh.  L = (base, direction, length, width, droop)"""
    V, F = [], []; n, g = 5, 6
    for b, d, ln, w, dr in L:
        b, d = Vector(b), Vector(d).normalized(); k0 = len(V)
        for i in range(n + 1):
            t = i / n; p = b + d * ln * t + Vector((0, 0, -dr * t * t)); ax = (d * ln + Vector((0, 0, -2 * dr * t))).normalized(); q = ax.to_track_quat('Z', 'Y'); r = w * (1 - t ** 1.7) * (.85 + .5 * t * (1 - t)) + .002
            V += [tuple(p + q @ Vector((r * math.cos(a), r * .72 * math.sin(a), 0))) for a in np.arange(g) * 2 * pi / g]
        F += [(k0 + i * g + j, k0 + i * g + (j + 1) % g, k0 + (i + 1) * g + (j + 1) % g, k0 + (i + 1) * g + j) for i in range(n) for j in range(g)]
    return mesh(V, F, m, par, None, True)
def dk(c, k=.72): return '#' + ''.join('%02x' % int(clamp(int(c[i:i + 2], 16) * k, 0, 255)) for i in (1, 3, 5))
def bits(L, m, par):
    """many tiny straight boxes in one mesh.  L = (centre, size, matrix or None)"""
    V, F = [], []
    for c, z, M in L:
        k = len(V); V += [tuple(Vector(c) + (M or Matrix()) @ Vector((a * z[0] / 2, b * z[1] / 2, e * z[2] / 2))) for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]; F += [tuple(k + i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return mesh(V, F, m, par)
def ring(w, d, z, n=7, e=.005, h=.007):
    """dashed seam around a box w x d at height z"""
    return [((w * ((i + .5) / n - .5), sd * (d / 2 + .001), z), (w / n * .58, e, h), None) for i in range(n) for sd in (-1, 1)] + [((sd * (w / 2 + .001), d * ((i + .5) / n - .5), z), (e, d / n * .58, h), None) for i in range(n) for sd in (-1, 1)]
def sq(x, y, z, w, n=4, e=.005, h=.007):
    """dashed square seam on a front face"""
    o = [(i + .5) / n - .5 for i in range(n)]; return [((x + w * a, y, z + sd * w / 2), (w / n * .6, e, h), None) for a in o for sd in (-1, 1)] + [((x + sd * w / 2, y, z + w * a), (h, e, w / n * .6), None) for a in o for sd in (-1, 1)]
def curls(L, m, par, g=14):
    """thick round-ended locks along given paths.  L = (points, width)"""
    V, F = [], []
    for P, w in L:
        P = [Vector(q) for q in P]; n = len(P); k0 = len(V)
        for i, p in enumerate(P):
            ax = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); q = ax.to_track_quat('Z', 'Y'); t = i / (n - 1); rr = w * (.55 + .45 * min(1, t * 3)) * math.sqrt(max(0, 1 - max(0, (t - .72) / .28) ** 2.2)) + .001; V += [tuple(p + q @ Vector((rr * math.cos(a), rr * .8 * math.sin(a), 0))) for a in np.arange(g) * 2 * pi / g]
        F += [(k0 + i * g + j, k0 + i * g + (j + 1) % g, k0 + (i + 1) * g + (j + 1) % g, k0 + (i + 1) * g + j) for i in range(n - 1) for j in range(g)]
    return mesh(V, F, m, par, None, True)
class DotFace(Face):
    iris = None
    """simple, very readable cartoon face: oval eyes with a lid line and glint, thin arched brows that tilt a lot,
    shock = big white eyes with pin pupils, arc = happy closed eyes, sqz = > <, grit = clenched teeth, sweat, blush"""
    def keep(s, o):
        """the mouth never leaves the flat front of the face: shrink it sideways and upwards until it fits"""
        n = len(o.data.vertices); v = np.empty(n * 3, 'f'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3).astype(float); x0, x1, z0, z1 = v[:, 0].min(), v[:, 0].max(), v[:, 2].min(), v[:, 2].max(); c = (x0 + x1) / 2; k = min(1., s.fx / max(1e-6, (x1 - x0) / 2)); h = k * (x1 - x0) / 2; c2 = clamp(c, h - s.fx, s.fx - h); v[:, 0] = c2 + (v[:, 0] - c) * k
        if z0 < s.fz: top = max(z1, s.fz + .012); v[:, 2] = top - (z1 - v[:, 2]) * min(1., (top - s.fz) / max(1e-6, z1 - z0))
        setv(o, v)
    def extras(s, ink):
        n = s.N; fan = [(i, (i + 1) % n, n) for i in range(n)]; z = [(0, 0, 0)] * (n + 1); D = mat('#1c1220', .6); s.par_ = s.eyes[0][1].parent; P = s.par_; W = mat('#ffffff', .45); E = s.eh
        s.out = [mesh(z, fan, D, P) for _ in (0, 1)]; s.low = [mesh(z, fan, W, P) for _ in (0, 1)]; s.iri = [mesh(z, fan, mat(s.iris, .35), P) for _ in (0, 1)] if s.iris else []; s.chk = [mesh([(math.cos(a) * E * .34, 0, math.sin(a) * E * .17) for a in np.arange(n) * 2 * pi / n] + [(0, 0, 0)], fan, mat('#f58a86', .95, name='blush'), P) for _ in (0, 1)]
        t = np.linspace(-1, 1, 12); z0 = E * .11 * (1 - t * t); th = E * .078 * (1 - .70 * t ** 2); q = mesh([(x * E * .46, 0, a + b) for x, a, b in zip(t, z0, th)] + [(x * E * .46, 0, a - b) for x, a, b in zip(t, z0, th)], [(k, k + 1, k + 13, k + 12) for k in range(11)], mat(ink, .7), P).data
        for e in s.eyes: e[5].data = q
        w, h = s.mw * .80, E * .44; s.gr = [box(w + .016, .006, h + .016, D, P, None, .010), box(w, .010, h, W, P, None, .008)] + [bits([((w * (k / 5 - .5), 0, 0), (.0035, .012, h), None) for k in range(1, 5)] + [((0, 0, 0), (w, .012, .0035), None)], D, P)]
        s.puf = [ball(1, mat(s.skin), P, None, 24) for _ in (0, 1)]
        K = 1.55; drop = [(a * K, b, c * K) for a, b, c in [(0, 0, .034), (.008, 0, .012), (.013, 0, -.006), (.009, 0, -.020), (0, 0, -.025), (-.009, 0, -.020), (-.013, 0, -.006), (-.008, 0, .012)]]; s.sw = [mesh(drop, [tuple(range(8))], mat('#6cc8ff', .15, .15, name='sweat'), P) for _ in range(3)]
    def draw(s, lid=1., tilt=0., look=(0, 0), brow=0., bang=0., mw=1., mo=0., sm=.4, mx=0., pup=1., wob=0., arc=0., sqz=0., grit=0., sweat=0., blush=0., t=0., puff=0.):
        for sd, o in zip((-1, 1), s.puf): o.matrix_basis = T(sd * s.fx * .99, s.y + s.eh * .11, s.mz + s.eh * .05) @ Sc(s.eh * .42, s.eh * .20 * puff, s.eh * .33) if puff > .05 else Sc(.0001, .0001, .0001)
        if s.iris: return s.big(lid, tilt, look, brow, bang, mw, mo, sm, mx, pup, wob, arc, sqz, grit, sweat, blush, t)
        n = s.N; a = np.arange(n) * 2 * pi / n; cx, cz = np.cos(a), np.sin(a); wide = clamp((lid - 1.04) / .09, 0, 1) if not (arc or sqz) else 0.; L = clamp(lid, .06, 1.); E = s.eh; off = Sc(.0001, .0001, .0001); arc = float(arc > .5 and not sqz); shut = arc or sqz
        for k, (sd, w, p, h, l, b) in enumerate(s.eyes):
            x0 = sd * s.gap / 2; o = lambda X, Z, d: np.c_[np.r_[X, X.mean()] + x0, np.full(n + 1, s.y - d), np.r_[Z, Z.mean()] + s.zc]; rw = E * .50 * wide; rh = E * .60 * wide
            setv(s.out[k], o(cx * (rw + E * .05 * wide), cz * (rh + E * .05 * wide), .0025)); setv(w, o(cx * rw, cz * rh, .0045)); px, pz = look[0] * E * (.13 + .12 * wide), look[1] * E * (.12 + .12 * wide)
            q = 0. if shut else 1. - .50 * wide; top = E * (L - .5) * 1.04; cut = lambda X, Z: np.minimum(Z, np.maximum(top + tilt * X * sd * 1.0, -E * .42)) if L < .99 or tilt else Z; ew, eh = E * .25 * q, E * .47 * q * (1. - .18 * wide); X = cx * ew + px; Z = cut(X, cz * eh + pz); setv(p, o(X, Z, .007)); X = cx * E * .085 * q + px - E * .075 * q; Z = cut(X, cz * E * .12 * q + pz + E * .20 * q); setv(h, o(X, Z, .010)); X = cx * E * .05 * q + px + E * .08 * q; setv(s.low[k], o(X, cut(X, cz * E * .06 * q + pz - E * .22 * q), .010))
            u = np.linspace(-1, 1, 12)
            if sqz: x = x0 + sd * (np.abs(u) * .64 - .36) * E; z = u * E * .34; th = np.full(12, E * .085)
            elif arc: x = x0 + u * E * .44; z = E * .34 * (1 - u * u) - E * .14; th = E * .085 * (1 - .55 * u * u)
            else: x = x0 + px + u * E * (.30 * (1 - wide)) + sd * E * .035; z = np.minimum(E * .47 * np.sqrt(np.maximum(0, 1 - (u * .92) ** 2)) + pz, top + tilt * u * sd * E * .3); th = E * .045 * (1 - wide) * (1 + .5 * u * sd)
            setv(l, np.r_[np.c_[x, np.full(12, s.y - .012), s.zc + z + th], np.c_[x, np.full(12, s.y - .012), s.zc + z - th]])
            b.matrix_basis = T(x0 + sd * E * .06, s.y - .013, s.zc + E * (.80 + .20 * wide + .20 * brow - .14 * abs(bang) - .10 * sqz)) @ R('Y', -sd * (bang * 1.15 + .04))
            s.chk[k].matrix_basis = T(sd * (s.gap / 2 + E * .48), s.y - .0022, s.zc - E * .92) if blush > .3 else off
        for k, d in enumerate(s.sw):
            g = (t * .9 + k * .37) % 1.; d.matrix_basis = T((1, -1, 1)[k] * (s.gap / 2 + E * (.88 + .20 * (k == 2))), s.y - .004, s.zc + E * (1.0 - .9 * g - .35 * (k == 2))) @ Sc(*[min(1, 5 * g, 5 * (1 - g)) * sweat + .0001] * 3) if sweat > .2 else off
        e = s.eyes; s.eyes = []; top = s.mz * .72 / (s.mw * .95); m = clamp(mo * 1.25, 0, top - .25 * abs(sm)); G = grit > .5; super().draw(mw=mw * (1 + .5 * max(0, m - .5)) * (.02 if G else 1), mo=0 if G else m, sm=0 if G else sm, mx=mx, wob=wob); s.eyes = e; s.keep(s.m)
        for k, q in enumerate(s.gr): q.matrix_basis = T(mx, s.y - (.002, .004, .006)[k], s.mz - .004) @ R('Y', -.07) if G else off
    def big(s, lid, tilt, look, brow, bang, mw, mo, sm, mx, pup, wob, arc, sqz, grit, sweat, blush, t):
        """large white eyes with a coloured iris; lids close from above and squeeze up from below when smiling"""
        n = s.N; a = np.arange(n) * 2 * pi / n; cx, cz = np.cos(a), np.sin(a); E = s.eh; off = Sc(.0001, .0001, .0001); wide = clamp((lid - 1.04) / .09, 0, 1); arc = float(arc > .5 and not sqz); shut = bool(arc or sqz); L = clamp(lid, .03, 1.); on = 0. if shut else 1.; se = np.sign(cz) * np.abs(cz) ** .9
        for k, (sd, w, p, h, l, b) in enumerate(s.eyes):
            x0 = sd * s.gap / 2; o = lambda X, Z, d: np.c_[np.r_[X, X.mean()] + x0, np.full(n + 1, s.y - d), np.r_[Z, Z.mean()] + s.zc]; W = E * .47 * (1 + .10 * wide) * on; H = E * .60 * (1 + .12 * wide) * on
            up = lambda X: H * (2 * L - 1) * (1 - .10 * (X / (W + 1e-6)) ** 2) + tilt * X * sd * 1.1 if L < .99 or tilt else 9.; lo = -H * (.98 - .34 * clamp(sm, 0, 1) * (1 - wide)); cut = lambda X, Z: np.clip(Z, np.minimum(lo, up(X)), up(X)) if on else Z * 0
            X = cx * W; setv(w, o(X, cut(X, se * H), .0045)); setv(s.out[k], o(cx * (W + E * .035 * on), np.clip(se * (H + E * .035 * on), lo - E * .035 * on, np.maximum(up(cx * W) + E * .05, lo) if on else 9), .0025))
            px, pz = look[0] * W * .38 - sd * E * .035, look[1] * H * .32; R0 = E * .345 * (1 - .22 * wide) * on
            def disc(r, dx, dz, d, ob, e=1.): X = np.clip(cx * r + px + dx, -W * .97, W * .97); setv(ob, o(X, cut(X, cz * r * e + pz + dz), d))
            disc(R0, 0, 0, .0065, s.iri[k], 1.08); disc(R0 * .60 * pup * (1 - .15 * wide), 0, 0, .0085, p, 1.1); disc(R0 * .27, -R0 * .30, R0 * .42, .0115, h); disc(R0 * .13, R0 * .34, -R0 * .36, .0115, s.low[k])
            u = np.linspace(-1, 1, 12)
            if sqz: x = x0 + sd * (np.abs(u) * .84 - .44) * E; z = u * E * .40; th = np.full(12, E * .085)
            elif arc: x = x0 + u * E * .52; z = E * .42 * (1 - u * u) - E * .18; th = E * .085 * (1 - .5 * u * u)
            else: x = x0 + u * W * 1.04; z = np.minimum(H * np.sqrt(np.maximum(0, 1 - (u * .985) ** 2)) ** .95, up(u * W) * np.ones(12)) + E * .012; th = E * .050 * (1 + .6 * u * sd)
            setv(l, np.r_[np.c_[x, np.full(12, s.y - .013), s.zc + z + th], np.c_[x, np.full(12, s.y - .013), s.zc + z - th]])
            b.matrix_basis = T(x0 + sd * E * .05, s.y - .014, s.zc + E * (.90 + .16 * wide + .20 * brow - .12 * abs(bang) - .16 * sqz)) @ R('Y', -sd * (bang * 1.15 + .04)) @ Sc(1.25, 1, 1.35)
            s.chk[k].matrix_basis = T(sd * (s.gap / 2 + E * .48), s.y - .0022, s.zc - E * .92) if blush > .3 else off
        for k, d in enumerate(s.sw):
            g = (t * .9 + k * .37) % 1.; d.matrix_basis = T((1, -1, 1)[k] * (s.gap / 2 + E * (.88 + .20 * (k == 2))), s.y - .004, s.zc + E * (1.0 - .9 * g - .35 * (k == 2))) @ Sc(*[min(1, 5 * g, 5 * (1 - g)) * sweat + .0001] * 3) if sweat > .2 else off
        e = s.eyes; s.eyes = []; top = s.mz * .72 / (s.mw * .95); m = clamp(mo * 1.25, 0, top - .25 * abs(sm)); G = grit > .5; super().draw(mw=mw * (1 + .5 * max(0, m - .5)) * (.02 if G else 1), mo=0 if G else m, sm=0 if G else sm, mx=mx, wob=wob); s.eyes = e; s.keep(s.m)
        for k, q in enumerate(s.gr): q.matrix_basis = T(mx, s.y - (.002, .004, .006)[k], s.mz - .004) @ R('Y', -.07) if G else off
class Bloc(Human):
    def __init__(s, n, kid=False, kind='', skin='#f3bf98', top='#ffc21f', pants='#39407a', shoe='#7a4a2e', hair='#2a1a1c', sleeve=None, fix=None, **_):
        D = dict(leg=.48, torso=.50, tw=.50, td=.27, head=(.40, .37, .37), arm=.24) if kid else dict(leg=.66, torso=.68, tw=.68, td=.36, head=(.48, .44, .44), arm=.32)
        D.update(fix or {}); s.__dict__.update(D); s.n = n; leg, torso, tw, td, arm = (D[k] for k in ('leg', 'torso', 'tw', 'td', 'arm')); hw, hd, hh = D['head']; s.armw = arm; s.L = s.AL = D.get('al', torso) * 1.02; s.H = leg + torso + hh; s.col = group(n); s.root = empty(); s.body = empty(s.root); s.hd = empty(s.body); sk, tp, pt, sh, hr = mat(skin), mat(top, .8), mat(pants, .8), mat(shoe, .45), mat(hair, .75); s.sk = sk; r = .032 * tw / .6
        box(tw, td, torso + .01, tp, s.body, T(0, 0, 0), r, .985, 1., 'b'); s.lw = tw * .492; s.lg = []; s.ar = []
        for sd in (-1, 1): l = box(s.lw, td * .97, leg + .01, pt, s.root, r=r, org='t'); box(s.lw * 1.03, td * 1.03, leg * .20, sh, l, T(0, -.004, -leg), r, org='b'); s.lg.append((sd, l))
        for sd in (-1, 1): s.ar.append((sd, box(arm, arm * 1.02, s.AL * .72, mat(sleeve, .8) if sleeve else tp, s.body, r=r, org='t'), box(arm * 1.05, arm * 1.07, s.AL * .075, tp, s.body, r=.014), box(arm * .95, arm * .97, s.AL * .31, sk, s.body, r=r * 1.2, org='t'), None))
        box(hw, hd, hh, sk, s.hd, T(0, 0, .004), .075 * hw / .45, .985, org='b', seg=5); s.y = y = -hd / 2; E = hh * .215; IR = dict(milo='#3f8f4a', boy='#4a86c8', otto='#4a86c8', baby='#4a86c8', mom='#3f8f8a', mayor='#6a4a2a', beard='#7a4e26', mail='#7a4e26', bob='#4a3a8a', pony='#7a4e26').get(kind, getattr(s, 'D_', {}).get('iris', '#5f4a30')); DotFace.iris = IR; s.face = DotFace(s.hd, y, hh * (.50 if not IR else .49), hw * (.42 if not IR else .46), E * .8, E * (1 if not IR else 1.22), hh * (.215 if not IR else .215), hw * .255, skin, '#2a1712', hh * .034); s.face.iris = IR; s.face.skin = skin; DotFace.iris = None; rb = .075 * hw / .45; s.face.fx = hw / 2 - rb - .008; s.face.fz = rb + .004
        s.face.extras({'#fbfaf5': '#e9e2d2'}.get(hair, dk(hair, .62)) if kind not in ('otto', 'baby') else '#8d8272')
        for o in list(s.hd.children):
            if o.data and o.matrix_basis == Matrix() and o.data.name.startswith('box') and all(o is not e[5] for e in s.face.eyes) and o not in s.face.gr: bpy.data.objects.remove(o)
        s.dress(kind, hr, hw, hd, hh, torso, tw, td, top, skin); s.detail(kind, torso, tw, td, top, pants, shoe, sleeve, hw, hd, hh, hair); CUR['col'] = None; s.p = dict(cast.REST); s.seed = sum(map(ord, n)); s.hands = {}; s.extras_(sk, tw, td)
    def extras_(s, sk, tw, td):
        """striped socks pulled over the shoes (the town's rule) and little fingers for wiggling; both hidden until asked for"""
        i = s.seed % 5; c = (('#ff5f8f', '#fff6e0'), ('#3fb0e8', '#ffe27a'), ('#8ccb45', '#fff6e0'), ('#ff9a3c', '#8fdcff'), ('#a66bf0', '#ffd6e8'))[i]; CUR['col'] = s.col; s.sok = []; s.fin = []; lg = s.leg; w = s.lw
        for sd, l in s.lg:
            s.sok += [box(w * 1.20, td * 1.42, lg * .235, mat(c[0], .95), l, T(0, -td * .07, -lg - .006), .045, org='b')] + [box(w * (1.17 if q % 2 else 1.20), td * 1.24, lg * .085, mat(c[(q + 1) % 2], .95), l, T(0, 0, -lg * (.775 - .082 * q)), .016, org='b') for q in range(3)] + [box(w * 1.21, td * .36, lg * .15, mat(c[1], .95), l, T(0, -td * .62, -lg + .012), .035, org='b')]
        for sd, u, cu, ha, _ in s.ar: s.fin.append([box(s.armw * .215, s.armw * .26, s.AL * .20, s.sk, ha, T(s.armw * .25 * (q - 1.5), 0, -s.AL * .30), .018, org='t') for q in range(4)])
        s.idx = [box(s.armw * .34, s.armw * .38, s.armw * .74, s.sk, s.body, r=.035, org='b') for _ in s.ar]; [setattr(o, 'hide_render', True) for o in s.idx]      # one raised finger: shhh
        CUR['col'] = None; s.socks(False); [setattr(o, 'hide_render', True) for L in s.fin for o in L]
    def socks(s, v): [setattr(o, 'hide_render', not v) for o in s.sok]
    def detail(s, k, to, tw, td, top, pants, shoe, sleeve, hw, hd, hh, hair):
        """tailoring that makes a plain block look made: belt, pockets, collar, seams, patches, laced boots"""
        if s.n in ('baby', 'bmilo'): return
        g = tw / .6; fr = k in ('milo', 'otto', 'boy', 'mom', 'mayor', 'baker'); b = s.body; F = -td * .5; th = mat('#f6e3bd', .95); th2 = mat('#e9cf9a', .95); le = mat('#5c3a24', .7); sl = sleeve or top; ld = s.leg
        if k != 'boy':
            box(tw * 1.035, td * 1.05, .062 * g, le, b, T(0, 0, .012), .012, org='b'); box(.10 * g, .03, .078 * g, mat('#e0a92e', .3, metal=.5), b, T(0, F - .020, .043 * g), .008); box(.055 * g, .034, .038 * g, le, b, T(0, F - .022, .043 * g), .004)
            bits([((sd * tw * .31, F - .016, .043 * g), (.030, .016, .088 * g), None) for sd in (-1, 1)], mat(dk(pants, .8), .9), b)
        if not fr:
            a, c = mat(dk(top, .80), .9), mat(dk(top, .64), .9); box(.075 * g, .016, to * .86, a, b, T(0, F - .004, to * .53), .005); bits([((sd * .030 * g, F - .0135, to * (.15 + .095 * i)), (.006, .006, .024 * g), None) for sd in (-1, 1) for i in range(9)], th, b)
            for i in range(4): lathe([(0, 0), (.015 * g, 0), (.013 * g, .010), (0, .010)], mat('#fff3df', .5), b, T(0, F - .011, to * (.24 + .19 * i)) @ R('X', pi / 2), 10, False)
            for sd in (-1, 1):
                x = sd * tw * .28; w = .15 * g; box(w, .020, w * .95, a, b, T(x, F - .005, to * .60), .010); box(w * 1.08, .030, w * .32, c, b, T(x, F - .009, to * .60 + w * .42), .008); bits(sq(x, F - .0165, to * .60 - .012, w * .80), th, b); lathe([(0, 0), (.011 * g, 0), (.009 * g, .008), (0, .008)], mat('#e0a92e', .35), b, T(x, F - .024, to * .60 + w * .36) @ R('X', pi / 2), 8, False)
                box(tw * .25, .05, .085 * g, c, b, T(sd * tw * .145, F - .010, to * .965) @ R('Y', sd * .42), .012)
        if k not in ('otto', 'boy'): bits(ring(tw * 1.005, td * 1.01, .105 * g, 9), th, b)
        for sd, u, cu, ha, *_ in s.ar: box(s.armw * .36, s.armw * .40, s.AL * .17, s.sk, ha, T(-sd * s.armw * .42, -s.armw * .34, -s.AL * .10) @ R('Y', -sd * .35), .028, org='t')
        for sd, u, *_ in s.ar:      # sleeves: folds, seams, one stitched elbow patch
            A, a2 = s.armw, mat(dk(sl, .87), .9); Lz = s.AL * .72; bits([((sd * A * .14, -A * .506, -Lz * (.45 + .07 * i)), (A * (.42 - .12 * i), .004, .006), R('Y', sd * (.16 - .18 * i))) for i in range(2)], a2, u); bits(ring(A * .86, A * 1.005, -Lz * .90, 5), th, u)
            if sd > 0 and k != 'mayor': pc = mat({'milo': '#ffc21f', 'otto': '#8a4a2e'}.get(k, '#c98a4b'), .9); w = A * .46; box(w, .012, w, pc, u, T(0, -A * .512, -Lz * .55), .008); box(.012, w, w, pc, u, T(A * .503, 0, -Lz * .55), .008); bits(sq(0, -A * .512 - .007, -Lz * .55, w * .78), th, u)
        for sd, l in s.lg:          # trousers and boots
            w = s.lw; f = -td * .97 / 2; p2 = mat(dk(pants, .84), .9); so = mat('#3a261c', .8); B = -ld; h = ld * .20
            bits([((w * sd * .22, f - .003, -ld * (.13 + .035 * i)), (w * .42, .006, .007), R('Y', -sd * .35)) for i in (0, 1)], th2, l); bits([((sd * w * .12, f - .001, -ld * (.46 + .06 * i)), (w * (.44 - .14 * i), .004, .006), R('Y', .16 - .2 * i)) for i in range(2)], p2, l); bits([((sd * w * .5, 0, -ld * (.06 + .055 * i)), (.005, .008, ld * .03), None) for i in range(13)], th2, l)
            if sd < 0 and k != 'mayor': q = w * .46; box(q, .012, q, mat({'otto': '#9a7a5a', 'milo': '#5a72b8', 'boy': '#9a7a5a'}.get(k, dk(pants, 1.35)), .9), l, T(w * .05, f - .005, -ld * .50) @ R('Y', .10), .006); bits(sq(w * .05, f - .012, -ld * .50, q * .78), th, l)
            box(w * 1.07, td * 1.08, ld * .055, so, l, T(0, -.006, B), .010, org='b'); box(w * 1.06, td * 1.07, ld * .05, mat(dk(shoe, .78), .7), l, T(0, -.004, B + h), .012, org='b'); y = -td * .515 - .008
            if k != 'milo': box(w * .42, .014, h * .80, mat(dk(shoe, .82), .8), l, T(0, y + .003, B + h * .62), .005); bits([((0, y - .006, B + h * (.38 + .17 * i)), (w * .46, .007, .010), R('Y', (-1) ** i * .32)) for i in range(4)], th, l)
    def M_root(s): p = s.p; k = p.get('k', 1.); return T(*p['pos']) @ R('Z', p['yaw']) @ Sc(k * (2 - p['sq']), k * (2 - p['sq']), k * p['sq'])
    def apply(s, t):
        keep = s.ar; s.ar = []; f0 = s.p['f']; k = math.floor(t * .9 + rnd(s.seed) * 7); q = min(1, ((t * .9 + rnd(s.seed) * 7) % 1) * 9); dart = lambda j, i: (rnd(j * 13 + s.seed + i) - .5) * (.55 if i == 0 else .22)      # living eyes: small glances, brows that follow the speech
        lk = f0.get('look', (0, 0)); s.p['f'] = dict(f0, t=t, look=tuple(lk[i] + lerp(dart(k - 1, i), dart(k, i), q) for i in (0, 1)), brow=f0.get('brow', 0) + .05 * math.sin(t * 2.3 + s.seed) + .25 * f0.get('mo', 0) * max(0, math.sin(t * 9.))); super().apply(t); s.p['f'] = f0; s.ar = keep; p = s.p; MR, MB = s.M_root(), s.M_body(); inv = (MR @ MB).inverted()
        for (sd, u, cu, ha, _), key in zip(s.ar, ('hr', 'hl')):
            q = p[key]; S = Vector((sd * (s.tw * .5 + s.armw * .48), 0, s.torso - s.armw * .35 + p.get('shr', 0.))); q = S + Vector((sd * .05, -.03, -s.AL)) if q is None else inv @ Vector(q[1]) if q[0] == 'w' else Vector(q)
            d = q - S; k = clamp(d.length / s.AL, .72, 1.25); z = d.normalized(); E = S + z * s.AL * k; top = S - z * s.armw * .38; up = Vector((-sd * .20, 0, .46)) * s.armw * max(0, z.z) * (p[key] is not None and p[key][0] != 'w'); top += up; E += up; seg(u, top, E); u.matrix_basis = u.matrix_basis @ Sc(1, 1, k); w = top + z * s.AL * .76 * k; seg(cu, w, E); seg(ha, w, E); ha.matrix_basis = ha.matrix_basis @ Sc(1, 1, k * (1 + .38 * s.armw / s.AL)); s.hands[key] = MR @ MB @ E
        for (sd, *_), key, o in zip(s.ar, ('hr', 'hl'), s.idx):
            q, r = p[key], p['hl' if key == 'hr' else 'hr']; num = lambda v: v is not None and v[0] != 'w'; on = num(q) and abs(q[0]) < .125 and q[1] < -s.td * .5 and -.30 < q[2] - s.torso < 0 and not (num(r) and abs(r[0]) < .2); o.hide_render = not on
            if on: o.matrix_basis = T(q[0] + sd * .02, q[1] - .01, q[2] + s.armw * .06) @ R('Y', -sd * .10) @ Sc(.92, .92, .78)
        v = p.get('fin', 0.)
        for j, L in enumerate(s.fin):
            for q, o in enumerate(L):
                o.hide_render = v < .05
                if v > .05: o.matrix_basis = T(s.armw * .25 * (q - 1.5), 0, -s.AL * .28) @ R('Y', -.13 * (q - 1.5)) @ R('X', .30 + .55 * math.sin(t * 15 + q * 1.3 + j * 2 + s.seed))
    def dress(s, k, hr, hw, hd, hh, to, tw, td, top, skin):
        h, b = s.hd, s.body; B = lambda x, y, z, sx, sy, sz, m, r=.03, M=None, p=h, **q: box(sx, sy, sz, m, p, T(x, y, z) @ (M or Matrix()), r, **q); W = mat('#fbfaf5', .8); rn = lambda i: rnd(i * 7 + 3) - .5
        def glasses(k=1., y=0., z=.50):
            g = mat('#3a2a2a', .3); z -= .03
            for sd in (-1, 1): tube([(math.cos(x) * hw * .195 * k + sd * hw * .23 * k, s.y - .024 - y, math.sin(x) * hw * .195 * k + hh * z) for x in np.arange(25) * 2 * pi / 24], .011 * k, g, h)
            B(0, s.y - .024 - y, hh * (z + .01), .03, .014, .014, g, .004)
        def stache(k=1.): locks([((sd * .012, s.y - .026, hh * .335), (sd, -.10, .04 - .1 * i), (.125 - .03 * i) * k, .046 * k, .008 + .018 * i) for sd in (-1, 1) for i in range(2)], W, h)
        def flat(k=1., z=.99, t=0.): c = mat('#7c5b45', .95, vary=.22, scale=34.); M = T(0, 0, hh * z) @ R('Y', t); B(0, .02, 0, hw * 1.16 * k, hd * 1.2 * k, .13 * k, c, .05, M); box(hw * .9 * k, .2 * k, .035, c, h, M @ T(0, -hd * .60 * k, -.045 * k) @ R('X', .16), .016); box(.05, .05, .03, c, h, M @ T(0, 0, .07 * k), .01)
        def mop(m, seed, up=.9, n=54, ln=.17, w=.062):
            B(0, .015, hh * .90, hw * 1.05, hd * 1.04, hh * .24, m, .07); B(0, hd * .28, hh * .62, hw * 1.05, hd * .52, hh * .62, m, .06); Q = []
            for i in range(n): a = i * 2.39996; e = .15 + .85 * ((i + .5) / n); x, y = math.cos(a) * math.sqrt(1 - (1 - e) ** 2 * .9), math.sin(a) * math.sqrt(1 - (1 - e) ** 2 * .9); z = hh * (1.02 - .34 * (e > .72) * (1 if y > -.25 else .30)); d = (x * 1. + rn(i + seed) * .7 + .25, y + rn(i + 90 + seed) * .6 - .15 * (y < 0), up * (1.25 - e) + rn(i + 50) * .5); Q.append(((x * hw * .47, y * hd * .47, z), d, ln * (.8 + .7 * rnd(i + seed)), w, .05))
            Q += [((hw * (i - 2.5) * .17, -hd * .47, hh * 1.0), (.35 + rn(i) * .6, -.60, -.12), .115 + .03 * rnd(i), .050, .018) for i in range(6)]; locks(Q, m, h)
        def patch(x, z, c, r=0., sz=.07, p=None, y=None): B(x, (-td * .5 - .012) if y is None else y, z, sz, .012, sz, mat(c, .9), .008, R('Y', r), p or b)
        if k == 'milo':
            m = mat('#a8481a', .62, vary=.10, scale=9.); B(0, .02, hh * .80, hw * 1.04, hd * .98, hh * .36, m, .10); B(0, hd * .26, hh * .56, hw * 1.06, hd * .56, hh * .70, m, .08); Q = []
            for ly, (N, ln, w0, z0) in enumerate(((15, 1., .066, .0), (15, .80, .064, .035), (11, .56, .062, .070), (6, .32, .058, .095))):      # layered mop: separate fat curls, tips flick outwards
                for i in range(N):
                    u = i + 40 * ly; a = (i + .5 * (ly % 2)) * 2 * pi / N + rn(u) * .22; fr = max(0, -math.sin(a)) ** .7; e = ln * (1.95 - .78 * fr) * (1 + .22 * rn(u + 9)); sw = (.34 + .3 * rnd(u + 5)) * (1 if rnd(u + 3) > .42 else -1); of = 1 + .07 * (i % 2) + .05 * rn(u + 2); P = []
                    for k in range(19):
                        t = k / 18; f_ = .12 + t * e; q = min(f_, 1.45); rr = math.sin(q); dr = max(0, f_ - 1.45); fl = max(0, t - .74) / .26; a2 = a + sw * math.sin(t * 2.6) * .55
                        P.append((math.cos(a2) * hw * .585 * of * (rr + .10 * fl * fl), .012 + math.sin(a2) * hd * .62 * of * (rr + .12 * fl * fl), hh * .86 + z0 + math.cos(q) * hh * .30 - dr * hh * .58 + .022 * fl * fl))
                    Q.append((P, w0 * (.86 + .34 * rnd(u + 7)) * (.92 if fr > .5 else 1)))
            curls(Q[::2], m, h); curls(Q[1::2], mat('#b85420', .62, vary=.10, scale=9.), h); f = mat('#b9683c', .9); [B(sd * hw * (.27 + .07 * i), s.y + .003, hh * (.36 - .035 * (i % 2)), .011, .008, .011, f, .004) for sd in (-1, 1) for i in range(3)]
            j = mat(top, .95, vary=.10, scale=40.); d = mat('#5524b8', .95); w = mat('#fff6e6', .95); z = mat('#ffd15a', .3, metal=.6); B(0, -td * .5, to * .47, tw * .30, .022, to * .92, w, .008, p=b)
            for sd in (-1, 1): B(sd * tw * .33, -td * .52, to * .42, tw * .34, .045, to * .98, j, .018, p=b); B(sd * tw * .165, -td * .56, to * .42, .018, .02, to * .94, z, .004, p=b); B(sd * tw * .24, -td * .50, to * .975, tw * .24, .05, tw * .11, d, .014, R('Y', sd * .32), b); B(sd * tw * .33, -td * .575, to * .20, .13, .02, .10, d, .012, p=b)
            B(0, td * .30, to * .97, tw * .62, td * .6, .11, d, .04, p=b); B(0, 0, -.03, tw * 1.07, td * 1.16, .075, d, .025, p=b); 0 and patch(-tw * .33, to * .66, '#ffd93b', .2); None; t = mat('#ffc21f'); B(0, -td * .515, to * .45, tw * .28, .016, .10, t, .004, p=b); text('M', .19, t, b, T(tw * .335, -td * .60, to * .70) @ R('X', pi / 2), .006)
            la = mat('#ffffff', .8)
            for sd, l in s.lg: B(0, 0, -s.leg + .125, s.lw * 1.05, td * 1.02, .05, mat('#4a5c96', .95), .015, p=l); [B(0, -td * .515, -s.leg + .075 - .03 * i, s.lw * .6, .014, .014, la, .004, None, l) for i in range(2)]
            l = s.lg[1][1]; tube([(.05, -td * .53, -s.leg + .07), (.12, -td * .7, -s.leg + .04), (.18, -td * .65, -s.leg + .012), (.24, -td * .85, -s.leg + .012)], .008, la, l)
        elif k in ('otto', 'baby', 'boy'):
            g = mat(top, .95, vary=.10, scale=46.); cr = mat('#fff3df', .9)
            if k == 'otto':
                flat(); glasses(); stache(1.15); locks([((sd * hw * .5, .02 + .05 * i, hh * (.72 - .09 * (i % 3))), (sd * .6, .5, -.5), .11, .045, .02) for sd in (-1, 1) for i in range(5)], W, h); locks([((sd * hw * .22, s.y - .01, hh * .80), (sd, -.2, .15), .09, .024, .015) for sd in (-1, 1)], W, h); sp = mat('#8a4a2e', .7); [B(sd * tw * .30, -td * .52, to * .5, .055, .02, to * 1.0, sp, .006, p=b) for sd in (-1, 1)]; B(0, -td * .56, to * .90, .20, .06, .09, mat('#d8394a'), .02, p=b); B(0, -td * .58, to * .90, .05, .07, .06, mat('#a82436'), .012, p=b)
            if k == 'baby':
                flat(1.16, 1.0, .16); glasses(1.18, 0., .50); stache(1.25); ck = mat('#ff9a8a', .9); [B(sd * hw * .36, s.y + .002, hh * .33, .055, .008, .028, ck, .004) for sd in (-1, 1)]; B(0, 0, -.11, tw * 1.16, td * 1.2, to * .80, g, .04, None, b, org='b', top=.9); B(0, -td * .52, to * .78, .16, .05, .075, mat('#d8394a'), .018, p=b); B(0, -td * .55, to * .78, .04, .055, .05, mat('#a82436'), .01, p=b)
            if k == 'boy':
                mop(mat('#6b4226', .7, vary=.1, scale=9.), 31, .5, 36, .10, .05); flat(1.0, 1.07, -.10); glasses(1.02); ck = mat('#ff9a8a', .9); [B(sd * hw * .36, s.y + .002, hh * .32, .05, .008, .026, ck, .004) for sd in (-1, 1)]; pt = mat('#6b6470', .95, vary=.1, scale=30.); B(0, 0, -s.leg + .06, tw * 1.22, td * 1.5, s.leg + .08, pt, .05, None, b, org='b', top=.94); [B(sd * tw * .28, -td * .52, to * .52, .055, .02, to, mat('#8a4a2e'), .006, p=b) for sd in (-1, 1)]; B(0, 0, -.0, tw * 1.06, td * 1.1, .10, g, .03, p=b)
            [B(0, -td * .5 - .004, to * (.2 + .2 * i), tw * .9, .012, .03, cr, .004, p=b) for i in range(3)] if k != 'baby' else None
        elif k == 'mayor':
            m = mat('#2a1d1d', .8); [B(sd * hw * .49, .05, hh * .55, .06, hd * .7, hh * .36, m, .025) for sd in (-1, 1)]; B(0, hd * .46, hh * .5, hw * .9, .07, hh * .3, m, .03); locks([((sd * .01, s.y - .016, hh * .35), (sd, -.1, .25 - .4 * i), .125, .028, .0) for sd in (-1, 1) for i in range(2)], m, h); sa = mat('#e8333f', .9); box(.13, .02, to * 1.15, sa, b, T(0, -td * .53, to * .47) @ R('Y', .62), .006); [B(0, -td * .52, to * z, .035, .02, .035, mat('#ffd15a', .3), .008, p=b) for z in (.2, .5)]; lathe([(0, -.012), (.055, -.012), (.055, .012), (0, .012)], mat('#ffd15a', .3), b, T(.17, -td * .56, to * .22) @ R('X', pi / 2), 12, False)
        elif k == 'mom':
            m = mat('#e0661c', .7, vary=.1, scale=9.); B(0, .015, hh * .92, hw * 1.06, hd * 1.05, hh * .22, m, .07); B(0, hd * .30, hh * .50, hw * 1.08, hd * .5, hh * .98, m, .08); locks([((sd * hw * .5, -.10 + .07 * i, hh * .85), (sd * .25, -.05, -1), .36, .06, -.02) for sd in (-1, 1) for i in range(4)] + [((-hw * .1 + hw * .13 * i, -hd * .47, hh * .98), (-.9 + .45 * i, -.5, -.35), .17, .05, .03) for i in range(4)], m, h); ap = mat('#fff3df', .95); B(0, -td * .53, to * .42, tw * .70, .03, to * .95, ap, .015, p=b); [B(-.12 + .12 * i, -td * .56, to * .3, .05, .012, .05, mat(c, .9), .01, p=b) for i, c in enumerate(('#ff5d5d', '#ffd93b', '#5fd068'))]; lathe([(.055, -.01), (.06, 0), (.055, .01)], mat('#ffd15a', .3), h, T(hw * .52, -.02, hh * .28) @ R('Y', pi / 2), 12)
        elif k == 'beard':
            m = mat('#33221c', .75, vary=.15, scale=12.); B(0, .012, hh * .95, hw * 1.05, hd * 1.05, hh * .15, m, .05); B(0, hd * .30, hh * .62, hw * 1.05, hd * .48, hh * .62, m, .05); locks([((hw * (-.42 + .105 * i), -hd * .30 + hd * .30 * j, hh * 1.0), (rn(i * 3 + j) * .9, -.30 + .25 * j, .55), .085 + .03 * rnd(i + j), .045, .01) for i in range(9) for j in range(3)], m, h)
            for sd in (-1, 1): B(sd * hw * .49, -hd * .20, hh * .36, .035, hd * .50, hh * .62, m, .014)
            B(0, s.y - .002, hh * .055, hw * 1.02, .05, hh * .15, m, .018); locks([((hw * (-.45 + .1 * i), s.y - .012, hh * .10), (rn(i) * .4, -.25, -1), .065 + .035 * math.sin(pi * i / 9) + .015 * rnd(i), .036, .0) for i in range(10)], m, h); locks([((sd * .008, s.y - .012, hh * .385), (sd, -.05, -.20), .095, .020, .012) for sd in (-1, 1)], m, h)
        else: super().dress(k, hr, hw, hd, hh, to, tw, td, top, skin); s.n == 'kbaker' and B(0, -.01, hh * .46, hw * 1.16, hd * 1.18, hh * .62, mat('#ffffff', .85), .04, org='b'); k == 'pony' and s.n == 'teach' and glasses(1.05)
cast.Human = Bloc
OT = dict(skin='#f3bf98', top='#3fa35a', pants='#6b6470', shoe='#7a4a2e', hair='#fbfaf5', browh=.04, sole='#5f3820')
NEW = dict(kbaker=dict(kind='baker', kid=True, skin='#e9a67c', top='#ff8fae', pants='#8a5570', shoe='#ffffff', hair='#b5482a'), mayor=dict(kind='mayor', kid=False, skin='#c98a5c', top='#3a3f6b', pants='#2c2f52', shoe='#1d1a26', hair='#2a1d1d'), bmilo=dict(kind='milo', fix=dict(leg=.14, torso=.25, tw=.31, td=.20, head=(.36, .34, .33), arm=.145), skin='#f7cba6', top='#7a3ff0', sleeve='#fff3df', pants='#33406e', shoe='#ffc21f', hair='#c9541a'), milo=dict(kind='milo', kid=True, fix=dict(head=(.50, .45, .44), arm=.19, tw=.48), skin='#f6bf98', top='#7a3ff0', sleeve='#fff3df', pants='#33406e', shoe='#ffc21f', hair='#c9541a'), otto=dict(kind='otto', kid=False, eye=.84, **OT), baby=dict(kind='baby', eye=.92, fix=dict(leg=.12, torso=.25, tw=.30, td=.21, head=(.37, .35, .34), arm=.135), **OT), boy=dict(kind='boy', kid=True, **OT | dict(hair='#6b4226')),
 mom=dict(kind='mom', kid=False, skin='#f7cba6', top='#ff7fa8', pants='#4b5fa8', shoe='#ffffff', hair='#c9541a'), teach=dict(kind='pony', kid=True, skin='#7a4a30', top='#b06cf0', pants='#f2e3c8', shoe='#b06cf0', hair='#1d1620'), kbeard=dict(kind='beard', kid=True, skin='#9a6240', top='#ff9a3c', pants='#3f5560', shoe='#5a3b2a', hair='#241a1a'))
_mk = cast.make
def make(n): return Bloc(n, **{k: v for k, v in NEW[n].items()}) if n in NEW else _mk(n)
cast.make = make
cast.CAST[:] = [x for x in cast.CAST if x != 'otto' and x != 'nia']
