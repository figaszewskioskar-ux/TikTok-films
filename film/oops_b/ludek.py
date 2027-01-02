"""Ludek v3: klockowa postać z łokciami i kolanami, matowa, prosta twarz. Wysokość ok. 3,4. Przód = -Y."""
import lud; from lud import *
GL = .72
@raz
def skor(kol):
    m = M('sk3'); n = m.szum(7, 4); m.pb(kol=m.mix(m.math('MULTIPLY', n.outputs[0], .35), hexk(kol), tuple(x * .78 for x in hexk(kol)[:3]) + (1,)), szor=.58, sss=.12, ssss=.05, sssr=(1., .4, .25), norm=m.bump(m.szum(40, 3), .06, .01)); return m.m
@raz
def mata(kol, fald=.5, sk=1.):
    """bawełna: duże miękkie fałdy, drobny splot, lekko sprany kolor"""
    m = M('ma'); c = m.w('TexCoord'); k = hexk(kol)[:3]; w = []
    for b in ('X', 'Z'): q = m.w('TexWave'); q.inputs['Scale'].default_value = 34; q.bands_direction = b; m.t.links.new(c.outputs['Object'], q.inputs[0]); w.append(q.outputs[1])
    mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (1.3 * sk, 1.3 * sk, 3.4 * sk); mp.inputs['Rotation'].default_value = (.3, .5, .2); m.t.links.new(c.outputs['Object'], mp.inputs[0]); f = m.w('TexNoise'); f.inputs['Scale'].default_value = 1.; f.inputs['Detail'].default_value = 3; f.inputs['Distortion'].default_value = 1.1; m.t.links.new(mp.outputs[0], f.inputs['Vector']); br = m.szum(2.2, 5); q = m.mix(m.rampa(f, (.36, (0, 0, 0, 1)), (.62, (1, 1, 1, 1))), tuple(x * .70 for x in k) + (1,), (*k, 1)); q = m.mix(m.math('MULTIPLY', br.outputs[0], .25), q, tuple(x * .6 + .03 for x in k) + (1,)); m.pb(kol=q, szor=.88, mech=.2, mechr=.5, norm=m.bump(m.math('ADD', w[0], w[1]), .14, .005, m.bump(f, fald, .09))); return m.m
@raz
def wlosy(kol):
    """matowe włosy: cienkie pasma, jaśniejsze refleksy"""
    m = M('wl3'); c = m.w('TexCoord'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (30, .8, 1); m.t.links.new(c.outputs['UV'], mp.inputs[0]); n = m.w('TexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 4; m.t.links.new(mp.outputs[0], n.inputs['Vector']); k = hexk(kol)[:3]; m.pb(kol=m.mix(m.rampa(n, (.34, (0, 0, 0, 1)), (.72, (1, 1, 1, 1))), tuple(x * .40 for x in k) + (1,), tuple(min(1, x * 1.7 + .006) for x in k) + (1,)), szor=.55, spec=.35, norm=m.bump(n, .9, .03)); return m.m
SK3 = dict(a='#e6ad80', b='#8a5230', c='#c98d5c', d='#54301c', e='#f0c19a')
LUDKI = []
def blok(n, a, b, c, m, g, loc=(0, 0, 0), rot=(0, 0, 0), f=.07): return pudlo(n, a, b, c, m, loc, rot, faz=f, rodzic=g, seg=4)
class Ludek(object):
    def __init__(s, loc=(0, 0, 0), rot=0., skin='a', sz=1., pochyl=0.):
        s.g = pusty('lk', None, loc); s.g.rotation_euler = (pochyl, 0, rot); s.g.scale = (sz,) * 3; s.sk = skor(SK3[skin]); s.gl = pusty('gl', s.g, (0, 0, 2.46 + C_ * GL - .03)); s.gl.scale = (GL,) * 3; P, F = kostka(A_, B_, C_, N_, 34); spoj(siatka('glowa', P, F, s.sk, rodzic=s.gl)); bryla('szyja', .25, .23, .10, s.sk, s.g, (0, 0, 2.47), e=2.6, k=9); LUDKI.append(s)
    def tors(s, kol, pas=None, fald=.5):
        m = mata(kol, fald); blok('tors', 1.22, .62, 1.20, m, s.g, (0, 0, 1.86), f=.09); s.kosz = m; toczone('dek', [(.27, 0), (.285, .02), (.27, .045), (.24, .03)], mata(pas or kol, .1), 32, (0, 0, 2.445), s.g)
        return m
    def nogi(s, kol, but='#d8392c', poza=((0, 0), (0, 0)), krotkie=True, skarp='#f4f0e6'):
        """poza = ((biodro, kolano) lewa strona kadru, (…) prawa); biodro + = do przodu, kolano + = zgięte do tyłu"""
        m = mata(kol, .6)
        for q, (h, kn) in zip((-1, 1), poza):
            b = pusty('bio', s.g, (q * .308, 0, 1.28)); b.rotation_euler = (-h, 0, 0); blok('udo', .60, .60, .72, m, b, (0, 0, -.30)); k = pusty('kol', b, (0, .02, -.64)); k.rotation_euler = (kn, 0, 0); s.__dict__.setdefault('nog', []).append((b, k))
            if krotkie: blok('lyd', .50, .50, .50, s.sk, k, (0, 0, -.15), f=.06); blok('skar', .525, .525, .16, mata(skarp, .2), k, (0, 0, -.36), f=.04)
            else: blok('lyd', .575, .58, .60, m, k, (0, 0, -.16)); blok('man', .60, .60, .09, m, k, (0, 0, -.41), f=.03)
            blok('but', .58, .72, .20, mata(but, .15), k, (0, -.05, -.515), f=.07); blok('pod', .60, .75, .075, mat('#efe9dc', .7), k, (0, -.055, -.605), f=.025); [blok('sz', .24, .03, .025, mat('#f6f2e8', .7), k, (0, -.38 + .06 * i, -.47 + .045 * i), (-.6, 0, 0), f=.008) for i in range(2)]
    def reka(s, q, cel, lok=(.5, .7, -.6), rekaw=None, krotki=True, mank=None):
        """IK z łokciem; cel = środek dłoni; lok = kierunek łokcia (x na zewnątrz)"""
        H = V(q * .90, 0, 2.17); K = V(*cel); L1, L2 = .60, .68; v = K - H; r = np.linalg.norm(v); r1 = min(r, .99 * (L1 + L2)); u = v / r; K = H + u * r1; c = (L1 ** 2 + r1 ** 2 - L2 ** 2) / (2 * r1); h = math.sqrt(max(0, L1 ** 2 - c ** 2)); b = V(*lok) * V(q, 1, 1); b = nrm(b - (b @ u) * u); E = H + u * c + b * h; m = rekaw or s.kosz
        def seg(A, B, n):
            d = nrm(B - A); x = V(1, 0, 0) if abs(d[0]) < .85 else V(0, 0, 1); y = nrm(np.cross(d, x)); x = np.cross(y, d); M_ = Matrix(np.stack([x, y, d], 1).tolist()).to_4x4(); M_.translation = Vector(A); st = s.__dict__.setdefault('ram', {}); nowy = (n, q) not in st; g = st.setdefault((n, q), None) or pusty(n, s.g); st[(n, q)] = g; g.matrix_local = M_; return g
        stara = ('ra', q) in s.__dict__.get('ram', {}); a, f = seg(H, E, 'ra'), seg(E, K, 'pr'); W_ = .54
        if stara: return   # ramię już zbudowane: tylko nowa poza
        if krotki: blok('rk', W_ + .05, W_ + .05, .74, m, a, (0, 0, .10), f=.09); blok('rs', W_, W_, .50, s.sk, a, (0, 0, .42), f=.08); blok('pz', W_ - .01, W_ - .01, .98, s.sk, f, (0, 0, .30), f=.09)
        else: blok('rk', W_ + .03, W_ + .03, .96, m, a, (0, 0, .22), f=.09); blok('pz', W_ + .02, W_ + .02, .72, m, f, (0, 0, .13), f=.09); blok('mk', W_ + .04, W_ + .04, .10, mank or m, f, (0, 0, .47), f=.03); blok('dl', W_ - .03, W_ - .03, .36, s.sk, f, (0, 0, .62), f=.08)
        ck = mat('#7a4a30', .8)
        for yy in (-.262, .262): [blok('ro', .009, .006, .12, ck, f, (-.12 + .12 * i, yy + (.006 if yy < 0 else -.006) * 0, .66), f=.002) for i in range(3)]
    def twarz(s, mina='smiech', patrz=(0, 0), brwi=(0, 0), brw='#3a1f12', rzesy=False, um=1.):
        """mina: smiech, radosc (oczy zamknięte), szok, smutek, usmiech, zlosc"""
        g = s.gl; cz = mat('#16100e', .28, lak=.4); bl = mat('#ffffff', .3, ems=.6); z0 = .00
        for q in (-1, 1):
            c = (q * .225 + patrz[0] * .03, z0 + patrz[1] * .03); t = np.linspace(-1, 1, 22)
            if mina == 'radosc': rura('ok', S(c[0] + t * .088, c[1] + .055 * (1 - t ** 2) - .02, .004), .021 * np.sqrt(1 - t ** 2 * .8), cz, 8, sy=.5, rodzic=g, gora=(0, -1, 0))
            else: e = 1.25 if mina == 'szok' else 1.; (krag('bial', c, .088, .135, mat('#fffaf0', .5), g, .003) if mina == 'szok' else None); krag('oko', c, .058 * (.9 if mina == 'szok' else 1), .098 * (.85 if mina == 'szok' else 1), cz, g, .006, .006, e=2.2, nr=6, na=32); krag('bl', (c[0] - .016, c[1] + .042), .019, .026, bl, g, .014, nr=3, na=16); krag('b2', (c[0] + .018, c[1] - .045), .009, .012, bl, g, .014, nr=3, na=12); rura('pw', S(c[0] + t * .070, c[1] + (.100 * e) * np.sqrt(1 - t ** 2 * .75), .008), .0095, cz, 6, sy=.5, rodzic=g, gora=(0, -1, 0))
            if rzesy: rura('rz', S(c[0] + q * np.array([.055, .085, .108]), c[1] + np.array([.075, .090, .125]), .008), .009 * np.array([1, .9, .3]), cz, 6, rodzic=g)
            b0, b1 = brwi[0] + dict(szok=.9, smutek=.25, zlosc=-.25).get(mina, .2), brwi[1] + dict(smutek=.8, zlosc=-.9).get(mina, 0); rura('br', S(q * .235 + t * .115, c[1] + .175 + b0 * .06 + .020 * (1 - t ** 2) - b1 * q * t * .055, .007), .020 * np.interp(t * q, [-1, -.5, 1], [.75, 1, .3]), wlosy(brw), 8, sy=.45, rodzic=g, gora=(0, -1, 0))
        u = dict(smiech='smiech', radosc='smiech', szok='szok', smutek='smutek', usmiech='usmiech', zlosc='smutek')[mina]; s.usta(u, um)
    def usta(s, r, um=1., mz=-.265):
        g = s.gl; cz = mat('#2c130d', .5); w, cu, hb = dict(usmiech=(.105, .035, 0), smiech=(.150, .045, .135), szok=(.060, 0, .105), smutek=(.075, -.030, 0))[r]; w, hb = w * um, hb * um; t = np.linspace(-1, 1, 34); X = t * w; T = mz + cu * t ** 2 + (.35 * hb * np.sqrt(1 - t ** 2) if r == 'szok' else 0)
        if not hb: rura('uszy', S(X, T, .004), .0125 * np.interp(np.abs(t), [0, .85, 1], [1, .8, .4]), cz, 8, sy=.5, rodzic=g, gora=(0, -1, 0)); return
        B = mz + cu * t ** 2 - hb * (1 - np.abs(t) ** 2.3).clip(0, 1) ** .62
        def pas(a, b, off, kol, L): v = np.linspace(0, 1, 8)[:, None]; u = a(t[L]) + (b(t[L]) - a(t[L])) * v; Z = T[L] + (B[L] - T[L]) * u; siatka('us', S(np.repeat(X[L][None], 8, 0), Z, off).reshape(-1, 3), siec(8, L.sum()), mat(kol, .5), rodzic=g)
        pas(lambda x: 0 * x, lambda x: 0 * x + 1, .004, '#4a0f12', np.abs(t) < 2)
        if r == 'smiech': pas(lambda x: 0 * x, lambda x: 0 * x + .34, .007, '#fdf8ee', np.abs(t) < .94); pas(lambda x: 1 - .38 * np.sqrt((1 - (x / .72) ** 2).clip(0, 1)), lambda x: 0 * x + .97, .007, '#d2555c', np.abs(t) < .70)
        O = np.concatenate([np.stack([X, T], 1), np.stack([X, B], 1)[::-1][1:-1]]); O = np.concatenate([O, O[:2]]); rura('kont', S(O[:, 0], O[:, 1], .005), .0075, cz, 6, sy=.6, rodzic=g, zam=False, gora=(0, -1, 0))
    def fryz(s, kol='#3a1f12', typ='krotkie', z=1, ile=1.):
        """setki cienkich, matowych pasm: krotkie / dlugie / loki / kogut"""
        m = wlosy(kol); rs = np.random.RandomState(z); g = s.gl; dl = typ == 'dlugie'; bryla('cz', A_ * 1.05, B_ * 1.07, C_ * 1.05, m, g, (0, .03, .03), e=3.1, k=22, def_=lambda P: np.stack([P[:, 0], P[:, 1], np.maximum(P[:, 2], np.where(P[:, 1] < -.34, .40, np.where(P[:, 1] < -.08, .12 if not dl else -.35, -.45 if dl else -.28)))], 1)); V_, F_, UV = [], [], []; n0 = 0
        if typ == 'loki':
            for i in range(int(330 * ile)):
                f = np.arccos(1 - rs.rand() * 1.05); a = rs.rand() * 6.283; D = V(np.cos(a) * np.sin(f), np.sin(a) * np.sin(f), np.cos(f)); p = D / (np.abs(D) ** 3.) .sum() ** (1 / 3.) * V(A_, B_, C_) * 1.04
                if p[1] < -.34 and p[2] < .44: continue
                n = nrm(D); e1 = nrm(np.cross(n, V(.3, .2, 1))); e2 = np.cross(n, e1); t = np.linspace(0, 1, 16); R = rs.uniform(.045, .075); w = t * 8 + rs.rand() * 6; P = p + n * (.03 + .13 * t)[:, None] + R * np.cos(w)[:, None] * e1 + R * np.sin(w)[:, None] * e2; v = rura_v(P, .024 * np.interp(t, [0, .8, 1], [1, 1, .3]), 6); V_.append(v); F_ += [tuple(n0 + j for j in f) for f in siec(16, 6, zv=True)]; n0 += len(v); UV.append(np.stack([np.tile(np.arange(6) / 6, 16) * .3 + rs.rand(), np.repeat(t, 6) + rs.rand() * 9], 1))
        else:
            def pas(P, r, spl=.45):
                nonlocal n0; P = krzywa(np.array(P, float), 14); t = np.linspace(0, 1, 14); v = rura_v(P, r * np.interp(t, [0, .2, .6, 1], [.6, 1, .85, .05]), 6, spl); V_.append(v); F_.extend(tuple(n0 + i for i in f) for f in siec(14, 6, zv=True)); n0 += len(v); UV.append(np.stack([np.tile(np.arange(6) / 6, 14) * .4 + rs.rand(), np.repeat(t, 6) + rs.rand() * 9], 1))
            for j in range(int(360 * ile)):   # od czubka promieniście w dół
                a = rs.rand() * 2 * pi; sa = np.sin(a); R_ = V(*[float(q[0]) for q in sup(np.array([a]), 3.1)], 0) * V(A_ * 1.07, B_ * 1.10, 0); przod = sa < -.45; kon = rs.uniform(.19, .33) if przod else ((-.50 if dl else (.02 if sa < .30 else -.22)) + rs.uniform(-.09, .09)); s0 = V(-np.sin(a), np.cos(a), 0) * rs.uniform(-.10, .10) + V(.12 if przod else .02, 0, 0); odst = 1.02 + rs.uniform(0, .10); h = .66 + rs.uniform(0, .09); pas([R_ * rs.uniform(0, .3) + V(-.05, .12, h), R_ * .68 + s0 * .3 + V(0, 0, h + .015), R_ * 1.0 + s0 * .6 + V(0, 0, .50), R_ * odst + s0 + V(0, 0, (.50 + kon) / 2), R_ * (odst + (.03 if not dl else -.02)) + s0 * 1.5 + V(0, 0, kon)], rs.uniform(.028, .046))
            if not dl:
                for j in range(int(150 * ile)):   # zaczesana, lekko nastroszona góra
                    x0, y0 = rs.uniform(-.55, .45), rs.uniform(-.45, .40); h = rs.uniform(.08, .20); pas([(x0 - .16, y0 + .16, .66), (x0 - .06, y0 + .04, .72 + h * .7), (x0 + .10, y0 - .10, .74 + h), (x0 + .28, y0 - .20, .70 + h * .9)], rs.uniform(.03, .05))
            if typ == 'kogut': [pas([(x, y, .68), (x + .04, y, .95), (x + .14 * q, y - .03, 1.14), (x + .30 * q, y - .10, 1.16)], .050, .6) for x, y, q in ((-.14, .05, 1.), (-.08, .10, 1.2), (-.18, .12, .7), (-.11, .0, 1.4), (-.05, .05, .9))]
        siatka('wlosy', np.concatenate(V_), F_, m, uv=np.concatenate(UV), rodzic=g)
def ollie3(loc=(0, 0, 0), rot=0., pochyl=0., poza=((0, 0), (0, 0)), **t):
    """Ollie: żółta koszulka z czerwonym „!”, dżinsowe spodenki, czerwone buty, kogucik, plaster"""
    L = Ludek(loc, rot, 'a', 1., pochyl); L.tors('#f2b01e', '#d8392c'); L.nogi('#4a6fa8', '#d8392c', poza); g = L.g; cz = mat('#cf3226', .8); bryla('zn', .27, .012, .27, cz, g, (0, -.312, 2.02), e=2., k=16); tekst('!', .50, mat('#fff6e4', .8), g, (0, -.328, 2.01), gr=.003, faz=.001); L.fryz('#4a2814', 'kogut', 4); L.twarz(**t); Q = np.array(S(.40, -.20, .010)); p = pusty('pla', L.gl, tuple(Q)); p.rotation_euler = (0, .45, .25); bryla('pl', .100, .010, .038, mat('#dca070', .8), p, e=5, k=8); bryla('p2', .036, .013, .034, mat('#f3d6b8', .8), p, e=5, k=6); return L
