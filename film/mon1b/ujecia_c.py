"""Dalsze ujęcia „teraz”: Mariusz z hulajnogą, rynna, drzwi z kluczami, finał."""
from sepia import *; NN = lambda n: CZ[n][0]
def para(n, kam, fh, fz, **o):
    @sc(n)
    def _():
        p = okn(); kam()
        def a(t): hal(p, t, **fh(t)); zdz(p, t, **fz(t))
        return a, [p.H.g, p.Z.g], dict(**{'ruch': (1.0, 1.08, 1), **o})
@sc('P09')
def _():
    d = dol(); sw_mar(1.15); M = d.M; kamera((MX - .28, MY + 2.1, 2.25), (MX, MY, 1.40), 42, (MX, MY, 1.6), 3.5)
    def a(t): f = math.sin(t * 7); d.mariusz(t, 'x', yaw=.1, pitch=-.28, roll=.12, brew=.5, brewk=-1., usm=-.4); M.reka('p', (-.06 + .03 * f, -.285, -.24 + .03 * math.cos(t * 7)), 'plask', (.95, .05, -.25), (.05, -1, .1), (-1, .15, -.3))
    return a, [M.g], dict(ruch=(1.0, 1.10, 1))
para('P10', lambda: kamH(.02, 41), lambda t: dict(rece='macha', us=krz(t), yaw=.08 + .11 * math.sin(t * 8), pitch=-.02 + .05 * math.sin(t * 10), roll=.07 * math.sin(t * 7), brew=.8, brewk=.7, szer=1., wych=.08), lambda t: dict(yaw=-.4, pitch=.05, brew=.3), ruch=(1.0, 1.07, 1))
para('P12', lambda: kamH(.24, 54), lambda t: dict(yaw=.15, pitch=-.08, roll=.12, brew=.3, brewk=-.9, usm=.5, spoj=(.1, .3)), lambda t: dict(yaw=-.3, pitch=.15, brewk=-.6))
@sc('P13')
def _():
    d = dol(torba=False); sw_mar(1.15); M = d.M; g, k = hulajnoga(); kx, ky = MX - .52, MY + .14; g.location = (kx, ky, 0); g.rotation_euler = (0, 0, pi - .06); kamera((MX + .35, MY + 2.9, 2.0), (MX - .12, MY + .1, 1.02), 40, (MX, MY, 1.3), 4.2); a0 = NN('P13')
    def a(t):
        u = t - a0; op = gladko((u - .75) / .35); kk = op * 1.45 + .10 * op * math.sin(u * 22) * math.exp(-max(0, u - 1.0) * 5); k.rotation_euler = (kk * .9, 0, .12 * math.sin(u * 3) * (1 - op)); d.mariusz(t, 'x', yaw=-.20 + .25 * op, pitch=lerp(.28, -.30, gladko((u - .9) / .35)), brew=.5, brewk=-1., usm=-.5, roll=.1 * op); bpy.context.view_layer.update(); K_ = np.array(k.matrix_world)
        c = K_[:3, :3] @ V(-.185, .07, .86) + K_[:3, 3]; ax = K_[:3, :3] @ V(1, 0, 0); mach = .05 * fala(t, 5.5)
        if op < .12: chwycS(M, 'l', c, ax, .0175, K_[:3, :3] @ V(0, -1, -.35), K_[:3, :3] @ V(0, -.3, 1), (-1, -.5, -.45), klucz='kierl', kc=.45); M.reka('p', (-.34, -.14, -.34 + mach), 'luz', (-.2, -.5, -1), (-1, 0, .1), (-.8, .6, 0))
        else: [M.reka(q, (z * .34, -.24, lerp(-.30, -.12, op) + mach * z), 'otwarta', (z * .9, -.45, .25), (0, .35, -1), (z * .8, .5, -.6)) for q, z in (('p', -1), ('l', 1))]
    return a, [M.g, g], dict(ruch=(1.0, 1.08, 1))
para('P14', lambda: kamZ(-.08, 42), lambda t: dict(yaw=.5, pitch=.05, brew=.4, szer=.4), lambda t: dict(rece='wskaz', yaw=.10 + .12 * math.sin(t * 9), pitch=-.03 + .06 * math.sin(t * 11), roll=.08 * math.sin(t * 8), brew=.8, brewk=.9, szer=1.1, wych=.09, wl=.3 + .25 * math.sin(t * 13), wp=.3 + .25 * math.sin(t * 13 + .8)), ruch=(1.0, 1.08, 1))
para('P15', lambda: kam2(.15, 52), lambda t: dict(yaw=.42, pitch=.0, brew=.1, squint=.3, brewk=.4), lambda t: dict(yaw=-.05, pitch=.02, brew=.3))
para('P16', lambda: kamZ(-.14, 42), lambda t: dict(yaw=.45, pitch=.05, brew=.6, szer=.6), lambda t: dict(rece='wskaz', yaw=-.34 + .10 * math.sin(t * 10), pitch=-.02 + .05 * math.sin(t * 9), roll=.07 * math.sin(t * 8), brew=.7, brewk=.9, szer=1.1, wych=.07, wl=.4, wp=.25, wy=.022), ruch=(1.0, 1.06))
para('P17', lambda: kamH(.04, 42), lambda t: dict(rece='macha', us=krz(t), yaw=.10 + .10 * math.sin(t * 8), pitch=-.05 + .05 * math.sin(t * 9), roll=.06 * math.sin(t * 7), brew=.9, szer=1., wych=.08), lambda t: dict(yaw=-.4, pitch=.05, brew=.2))
@sc('P18')
def _():
    oswietlenie(); m_ = m_tynk('#b9b2a2'); pudlo('sciana', 4, .3, 4, m_, (0, .25, 1.6), faz=0); ry = m_zwykly('#8fa0a8', .38, met=.7, szumk=.2, bump=.15, sk=22); rura('ryn', krzywa([(-.15, .02, 3.6), (-.15, .02, 1.6), (-.15, .0, 1.12), (-.13, -.10, .92), (-.08, -.30, .80)], 50), .125, ry, 28, zam=False); rura('wn', krzywa([(-.103, -.205, .8585), (-.08, -.292, .8045)], 8), .113, m_zwykly('#15181c', .9), 28, zam=False); [rura('obej', [(-.15 + math.cos(a) * .135, .02 + math.sin(a) * .135, z) for a in np.linspace(0, 2 * pi, 30)], .014, ry, 8) for z in (1.45, 2.4)]; plaszcz('pod', [(-4, -6, 0), (4, -6, 0), (4, .2, 0), (-4, .2, 0)], m_ziemia('chodnik') if 0 else m_tynk('#8a8478')); kaluza(-.05, -.55, .42, 3, .012); W = slowo(sk=.2); kr = [kula('kr', .016, m_szyba('#dff0ff', .6), None, (0, 0, 0), (1, 1, 1.5), 14) for _ in range(5)]
    sop = [toczone('so', [(0, -.16 - .07 * i), (.012, -.08), (.024, 0), (0, .01)], m_zwykly('#dff1ff', .08, lak=1., szumk=.02), 12, (-.16 + .045 * i, -.335 + .01 * (i % 2), .70)) for i in range(4)]; lampa('AREA', (-1.3, -2.0, 2.2), 55, '#ffd9a8', .8, (0, -.2, .8)); lampa('AREA', (1.5, -1.3, 1.0), 20, '#9cc0ff', .8, (0, -.2, .8)); kamera((.55, -2.85, .95), (-.02, -.2, .64), 42, (0, -.35, .7), 4.); a0, b0 = CZ['P18']; t1 = S_('18')
    def a(t):
        u = t - t1; w = clamp((t - a0) / (t1 - a0)); d = .012 * math.sin(t * 60) * w * (u < 0)
        if u < 0: W.location = (-.05 + d, -.34 - .12 * w, .78 - .03 * w + d); W.scale = (.055 + .045 * w,) * 3; W.rotation_euler = (.1, .15 * math.sin(t * 30) * w, .3)
        else: s = gladko(u / .16); e = math.exp(-u * 5); f = max(0, u - .62); zz = lerp(.75, 1.02, s) - 3.6 * f * f; fl = .22; b = f - .47; W.location = (lerp(-.05, .0, s), lerp(-.46, -.82, s), zz if b < 0 else fl + .16 * abs(math.sin(b * 9)) * math.exp(-b * 5)); W.scale = (lerp(.10, .245, s) * (1 + .18 * e * math.sin(u * 32)),) * 3; W.rotation_euler = (-.05, .05 * math.sin(u * 26) * e - .05 - .16 * clamp(f / .47) + (.07 * math.sin(b * 24) * math.exp(-b * 5) if b > 0 else 0), .12)
        for i, o in enumerate(kr): f = (t * 1.6 + i * .21) % 1; o.location = (-.14 + .05 * i, -.34, .62 - .62 * f * f)
    return a, [], dict(ruch=(1.0, 1.10), uderz=t1, pelne=1)
para('P19', lambda: kamZ(-.16, 58), lambda t: dict(yaw=.45, pitch=.12, brew=.2, brewk=-.7), lambda t: dict(yaw=klucz(t, (NN('P19') + .2, -.1), (NN('P19') + .7, .22)), pitch=klucz(t, (NN('P19') + .2, -.1), (NN('P19') + .7, .16)), roll=.10, brew=.4, brewk=-1.1, usm=.25, wl=klucz(t, (NN('P19') + .2, .3), (NN('P19') + .9, -.30)), wp=klucz(t, (NN('P19') + .2, .3), (NN('P19') + .9, -.30))), ruch=(1.0, 1.15), lza=1)
@sc('P20')
def _():
    d = dol(torba=False); sw_mar(1.15); M = d.M; kamera((MX + .15, MY + 1.75, 2.45), (MX, MY, 1.60), 33, (MX, MY, 1.7), 3.)
    def a(t): f = math.sin(t * 9); d.mariusz(t, 'x', yaw=.05 * f, pitch=-.45, brew=.4, brewk=-.9, szer=.6, skok=.02 * abs(f)); [M.reka(q, (z * .40, -.24, .0 + .05 * f), 'otwarta', (z * .45, -.55, .55), (z * .15, .2, -1) if 0 else (-z * .1, .75, .65), (z * .9, .3, -.6)) for q, z in (('p', -1), ('l', 1))]
    return a, [M.g], dict(ruch=(1.0, 1.12, 1))
para('P21', lambda: kamH(.03, 41), lambda t: dict(rece='macha', us=krz(t), yaw=.06 + .10 * math.sin(t * 7), pitch=.02 + .05 * math.sin(t * 9), roll=.07 * math.sin(t * 6), brew=.8, brewk=.9, szer=1., wych=.08), lambda t: dict(yaw=-.4, pitch=.06, brew=.3), ruch=(1.0, 1.06, 1))
para('P22', lambda: kamZ(-.10, 42), lambda t: dict(yaw=.5, pitch=.06), lambda t: dict(rece='wskaz', yaw=.05 + .05 * math.sin(t * 3), pitch=-.16 + .10 * math.sin(t * 6.5), roll=.10 * math.sin(t * 2.6), brew=.55 + .25 * math.sin(t * 6.5), brewl=.5, szer=.45, wl=.22 * math.sin(t * 7), wp=.22 * math.sin(t * 7 + .5)))
para('P23', lambda: kam2(-.04, 45), lambda t: dict(rece='macha', us=krz(t), yaw=.10 + .12 * math.sin(t * 6), pitch=.04, roll=.06 * math.sin(t * 5), brew=.8, brewk=.9, szer=1., wych=.05), lambda t: dict(yaw=-.45 + .1 * math.sin(t * 2), pitch=.04 + .09 * math.sin(t * 6), brew=.6, szer=.6, wl=.15 * math.sin(t * 8), wp=.15 * math.sin(t * 8 + .6)), ruch=(1.0, 1.04))
@sc('P24')
def _():
    p = okn(); kam2(-.10, 54); m = m_obraz('koc.png', .95, bump=.3); nx, ny = 50, 40; gx, gy = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing='ij'); k = siatka('kocT', np.stack([gx, gy, gx * 0], -1).reshape(-1, 3), siec(nx, ny), m, uv=np.stack([gx * .8, gy], -1).reshape(-1, 2), sub=1); k.modifiers.new('g', 'SOLIDIFY').thickness = .016; X = OX + ZX
    def a(t):
        q = gladko((t - NN('P24') - .25) / .5); hal(p, t, yaw=.42, pitch=.12, roll=.06, brew=.3, brewk=-1., usm=.3); zdz(p, t, yaw=-.05, pitch=.16, roll=-.08, brew=.3, brewk=-1., usm=.25, wl=-.2, wp=-.2)
        zt = OZ + .20 + .03 * math.sin(t * 2.5); w = np.linspace(0, 1, ny); y = np.interp(w, [0, .25, .34, .42, 1], [-.02, -.16, -.235, -.262, -.30]); z = np.interp(w, [0, .25, .34, .42, 1], [OZ + .215, OZ + .205, OZ + .165, OZ + .08, OZ - .30]); ustaw(k, np.stack([X - .30 + .60 * gx, y[None] + .012 * np.sin(gx * 21) * np.clip(gy * 2 - .6, 0, 1), np.broadcast_to(z, gx.shape) + .010 * np.sin(gx * 9 + gy * 6) * (gy < .4)], -1).reshape(-1, 3))
        [p.Z.reka(s_, lok(p.Z, (X + d_ + .025 * math.sin(t * 2.6) * q, -.135, OZ + .245)), 'plask', lokd(p.Z, (-d_ * 4, -.55, -.1)), lokd(p.Z, (0, -.2, 1)), lokd(p.Z, (d_ * 9, .2, -.5))) for s_, d_ in (('p', -.12), ('l', .12))]
    return a, [p.H.g, p.Z.g, k], dict(ruch=(1.0, 1.10))
@sc('P25')
def _():
    d = dol(torba=False); sw_mar(1.15); M = d.M; kamera((MX - .2, MY + 2.25, 2.25), (MX, MY, 1.48), 42, (MX, MY, 1.6), 3.5); a0 = NN('P25'); t1 = SL('25', 2) - .1
    def a(t):
        q = gladko((t - t1) / .25); d.mariusz(t, 'x', yaw=lerp(.35, -.05, q), pitch=lerp(.15, -.42, q), brew=lerp(-.2, .5, q), squint=.2 * (1 - q)); f = math.sin(t * 8) * .02
        M.reka('p', tuple(V(-.30, -.10, -.42) * (1 - q) + V(-.25, -.34, .06 + f) * q), 'wskaz' if q > .5 else 'luz', nrm(V(.0, -.25, -1) * (1 - q) + V(-.05, -.45, .9) * q), nrm(V(-1, 0, 0) * (1 - q) + V(-.3, .9, .3) * q), (-1, .25, -.6)); M.reka('l', (.30, .02, -.50), 'luz', (0, -.15, -1), (1, 0, 0), (.5, .8, 0))
    return a, [M.g], dict(ruch=(1.0, 1.08, 1))
@sc('P25k')
def _():
    tlo('#404a5e', '#6a5a4c', .3); w = m_tynk('#a9b59a'); pudlo('sc', 4, .2, 4, w, (0, .2, 1.5), faz=0); plaszcz('lam', [(-2, .095, .2), (2, .095, .2), (2, .095, 1.15), (-2, .095, 1.15)], m_zwykly('#5f7f6a', .35, lak=.5)); dr = m_zwykly('#7a4a2c', .35, lak=.5, szumk=.25, sk=9); pudlo('drz', 1.0, .06, 2.1, dr, (-.18, .07, 1.05), faz=.01); [pudlo('ram', a, .09, c, m_zwykly('#d9d2bf', .4, lak=.4), (-.18 + x, .07, z), faz=.01) for a, c, x, z in ((.08, 2.2, -.55, 1.1), (.08, 2.2, .55, 1.1), (1.18, .08, 0, 2.16))]
    plaszcz('wiz', [(-.37, .034, 1.31), (.13, .034, 1.31), (.13, .034, 1.535), (-.37, .034, 1.535)], m_obraz(TX_ + 'wizytowka.png', .9)); toczone('jud', [(0, .012), (.018, .012), (.024, .004), (.024, 0)], m_zwykly('#c9a24a', .25, met=.95), 24, (-.18, .036, 1.88), None, (pi / 2, 0, 0)); mo = m_zwykly('#c9a24a', .25, met=.95); pudlo('szyld', .065, .012, .26, mo, (.20, .034, 1.10), faz=.005); toczone('bek', [(0, .022), (.016, .022), (.018, .018), (.018, 0)], mo, 24, (.20, .028, 1.05), None, (pi / 2, 0, 0)); rura('klm', krzywa([(.20, .03, 1.17), (.20, -.045, 1.17), (.17, -.055, 1.17), (.07, -.055, 1.165)], 20), .0105, mo, 14)
    g = pusty('kl', None, (.20, -.012, 1.05)); g.scale = (2.7,) * 3; sr = m_zwykly('#d3d7dd', .2, met=1.); pudlo('tr', .004, .03, .010, sr, (0, .012, 0), faz=.001, rodzic=g); toczone('gl', [(.004, -.0012), (.013, -.0012), (.013, .0012), (.004, .0012), (.004, -.0012)], sr, 24, (0, -.014, 0), g, (0, pi / 2, 0)); h = pusty('wis', g, (0, -.022, -.004)); rura('kol', [(0, math.cos(a) * .013, -.013 + math.sin(a) * .013) for a in np.linspace(0, 2 * pi, 28)], .0011, sr, 8, rodzic=h)
    for i, (r, c_) in enumerate(((-.75, '#d8b45a'), (-.15, '#d3d7dd'), (.35, '#d8b45a'))): mk = m_zwykly(c_, .22, met=1.); j = pusty('k', h, (.002 * i, 0, -.026)); j.rotation_euler = (.05 * i, -r, 1.45); toczone('gk', [(.004, -.001), (.011, -.001), (.011, .001), (.004, .001), (.004, -.001)], mk, 22, (0, 0, -.010), j, (0, pi / 2, 0)); pudlo('tk', .002, .005, .034, mk, (0, 0, -.037), faz=.0006, rodzic=j); [pudlo('zb', .002, .005, .004, mk, (0, .004, -.044 - q * .006), faz=.0004, rodzic=j) for q in range(2)]
    sk = pusty('bre', h, (0, -.002, -.026)); sk.rotation_euler = (-.05, .95, .1); pi_ = m_zwykly('#f0657a', .7, mech=.4); kula('bre', .010, pi_, sk, (0, 0, -.032), (1, 1, 1.1), 24); rura('snk', [(0, 0, .002), (0, .001, -.012), (0, 0, -.026)], .0010, pi_, 8, rodzic=sk); lampa('AREA', (-.8, -1.3, 2.1), 14, '#ffe2b0', .5, (.1, 0, 1.2)); lampa('AREA', (.9, -.9, .9), 5, '#9cc0ff', .5, (.1, 0, 1.1)); kamera((.26, -1.66, 1.24), (-.055, .0, 1.18), 50, (.20, 0, 1.05), 2.8); a0 = NN('P25k')
    def a(t): u = t - a0; e = .35 + .65 * math.exp(-u * 1.2); h.rotation_euler = (.45 * e * math.sin(u * 7.5), .15 * e * math.sin(u * 5.), 0)
    return a, [], dict(ruch=(1.0, 1.10, 1), pelne=1)
def _slup(k, t): return dict(us={} if 0 else None)
para('P26', lambda: kam2(0, 50), lambda t: dict(yaw=klucz(t, (NN('P26') + .35, .12), (NN('P26') + .95, .62)), pitch=.02, szer=.9, brew=.6, mrugn=0), lambda t: dict(yaw=klucz(t, (NN('P26') + .45, -.12), (NN('P26') + 1.05, -.62)), pitch=.02, szer=.9, brew=.5, mrugn=0, wl=-.1, wp=-.1), ruch=(1.0, 1.02))
para('P27', lambda: kam2(-.05, 54), lambda t: dict(yaw=.62 - .05 * 0, pitch=.02, brew=klucz(t, (NN('P27') + 1., .4), (NN('P27') + 3., -.5)), brewk=klucz(t, (NN('P27') + 1., .0), (NN('P27') + 3., 1.)), szer=.7, squint=.1), lambda t: dict(yaw=klucz(t, (NN('P27') + .3, -.55), (NN('P27') + 1.1, .25), (SL('27', 6) - .2, .25), (SL('27', 6) + .2, -.1)), pitch=klucz(t, (NN('P27') + .4, .1), (NN('P27') + 1.2, -.12)), brew=.1, brewl=.5, squint=.3, usm=.2, wl=.25, wp=.25))
para('P28', lambda: kamH(.0, 39), lambda t: dict(rece='macha', us=krz(t, 1.3), yaw=.34 + .10 * math.sin(t * 13), pitch=-.04 + .06 * math.sin(t * 11), roll=.08 * math.sin(t * 12), brew=.5, brewk=1.2, szer=1., wych=.12), lambda t: dict(yaw=-.4, pitch=-.05, brew=.7, brewk=-.8, szer=.9, wl=.5, wp=.5), ruch=(1.0, 1.12, 1))
para('P29', lambda: kam2(0, 50), lambda t: dict(yaw=.5, pitch=.1, brew=-.2, brewk=1., squint=.3), lambda t: dict(yaw=klucz(t, (NN('P29') + .2, -.3), (NN('P29') + .7, .2)), pitch=.25, brewk=-1., wl=-.25, wp=-.25), plansza='pytanie', ruch=(1.0, 1.0))
