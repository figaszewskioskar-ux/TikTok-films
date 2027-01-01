"""Dźwięk odc. 2: czysty, suchy głos Haliny + efekty gagów + własne pizzicato. → dzwiek.wav (−14 LUFS)"""
import sys, json, subprocess, soundfile as sf, numpy as np; from akustyka import *; from akustyka import _szum; from efekty1 import pizz, uderz, swist, brzek, kap, _sfx; from plan import PLAN, S_, E_, SL, KON, KARTA, POCZ, I5, I7
CZ = {n: (a, b) for n, a, b in PLAN}; O = json.load(open('os.json')); n = int((KON + 1.5) * SR); G, T = np.zeros((n, 2)), np.zeros((n, 2)); rs = np.random.RandomState(3); N_ = lambda s: int(s * SR); tt = lambda d: np.arange(N_(d)) / SR
def dod(B, y, t, g=1., pan=0.): k = int(t * SR); y = y[max(0, -k):]; k = max(0, k); y = y[:max(0, n - k)]; B[k:k + len(y), 0] += y * g * min(1, 1 - pan); B[k:k + len(y), 1] += y * g * min(1, 1 + pan)
# ---------- głos: bez zwężania pasma; tylko odcięty dudniący dół, lekka kompresja i ślad pokoju
POZ = {'14': .80, '16': .72, '13': .85, '07': .95, '08': .9, '15': 1.08, 'N5': 1.08, 'N1': .66, 'N2': .98}
def glos(y):
    y = sosfilt(butter(2, 85, 'high', fs=SR, output='sos'), y); y = eq(y, ((100, -1), (220, 0), (700, .5), (2500, 1.5), (4500, 1), (8000, 0), (14000, 0))); return y
for i, (a, b, w) in O['kwestie'].items():
    y, _ = sf.read(f'glosy/{i}.wav'); y = glos(y); r = np.sqrt((y[np.abs(y) > .03 * np.abs(y).max()] ** 2).mean()); y = np.tanh(y / r * .135 * POZ.get(i, 1) * 1.1) / 1.1; dod(G, y, a)
    od = fftconvolve(y, _szum(N_(.35), .28, 250, 4200, 4))[:len(y) + N_(.35)]; od *= np.sqrt((y ** 2).mean() / max(1e-9, (od ** 2).mean())) * 10 ** (-25 / 20); dod(G, od, a + .012, 1, .2)
    if i == I5:   # echo po bloku
        for s, g_, p in ((.34, .20, -.5), (.68, .12, .5), (1.02, .07, -.4), (1.40, .04, .3)): dod(G, sosfilt(butter(2, [300, 2400], 'band', fs=SR, output='sos'), y), a + s, g_, p)
MUTE = []
for a, b, i in O['pik']:
    a, b = a - .03, b + .03; u, v = int(a * SR), int(b * SR); z = np.sin(2 * np.pi * 1000 * np.arange(v - u) / SR) * .19; m = 200; z[:m] *= np.linspace(0, 1, m); z[-m:] *= np.linspace(1, 0, m); MUTE.append((u, v, z))
# ---------- efekty
def dzwonek(): t = tt(.7); return (np.sin(2 * np.pi * 2210 * t) + .6 * np.sin(2 * np.pi * 3340 * t) + .4 * np.sin(2 * np.pi * 4890 * t)) * np.exp(-t * 6) / 2
def ding(): d = dzwonek(); o = np.zeros(len(d) + N_(.16)); o[:len(d)] += d; o[N_(.14):N_(.14) + len(d)] += d * .9; return o
def garnek_(f=410): t = tt(1.1); return sum(a * np.sin(2 * np.pi * f * k * t + i) * np.exp(-t * q) for i, (k, a, q) in enumerate(((1, 1, 4), (1.51, .8, 5), (2.37, .7, 6.5), (3.12, .5, 8), (4.63, .4, 11), (6.2, .3, 16)))) / 2.4 + .4 * np.r_[rs.randn(N_(.008)), np.zeros(N_(1.1) - N_(.008))]
def cyk(d, v=11.): o = np.zeros(N_(d) + 2000); c = sosfilt(butter(2, [2500, 7000], 'band', fs=SR, output='sos'), rs.randn(400)) * np.exp(-np.arange(400) / 60); [o.__setitem__(slice(k, k + 400), o[k:k + 400] + c * (.6 + .4 * rs.rand())) for k in (np.arange(0, d, 1 / v) * SR).astype(int)]; return o / np.abs(o).max()
def skrzyp(d=.3, f=620): t = tt(d); return np.sign(np.sin(2 * np.pi * (f * t + 90 * np.sin(t * 9)))) * .3 * np.sin(np.pi * t / d) ** 2
def szoruj(d): x = sosfilt(butter(2, [900, 4200], 'band', fs=SR, output='sos'), rs.randn(N_(d))); t = tt(d); return x / np.abs(x).max() * (.35 + .65 * np.abs(np.sin(t * 12))) * np.sin(np.pi * t / d) ** .4
def lomot():
    o = np.zeros(N_(1.3)); 
    for s, y, g in ((0, uderz(75, .4, .8), 1), (.05, garnek_(280), .35), (.16, uderz(110, .3, .7), .7), (.24, garnek_(520), .25), (.38, uderz(90, .25, .6), .45), (.50, dzwonek(), .3)): k = N_(s); y = y[:len(o) - k]; o[k:k + len(y)] += y * g
    return o
def toczy(d): t = tt(d); x = sosfilt(butter(2, [200, 900], 'band', fs=SR, output='sos'), rs.randn(len(t))); w = 6 + 26 * (t / d) ** 3; return x / np.abs(x).max() * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(w) / SR)) * np.minimum(1, t * 8)
def pst(f): t = tt(.16); return np.sin(2 * np.pi * (f * t + 300 * t * t)) * np.exp(-t * 26)
def piecz(): return uderz(95, .25, 1.)
E = lambda y, t, g=.1, p=0.: dod(T, y / max(1e-6, np.abs(y).max()), t, g, p)
for z, a, g in (('golebie', CZ['N03'][0], .03), ('pies', CZ['Y28'][0] + .9, .05), ('golebie', CZ['Y11'][0], .03)): E(_sfx(z), a, g)
for m, (a, b) in CZ.items():   # świst przy przebitkach
    if (m[0] == 'Y' or m in ('N03', 'N04')) and m not in ('Y30b', 'Y38'): E(swist(.22, 700, 4200), a - .10, .05, rs.uniform(-.5, .5))
# otwarcie: cicho, bez uderzeń. Plask papieru, daleki dzwonek, szelest
def plask(): t = tt(.12); x = sosfilt(butter(2, [500, 3800], 'band', fs=SR, output='sos'), rs.randn(len(t))); return x * np.minimum(1, t * 900) * np.exp(-t * 55)
def szelest(d): t = tt(d); x = sosfilt(butter(2, [1800, 8000], 'band', fs=SR, output='sos'), rs.randn(len(t))); w = np.interp(t, np.linspace(0, d, int(d * 22) + 2), rs.rand(int(d * 22) + 2) ** 2); return x * w * np.sin(np.pi * t / d) ** .5
def silnik(d): t = tt(d); f = 2 * np.pi * np.cumsum(27 + .8 * np.sin(t * 5)) / SR; x = sum(np.sin(f * k + k * k) / k ** .8 for k in range(1, 14)) + .5 * sosfilt(butter(2, [300, 1400], 'band', fs=SR, output='sos'), rs.randn(len(t))) * (1 + np.sin(f)); return x * np.minimum(1, t * 12) * np.minimum(1, (d - t) * 6)
def syk(d=.5): t = tt(d); return sosfilt(butter(2, [1500, 7000], 'band', fs=SR, output='sos'), rs.randn(len(t))) * np.exp(-t * 7)
E(plask(), POCZ + .015, .10); E(dzwonek(), POCZ + .40, .030, .4); E(dzwonek(), POCZ + .56, .024, .4); E(szelest(.5), CZ['N02'][0] - .03, .05); E(szelest(1.5), CZ['N03'][0], .05); E(szelest(1.6), CZ['N04'][0], .05); E(ding(), CZ['N03'][0] + .3, .05)
a, b = CZ['N06']; E(silnik(b - a + .15), a - .05, .13); E(syk(), a + .10, .07); [E(pst(1500), a + .25 + k, .03) for k in range(4)]; E(uderz(140, .18, .8), SL('N3', 7) - .03, .09); E(szelest(.3), SL('N3', 7) - .2, .03)
for m in ('N03', 'N04', 'Y15', 'Y17', 'Y24', 'Y25', 'Y32', 'Y34', 'Y38', 'Y43'): a, b = CZ[m]; E(cyk(b - a, 19 if m == 'Y38' else 12), a, .035)
a = SL('04', 8); E(brzek(), a, .07); E(dzwonek(), a + .52, .10); E(brzek(), a + .80, .06); E(garnek_(620), SL('04', 10), .07)
[E(uderz(150, .09, .9), CZ['Y12'][0] + .15 * k, .05) for k in range(11)]; E(pst(900), SL('05', 2), .05)
E(ding(), CZ['Y15'][0] + .25, .09); E(ding(), CZ['Y17'][0] + .10, .13); E(skrzyp(.5, 800), CZ['Y17'][0] + .35, .05); E(uderz(66, .4, .4), CZ['H16'][0], .15)
a = CZ['Y20'][0]; E(swist(.45, 300, 1800), a + .12, .12); E(lomot(), a + .55, .34); E(toczy(2.3), CZ['Y22'][0], .07); E(garnek_(300), CZ['Y22'][0] + 1.95, .10); E(uderz(120, .2, .8), CZ['Y22'][0] + 2.05, .08)
a = E_('09') + .04; E(garnek_(390), a + .03, .34); E(garnek_(405), a + .30, .10); E(ding(), CZ['Y24'][0] + .2, .06); E(pst(1300), CZ['H19'][0] + .95, .05)
[E(pst(500 + 45 * k), CZ['Y28'][0] + .32 + .62 * k / 14, .045, rs.uniform(-.6, .6)) for k in range(14)]
for w in (4, 6, 9): E(piecz(), SL('11', w), .16); E(pst(260), SL('11', w) + .10, .06)
E(uderz(55, .5, .2), CZ['Y32'][0] + .15, .14); E(uderz(66, .4, .4), CZ['H33'][0], .15); E(uderz(48, .8, .2), CZ['Y34'][0] + .95, .18)
E(brzek(), CZ['H35'][0] + .25, .035); E(uderz(44, .9, .15), S_('14') - .05, .15); E(uderz(50, .7, .5), S_(I5) + .1, .22); a = CZ['Y37'][0]; E(swist(.4, 200, 1500), a, .12); E(garnek_(430), a + .62, .20)
a = CZ['Y38'][0]; E(swist(.7, 250, 1300), a + .15, .14); E(skrzyp(.35, 900), a + .15, .06); E(ding(), a + .75, .10, .5); E(uderz(60, .4, .3), CZ['H40'][0], .13); E(pst(900), SL(I7, 0), .05); E(pst(700), SL(I7, 0) + .12, .05)
a, b = CZ['Y41']; E(silnik(b - a + .1), a - .03, .15); [E(sum(np.sin(2 * np.pi * f * tt(.34)) + .5 * np.sin(4 * np.pi * f * tt(.34)) for f in (311, 370)) * np.minimum(1, tt(.34) * 80) * np.minimum(1, (.34 - tt(.34)) * 40), a + k, .13) for k in (.30, .76)]
a, b = CZ['Y43']; E(silnik(b - a), a, .10); E(szelest(2.5), a + .2, .05); E(syk(.6), b - .75, .09); a = CZ['Y43'][0]; E(_sfx('keys')[:N_(1.6)], a + .1, .16); E(ding(), a + .55, .12); E(ding(), a + 1.2, .08); E(piecz(), a + .30, .13); a = KON - KARTA; E(uderz(50, .8, .35), a, .3); E(dzwonek(), a + .14, .07)
# ---------- własny motyw pizzicato (a-moll), szybki marsz; milknie na „to jest mój stary” i szept
MOT = [(0, 110), (1, 220), (1.5, 261.6), (2, 164.8), (3, 246.9), (3.5, 261.6), (4, 146.8), (5, 220), (5.5, 174.6), (6, 164.8), (7, 207.7), (7.5, 246.9)]
def podklad(a, b, g=.05, bpm=138, tr=1.):
    bt = 60 / bpm; k = 0
    while True:
        for m, f in MOT:
            t = a + (k * 8 + m) * bt
            if t > b - .12: return
            E(pizz(f * tr, .5), t, g * (1.2 if m in (0, 4) else .8), -.25 if int(m) % 2 else .2)
        k += 1
podklad(CZ['N03'][0], CZ['Y20'][0], .045); podklad(CZ['H23'][0], CZ['Y34'][0], .045, 144, 1.1225); podklad(CZ['Y38'][0], CZ['H39'][0], .06, 168, 1.1225); podklad(CZ['H40'][0], KON - KARTA, .05, 150)
p = sosfilt(butter(2, 420, 'low', fs=SR, output='sos'), rs.randn(n)) * .008 + sosfilt(butter(1, [300, 2200], 'band', fs=SR, output='sos'), rs.randn(n)) * .0022; T += p[:, None]
# muzyka i efekty schodzą pod głosem
e = np.abs(G).max(1); e = sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), e); T *= (1 - .45 * np.clip(e / .05, 0, 1))[:, None]
for u, v, z in MUTE: G[u:v] = z[:, None]; T[u:v] *= .3
X = (G + T)[int(round(POCZ * SR)):int(KON * SR)]; X[-3000:] *= np.linspace(1, 0, 3000)[:, None]; sf.write('dzwiek.sur.wav', X, SR); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'dzwiek.sur.wav', '-af', 'acompressor=threshold=-18dB:ratio=1.8:attack=12:release=150,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', 'dzwiek.wav']); print('dźwięk %.2f' % (KON - POCZ))
