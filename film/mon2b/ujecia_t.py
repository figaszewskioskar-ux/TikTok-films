from ujecia_r import *
@sc('H01')
def _():
    p = okH(szer=False); kH_(.03, -1.02, .50, .49, 34, -.34); a0 = 0
    def a(t):
        m = krz(t, 1.3); m['open'] = max(m.get('open', 0), 1.0 * (1 - gladko((t - .24) / .12))); hal(p, t, 'x', us=m, yaw=.02 + .08 * math.sin(t * 14), pitch=-.16 + .05 * math.sin(t * 11), roll=.08 * math.sin(t * 12), brew=.8, brewk=.45, szer=1., wych=.10 + .12 * gladko(t / .25)); rekaS(p.H, 'l', (OX + .24, -.17, OZ + .16), 'luz', (-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5)); palec(p, t, (-.16, -.38 - .05 * gladko((t - .6) / .2), .27))
    return a, [p.H.g], dict(ruch=(1.0, 1.10, 1), hak=1)
@sc('H02')
def _():
    p = okH(szer=False); kH_(.05, -1.25, .52, .47, 44); a0 = CZ['H02'][0]
    def a(t):
        u = t - a0; k = gladko((u - 1.05) / .22); hal(p, t, 'lornetka' if k < .5 else 'x', patrz=1. if k > .5 else 0., yaw=.02, pitch=-.02 - .14 * k, brew=.6, brewk=.35, szer=.4 + .7 * k, wych=.06 + .10 * gladko(u / .9)); p.H.lor.scale = LS if k < .5 else (1e-4,) * 3
        if k >= .5: rekaS(p.H, 'l', (OX + .24, -.17, OZ + .16), 'luz', (-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5)); palec(p, t, (-.20, -.40, .30), gora=.45)
    p.halina(a0, 'lornetka'); LS = tuple(p.H.lor.scale); return a, [p.H.g], dict(ruch=(1.0, 1.10))
@sc('H03')
def _():
    p = okH(szer=False); kH_(-.22, -1.35, .58, .44, 44); a0 = CZ['H03'][0]
    def a(t): u = t - a0; hal(p, t, 'x', yaw=-.10, pitch=.06 + .06 * fala(u, 9), roll=-.05, brew=-.1, brewk=.7, squint=.25, wych=.05); rekaS(p.H, 'l', (OX + .22, -.17, OZ + .16), 'luz', (-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5)); g_ = .06 * abs(fala(u, 9)); rekaS(p.H, 'p', (OX - .20, -.30, OZ + .34 - g_), 'wskaz', nrm(V(.06, -.45, -.9)), (-.1, -.9, .4), (-1, .25, -.45))
    return a, [p.H.g], dict(ruch=(1.04, 1.0))
@sc('Y04')
def _():
    # przez lornetkę z okna: rower jedzie sam
    dwor(False); sw_al(0, 1.1); R = rower(); a0 = CZ['Y04'][0]; kamera((OX + .6, -.5, OZ + .6), (.25, LY, .55), 74, (0, LY, .6), 4.)
    def a(t): jazda(R, t, a0, -.55, 1.5)
    return a, [R.g], dict(lornetka=1, ruch=(1.0, 1.08))
@sc('Y05')
def _():
    # z ziemi: puste siodełko, pedały kręcą się same, kot odprowadza wzrokiem; w oknie tylko Halina
    dwor(); p = Para('h', hx=0, zx=0); sw_al(0, 1.1); R = rower(); a0 = CZ['Y05'][0]; K_ = kot(.95, LY - .9, .045, -2.3, s=1.5); kamera((.55, LY - 3.5, .62), (-.10, LY + .2, 1.02), 27, (0, LY, .7), 4.)
    p.halina(a0, 'zlozone', yaw=.3, pitch=.3)
    def a(t): jazda(R, t, a0, -1.35, 2.0)
    return a, [R.g], dict(ruch=(1.0, 1.05))
@sc('H06')
def _():
    p = okH(szer=False); kH_(-.05, -1.04, .50, .48, 36, -.30); a0 = CZ['H06'][0]
    def a(t): u = t - a0; hal(p, t, 'macha', us=krz(t, 1.4), yaw=.09 * math.sin(u * 15), pitch=-.06 + .05 * math.sin(u * 11), roll=.09 * math.sin(u * 12), brew=.9, brewk=-.3, szer=1.1, wych=.12 + .10 * gladko(u / .2), mrugn=0)
    return a, [p.H.g], dict(ruch=(1.0, 1.14, 1))
