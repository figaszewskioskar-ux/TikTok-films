"""plany i pomocnicze ujęcia wspólne dla odcinków (z odc. 1)"""
from rezyser import *; from rower import *; import obsada as _O
U = {}
def uj(n, a, b):
    def d(f): U[n] = (a, b, f); return f
    return d
MX, MY = .1, -5.6; ZH = PZ + 1.42
def swiatla_okna(c=None, m=1.):
    c = c or (OX, -.1, OZ + .5); lampa('AREA', V(*c) + V(-1.6, -2.0, .9), 26 * m, '#ffd2a0', .9, c); lampa('AREA', V(*c) + V(1.8, -1.2, .3), 13 * m, '#8fa8ff', 1.2, c)
def firanki(a=.95, b=.66, y=.24, **k):
    f = m_obraz('firanka.png', .9, (1, 1), alfa=True); return [zaslona('fir', OX + q * a, OX + q * b, OZ, OZ + 1.42, y, f, 5, .03, marsz=.35, **k) for q in (-1, 1)]
def okno(kto='hz', szer=True, **k):
    oswietlenie(); blok(range(-3, 2) if szer else range(-2, 1), 4 if szer else 3, pomin=((-1, 1),)); pokoj(); firanki(); p = Para(kto, **k); swiatla_okna(); return p
def dol(szer=True, tyl=True, **k):
    oswietlenie()
    if tyl: podworko()
    d = Dol(MX, MY, **k); return d
def sw_mar(m=1.): lampa('AREA', (MX - 1.2, MY + 2.6, 2.9), 75 * m, '#ffd09a', .9, (MX, MY, 1.6)); lampa('AREA', (MX + 1.8, MY + 1.6, 1.8), 16 * m, '#86a4ff', 1.2, (MX, MY, 1.5)); lampa('SPOT', (-2.2, MY - 3.2, 4.2), 620 * m, '#ffb860', .15, (MX, MY, 1.6), kat=.6)
def kDwa(): kamera((OX + .05, -2.55, OZ + .58), (OX, 0, OZ + .36), 54, (OX, -.05, OZ + .5), 2.4)
def kH(x=.22, mm=60): X = OX - .31; kamera((X + x, -1.40, OZ + .54), (X + .02, -.03, OZ + .415), mm, (X, -.06, OZ + .5), 2.4)
def kZ(x=-.22, mm=60): X = OX + .32; kamera((X + x, -1.40, OZ + .55), (X - .02, -.03, OZ + .425), mm, (X, -.06, OZ + .5), 2.4)
def kBok(z=1, mm=48): kamera((OX + z * 1.05, -1.30, OZ + .60), (OX - z * .04, .0, OZ + .40), mm, (OX - z * .31, -.05, OZ + .5), 2.6)
def lorn(rece, siku=0, mm=75, cel=(MX, MY, 1.45), ruchy=None, **k):
    d = dol(); sw_mar(1.15); kamera((OX + .5, -.5, OZ + .5), cel, mm, (MX, MY, 1.5), 4.); return d
def pokojN(m=1.): tlo('#4a6cae', '#ffa878', 1.0); pokoj(); blok_daleki(-36); firanki()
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
def oknoM(kam):
    oswietlenie(); blok(range(-1, 3), 5, pomin=((1, 3),)); x, z = OKM['x'], OKM['z']; w = pusty('wn', None); [plaszcz('sc', P, m_obraz('tapeta.png', .85, (2, 1.4))) for P in ([(x - 1.6, 2.6, z - 1), (x + 1.6, 2.6, z - 1), (x + 1.6, 2.6, z + 1.7), (x - 1.6, 2.6, z + 1.7)], [(x - 1.6, .3, z - 1), (x - 1.6, 2.6, z - 1), (x - 1.6, 2.6, z + 1.7), (x - 1.6, .3, z + 1.7)], [(x + 1.6, 2.6, z - 1), (x + 1.6, .3, z - 1), (x + 1.6, .3, z + 1.7), (x + 1.6, 2.6, z + 1.7)])]; plaszcz('suf', [(x - 1.6, .3, z + 1.7), (x + 1.6, .3, z + 1.7), (x + 1.6, 2.6, z + 1.7), (x - 1.6, 2.6, z + 1.7)], m_zwykly('#e9e1cf', .8)); lampa('AREA', (x + .2, 1.3, z + 1.55), 60, '#ffd7a2', .8, (x, 1.2, z)); toczone('kl', [(.05, 0), (.16, -.12), (.17, -.13)], m_swieci('#ffe2ac', 3), 28, (x + .5, 1.9, z + 1.5)); rama_okna(x, z + .71, 1.5, 1.42, .10, otwarte=True); pudlo('parz', 1.64, .20, .03, m_zwykly('#b9b2a2', .5), (x, -.07, z - .005), faz=.006); f = m_obraz('firanka.png', .9, (1, 1), alfa=True); [zaslona('fir', x + q * .75, x + q * .50, z, z + 1.42, .24, f, 4, .03, marsz=.3) for q in (-1, 1)]; [donica(x + q * .60, -.05, z + .01, i + 2, .8) for i, q in enumerate((-1, 1))]; pudlo('regal', .9, .3, 1.5, m_zwykly('#6e3f22', .3, lak=.6, szumk=.3), (x - .8, 2.4, z + .1), faz=.01); obraz = pudlo('ob', .7, .04, .5, m_zwykly('#a8803a', .35, met=.5), (x + .7, 2.57, z + .8), faz=.012); pudlo('ob', .6, .045, .4, m_zwykly('#3f6f8a', .6, szumk=.5, sk=4), (x + .7, 2.565, z + .8), faz=0)
    _O.TAB_H = [(z_, a, min(b, .085) if z_ < -.22 else b, c, y) for z_, a, b, c, y in TAB_H0]; M_ = Mama(); _O.TAB_H = TAB_H0; M_.g.location = (x, .10, z + .345); swiatla_okna((x, -.1, z + .5)); kam(x, z); return M_, x, z
def mama(M_, x, z, t, reka=None, yaw=.0, pitch=.28, wych=0, **k):
    m = usta('A', t); e = m.get('open', 0); M_.g.location = (x, .13 - wych, z + .345 + .012 * e); M_.g.rotation_euler = (.20 + wych * .6 + .01 * fala(t, 1.4), 0, 0); M_.glowa(yaw=yaw + .04 * fala(t, 6) * e, pitch=pitch - .10 * e, roll=.03 * fala(t, 2), usta=m, brew=-.2 + .3 * e, brewk=-.8, squint=.1, mrug=mrug(t, 4), **k); rekaS(M_, 'l', (x + .10, -.10, z + .05), 'plask', (-.8, -.5, -.1), (0, -.2, 1), (1, .1, -.3))
    if reka: reka()
    else: rekaS(M_, 'p', (x - .28, -.24, z + .40 + .03 * fala(t, 13)), 'wskaz', (-.55, -.7, -.35), (.1, -.2, 1), (-1, .2, -.8))
kM = lambda x, z: kamera((x - .55, -2.35, z - .10), (x - .02, 0, z + .40), 52, (x, -.05, z + .5), 2.4)
def zesz(p, prawa='zesz_p.png'):
    p.zz = Zeszyt(None, prawa); p.zz.g.location = (OX + .30, -.19, OZ + .245); p.zz.g.rotation_euler = (1.0, 0, pi - .05); p.ol = olowek(None); p.inne = [p.zz.g, p.ol]
def pisze(p, t, tempo=1.):
    c = V(OX + .30, -.20, OZ + .205); x = -.055 - .05 * ((t * .5) % 1) + .008 * fala(t, 17); k = V(OX + .30 + x * .6, -.165, OZ + .285 + .006 * fala(t, 23)); d = nrm(V(-.45, .55, .70)); p.ol.location = k; p.ol.rotation_mode = 'QUATERNION'; p.ol.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y'); rekaS(p.Z, 'p', k + d * .055 + V(-.075, .03, -.01), 'pioro', (1, -.45, .1), (-.2, -.3, 1), (-1, .1, -.6)); rekaS(p.Z, 'l', (OX + .51, -.13, OZ + .235), 'luz', (-.75, -.45, .25), (.3, -.8, .5), (1, .2, -.6))
def kZesz(): X = OX + .27; kamera((X - .30, -1.55, OZ + .80), (X - .01, -.05, OZ + .37), 54, (X + .05, -.10, OZ + .48), 2.8)
