"""Nowe otwarcie: stówa na szybie, puszka z pogrzebowymi na rowerze bez człowieka, autobus do Ciechocinka, karton."""
from ujecia_r import *; from rekw_n import *; import sety as _SE
KAM = lambda: np.array(bpy.context.scene.camera.location)
def lewaS(p): rekaS(p.H, 'l', (OX + .24, -.17, OZ + .16), 'luz', (-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5))
def trzyma(p, N, c, ang=0., klucz='nota', w=.20):
    """prawa dłoń szczypie banknot za krawędź; c = środek banknotu w świecie"""
    ex = V(math.cos(ang), 0, math.sin(ang)); ez = V(-math.sin(ang), 0, math.cos(ang)); N.location = c; N.rotation_euler = (0, -ang, 0); g = V(*c) - ex * (w / 2 - .016); chwycS(p.H, 'p', g - ez * .012, V(0, 1, 0), .004, nrm(ex * .55 + ez * .80 + V(0, -.05, 0)), nrm(V(-.75, -.35, .35)), (-1, .25, -.9), sdf=plyta(g, ex, ez, V(0, 1, 0), .02, .05, .0035), klucz=klucz, kc=.5)
@sc('N01')
def _():
    p = okH(szer=False); kH_(.02, -1.16, .46, .455, 37, -.34); bpy.context.scene.camera.data.dof.aperture_fstop = 9.; a0 = CZ['N01'][0]; YS = -.50; C = V(OX + .012, YS - .004, OZ + .385)
    dr = lakier('#e9e4d6'); [pudlo('ramS', .14, .05, 1.1, dr, (OX + .005 + q * .222, YS, OZ + .46), faz=.008) for q in (-1, 1)]; pudlo('ramT', .95, .05, .14, dr, (OX, YS, OZ + .815), faz=.008); N = nota(None, .215, .0, 0)
    def a(t):
        u = t - a0; hal(p, t, 'zlozone', us=dict(open=.10 + .16 * math.exp(-u * 5), press=.2), patrz=0., spoj=(.0, -.26), yaw=.02, pitch=.05 - .09 * math.exp(-u * 9), brew=.9, brewk=.1, szer=1., wych=.25, mrugn=0)
        e = math.exp(-u * 10); N.location = C + V(0, -.05 * max(0, 1 - u / .035), -.012 * gladko(u / .8)); N.rotation_euler = (0, -.13 + .05 * e * math.cos(u * 45), 0); faluj(N, .215, .003 + .016 * e, u * 30)
    return a, [p.H.g, N], dict(ruch=(1.0, 1.05), uderz=a0 + .02, hak=1)
@sc('N02')
def _():
    p = okH(szer=False); kH_(.01, -1.02, .50, .485, 37, -.32); a0 = CZ['N02'][0]; N = nota(None, .168, .006, 1); tk = SL('N1', 1) - a0 + .12
    def a(t):
        u = t - a0; k = gladko((u - tk) / .22); m = {**usta('H', t)}; m['open'] = m.get('open', 0) * .62; hal(p, t, 'x', us=m, patrz=k, spoj=(-.36, -.32), yaw=-.16 * (1 - k), pitch=.10 - .10 * k, roll=-.03 * k, brew=.25 - .35 * k, brewk=.15 + .5 * k, squint=.35 * k, wych=.08 + .05 * k); q = gladko(u / .34); c = V(OX + .01, -.44, OZ + .37) * (1 - q) + V(OX - .005, -.42, OZ + .285) * q; trzyma(p, N, c, .10 + .05 * fala(u, 2.3), w=.168); faluj(N, .168, .005, u * 7); lewaS(p)
    return a, [p.H.g, N], dict(ruch=(1.0, 1.14, 1))
@sc('N03')
def _():
    # rower bez człowieka, z bagażnika sypią się banknoty
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['N03'][0], 'macha', us=dict(open=1.), yaw=.3, pitch=.3); sw_al(.2, 1.35, z=.7); R = rower(); a0, b0 = CZ['N03']; L_ = Lecace(18, .075, 3, .24, 1.4, (-.35, -.75, .1)); kamera((-.95, LY - 2.7, .78), (-.10, LY, .88), 33, (0, LY, .7), 4.); V0 = 1.15; X0 = .05
    def a(t): jazda(R, t, a0, X0, V0); L_.ustaw(t, lambda q: (X0 + V0 * (q - a0) - .55, LY, .74))
    return a, [R.g] + L_.o, dict(ruch=(1.0, 1.06))
@sc('N04')
def _():
    # kamera jedzie za puszką: NA POGRZEB
    dwor(); p = Para('h', hx=0, zx=0); p.halina(CZ['N04'][0], 'macha', us=dict(open=1.), yaw=.3, pitch=.3); R = rower(); a0, b0 = CZ['N04']; L_ = Lecace(14, .10, 8, .15, 1.2, (-.45, -.45, .15)); V0 = 1.3; X0 = -1.3; cam = V(-1.02, -1.02, 1.02); cel = V(-.50, 0, .72); kamera(cam + V(X0, LY, 0), cel + V(X0, LY, 0), 42, cel + V(X0, LY, 0), 4.); K = bpy.context.scene.camera; l1 = lampa('AREA', (X0 - 1.6, LY - 1.8, 1.9), 40, '#ffd9a8', .7, (X0 - .5, LY, .7)); l2 = lampa('AREA', (X0 + .9, LY - 1.4, 1.4), 14, '#9ab4ff', .8, (X0 - .5, LY, .7)); K0, L1, L2 = V(*K.location), V(*l1.location), V(*l2.location)
    def a(t): s = V0 * (t - a0); jazda(R, t, a0, X0, V0); d = V(s, 0, .008 * fala(t, 17)); K.location = K0 + d; l1.location = L1 + V(s, 0, 0); l2.location = L2 + V(s, 0, 0); K.data.dof.focus_distance = float(np.linalg.norm(cam - cel)) if K.data.dof.focus_object is None else K.data.dof.focus_distance; L_.ustaw(t, lambda q: (X0 + V0 * (q - a0) - .55, LY, .76))
    return a, [R.g], dict(ruch=(1.0, 1.05), pelne=1)
@sc('N05')
def _():
    p = okH(szer=False); kH_(-.04, -1.00, .50, .48, 35, -.30); a0 = CZ['N05'][0]
    def a(t): u = t - a0; hal(p, t, 'x', us=krz(t, 1.45), yaw=.08 * math.sin(u * 13), pitch=-.08 + .05 * math.sin(u * 11), roll=.08 * math.sin(u * 12), brew=.9, brewk=.1, szer=1.1, wych=.10 + .10 * gladko(u / .25), mrugn=0); lewaS(p); g_ = .035 * abs(fala(u, 8)); rekaS(p.H, 'p', (OX - .165, -.36 - g_, OZ + .23), 'otwarta', nrm(V(.85, .15, .35)), nrm(V(.1, -1, .15)), (-1, .1, -.8))
    return a, [p.H.g], dict(ruch=(1.0, 1.14, 1))
@sc('N06')
def _():
    st = (_SE.auto, _SE.kiosk); _SE.auto = _SE.kiosk = lambda *a, **k: None
    try: dwor()
    finally: _SE.auto, _SE.kiosk = st
    p = Para('h', hx=0, zx=0); p.halina(CZ['N06'][0], yaw=.3, pitch=.3); a0 = CZ['N06'][0]; B = autobus(1.55, -14.10); zatoka(); przystanek(-2.72, -15.95, .30); kamera((4.9, -20.0, 1.25), (.25, -14.95, 1.85), 26, (1.2, -15.3, 1.5), 4.5); lampa('AREA', (3.6, -18.6, 4.2), 420, '#ffd6a0', 1.6, (.4, -14.1, 1.4)); lampa('AREA', (-4.5, -18.4, 3.2), 150, '#86a4ff', 1.6, (-1.5, -14.1, 1.4))
    def a(t): u = t - a0; B.location = (1.55, -14.10, .012 * fala(t, 34) * (.5 + .5 * abs(fala(t, 3)))); B.rotation_euler = (.006 * fala(t, 31, 1), 0, 0)
    return a, [B], dict(ruch=(1.0, 1.08, 1))
@sc('N07')
def _():
    p = okH(szer=False); kH_(.0, -1.16, .47, .435, 36, -.36); a0 = CZ['N07'][0]; KT = karton(w=.27, h=.175, gl=.13); tw = SL('N3', 7) - a0
    def a(t):
        u = t - a0; k = gladko((u - tw + .28) / .22); w = wsp_(u - tw) if u > tw else 0; c = V(OX + .006, -.43, OZ + .0 + .205 * k + .018 * w); hal(p, t, 'x', us=krz(t, .9 + .5 * k), yaw=.05 * fala(u, 6) * k, pitch=-.03 - .10 * k, roll=-.05 + .07 * fala(u, 5.5), brew=.5 + .4 * k, brewk=.45 - .5 * k, szer=.5 + .6 * k, wych=.06 + .05 * k); r_ = .05 * fala(u, 6) * k; KT.location = c; KT.rotation_euler = (.10, r_, 0)
        for q, z in (('p', -1), ('l', 1)): rekaS(p.H, q, c + V(z * .160, -.01, -.085 + z * r_ * -.1), 'plask', nrm(V(-z * .06, -.75, .65)), V(z, 0, .08), (z * .9, .35, -.8))
    return a, [p.H.g, KT], dict(ruch=(1.0, 1.02))
def wsp_(u): return math.exp(-u * 9) * math.cos(u * 30)
