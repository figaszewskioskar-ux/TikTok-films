"""Reszta odcinka: od „Duchy?” do karty."""
from ujecia_r import *; from plan import I5, I7; from rekw_n import *; import sety as _SE; from ujecia_n import Lecace; from ujecia_r import _rv
LU = ((-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5))
def lewa(p, x=.24, y=-.17, z=.16): rekaS(p.H, 'l', (OX + x, y, OZ + z), 'luz', *LU)
def otwarte(p, t, q='p', x=.27, z=.33, f=3.): s = -1 if q == 'p' else 1; rekaS(p.H, q, (OX + s * x, -.20, OZ + z + .02 * fala(t, f, x * 9)), 'otwarta', (s * .35, -.75, .6), (0, .55, .85) if 0 else (s * .1, .6, -.8), (s, .3, -.8))   # dłoń wnętrzem do góry: „no i co?”
def H(n, kam, f, ruch=(1.0, 1.06), bez=False, **op):
    if n not in CZ: return
    a0, b0 = CZ[n]
    def g():
        p = okH(szer=False); bez and [setattr(o, 'hide_render', True) for o in p.H.gl.g.children_recursive if o.name.split('.')[0] in _OK]; kH_(*kam); return (lambda t: f(p, t, t - a0, (t - a0) / (b0 - a0))), [p.H.g], dict(ruch=ruch, **op)
    U[n] = (a0, b0, g)
# ---------- Duchy? Jakie duchy. Patrz za śmietnik.
def _h07(p, t, u, v): hal(p, t, 'x', yaw=.06 * fala(u, 3), pitch=-.10, roll=.10 * fala(u, 2.4), brew=.5, brewk=-.3, szer=.4, usm=.15, wych=.04); otwarte(p, t); otwarte(p, t, 'l')
H('H07', (.0, -1.45, .56, .44, 42), _h07)
BX, BY = -1.45, -7.35   # śmietnik przed alejką; za nim przyczajone nogi i kij
def smiet(): g = smietnik(BX, BY, 0); return g
def nogi_za(x, y=LY - .35):
    """kalesony i kapcie w kratę wystające zza śmietnika; zwraca funkcję tupania"""
    g = pusty('nz', None, (x, y, 0)); m = m_ubr('#efe9da', fald=.7, mech=.5); K_ = [kapec(g, 'krata') for _ in (0, 1)]; R_ = [rura('n', np.zeros((24, 3)) + np.arange(24)[:, None] * V(0, 0, -.01), .05, m, 18, rodzic=g) for _ in (0, 1)]
    def f(t, tup=1.):
        for i in (0, 1):
            h = .05 * tup * max(0, fala(t, 11 if i else 7, i * 2)); st = V(.30 + .14 * i, -.16 + .30 * i, .05 + h); H_ = V(-.28, .10 * i, .55); A = st + V(-.0, .02, .07); kn = (H_ + A) / 2 + V(.12, -.02, .17); ustaw(R_[i], np.asarray(_rv(krzywa([H_, (H_ + kn) / 2 + V(0, 0, .03), kn, (kn + A) / 2 + V(.02, 0, 0), A], 24), np.interp(np.linspace(0, 1, 24), [0, .5, .8, 1], [.10, .088, .072, .054])))); K_[i].location = st; K_[i].rotation_euler = (-.5 * h / .05 * .5 if h else 0, 0, .9 + .2 * i)
    return g, f
XK = BX + 1.15 + .52   # prawa krawędź śmietnika
@sc('Y08')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y08'][0], yaw=.3, pitch=.3); sw_al(1.0, 1.15); smiet(); R = rower(); R.jedz(XK + 1.95, LY, pi / 2, .4, skret=.3); k = kij(); a0, b0 = CZ['Y08']; kamera((.95, LY - 4.5, .86), (.78, LY, .78), 28, (1.0, LY, .7), 4.)
    def a(t): u = (t - a0) / (b0 - a0); d = -.05 + 1.02 * gladko((u - .12) / .62); k.location = (XK + d, LY - .02, .66 + .02 * fala(t, 16)); k.rotation_euler = (.25 * fala(t, 9), -.05, 0)
    return a, [k], dict(ruch=(1.0, 1.12, 1))
@sc('Y09')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y09'][0], yaw=.3, pitch=.3); sw_al(1.2, 1.15); smiet(); R = rower(); k = kij(); nz, nf = nogi_za(XK - .25); a0, b0 = CZ['Y09']; kamera((1.15, LY - 4.2, .62), (1.02, LY, .74), 26, (1.6, LY, .7), 4.)
    def a(t): u = t - a0; d = .97 + .28 * u + .10 * math.sin(u * 9); R.jedz(XK + d + .98, LY, pi / 2 + .03 * fala(t, 8), d * 1. + .4, .05 * fala(t, 9), skret=.14 * fala(t, 8)); k.location = (XK + d, LY - .02, .66 + .012 * fala(t, 17)); k.rotation_euler = (0, -.03, 0); nf(t, 1.6)
    return a, [R.g, k, nz], dict(ruch=(1.0, 1.08))
# ---------- To rower tego Mariusza. Nowiutki. Jak Gierek był nowiutki.
def _h10(p, t, u, v): hal(p, t, 'broda', yaw=-.14 + .05 * fala(u, 2), pitch=-.05, roll=-.12, brew=.2, brewk=-.2, brewl=.6, squint=.25, usm=.35, wych=.08)
H('H10', (-.24, -1.10, .54, .47, 42), _h10)
def _czesc(R, n): return [o for o in R.g.children_recursive if o.name.split('.')[0] == n]
@sc('Y11')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y11'][0], yaw=.3, pitch=.3); R = rower(); R.jedz(.0, LY, pi / 2 + .25, .4, pedal=False); sw_al(.1, 1.2, z=.8); a0, b0 = CZ['Y11']; t1, t2 = SL('04', 8) - a0, SL('04', 10) - a0
    tb = pudlo('tab', .24, .012, .144, m_zwykly('#c9a866', .9), rodzic=None, faz=.002); pl = plaszcz('tx', [(-.118, -.0075, -.070), (.118, -.0075, -.070), (.118, -.0075, .070), (-.118, -.0075, .070)], m_obraz(TB + '/nowy.png', .8), rodzic=tb); [rura('sz', krzywa([(q * .08, 0, .07), (q * .03, 0, .15), (0, 0, .20)], 8), .003, m_zwykly('#e9dcc0', .9), 6, rodzic=tb) for q in (-1, 1)]; tb.location = (-.02, LY - .20, .62); zd = _czesc(R, 'dzw')[0]; z0 = zd.location.copy(); bl = [o for o in R.g.children if o.name.startswith('bl')]; li = _czesc(R, 'lam2')
    [rura('tas', np.array([(.032 * math.cos(q), y + .004 * q * .6, .035 * math.sin(q) + z) for q in np.linspace(0, 12, 50)]), .006, m_zwykly('#d8d2c0', .8), 6, rodzic=R.g) for y, z in ((-.10, .375), (.10, .33))]
    bpy.context.view_layer.update(); kamera((.55, LY - 2.05, .98), (.08, LY, .62), 31, (.0, LY - .15, .65), 3.2); wk = zd.matrix_world.copy(); zd.parent = None; zd.matrix_world = wk; pw = V(*zd.location)
    def a(t):
        u = t - a0; tb.rotation_euler = (0, .10 * math.sin(u * 5), .18); e = max(0, u - t1); h = pw[2] - .5 * 6. * e ** 2; zd.location = (pw[0] + .25 * e, pw[1] - .55 * min(e, .8), max(.07, h) + (.10 * abs(math.sin((e - .52) * 9)) * math.exp(-(e - .52) * 4) if e > .52 else 0)); zd.rotation_euler = (e * 11 if e < .9 else 9.9, e * 4 if e < .9 else 3.6, 0)
        f = max(0, u - t2); bl[1 if len(bl) > 1 else 0].rotation_euler = (-.9 * (1 - math.exp(-f * 6) * math.cos(f * 18)) if f else 0, 0, 0); R.g.rotation_euler = (0, .10 * gladko(f / .2) + .03 * math.exp(-f * 4) * math.sin(f * 25), pi / 2 + .25)
    return a, [R.g, zd, tb], dict(ruch=(1.0, 1.15))
# ---------- Widzisz te nogi?
@sc('Y12')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y12'][0], yaw=.3, pitch=.3); sw_al(.5, 1.25, z=.4); smiet(); nz, nf = nogi_za(XK - .02, LY - .9); kamera((.95, LY - 3.4, .36), (.42, LY - .8, .47), 36, (.45, LY - .9, .3), 3.2)
    return (lambda t: nf(t, 2.)), [nz], dict(ruch=(1.0, 1.25, 1), kolko=1)
def _h13(p, t, u, v): p.H and hal(p, t, 'lornetka', patrz=0, yaw=.02 + .05 * fala(u, 2), pitch=-.04, roll=.10 * fala(u, 2.6), brew=.8, brewk=-.3, usm=.5, wych=.02 + .20 * gladko((u - .5) / 1.2))
H('H13', (.02, -1.30, .55, .47, 44), _h13, (1.0, 1.10))
# ---------- KSIĄDZ!
def _h14(p, t, u, v): hal(p, t, 'x', patrz=.25, yaw=.30, pitch=.10, brew=.7, brewk=-.4, szer=.6, spoj=(.2, -.3), wych=.12); lewa(p); rekaS(p.H, 'p', (OX - .17, -.36, OZ + .33 + .02 * fala(t, 13)), 'otwarta', (-.1, -.35, 1), (0, 1, .3), (-1, .3, -.6))
H('H14', (.10, -1.22, .53, .46, 42), _h14)
def jedzie_x(n, X, R, a0, x0, v, y=LY, rot=pi / 2, **k):
    def a(t): jazda(R, t, a0, x0, v, y, rot); X.na_rowerze(R, fala(t, 7), **{q: (w(t) if callable(w) else w) for q, w in k.items()})
    return a
@sc('Y15')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y15'][0], yaw=.3, pitch=.3); sw_al(.2, 1.2, z=1.3); X, R = ksiadzR(), rower(); a0 = CZ['Y15'][0]; kamera((1.25, LY - 3.8, 1.05), (.02, LY, 1.08), 38, (.2, LY, 1.3), 4.)
    return jedzie_x('Y15', X, R, a0, -1.25, 1.35, yaw=-.75, pitch=-.05, brew=.8, brewk=-.4, szer=.7, usta=dict(smile=.9, open=.25), pusc=lambda t: V(-.34, -.10, .30 + .05 * fala(t, 14))), [R.g], dict(ruch=(1.0, 1.10))
def _h16(p, t, u, v): hal(p, t, 'x', us=krz(t, 1.5), yaw=.08 * fala(u, 17), pitch=-.18 + .04 * fala(u, 13), roll=.06 * fala(u, 15), brew=1., brewk=-.6, szer=1.1, wych=.24, mrugn=0); [rekaS(p.H, q, (OX + s * .215, -.14, OZ + .40), 'otwarta', (-s * .12, -.1, 1), (s * .9, .3, 0), (s, .2, -.9)) for q, s in (('p', -1), ('l', 1))]
H('H16', (.0, -.98, .50, .50, 33, -.34), _h16, (1.0, 1.15, 1))
@sc('Y17')
def _():
    # prosto na widza, koło lata na boki
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y17'][0], yaw=.3, pitch=.3); sw_al(0, 1.1, -7.5, 1.3); X, R = ksiadzR(), rower(); a0 = CZ['Y17'][0]; kamera((.35, -10.9, .95), (0, -6.5, 1.20), 36, (0, -7.6, 1.3), 4.)
    def a(t): u = t - a0; R.jedz(.10 * fala(u, 9), -5.7 - 2.5 * u, .10 * fala(u, 11), 2.5 * u, .12 * fala(u, 12), skret=.45 * fala(u, 15)); X.na_rowerze(R, fala(t, 9), yaw=.1 * fala(u, 12), pitch=-.10, brew=1., brewk=-.9, szer=1., usta=dict(open=.85, round=.5))
    return a, [R.g], dict(ruch=(1.0, 1.06))
def _h18(p, t, u, v):
    k = gladko((t - SL('07', 3) + .1) / .25); hal(p, t, 'x', yaw=.10 * fala(u, 4) * k, pitch=-.06, roll=-.08 + .12 * k, brew=.2 + .4 * k, brewk=.6 - 1.1 * k, squint=.3 * (1 - k), wych=.05)
    if k < .5: lewa(p); palec(p, t, (-.17, -.36, .30 - .04 * abs(fala(u, 9))), gora=.5)
    else: otwarte(p, t, 'p', .25, .37); otwarte(p, t, 'l', .25, .37)
H('H18', (.16, -1.32, .55, .45, 42), _h18, (1.0, 1.10))
def _h19(p, t, u, v): m = clamp(1 - abs(u - .95) / .28, 0, 1); hal(p, t, 'x', yaw=.05, pitch=-.10, roll=.14, brew=.1, brewl=.7, brewk=.2, usm=.55, mrugn=0, mrugl=m, wych=.20 + .03 * v); lewa(p); rekaS(p.H, 'p', (OX - .17, -.34, OZ + .33), 'otwarta', (.55, -.25, .8), (-.5, -.2, .4), (-1, .3, -.6))
H('H19', (-.04, -1.02, .50, .48, 36, -.32), _h19, (1.0, 1.08))
# ---------- ksiądz spadł
def krzak_upadku(x, y): krzak(x, y, .62, 3); krzak(x + .55, y + .15, .5, 5)
@sc('Y20')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y20'][0], yaw=.3, pitch=.3); sw_al(.6, 1.2, z=1.2); X, R = ksiadzR(), rower(); a0 = CZ['Y20'][0]; K0 = R.kola[1]; bpy.context.view_layer.update(); kamera((1.1, LY - 4.2, .95), (.85, LY, 1.0), 31, (.7, LY, 1.), 4.); krzak_upadku(2.35, LY + .15)
    def a(t):
        u = t - a0; f = gladko((u - .12) / .25); x = .15 + 1.2 * min(u, .35); R.jedz(x, LY, pi / 2, 1.2 * u); R.g.rotation_euler = (.42 * f, 0, pi / 2); R.g.location.z = .045 - .05 * f; w = max(0, u - .10); K0.location = (-.10 * w, -.50 - 2.9 * w, .27 + .35 * w); K0.rotation_euler = (9 * u, .4 * w, 0)
        X.na_rowerze(R, 0, yaw=-.3, pitch=-.2, brew=1., brewk=-1., szer=1.1, usta=dict(open=1., round=.3)); w = max(0, u - .22)
        if w: P = X.M; P.g.location = V(0, .27 - 2.6 * w, 1.44 + 1.5 * w - 3.2 * w * w); P.g.rotation_euler = (.16 + 2.4 * w, 0, 0); [P.reka(q, (z * .45, -.25, .38), 'otwarta', (z * .5, -.3, 1), (0, 1, .2), (z, .3, -.3)) for q, z in (('p', -1), ('l', 1))]; X.nogi([(-.16, .25, -1.20), (.18, .45, -1.05)], (0, .05, -.60), (0, -1, .1))
        X.M.kap_ = None; X.M.kap.location = (0, .03 + .9 * w, .04 + 2.2 * w); X.M.kap.rotation_euler = (-.06 - 2. * w, .05, 0)
    return a, [R.g], dict(ruch=(1.0, 1.10), uderz=CZ['Y20'][0] + .62)
def _h21(p, t, u, v): hal(p, t, 'x', patrz=1. if u > .45 else .0, yaw=.25 * (1 - gladko((u - .3) / .25)), pitch=.02, brew=-.15, brewk=.0, squint=.35, wych=.0); lewa(p); rekaS(p.H, 'p', (OX - .22, -.20, OZ + .165), 'luz', (.3, -1, -.1), (0, -.3, 1), (-1, .1, -.5))
H('H21', (.0, -1.36, .56, .45, 42), _h21)
@sc('Y22')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y22'][0], yaw=.3, pitch=.3); sw_al(.3, 1.25, z=.8); X, R = ksiadzR(), rower(); K0 = R.kola[1]; K0.parent = None; a0, b0 = CZ['Y22']; kamera((.50, LY - 3.9, .95), (.35, LY - .1, .76), 38, (.35, LY - .1, .9), 3.6); krzak(1.75, LY + .7, .55, 3)
    R.jedz(-1.05, LY + .55, pi / 2 + .5, .4, 1.35, pedal=False); R.g.location.z = .12; P = X.M; P.g.location = (.35, LY - .05, .76); P.g.rotation_euler = (-.10, 0, .25); X.M.kap.rotation_euler = (-.25, .38, 0); X.M.kap.location = (.10, .03, .02)
    def a(t):
        u = t - a0; P.g.rotation_euler = (-.10, .07 * fala(u, 4), .25 + .05 * fala(u, 2.6)); P.glowa(yaw=.35 * fala(u, 3.2), pitch=.0 + .08 * fala(u, 6.4), roll=.22 * fala(u, 3.2, 1.2), brew=.6, brewk=-.8, squint=.3, spoj=(.5 * fala(u, 9), .3 * fala(u, 9, 1.57)), usta=dict(open=.25, round=.4)); [P.reka(q, (z * .34, .02, -.50), 'plask', (z * .2, -1, -.1), (0, -.1, 1), (z, .6, 0)) for q, z in (('p', -1), ('l', 1))]; X.nogi([(-.24, -.72, -.66), (.26, -.66, -.66)], (0, .0, -.58), (0, -.3, 1), (.36, .36)); [setattr(k, 'rotation_euler', (-1.1, 0, 0)) for k in X.ka]
        q = 1.7 - u * 1.05; fl = gladko((u - 1.75) / .35); K0.location = (q, LY - .95, .29 - .22 * fl); K0.rotation_euler = (0, 0, 0); K0.rotation_mode = 'XYZ'; K0.rotation_euler = (-(q) / .27, 1.25 * fl + .12 * fala(u, 9), pi / 2)
    return a, [P.g, K0], dict(ruch=(1.0, 1.08), gwiazdki=1)
# ---------- matka Mariusza
def _h23(p, t, u, v): hal(p, t, 'x', yaw=-.05, pitch=-.12, brew=.7, brewk=-.2, szer=.7, usm=.5, wych=.14); lewa(p); palec(p, t, (-.19, -.34, .32), cel=(OX - .3, -1.2, OZ + .9))
H('H23', (.06, -1.12, .51, .47, 39, -.25), _h23)
@sc('Y24')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y24'][0], yaw=.3, pitch=.3); sw_al(.2, 1.2, z=1.3); X, R = mamaR(), rower(); a0 = CZ['Y24'][0]; kamera((1.35, LY - 3.8, 1.05), (-.02, LY, 1.08), 38, (.2, LY, 1.3), 4.)
    def a(t): u = t - a0; jazda(R, t, a0, -1.45, 1.05); X.na_rowerze(R, fala(t, 8), yaw=-.65, pitch=-.10, brew=-.1, brewk=.9, squint=.15, usta=dict(open=.12, press=.4)); X.gar.location.z = .34 + .05 * abs(fala(t, 8)); X.gar.rotation_euler = (-.10, .10 * fala(t, 8), 0)
    return a, [R.g], dict(ruch=(1.0, 1.10))
@sc('Y25')
def _():
    # garnek spada na oczy: brzdęk
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y25'][0], yaw=.3, pitch=.3); sw_al(0, 1.1, -7.2, 1.4); X, R = mamaR(), rower(); a0 = CZ['Y25'][0]; tg = E_('09') - a0 + .04; kamera((.55, -10.1, 1.30), (.02, -7.0, 1.40), 33, (0, -7.3, 1.5), 3.6)
    def a(t): u = t - a0; f = gladko((u - tg) / .09); od = math.exp(-max(0, u - tg) * 7) * math.sin(max(0, u - tg) * 30); R.jedz(.08 * fala(u, 5), -5.9 - .85 * u, .06 * fala(u, 6) + .25 * f * fala(u, 16), .85 * u, .06 * fala(u, 7) + .10 * f * fala(u, 15), skret=.10 * fala(u, 8) + .4 * f * fala(u, 15)); X.na_rowerze(R, fala(t, 8), pitch=-.06, yaw=.05, brew=.5, brewk=.6, szer=.5, usta=dict(open=.55 + .3 * f, wide=.3), pusc=V(-.30, -.16, .36 + .03 * fala(t, 10)) if f < .5 else None); X.gar.location = (0, .04 - .05 * f, .34 - .62 * f + .06 * od); X.gar.rotation_euler = (-.10 + .14 * f, .06 * fala(t, 8) + .12 * od, 0)
    return a, [R.g], dict(ruch=(1.0, 1.08), uderz=CZ['Y25'][0] + tg)
# ---------- Ty się śmiejesz?
def _h26(p, t, u, v): hal(p, t, 'x', yaw=.04 * fala(u, 3), pitch=-.20, roll=.10, brew=.0, brewl=.8, brewk=.5, squint=.35, wych=.22 + .05 * v); lewa(p); rekaS(p.H, 'p', (OX - .22, -.20, OZ + .165), 'luz', (.3, -1, -.1), (0, -.3, 1), (-1, .1, -.5))
H('H26', (.0, -.98, .48, .50, 35, -.34), _h26, (1.0, 1.10))
def _h27(p, t, u, v): hal(p, t, 'x', us=krz(t, 1.2), yaw=.06 * fala(u, 14), pitch=-.15 + .05 * fala(u, 11), roll=.06 * fala(u, 12), brew=.7, brewk=.7, szer=1., wych=.20); lewa(p); palec(p, t, (-.16, -.40, .27), f=18, a=.03)
H('H27', (.03, -1.03, .50, .49, 34, -.34), _h27, (1.0, 1.12, 1))
def _blok(sw):
    def g():
        oswietlenie(); podworko(); blok(pomin=((-1, 1),), swiatla=sw); wejscie(); pokoj(); firanki(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y28'][0] + .5, 'macha', yaw=.1, pitch=0, us=dict(open=.9)); lampa('AREA', (OX, -1.2, OZ + 1.0), 12, '#ffd9a8', .7, (OX, .2, OZ + .4)); kamera((-.5, -15.2, 1.7), (-1.1, 0, 6.5), 25, False); return (lambda t: None), [], dict(stop=1, ruch=(1.0, 1.10), okna=int(sw))
    return g
U['Y28'] = (*CZ['Y28'], _blok(False)); U['Y28x'] = (*CZ['Y28'], _blok(True))
# ---------- matka wraca bez niczego
def _h29(p, t, u, v): hal(p, t, 'x', patrz=.6, yaw=.10, pitch=-.06, brew=.4, brewk=.5, squint=.3, wych=.10); lewa(p); rekaS(p.H, 'p', (OX - .17, -.34, OZ + .31), 'wskaz', (.05, -.25, 1), (-.2, 1, .2), (-1, .3, -.6))
H('H29', (.04, -1.20, .54, .47, 42), _h29)
def idzie(X, t, a0, y0, v, x=0.): u = t - a0; X.stoi(x, y0 - v * u, .0, abs(fala(u, 6.5)) * 3, krok=6.5 * u, pochyl=.06); X.M.g.rotation_euler = (.06, .05 * fala(u, 6.5), .04 * fala(u, 6.5))
@sc('Y30')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y30'][0], yaw=.3, pitch=.3); sw_al(0, 1.15, -6.4, 1.2); X = mamaR(False); a0 = CZ['Y30'][0]; kamera((.35, -11.2, 1.05), (.0, -6.0, 1.06), 46, (0, -6.8, 1.4), 4.)
    def a(t): idzie(X, t, a0, -5.4, .62); u = t - a0; X.M.glowa(yaw=.10 * fala(u, 3), pitch=.06, roll=.05 * fala(u, 6.5), brew=-.2, brewk=-.7, squint=.15, usta=dict(press=.5, smile=-.5)); w_dol(X.M, (-.14 * math.sin(6.5 * u), .14 * math.sin(6.5 * u)))
    return a, [X.M.g], dict(ruch=(1.0, 1.05), brak=1)
@sc('Y30b')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y30b'][0], yaw=.3, pitch=.3); sw_al(0, 1.15, -7.2, 1.4); X = mamaR(False); a0 = CZ['Y30b'][0]; t1 = SL('11', 7) - a0; kamera((.28, -10.0, 1.34), (.0, -7.0, 1.36), 31, (0, -7.2, 1.5), 3.6)
    def a(t): u = t - a0; f = gladko((u - t1) / .3); idzie(X, t, a0 - (0), -7.15, .0 if f else .0); X.M.g.location.z += -.02 * f; X.M.glowa(yaw=.08 * fala(u, 2.5), pitch=-.02 - .05 * f, roll=.10 * f, brew=.5, brewk=-.8, szer=.3, usta=dict(open=.15 + .2 * f, smile=-.4)); [X.M.reka(q, (z * (.30 + .08 * f), -.20 - .10 * f, -.30 + .12 * f), 'otwarta', (z * .5, -.8, .25), (z * .1, .3, -1), (z, .5, -.4)) for q, z in (('p', -1), ('l', 1))]
    return a, [X.M.g], dict(ruch=(1.0, 1.12), brak=1)
# ---------- Kto teraz jedzie?
def _h31(p, t, u, v): hal(p, t, 'lornetka', patrz=0, yaw=.22, pitch=.16, roll=-.06, brew=.8, brewk=.2, wych=.10)
H('H31', (.22, -1.20, .52, .46, 42), _h31)
def zlodziejaszek(R):
    """Zdzisiek: garnek na głowie, pelargonia w koszyku, walizka na bagażniku"""
    X = zdzisiekR(); X.gar = garnek(X.M.gl.g, 1.20); X.pel = pelargonia(R.kier); X.pel.location = (0, -.19, .24); X.pel.scale = (1.35,) * 3; X.wal = walizka(R.g); X.wal.location = (0, .60, .585); R.pu.location = (0, .60, .948); [setattr(o, 'hide_render', True) for o in R.g.children_recursive if o.name.split('.')[0] in ('mleko', 'kapsel')]; return X
NA_OCZACH = (0, -.02, -.20)
@sc('Y32')
def _():
    # lornetka z okna: kto to? garnek zasłania twarz
    dwor(False); sw_al(0, 1.15, z=1.2); R = rower(); X = zlodziejaszek(R); a0 = CZ['Y32'][0]; kamera((OX + .9, -.5, OZ + .2), (-.15, LY, .98), 66, (-.1, LY, 1.1), 4.)
    def a(t): jazda(R, t, a0, -1.05, .75); X.na_rowerze(R, fala(t, 7), pitch=.10, yaw=0, brew=.2, usta=dict(press=.3)); X.gar.location = NA_OCZACH; X.gar.rotation_euler = (.04, .05 * fala(t, 7), 0)
    return a, [R.g], dict(lornetka=1, ruch=(1.0, 1.25, 1), tajemnica=1)
def _h33(p, t, u, v): hal(p, t, 'x', us=krz(t, 1.5), yaw=.10 * fala(u, 16), pitch=-.16 + .05 * fala(u, 12), roll=.10 * fala(u, 13), brew=1., brewk=.3, szer=1.1, wych=.22, mrugn=0); [rekaS(p.H, q, (OX + s * .20, -.36, OZ + .29 + .03 * fala(u, 15, s)), 'otwarta', (-s * .2, -.5, .8), (s * .5, .7, .2), (s, .3, -.9)) for q, s in (('p', -1), ('l', 1))]
H('H33', (-.03, -1.00, .50, .49, 33, -.34), _h33, (1.0, 1.14, 1))
@sc('Y34')
def _():
    # od tyłu: walizka, kalesony, kapcie w kratę
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y34'][0], yaw=.3, pitch=.3); sw_al(.3, 1.2, z=.9); R = rower(); X = zlodziejaszek(R); a0 = CZ['Y34'][0]; kamera((-1.95, LY - 1.9, .88), (.25, LY, .92), 30, (0, LY, .9), 3.6)
    def a(t): jazda(R, t, a0, -.15, .55); X.na_rowerze(R, fala(t, 7), pitch=.0, brew=.2); X.gar.location = NA_OCZACH; X.wal.rotation_euler = (0, .05 * fala(t, 11), 0)
    return a, [R.g], dict(ruch=(1.0, 1.12), kolko=2)
# ---------- To jest mój stary.
_OK = ('opr', 'szklo', 'zawias', 'zaus', 'lanc', 'lancuszek', 'most', 'ring', 'nosek')
@sc('H35')
def _():
    p = okH(szer=False); kH_(.0, -1.14, .52, .48, 40, -.20); a0 = CZ['H35'][0]; g = p.H.gl.g; ok_ = [o for o in g.children_recursive if o.name.split('.')[0] in _OK]; print('okulary:', sorted({o.name.split('.')[0] for o in g.children}), flush=True); E = pusty('okul', g); [setattr(o, 'parent', E) for o in ok_ if o.parent == g]; oc = (p.H.C.oko - p.H.hc) / p.H.R
    def a(t):
        u = t - a0; k = gladko((u - .18) / .42); hal(p, t, 'x', yaw=.0, pitch=-.06 + .05 * k, brew=.25 * k, brewk=-.9 * k, szer=.35 * k, wych=.05, mrugn=clamp(1 - abs(u - .12) / .09, 0, 1)); E.location = (-.10 * k, -.55 * k, -1.55 * k); E.rotation_euler = (.55 * k, 0, .10 * k); lewa(p); bpy.context.view_layer.update(); m = np.array(g.matrix_world) @ np.array(E.matrix_basis); q = (m @ np.array([-oc[0] * 1.85, oc[1] - .30, oc[2], 1]))[:3]; rekaS(p.H, 'p', V(*q) + V(-.035, .00, -.075), 'szczypta', (.25, -.35, .9), (-.9, -.1, .3), (-1, .2, -.8))
    return a, [p.H.g], dict(ruch=(1.0, 1.16))
# ---------- ZDZISIEK!
def _h37(p, t, u, v): hal(p, t, 'x', us=krz(t, 1.7), yaw=.10 * fala(u, 18), pitch=-.22 + .05 * fala(u, 13), roll=.10 * fala(u, 14), brew=1., brewk=.6, szer=1.15, wych=.26, mrugn=0); [rekaS(p.H, q, (OX + s * .215, -.42, OZ + .25), 'otwarta', (-s * .12, -.25, 1), (s * .8, -.2, .1), (s, .5, -.9)) for q, s in (('p', -1), ('l', 1))]
H('H37', (.0, -.98, .49, .50, 33, -.36), _h37, (1.0, 1.18, 1), bez=True, drzy=1)
@sc('Y37')
def _():
    # podmuch krzyku podrywa garnek: to naprawdę Zdzisiek
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y37'][0], yaw=.3, pitch=.3); sw_al(0, 1.2, -7.0, 1.4); R = rower(); X = zlodziejaszek(R); a0 = CZ['Y37'][0]; kamera((1.25, -9.1, 1.92), (-.02, -6.6, 1.55), 48, (0, -6.5, 1.75), 3.6)
    def a(t): u = t - a0; f = gladko((u - .08) / .16); op = max(0, u - .24); R.jedz(0, -6.75 - .10 * u, .10, .3, .05 * fala(u, 14) * f, skret=.10 * fala(u, 16)); h = .54 * f + max(0, .9 * op - 2.4 * op * op); X.na_rowerze(R, 0, pitch=-.10 * f, yaw=.30, brew=1. * f, brewk=-.9 * f, szer=1.1 * f, spoj=(-.35 * gladko((u - .5) / .1), .25), usta=dict(open=.0, press=.5, smile=-.3)); X.M.was(.45 * f * math.exp(-u * 1.2) + .1, .45 * f * math.exp(-u * 1.2) + .1, .5 * f, t); X.gar.location = (0, NA_OCZACH[1] + .06 * f, NA_OCZACH[2] + h); X.gar.rotation_euler = (-.12 * f, .25 * f * fala(u, 15) * math.exp(-u * 2), 0); X.pel.rotation_euler = (.3 * f * fala(u, 17) * math.exp(-u * 2), 0, 0)
    return a, [R.g], dict(ruch=(1.0, 1.20, 1), uderz=CZ['Y37'][0] + .10)
@sc('Y38')
def _():
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['Y38'][0], 'macha', us=dict(open=1.), yaw=.3, pitch=.2); sw_al(.1, 1.2, z=1.2); R = rower(); X = zlodziejaszek(R); a0 = CZ['Y38'][0]; kamera((.9, LY - 4.3, .80), (.25, LY, 1.0), 33, (.2, LY, 1.1), 4.)
    def a(t): u = t - a0; d = .15 * u + 1.55 * max(0, u - .18) ** 1.6; R.jedz(-.75 + d, LY, pi / 2 + .05 * fala(u, 15), d * 2.3, .06 * fala(u, 16), skret=.12 * fala(u, 17)); X.na_rowerze(R, fala(u, 20), yaw=-.9 + .5 * gladko((u - .3) / .3), pitch=-.05, brew=.9, brewk=-.6, szer=.9, usta=dict(press=.4), le=.30); X.M.was(.2 * fala(u, 21), .2 * fala(u, 21, 1), .5, t); X.gar.location.z = .34 + .05 * abs(fala(u, 20)); X.wal.rotation_euler = (0, .10 * fala(u, 18), 0)
    return a, [R.g], dict(ruch=(1.0, 1.04), kurz=1)
# ---------- szeptem
def _h39(p, t, u, v): hal(p, t, 'x', yaw=.03 * fala(u, 1.4), pitch=-.20, roll=.08 + .03 * fala(u, 1.1), brew=.45, brewk=-1., szer=.15, usm=-.35, wych=.21 + .05 * v); rekaS(p.H, 'l', (OX + .175, -.42, OZ + .25), 'otwarta', (-.35, -.25, .9), (.9, -.1, .2), (1, .4, -.8)); rekaS(p.H, 'p', (OX - .22, -.20, OZ + .165), 'luz', (.3, -1, -.1), (0, -.3, 1), (-1, .1, -.5))
H('H39', (.02, -.96, .48, .515, 40, -.38), _h39, (1.0, 1.14), bez=True)
# ---------- Ty! Widziałeś?
def _h40(p, t, u, v):
    k = gladko((t - SL(I7, 2) + .05) / .18); hal(p, t, 'x', yaw=.05 * fala(u, 7), pitch=-.14, roll=.05 * fala(u, 6), brew=.8, brewk=.2 - .4 * k, szer=.9, wych=.17); lewa(p)
    if k < .5: palec(p, t, (-.16, -.40, .27))
    else: rekaS(p.H, 'p', (OX - .17, -.36, OZ + .36 - .05 * abs(fala(u, 9))), 'wskaz', (.10, -.35, -.95), (-.3, -.9, .3), (-1, .2, .1))   # palec w dół: komentarze
H('H40', (.03, -1.05, .50, .46, 34, -.32), _h40, (1.0, 1.08), pytanie=1)
def _h42(p, t, u, v):
    k = gladko((t - SL(I7, 5) + .02) / .16); z_ = gladko((t - SL(I7, 8)) / .14)   # „ja nie patrzę”: zasłania oczy, a potem podgląda jednym
    hal(p, t, 'x', us=krz(t, 1.1), yaw=.05 * fala(u, 10), pitch=-.08 + .04 * fala(u, 9), roll=.06 * fala(u, 8), brew=.9, brewk=-.9, szer=1., wych=.16, mrugn=0)
    for q, s in (('p', -1), ('l', 1)):
        o = z_ * (s < 0); A = V(OX + s * .19, -.36, OZ + .28 + .03 * fala(u, 13, s)); B = V(OX + s * (.125 + .055 * o), -.43, OZ + .395 - .05 * o); rekaS(p.H, q, A * (1 - k) + B * k, 'otwarta' if k < .5 else 'plask', nrm(V(-s * (.1 + .38 * k), -.45 * (1 - k) + .05 * k, .85)), nrm(V(s * .4 * (1 - k), .8 - 1.8 * k, .2)), (s, .3 - .2 * k, -.9))
H('H42', (-.05, -1.04, .50, .47, 34, -.32), _h42, (1.0, 1.10), pytanie=2)
@sc('Y41')
def _():
    # autobus trąbi: ostatnie sekundy
    st = (_SE.auto, _SE.kiosk); _SE.auto = _SE.kiosk = lambda *a, **k: None
    try: dwor()
    finally: _SE.auto, _SE.kiosk = st
    a0 = CZ['Y41'][0]; B = autobus(1.75, -14.10); zatoka(); kamera((5.9, -17.5, .95), (1.42, -14.25, 1.66), 33, (1.8, -14.35, 1.6), 4.5); lampa('AREA', (5.6, -16.8, 3.6), 260, '#ffd6a0', 1.4, (1.7, -13.2, 1.5)); W = [o for o in B.children_recursive if o.name.startswith('lam')]
    def a(t): u = t - a0; e = sum(math.exp(-((u - k) / .13) ** 2) for k in (.42, .88)); B.location = (1.75, -14.10, .015 * fala(t, 34) + .05 * e); B.rotation_euler = (.01 * fala(t, 31, 1), .012 * e, 0)
    return a, [B], dict(ruch=(1.0, 1.16, 1))
@sc('Y43')
def _():
    # przystanek: drzwi otwarte, pelargonia, walizka i puszka pędzą prosto do autobusu; ucięte w ostatniej sekundzie
    st = (_SE.auto, _SE.kiosk); _SE.auto = _SE.kiosk = lambda *a, **k: None
    try: dwor()
    finally: _SE.auto, _SE.kiosk = st
    p = Para('h', hx=0, zx=0); p.halina(CZ['Y43'][0], 'macha', us=dict(open=1.), yaw=.1, pitch=.1); B = autobus(1.75, -14.10); zatoka(); przystanek(-2.50, -15.95, .30); R = rower(); X = zlodziejaszek(R); a0, b0 = CZ['Y43']; Yj = -17.60; L_ = Lecace(14, .12, 5, .20, 1.5, (-.7, -.3, .1)); kamera((2.5, -21.9, 1.30), (-.27, -16.2, 1.50), 31, (-.2, Yj, 1.2), 4.5); lampa('AREA', (2.6, -19.8, 4.2), 420, '#ffd6a0', 1.6, (-.4, -15.6, 1.2)); lampa('AREA', (-4.8, -19.4, 3.2), 150, '#86a4ff', 1.6, (-1.5, -15.1, 1.4))
    X0, V0, RO, XS = -2.35, .98, 1.15, -.37   # prosto wzdłuż krawężnika, potem łukiem wprost do otwartych drzwi
    def tor(q):
        s_ = .3 * (1 - math.exp(-q * 3)) * 0 + V0 * q; k = (XS - X0)
        if s_ < k: return X0 + s_, Yj, 0.
        f = min((s_ - k) / RO, pi / 2); r_ = max(0, s_ - k - RO * pi / 2); return XS + RO * math.sin(f), Yj + RO * (1 - math.cos(f)) + r_, f
    def a(t):
        u = t - a0; B.location = (1.75, -14.10, .012 * fala(t, 34) * (.5 + .5 * abs(fala(t, 3)))); x, y, f = tor(u); z = gladko(f / 1.2); R.jedz(x, y, pi / 2 + f + .05 * fala(t, 5) * (1 - z), V0 * u + .4, .05 * fala(t, 6.5) - .10 * math.sin(2 * f), skret=.10 * fala(t, 7, 1) * (1 - z) + .42 * math.sin(min(pi, 2 * f))); X.na_rowerze(R, fala(t, 9), yaw=-.55 - .55 * z, pitch=-.06, brew=.7, brewl=.5, usta=dict(smile=.9)); X.gar.location.z = .47
        def zr(q): x, y, f = tor(q - a0); return x - .6 * math.cos(f), y - .6 * math.sin(f), 1.10
        L_.ustaw(t, zr)
    return a, [B, R.g] + L_.o, dict(ruch=(1.0, 1.10, 1), koncowka=1)
