"""Klockowe ludziki Oops Town (własne postacie): tułów, ręce i nogi z bloków, prosta twarz, bujne włosy. Wysokość ok. 3,4."""
import lud; from lud import *
GS = .70; WSZ = []
@raz
def sukno(kol, sila=.5, drugi=None, pas=None):
    """materiał z lekkimi fałdami i szwem widocznym z bliska"""
    m = M('su'); c = m.w('TexCoord'); w = []
    for b in ('X', 'Z'): q = m.w('TexWave'); q.inputs['Scale'].default_value = 26; q.bands_direction = b; m.t.links.new(c.outputs['Object'], q.inputs[0]); w.append(q.outputs[1])
    mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (1.1, 1.1, 5.5); m.t.links.new(c.outputs['Object'], mp.inputs[0]); f = m.w('TexNoise'); f.inputs['Scale'].default_value = 1.1; f.inputs['Detail'].default_value = 2; f.inputs['Distortion'].default_value = .8; m.t.links.new(mp.outputs[0], f.inputs['Vector']); k = m.mix(m.rampa(f, (.35, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))), tuple(x * .80 for x in hexk(kol)[:3]) + (1,), hexk(kol))
    if drugi: s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], s.inputs[0]); k = m.mix(m.math('MULTIPLY', m.math('GREATER_THAN', s.outputs[2], pas[0]), m.math('LESS_THAN', s.outputs[2], pas[1])), k, hexk(drugi))
    m.pb(kol=k, szor=.8, mech=.25, mechr=.5, norm=m.bump(m.math('ADD', w[0], w[1]), .16, .006, m.bump(f, sila * .55, .07))); return m.m
class Klocek(Ludzik):
    def __init__(s, loc=(0, 0, 0), rot=0., skin='a', oko='#3f9a3a', brw='#7a2c10', sz=1.):
        s.g = pusty('kl', None, loc); s.g.rotation_euler = (0, 0, rot); s.g.scale = (sz,) * 3; s.sk = SKORY[skin]; s.oko, s.brw = oko, brw; s.gl = pusty('gl', s.g, (0, 0, 2.46 + C_ * GS - .02)); s.gl.scale = (GS,) * 3; s.szer = 1.; s.rece = {}; s.bl = s.ma = None; WSZ.append(s)
        P, F = kostka(A_, B_, C_, N_, 40); o = siatka('glowa', P, F, None, rodzic=s.gl); spoj(o); s.skm(o); s.skm(bryla('szyja', .26, .24, .10, None, s.g, (0, 0, 2.47), e=3, k=9))
    def twarz(s, patrz=(0, 0), open=(1., 1.), zren=1., brwi=(0., 0.), usta='usmiech', piegi=False, um=1., rum=.0, rzesy=False, **_):
        """prosta „nadrukowana” twarz: wysokie oczy z kolorową tęczówką, gruba górna powieka, brwi, mały uśmiech"""
        g = s.gl; cz = mat('#1d1412', .5); bi = mat('#fffdf8', .4, var=.01); ir = m_obraz(teczowka(s.oko, s.oko[1:]), .35, ems=.10); zr = mat('#0d0908', .3)
        for i, q in enumerate((-1, 1)):
            c = (q * .255, .02); ex, ez = .128, .185 * open[i]; E = (c[0], c[1], ex, ez); krag('bial', c, ex, ez, bi, g, .004, .004, e=2.5); r = .100; p = (c[0] + patrz[0] * .035 - q * .008, c[1] + patrz[1] * .05 - .005); krag('tecz', p, r, r * 1.45, ir, g, .010, przytnij=E); krag('zren', p, .058 * zren, .092 * zren, zr, g, .013, przytnij=E); sw = m_swieci('#ffffff', 1.6); krag('bl', (p[0] - .030, p[1] + .062), .027, .034, sw, g, .016, przytnij=E, nr=4, na=18); krag('bl', (p[0] + .032, p[1] - .06), .012, .015, sw, g, .016, przytnij=E, nr=3, na=12)
            a = np.linspace(-.12, pi + .12, 30); x, z = sup(a, 2.5); rura('pow', S(c[0] + x * ex * 1.04, c[1] + z * ez * 1.04, .010), .021 * (.35 + .65 * np.sin(np.linspace(.12, pi - .12, 30))), cz, 8, sy=.5, rodzic=g, gora=(0, -1, 0))
            if rzesy: [rura('rz', S(np.array([c[0] + q * .115, c[0] + q * .165]), np.array([c[1] + .10 + j * .05, c[1] + .135 + j * .07]), .012), .010, cz, 6, rodzic=g) for j in (0, 1)]
            t = np.linspace(-1, 1, 20); bz = .285 + brwi[0] * .10 + .028 * (1 - t ** 2) + brwi[1] * -q * t * .09; rura('brew', S(q * .262 + t * .140, np.minimum(bz, .50), .010), .030 * np.interp(t * q, [-1, -.6, 1], [.8, 1, .35]), wlosm(s.brw), 10, sy=.45, rodzic=g, gora=(0, -1, 0))
        s.usta(usta, um=um)
        if piegi: pm = mat('#c87842', .6); [krag('pieg', (q * (.36 + dx), -.215 + dz), .015, .014, pm, g, .003, nr=3, na=12) for q in (-1, 1) for dx, dz in ((0, 0), (.07, .022), (.04, -.048))]
        if rum: rm = mat('#f0907a', .6); [krag('rum', (q * .43, -.24), .085, .055, rm, g, .002, nr=4, na=24) for q in (-1, 1)]
    def usta(s, r, mx=0., mz=-.315, um=1.):
        g = s.gl; cz = mat('#3a1a14', .5); w, cu, hb = dict(usmiech=(.135, .050, 0), smiech=(.165, .055, .150), wow=(.135, .035, .165), szok=(.075, 0, .125), oo=(.055, 0, .075), dmucha=(.045, 0, .055), smutek=(.11, -.04, 0), ups=(.14, .0, .06))[r]; w, hb = w * um, hb * um; t = np.linspace(-1, 1, 34); X = mx + t * w; T = mz + cu * t ** 2 + (.35 * hb * np.sqrt(1 - t ** 2) if r in ('szok', 'oo', 'dmucha') else 0)
        if not hb: rura('uszy', S(X, T, .006), .0165 * np.interp(np.abs(t), [0, .85, 1], [1, .9, .5]), cz, 10, sy=.5, rodzic=g, gora=(0, -1, 0)); return
        B = mz + cu * t ** 2 - hb * (1 - np.abs(t) ** 2.5).clip(0, 1) ** .6
        def pas(v0, v1, off, kol, L): v = np.linspace(0, 1, 8)[:, None]; u = v0(t[L]) + (v1(t[L]) - v0(t[L])) * v; Z = T[L] + (B[L] - T[L]) * u; siatka('us', S(np.repeat(X[L][None], 8, 0), Z, off).reshape(-1, 3), siec(8, L.sum()), mat(kol, .5), rodzic=g)
        al = np.abs(t) < 2; j0, j1 = (lambda x: 0 * x), (lambda x: 0 * x + 1); pas(j0, j1, .004, '#5a1418', al)
        if r in ('smiech', 'wow'): pas(j0, lambda x: 0 * x + .28, .007, '#fffdf6', np.abs(t) < .93); pas(lambda x: 1 - .42 * np.sqrt((1 - (x / .72) ** 2).clip(0, 1)), lambda x: 0 * x + .97, .007, '#e8606a', np.abs(t) < .70)
        O = np.concatenate([np.stack([X, T], 1), np.stack([X, B], 1)[::-1][1:-1]]); O = np.concatenate([O, O[:2]]); rura('kont', S(O[:, 0], O[:, 1], .006), .011, cz, 8, sy=.6, rodzic=g, zam=False, gora=(0, -1, 0))
    def nogi(s, kol, but='#f5f5f5', pod='#ffffff', lata=False, krok=0.):
        m = sukno(kol, .7)
        for q in (-1, 1):
            n = pusty('noga', s.g, (q * .312, 0, 1.24)); n.rotation_euler = (q * krok, 0, 0); pudlo('ng', .605, .60, 1.00, m, (0, 0, -.49), faz=.055, rodzic=n); pudlo('man', .625, .62, .10, m, (0, 0, -.93), faz=.03, rodzic=n); pudlo('but', .62, .70, .22, mat(but, .45, lak=.25), (0, -.045, -1.075), faz=.05, rodzic=n); pudlo('pd', .64, .73, .07, mat(pod, .55), (0, -.05, -1.205), faz=.025, rodzic=n); [pudlo('sz', .26, .035, .028, mat(pod, .55), (0, -.385 + .055 * i, -1.02 + .045 * i), (-.5, 0, 0), faz=.01, rodzic=n) for i in range(2)]
            if lata and q > 0: pudlo('lat', .27, .025, .28, sukno('#f08a30', .3), (0, -.305, -.55), (0, .14, 0), faz=.012, rodzic=n); bi = mat('#fff6e0', .6); [pudlo('sc', *((.055, .012, .016) if abs(dx) > .9 else (.016, .012, .055)), bi, (.137 * dx - .02 * dz, -.322, -.55 + .142 * dz + .02 * dx), (0, .14, 0), rodzic=n) for dx, dz in [(c, r) for c in (-1, 1) for r in (-.6, 0, .6)] + [(c, r) for r in (-1, 1) for c in (-.6, 0, .6)]]
    def tulow(s, m, sz=1.23, gl=.60): return pudlo('tul', sz, gl, 1.22, m, (0, 0, 1.85), faz=.06, rodzic=s.g)
    def reka(s, q, cel, *a, **k): s.rece[q] = cel
    def zrob_rece(s):
        """ręka = blok: rękaw, mankiet i dłoń z czterema rowkami palców; brak celu = zwisa przy ciele"""
        for q in (-1, 1):
            H = V(q * .925, 0, 2.17); K = V(*s.rece.get(q, (q * 1.0, -.10, .9))); d = nrm(K - H); x = V(1, 0, 0); 
            if abs(d[0]) > .9: x = V(0, 0, 1)
            y = nrm(np.cross(d, x)); x = np.cross(y, d); g = pusty('reka', s.g); M_ = Matrix(np.stack([x, y, d], 1).tolist()).to_4x4(); M_.translation = Vector(H); g.matrix_local = M_; pudlo('rek', .605, .60, .92, s.bl, (0, 0, .16), faz=.06, rodzic=g); pudlo('mank', .632, .627, .13, s.ma, (0, 0, .60), faz=.035, rodzic=g); s.skm(pudlo('dl', .575, .57, .34, None, (0, 0, .78), faz=.065, rodzic=g)); ck = '#%02x%02x%02x' % tuple(int(int(s.sk[j:j + 2], 16) * f) for j, f in zip((1, 3, 5), (.78, .66, .60)))
            for yy in (-.287, .287): [pudlo('ro', .012, .008, .13, mat(ck, .6), (-.14 + .14 * i, yy * .992, .80), faz=.003, rodzic=g) for i in range(3)]
def milo(loc=(0, 0, 0), rot=0., **tw):
    s = Klocek(loc, rot, 'a', '#2f9a34', '#9a3a12'); g = s.g; f = sukno('#6a22c8', .6); zo = mat('#ffc81e', .6); ci = sukno('#4a1496', .3); bl = sukno('#fdf8ec', .5); s.nogi('#24386e', '#ffc81e', lata=True); s.tulow(sukno('#fdf8ec', .5), 1.16, .56); pudlo('pas', 1.165, .565, .20, zo, (0, 0, 1.72), faz=.01, rodzic=g)
    for q in (-1, 1):
        pudlo('kp', .385, .10, 1.10, f, (q * .435, -.275, 1.91), faz=.04, rodzic=g); pudlo('kb', .10, .62, 1.10, f, (q * .58, 0, 1.91), faz=.04, rodzic=g); pudlo('lis', .035, .115, 1.10, zo, (q * .245, -.278, 1.91), faz=.012, rodzic=g); pudlo('sg', .40, .125, .16, ci, (q * .435, -.28, 1.34), faz=.03, rodzic=g); [pudlo('sp', .405, .132, .026, zo, (q * .435, -.281, z), faz=.008, rodzic=g) for z in (1.31, 1.37)]; pudlo('kol', .30, .14, .15, ci, (q * .27, -.25, 2.47), (0, q * .55, q * .15), faz=.05, rodzic=g); sciegi(g, [(q * .30, -.332, 1.45), (q * .30, -.332, 1.9), (q * .30, -.332, 2.38)], zo, .07, .007); rura('ki', [(q * .40, -.33, 1.50), (q * .47, -.332, 1.58), (q * .54, -.33, 1.66)], .018, ci, 8, rodzic=g)
    pudlo('ty', 1.24, .12, 1.10, f, (0, .27, 1.91), faz=.04, rodzic=g); pudlo('sgt', 1.26, .66, .15, ci, (0, .02, 1.34), faz=.03, rodzic=g) if 0 else None; pudlo('koz', .75, .16, .16, ci, (0, .22, 2.48), faz=.05, rodzic=g); [pudlo('nap', .05, .03, .05, mat('#ffe9a0', .25, met=.8), (-.272, -.335, z), faz=.018, rodzic=g) for z in (1.55, 1.85, 2.15)]
    pudlo('em', .27, .025, .29, mat('#fff6e0', .7), (.455, -.332, 2.10), faz=.02, rodzic=g); tekst('M', .33, zo, g, (.455, -.352, 2.095), gr=.012, faz=.003); s.bl, s.ma = bl, ci; s.loki('#e2601c', linia=.46, R=.10, gr=.058, ile=175, dl=1.5); s.twarz(piegi=True, **tw); return s
def dziadek(loc=(0, 0, 0), rot=0., **tw):
    s = Klocek(loc, rot, 'e', '#4a7fc0', '#f4f1ea'); g = s.g; sw = sukno('#3f9e50', .8); s.nogi('#7a5636', '#6a3c20', '#d8b890'); s.tulow(sw); pudlo('sc', 1.25, .62, .13, sukno('#2c7a3a', .4), (0, 0, 1.31), faz=.03, rodzic=g); br = sukno('#a8442a', .2); bw = mat('#e02a32', .45, lak=.2)
    for q in (-1, 1): pudlo('szel', .11, .635, 1.20, br, (q * .33, 0, 1.86), faz=.025, rodzic=g); pudlo('kl', .14, .03, .11, mat('#f0c650', .25, met=.9), (q * .33, -.325, 1.42), faz=.012, rodzic=g); pudlo('kn', .28, .06, .16, mat('#fffaf0', .7), (q * .16, -.30, 2.40), (0, q * .45, 0), faz=.02, rodzic=g); bryla('mu', .155, .060, .105, bw, g, (q * .145, -.37, 2.33), (0, q * .1, 0), 2.8, 10, lambda P, q=q: P * np.stack([np.ones(len(P)), np.ones(len(P)), .50 + .55 * (q * P[:, 0] / .155 * .5 + .5)], 1))
    bryla('muw', .05, .07, .06, mat('#a8141d', .5), g, (0, -.375, 2.33), e=2.8, k=8); s.twarz(rum=1, **tw); gl = s.gl; k = mat('#7a4a22', .30, lak=.6); w = wlosm('#fbf8f0')
    for q in (-1, 1): a = np.linspace(0, 2 * pi, 49); rura('okul', S(q * .255 + .205 * np.cos(a), .02 + .225 * np.sin(a), .05), .022, k, 12, rodzic=gl, gora=(0, -1, 0)); rura('zausz', [(q * .455, -B_ - .01, .05), (q * .70, -.47, .05), (q * .725, -.1, .03)], .018, k, 8, rodzic=gl)
    rura('mostek', krzywa([(-.055, -B_ - .05, .05), (0, -B_ - .06, .08), (.055, -B_ - .05, .05)], 10), .018, k, 10, rodzic=gl)
    for q in (-1, 1):
        for i, (x1, z0, z1, ko) in enumerate(((.38, -.215, -.235, .07), (.34, -.235, -.275, .045), (.25, -.245, -.290, .0))): P = krzywa(np.array([(q * .005, z0), (q * x1 * .38, z0 - .008), (q * x1 * .78, z1), (q * x1, z1 + ko * .5), (q * (x1 + ko * .25), z1 + ko * 1.5)]), 30); rura('was', S(P[:, 0], P[:, 1], .030), .050 * np.interp(np.linspace(0, 1, 30), [0, .12, .45, .8, 1], [.75, 1, 1, .62, .12]), w, 16, sy=.8, rodzic=gl)
        for i in range(6): a = np.linspace(0, 1.3 * 2 * pi, 22); r = .075 * (1 - .4 * np.linspace(0, 1, 22)); [rura('bok', np.stack([np.full(22, q * .72), yy + r * np.cos(a + i), .22 - i * .09 + r * np.sin(a + i)], 1) + np.linspace(0, .08, 22)[:, None] * V(q, 0, 0), .048 * np.interp(np.linspace(0, 1, 22), [0, .2, .85, 1], [.7, 1, .8, .15]), w, 10, rodzic=gl) for yy in (.02, .18, .34, .50)]
    c = sukno('#8a5a30', .5); cd = sukno('#6e4422', .4); loft('otok', [(.36, .735, .635, 0, .03), (.38, .765, .665, 0, .03), (.50, .775, .675, 0, .03), (.54, .76, .66, 0, .03)], cd, gl, 3.4, rot=(-.06, 0, 0)); bryla('czap', .86, .80, .24, c, gl, (0, .03, .62), (-.02, .03, 0), 2.6, 22, lambda P: P + np.stack([0 * P[:, 0], 0 * P[:, 0], .030 * np.cos(np.arctan2(P[:, 1], P[:, 0]) * 8) * np.hypot(P[:, 0], P[:, 1]) * (P[:, 2] > 0)], 1)); bryla('guz', .07, .07, .045, cd, gl, (0, .03, .855), e=2.2, k=8); u, v = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 1, 10), indexing='ij'); dz = siatka('dasz', np.stack([u * .66 * (1 - .10 * v ** 2), -.50 - np.sqrt(np.clip(1 - u ** 2 * .96, 0, 1)) * (.14 + .30 * v), .45 - .08 * v ** 1.5 - .06 * u ** 2], -1).reshape(-1, 3), siec(30, 10), cd, rodzic=gl); q = dz.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05; s.bl, s.ma = sw, sukno('#2c7a3a', .4); return s
def piekarz(loc, rot, **t):
    L = Klocek(loc, rot, 'e', '#7a4a20', '#5a3010'); g = L.g; b = sukno('#fffaf0', .5); L.nogi('#8aa0b8', '#4a3a30'); L.tulow(b); pudlo('far', .95, .04, 1.25, sukno('#ff8fb0', .4), (0, -.315, 1.55), faz=.02, rodzic=g); pudlo('fk', .46, .03, .28, sukno('#ffb0c8', .3), (0, -.345, 1.55), faz=.02, rodzic=g); [pudlo('sz', .09, .625, .5, sukno('#ff8fb0', .2), (q * .38, 0, 2.26), faz=.02, rodzic=g) for q in (-1, 1)]; L.twarz(**t); loft('otok', [(.38, .74, .64), (.55, .75, .65), (.74, .74, .64)], b, L.gl, 3.2); [bryla('czp', .44, .42, .36, b, L.gl, (.36 * np.cos(i * 1.256), .30 * np.sin(i * 1.256), .94), e=2.2, k=12) for i in range(5)]; kula('cz', .5, b, L.gl, (0, 0, 1.10), (1, 1, .7)); L.bl = L.ma = b
    for q in (-1, 1): P = krzywa([(q * .01, -.215), (q * .14, -.235), (q * .25, -.185)], 16); rura('w', S(P[:, 0], P[:, 1], .020), .036 * np.sin(np.linspace(.6, pi - .2, 16)) ** .8, wlosm('#6a3a18'), 10, rodzic=L.gl)
    return L
def wlosy(L, wl, fry, z=1):
    m = wlosm(wl)
    if fry == 'loki': L.loki(wl, ile=115, R=.085, gr=.056, ziarno=z, linia=.46, dl=1.2); return
    if fry == 'lysy': return
    rs = np.random.RandomState(z); dl = -.42 if fry in ('dlugie', 'kitki') else -.12; bryla('wl', A_ * 1.06, B_ * 1.08, C_ * 1.06, m, L.gl, (0, .03, .03), e=3.6, k=26, def_=lambda P: np.stack([P[:, 0], P[:, 1], np.maximum(P[:, 2], np.where(P[:, 1] < -.36, .40, np.where(P[:, 1] < -.05, .05 if dl > -.3 else -.2, dl)))], 1)); V_, F_, n0, UV = [], [], 0, []   # grube pasma: od czubka w dół, warstwami
    for j in range(64 if fry != 'dlugie' else 80):
        a = rs.rand() * 2 * pi; przod = np.sin(a) < -.45; r0 = rs.uniform(.05, .55); e = V(np.cos(a), np.sin(a), 0); kon = (.30 + rs.uniform(-.04, .05)) if przod else (dl + rs.uniform(-.10, .12)) * (1 if np.sin(a) > -.3 else .5); x, y = sup(np.array([a]), 3.6); R_ = V(x[0] * A_ * 1.10, y[0] * B_ * 1.13, 0); tw = rs.uniform(-.25, .25); P = krzywa([(e * r0 * .7 + V(0, 0, .70 + .06 * rs.rand())), e * r0 * .7 + (R_ - e * r0 * .7) * .6 + V(0, 0, .70), R_ * .97 + V(0, 0, .52), R_ * 1.03 + V(-np.sin(a), np.cos(a), 0) * tw * .6 + V(0, 0, (.52 + kon) / 2), R_ * 1.03 + V(-np.sin(a), np.cos(a), 0) * tw + V(0, 0, kon)], 18); v = rura_v(P, rs.uniform(.085, .125) * np.interp(np.linspace(0, 1, 18), [0, .2, .7, 1], [.5, 1, .9, .08]), 9, .6); V_.append(v); F_ += [tuple(n0 + i for i in f) for f in siec(18, 9, zv=True)]; n0 += len(v); UV.append(np.stack([np.tile(np.arange(9) / 9, 18) + rs.rand(), np.repeat(np.linspace(0, 1, 18), 9) + rs.rand() * 9], 1))
    siatka('pas', np.concatenate(V_), F_, m, uv=np.concatenate(UV), rodzic=L.gl, sub=1)
    if fry == 'kitki':
        for q in (-1, 1): [bryla('kit', .20 - .03 * i, .20 - .03 * i, .19, m, L.gl, (q * (.88 + .07 * i), .08, .20 - .25 * i), e=2.1, k=10) for i in range(3)]; bryla('gum', .07, .12, .12, mat('#ff5a8a', .4), L.gl, (q * .77, .07, .30), e=2.2, k=8)
    if fry == 'kok': kula('kok', .30, m, L.gl, (0, .1, .92)); a = np.linspace(0, 2 * pi, 40); [rura('ok', S(q * .255 + .20 * np.cos(a), .02 + .225 * np.sin(a), .045), .018, mat('#c8305a', .3, lak=.5), 8, rodzic=L.gl, gora=(0, -1, 0)) for q in (-1, 1)]
def prosty(loc, rot, sk, oko, kol, spod, wl, fry, sz=1., pas=None, **t):
    L = Klocek(loc, rot, sk, oko, wl, sz); g = L.g; z = int(abs(loc[0] * 10)) + 1; b = sukno(kol, .6); L.nogi(spod, ('#f5f5f5', '#3a3038', '#d8503a')[z % 3]); L.tulow(b); L.bl, L.ma = b, (b, mat('#fff8ea', .7))[z % 2]
    if pas: [pudlo('pas', 1.237, .607, .12, sukno(pas, .4), (0, 0, zz), faz=.01, rodzic=g) for zz in (1.55, 1.82, 2.09)]
    elif z % 3 == 0: [pudlo('ka', .45, .04, 1.18, b, (q * .40, -.315, 1.87), faz=.03, rodzic=g) for q in (-1, 1)]; pudlo('ko', .36, .02, 1.16, mat('#fff8ea', .7), (0, -.305, 1.87), rodzic=g)
    elif z % 3 == 1: pudlo('ksz', .34, .03, .30, b, (.30, -.315, 2.02), faz=.02, rodzic=g); pudlo('psk', 1.25, .62, .11, mat('#4a3024', .6), (0, 0, 1.28), faz=.02, rodzic=g); pudlo('kmr', .18, .04, .14, mat('#f0c650', .25, met=.9), (0, -.32, 1.28), faz=.02, rodzic=g)
    else: [pudlo('gzk', .06, .03, .06, mat('#fff8ea', .4), (0, -.315, zz), faz=.02, rodzic=g) for zz in (1.55, 1.82, 2.09)]; [pudlo('kln', .30, .05, .13, mat('#fff8ea', .7), (q * .17, -.30, 2.42), (0, q * .45, 0), faz=.02, rodzic=g) for q in (-1, 1)]
    L.twarz(rzesy=fry in ('kitki', 'kok', 'dlugie'), **t); wlosy(L, wl, fry, z); return L
def burmistrz(loc, rot, **t):
    L = prosty(loc, rot, 'a', '#4a6a30', '#33415e', '#2a3448', '#8a8a92', 'lysy', 1.05, **t); c = mat('#2b2f44', .35, lak=.5); loft('cyl', [(.50, .60, .54), (1.10, .56, .50), (1.34, .62, .56)], c, L.gl, 2.3); loft('ron', [(.46, .92, .84), (.52, .95, .87), (.56, .92, .84)], c, L.gl, 2.3); loft('wst', [(.57, .610, .55), (.75, .600, .54)], mat('#e5395a', .5), L.gl, 2.3); pudlo('szr', .20, .03, 1.45, mat('#ffcf3a', .4, lak=.3), (0, -.335, 1.86), (0, -.62, 0), faz=.01, rodzic=L.g); return L
