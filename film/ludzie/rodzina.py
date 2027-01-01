"""Rodzina „z dawnych czasów” i złodziej: postacie do przebitek sepia."""
from karykatura import *
KOPIE = []
def odswiez_kopie():
    bpy.context.view_layer.update()
    for P, L_ in KOPIE:
        inv = P.g.matrix_world.inverted()
        for q, o in L_: q.matrix_basis = inv @ o.matrix_world
def kopia(P, loc, rot=(0, 0, 0), sk=1., n='kop'):
    """druga ta sama postać (wspólna siatka, osobne ustawienie)"""
    bpy.context.view_layer.update(); g = pusty(n); g.location = loc; g.rotation_euler = rot; g.scale = (sk,) * 3; inv = P.g.matrix_world.inverted(); L_ = []
    for o in P.g.children_recursive:
        if o.type == 'EMPTY' or o.hide_render: continue
        q = o.copy(); bpy.context.collection.objects.link(q); q.parent = g; q.matrix_parent_inverse = Matrix.Identity(4); q.matrix_basis = inv @ o.matrix_world; L_.append((q, o))
    KOPIE.append((P, L_)); return g
def czapka_nocna(g, kol='#b9c4d8', kol2='#8a3038', kr=38, odl=.035, opad=(.55, .35, -.10)):
    """szlafmyca z opadającym czubkiem i pomponem, dopasowana do głowy (układ głowy)"""
    n1, n2 = 22, 64; a = np.linspace(-180, 180, n2); R = []; m = M('szl'); c = m.w('TexCoord'); w = m.w('TexWave'); w.inputs['Scale'].default_value = 3.; w.bands_direction = 'Y'; m.t.links.new(c.outputs['UV'], w.inputs[0]); m.pb(kol=m.rampa(w.outputs[1], (.48, kol), (.52, kol2)), szor=.95, mech=.6); k0 = lambda q: np.interp(abs(q), [0, 60, 110, 180], [kr, kr - 10, kr - 28, kr - 44]); top = g.ksztalt(kier(0, 89)[None])[0]; o = V(*opad)
    for i in range(n1):
        f = i / (n1 - 1)
        if f < .6: h = f / .6 * .90; d = np.array([kier(q, lerp(k0(q), 80, h ** .9)) for q in a]); R.append(g.ksztalt(d) + d * odl); b = R[-1]
        else: h = (f - .6) / .4; ce = top + V(0, 0, .05) + o * h * np.array([1, 1, 1]) + V(0, 0, .42 * math.sin(h * 2.2) - .10 * h); R.append(ce + (b - b.mean(0)) * (1 - h) ** .8 * .95)
    X = np.array(R); v = X.reshape(-1, 3); siatka('szlaf', v, siec(n1, n2), m.m, uv=np.stack(np.meshgrid(np.linspace(0, 4, n1), np.linspace(0, 1, n2), indexing='ij')[::-1], -1).reshape(-1, 2), rodzic=g.g, sub=1); e = X[0]; rura('obr', np.vstack([e + nrm(e) * .012, e[:2]]), .045, m_ubr('#ece4d4', fald=.3, mech=.8), 12, rodzic=g.g); ce = X[-1].mean(0); rs = np.random.RandomState(1); K_ = []
    for i in range(500): d = nrm(rs.randn(3)); K_.append([ce, ce + d * .07, ce + d * .13])
    wlosy('pomp', np.array(K_), .010, m_wlos('#ece4d4', .5), g.g)
class Dziecko(Czlowiek):
    def __init__(s, rodzic=None, n='dziecko', wl='#7a5a3c', sw='#7f8fa6', nogi=True, cz=True, nos=.6):
        k = K({'caucasian-male-young': .8, 'caucasian-female-young': .2, 'universal-male-young-minmuscle-minweight': 1., 'head/head-round': .9, 'nose/nose-point-up': 1., 'nose/nose-volume-incr': nos, 'nose/nose-scale-vert-decr': .8, 'chin/chin-height-decr': .7, 'chin/chin-width-decr': .5, 'mouth/mouth-scale-horiz-incr': .3, 'forehead/forehead-scale-vert-incr': .5, 'neck/neck-scale-horiz-decr': .5}, oba('eyes/eye-scale-incr', 4.2), oba('cheek/cheek-volume-incr', 1.3), oba('ears/ear-scale-incr', 1.2), oba('ears/ear-wing-incr', 1.9))
        s.LUPA = 1.18, 2.3; super().__init__(n, k, dict(skora='#e6b79c', wiek=0., rum=.5, nosr=.6, warga='#b5625a', wargas=.5, plamy=60, ziarno=31), rodzic, glowa=2.45, skala=.64, teczowka='#6f8fae' if n == 'dziecko' else '#7a5a38', zeby='#efe6d0', brak=(('g', 1),))
        s.brwi(wl, 300, .008, 1.02, gr=.06, luk=.14, r=.0002); s.rzesy('#2a1c14', .8); z = s.C.jo['head'][2]; f = lambda p, C: np.minimum(np.minimum(dekolt(p, .03, .03, -.010, -.008), rece_f(p, C, 1.80)), pas_f(p, C, -.40)); u = s.ubranie('sweter', f, .010, m_ubr(sw, wys='dzian_h.png', sila=1., odl=.0024, fald=.5, mech=.7), 12, faldy=.005, sk_uv=5., wisi=.97)
        if nogi: s.ubranie('spodnie', lambda p, C: np.minimum(np.minimum(-.33 - p[:, 2], p[:, 2] - C.jo['foot.L'][2] - .03), nogi_f(p, C)), .012, m_ubr('#5d5348', fald=.8), 12, faldy=.005)
        s.fryz(wl, cz); s.gotowe()
    def fryz(s, kol, cz):
        g = s.gl; rs = np.random.RandomState(4); L = []; kr = lambda A: np.interp(A, [0, 45, 80, 100, 180], [34, 30, 17, 8, -26])
        for i in range(4200): a = rs.uniform(-180, 180); e0 = kr(abs(a)); e = e0 + (86 - e0) * rs.rand() ** .8; d = kier(a, e); p = g.ksztalt(d[None])[0]; no = nrm(p); h = nrm(V(.25 * math.sin(a * .1), -.5 if abs(a) < 70 else .1, -.75) + rs.randn(3) * .22); h = nrm(h - (h @ no) * no * .9); q = .16 + .16 * rs.rand(); L.append([p - no * .01, p + no * .05 + h * q * .4, p + no * .06 + h * q * .8, p + no * .035 + h * q])
        O_.czepiec(g, None, m_zwykly(kol, .8), .010, lambda A: kr(A) + 3); wlosy('czupr', np.array(L), .0034, m_wlos(kol, .5), g.g, .4)
class Tata(ZdzisiekK):
    NZ, GL = 'tata', 1.72; SK = dict(zarost=('#4a3a30', .35), wiek=.45, plamy=20)
    KD = {**ZdzisiekK.KD, 'caucasian-male-old': .35, 'caucasian-male-young': .7}
    def brwi(s, kol, *a, **k): super().brwi('#3a2a20', *a, **k)
    def wasy_(s, kol='', n=2600): super().wasy_('#4a3526', n)
    def wianek(s, kol=''): super().wianek('#4a3526')
class MamaK(Mama):
    pass
class Zlodziej(MariuszK):
    NZ, GL = 'zlodziej', 1.55
    def __init__(s, rodzic=None): super().__init__(rodzic, kol='#e9e2d2', ciem='#3a3838', pasy=[(z, z + .035, '#2f2d2e') for z in np.arange(-.62, .12, .07)])
    def gotowe(s):
        g = s.gl; a = np.linspace(-176, 176, 120); e = np.linspace(-9, 15, 16); D_ = np.array([[kier(q, h) for h in e] for q in a]); P = np.array([g.ksztalt(d) for d in D_]); P = P + nrm(P) * .022; oc = (s.C.oko - s.hc) / s.R; F = []
        for i in range(119):
            for j in range(15):
                c = P[i:i + 2, j:j + 2].reshape(-1, 3).mean(0)
                if c[1] < 0 and min(np.hypot((c[0] - q * oc[0]) / .235, (c[2] - oc[2]) / .15) for q in (-1, 1)) < 1: continue
                F.append((i * 16 + j, i * 16 + j + 1, (i + 1) * 16 + j + 1, (i + 1) * 16 + j))
        o = siatka('maska', P.reshape(-1, 3), F, m_ubr('#1d1b1e', fald=.2), rodzic=g.g); o.modifiers.new('g', 'SOLIDIFY').thickness = .012; kr = lambda A: np.interp(A, [0, 60, 100, 180], [30, 26, 12, -12]); c = O_.czepiec(g, None, m_ubr('#35322f', wys='dzian_h.png', sila=1., odl=.01, mech=.7), .045, kr); R_ = np.array([g.ksztalt(kier(q, kr(abs(q)) + 2)[None])[0] for q in np.linspace(-180, 180, 60)]); rura('otok', R_ + nrm(R_) * .045, .055, m_ubr('#2a2826', mech=.7), 12, rodzic=g.g); return super().gotowe()
