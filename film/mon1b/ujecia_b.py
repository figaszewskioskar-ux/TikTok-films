"""„Zasięg”: wszystkie ujęcia. Każde: U[nazwa] = (początek, koniec, funkcja → (anim, ruchome, opcje))"""
from rekwizyty import *; from plan import PLAN, S_, E_, SL
CZ = {n: (a, b) for n, a, b in PLAN}; HX, ZX = -.27, .30
def sc(n, **o):
    def d(f): U[n] = (*CZ[n], f); return f
    return d
# ---------- aktorzy
def hal(p, t, rece='zlozone', wych=.0, **k):
    E = energia('H', t, .30); p.halina(t, rece, wych=wych + .07 * E, **k)
    p.H.podskocz(lambda i: ((lambda e: (e * (.35 + .65 * abs(math.sin(t * 15 + i * 2.3))), .30 * e * math.sin(t * 13 + i * 1.9)))(energia('H', t - .02 * (i % 5), .09))))
def zdz(p, t, rece='zlozone', wl=0., wp=0., **k):
    p.zdzisiek(t, rece, **k); E = energia('Z', t, .16); A = energia('Z', t, .07); z = .06 * math.sin(t * 2.3); p.Z.was(wl + z + .22 * A - .05 * E, wp - z + .22 * A * (.6 + .4 * math.sin(t * 9)) - .05 * E, .10 * E + .015, t)
def okn(kto='hz', **k): p = okno(kto, hx=HX, zx=ZX, **k); lampa('AREA', (OX - .5, -2.3, OZ + 1.2), 11, '#fff1e2', .8, (OX, 0, OZ + .5)); return p
def kam2(dx=0, mm=50, dz=0): kamera((OX + dx, -2.55, OZ + .62 + dz), (OX + .015, 0, OZ + .42), mm, (OX, -.05, OZ + .5), 2.6)
def kamH(x=.20, mm=52, dz=.0): X = OX + HX; kamera((X + x, -1.45, OZ + .56 + dz), (X + .01, -.03, OZ + .475), mm, (X, -.10, OZ + .5), 2.6)
def kamZ(x=-.20, mm=52, dz=.0): X = OX + ZX; kamera((X + x, -1.45, OZ + .56 + dz), (X - .01, -.03, OZ + .485), mm, (X, -.10, OZ + .5), 2.6)
LD = dict(yaw=.30, pitch=.24, spoj=(.1, -.25)); nZ = dict(yaw=.45, pitch=.04); nH = dict(yaw=-.45, pitch=.04)   # w dół do Mariusza, na siebie nawzajem
@sc('P01')
def _():
    d = dol(torba=False); sw_mar(1.15); M = d.M; T = telefon(M.g); kamera((MX + .42, MY + 2.25, 2.30), (MX - .05, MY, 1.84), 42, (MX, MY + .1, 1.7), 3.2)
    def a(t):
        f = fala(t, 5.2); sk = .045 * abs(fala(t, 6.5)); d.mariusz(t, 'x', yaw=.18 * f, pitch=-.42, brew=.5, brewk=-.7, skok=sk, szer=.5); c = V(-.25 + .05 * f, -.20, .50 + .03 * fala(t, 6.5)); ro = .25 * f; ax = nrm(V(math.sin(ro), .25, math.cos(ro))); n = nrm(V(.15, -1, .32)); n = nrm(n - (n @ ax) * ax); u = np.cross(n, ax); T.matrix_basis = Matrix(np.vstack([np.c_[np.stack([u, -n, ax], 1) * 1.25, c], [0, 0, 0, 1]]).tolist())
        chwyc(M, 'p', c - ax * .035, ax, .006, nrm(V(.95, .05, .30)), n, (-1, .25, -.55), sdf=plyta(c, u, n, ax, .0475, .0055, .099), klucz='tel', kc=.45, wzd=-.052, roz=.02); M.reka('l', (.30, -.16, -.02 + .05 * fala(t, 6.5, 1)), 'otwarta', (.15, -.45, 1), (.2, .9, .3), (1, .3, -.6))
    return a, [M.g], dict(ruch=(1.10, 1.0, 1))
@sc('P02')
def _():
    p = okn(); kam2()
    def a(t): hal(p, t, 'wskaz', brew=.35, szer=.5, **LD); zdz(p, t, yaw=-.15, pitch=.12, brew=.1, brewl=-.3, squint=.2, wl=.05)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.06, 1))
@sc('P02b')
def _():
    p = okn(); kamH()
    def a(t): hal(p, t, yaw=klucz(t, (CZ['P02b'][0] + .9, .05), (CZ['P02b'][0] + 1.3, .32)), pitch=.10, roll=.06, brew=.35, brewk=-.35, szer=.5, usm=.35); zdz(p, t, yaw=-.35, pitch=.1, brew=-.2)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.12, 1))
@sc('P03')
def _():
    p = okn(); kamZ()
    def a(t): zdz(p, t, yaw=.12, pitch=.02, brew=.15, brewl=.55, wl=.18, wp=.05); hal(p, t, yaw=.5, pitch=.08, brew=.2)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.05))
@sc('P03b')
def _():
    p = okn(); kam2(.25, 54)
    def a(t): s = math.exp(-((t - SL('03', 7)) / .55) ** 2); zdz(p, t, 'wskaz', yaw=-.05, pitch=-.06, brew=.5, wl=.35 * s, wp=.35 * s); hal(p, t, yaw=.30, pitch=.10 + .16 * max(0, math.sin((t - CZ['P03b'][0]) * 5.)), brew=.25, usm=.55)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.05))
@sc('P04')
def _():
    d = dol(); sw_mar(1.15); M = d.M; kamera((MX + .30, MY + 2.3, 2.35), (MX, MY, 1.50), 42, (MX, MY, 1.6), 3.5)
    def a(t): f = fala(t, 11); d.mariusz(t, 'x', yaw=.05 + .12 * f, pitch=-.40, brew=.45, brewk=-.8, szer=.4); M.reka('p', (-.17 + .02 * f, -.225, -.33 + .05 * abs(f)), 'plask', (.45, .1, -.9), (-.35, -.95, 0), (-1, .25, -.1))
    return a, [M.g], dict(ruch=(1.0, 1.08, 1))
@sc('P05')
def _():
    p = okn(); kamH(.10, 56)
    def a(t): hal(p, t, 'broda' if 0 else 'zlozone', yaw=klucz(t, (S_('05') + .15, .25), (S_('05') + .5, .0)), pitch=.02, brew=.7, brewk=.25, szer=.9, wych=.02); zdz(p, t, yaw=-.4, brew=.3)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.25, 1))
@sc('P06')
def _():
    p = okn(); kam2(-.2, 52)
    def a(t): u = t - S_('06'); zdz(p, t, yaw=klucz(t, (S_('06') + .1, -.10), (S_('06') + .55, -.55), (SL('06', 3) - .1, -.55), (SL('06', 3) + .25, .05)), pitch=.02, brew=-.1, brewl=.5, squint=.25, wl=.25, wp=-.05); hal(p, t, yaw=.42, pitch=.03, brew=.5, brewk=.3, szer=.5)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.06))
@sc('P07')
def _():
    p = okn(); kamH(.16, 56)
    def a(t): hal(p, t, 'macha', yaw=.12, pitch=-.02, brew=.6, szer=.8, usm=.2); zdz(p, t, yaw=-.45, pitch=.06, brew=.1)
    return a, [p.H.g, p.Z.g], dict(ruch=(1.0, 1.15, 1))
