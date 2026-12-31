"""Odcinek 2 „Rower”. U['Rxx'] = (początek, koniec, funkcja -> (anim(t), ruchome, opcje))"""
from pomoc import *; import pomoc; U = pomoc.U
def droga(t, a, b, x0, x1): return x0 + (x1 - x0) * clamp((t - a) / (b - a), -1, 2)
def bieg(d, t, x, y, rot, f, **k):
    """Mariusz biegnie: f = faza kroku"""
    d.x, d.y, d.rot = x, y, rot; d.mariusz(t, 'nic', **k); P = d.M; z = P.g.location.z + .05 * abs(math.sin(f)); P.g.location = (x, y, z); P.g.rotation_euler = (.22, .05 * math.sin(f), rot); s, c = math.sin(f), math.cos(f)
    P.nogi((-.11, -.30 * s - .02, .05 + .24 * max(0, c)), (.11, .30 * s - .02, .05 + .24 * max(0, -c)), z, ap=.5 * max(0, c) * 1., al=.5 * max(0, -c))
    P.reka('p', (-.30, -.24 * -s - .16, -.20 + .12 * -s), 'piesc', (.2, -.8, .6), (-1, 0, 0), (-.5, 1, -.5)); P.reka('l', (.30, -.24 * s - .16, -.20 + .12 * s), 'piesc', (-.2, -.8, .6), (1, 0, 0), (.5, 1, -.5))
def swiatla(x, y, m=1.): lampa('AREA', (x - 1.3, y + 2.4, 2.9), 80 * m, '#ffd09a', .9, (x, y, 1.1)); lampa('AREA', (x + 1.9, y + 1.4, 1.8), 18 * m, '#86a4ff', 1.2, (x, y, 1.1)); lampa('SPOT', (x - 2., y - 2.6, 4.2), 620 * m, '#ffb860', .15, (x, y, 1.), kat=.7)
def podw(blokM=False): oswietlenie(); podworko()
@uj('R01', 0, 2.70)
def _():
    podw(); sw_mar(1.2); kamera((OX + .5, -.5, OZ + .5), (.1, -5.9, .62), 62, (0, -5.9, .7), 4.); R = Rower(); K = kot(2.1, -4.9, .045, pi / 2 + .6, s=1.35)
    def a(t): x = droga(t, 0, 2.7, -1.35, 1.35); R.jedz(x, -5.9 + .10 * math.sin(t * 3), pi / 2 + .10 * math.cos(t * 3), (x + 3), kol=.09 * math.sin(t * 5.1), skret=.22 * math.sin(t * 5.1 + 1))
    return a, [R.g], dict(lornetka=1, ruch=(1.10, 1.0, 1))
dwa('R02', 2.70, 5.80, lambda p, t: p.halina(t, 'wskazL', yaw=.55, pitch=.0, roll=.05 * fala(t, 21) * (t < 3.6), brew=.9, szer=.7, spoj=(.3, 0), wych=.04, wsk=(.8, -.05, .28 + .08 * fala(t, 16))), lambda p, t: p.zdzisiek(t, yaw=-.1 - .25 * gladko((t - 3.3) / .3), pitch=klucz(t, (3.0, .42), (3.3, .05)), roll=klucz(t, (3.0, .25), (3.3, .04)), brew=.5 * (t > 3.1), mrugn=1 if t < 3.05 else (.45 if t < 3.8 else mrug(t, 2) * .7 + .3), usm=-.1), lambda: kBok(1))
solo('R03', 5.80, 8.35, 'h', lambda p, t: p.halina(t, 'wskaz', yaw=.18, pitch=.15 + .03 * fala(t, 18), brew=.9, szer=.8, spoj=(.15, -.2), wsk=(.3, -.8, -.4), wych=.05), lambda: kH(.20, 56), ruch=(1.0, 1.08))
@uj('R04', 8.35, 10.35)
def _():
    podw(); blok(range(-2, 2), 2); wejscie(); kamera((1.9, -9.8, .62), (-.6, -5.4, 1.35), 30, (0, -6.0, .8), 4.); R = Rower()
    def a(t): x = droga(t, 8.35, 10.35, -2.6, 1.35); R.jedz(x, -6.1, pi / 2, x + 3, kol=.07 * math.sin(t * 5), skret=.18 * math.sin(t * 5 + 1))
    return a, [R.g], dict(ruch=(1.0, 1.06), plansza='tytul')
solo('R05', 10.35, 12.42, 'z', lambda p, t: p.zdzisiek(t, yaw=.12, pitch=.20, brew=.9, szer=.6, spoj=(.1, -.3), usm=-.1), kZ, ruch=(1.0, 1.10))
solo('R06', 12.42, 15.35, 'h', lambda p, t: p.halina(t, 'macha', yaw=.32, pitch=-.02, brew=.4, brewk=-.4, spoj=(.25, 0)), kH)
@uj('R07', 15.35, 17.85)
def _():
    podw(); swiatla(.1, -8.); d = Dol(.1, -8, 0, torba=False); kamera((1.0, -4.0, 1.0), (.0, -9, 1.15), 42, (0, -8.4, 1.3), 3.)
    def a(t): u = (t - 15.35) / 2.5; y = -11.2 + 4.3 * u; bieg(d, t, .1 + .08 * math.sin(t * 4), y, pi, t * 11., pitch=-.12, brew=.7, szer=.4, squint=.1)
    return a, [d.M.g], dict(ruch=(1.0, 1.0))
dwa('R08', 17.85, 20.50, lambda p, t: p.halina(t, 'zlozone', yaw=klucz(t, (18.2, .2), (18.6, .45)), pitch=.1, brew=.3, squint=.3, spoj=(.3, 0), usm=-.2), lambda p, t: p.zdzisiek(t, yaw=klucz(t, (17.9, .1), (18.4, -.30)), pitch=.10, brew=.7, brewk=.4, spoj=(-.2, 0), roll=.10))
solo('R09', 20.50, 23.95, 'h', lambda p, t: p.halina(t, 'wskazL', yaw=.42, pitch=-.02, brew=-.1, brewk=-.8, squint=.12, spoj=(.3, 0), wych=.04, wsk=(.8, -.05, .28 + .08 * fala(t, 14))), kH, ruch=(1.0, 1.08))
def kart(p, t, t0, n=3):
    f = (t - t0) / .55; m = math.floor(f); q = gladko(f - m) if 0 <= f < n else 0; p.zz.kartka(q); rekaS(p.Z, 'p', V(OX + .09 + .16 * math.sin(q * pi), -.13 - .02 * math.sin(q * pi), OZ + .245 + .06 * math.sin(q * pi)), 'szczypta', (.75, -.45, .35), (-.3, -.7, .6), (-1, .1, -.6)); rekaS(p.Z, 'l', (OX + .51, -.13, OZ + .235), 'luz', (-.75, -.45, .25), (.3, -.8, .5), (1, .2, -.6)); p.ol.location = (0, 5, -5)
dwa('R10', 23.95, 25.95, lambda p, t: p.halina(t, yaw=.5, pitch=.2, spoj=(.3, -.2), brew=.2, brewk=-.4), lambda p, t: (p.zdzisiek(t, 'nic', yaw=0, pitch=.40, spoj=(-.1, -.4), brew=.4, squint=.25), kart(p, t, 24.0)), kZesz, extra=zesz, szer=False)
@uj('R11', 25.95, 28.95)
def _():
    oswietlenie(); pudlo('pod', 1.2, .8, .06, m_tkanina('#ffffff', 900., .2, .4, plik='poduszka.png', sk=(1.0, 1.)), (0, 0, -.045), faz=.02); z = Zeszyt(None, 'zesz_r.png'); r = pusty('rk', None); D_ = Dlon('d', '#dfa283', 1.08, None, strona=1, rodzic=r); lampa('AREA', (-.5, .1, .7), 5.5, '#ffd6a0', .4, (0, 0, 0)); lampa('AREA', (.7, -.4, .5), 1.6, '#8fa8ff', .4, (0, 0, 0)); kamera((.075, -.26, .37), (.075, -.004, .0), 52, (.075, 0, .01), 5.)
    Yk = [.046, .010, -.026, -.062]; T = [24.3, 26.05, 27.05, 27.75]
    def a(t): i = sum(t >= q for q in T) - 1; f = gladko((t - T[i]) / .18); y = lerp(Yk[max(0, i - 1)], Yk[i], f); k = V(.108 + .004 * fala(t, 9), y - .016, .016); N_ = k + V(.06, -.155, .035); D_.set(tuple(N_), tuple(N_ + V(.10, -.24, .03)), 'wskaz', nrm(k - N_), nrm(V(.1, .2, 1)), rl=(.031, .044))
    return a, [r], dict(ruch=(1.0, 1.10), pelne=1)
dwa('R12', 28.95, 31.35, lambda p, t: p.halina(t, 'wskazL', yaw=.62, pitch=-.03, brew=-.4, brewk=-1., squint=.1, spoj=(.3, 0), wych=.06, wsk=(.8, -.05, .28 + .09 * fala(t, 17))), lambda p, t: p.zdzisiek(t, yaw=klucz(t, (29.3, .1), (29.5, -.30)), pitch=.16, brew=.8, brewk=.8, szer=.4, spoj=(klucz(t, (29.4, .2), (29.6, -.3)), .1), usm=-.3), lambda: kBok(1))
solo('R13', 31.35, 33.95, 'z', lambda p, t: p.zdzisiek(t, 'drapie', yaw=.20, pitch=.12, roll=.08, brew=.6, brewk=.9, spoj=(klucz(t, (32.5, .35), (32.8, -.35), (33.4, -.35), (33.6, .35)), .15), usm=.15), kZ)
def talerz(p): 
    g = toczone('tal', [(0, 0), (.05, 0), (.085, .014), (.083, .018), (.05, .006), (0, .006)], m_zwykly('#f3efe4', .15, lak=.9), 40, (OX + .02, -.10, OZ + .125)); [kula('okr', .004, m_zwykly('#d9a659', .9), None, (OX + .02 + .03 * math.cos(i * 2.1), -.10 + .025 * math.sin(i * 1.7), OZ + .134), seg=6) for i in range(9)]
solo('R14', 33.95, 37.10, 'h', lambda p, t: p.halina(t, 'zlozone' if t < 35.4 else 'macha', yaw=klucz(t, (34.6, .25), (34.9, .36)), pitch=klucz(t, (34.6, .36), (34.95, .0)), brew=.5, squint=.3, spoj=(.3, klucz(t, (34.6, -.5), (34.9, 0)))), lambda: kH(.18, 52), extra=talerz)
solo('R15', 37.10, 38.95, 'z', lambda p, t: p.zdzisiek(t, yaw=-.15, pitch=.02, brew=.9, brewk=.9, spoj=(-.25, .1), usm=.3), lambda: kZ(-.05, 66))
@uj('R16', 38.95, 43.10)
def _():
    p = okno('hz'); K = Kot(False); h = herbatnik(K.gl); h.location = (0, -.076, -.034); h.scale = (1.15,) * 3; kamera((OX + .05, -2.55, OZ + .58), (OX, 0, OZ + .30), 50, (OX, -.05, OZ + .5), 3.4)
    def a(t): p.halina(t, 'zlozone', yaw=klucz(t, (39.0, .5), (42.3, .5), (42.6, .3)), pitch=-.02, brew=.2, squint=.45, spoj=(.3, 0), roll=-.05); p.zdzisiek(t, yaw=klucz(t, (39.0, -.35), (40.6, -.35), (42.9, .2)), pitch=klucz(t, (40.4, .10), (41.2, .34)), brew=.6 + .4 * (t > 40.6), brewk=.6, szer=.5 * (t > 40.6), spoj=(klucz(t, (40.4, -.3), (42.8, .4)), -.4 * (t > 40.5)), usm=-.1); u = (t - 39.9) / 2.9; K.idz(OX - .95 + 2.05 * u, -.40, pi / 2, t * 12); K.g.location.z = OZ + .02 + .006 * abs(math.sin(t * 12)); K.g.scale = (.92,) * 3
    return a, [p.H.g, p.Z.g, K.g], dict(ruch=(1.0, 1.03))
@uj('R17', 43.10, 45.75)
def _():
    podw(); swiatla(0, -6., 1.); kamera((.3, -1.6, 1.15), (.0, -6.1, .95), 34, (0, -6, 1.), 4.); R = Rower(); d = Dol(-2, -6, pi / 2, torba=False)
    def a(t): x = droga(t, 43.1, 45.75, -.9, 3.6); R.jedz(x, -6.2, pi / 2, x + 3, kol=.08 * math.sin(t * 6), skret=.18 * math.sin(t * 6 + 1)); bieg(d, t, x - 1.75, -5.95, pi / 2, t * 11, yaw=.25, pitch=-.05, brew=.8, brewk=.8)
    return a, [R.g, d.M.g], dict(ruch=(1.0, 1.0))
dwa('R18', 45.75, 50.20, lambda p, t: p.halina(t, yaw=.40, pitch=.15, spoj=(.2, -.3), brew=.2, usm=.1), lambda p, t: (p.zdzisiek(t, 'nic', yaw=0, pitch=.38, spoj=(-.15, -.4), brew=.1, squint=.15), pisze(p, t)), kZesz, extra=zesz, szer=False)
solo('R19', 50.20, 51.55, 'h', lambda p, t: p.halina(t, 'zlozone', yaw=.05, pitch=.05 + .10 * max(0, math.sin((t - 50.3) * 7)), brew=.1, brewk=-.5, squint=.4, usm=.1), kH)
dwa('R20', 51.55, 53.30, lambda p, t: p.halina(t, 'lornetka', yaw=.10, pitch=.20 + .02 * fala(t, 23), brew=.9), lambda p, t: p.zdzisiek(t, 'zlozone', yaw=-.35, pitch=.08, brew=.6, spoj=(-.3, 0)))
@uj('R21', 53.30, 55.20)
def _():
    podw(); lampa('AREA', (-.4, -3.2, 3.0), 40, '#ffce98', .8, (.3, -7.2, 1.2)); lampa('AREA', (2.6, -8.6, 2.6), 60, '#ffb060', .5, (.3, -7.2, 1.5)); kamera((OX + .5, -.5, OZ + .5), (.35, -7.2, 1.42), 135, (.3, -7.2, 1.5), 4.); R = Rower(); M = MamaR()
    def a(t): u = t - 53.3; x = .9 - .55 * u; R.jedz(x, -7.2, -pi / 2 + .5, u * 1.2, kol=.06 * math.sin(t * 5), skret=.15 * math.sin(t * 5 + 1)); M.na_rowerze(R, 0, yaw=-.25 + .05 * fala(t, 9), pitch=.30, usta=dict(open=.15), squint=.4, brew=-.3, brewk=-.7)
    return a, [R.g], dict(lornetka=1, ruch=(1.0, 1.22, 1))
solo('R22', 55.20, 59.30, 'z', lambda p, t: p.zdzisiek(t, 'zlozone', yaw=klucz(t, (55.2, .1), (57.9, .1), (58.2, -.12)), pitch=.16 + .02 * fala(t, 13), brew=1., szer=.9, spoj=(0, -.2), mrugn=0), lambda: kZ(-.15, 62), ruch=(1.0, 1.16))
@uj('R23', 59.30, 61.55)
def _():
    podw(); swiatla(.0, -7., 1.1); kamera((.35, -3.4, 1.05), (.05, -8, 1.12), 40, (0, -6.2, 1.2), 3.6); R = Rower(); M = MamaR()
    def a(t): u = (t - 59.3) / 2.25; m = usta('A', t); y = -10.8 + 5.0 * u; R.jedz(.05 + .22 * math.sin(t * 4.3), y, pi + .16 * math.cos(t * 4.3), u * 5, kol=.10 * math.sin(t * 4.3 + 1), skret=.22 * math.cos(t * 4.3)); M.na_rowerze(R, m.get('open', 0), yaw=.1 * fala(t, 5), pitch=-.10, usta={**m, 'open': max(.25, m.get('open', 0))}, brew=.9, szer=.9, brewk=.5, pusc=t > 60.3)
    return a, [R.g], dict(ruch=(1.0, 1.0))
@uj('R24', 61.55, 63.50)
def _():
    d = dol(torba=False); sw_mar(); kamera((MX - .30, MY + 2.1, 1.50), (MX - .02, MY, 1.52), 52, (MX, MY + .05, 1.68), 2.4); lampa('AREA', (MX - .2, MY + 1.8, 2.2), 8, '#ffe0b0', .5, (MX, MY, 1.6))
    def a(t): d.mariusz(t, 'nic', pitch=-.05, brew=1., brewk=.6, szer=1., mrugn=0); g = .02 * fala(t, 31); [d.M.reka(q, (z * .33, -.24, .20 + g), 'otwarta', (z * .25, -.15, 1), (0, 1, .2), (z, .2, -.8)) for q, z in (('p', -1), ('l', 1))]
    return a, [d.M.g], dict(ruch=(1.0, 1.25))
UD = 63.95
@uj('R25', 63.50, 65.00)
def _():
    d = dol(torba=False); sw_mar(); kamera((MX + .45, MY + 2.7, 1.25), (MX, MY, 1.62), 48, (MX, MY, 1.7), 2.4); g = garnek(None, .178); L = piorka(6); fl = toczone('mleko', [(0, 0), (.036, 0), (.038, .02), (.038, .15), (.020, .20), (.020, .235), (0, .236)], m_zwykly('#f6f4ee', .12, lak=1.), 20)
    def a(t):
        e = t - UD; q = clamp(e / .09) if e > 0 else 0; w = math.exp(-max(0, e) * 6) * math.sin(max(0, e) * 30); d.mariusz(t, 'nic', pitch=-.25 + .35 * q, roll=.10 * q + .12 * w, brew=1 - q, szer=.9 * (1 - q), squint=.7 * q, us=dict(open=.55 * (1 - q) + .1, wide=.6 * q), mrugn=q * .8, skok=-.05 * q * math.exp(-max(0, e) * 7)); [d.M.reka(z_, (z * .36, -.16, -.30 + .45 * (1 - q)), 'otwarta', (z * .5, -.2, 1 - 1.6 * q), (0, 1, .2), (z, .3, -.6)) for z_, z in (('p', -1), ('l', 1))]; bpy.context.view_layer.update(); H = np.array(d.M.gl.g.matrix_world); c = H[:3, 3] + H[:3, :3] @ V(0, .02, .22); g.location = c + (V(-.02, .02, 7. * -e) if e < 0 else V(0, 0, .02 * abs(w))); g.rotation_euler = (e * 7, e * 5, 0) if e < 0 else (.10 + .15 * w, .12 * w, 0)
        u = t - 63.5; fl.location = (MX - 1.1 + 1.5 * u, MY + .3, 1.2 + 1.9 * u - 3.2 * u * u); fl.rotation_euler = (u * 9, u * 5, 0); lec_piorka(L, c, e)
    return a, [d.M.g, g, fl] + L, dict(ruch=(1.0, 1.0), uderz=UD, gwiazdki=1)
def dwoje(kam):
    d = dol(torba=False); sw_mar(1.1); d.x, d.rot = MX + .55, pi + .62; M = MamaR(gar=False); g = garnek(d.M.gl.g, 1.17); g.location = (0, .02, .22); g.rotation_euler = (.12, .1, 0); R = Rower(); R.jedz(MX - 1.15, MY - .5, 1.2, 1., kol=.16, pedal=False); lampa('AREA', (MX - .6, MY + 2.0, 2.3), 12, '#ffe0b0', .5, (MX - .4, MY, 1.5)); kam(); return d, M
@uj('R26', 65.00, 67.10)
def _():
    d, M = dwoje(lambda: kamera((MX - .02, MY + 4.3, 1.25), (MX, MY, 1.06), 46, (MX, MY, 1.5), 2.8))
    def a(t):
        d.mariusz(t, 'dol', pitch=.16, yaw=-.1, brew=.5, brewk=1., squint=.2, usm=-.4, spoj=(.4, .2)); d.M.reka('p', (-.36, .0, -.50), 'luz', (0, -.1, -1), (-1, 0, 0), (-.5, .8, 0)); m = usta('A', t); e = m.get('open', 0); M.stoi(MX - .50, MY, pi - .55, e); M.M.glowa(yaw=.15, pitch=-.10, roll=.04 * fala(t, 5), usta=m, brew=-.2, brewk=-.9, squint=.1); M.M.reka('p', (-.16, -.38, .12 + .05 * fala(t, 13)), 'wskaz', (.2, -.6, .7), (-.6, .6, .4), (-1, .2, -.8)); M.M.reka('l', (.30, -.05, -.46), 'piesc', (-1, .2, 0), (.2, -.9, .3), (.9, .6, .1))
    return a, [d.M.g, M.M.g], dict(ruch=(1.0, 1.05))
solo('R27', 67.10, 69.45, 'h', lambda p, t: p.halina(t, 'macha', yaw=.12, pitch=.18, brew=.4, squint=.3, spoj=(.1, -.2), wych=.05), kH)
@uj('R28', 69.45, 72.55)
def _():
    d, M = dwoje(lambda: kamera((MX - .75, MY + 2.1, 1.50), (MX - .42, MY, 1.50), 50, (MX - .45, MY, 1.62), 2.6))
    def a(t): m = usta('A', t); e = m.get('open', 0); d.mariusz(t, 'dol', pitch=.1, yaw=.5, brew=.5, brewk=.9, usm=-.3); M.stoi(MX - .50, MY, pi + .05, e); M.M.glowa(yaw=.12 + .05 * fala(t, 6) * e, pitch=-.26, roll=-.04, usta=m, brew=.4, brewk=-.4, squint=.15); M.M.reka('p', (-.12, -.17 + .015 * fala(t, 8), -.20), 'plask', (.9, -.2, .3), (-.1, -1, 0), (-1, .1, -.6)); M.M.reka('l', (.32, -.05, -.46), 'piesc', (-1, .2, 0), (.2, -.9, .3), (.9, .6, .1))
    return a, [d.M.g, M.M.g], dict(ruch=(1.0, 1.10))
solo('R29', 72.55, 75.82, 'h', lambda p, t: p.halina(t, 'zlozone', yaw=.12, pitch=.12 + .08 * max(0, math.sin((t - 73) * 5)), brew=.5, brewk=.2, squint=.2, usm=.45, spoj=(.1, -.2)), kH)
dwa('R30', 75.82, 80.40, lambda p, t: p.halina(t, yaw=.45, pitch=.15, spoj=(.25, -.2), brew=.2, usm=.2), lambda p, t: (p.zdzisiek(t, 'nic', yaw=0, pitch=.38, spoj=(-.15, -.4), brew=.5, squint=.1), pisze(p, t)), kZesz, extra=zesz, szer=False)
solo('R31', 80.40, 82.85, 'h', lambda p, t: p.halina(t, 'zlozone', yaw=.20, pitch=.0 + .06 * fala(t, 4), brew=.4, squint=.45, usm=.6, spoj=(.2, 0), mrugn=.9 if 81.9 < t < 82.6 else mrug(t, 1)), kH)
def slad(p): toczone('spod', [(0, 0), (.075, 0), (.092, .012), (.088, .014), (.07, .004), (0, .004)], m_zwykly('#a85a38', .8), 36, (OX + .02, -.12, OZ + .125)); [kula('zie', .006, m_zwykly('#3a261a', .9), None, (OX + .02 + .06 * math.cos(i * 2.3), -.12 + .05 * math.sin(i * 1.9), OZ + .132), seg=6) for i in range(12)]
dwa('R32', 82.85, 87.30, lambda p, t: p.halina(t, 'zlozone', yaw=klucz(t, (82.9, .1), (85.9, .1), (86.3, .35)), pitch=klucz(t, (85.9, .02), (86.4, .42)), brew=.4 + .5 * gladko((t - 86.6) / .15), szer=.9 * gladko((t - 86.6) / .15), usm=.5 * (1 - gladko((t - 86.0) / .3)), spoj=(.1, klucz(t, (85.9, 0), (86.3, -.5)))), lambda p, t: p.zdzisiek(t, 'wskaz' if 0 else 'zlozone', yaw=klucz(t, (83., -.1), (84.6, -.25)), pitch=klucz(t, (83., .30), (84.4, .30), (84.7, .08)), brew=.8, brewk=.9, spoj=(-.3, klucz(t, (84.4, -.4), (84.7, 0))), usm=-.3), extra=slad, ruch=(1.0, 1.12))
@uj('R33', 87.30, 90.30)
def _():
    podw(); blok(range(-1, 2), 1); wejscie(); lampa('SPOT', (-1.4, -2.0, 4.8), 1500, '#ffe8c0', .08, (.0, -4.3, 1.2), kat=.42); lampa('AREA', (1.6, -2.6, 2.4), 16, '#86a4ff', .8, (0, -4.3, 1.4)); K = Kurier(); K.g.scale = (.97,) * 3; p = pelargonia(K.g); kamera((.75, -1.55, 1.25), (.0, -4.3, 1.08), 44, (0, -4.3, 1.5), 2.8)
    def a(t):
        m = usta('K', t); e = m.get('open', 0); s = gladko((t - 87.75) / .12); x = .55 - .55 * clamp((t - 87.3) / .45); f = t * 9 * (1 - s); K.g.location = (x, -4.3, 1.46 + .02 * abs(math.sin(f))); K.g.rotation_euler = (.12 * (1 - s) - .03 * s, 0, pi - 1.1 * (1 - s) + .15); K.nogi((-.12, -.2 * math.sin(f) * (1 - s), .1 * max(0, math.cos(f)) * (1 - s)), (.12, .2 * math.sin(f) * (1 - s), 0), 1.42); K.glowa(yaw=.1 * s, pitch=-.12 * s, usta={**m, 'wide': .5 * s, 'smile': .5 * s}, brew=.9 * s, brewk=.9, szer=.8 * s, spoj=(klucz(t, (88.6, 0), (88.8, .5), (89.3, .5), (89.5, -.5)), .2), mrug=0); p.location = (0, -.36, -.42); p.rotation_euler = (0, .05 * fala(t, 22) * s, 0)
        K.reka('p', (-.13, -.33, -.32), 'chwyt', (.3, -.8, .2), (-.8, 0, .4), (-1, .3, -.6)); K.reka('l', (.13, -.33, -.32), 'chwyt', (-.3, -.8, .2), (.8, 0, .4), (1, .3, -.6))
    return a, [K.g], dict(ruch=(1.0, 1.12))
solo('R34', 90.30, 93.95, 'h', lambda p, t: p.halina(t, 'wskaz', yaw=.12, pitch=.12 + .04 * fala(t, 19), roll=.05 * fala(t, 15), brew=-.4, brewk=-1., szer=.6, spoj=(.1, -.1), wych=.07, wsk=(.25, -.8, -.4)), lambda: kH(.16, 58), ruch=(1.0, 1.10))
solo('R35', 93.95, 96.00, 'z', lambda p, t: p.zdzisiek(t, yaw=0, pitch=.10, brew=-.3, brewk=.6, squint=.5, usm=-.2, spoj=(0, 0), mrugn=.4 if t < 95.4 else .95), lambda: kZ(-.05, 74), ruch=(1.0, 1.12))
@uj('R36', 96.00, 100.00)
def _():
    podw(); blok(range(-2, 3), 3); wejscie(); swiatla(.4, -7.5, .9); kamera((.2, -13.2, 1.5), (.1, -5, 2.5), 30, (0, -7.5, 1.2), 4.); d = Dol(0, 0, 0, torba=False); K = Kurier(); K.x = 0; p = pelargonia(K.g); p.location = (0, -.36, -.42); dk = Dol.__new__(Dol); dk.M = K; dk.t = None
    def a(t):
        x = droga(t, 96, 100, -2.6, 3.4); bieg(dk, t, x, -7.6, pi / 2, t * 12, yaw=-.35, pitch=0, us=dict(open=.4, wide=.4), brew=.9, szer=.8); K.reka('p', (-.13, -.33, -.32), 'chwyt', (.3, -.8, .2), (-.8, 0, .4), (-1, .3, -.6)); K.reka('l', (.13, -.33, -.32), 'chwyt', (-.3, -.8, .2), (.8, 0, .4), (1, .3, -.6)); bieg(d, t, x - 1.9, -7.4, pi / 2, t * 11 + 1, yaw=-.1, pitch=0, us=dict(open=.35), brew=-.2, brewk=-.9)
    return a, [K.g, d.M.g], dict(ruch=(1.0, 1.0), plansza='pytanie')
@uj('R37', 100.00, 105.30)
def _(): return None
