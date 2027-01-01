"""Obsada odc. 2: składak, ksiądz, mama Mariusza i Zdzisiek (kalesony, kapcie w kratę) w całej postaci, na rowerze i na ziemi"""
from sceny import *; from rodzina import *; import obsada2 as _O2, rower as RW; from rower import Rower, garnek, pelargonia, _rv
ustaw = RW.ustaw; lokiec = RW.lokiec; _rv = RW._rv
def _czarne(m):
    """ksiądz: koszula i kamizelka z bazowej postaci w czerni, kołnierzyk biały"""
    def f(kol=None, *a, plik=None, **k):
        if plik == 'krata.png': return m('#f4f1ea', fald=.2) if k.get('fald') == .4 else m('#1b1a1f', fald=.7, mech=.4)
        if plik == 'romby.png': return m('#201f25', fald=.5, mech=.4)
        if plik: return m(plik=plik, **k)
        return m('#17161a' if kol in ('#3a4034', '#4a4640') else kol, *a, **k)
    return f
class KsiadzK(ZdzisiekK):
    """własna postać: okrągły, rumiany, bez wąsa, czarny kapelusz"""
    NZ, GL = 'ksiadzk', 1.66; SK = dict(zarost=('#8d8782', .02), rum=.75, wiek=.7)
    KD = {**ZdzisiekK.KD, **K({'head/head-round': 1.2, 'head/head-fat-incr': 1.1, 'nose/nose-hump-incr': 0., 'nose/nose-point-up': .6, 'neck/neck-double-incr': 1.2, 'head/head-scale-vert-incr': -.1})}
    def __init__(s, rodzic=None, **k):
        st = _O2.m_ubr; _O2.m_ubr = _czarne(st)
        try: super().__init__(rodzic, spodnie=False)
        finally: _O2.m_ubr = st
        cz = m_ubr('#1a191d', fald=.3, mech=.6); g = s.gl.g; s.kap = pusty('kapelusz', g); toczone('kap', [(0, 1.42), (.55, 1.40), (.84, 1.28), (.93, .98), (.95, .66), (1.02, .60), (1.45, .56), (1.62, .62), (1.60, .57), (1.42, .50), (.9, .52)], cz, 64, rodzic=s.kap, sub=1); toczone('wst', [(.955, .64), (.965, .80), (.945, .80)], m_zwykly('#3a3740', .35, lak=.4), 64, rodzic=s.kap); s.kap.location = (0, .03, .04); s.kap.rotation_euler = (-.06, .05, 0)
    def brwi(s, kol, *a, **k): super().brwi('#6a5a4c', *a, **k)
    def wasy_(s, *a, **k): s.wK = []; s.wq = 1
    def wianek(s, kol=''): super().wianek('#8a8078')
def kapec(rodzic, rodz):
    k = pusty('ka', rodzic)
    if rodz == 'krata':   # kapcie w czerwoną kratę z pomponem: ten sam znak za śmietnikiem i w finale
        m = M('krat'); c = m.w('TexCoord'); sx = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], sx.inputs[0]); pas = lambda o, f: m.math('GREATER_THAN', m.math('SINE', m.math('MULTIPLY', o, f)), .35); q = m.mix(pas(sx.outputs[0], 3 * pi), '#c8322c', '#7c1517'); q = m.mix(m.math('MULTIPLY', pas(sx.outputs[1], 3.5 * pi), .6), q, '#f0c64a'); m.pb(kol=q, szor=.9, mech=.6); mt, pm = m.m, '#f7ecd0'
    elif rodz == 'czarne': mt, pm = m_zwykly('#141316', .25, lak=.6), None
    else: mt, pm = m_zwykly('#d8567a', .9, mech=.8), '#f4ead0'
    kula('k', 1, mt, k, (0, -.055, .035), (.060, .135, .050), 28); pudlo('pod', .10, .24, .018, m_zwykly('#3a2a20', .9), (0, -.05, .0), faz=.008, rodzic=k)
    if pm: kula('pom', .034, m_zwykly(pm, 1., mech=1.), k, (0, -.13, .088), seg=14)
    return k
def _klamp(P):
    """prawdziwe nogi ciała schowane w biodrach (dłonie zostają nietknięte)"""
    r = P.C.v[P.uz]; nz = (r[:, 2] < -.56) & (np.abs(r[:, 0]) < .30) & (r[:, 2] < r[:, 2].max() - .5)
    def f(v):
        if len(v) != len(nz): return v
        v = v.copy(); v[nz] = np.stack([v[nz, 0] * .3, v[nz, 1] * .3 + .02, np.full(nz.sum(), -.56)], 1); return v
    P.klamp = f
class Cala:
    """głowa i tors z karykatury + nogi (albo spódnica/sutanna), układ jak w rower.py"""
    def __init__(s, M_, nogi='#c99b7d', but='roz', spod=None, grube=0.):
        s.M = M_; _klamp(M_); g = M_.g; [setattr(o, 'hide_render', True) for o in g.children_recursive if o.name.split('.')[0] in ('spodnica', 'pasek')]; m = m_ubr(nogi, fald=.6, mech=.5) if grube else m_zwykly(nogi, .55); s.gr = grube; s.sp = siatka('spod', np.zeros((24 * 40, 3)), siec(24, 40, zv=True), m_ubr(spod, fald=.7, mech=.4), rodzic=g, sub=1) if spod else None; s.dlugo = but == 'czarne'; s.no = [rura('no', np.zeros((24, 3)) + np.arange(24)[:, None] * V(0, 0, -.01), .05, m, 18, rodzic=g) for _ in (0, 1)]; s.ka = [kapec(g, but) for _ in (0, 1)]; s.bio = None if spod else kula('bio', 1, m, g, (0, 0, -.55), (.185, .16, .15), 24)
    def nogi(s, st, bi, kol_kier=(0, -1, .3), dl=(.40, .38)):
        s.K = [0, 0]; w0 = [.10, .082, .070, .052] if s.gr else [.085, .062, .058, .040]
        for i, q in enumerate((-1, 1)):
            H = V(*bi) + V(q * .09, 0, 0); A = V(*st[i]) + V(0, .02, .07); K_, A2 = lokiec(H, A, *dl, (q * .25 + kol_kier[0], kol_kier[1], kol_kier[2])); s.K[i] = K_; ustaw(s.no[i], np.asarray(_rv(krzywa([H, H + (K_ - H) * .5, K_, K_ + (A - K_) * .5, A], 24), np.interp(np.linspace(0, 1, 24), [0, .5, .8, 1], w0)))); s.ka[i].location = A - V(0, .02, .07)
        if s.bio: s.bio.location = V(*bi)
        if s.sp:
            KM = (s.K[0] + s.K[1]) / 2; T = V(0, .01, -.44); dd = V(0, .02, -.20) if s.dlugo else V(0, 0, 0); f = np.linspace(0, 1, 24); os_ = krzywa([T, V(*bi) + V(0, .01, .02), V(*bi) * .45 + KM * .55, KM + (KM - V(*bi)) * .06 + dd], 24); w = np.interp(f, [0, .3, .75, 1], [.185, .235, .25, .28]); d = np.interp(f, [0, .3, .75, 1], [.15, .195, .17, .17]); a = np.linspace(0, 2 * pi, 40, endpoint=False); T_ = np.gradient(os_, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; X = V(1, 0, 0); N = np.cross(T_, X); N /= np.linalg.norm(N, axis=1)[:, None]; fal = 1 + .05 * f[:, None] * np.sin(a * 7)[None]; v = os_[:, None] + X * (np.cos(a)[None] * w[:, None] * fal)[..., None] + N[:, None] * (np.sin(a)[None] * d[:, None] * fal)[..., None]
            if not s.dlugo:   # materiał leży na udach i kolanach, nie przenika
                out = v - os_[:, None]; out /= np.linalg.norm(out, axis=2)[..., None] + 1e-9
                for _ in range(14):
                    ile = np.zeros(v.shape[:2])
                    for i, q in enumerate((-1, 1)): A = np.array(V(*bi) + V(q * .09, 0, 0)); K_ = np.array(s.K[i]); u = K_ - A; t = np.clip(((v - A) @ u) / (u @ u), 0, 1.12); ile = np.maximum(ile, np.interp(t, [0, .5, 1], [.085, .105, .108]) - np.linalg.norm(v - (A + t[..., None] * u), axis=2))
                    if ile.max() < .004: break
                    ile = (np.roll(ile, 1, 1) + np.roll(ile, -1, 1) + 2 * ile) / 4 * .5 + ile * .5; v = v + out * np.clip(ile, 0, .04)[..., None]
            ustaw(s.sp, v.reshape(-1, 3))
    def na_rowerze(s, R, e=0, yaw=0, pitch=-.1, roll=0, pusc=None, le=.16, **k):
        """pusc: pozycja prawej dłoni (lokalnie), gdy nie trzyma kierownicy"""
        P = s.M; P.g.parent = R.g; h = 1.44 + .012 * e; P.g.location = (0, .27, h); P.g.rotation_euler = (le, 0, 0); c, z = math.cos(le), math.sin(le); inv = lambda p: (lambda q: V(q[0], q[1] * c + q[2] * z, -q[1] * z + q[2] * c))(V(*p) - V(0, .27, h)); P.glowa(yaw=yaw, pitch=pitch, roll=roll, **k)
        for q, x in (('p', -1), ('l', 1)):
            sk = R.kier.rotation_euler[2]; a = V(x * .27, .155, .45); a = V(a[0] * math.cos(sk) - a[1] * math.sin(sk), a[0] * math.sin(sk) + a[1] * math.cos(sk), a[2]) + V(0, -.38, .60)
            if pusc is not None and q == 'p': P.reka(q, pusc, 'otwarta', (-.2, -.1, 1), (0, 1, .3), (-1, .3, -.4))
            else: P.reka(q, inv(a + V(0, .055, .045)), 'chwyt', (0, -1, -.35), (0, -.3, 1), (x, .4, -.4))
        s.nogi([inv(p + V(0, .03, .015)) for p in R.pk], inv((0, .31, .90)))
    def stoi(s, x, y, rot, e=0, z0=.045, krok=None, pochyl=0.):
        P = s.M; P.g.parent = None; P.g.location = (x, y, 1.42 + z0 + .01 * e); P.g.rotation_euler = (pochyl, 0, rot); a = krok if krok is not None else 0; u = .17 * math.sin(a) if krok is not None else .0
        s.nogi([(-.12, -.02 - u, -1.42 + (.07 * max(0, math.cos(a)) if krok is not None else 0)), (.12, -.05 + u, -1.42 + (.07 * max(0, -math.cos(a)) if krok is not None else 0))], (0, .02, -.68), (0, -1, 0), (.35, .345))
def w_dol(P, d=(0, 0), poza='luz'): [P.reka(q, (z * .31, -.06 + d[i], -.52), poza, (0, -.25, -1), (z, 0, 0), (z * .5, .6, 0)) for i, (q, z) in enumerate((('p', -1), ('l', 1)))]
def zdzisiekR(rodzic=None): return Cala(ZdzisiekK(rodzic, spodnie=False), '#efe9da', 'krata', grube=1.)
def ksiadzR(): return Cala(KsiadzK(), '#1a191d', 'czarne', '#1b1a1f', grube=1.)
def mamaR(gar=True):
    s = Cala(MamaK(), '#d2a184', 'roz', '#4a4450'); s.gar = garnek(s.M.gl.g, 1.20) if gar else None
    if gar: s.gar.location = (0, .04, .34); s.gar.rotation_euler = (-.10, 0, 0)
    return s
def walizka(rodzic=None):
    """stara tekturowa walizka w paski, z wystającym rękawem"""
    g = pusty('wal', rodzic); m = m_zwykly('#8a4f2c', .55, szumk=.2, bump=.15, sk=25); ci = m_zwykly('#3c2214', .5); me = m_zwykly('#c9b26a', .3, met=.9); pudlo('w', .20, .52, .36, m, (0, 0, .18), faz=.03, rodzic=g, seg=4); [pudlo('pas', .206, .035, .366, ci, (0, y, .18), faz=.004, rodzic=g) for y in (-.15, .15)]; [pudlo('rog', .07, .07, .07, ci, (x * .07, y * .23, .18 + z * .15), faz=.02, rodzic=g) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; rura('racz', krzywa([(0, -.07, .36), (0, -.06, .41), (0, .06, .41), (0, .07, .36)], 16), .013, ci, 10, rodzic=g); [kula('zam', .018, me, g, (x * .10, 0, .30), seg=10) for x in (-1, 1)]; return g
