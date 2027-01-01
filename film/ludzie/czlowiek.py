"""Postać: ciało, twarz z mimiką, oczy, dłonie, ubrania skrojone z ciała. API zgodne z dawnym obsada.Postac (glowa, reka, D, gl)."""
from skora import *
import scipy.sparse as sp
class DlonP:
    """uchwyt dłoni: układ palce +Y, grzbiet +Z, kciuk po stronie +X·strona"""
    def __init__(s, st): s.st = st; s.Rm = np.eye(3); s.nadg = V(0, 0, 0)
    def punkt(s, q): return s.Rm.T @ np.array(q, float) + s.nadg
class Gl: pass
EK = dict(otw='mouth-open', part='mouth-parling', retr='mouth-retraction', purs='mouth-pursing', prot='mouth-protusion', smi='mouth-corner-puller', elev='mouth-elevation', depr='mouth-depression', comp='mouth-compression', upr='mouth-upward-retraction', platy='neck-platysma', nosu='nose-compression')
class Czlowiek:
    def __init__(s, n, ksz, sk, rodzic=None, glowa=1.35, skala=1., oko=1., teczowka='#5f8f5a', tex=None, N=int(os.environ.get('NT', 2048)), nos_el=.5, zeby='#d9c9a0', sub=2, brak=(), bial='#efe6da', rzesy=None):
        s.n = n; C = s.C = Cialo(ksz, skala, glowa); d = C.d; F, FT = C.sciany(); s.F0, s.FT0 = F, FT; s.g = pusty(n, rodzic); v = C.v; s.lup = np.ones(len(v))
        if getattr(s, 'LUPA', None):   # oczy powiększone jak za grubymi szkłami: rozepchnięcie okolicy oka od jego środka
            m_, zas = s.LUPA; e_ = v[C.g('helper-l-eye')]; c_ = (e_.max(0) + e_.min(0)) / 2; r_ = np.ptp(e_[:, 0]) / 2
            for q_ in (1, -1):
                c1 = c_ * V(q_, 1, 1); d_ = v - c1; k_ = np.hypot(d_[:, 0], d_[:, 2]) / (r_ * zas); f_ = np.where((d_[:, 1] < r_ * 1.6) & (C.gm > .9), 1 + (m_ - 1) * np.clip(1 - k_ ** 2, 0, 1) ** 1.3, 1.); ok_ = np.zeros(len(v), bool); ok_[C.g('helper-l-eye' if q_ > 0 else 'helper-r-eye')] = True; f_[ok_] = 1 + (m_ - 1) * .93; v[:] = c1 + d_ * f_[:, None]; s.lup = np.maximum(s.lup, f_)
        eL = v[C.g('helper-l-eye')]; C.oko = (eL.max(0) + eL.min(0)) / 2; s.r_o = np.ptp(eL[:, 0]) / 2; b = v[C.g('body')]; gm = C.gm[C.g('body')] > .9; hb = b[gm]; C.ucho = np.abs(hb[:, 0]).max(); hu = hb[hb[:, 0] > C.ucho * .90]; s.ucho = V(C.ucho * .93, hu[:, 1].mean(), hu[:, 2].mean()) * .90; top = hb[:, 2].max(); prz = hb[np.abs(hb[:, 2] - C.oko[2] - .03) < .02][:, 1]; s.hc = V(0, (prz.min() + prz.max()) / 2, C.oko[2] - .012); s.R = (prz.max() - prz.min()) / 2 * .98
        wm = np.zeros(len(v)); 
        for q in ('mouth/mouth-lowerlip-volume-incr', 'mouth/mouth-upperlip-volume-incr'): i, dv = cel(q); m = np.linalg.norm(dv, axis=1); wm[i] = np.maximum(wm[i], np.clip(m / m.max() * 1.8, 0, 1))
        C.warga = wm; no = normalne(v, F); s.no = no; pz = np.zeros(len(v))
        for z in 'LR':
            for i in range(1, 6):
                b_ = f'finger{i}-3.{z}'; a, e = C.jo[b_], C.ko[b_]; L = np.linalg.norm(e - a); u = (e - a) / L; w = C.W[:, C.kn.index(b_)]; t = (v - a) @ u / L; dn = s.grz(z, i); q = (w > .85) & (t > .42) & (no @ dn > .62); pz[q] = 1; sr = v[q].mean(0) if q.any() else a + u * L * .8; C.__dict__.setdefault('paz_', []).append((a, u, L, dn, np.cross(u, dn), np.ptp((v[w > .85] - a) @ np.cross(u, dn)) / 2, ((v[w > .85] - a) @ u).max()))
        C.pazn = pz
        if not os.path.exists(f'{TU}/tex/{n}_kol.png') or os.environ.get('SKORA') in ('1', n): rob(C, n, sk, N)
        s.vf = v.copy(); s.E = {}
        def E(k, *L):
            i, w = [], []
            for q in L: a, b_ = cel('expr/' + q); i.append(a); w.append(b_ * (1 + (glowa - 1) * C.gm[a])[:, None] * skala * s.lup[a][:, None])
            s.E[k] = (np.concatenate(i), np.concatenate(w))
        for k, q in EK.items(): E(k, q)
        for z, p in (('L', 'left'), ('P', 'right')):
            for k, q in (('zam', 'eye-{}-closure'), ('sz', 'eye-{}-opened-up'), ('sq', 'eye-{}-slit'), ('bu', 'eyebrows-{}-up'), ('bd', 'eyebrows-{}-down'), ('bi', 'eyebrows-{}-inner-up'), ('be', 'eyebrows-{}-extern-up'), ('ne', 'nose-{}-elevation')): E(k + z, q.format(p))
        s.mat = m_skoraT(n); s.zakr = np.zeros(len(v), bool); s.ub = []; s.pin = []; s.sub = sub
        s.gw = pusty(n + '_gw', s.g); s.gl = Gl(); s.gl.g = pusty(n + '_gl', s.gw); s.gl.g.scale = (s.R,) * 3; s.gl.R = s.R; bv = BVHTree.FromPolygons(v.tolist(), F.tolist()); s.bvh = bv
        def ksz_(q):
            o = []
            for x in np.atleast_2d(q): h = bv.ray_cast(Vector(s.hc + nrm(x) * .6), Vector(-nrm(x))); o.append((np.array(h[0]) - s.hc) / s.R if h[0] else nrm(x))
            return np.array(o)
        s.gl.ksztalt = ksz_; s.D = {'p': DlonP(1), 'l': DlonP(-1)}; s.st = dict(usta={}, gl=(0, 0, 0), T=V(0, 0, 0), rece={}, kreg=(0, 0, 0)); s.nogi_ = None; s.oczy_(teczowka, oko, bial); s.zeby_(zeby, brak); s.cialo = None
    # ---- geometria pomocnicza
    def grz(s, z, i):
        """kierunek grzbietu palca i w spoczynku"""
        C = s.C; a, b, c = C.jo[f'finger2-1.{z}'], C.jo[f'finger5-1.{z}'], C.jo[f'wrist.{z}']; n = nrm(np.cross(a - c, b - c)); n = n if n[2] > 0 else -n
        d = nrm(C.ko[f'finger{i}-3.{z}'] - C.jo[f'finger{i}-3.{z}'])
        if i == 1: n = nrm(nrm(a - b) * .9 + n * .75 )
        return nrm(n - (n @ d) * d)
    def oczy_(s, kol, sk, bial):
        """gałka: rogówka z tęczówką w głębi, żyłki, mokry połysk"""
        r = s.r_o * 1.0; s.ok = []; m = M('oko'); c = m.w('TexCoord'); sx = m.w('SeparateXYZ'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (1 / r,) * 3; m.t.links.new(c.outputs['Object'], mp.inputs[0]); m.t.links.new(mp.outputs[0], sx.inputs[0]); x, y, z = sx.outputs; q = m.math('SQRT', m.math('ADD', m.math('MULTIPLY', x, x), m.math('MULTIPLY', z, z))); przod = m.math('LESS_THAN', y, 0.)
        ka = m.w('Math'); ka.operation = 'ARCTAN2'; m.t.links.new(z, ka.inputs[0]); m.t.links.new(x, ka.inputs[1]); cb = m.w('CombineXYZ'); m.t.links.new(m.math('MULTIPLY', ka.outputs[0], 5.), cb.inputs[0]); m.t.links.new(m.math('MULTIPLY', q, 1.6), cb.inputs[1]); wl = m.w('TexNoise'); wl.inputs['Scale'].default_value = 3.2; wl.inputs['Detail'].default_value = 4; m.t.links.new(cb.outputs[0], wl.inputs[0])
        a = np.array(hexk(kol)[:3]); h = lambda f: tuple(np.clip(a * f, 0, 1)) + (1,); te = m.mix(m.rampa(wl.outputs[0], (.35, (0, 0, 0, 1)), (.68, (1, 1, 1, 1))), h(.45), h(1.9)); te = m.mix(m.rampa(q, (.20, (1, 1, 1, 1)), (.34, (0, 0, 0, 1))), te, tuple(np.clip(a * .9 + V(.10, .055, .01), 0, 1)) + (1,)); IR = .50; te = m.mix(m.rampa(q, (IR - .11, (0, 0, 0, 1)), (IR - .005, (1, 1, 1, 1))), te, h(.10)); te = m.mix(m.rampa(q, (.205, (1, 1, 1, 1)), (.232, (0, 0, 0, 1))), te, (.002, .002, .003, 1))
        zy = m.szum(9, 4, dist=1.6); mp2 = m.w('Mapping'); mp2.inputs['Scale'].default_value = (.25 / r, .25 / r, .8 / r); m.t.links.new(c.outputs['Object'], mp2.inputs[0]); m.t.links.new(mp2.outputs[0], zy.inputs['Vector']); zl = m.math('MULTIPLY', m.rampa(zy.outputs[0], (.470, (0, 0, 0, 1)), (.497, (1, 1, 1, 1)), (.524, (0, 0, 0, 1))), m.rampa(q, (.55, (0, 0, 0, 1)), (.95, (1, 1, 1, 1)))); bi = m.mix(m.math('MULTIPLY', zl, .5), hexk(bial), (.42, .05, .04, 1)); bi = m.mix(m.rampa(q, (.55, (0, 0, 0, 1)), (1., (.45, .45, .45, 1))), bi, hexk('#d98f80'))
        k = m.mix(m.math('MULTIPLY', m.rampa(q, (IR - .012, (1, 1, 1, 1)), (IR + .035, (0, 0, 0, 1))), przod), bi, te); pq = m.pb(kol=k, szor=.22, sss=.03, ssss=.002, lak=1., lakr=.012, spec=.12); bl = lambda x0, z0, r0, r1: m.rampa(m.math('SQRT', m.math('ADD', m.math('POWER', m.math('SUBTRACT', x, x0), 2.), m.math('POWER', m.math('SUBTRACT', z, z0), 2.))), (r0, (1, 1, 1, 1)), (r1, (0, 0, 0, 1))); em = m.math('MULTIPLY', m.math('ADD', bl(-.17, .20, .062, .082), m.math('MULTIPLY', bl(.16, -.17, .02, .06), .16)), przod); pq.inputs['Emission Color'].default_value = (1, .98, .94, 1); m.t.links.new(m.math('MULTIPLY', em, 1.7), pq.inputs['Emission Strength'])
        for z_ in (-1, 1):
            c0 = V(z_ * s.C.oko[0], s.C.oko[1], s.C.oko[2]) - s.hc; e = pusty('oko', s.gw, c0); o = kula('galka', r * sk, m.m, e, seg=64); v_ = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v_); v_ = v_.reshape(-1, 3); qq = np.hypot(v_[:, 0], v_[:, 2]) / r; v_[:, 1] -= (v_[:, 1] < 0) * r * .10 * np.clip(1 - (qq / .56) ** 2, 0, 1); ustaw(o, v_); s.ok.append(e); kula('kacik', r * .985, m_zwykly('#c4847a', .3, lak=.8), s.gw, c0 + V(0, r * .16, 0), (1.16, .93, .72), 32)
    def zeby_(s, kol, brak):
        C = s.C; U = C.v[C.g('helper-upper-teeth')]; D_ = C.v[C.g('helper-lower-teeth')]; mz = M('zab'); n = mz.szum(60, 3); mz.pb(kol=mz.mix(mz.rampa(n, (.3, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))), hexk(kol), '#b99f6a'), szor=.22, sss=.1, ssss=.002, lak=.7); dz = m_zwykly('#a84848', .3, lak=.6); s.zebo = []
        for q, A, sg in (('g', U, 1), ('d', D_, -1)):
            w = np.abs(A[:, 0]).max() * .93; yf = A[:, 1].min() + .0010; yb = A[:, 1].max(); ze = A[:, 2].min() if sg > 0 else A[:, 2].max(); N = 12; g = pusty('zeby_' + q, s.gw); s.zebo.append(g); szer = [1.0, .8, .9, .85, .95, 1.1]; szer = np.array(szer) / sum(szer); x = 0; hz = .0098 * s.R / .11
            ta = np.linspace(0, pi / 2 * .98, 200); cx = np.stack([w * np.sin(ta), yb + (yf - yb) * np.cos(ta) ** .8], 1); Lc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cx, axis=0), axis=1))]; Lc *= 1 / Lc[-1]; dlug = np.linalg.norm(np.diff(cx, axis=0), axis=1).sum()
            for i in range(6):
                for z in (-1, 1):
                    if (q, z * (i + 1)) in brak: continue
                    ss = x + szer[i] / 2; px, py = np.interp(ss, Lc, cx[:, 0]), np.interp(ss, Lc, cx[:, 1]); p2 = np.array([np.interp(min(1, ss + .04), Lc, cx[:, j]) - np.interp(max(0, ss - .04), Lc, cx[:, j]) for j in (0, 1)]); an = math.atan2(p2[1], p2[0]); dl = dlug * szer[i]; h = hz * (1.12 if i in (0, 2) else 1.) * (1 if sg > 0 else .86); o = kula('z', 1, mz.m, g, V(z * px, py, ze + sg * h * .55 + .0006 * hsh(i * 7 + z)) - s.hc, (1, 1, 1), 16, (0, 0, z * an)); v_ = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v_); v_ = v_.reshape(-1, 3); v_ = np.sign(v_) * np.abs(v_) ** .5 * V(dl * .50, .0034, h * .70); ustaw(o, v_)
                x += szer[i]
            t = np.linspace(-1, 1, 40) * pi / 2 * .98; rura('dziaslo', np.stack([w * np.sin(t), yb + (yf - yb) * np.cos(t) ** .8 + .0010, np.full(40, ze + sg * hz * 1.25)], 1) - s.hc, .0058 * s.R / .11, dz, 12, sy=1.2, rodzic=g)
        F, FT = C.sciany('helper-tongue'); m = M('jez'); n = m.szum(400, 2); m.pb(kol=hexk('#b04a50'), szor=.32, sss=.2, ssss=.004, lak=.5, norm=m.bump(n, .3, .0008)); s.jez = obiekt('jezyk', C.v, F, None, None, m.m, s.g, 2)[0]; s.gard = kula('gardlo', 1, m_zwykly('#5a1a1c', .6), s.gw, V(0, 0, 0), (1, 1, 1), 24); mo = (U.mean(0) + D_.mean(0)) / 2 - s.hc; s.gard.location = mo + V(0, .055, 0); s.gard.scale = (.034, .02, .036)
    # ---- ubrania
    def pole(s, f, F, FT, v):
        """przycięcie siatki do f > 0 z równym brzegiem"""
        q = f[F] > 0; k = q.any(1); F, FT = F[k], FT[k]; u = np.unique(F); out = u[f[u] <= 0]; E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = np.concatenate([E, E[:, ::-1]]); E = E[(f[E[:, 0]] <= 0) & (f[E[:, 1]] > 0)]; t = f[E[:, 1]] / (f[E[:, 1]] - f[E[:, 0]]); A = np.zeros((len(v), 3)); B = np.zeros(len(v)); np.add.at(A, E[:, 0], v[E[:, 1]] + (v[E[:, 0]] - v[E[:, 1]]) * t[:, None]); np.add.at(B, E[:, 0], 1); v = v.copy(); h = B > 0; v[h] = A[h] / B[h][:, None]
        dobre = np.ones(len(v), bool); dobre[out] = B[out] > 0; k = dobre[F].all(1); return F[k], FT[k], v
    def ubranie(s, n, f, od, mat, gladz=8, luz=0., faldy=.0025, sk_uv=1., grub=.003, zakryj=.018, wisi=0, f_z=None, rozm=(0, 0), brzeg=.0):
        """f(p, C) > 0 = tu jest materiał. od = odstęp od ciała."""
        C = s.C; v0 = C.v; fv = f(v0, C); F, FT, v = s.pole(fv, s.F0, s.FT0, v0); nv = len(v); v = s.gladki_brzeg(v, F); no = normalne(v, F); u = np.unique(F); E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = np.unique(np.sort(E, 1), axis=0); E = E[E[:, 0] != E[:, 1]]; A = sp.coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(nv, nv)).tocsr(); dg = np.maximum(1, np.asarray(A.sum(1)).ravel()); br = s.brzeg(F, nv); od_ = od(v0, C) if callable(od) else np.full(nv, od); p = v + no * od_[:, None]
        for _ in range(gladz): q = (A @ p) / dg[:, None]; w = np.where(br, .0, .6)[:, None]; p = p + (q - p) * w; dd = ((p - v) * no).sum(1); p += no * np.maximum(0, od_ * .8 - dd)[:, None]
        if wisi:  # materiał zwisa: od biustu/brzucha w dół nie wraca do talii
            tl = np.nonzero((C_sum(C, C.W, [b for b in C.B if 'arm' in b or 'shoulder' in b]) < .35) & np.isin(np.arange(nv), u))[0]; cy = p[tl, 1].mean(); r = np.hypot(p[tl, 0], p[tl, 1] - cy); th = np.arctan2(p[tl, 0], -(p[tl, 1] - cy)); bn = 36; tb = ((th + pi) / 2 / pi * bn).astype(int) % bn; o_ = np.argsort(-p[tl, 2]); mx = np.zeros(bn); nr = r.copy()
            for i in o_:
                if p[tl[i], 2] > -.13: continue
                k = tb[i]; q = max(mx[k], .97 * max(mx[k - 1], mx[(k + 1) % bn])); nr[i] = max(r[i], q * wisi); mx[k] = max(mx[k], r[i])
            p[tl, 0] = nr * np.sin(th); p[tl, 1] = cy - nr * np.cos(th)
            for _ in range(10): q = (A @ p) / dg[:, None]; w = np.zeros(nv); w[tl] = np.where(br[tl], 0, .6); p = p + (q - p) * w[:, None]
        # zagęszczenie liniowe + wagi
        W = C.W; F2, FT2, p2, T2, W2, par = zagesc(F, FT, p, C.d['T'], W); n2 = normalne(p2, F2); S = Szum3(len(s.ub) + 5)
        if faldy: h = S(p2 * V(1, 1, .55), 26, 2) * 1.6; h = np.abs(h) ** .8 * np.sign(h); br2 = s.brzeg(F2, len(p2)); p2 = p2 + n2 * (faldy * (h + .5) * np.where(br2, .3, 1))[:, None]
        uv = s.uvub(p2, F2, W2, sk_uv); m = bpy.data.meshes.new(n); uu = np.unique(F2); mp = -np.ones(len(p2), int); mp[uu] = np.arange(len(uu)); m.from_pydata(p2[uu].tolist(), [], [tuple(dict.fromkeys(q)) for q in mp[F2].tolist()]); ul = m.uv_layers.new(name='UV'); L = []
        for q, t in zip(F2.tolist(), uv.tolist()):
            sn = {}; [sn.setdefault(a, b) for a, b in zip(q, t)]; L += list(sn.values())
        ul.data.foreach_set('uv', np.array(L).ravel()); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); at = m.attributes.new('spocz', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', (p2[uu] * sk_uv).astype('f').ravel()); m.update(); o = bpy.data.objects.new(s.n + '_' + n, m); bpy.context.collection.objects.link(o); m.materials.append(mat); o.parent = s.g
        q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = grub; q.offset = 1.; q.use_rim = True; q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1
        A2 = sasiad(mp[F2], len(uu)); s.ub.append(dict(o=o, v=p2[uu], W=W2[uu], A=A2, br=s.brzeg(mp[F2], len(uu)), od=od)); C_ = C.v; s.zakr |= (f(C_, C) - (f_z or (lambda p, C: 0))(C_, C)) > zakryj; return s.ub[-1]
    def gladki_brzeg(s, v, F, ile=14):
        E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = E[E[:, 0] != E[:, 1]]; E = np.sort(E, 1); u, c = np.unique(E, axis=0, return_counts=True); u = u[c == 1]; n = len(v); A = sp.coo_matrix((np.ones(2 * len(u)), (np.r_[u[:, 0], u[:, 1]], np.r_[u[:, 1], u[:, 0]])), shape=(n, n)).tocsr(); d = np.asarray(A.sum(1)).ravel(); q = np.nonzero(d == 2)[0]; v = v.copy()
        for _ in range(ile):
            for k in (.5, -.47): v[q] += k * ((A @ v)[q] / 2 - v[q])
            for i in q:  # zostań na ciele
                h = s.bvh.find_nearest(Vector(v[i])); v[i] = h[0]
        return v
    def brzeg(s, F, n):
        E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = E[E[:, 0] != E[:, 1]]; E = np.sort(E, 1); u, c = np.unique(E, axis=0, return_counts=True); r = np.zeros(n, bool); r[u[c == 1].ravel()] = True; return r
    def uvub(s, p, F, W, sk):
        """UV w metrach: tułów walcowo, rękawy wzdłuż ręki, nogawki wzdłuż nogi"""
        C = s.C; out = np.zeros((len(F), 4, 2)); ws = {}; c = p[F].mean(1)
        for z in 'LR': ws['r' + z] = C_sum(C, W, [b for b in C.B if b.endswith('.' + z) and ('arm' in b or 'wrist' in b)]); ws['n' + z] = C_sum(C, W, [b for b in C.B if b.endswith('.' + z) and 'leg' in b])
        typ = np.zeros(len(F), int); K = ['rL', 'rR', 'nL', 'nR']
        for i, k in enumerate(K): typ[(ws[k][F].mean(1) > .5) if k[0] == 'n' else ((ws[k][F].mean(1) > .02) & (np.abs(c[:, 0]) > C.jo['upperarm01.L'][0] * .93 + .10 * np.clip(-(c[:, 2] + .16), 0, .2)))] = i + 1
        ang = np.arctan2(p[:, 0], -(p[:, 1] - .0)); r = .16
        for t in range(5):
            q = typ == t
            if not q.any(): continue
            if t == 0: a = np.arctan2(p[F[q]][..., 0], -p[F[q]][..., 1]); r_ = .165; vv = p[F[q]][..., 2]
            else:
                k = K[t - 1]; z = k[1]; a0, a1 = (C.jo[f'upperarm01.{z}'], C.jo[f'lowerarm01.{z}']) if k[0] == 'r' else (C.jo[f'upperleg01.{z}'], C.jo[f'lowerleg01.{z}']); a2 = C.jo[f'wrist.{z}'] if k[0] == 'r' else C.jo[f'foot.{z}']; P = p[F[q]]; d1, d2 = nrm(a1 - a0), nrm(a2 - a1); e = (c[q] - a1) @ nrm(d1 + d2) > 0; d = np.where(e[:, None], d2, d1)[:, None]; o_ = a1; h = P - o_; al = (h * d).sum(-1); pe = h - al[..., None] * d; b1 = nrm(np.cross(d, V(0, 1, 0))); b2 = np.cross(d, b1); a = np.arctan2((pe * b1).sum(-1), (pe * b2).sum(-1)); r_ = .055 if k[0] == 'r' else .08; vv = -al
            a = np.where(a - a[:, :1] > pi, a - 2 * pi, np.where(a - a[:, :1] < -pi, a + 2 * pi, a)); out[q] = np.stack([a * r_, vv], -1) * sk
        return out
    def przypnij(s, n, v, F, mat, uv=None, sub=1, grub=0, bl=8, kosci=None, cal=False, W=None):
        """dowolna siatka zbudowana na ciele w spoczynku (kołnierz, guziki, szelki); wagi z najbliższych wierzchołków"""
        from scipy.spatial import cKDTree
        u = np.unique(s.F0); k = cKDTree(s.C.v[u]); v = np.asarray(v, float); d, i = k.query(v, bl); w = 1 / np.maximum(d, 1e-4) ** 2; w /= w.sum(1, keepdims=True); W = (s.C.W[u][i] * w[..., None]).sum(1) if W is None else W
        if cal: W[:] = W.mean(0)
        if kosci: W[:] = 0; W[:, [s.C.kn.index(b) for b in kosci]] = 1 / len(kosci)
        o = siatka(s.n + '_' + n, v, F, mat, uv=uv, rodzic=s.g, sub=0)
        if grub: q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = grub; q.offset = 1
        if sub: q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub
        s.pin.append(dict(o=o, v=v, W=W)); return o
    def promien(s, p, d, od=0., bvh=None):
        """punkt na powierzchni ciała/ubrania trafiony z zewnątrz w kierunku d"""
        h = (bvh or s.bvh).ray_cast(Vector(np.array(p, float)), Vector(nrm(np.array(d, float)))); return (np.array(h[0]) + np.array(h[1]) * od, np.array(h[1])) if h[0] else (None, None)
    def drzewo(s, u): m = u['o'].data; F = [tuple(p.vertices) for p in m.polygons]; return BVHTree.FromPolygons((u['v']).tolist(), F)
    def petla(s, u, filtr):
        """brzeg ubrania uporządkowany kątem wokół środka"""
        F = np.array([tuple(p.vertices) if len(p.vertices) == 4 else tuple(p.vertices) + (p.vertices[2],) for p in u['o'].data.polygons]); E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]), 1); E = E[E[:, 0] != E[:, 1]]; q, c = np.unique(E, axis=0, return_counts=True); q = q[c == 1]; q = q[filtr(u['v'][q].mean(1))]; sa = {}; [(sa.setdefault(a, []).append(b), sa.setdefault(b, []).append(a)) for a, b in q.tolist()]; st = q[0][0]; P = [st]; po = None; w = st
        while True:
            nx = [x for x in sa[w] if x != po]; po = w
            if not nx or nx[0] == st: break
            w = nx[0]; P.append(w)
            if len(P) > 5000: break
        return u['v'][P]
    def kolnierz(s, n, u, P, szer, mat, od=.004, wst=.010, stop=.0):
        """wykładany kołnierz wzdłuż linii P (otwarta lub zamknięta), szer(t) = szerokość"""
        L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t_ = np.linspace(0, L_[-1], 90); P = np.stack([np.interp(t_, L_, P[:, i]) for i in range(3)], 1)
        for _ in range(12): P[1:-1] = P[1:-1] * .4 + .3 * (P[:-2] + P[2:])
        b = s.drzewo(u); m = len(P); T = nrm(np.gradient(P, axis=0)); R = []; c = P.mean(0); 
        for i, (p, t) in enumerate(zip(P, T)):
            h = b.find_nearest(Vector(p)); no = np.array(h[1]); 
            if no @ (p - c - V(0, 0, -.05)) < 0: no = -no
            d = nrm(np.cross(t, no)); d = d if d @ (p - c) + (-d[2]) * .02 > 0 else -d; w = szer(i / (m - 1)); r = [p - no * .001 - d * .002, p + no * .003 + V(0, 0, wst * .6) - d * .001, p + no * (od + .004) + V(0, 0, wst) * .9 + d * .003]
            for k in np.linspace(.18, 1, 6): x = p + d * w * k; h = b.find_nearest(Vector(x)); y = np.array(h[0]); ny = np.array(h[1]); ny = ny if ny @ no > 0 else -ny; r.append(y + ny * (od + .004 * (1 - k) + .0015 * math.sin(i * .35)))
            R.append(r)
        R = np.array(R); 
        for _ in range(8): R[1:-1] = R[1:-1] * .5 + .25 * (R[:-2] + R[2:])
        nr = R.shape[1]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uv = np.stack([np.repeat(L[:, None], nr, 1), np.tile(np.linspace(0, .07, nr), (m, 1))], -1).reshape(-1, 2) * getattr(s, 'uvk', 1.); return s.przypnij(n, R.reshape(-1, 3), siec(m, nr), mat, uv=uv, sub=1, grub=.0022)
    def lamowka(s, n, u, P, r, mat, zam=True, od=.002, gl=10, m=110):
        L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t_ = np.linspace(0, L_[-1], m); P = np.stack([np.interp(t_, L_, P[:, i]) for i in range(3)], 1)
        for _ in range(gl): P[1:-1] = P[1:-1] * .4 + .3 * (P[:-2] + P[2:])
        b = s.drzewo(u); h = [b.find_nearest(Vector(p)) for p in P]; no = np.array([np.array(q[1]) for q in h]); P = P + no * od; v = rura_v(P, r, 10, 1.); m = len(P); return s.przypnij(n, v, siec(m, 10, zv=True), mat, uv=np.stack([np.tile(np.arange(10) / 10 * .04, (m, 1)), np.tile(t_[:, None], (1, 10))], -1).reshape(-1, 2), sub=1)
    def wlosyT(s, n, K_, r, mat, zwez=.3):
        """włosy na twarzy (brwi, wąsy): w układzie głowy, jadą z mimiką"""
        from scipy.spatial import cKDTree
        K_ = np.asarray(K_, float); u = np.unique(s.F0); d, i = cKDTree(s.C.v[u]).query(K_[:, 0], 4); w = 1 / np.maximum(d, 1e-4); w /= w.sum(1, keepdims=True); o = wlosy(s.n + '_' + n, K_ - s.hc, r, mat, s.gw, zwez); s.wl = getattr(s, 'wl', []) + [dict(o=o, K=K_ - s.hc, i=u[i], w=w)]
    def skoraP(s, x, z):
        """punkt twarzy nad (x, z)"""
        h = s.bvh.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0))); return np.array(h[0]), np.array(h[1])
    def brwi(s, kol, n=420, dl=.012, wys=.98, szer=(.22, 1.75), gr=.10, luk=.16, r=.00022, zak=.0, sied=5):
        rs = np.random.RandomState(sied); e = s.C.oko; q = e[0]; L = []
        for z in (-1, 1):
            for i in range(n):
                t = rs.rand(); wj = min(1, t / .22)
                if rs.rand() > .25 + .75 * wj: t += .2 * rs.rand()
                t -= .10 * rs.rand() ** 3 * (t < .15); x = lerp(*szer, t); h = wys + luk * math.sin(t * pi * .8) - .25 * max(0, t - .7) + rs.randn() * gr * (1.05 - .65 * t); p, no = s.skoraP(z * x * q, e[2] + h * q); u = nrm(V(z * (.30 + 1.0 * t), 0, .95 - 1.35 * t) + rs.randn(3) * .16); u = nrm(u - (u @ no) * no); l = dl * (.6 + .7 * rs.rand()) * (.55 + .45 * min(1, max(0, t) / .2)); L.append([p - no * .0006, p + u * l * .4 + no * l * .22, p + u * l * .8 + no * l * .26, p + u * l + no * l * (.16 - zak) + V(z * .1, 0, -.12) * l])
        s.wlosyT('brwi', L, r, m_wlos(kol))
    def rzesy(s, kol='#1a1210', dl=1.):
        for k in ('helper-l-eyelashes-1', 'helper-l-eyelashes-2', 'helper-r-eyelashes-1', 'helper-r-eyelashes-2'):
            F, _ = s.C.sciany(k); v = s.C.v
            if v[F][..., 2].mean() < s.C.oko[2]: continue
            c = V(s.C.oko[0] * (1 if '-l-' in k else -1), *s.C.oko[1:]); D = np.linalg.norm(v[F] - c, axis=2); L = []; I = []
            for f, d in zip(F, D):
                a = np.argsort(d)[:2]; a = sorted(a); 
                if (a[1] - a[0]) == 2: continue
                i, j = a if a[1] - a[0] == 1 else (a[1], a[0]); g_ = (v[f[(j + 1) % 4]] + v[f[(i - 1) % 4]] - v[f[i]] - v[f[j]]); r_ = (v[f[i]] + v[f[j]]) / 2 - c
                if nrm(g_) @ nrm(r_) < .35: continue
                I.append((f[i], f[j], f[(j + 1) % 4], f[(i - 1) % 4]))
            s.rz = getattr(s, 'rz', []); I = np.array(I); n = 5; t = (np.arange(n) + .5) / n; B = np.repeat(I, n, 0); T = np.tile(t, len(I))[:, None]; f = lambda v, B=B, T=T: (lambda a, b: np.stack([a, a + (b - a) * .55 * dl, a + (b - a) * dl], 1))(v[B[:, 0]] * (1 - T) + v[B[:, 1]] * T, v[B[:, 3]] * (1 - T) + v[B[:, 2]] * T); o = wlosy('rzesy', f(v) - s.hc, .00022, m_wlos(kol), s.gw, .4); s.rz.append((o, f))
    def gotowe(s):
        """ciało bez części zakrytych ubraniem"""
        z = s.zakr; q = ~z[s.F0].all(1); F, FT = s.F0[q], s.FT0[q]; s.cialo, s.uz = obiekt(s.n + '_cialo', s.C.v, F, FT, s.C.d['T'], s.mat, s.g, s.sub); s.odswiez(); return s
    # ---- nogi
    def nogi(s, p=(-.115, 0, 0), l=(.115, 0, 0), wys=1.50, ap=0., al=0.):
        """stopy na ziemi: (x, y, wysokość nad ziemią); wys = wysokość podstawy szyi; ap/al = pochylenie stopy"""
        C = s.C; kost = C.jo['foot.L'][2] - C.v[C.g('body')][:, 2].min() + .022
        def f(R):
            G0 = C.poza({k: R[k] for k in ('spine03', 'spine02', 'spine01') if k in R})
            for z, q, a in (('R', p, ap), ('L', l, al)):
                sg = 1 if z == 'L' else -1; h, k, o = C.jo[f'upperleg01.{z}'], C.jo[f'lowerleg01.{z}'], C.jo[f'foot.{z}']; A = V(q[0], q[1] + .02, q[2] - wys + kost); a1, a2 = np.linalg.norm(k - h), np.linalg.norm(o - k); K, A2 = lokiec(h, A, a1, a2, (sg * .22, -1, .1)); ur, fr = nrm(k - h), nrm(o - k); ut, ft = nrm(K - h), nrm(A2 - K); fw = V(sg * .15, -1, 0); F_ = lambda a: np.stack([a, (n := nrm(np.cross(a, fw))), np.cross(a, n)], 1); Ru = F_(ut) @ F_(ur).T; Rl = F_(ft) @ F_(fr).T
                R[f'upperleg01.{z}'] = pol(Ru, .75); R[f'upperleg02.{z}'] = Ru; R[f'lowerleg01.{z}'] = Rl; R[f'lowerleg02.{z}'] = Rl; R[f'foot.{z}'] = obrot((0, 0, 1), sg * .18) @ obrot((1, 0, 0), a)
        s.nogi_ = f; s.odswiez()
    def buty(s, kol='#e9e4d8', pod='#b9b2a2', szn='#c8402f', dl=.285, sk=1.):
        C = s.C; w = np.linspace(0, 2 * pi, 25)[:-1]; bu, po, sz = m_zwykly(kol, .45, bump=.1), m_zwykly(pod, .7), m_zwykly(szn, .7); s.but = {}; x = np.linspace(0, 1, 26); pr = np.interp(x, [0, .1, .35, .6, .85, 1], [.030, .043, .044, .049, .043, .014]); hh = np.interp(x, [0, .08, .3, .45, .75, 1], [.075, .095, .100, .068, .050, .020])
        for q, z in (('p', 'R'), ('l', 'L')):
            b = s.but[q] = pusty(s.n + '_but', s.g); b.scale = (sk,) * 3; v = np.stack([pr[:, None] * np.cos(w), np.repeat((.085 - x * dl)[:, None], 24, 1), .018 + hh[:, None] * (.5 + .5 * np.sin(w)) ** .8], -1); K = [tuple(range(24)), tuple(range(25 * 24, 26 * 24))[::-1]]; siatka('but', v.reshape(-1, 3), siec(26, 24, zv=True) + K, bu, rodzic=b, sub=1); v2 = np.stack([(pr[:, None] + .006) * np.cos(w), np.repeat((.090 - x * (dl + .010))[:, None], 24, 1), np.tile(np.clip(.014 + .016 * np.sin(w) * 2, 0, .028), (26, 1))], -1); siatka('pod', v2.reshape(-1, 3), siec(26, 24, zv=True) + K, po, rodzic=b)
            if szn: [rura('szn', krzywa([(-.036, y, h - .014), (0, y, h + .008), (.036, y, h - .014)], 8), .004, sz, 6, rodzic=b) for y, h in ((-.02, .108), (-.047, .096), (-.075, .084))]
        st = np.zeros(len(C.v), bool); st[:] = C_sum(C, C.W, [b for b in C.B if 'foot' in b or 'toe' in b]) > .5; s.zakr |= st; dno = C.v[C.g('body')][:, 2].min()
        def f(s_, G):
            for q, z in (('p', 'R'), ('l', 'L')): R, t = G[f'foot.{z}']; o = V(C.jo[f'foot.{z}'][0], C.jo[f'foot.{z}'][1] + .005, dno - .004); s.but[q].matrix_basis = Matrix(np.vstack([np.c_[R * sk, R @ o + t], [0, 0, 0, 1]]).tolist())
        s.po = getattr(s, 'po', []) + [f]
    # ---- poza
    def glowa(s, yaw=0, pitch=0, roll=0, dz=0, dy=0, **k): s.st['gl'] = (yaw, pitch, roll); s.st['T'] = V(0, dy, dz); s.mina(**k); s.odswiez()
    def mina(s, usta=None, mrug=0., mrugl=None, squint=0., szer=0., spoj=(0, 0), brew=0., brewk=0., brewl=None, **_): s.st['m'] = dict(usta={**USTA, **(usta or {})}, mrug=mrug, mrugl=mrugl, squint=squint, szer=szer, spoj=spoj, brew=brew, brewk=brewk, brewl=brewl)
    BAZA_SZ = .30
    def reka(s, q, n, poza='luz', palce=None, grzbiet=(0, 0, 1), lok=None, w=False, palcowo=None): s.st['rece'][q] = (np.array(n, float), poza, None if palce is None else np.array(palce, float), np.array(grzbiet, float), lok, palcowo); s.odswiez()
    def twarz(s):
        m = s.st.get('m') or dict(usta=dict(USTA), mrug=0, mrugl=None, squint=0, szer=0, spoj=(0, 0), brew=0, brewk=0, brewl=None); u = m['usta']; v = s.C.v.copy(); A = lambda k, w: v.__setitem__(s.E[k][0], v[s.E[k][0]] + 0) if abs(w) < 1e-4 else np.add.at(v, s.E[k][0], s.E[k][1] * w)
        o, wd, rd, sm = u['open'], u['wide'], u['round'], u['smile']; pr = u.get('press', 0); A('part', .55 * min(1, o * 2.5) * (1 - .6 * rd)); A('retr', .75 * max(0, wd) * (1 - rd)); A('purs', .55 * rd * (1 - .35 * o)); A('prot', .55 * rd); A('elev', .55 * u['up'] + .22 * o * (1 - rd)); A('comp', .7 * pr); s.szcz = .50 * o * (1 - .15 * rd) + .015 * wd
        if sm > 0: A('smi', .95 * sm); A('upr', .35 * sm * min(1, o * 3)); A('sqL', .35 * sm); A('sqP', .35 * sm)
        else: A('depr', -.9 * sm)
        if o > .75: A('platy', (o - .75) * 1.6)
        for z, b in (('P', m['brew']), ('L', m['brew'] if m['brewl'] is None else m['brewl'])):
            k = m['brewk']; A('bu' + z, 1.5 * max(0, b)); A('bd' + z, .9 * max(0, -b) + .85 * max(0, k)); A('bi' + z, 1.1 * max(0, -k)); A('be' + z, .5 * max(0, k) * (b > .2)); A('ne' + z, .55 * max(0, k) * .8)
            mr = m['mrug'] if z == 'P' or m['mrugl'] is None else m['mrugl']; dol = clamp(-m['spoj'][1] * .95, -.15, .55); za = clamp(mr + dol * (1 - mr) * .7 - .0, 0, 1); A('zam' + z, za * 1.02 * (1 + (getattr(s, 'DOMK', 1.) - 1) * za)); A('sq' + z, .75 * max(0, m['squint']) * (1 - za)); A('sz' + z, (s.BAZA_SZ * (1 - max(0, m['squint'])) + .9 * max(0, m['szer']) + .35 * max(0, b)) * (1 - za))
        for e in s.ok: e.rotation_euler = (m['spoj'][1] * .9, 0, clamp(m['spoj'][0] * .9, -.55, .55))
        s.vt = v; return v
    def odswiez(s):
        if s.cialo is None: return
        C = s.C; y, p, r = s.st['gl']; R = {}; T = s.st['T']; ky = s.st['kreg']; B0 = euler(*ky)
        for b, k in (('spine03', .3), ('spine02', .65), ('spine01', 1.)): R[b] = pol(B0, k)
        H = B0 @ euler(y, p, r); 
        for b, k in (('neck01', .18), ('neck02', .45), ('neck03', .75), ('head', 1.)): R[b] = B0 @ pol(euler(y, p, r), k)
        v = s.twarz(); R['jaw'] = lambda P, a=s.szcz: P @ obrot((1, 0, 0), a); TT = {'neck01': T * .5, 'head': T * .5}
        for z, q in (('R', 'p'), ('L', 'l')): 
            if q in s.st['rece']: s.ramie_(z, q, *s.st['rece'][q], R, B0)
        if s.nogi_: s.nogi_(R)
        G = C.poza(R, TT); Rh, th = G['head']; s.gw.matrix_basis = Matrix(np.vstack([np.c_[Rh, Rh @ s.hc + th], [0, 0, 0, 1]]).tolist()); Rj, tj = G['jaw']; X = Rh.T @ Rj; s.zebo[1].matrix_basis = Matrix(np.vstack([np.c_[X, Rh.T @ (Rj @ s.hc + tj - th) - s.hc], [0, 0, 0, 1]]).tolist())
        P = C.skin(v, C.W, G); s.vp = P; kl = getattr(s, 'klamp', None) or (lambda x: x); ustaw(s.cialo, kl(P[s.uz])); u = np.unique(C.sciany('helper-tongue')[0]); ustaw(s.jez, P[u])
        for q in s.ub:
            x = C.skin(q['v'], q['W'], G)
            for _ in range(3): x = x + (q['A'] @ x - x) * np.where(q['br'], 0, .35)[:, None]
            ustaw(q['o'], kl(x))
        for q in s.pin: ustaw(q['o'], kl(C.skin(q['v'], q['W'], G)))
        dv = v - C.v
        for q in getattr(s, 'wl', []): x = q['K'] + (dv[q['i']] * q['w'][..., None]).sum(1)[:, None]; q['o'].data.position_data.foreach_set('vector', x.astype('f').ravel()); q['o'].data.update_tag()
        for o, f in getattr(s, 'rz', []): o.data.position_data.foreach_set('vector', (f(v) - s.hc).astype('f').ravel()); o.data.update_tag()
        for f in getattr(s, 'po', []): f(s, G)
    def ramie_(s, z, q, n, poza, palce, grzb, lok, palcowo, R, B0):
        C = s.C; sg = 1 if z == 'L' else -1; b = C.jo[f'upperarm01.{z}'].copy(); a1 = np.linalg.norm(C.jo[f'lowerarm01.{z}'] - b); a2 = np.linalg.norm(C.jo[f'wrist.{z}'] - C.jo[f'lowerarm01.{z}'])
        # bark idzie za ręką
        G0 = C.poza({k: R[k] for k in ('spine03', 'spine02', 'spine01')}); Rs, ts = G0['spine01']; cl = C.jo[f'clavicle.{z}']; nl = Rs.T @ (n - ts); d = nl - b; pod = clamp((d[2] + .12) / .35, 0, 1) * .42 + clamp((np.linalg.norm(d) - (a1 + a2) * .93) / .1, 0, .25); prz = clamp((-d[1] - .22) / .25, 0, 1) * .22; Rc = Rs @ obrot((0, -sg, 0), pod) @ obrot((0, 0, -sg), prz); R[f'clavicle.{z}'] = Rc; b = Rs @ cl + ts + Rc @ (b - cl)
        E, N = lokiec(b, n, a1, a2, lok if lok is not None else (sg * .8, .5, -.6)); ur, fr = nrm(C.jo[f'lowerarm01.{z}'] - C.jo[f'upperarm01.{z}']), nrm(C.jo[f'wrist.{z}'] - C.jo[f'lowerarm01.{z}']); ut, ft = nrm(E - b), nrm(N - E); nr = nrm(np.cross(ur, fr)); nt = np.cross(ut, ft); nt = nrm(nt) if np.linalg.norm(nt) > .05 else nrm(np.cross(ut, nrm(np.array(lok if lok is not None else (0, .5, -.6), float)))) * -1.
        fr_ = lambda a, c: np.stack([a, c, np.cross(a, c)], 1); Ru = fr_(ut, nt) @ fr_(ur, nr).T; Rl = fr_(ft, nt) @ fr_(fr, nr).T; Rk = zz(ur, Rc.T @ ut); R[f'upperarm01.{z}'] = pol2(Rc @ Rk, Ru, .5); R[f'upperarm02.{z}'] = Ru; R[f'shoulder01.{z}'] = pol2(Rc, Rc @ Rk, .45)
        # dłoń
        w0 = C.jo[f'wrist.{z}']; yr = nrm((C.jo[f'finger3-1.{z}'] + C.jo[f'finger4-1.{z}']) / 2 - w0); zr = np.cross(C.jo[f'finger2-1.{z}'] - w0, C.jo[f'finger5-1.{z}'] - w0); zr = zr if zr[2] > 0 else -zr; zr = nrm(zr - (zr @ yr) * yr); y = nrm(palce) if palce is not None else ft; g = nrm(grzb - (grzb @ y) * y); Rd = fr_(y, g) @ fr_(yr, zr).T; h = Rd @ Rl.T
        # skręt przedramienia rozłożony na dwie kości
        ax = ft; g1 = Rl @ zr; g1 = nrm(g1 - (g1 @ ax) * ax); g2 = nrm(g - (g @ ax) * ax) if np.linalg.norm(g - (g @ ax) * ax) > .15 else g1; tw = math.atan2(np.cross(g1, g2) @ ax, g1 @ g2); R[f'lowerarm01.{z}'] = obrot(ax, tw * .25) @ Rl; R[f'lowerarm02.{z}'] = obrot(ax, tw * .72) @ Rl; R[f'wrist.{z}'] = Rd; D = s.D[q]; D.Rm = np.stack([np.cross(y, g) * D.st, y, g], 0); D.nadg = N; s.ost = dict(E=E, N=N)
        P = PAL[poza] if isinstance(poza, str) else poza; kn = nrm(C.jo[f'finger2-1.{z}'] - C.jo[f'finger5-1.{z}'])
        for i in range(2, 6):
            f = P['f'][i - 2]; Q = Rd @ obrot(zr, sg * -1 * (3.5 - i) * P['roz'] * .55); 
            for j in range(3):
                bn = f'finger{i}-{j + 1}.{z}'; di = nrm(C.ko[bn] - C.jo[bn]); ax_ = nrm(np.cross(s.grz(z, i), di)) ; k = f[j] - (.10, .22, .16)[j]; k = k if palcowo is None else palcowo[i - 1][j]; Q = Q @ obrot(ax_, k); R[bn] = Q
        k = P['k']; bn = f'finger1-1.{z}'; di = nrm(C.ko[f'finger1-3.{z}'] - C.jo[bn]); Q = Rd @ obrot(zr, sg * (.62 - k[0]) * .8); zg = nrm(np.cross(di, zr)) ; 
        for j in range(3):
            bn = f'finger1-{j + 1}.{z}'; di = nrm(C.ko[bn] - C.jo[bn]); ax_ = nrm(np.cross(s.grz(z, 1), di)); a = (k[1] * .55 - .15, k[1] * .75 - .1, k[2] - .1)[j]; a = a if palcowo is None else palcowo[0][j]; Q = Q @ obrot(ax_, a); R[bn] = Q
def m_ubr(kol='#ffffff', plik=None, wys=None, sila=.6, szor=.9, mech=.35, fald=.6, odl=.002, box=False):
    """tkanina: obraz lub kolor, splot z mapy wysokości, miękkie zagniecenia"""
    m = M('ub'); c = m.w('TexCoord'); f = m.szum(11, 3, dist=.9); f2 = m.szum(34, 3, dist=1.4); nn = m.bump(f, fald * .55, .030); nn = m.bump(f2, fald * .45, .007, nn)
    if plik:
        ob = m.obraz(f'{TU}/tex/{plik}' if os.path.exists(f'{TU}/tex/{plik}') else plik); k = ob.outputs[0]
        if box: at = m.w('Attribute'); at.attribute_name = 'spocz'; m.t.links.new(at.outputs['Vector'], ob.inputs[0]); ob.projection = 'BOX'; ob.projection_blend = .05
    else: k = hexk(kol)
    k = m.mix(m.math('MULTIPLY', f2.outputs[0], .30), k, (.03, .025, .03, 1))
    if wys: h = m.obraz(f'{TU}/tex/{wys}', kolor=False).outputs[0]; nn = m.bump(h, sila, odl, nn)
    else:
        mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (420,) * 3; m.t.links.new(c.outputs['UV'], mp.inputs[0]); ch = m.w('TexChecker'); ch.inputs['Scale'].default_value = 1; m.t.links.new(mp.outputs[0], ch.inputs[0]); nn = m.bump(ch.outputs[1], sila * .35, .0004, nn)
    m.pb(kol=k, szor=szor, mech=mech, mechr=.45, norm=nn); return m.m
def pol2(A, B, k): return A @ pol(A.T @ B, k)
def C_sum(C, W, K): return W[:, [i for i, n in enumerate(C.kn) if n in K]].sum(1)
def sasiad(F, n):
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = np.unique(np.sort(E, 1), axis=0); E = E[E[:, 0] != E[:, 1]]; A = sp.coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(n, n)).tocsr(); return sp.diags(1 / np.maximum(1, np.asarray(A.sum(1)).ravel())) @ A
def zagesc(F, FT, p, T, W):
    n = len(p); E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]), 1); u, iv = np.unique(E, axis=0, return_inverse=True); iv = iv.ravel().reshape(4, -1) + n; c = np.arange(len(F)) + n + len(u); P = np.vstack([p, p[u].mean(1), p[F].mean(1)]); Wn = np.vstack([W, W[u].mean(1), W[F].mean(1)]); Q = [np.stack([F[:, k], iv[k], c, iv[k - 1]], 1) for k in range(4)]; return np.concatenate(Q), None, P, None, Wn, None
