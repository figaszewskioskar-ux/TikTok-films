"""Bohater w zielonej kurtce z czerwonym szalikiem (wzór: PODGLAD_poczatek.mp4 użytkownika). Przód = -Y, wysokość ok. 3,5."""
import lud, ludek; from ludek import *
lud.N_ = ludek.N_ = 6.; ludek.GL = .66
pl = lambda k, r=.42, **q: mat(k, r, lak=.25, **q)
TE, ZO, BR, BD, CR, CZ, SK = '#06907a', '#ffc21a', '#754a26', '#40261a', '#f8ecd2', '#e0221c', '#f4b87c'
class Odkrywca:
    def __init__(s, loc=(0, 0, 0), rot=0.):
        s.g = g = pusty('od', None, loc); g.rotation_euler = (0, 0, rot); G = ludek.GL; s.sk = mat(SK, .5, sss=.12); s.gl = pusty('gl', g, (0, 0, 2.53 + C_ * G)); s.gl.scale = (G,) * 3; P, F = kostka(A_, B_, C_, 6., 34); spoj(siatka('glowa', P, F, s.sk, rodzic=s.gl)); te, zo, br, bd, cr, cz = pl(TE), pl(ZO, .3), pl(BR, .6), pl(BD, .5), pl(CR, .7), pl(CZ, .55); s.ram = {}; s.nog = []
        blok('tors', 1.24, .66, 1.16, te, g, (0, 0, 1.86), f=.07); blok('kosz', .40, .04, 1.0, cr, g, (-.02, -.325, 1.94), f=.015); blok('dol', 1.27, .69, .16, te, g, (0, 0, 1.38), f=.04); blok('pas', 1.29, .71, .035, zo, g, (0, 0, 1.285), f=.012)
        for x in (-.235, .195): blok('lam', .038, .04, 1.02, zo, g, (x, -.345, 1.93), f=.014)
        for i in range(4): blok('guz', .050, .04, .055, zo, g, (-.035, -.35, 2.28 - .215 * i), f=.012)
        for q in (-1, 1):
            blok('koln', .27, .06, .25, te, g, (q * .36 - .01, -.35, 2.36), (0, q * .35, 0), f=.03); blok('szel', .115, .05, .95, bd, g, (q * .44, -.345, 2.02), f=.02); blok('szb', .15, .05, .065, zo, g, (q * .44, -.37, 1.86), f=.015); blok('szt', .115, .66, .05, bd, g, (q * .44, 0, 2.455), f=.02)
            blok('kie', .30, .06, .27, te, g, (q * .415, -.36, 1.56), f=.03); blok('kla', .33, .07, .09, te, g, (q * .415, -.37, 1.70), f=.025); blok('zat', .045, .05, .055, zo, g, (q * .415, -.41, 1.665), f=.012)
            blok('sak', .26, .12, .27, bd, g, (q * .44, -.37, 1.13), f=.03); blok('sakk', .29, .14, .10, bd, g, (q * .44, -.375, 1.23), f=.03); blok('zat', .04, .05, .06, zo, g, (q * .44, -.455, 1.17), f=.012)
        blok('kl', .19, .06, .18, zo, g, (0, -.37, 1.235), f=.035); blok('kl2', .105, .07, .095, bd, g, (0, -.375, 1.235), f=.02); blok('pasb', 1.27, .69, .13, bd, g, (0, 0, 1.215), f=.03); blok('plec', .86, .36, .98, br, g, (0, .50, 1.86), f=.08); blok('plk', .90, .40, .20, bd, g, (0, .50, 2.33), f=.06); blok('plz', .58, .14, .40, br, g, (0, .74, 1.62), f=.05); blok('plz', .60, .16, .10, bd, g, (0, .75, 1.80), f=.03); blok('pg', .09, .08, .10, zo, g, (0, .83, 1.76), f=.02)
        koc = toczone('koc', [(0, -.62), (.15, -.62), (.185, -.57), (.19, 0), (.185, .57), (.15, .62), (0, .62)], cz, 28, (0, .42, 2.58), g); koc.rotation_euler = (0, pi / 2, 0); [blok('kre', .03, .20, .20, cr, g, (q * .625, .42, 2.58), f=.01) for q in (-1, 1)]
        for q in (-1, 1): blok('pls', .09, .42, .09, pl('#c98a45'), g, (q * .28, .44, 2.77), f=.02); blok('ucho', .10, .16, .26, s.sk, s.gl, (q * .66, .08, -.06), f=.04)
        # szalik
        blok('sz1', .96, .84, .16, cz, g, (0, -.02, 2.50), f=.075); blok('sz2', .90, .80, .13, cz, g, (.02, -.03, 2.59), (0, -.03, 0), f=.06); blok('wez', .23, .16, .22, cz, g, (.21, -.43, 2.46), (0, .05, 0), f=.06); s.szal = o = pusty('ogon', g, (.22, -.43, 2.42)); blok('og', .215, .085, .50, cz, o, (0, 0, -.24), f=.035); blok('ogb', .235, .10, .055, cr, o, (0, 0, -.46), f=.02); [blok('fr', .026, .05, .10, cr, o, (-.08 + .04 * i, 0, -.53), f=.010) for i in range(5)]
        # nogi + skarpety na butach
        for q in (-1, 1):
            b = pusty('bio', g, (q * .300, 0, 1.24)); k = pusty('kol', b, (0, 0, -.6)); s.nog.append((b, k)); blok('udo', .59, .62, .80, br, b, (0, 0, -.38), f=.05); blok('lat', .37, .03, .30, pl('#97602a', .7), b, (0, -.315, -.59), f=.012)
            for i in range(6): [blok('sc', .034, .016, .013, cr, b, (-.125 + .05 * i, -.334, -.59 + w * .12), f=.003) for w in (-1, 1)]; i < 5 and [blok('sc', .013, .016, .032, cr, b, (w * .15, -.334, -.50 - .046 * i), f=.003) for w in (-1, 1)]
            blok('mank', .62, .66, .10, br, b, (0, 0, -.79), f=.04); blok('but', .60, .74, .27, pl('#50301f', .5), b, (0, -.05, -.965), f=.06); blok('pod', .625, .78, .13, pl('#2f1d15', .6), b, (0, -.05, -1.165), f=.035); blok('szn', .15, .03, .035, cr, b, (-.07, -.41, -.855), (0, .22, 0), f=.01)
    def reka(s, q, cel, *_):
        """proste ramię: od barku w stronę celu"""
        H = V(q * .93, 0, 2.40 if cel[2] > 2 else 2.25); d = nrm(V(*cel) - H); x = nrm(np.cross(V(0, 1, 0), d)); y = np.cross(d, x); M_ = Matrix(np.stack([x, y, d], 1).tolist()).to_4x4(); M_.translation = Vector(H); nowa = q not in s.ram; a = s.ram.setdefault(q, None) or pusty('ra', s.g); s.ram[q] = a; a.matrix_local = M_
        if nowa:
            te, zo = pl(TE), pl(ZO, .3); blok('rk', .58, .58, .92, te, a, (0, 0, .20), f=.07); blok('l1', .60, .60, .035, zo, a, (0, 0, .12), f=.012); blok('l2', .60, .60, .035, zo, a, (0, 0, .54), f=.012); blok('rk2', .61, .61, .10, te, a, (0, 0, .62), f=.035); blok('man', .60, .60, .20, pl(BR, .55), a, (0, 0, .76), f=.05); [blok('ms', .30, .02, .045, pl(BD), a, (0, yy, .77), f=.01) for yy in (-.302, .302)]; blok('dl', .53, .53, .42, s.sk, a, (0, 0, .97), f=.08)
    def twarz(s, mina='smiech', um=1.):
        g = s.gl; cz, bi = mat('#1c1210', .4), mat('#ffffff', .35, ems=.35); z0 = .07; t = np.linspace(-1, 1, 26)
        for q in (-1, 1):
            c = (q * .285, z0)
            if mina == 'radosc': rura('ok', S(c[0] + t * .135, c[1] + .095 * (1 - t ** 2) - .03, .006), .026 * np.sqrt(1 - t ** 2 * .8), cz, 8, sy=.5, rodzic=g, gora=(0, -1, 0))
            else:
                h = .185 if mina == 'szok' else .165; krag('bial', c, .142, h, cz, g, .002, e=3.2); krag('oko', c, .130, h - .012, mat('#ffffff', .4, ems=.2), g, .007, e=3.2); ic = (c[0] - q * .012, c[1] + .002); krag('oko', ic, .100, .122, mat('#1f5a2c', .4), g, .013, e=2.1); krag('oko', (ic[0], ic[1] - .006), .084, .103, mat('#43a04f', .35, ems=.1), g, .017, e=2.1); krag('oko', ic, .046, .060, cz, g, .021, e=2.1, nr=5, na=32); krag('bl', (ic[0] - .034, ic[1] + .050), .028, .034, bi, g, .025, nr=4, na=20); krag('b2', (ic[0] + .036, ic[1] - .050), .014, .016, bi, g, .025, nr=3, na=14); rura('pw', S(c[0] + t * .145, c[1] + h * (1 - np.abs(t) ** 3.2 * .55) + .004, .012), .017 * (1 - .5 * np.abs(t) ** 4), cz, 7, sy=.6, rodzic=g, gora=(0, -1, 0))
            w = .05 if mina != 'smiech' else .015; rura('br', S(q * .29 + t * .150, .315 + w + .045 * (1 - t ** 2) - .02 * t * q, .012), .034 * np.interp(t * q, [-1, -.6, 1], [.7, 1, .35]), pl('#5a2c12', .6), 8, sy=.45, rodzic=g, gora=(0, -1, 0))
            if mina == 'smiech': [krag('pie', (q * (.40 + a), -.155 + b), .018, .015, mat('#b56a38', .7), g, .003, nr=3, na=12) for a, b in ((0, 0), (.075, .02), (.045, -.055))]
        L_ = Ludek.usta; o = object.__new__(Ludek); o.gl = g; L_(o, 'szok' if mina == 'szok' else 'smiech', um, -.235)
    def fryz(s, kol='#93562a', z=3):
        """grube, błyszczące kolce"""
        m = mat(kol, .36, lak=.35); rs = np.random.RandomState(z); g = s.gl; bryla('cz', A_ * 1.07, B_ * 1.09, C_ * 1.0, m, g, (0, .03, .10), e=4.5, k=20, def_=lambda P: np.stack([P[:, 0], P[:, 1], np.maximum(P[:, 2], np.where(P[:, 1] < -.30, .40, np.where(P[:, 1] < -.05, .05, -.35)))], 1))
        def kol_(p, k, d, r, u=.0): p, k = V(*p), nrm(V(*k)); t = np.linspace(0, 1, 12); C = p + k * (t * d)[:, None] + V(u, 0, 0) * (t ** 2)[:, None] - V(0, 0, .25 * d) * (t ** 2)[:, None] * (1 - abs(k[2])); rura('ko', C, r * np.interp(t, [0, .25, .7, 1], [.85, 1, .62, .03]), m, 10, sy=.8, rodzic=g)
        for iy, y in enumerate(np.linspace(-.44, .46, 5)):
            for ix, x in enumerate(np.linspace(-.50, .50, 5)): x += rs.uniform(-.05, .05); kol_((x - .05, y, .58), (.30 + x * 1.5, -.50 + y * 1.1, .62 + rs.uniform(-.1, .15)), rs.uniform(.40, .52), .175, .05)
        for y in np.linspace(-.30, .50, 4):   # druga, wyższa warstwa
            for x in np.linspace(-.34, .34, 4): x += rs.uniform(-.06, .06); kol_((x - .04, y, .72), (.42 + x * 1.1, -.35 + y * 1.2, .70), rs.uniform(.32, .42), .165, .06)
        for x in np.linspace(-.5, .5, 5): kol_((x, .45, .62), (x * .9, .9, .15), .44, .17); kol_((x + .08, .52, .40), (x * .6, .8, -.35), .42, .16)
        for i, x in enumerate(np.linspace(-.56, .48, 6)): kol_((x - .04, -.50, .60), (.42, -.42, -.36 + .14 * (i % 2)), rs.uniform(.32, .42), .155, .06)
        for q in (-1, 1):
            for y, z_, k in ((-.30, .50, .1), (.0, .55, .0), (.28, .50, .1), (-.15, .30, -.15), (.18, .30, -.2)): kol_((q * .52, y, z_), (q * 1., -.25 + y * .4, k), .42, .15)
            for j, y in enumerate(np.linspace(-.36, .45, 5)): kol_((q * .58, y, .48), (q * .55, -.25, -.55), .36, .115); kol_((q * .61, y + .06, .18), (q * .30, -.15, -.9), .34, .10)
        for x in np.linspace(-.5, .5, 6): kol_((x, .58, .45), (.1, .5, -.6), .4, .12); kol_((x, .62, .1), (.1, .3, -.9), .4, .11)
def odkrywca(loc=(0, 0, 0), rot=0., mina='smiech', um=1.15): L = Odkrywca(loc, rot); L.fryz(); L.twarz(mina, um); return L
