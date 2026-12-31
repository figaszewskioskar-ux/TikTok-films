"""Wszystkie ujęcia odcinka. Każde: U['Sxx'] = (początek, koniec, funkcja -> (anim(t), ruchome, opcje))"""
from rezyser import *; import obsada as _O
U = {}
def uj(n, a, b):
    def d(f): U[n] = (a, b, f); return f
    return d
Y_ = lambda n, *w: None
MX, MY = .1, -5.6; ZH = PZ + 1.42
# ---------- plany ----------
def swiatla_okna(c=None, m=1.):
    c = V(*(c or (OX, -.1, OZ + .5))); lampa('AREA', c + V(-1.7, -1.9, 1.1), 30 * m, '#f3f4ff', .75, c); lampa('AREA', c + V(1.9, -1.0, .2), 9 * m, '#86a6ff', 1.1, c); lampa('AREA', c + V(.75, .95, .75), 13 * m, '#ffc98a', .45, c)
def firanki(a=.95, b=.66, y=.24, **k):
    f = m_obraz('firanka.png', .9, (1, 1), alfa=True); return [zaslona('fir', OX + q * a, OX + q * b, OZ, OZ + 1.42, y, f, 5, .03, marsz=.35, **k) for q in (-1, 1)]
def skrzynka(x, z, n=5, dl=1.34):
    """skrzynka z pelargoniami zawieszona pod parapetem"""
    m = m_zwykly('#7d4a33', .75, szumk=.15, bump=.2, sk=30); pudlo('skrz', dl, .17, .15, m, (x, -.155, z - .40), faz=.012); pudlo('ziem', dl - .03, .14, .02, m_zwykly('#3a2a20', 1.), (x, -.155, z - .328), faz=0); [rura('hak', krzywa([(x + q, -.25, z - .47), (x + q, -.255, z - .32), (x + q, -.16, z - .30), (x + q, -.01, z - .30)], 14), .006, m_zwykly('#3a3a3a', .5, met=.6), 6) for q in (-.42, .42)]
    for i in range(n): donica(x + (i - (n - 1) / 2) * dl / n, -.155, z - .47, i * 3 + 1, .92, doniczka=False)
def okno(kto='hz', szer=True, **k):
    oswietlenie(); blok(range(-3, 2) if szer else range(-2, 1), 4 if szer else 3, pomin=((-1, 1),)); pokoj(); firanki(); p = Para(kto, **k); swiatla_okna(); skrzynka(OX, OZ); return p
def dol(szer=True, tyl=True, **k):
    oswietlenie()
    if tyl: podworko()
    d = Dol(MX, MY, **k); return d
def sw_mar(m=1.): lampa('AREA', (MX - 1.2, MY + 2.6, 2.9), 75 * m, '#ffd09a', .9, (MX, MY, 1.6)); lampa('AREA', (MX + 1.8, MY + 1.6, 1.8), 16 * m, '#86a4ff', 1.2, (MX, MY, 1.5)); lampa('SPOT', (-2.2, MY - 3.2, 4.2), 620 * m, '#ffb860', .15, (MX, MY, 1.6), kat=.6)
def kDwa(): kamera((OX + .05, -2.55, OZ + .58), (OX, 0, OZ + .36), 54, (OX, -.05, OZ + .5), 2.4)
def kH(x=.22, mm=60): X = OX - .31; kamera((X + x, -1.40, OZ + .54), (X + .02, -.03, OZ + .415), mm, (X, -.06, OZ + .5), 2.4)
def kZ(x=-.22, mm=60): X = OX + .32; kamera((X + x, -1.40, OZ + .55), (X - .02, -.03, OZ + .425), mm, (X, -.06, OZ + .5), 2.4)
def kBok(z=1, mm=48): kamera((OX + z * 1.05, -1.30, OZ + .60), (OX - z * .04, .0, OZ + .40), mm, (OX - z * .31, -.05, OZ + .5), 2.6)
DOWN = dict(yaw=.30, pitch=.30)
# ---------- HOOK ----------
def lorn(rece, siku=0, mm=75, cel=(MX, MY, 1.45), ruchy=None, **k):
    d = dol(); sw_mar(1.15); kamera((OX + .5, -.5, OZ + .5), cel, mm, (MX, MY, 1.5), 4.); return d
@uj('S01', 0, 1.95)
def _():
    d = lorn('woła', mm=78, cel=(MX, MY, 1.38))
    def a(t):
        o = (max(1 - gladko((t - .48) / .14), .8 * gladko((t - 1.0) / .12)) * (.8 + .2 * abs(fala(t, 19)))); d.mariusz(t, 'macha' if 0 else 'woła', pitch=-.55, yaw=-.35, us=dict(open=1.12 * o, wide=.25), squint=.35 * o, brew=.5, skok=.05 * abs(fala(t, 7)))
    return a, [d.M.g], dict(lornetka=1, ruch=(1.12, 1.0, 1))
@uj('S02', 1.95, 4.96)
def _():
    p = okno('h', hx=0); kamera((OX + .28, -1.75, OZ + .56), (OX + .02, 0, OZ + .40), 50, (OX, -.1, OZ + .5), 2.4)
    p.halina(2., 'lornetka'); LS = tuple(p.H.lor.scale)
    def a(t):
        p.H.lor.scale = LS
        if t < 2.75: p.halina(t, 'lornetka', yaw=.22, pitch=.24, brew=.5, squint=.1)
        else: p.H.lor.scale = (1e-4,) * 3; k = gladko((t - 2.75) / .35); p.halina(t, 'macha' if t < 4.0 else 'wskaz', yaw=.22 - .62 * k + .5 * gladko((t - 3.75) / .3), pitch=.24 - .3 * k + .3 * gladko((t - 3.75) / .3), brew=.35, brewk=-.5, wsk=(.25, -.75, -.45), spoj=(-.3 * k + .4 * gladko((t - 3.7) / .3), 0))
    return a, [p.H.g], dict(ruch=(1.0, 1.06))
@uj('S03', 4.96, 6.78)
def _():
    d = dol(); sw_mar(); kot(MX - .92, MY - .25, .045, pi - .9, s=1.35); kamera((MX + .75, MY + 4.3, .75), (MX - .05, MY, 1.18), 48, (MX, MY, 1.5), 2.2)
    def a(t): d.mariusz(t, 'woła', pitch=-.38, squint=.35, brew=.5)
    return a, [d.M.g], dict(ruch=(1.06, 1.0))
@uj('S04', 6.78, 8.55)
def _():
    oswietlenie(); podworko(); blok(pomin=((-1, 1),)); wejscie(); pokoj(); firanki(); p = Para('hz'); d = Dol(MX, MY); p.halina(1); p.zdzisiek(1); d.mariusz(1); kamera((.6, -15.4, 1.9), (-1.0, 0, 6.6), 25, False)
    return (lambda t: None), [], dict(stop=1, ruch=(1.0, 1.10), plansza='tytul')
# ---------- MIESZKANIE ----------
def pokojN(m=1.): tlo('#4a6cae', '#e2ae9c', 1.0); pokoj(); blok_daleki(-36); firanki()
@uj('S05', 8.55, 10.30)
def _():
    pokojN(); fx, fy = -4.05, 2.75; fotel(fx, fy, PZ, .75); stolik(-3.05, 3.25, PZ); termos(-3.15, 3.1, PZ + .725); r = pusty('siedzi', None, (fx, fy, PZ + 1.08)); r.rotation_euler = (-.16, 0, .75); Z = Zdzisiek(r); koc(r); k = kapec(Z.g); k.scale = (1e-4,) * 3
    lampa('AREA', (-2.9, 1.2, PZ + 2.0), 22, '#ffd9a8', .7, (fx, fy, PZ + 1.2)); lampa('AREA', (-4.9, 1.2, PZ + 1.6), 7, '#8fa8ff', .8, (fx, fy, PZ + 1.2)); kamera((-2.95, 1.05, PZ + 1.32), (fx + .02, fy, PZ + 1.0), 40, (fx, fy - .1, PZ + 1.2), 2.6)
    def a(t):
        w = gladko((t - 8.80) / .22); od = .02 * math.exp(-max(0, t - 8.8) * 4) * math.sin((t - 8.8) * 30) * (t > 8.8); Z.g.location = (0, -.05 * w, .012 * fala(t, 2.2) + od + .03 * w); m = usta('Z', t); Z.glowa(yaw=.30 * w + .05 * fala(t, 2) * w, pitch=.42 - .52 * w, roll=.30 * (1 - w), usta={**m, 'open': m.get('open', 0) + .35 * (1 - w) * (.6 + .4 * fala(t, 5))}, mrug=1 - w if t < 9.3 else mrug(t, 2), brew=.8 * w, szer=.6 * w, spoj=(.25 * w, 0)); k.location = (0, -.215, -.36 + .01 * fala(t, 2.2) + od)
        Z.reka('p', (-.38, -.24, -.38 + .05 * w), 'luz', (.05, -1, -.1), (0, 0, 1), (-.8, .5, -.4)); Z.reka('l', (.38, -.24, -.38 + .05 * w), 'luz', (-.05, -1, -.1), (0, 0, 1), (.8, .5, -.4))
    return a, [r], dict(ruch=(1.0, 1.05))
@uj('S06', 10.30, 13.30)
def _():
    pokojN(); H = Halina(); H.g.location = (OX + .05, .78, ZH); H.g.rotation_euler = (0, 0, pi); [setattr(o.data, 'energy', o.data.energy * .42) for o in bpy.data.objects if o.type == 'LIGHT']; lampa('AREA', (OX - 1.0, 2.6, PZ + 2.0), 9, '#ffd9a8', .8, (OX, .8, PZ + 1.5)); kamera((OX + .42, 2.55, PZ + 1.52), (OX + .04, .78, PZ + 1.40), 48, (OX, .8, PZ + 1.55), 2.4)
    def a(t):
        m = usta('H', t); E = energia('H', t); A = energia('H', t, .08); N = lambda f, z: szum1(t, f, z + 60); k = klucz(t, (10.3, 0.), (10.6, 1.), (11.55, 1.), (11.85, 0.), (12.5, 0.), (12.75, 1.)); H.g.location = (OX + .05 + .03 * N(.9, 1), .78 + .04 * E, ZH + .012 * A + .004 * fala(t, 2)); H.g.rotation_euler = (.04 * E + .05 * A, .05 * N(.9, 2), pi + .14 * N(1.1, 3))
        H.glowa(yaw=.16 + .20 * E * N(2.2, 4), pitch=.0 + .14 * A - .12 * E, roll=.05 * fala(t, 1.3) + .13 * E * N(1.8, 5), usta=m, brew=.3 + .5 * E + .2 * A, brewk=.35 * E, spoj=(.1, 0), mrug=mrug(t, 1), szer=.35 * A)
        H.reka('p', (-.27 - .03 * k, -.26 - .06 * A, -.16 + .16 * k + .05 * A), 'otwarta', (-.25 + .3 * N(2.6, 6) * E, -.5 - .5 * A, .8), (.1 - .5 * k, 1 - .6 * k, .5), (-.8, .4, -.8)); H.reka('l', (.30, -.16, -.34 + .01 * A), 'piesc', (-1, .2, 0), (.2, -.9, .3), (.8, .8, .1))
    return a, [H.g], dict(ruch=(1.0, 1.06))
# ---------- OKNO: RAZEM ----------
def dwa(n, a, b, h, z, kam=kDwa, **o):
    @uj(n, a, b)
    def _():
        p = okno('hz', o.get('szer', True)); kam()
        if o.get('extra'): o['extra'](p)
        return (lambda t: (h(p, t), z(p, t))), [p.H.g, p.Z.g] + getattr(p, 'inne', []), dict(ruch=o.get('ruch', (1.0, 1.05)))
def solo(n, a, b, kto, f, kam, **o):
    @uj(n, a, b)
    def _():
        p = okno('hz', False); kam(); p.halina(a); p.zdzisiek(a)
        if o.get('extra'): o['extra'](p)
        def an(t):
            f(p, t)
            if kto == 'z': p.halina(t, 'zlozone', yaw=.5, pitch=.05, spoj=(.3, 0)) 
            else: p.zdzisiek(t, 'zlozone', yaw=-.4, pitch=.1, spoj=(-.3, 0))
        return an, [p.H.g, p.Z.g], dict(ruch=o.get('ruch', (1.0, 1.06)), maska=o.get('maska'))
dwa('S07', 13.30, 16.25, lambda p, t: p.halina(t, 'zlozone' if t < 15.1 else 'walki', yaw=klucz(t, (13.3, .28), (14.8, .28), (15.05, .42)), pitch=klucz(t, (14.8, .22), (15.05, .02)), brew=.2, spoj=(.25, 0), usm=.15 * (t > 15.4)), lambda p, t: p.zdzisiek(t, yaw=klucz(t, (13.3, -.05), (14.9, -.05), (15.2, -.45)), pitch=klucz(t, (14.9, .22), (15.2, .02)), brew=.25, spoj=(-.1, 0)))
@uj('S08', 16.25, 18.52)
def _():
    d = dol(); d.s = 1; sw_mar(); pokoj(); blok(range(-2, 1), 2, pomin=((-1, 1),)); p = Para('hz'); lampa('AREA', (OX, 1.6, PZ + 2.2), 8, '#ffd9a8', .8, (OX, 0, OZ + .5)); d.x, d.y, d.rot = OX + .02, -6.6, pi; lampa('AREA', (OX - 2, -8.6, 4.2), 260, '#ffe9cf', 1.6, (OX, -6.6, 1.1)); kamera((OX + .0, 2.35, OZ + 1.46), (OX + .0, -6.6, 2.22), 100, (OX, -6.6, 1.4), 4.)
    [setattr(o, 'hide_render', True) for g in bpy.data.objects if g.name.startswith('zyr') for o in g.children_recursive]
    def a(t): p.halina(t, 'wskaz', yaw=.25, pitch=.22, wsk=(.3, -.8, -.4)); p.zdzisiek(t, yaw=.1, pitch=.25); d.mariusz(t, 'glowa', pitch=-.3, us=dict(open=.15 * abs(fala(t, 6))))
    return a, [p.H.g, p.Z.g, d.M.g], dict(ruch=(1.0, 1.06))
solo('S09', 18.52, 19.75, 'z', lambda p, t: p.zdzisiek(t, yaw=-.35, pitch=.0, roll=.10, brew=.7, brewk=.3, spoj=(-.3, 0)), kZ)
solo('S10', 19.75, 21.70, 'h', lambda p, t: p.halina(t, 'broda' if 0 else 'macha', yaw=.32, pitch=.0, brew=.35, spoj=(.25, 0), usm=.1), kH)
@uj('S11', 21.70, 24.02)
def _():
    tlo('#4a6cae', '#e2ae9c', .8); kx = 0; pudlo('parap', 1.6, .34, .04, lakier('#efe9da'), (0, 0, 0), faz=.01); c = czajnik((0, -.02, .02)); rama_okna(0, .62, 1.5, 1.25, .22); blok_daleki(-34); zaslona('zas', -.80, -.42, .0, 1.25, .12, m_tkanina('#e8b64a', 500., .3), 5, .025, 60); zaslona('zas', .80, .46, .0, 1.25, .12, m_tkanina('#e8b64a', 500., .3), 5, .025, 60); donica(.40, .0, .02, 5, .9); [pudlo('karton', .3, .22, .24, m_zwykly('#b98a58', .9, szumk=.1), (-.52, -.02, .14), (0, 0, .15), .004)]; toczone('kub', [(0, 0), (.035, 0), (.040, .09), (.036, .09), (.032, .008)], m_zwykly('#e9f0f2', .25, lak=.7), 32, (.22, -.06, .02))
    plaszcz('sc', [(-3, .3, -1), (-.75, .3, -1), (-.75, .3, 2), (-3, .3, 2)], m_zwykly('#d8c9a4', .8)); plaszcz('sc', [(.75, .3, -1), (3, .3, -1), (3, .3, 2), (.75, .3, 2)], m_zwykly('#d8c9a4', .8)); plaszcz('sc', [(-3, .3, -1), (3, .3, -1), (3, .3, 0), (-3, .3, 0)], m_zwykly('#d8c9a4', .8)); lampa('AREA', (-.9, -1.2, 1.3), 24, '#ffd6a0', .6, (0, 0, .1)); lampa('AREA', (1.0, -.7, .5), 5, '#8fb0ff', .5, (0, 0, .1)); kamera((.10, -1.15, .30), (.03, 0, .13), 62, (0, -.1, .1), 2.4)
    return (lambda t: None), [], dict(stop=1, ruch=(1.0, 1.18), para=1)
def zesz(p, prawa='zesz_p.png'):
    p.zz = Zeszyt(None, prawa); p.zz.g.location = (OX + .30, -.225, OZ + .222); p.zz.g.rotation_euler = (.86, 0, pi - .05); p.ol = olowek(None); p.inne = [p.zz.g, p.ol]
def zesz_os(p): m = np.array(p.zz.g.matrix_basis if not bpy.context.view_layer.update() else 0); return m[:3, :3] / np.linalg.norm(m[:3, 0]), m[:3, 3]
def trzyma_zesz(p):
    """lewa dłoń: palce pod okładką, kciuk na kartce, róg zeszytu w widełkach dłoni"""
    A, c = zesz_os(p); X, Y, N = A[:, 0], A[:, 1], A[:, 2]; w, h = p.zz.w, p.zz.h; rog = c - X * w * .93 - Y * h * .40; f = plyta(c - N * .001, X, Y, N, w + .006, h / 2 + .005, .0085); y = nrm(X * .62 + Y * .62 - N * .05); n = rog - y * .062 - N * .032
    P = p.Z; m = wsp(P); g = lambda q: f(q @ m[:3, :3].T + m[:3, 3])
    if not hasattr(P, 'pam'): P.pam = {}
    if 'zesz' not in P.pam: P.pam['zesz'] = zamknij(P, 'l', lok(P, n), lokd(P, y), lokd(P, -N), g, kc=.75, maxp=(.8, .7, .5), maxk=(.9, .6, .5), startk=(-.35, -.25, -.1))[0]
    P.reka('l', lok(P, n), 'luz', lokd(P, y), lokd(P, -N), lokd(P, (1, .25, -.9)), palcowo=P.pam['zesz'])
def pisze(p, t, tempo=1.):
    A, c = zesz_os(p); X, Y, N = A[:, 0], A[:, 1], A[:, 2]; k = c + X * (.050 + .045 * ((t * .5) % 1)) + Y * (.030 + .0025 * fala(t, 23)) + X * .002 * fala(t, 17) + N * (.0115 + .0012 * max(0, fala(t, 11))); d = pisz_(p.Z, 'p', lok(p.Z, k), lokd(p.Z, nrm(-X * .80 + Y * .45 - N * .22)), lokd(p.Z, nrm(N * .62 + X * .30 - Y * .65)), lokd(p.Z, (-1, .1, -.7))); d = wsp(p.Z)[:3, :3] @ d; p.ol.location = k; p.ol.rotation_mode = 'QUATERNION'; p.ol.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y'); trzyma_zesz(p)
dwa('S50', 200., 203.5, lambda p, t: p.halina(t, 'macha' if t > 201.2 else 'zlozone', yaw=klucz(t, (200., .0), (200.3, .18), (202.2, .45)), pitch=-.03, roll=.05, brew=.5, squint=.1, spoj=(klucz(t, (200., 0), (202.2, .3)), .1), usm=.15), lambda p, t: p.zdzisiek(t, yaw=-.35, pitch=.05 + .13 * max(0, fala(t, 6.5)) * (t > 201.4), brew=.3, squint=.2, spoj=(-.3, 0), usm=.25))
def kartkuje(p, t):
    f = ((t - 24.12) / .42); n = math.floor(f); q = gladko(f - n) if 0 <= f < 2 else 0; p.zz.kartka(q); A, c = zesz_os(p); X, Y, N = A[:, 0], A[:, 1], A[:, 2]; fi = q * pi; w = p.zz.w
    brz = c + X * w * .96 * math.cos(fi) + N * (.014 + w * .90 * math.sin(fi)) - Y * .055; y = nrm(-X * .75 + Y * .55 - N * (.35 - .3 * math.sin(fi))); g = nrm(N * .8 + X * .35 - Y * .35); L = .118
    rekaS(p.Z, 'p', brz - y * L + g * .040, 'szczypta', y, g, (-1, .1, -.6)); trzyma_zesz(p); p.ol.location = (0, 5, -5)
def kZesz(): X = OX + .27; kamera((X - .30, -1.55, OZ + .80), (X - .01, -.05, OZ + .37), 54, (X + .05, -.10, OZ + .48), 2.8)
dwa('S12', 24.02, 25.30, lambda p, t: p.halina(t, yaw=.5, pitch=.2, spoj=(.3, -.2), brew=-.3, brewk=-.4), lambda p, t: (p.zdzisiek(t, 'nic', yaw=.0, pitch=.26, spoj=(-.1, -.5), brew=.4), kartkuje(p, t)), kZesz, extra=zesz, szer=False)
dwa('S13', 25.30, 28.12, lambda p, t: p.halina(t, 'wskazL', yaw=.62, pitch=-.02, brew=-.2, brewk=-.9, squint=.15, spoj=(.3, 0), wych=.05, wsk=(.8, -.05, .28 + .08 * fala(t, 16))), lambda p, t: p.zdzisiek(t, yaw=-.32, pitch=.12 + .12 * gladko((t - 25.8) / .4), roll=.10, brew=.6, brewk=.7, spoj=(-.25, .1), usm=-.3), lambda: kBok(1))
@uj('S14', 28.12, 30.25)
def _():
    d = dol(); sw_mar(); kamera((MX - .6, MY + 3.6, 1.0), (MX + .08, MY, 1.16), 46, (MX, MY, 1.5), 2.2)
    G = GolabG(); kot(MX - 1.0, MY - .1, .045, pi - .9, s=1.35)
    def a(t):
        q = clamp((t - 29.05) / .12) * (1 - .6 * clamp((t - 29.5) / .3)); d.mariusz(t, 'krocze', siku=1 if t < 29.05 or t > 29.75 else .25, pitch=-.32 + .16 * q, brew=.8, brewk=.9 * (1 - q), squint=.1, szer=.7 * q, spoj=(0, .5 * q))
        c = G.siad(d.M, t)
        if t < 29.05: u = (29.05 - t) / .75; G.lot(c + V(1.3 * u, .5 * u, .75 * u ** 1.5), t, pi / 2 + .3) if u < 1.3 else G.lot(V(0, 30, 0), t, 0)
        elif t < 29.2: G.skrzydla(.9 * math.sin(t * 55))
    return a, [d.M.g, G.g], dict(ruch=(1.0, 1.08))
def oknoM(kam):
    oswietlenie(); blok(range(-1, 3), 5, pomin=((1, 3),)); x, z = OKM['x'], OKM['z']; w = pusty('wn', None); [plaszcz('sc', P, m_obraz('tapeta.png', .85, (2, 1.4))) for P in ([(x - 1.6, 2.6, z - 1), (x + 1.6, 2.6, z - 1), (x + 1.6, 2.6, z + 1.7), (x - 1.6, 2.6, z + 1.7)], [(x - 1.6, .3, z - 1), (x - 1.6, 2.6, z - 1), (x - 1.6, 2.6, z + 1.7), (x - 1.6, .3, z + 1.7)], [(x + 1.6, 2.6, z - 1), (x + 1.6, .3, z - 1), (x + 1.6, .3, z + 1.7), (x + 1.6, 2.6, z + 1.7)])]; plaszcz('suf', [(x - 1.6, .3, z + 1.7), (x + 1.6, .3, z + 1.7), (x + 1.6, 2.6, z + 1.7), (x - 1.6, 2.6, z + 1.7)], m_zwykly('#e9e1cf', .8)); lampa('AREA', (x + .2, 1.3, z + 1.55), 60, '#ffd7a2', .8, (x, 1.2, z)); toczone('kl', [(.05, 0), (.16, -.12), (.17, -.13)], m_swieci('#ffe2ac', 3), 28, (x + .5, 1.9, z + 1.5)); rama_okna(x, z + .71, 1.5, 1.42, .10, otwarte=True); pudlo('parz', 1.64, .20, .03, m_zwykly('#b9b2a2', .5), (x, -.07, z - .005), faz=.006); f = m_obraz('firanka.png', .9, (1, 1), alfa=True); [zaslona('fir', x + q * .75, x + q * .50, z, z + 1.42, .24, f, 4, .03, marsz=.3) for q in (-1, 1)]; [donica(x + q * .60, -.05, z + .01, i + 2, .8) for i, q in enumerate((-1, 1))]; pudlo('regal', .9, .3, 1.5, m_zwykly('#6e3f22', .3, lak=.6, szumk=.3), (x - .8, 2.4, z + .1), faz=.01); obraz = pudlo('ob', .7, .04, .5, m_zwykly('#a8803a', .35, met=.5), (x + .7, 2.57, z + .8), faz=.012); pudlo('ob', .6, .045, .4, m_zwykly('#3f6f8a', .6, szumk=.5, sk=4), (x + .7, 2.565, z + .8), faz=0)
    M_ = Mama(); za_sciana(M_, z); M_.g.location = (x, .10, z + .345); swiatla_okna((x, -.1, z + .5)); skrzynka(x, z); kam(x, z); return M_, x, z
def mama(M_, x, z, t, reka=None, yaw=.0, pitch=.28, wych=0, **k):
    m = usta('A', t); e = m.get('open', 0); M_.g.location = (x, .13 - wych, z + .345 + .012 * e); M_.g.rotation_euler = (.20 + wych * .6 + .01 * fala(t, 1.4), 0, 0); M_.glowa(yaw=yaw + .04 * fala(t, 6) * e, pitch=pitch - .10 * e, roll=.03 * fala(t, 2), usta=m, brew=-.2 + .3 * e, brewk=-.8, squint=.1, mrug=mrug(t, 4), **k); rekaS(M_, 'l', (x + .10, -.10, z + .05), 'plask', (-.8, -.5, -.1), (0, -.2, 1), (1, .1, -.3))
    if reka: reka()
    else: rekaS(M_, 'p', (x - .28, -.24, z + .40 + .03 * fala(t, 13)), 'wskaz', (-.55, -.7, -.35), (.1, -.2, 1), (-1, .2, -.8))
kM = lambda x, z: kamera((x - .55, -2.35, z - .10), (x - .02, 0, z + .40), 52, (x, -.05, z + .5), 2.4)
@uj('S15', 30.25, 31.88)
def _():
    M_, x, z = oknoM(kM); return (lambda t: mama(M_, x, z, t, yaw=-.12, wych=.04)), [M_.g], dict(ruch=(1.0, 1.06))
@uj('S16', 31.88, 32.90)
def _():
    d = dol(); sw_mar(); kamera((MX + .40, MY + 1.75, 1.42), (MX + .02, MY, 1.66), 50, (MX, MY - .0, 1.68), 2.4); lampa('AREA', (MX + .2, MY + 1.8, 2.2), 8, '#ffe0b0', .5, (MX, MY, 1.6))
    G = GolabG()
    def a(t): d.mariusz(t, 'woła', pitch=-.12, brew=.5, brewk=-.3, spoj=(0, .1 + .4 * (t > 32.55))); G.siad(d.M, t)
    return a, [d.M.g, G.g], dict(ruch=(1.0, 1.08))
dwa('S17', 32.90, 36.10, lambda p, t: p.halina(t, 'zlozone' if t < 34.6 else 'wskazL', yaw=klucz(t, (32.9, .25), (33.9, .25), (34.2, .45)), pitch=klucz(t, (33.9, .15), (34.2, .0)), brew=-.1, squint=.25, spoj=(.35, 0), usm=.2, roll=-.05, wsk=(.8, -.1, .25)), lambda p, t: p.zdzisiek(t, 'zlozone' if t < 34.7 else 'drapie', yaw=klucz(t, (34.2, .1), (34.6, .42)), pitch=klucz(t, (34.2, .15), (34.6, .05)), brew=.4, brewk=.6, spoj=(klucz(t, (34.2, 0), (34.5, .45)), klucz(t, (34.2, 0), (34.5, .3))), usm=-.1))
solo('S18', 36.10, 37.30, 'z', lambda p, t: p.zdzisiek(t, yaw=-.12, pitch=.22, brew=.6, brewk=.9, spoj=(-.3, .35), usm=-.2), kZ)
@uj('S19', 37.30, 38.58)
def _():
    oswietlenie(); blok(range(-1, 2), 1, pomin=()); wejscie(); lampa('AREA', (.6, -1.3, 2.2), 14, '#ffd09a', .5, (1.17, 0, 1.55)); C = [('#d8322a', -.05, .30), ('#2f62c8', -.015, .38), ('#e2b72e', .02, .26), ('#3f9a4a', .055, .34)]; K = []; X0 = 1.17
    for k, x, l in C: K.append((rura('kab', np.zeros((30, 3)) + np.arange(30)[:, None] * V(0, 0, -.01), .0042, m_zwykly(k, .4, lak=.3), 10), x, l)); 
    isk = kula('iskra', .012, m_swieci('#bfe0ff', 60), None, (X0, -.1, 1.3), seg=12); li = lampa('POINT', (X0, -.12, 1.3), 0, '#a8d0ff', .02); kamera((X0 - .28, -1.05, 1.52), (X0 - .01, 0, 1.47), 62, (X0, -.05, 1.5), 2.6)
    def a(t):
        for i, (o, x, l) in enumerate(K): w = .03 * fala(t, 3.1, i) ; P = krzywa([(X0 + x, -.03, 1.470), (X0 + x * 1.2, -.065, 1.45), (X0 + x * 1.7 + w * .5, -.07, 1.45 - l * .5), (X0 + x * 1.5 + w, -.06 - .02 * i, 1.45 - l)], 30); v = rura_v(P, np.full(30, .0042), 10); o.data.vertices.foreach_set('co', np.vstack([v, o_k(o, v)]).ravel()) if len(o.data.vertices) != len(v) else None; ustaw(o, v) if len(o.data.vertices) == len(v) else o.data.update()
        b = hsh(int(t * 12)) > .55; e = K[0]; q = V(X0 - .075 + .03 * fala(t, 3.1), -.06, 1.15); isk.location = q + V(0, 0, .0) if b else V(0, 9, 0); li.location = q; li.data.energy = 3. * b
    return a, [o for o, _, _ in K] + [isk], dict(ruch=(1.0, 1.10), pelne=1)
def o_k(o, v): n = len(o.data.vertices) - len(v); return np.tile(v[-1], (n, 1))
solo('S20', 38.58, 42.05, 'h', lambda p, t: p.halina(t, 'macha' if t < 40.4 else 'broda', yaw=klucz(t, (40.2, .30), (40.5, -.05)), pitch=klucz(t, (40.2, 0), (40.5, .08)), roll=klucz(t, (40.2, 0), (40.5, -.10)), brew=.3, spoj=(klucz(t, (40.2, .2), (40.5, 0)), 0), squint=klucz(t, (40.2, 0), (40.5, .3))), lambda: kH(.18))
solo('S21', 42.05, 44.32, 'z', lambda p, t: p.zdzisiek(t, yaw=klucz(t, (42.4, -.1), (42.8, .10)), pitch=.02, roll=.04, brew=klucz(t, (42.6, .1), (43.0, .6)), spoj=(klucz(t, (42.4, 0), (42.7, .3)), klucz(t, (42.4, 0), (42.7, .4))), usm=.55 * gladko((t - 43.2) / .4), squint=.35 * gladko((t - 43.2) / .4)), kZ)
@uj('S22', 44.32, 46.30)
def _():
    d = lorn('g', mm=82, cel=(MX, MY, 1.28))
    G = GolabG(); K_ = kot(MX - .75, MY + .55, .045, pi * .62, s=1.35)
    def a(t): d.mariusz(t, 'grzebie', pitch=.30, yaw=.2, brew=.2, brewk=-.3, spoj=(0, -.4)); d.t.location = V(.20, -.36, -.20); d.t.rotation_euler = (.1 * fala(t, 7), .1 * fala(t, 6), .2); G.siad(d.M, t)
    return a, [d.M.g, G.g], dict(lornetka=1, ruch=(1.0, 1.10))
def spi(p, t):
    c = clamp((t - 47.42) / .10); o = .5 + .5 * fala(t, 5.2); p.zdzisiek(t, 'lornetka', yaw=.0, pitch=.40 - .30 * c, roll=.30 * (1 - c), us=dict(open=.18 + .38 * o * (1 - c), round=.5), brew=.9 * c)
def szturcha(p, t): c = math.sin(clamp((t - 47.32) / .30) * pi); p.halina(t, 'lornetka', yaw=.12, pitch=.20, roll=.10 * c, brew=.6 + .2 * fala(t, 5), brewk=-.6); p.H.g.location = V(*p.H.g.location) + V(.10 * c, 0, 0)
dwa('S23', 46.30, 47.85, szturcha, spi, ruch=(1.0, 1.10))
solo('S24', 47.85, 48.58, 'z', lambda p, t: p.zdzisiek(t, 'lornetka', yaw=.05, pitch=klucz(t, (47.85, .02), (47.95, .18)), brew=.35), kZ)
@uj('S25', 48.58, 49.60)
def _():
    d = dol(); sw_mar(1.15); kamera((MX - 1.5, MY + 4.6, 1.75), (MX - .34, MY + .08, .80), 105, (MX - .38, MY + .1, .9), 2.8); lampa('AREA', (MX - .9, MY + 1.6, 2.0), 6, '#ffe6b8', .4, (MX - .38, MY + .1, .9))
    def a(t): d.mariusz(t, 'dol', pitch=.3, yaw=.2); d.t.rotation_euler = (.06 * fala(t, 4), .06 * fala(t, 3.3), .25)
    return a, [d.M.g], dict(lornetka=1, ruch=(1.0, 1.15, 1), cel=1)
solo('S26', 49.60, 52.68, 'h', lambda p, t: p.halina(t, 'wskaz' if t < 51.0 else 'macha', yaw=klucz(t, (50.9, .2), (51.2, .34)), pitch=klucz(t, (50.9, .16), (51.2, -.02)), brew=.55, szer=.45, spoj=(.2, 0), wsk=(.2, -.75, -.4), wych=.03), lambda: kH(.20, 56))
solo('S27', 52.68, 53.78, 'z', lambda p, t: p.zdzisiek(t, yaw=0, pitch=.10, brew=-.7, brewk=-.8, squint=.45, spoj=(klucz(t, (52.72, -.45), (52.80, -.45), (52.86, 0)), 0), mrugn=0), lambda: kZ(-.05, 74), ruch=(1.0, 1.18))
solo('S28', 53.78, 55.25, 'h', lambda p, t: p.halina(t, 'zlozone', yaw=.30, pitch=.05 + .10 * max(0, math.sin((t - 53.9) * 7)) * (t < 54.9), brew=.1, squint=.3, spoj=(.3, 0), usm=.35), kH)
dwa('S29', 55.25, 57.10, lambda p, t: p.halina(t, yaw=.52, pitch=.22, spoj=(.2, -.3), brew=.2, usm=.1), lambda p, t: (p.zdzisiek(t, 'nic', yaw=.0, pitch=.24, spoj=(-.15, -.5), brew=.1, squint=.15), pisze(p, t)), kZesz, extra=zesz, szer=False)
@uj('S30', 57.10, 59.98)
def _():
    oswietlenie(); pudlo('pod', 1.2, .8, .06, m_tkanina('#ffffff', 900., .2, .4, plik='poduszka.png', sk=(1.0, 1.)), (0, 0, -.045), faz=.02); z = Zeszyt(None, 'zesz_p00.png'); P_ = Zdzisiek(spodnie=False); P_.g.location = (.10, -.53, .33); P_.g.rotation_euler = (.12, 0, pi); P_.glowa(); ol = olowek(None); im = [bpy.data.images.load(os.path.abspath(TU + f'/../blend3d/tex/zesz_p{i:02d}.png')) for i in range(33)]; n = [q for q in z.st[1].data.materials[0].node_tree.nodes if q.type == 'TEX_IMAGE'][0]; lampa('AREA', (-.5, .1, .7), 5.5, '#ffd6a0', .4, (0, 0, 0)); lampa('AREA', (.7, -.4, .5), 1.6, '#8fa8ff', .4, (0, 0, 0)); kamera((.09, -.36, .40), (.062, -.012, 0), 50, (.075, -.02, .01), 4.); bpy.context.scene.camera.data.clip_start = .16; PX = 900 / .150
    def a(t):
        f = clamp((t - 57.2) / 2.45); i = int(f * 32); n.image = im[i]; L = [(0, 5, 4, .33), (5, 22, 5, .36), (22, 32, 6, .28)]; 
        for q0, q1, li, dl in L:
            if i <= q1: break
        u = clamp((f * 32 - q0) / (q1 - q0)); X = (130 + u * dl * 1500) / 900 * .150; Y = .100 - (150 + li * 74 + 6) / 1200 * .200; k = V(X + .0012 * fala(t, 47), Y + .004 * fala(t, 39) + .004, .0125 + .001 * abs(fala(t, 20))); d = wsp(P_)[:3, :3] @ pisz_(P_, 'p', lok(P_, k), lokd(P_, V(-.66, .72, -.16)), lokd(P_, V(.62, .30, .70)), lokd(P_, (1, -.2, -.3))); ol.location = k; ol.rotation_mode = 'QUATERNION'; ol.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y')
    return a, [], dict(ruch=(1.0, 1.05), pelne=1)
# ---------- SKARPETA ----------
@uj('S31', 59.98, 61.50)
def _():
    M_, x, z = oknoM(lambda x, z: kamera((x - .75, -2.6, z - .25), (x - .06, 0, z + .42), 48, (x, -.05, z + .5), 2.4)); sk = skarpeta(None); sk.scale = (1.35,) * 3
    def a(t):
        k = klucz(t, (60.0, 0), (60.85, 1), (61.12, 2)); A, B, C = V(x - .30, -.16, z + .42), V(x - .30, .02, z + .88), V(x - .34, -.42, z + .62); n = A + (B - A) * min(k, 1) if k < 1 else B + (C - B) * (k - 1); leci = clamp((t - 61.10) / .40)
        y = nrm(V(.35, -.55 if k < 1.3 else -1., .35 if k < 1.3 else .1)); gb = nrm(V(-.75, -.45, .35))
        def dl():
            if leci == 0: skarpS(M_, 'p', sk, n, y, gb, (-1, .2, -.5), wah=-.35 * math.sin(clamp((t - 60.75) / .4) * pi))
            else: rekaS(M_, 'p', n - y * .09, 'otwarta', nrm(V(.1, -1., .25)), (-.2, -.2, 1), (-1, .2, -.5))
        mama(M_, x, z, t, dl, yaw=-.12, wych=.05 * max(0, k - 1))
        if leci: sk.location = C + leci * V(-1.6, -1.2, .10) + V(0, 0, -.9 * leci ** 2); sk.rotation_mode = 'XYZ'; sk.rotation_euler = (leci * 6, leci * 3, .3)
    return a, [M_.g, sk], dict(ruch=(1.0, 1.04), pelne=0)
@uj('S32', 61.50, 63.00)
def _():
    oswietlenie(); blok(range(-1, 4), 5); g = skarpeta(None); lampa('AREA', (-1.2, -7.4, 8.6), 16, '#ffd2a0', .6, (.6, -6.2, 7.6)); lampa('AREA', (2, -6.4, 8.0), 8, '#86a4ff', .6, (.6, -6.2, 7.6)); kamera((.5, -7.6, 7.25), (.6, -6.2, 7.56), 60, (.6, -6.2, 7.6), 2.)
    def a(t): u = (t - 61.5) / 1.5; g.location = (.6 + .16 * (.5 - u), -6.2, 7.62 + .10 * math.sin(u * pi)); g.rotation_euler = (u * 5.2 + .6, u * 2.4 - .3, .5 + u * 1.2)
    return a, [g], dict(ruch=(1.0, 1.05), wolno=1)
dwa('S33', 63.00, 64.22, lambda p, t: p.halina(t, 'zlozone', yaw=klucz(t, (63., .55), (64.2, .25)), pitch=klucz(t, (63., -.42), (64.2, .20)), brew=.8, szer=.8, spoj=(.2, klucz(t, (63., .5), (64.2, -.4))), mrugn=0), lambda p, t: p.zdzisiek(t, yaw=klucz(t, (63., .45), (64.2, .10)), pitch=klucz(t, (63., -.42), (64.2, .22)), brew=.9, szer=.8, us=dict(open=.45, round=.6), spoj=(.2, klucz(t, (63., .5), (64.2, -.4))), mrugn=0), lambda: kamera((OX + .05, -2.0, OZ + .60), (OX, 0, OZ + .42), 45, (OX, -.05, OZ + .5), 2.6), ruch=(1.0, 1.08))
UD = 64.62
@uj('S34', 64.22, 65.02)
def _():
    d = dol(); sw_mar(); sk = skarpeta(None); kamera((MX + .45, MY + 2.7, 1.25), (MX, MY, 1.72), 50, (MX, MY, 1.7), 2.4)
    G = GolabG(); L = piorka()
    def a(t):
        e = max(0, t - UD); u = math.exp(-e * 7) * math.sin(min(e * 26, pi)) if e > 0 else 0; q = clamp(e / .10); d.mariusz(t, 'woła' if t < UD else 'dol', pitch=-.30 + .48 * u + .20 * q, roll=.12 * q, us=dict(open=.6 if e == 0 else .25, wide=.5 * q, round=.3 * (1 - q)), mrugn=q if e < .28 else .6, squint=.6 * q, brew=.7 * (1 - q) - .5 * q, brewk=-.6 * q, skok=-.05 * u); top = V(MX, MY + .03, 1.905)
        if e == 0: sk.location = top + V(-.02, .05, 1) * V(1, 1, 7.5 * (UD - t)) ; sk.rotation_euler = (t * 9, t * 5, 0)
        else: sk.location = top + V(.75 * e, .9 * e, 1.7 * e - 4.9 * e * e); sk.rotation_euler = (e * 14, e * 9, 0); 
        w = max(0, 1 - e / .10) if e > 0 else 0; sk.scale = (1.35 * (1 + .5 * w), 1.35 * (1 + .5 * w), 1.35 * (1 - .45 * w)); c = G.siad(d.M, t); v = max(0, t - UD + .10); lec_piorka(L, top, e)
        if v > 0: G.lot(c + V(-1.5 * v, .8 * v, 2.6 * v), t, pi + 1.1)
    return a, [d.M.g, sk, G.g] + L, dict(ruch=(1.0, 1.0), uderz=UD)
@uj('S35', 65.02, 66.02)
def _():
    d = dol(); sw_mar(); kamera((MX - .30, MY + 1.7, 1.50), (MX - .02, MY, 1.62), 52, (MX, MY + .05, 1.68), 2.4); lampa('AREA', (MX - .2, MY + 1.8, 2.2), 8, '#ffe0b0', .5, (MX, MY, 1.6)); L = piorka(9)
    def a(t):
        m = usta('M', t); b = 1 - gladko((t - 65.86) / .10); m['open'] = min(1.15, m.get('open', 0) * 1.45 + .20 * b); m['wide'] = max(m.get('wide', 0), .75 * b); w = t - 65.02
        d.mariusz(t, 'glowa', pitch=-.06 - .16 * math.exp(-w * 5) + .10 * b * fala(t, 13), yaw=.16 * b * fala(t, 9), roll=.08 + .16 * b * fala(t, 8, 1), brew=.25, brewk=-1.3, squint=.45 + .55 * b, spoj=(.35 * fala(t, 9), .25 * fala(t, 9, 1.6)), us=m); lec_piorka(L, (MX, MY + .1, 1.95), t - UD)
    return a, [d.M.g] + L, dict(ruch=(1.0, 1.10), gwiazdki=1)
dwa('S36', 66.02, 68.10, lambda p, t: p.halina(t, 'wskaz', yaw=.22, pitch=.12 + .04 * fala(t, 15), brew=.5, squint=.35, usm=.6, spoj=(.2, 0), wsk=(.3, -.8, -.4)), lambda p, t: p.zdzisiek(t, yaw=.1, pitch=.24, brew=.8, szer=.4, us=dict(open=.25, round=.7)))
solo('S37', 68.10, 70.55, 'h', lambda p, t: p.halina(t, 'zlozone' if t < 69.3 else 'macha', yaw=klucz(t, (68.7, .05), (69.1, .34)), pitch=-.04, brew=.5, squint=.3, usm=.45, spoj=(.2, .2)), kH)
solo('S38', 70.55, 74.18, 'z', lambda p, t: p.zdzisiek(t, 'drapie', yaw=klucz(t, (72.3, .15), (72.8, -.30)), pitch=.10, roll=.08, brew=.4, brewk=.9, spoj=(klucz(t, (72.3, .1), (72.8, -.35)), 0), usm=-.35), kZ)
dwa('S39', 74.18, 76.62, lambda p, t: p.halina(t, 'wskazL', yaw=.60, pitch=-.03, brew=-.3, brewk=-1., squint=.1, spoj=(.3, 0), wych=.05, wsk=(.8, -.05, .28 + .09 * fala(t, 17))), lambda p, t: p.zdzisiek(t, yaw=-.15, pitch=.20, brew=.5, brewk=.8, spoj=(-.4, .1), usm=-.3), lambda: kBok(1))
dwa('S40', 76.62, 78.45, lambda p, t: p.halina(t, yaw=klucz(t, (77.3, .50), (77.6, .05)), pitch=.04, brew=-.35, brewk=-.4, squint=.5, spoj=(klucz(t, (77.3, .3), (77.6, 0)), 0)), lambda p, t: p.zdzisiek(t, yaw=klucz(t, (76.7, -.1), (77.5, -.05), (77.9, .35)), pitch=klucz(t, (77.5, .1), (77.9, .30)), brew=.6, brewk=.9, spoj=(klucz(t, (77.5, -.3), (77.9, .3)), 0), usm=-.2))
@uj('S41', 78.45, 80.45)
def _():
    d = dol(); sw_mar(1.15); sk = skarpeta(None); sk.scale = (1.35,) * 3; d.rot = pi - .52; kamera((OX + .5, -.5, OZ + .5), (MX - .05, MY, 1.18), 74, (MX, MY, 1.6), 3.2); K_ = Kot(); bez_pora(d)
    def a(t): d.mariusz(t, 'skarpeta', pitch=-.52, yaw=0, brew=-.3, brewk=-.9, squint=.15); W = swiat(d.M, d.M.D['p'].punkt((0, .07, -.035))); sk.location = W; sk.rotation_euler = (.5, .3 + .1 * fala(t, 9), .4); u = t - 78.45; K_.idz(MX + .95 - 1.05 * u, MY + .62, -pi / 2 + pi, u * 14) if 0 else K_.idz(MX - .95 + 1.05 * u, MY + .62, pi / 2, u * 14)
    return a, [d.M.g, sk, K_.g], dict(ruch=(1.0, 1.04))
@uj('S42', 80.45, 82.62)
def _():
    oswietlenie(); blok(range(-3, 2), 4, pomin=((-1, 1),)); pokoj(); p = Para('hz'); swiatla_okna(); f = m_obraz('firanka.png', .9, (1, 1), alfa=True); kDwa(); q = [siatka('fir', np.zeros((160 * 30, 3)), siec(160, 30), f, uv=np.stack([np.repeat(np.linspace(0, 2., 160), 30), np.tile(1 - np.linspace(0, 1, 30), 160)], -1)) for _ in (0, 1)]
    def a(t):
        s = gladko((t - 80.50) / .28); zz = gladko((t - 80.58) / .30); p.halina(t, yaw=-.2 * s, pitch=-.1 * s, brew=1, szer=1, us=dict(open=.4, round=.8), mrugn=0); p.zdzisiek(t, yaw=.2 * s, pitch=-.1 * s, brew=1, szer=1, us=dict(open=.4, round=.8), mrugn=0)
        for P, x in ((p.H, -1), (p.Z, 1)): P.g.location = V(*P.g.location) + V(x * .10, .55, -.75) * s
        for o, z in zip(q, (-1, 1)):
            dr = .020 * math.exp(-max(0, t - 80.9) * .7) * (t > 80.6); u, w = np.meshgrid(np.linspace(0, 1, 160), np.linspace(0, 1, 30), indexing='ij'); b = .60 - .64 * zz; X = OX + z * (.95 + (b - .95) * u) + dr * np.sin(w * 9 + t * 34 + z) * w; Y = .24 + .03 * np.sin(u * 9 * 2 * pi) * (.5 + .5 * w) + dr * 1.3 * np.sin(u * 14 + t * 41) * w; ustaw(o, np.stack([X, Y, OZ + 1.42 - 1.42 * w], -1))
    return a, [p.H.g, p.Z.g] + q, dict(ruch=(1.0, 1.06))
@uj('S43', 82.62, 85.25)
def _():
    tlo('#4a6cae', '#e2ae9c', .5); pokoj(.20); f = m_obraz('firanka.png', .9, (1, 1), alfa=True); zaslona('fir', OX - 1, OX + 1, PZ + .9, OZ + 1.42, .24, f, 14, .03, 200); blok_daleki(-36); H = Halina(); Z = Zdzisiek(); H.g.location = (OX - .23, .72, PZ + 1.0); Z.g.location = (OX + .24, .74, PZ + 1.02); lampa('AREA', (OX - .9, 2.0, PZ + 1.7), 9, '#ffcf98', .5, (OX, .7, PZ + 1.15)); lampa('AREA', (OX + .3, .35, PZ + 2.2), 12, '#8fa8ff', .5, (OX, .8, PZ + 1.1)); kamera((OX + .05, 2.15, PZ + 1.30), (OX, .7, PZ + 1.10), 50, (OX, .75, PZ + 1.2), 2.8)
    def a(t):
        m = usta('H', t); n = usta('Z', t); H.g.rotation_euler = (.12, 0, pi - .22); Z.g.rotation_euler = (.12, 0, pi + .22); H.glowa(yaw=-.25, pitch=.02, usta={**m, 'open': m.get('open', 0) * .6}, brew=.6, szer=.5, spoj=(-.4 + .1 * fala(t, 3), .1), mrug=mrug(t, 1)); k = gladko((t - 83.9) / .25); Z.glowa(yaw=.28, pitch=-.02, usta={**n, 'open': n.get('open', 0) * .6}, brew=.5 + .5 * k, brewk=.6, szer=.4 + .6 * k, spoj=(.4 - .6 * k, .1), mrug=mrug(t, 2) * (1 - k)); H.reka('p', (-.12, -.26, -.10), 'wskaz', (.25, -.1, 1), (0, 1, 0), (-1, .1, -.8)); H.reka('l', (.20, -.22, -.24), 'luz', (-.8, -.3, .4), (.2, -.9, .3), (1, .3, -.5)); Z.reka('l', (.16, -.24, -.18 + .01 * k), 'luz', (-.6, -.2, .8), (0, -1, .2), (1, .2, -.7)); Z.reka('p', (-.20, -.22, -.26), 'luz', (.8, -.3, .4), (-.2, -.9, .3), (-1, .3, -.5))
    return a, [H.g, Z.g], dict(ruch=(1.0, 1.08), ciemno=1)
# ---------- DOMOFON ----------
UX, UY, UZ = PX1, 1.35, PZ + 1.42
@uj('S44', 85.25, 86.60)
def _():
    pokojN(); g, s = unifon((UX, UY, UZ), -pi / 2); lampa('AREA', (UX - 1.1, UY + .7, UZ + .5), 9, '#ffd9a8', .4, (UX, UY, UZ)); kamera((UX - .62, UY + .22, UZ + .04), (UX, UY, UZ - .02), 60, (UX - .03, UY, UZ), 2.8); kabel([(UX - .015, UY, UZ - .10), (UX - .03, UY + .02, UZ - .30), (UX - .02, UY - .02, UZ - .8)])
    def a(t): b = 1 if ((t - 85.3) % .62) < .42 else 0; s.location = (.003 * fala(t, 90) * b, -.045 - .002 * b, .004 * abs(fala(t, 70)) * b); s.rotation_euler = (0, .035 * fala(t, 80) * b, 0)
    return a, [s], dict(ruch=(1.0, 1.10), dzwon=1)
@uj('S45', 86.60, 88.35)
def _():
    oswietlenie(); podworko(); blok(range(-1, 2), 1); wejscie(); d = Dol(.62, -.98, pi - .62); d.M.g.location[2] = 1.62; bez_pora(d); lampa('AREA', (.0, -.5, 2.3), 9, '#ffd09a', .4, (.7, -.9, 1.7)); lampa('AREA', (2.6, -2.0, 2.2), 14, '#86a4ff', .8, (.7, -.9, 1.6)); lampa('AREA', (1.15, .02, 2.25), 13, '#fff0dc', .35, (.66, -.86, 1.68)); kamera((1.75, -.12, 1.68), (.70, -.86, 1.62), 38, (.70, -.90, 1.7), 2.6)
    def a(t): d.mariusz(t, 'dol', pitch=.02, yaw=-.10, brew=.5, brewk=.7, us=usta('D', t), usm=.15)
    return a, [d.M.g], dict(ruch=(1.0, 1.06))
def przy(kam, sam=False):
    pokojN(); H = Halina(); g, s0 = unifon((UX, UY - .52 if not sam else UY + .55, UZ), -pi / 2, False); Z = None if sam else Zdzisiek(); lampa('AREA', (UX - 1.7, UY + 1.0, PZ + 1.9), 20, '#ffd9a8', .7, (UX - .4, UY, PZ + 1.5)); lampa('AREA', (UX - 1.2, UY - .9, PZ + 1.7), 6, '#8fa8ff', .6, (UX - .4, UY, PZ + 1.5)); s = sluch(None); kam(); return H, Z, s
def sluchH(H, s, t, q='l'):
    """słuchawka przy uchu, dłoń obejmuje uchwyt"""
    z = 1 if q == 'l' else -1; m = np.array(H.gl.g.matrix_world); A = np.stack([nrm(m[:3, i]) for i in range(3)], 1); e = H.ucho * V(z, 1, 1); W = lambda p: m[:3, 3] + A @ (np.array(p, float) - H.hc); d = nrm(V(-z * .30, -.62, -.95)); c = e + V(z * .030, 0, 0) + d * .088; os_ = nrm(A @ d); b = nrm(A @ V(z, 0, 0)); b = nrm(b - (b @ os_) * os_); a = np.cross(-os_, b); s.rotation_mode = 'QUATERNION'; s.rotation_quaternion = Matrix(np.stack([a, -b, -os_], 1).tolist() if np.linalg.det(np.stack([a, -b, -os_], 1)) > 0 else np.stack([-a, -b, -os_], 1).tolist()).to_quaternion(); C = W(c); s.location = C
    chwycS(H, q, C + b * .013, os_, .0165, nrm(A @ V(z * .05, -.42, .90)), b, nrm(A @ V(z * .55, -.35, -1)), klucz='sluch', kc=.55, wzd=-.006)
@uj('S46', 88.35, 89.72)
def _():
    H, Z, s = przy(lambda: kamera((UX - 1.95, UY + .15, PZ + 1.50), (UX - .45, UY, PZ + 1.40), 48, (UX - .45, UY, PZ + 1.55), 2.8)); H.g.location = (UX - .42, UY + .24, ZH); Z.g.location = (UX - .46, UY - .24, ZH + .03)
    def a(t):
        H.g.rotation_euler = (.04, 0, -pi / 2 + .25); Z.g.rotation_euler = (.06, 0, -pi / 2 - .28); k = gladko((t - 88.9) / .3); H.glowa(yaw=-.35 * k, pitch=.02, brew=.7, szer=.5, spoj=(-.3 * k, .1), usta=dict(open=.12 + .2 * k), mrug=mrug(t, 1)); Z.glowa(yaw=.35 * k, pitch=.05, roll=-.06, brew=.8, szer=.6, spoj=(.4 * k, 0), usta=dict(open=.15), mrug=mrug(t, 2)); bpy.context.view_layer.update(); sluchH(H, s, t); H.reka('p', (-.20, -.24, -.26), 'luz', (.8, -.3, .3), (-.1, -.9, .3), (-1, .3, -.5)); Z.reka('l', (.30, -.10, -.42), 'luz', (-.1, -.3, -1), (.9, 0, 0), (.6, .8, 0)); Z.reka('p', (-.30, -.10, -.42), 'luz', (.1, -.3, -1), (-.9, 0, 0), (-.6, .8, 0))
    return a, [H.g, Z.g, s], dict(ruch=(1.0, 1.05), fala=1)
@uj('S47', 89.72, 94.15)
def _():
    H, Z, s = przy(lambda: kamera((UX - 1.75, UY - .15, PZ + 1.58), (UX - .45, UY, PZ + 1.46), 56, (UX - .45, UY, PZ + 1.56), 2.6), True); H.g.location = (UX - .45, UY, ZH)
    def a(t):
        m = usta('H', t); e = m.get('open', 0); H.g.rotation_euler = (.03 * e, .02 * fala(t, 1.6), -pi / 2 - .10 + .04 * fala(t, 1.3)); H.g.location = (UX - .45, UY, ZH + .008 * e); H.glowa(yaw=.08 * fala(t, 1.5), pitch=-.02, roll=.12 + .04 * fala(t, 1.8), usta={**m, 'smile': m.get('smile', 0) + .55}, brew=.55, squint=.28, spoj=(-.1, .1), mrug=max(mrug(t, 1), gladko((t - 90.35) / .1) * (1 - gladko((t - 90.55) / .1)))); bpy.context.view_layer.update(); sluchH(H, s, t)
        if t < 92.2: H.reka('p', (-.205, -.08 + .012 * fala(t, 6), .135 + .012 * fala(t, 6, 1)), 'szczypta', (.40, .10, .9), (-.8, -.5, .2), (-1, .1, -.6))
        else: H.reka('p', (-.24, -.26, -.06 + .02 * fala(t, 4)), 'otwarta', (-.2, -.4, .9), (0, 1, .3), (-.9, .3, -.8))
    return a, [H.g, s], dict(ruch=(1.0, 1.10))
@uj('S48', 94.15, 98.3)
def _():
    p = okno('hz'); zesz(p); kamera((OX + .03, -2.75, OZ + .50), (OX, 0, OZ + .74), 50, (OX, -.12, OZ + .5), 3.2); p.halina(3, 'lornetka', yaw=0, pitch=.02, us=dict(open=.12, smile=.6), brew=.5); p.zdzisiek(3, 'nic', yaw=-.05, pitch=.0, us=dict(smile=.35), brew=.45, spoj=(0, .1), mrugn=0); pisze(p, 3)
    return (lambda t: p.zdzisiek(t, 'nic', yaw=-.05 + .12 * math.sin(t * 1.3), pitch=.02, roll=.05 * fala(t, 1.9), us=None if t < 98.2 else dict(smile=.35), brew=.45, spoj=(0, .1))), [p.Z.g], dict(ruch=(1.0, 1.04), plansza='pytanie')
@uj('S49', 98.3, 103.3)
def _(): return None
