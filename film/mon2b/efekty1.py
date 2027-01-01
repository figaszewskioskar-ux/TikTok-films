"""Efekty i cisza: uderzenia przy przebitkach, pizzicato, okiennica, łoskot lodu… (wszystko lokalnie, bez muzyki cudzej)"""
import json; from akustyka import *; from plan import PLAN, S_, E_, SL, KON, KARTA
CZ = {n: (a, b) for n, a, b in PLAN}; rs = np.random.RandomState(5); N_ = lambda s: int(s * SR)
def _sfx(z, a=0, b=None): x = ff(['-i', f'../cache/sfx/{z}.wav', '-ac', '1', '-ar', str(SR)]); x = x[N_(a):N_(b) if b else None]; return x / max(1e-6, np.abs(x).max())
def pizz(f, d=.55, g=1.):
    """szarpnięta struna (Karplus-Strong)"""
    n = N_(d); L = int(SR / f); b = rs.uniform(-1, 1, L); b = np.convolve(np.r_[b, b], np.ones(5) / 5, 'same')[:L]; o = np.empty(n)
    for i in range(n): o[i] = b[i % L]; b[i % L] = .4975 * (b[i % L] + b[(i + 1) % L])
    return o / np.abs(o).max() * np.minimum(1, np.linspace(1, 0, n) * 6) * g
def uderz(f=70, d=.35, sz=.3): t = np.arange(N_(d)) / SR; return np.sin(2 * np.pi * (f * t + f * .5 * (1 - np.exp(-t * 30)) / 15)) * np.exp(-t * 14) + sz * sosfilt(butter(2, 1400, 'low', fs=SR, output='sos'), rs.randn(len(t))) * np.exp(-t * 40)
def swist(d=.32, a=400, b=2600): n = N_(d); t = np.linspace(0, 1, n); x = rs.randn(n); o = sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x); return o / np.abs(o).max() * np.sin(np.pi * t) ** 1.5
def szron(d=.5): n = N_(d); o = np.zeros(n); [o.__setitem__(slice(k, min(n, k + 900)), o[k:min(n, k + 900)] + (np.sin(2 * np.pi * rs.uniform(2600, 7000) * np.arange(900) / SR) * np.exp(-np.arange(900) / 130) * rs.uniform(.2, 1))[:min(n, k + 900) - k]) for k in np.sort(rs.randint(0, n - 950, 34))]; return o / np.abs(o).max()
def kap(): t = np.arange(N_(.12)) / SR; return np.sin(2 * np.pi * (900 * t + 5200 * t * t)) * np.exp(-t * 38)
def brzek(): t = np.arange(N_(.5)) / SR; return sum(np.sin(2 * np.pi * f * t + i) * np.exp(-t * (9 + i * 2)) for i, f in enumerate((3120, 4410, 5630, 7210))) / 4
def projektor(d): n = N_(d); o = sosfilt(butter(2, [700, 4200], 'band', fs=SR, output='sos'), rs.randn(n)); k = (np.arange(n) / SR * 17) % 1; return o / np.abs(o).max() * np.exp(-k * 9)
# własny motyw: kroczące pizzicato na komediowe tło (a-moll, 104 bpm)
MOT = [(0, 110), (1, 220), (1.5, 261.6), (2, 164.8), (3, 246.9), (4, 146.8), (5, 220), (5.5, 174.6), (6, 164.8), (7, 207.7)]
def podklad(dod, T, a, b, g=.05, tr=1.):
    bt = 60 / 104; k = 0
    while True:
        for m, f in MOT:
            t = a + (k * 8 + m) * bt
            if t > b - .2: return
            dod(T, pizz(f * tr, .6), t, g * (1.15 if m in (0, 4) else .8), -.25 if m % 2 else .2)
        k += 1
def SF(dod, T):
    for z, a, g in (('golebie', .6, .035), ('pies', E_('09'), .03), ('golebie', S_('13'), .035), ('pies', S_('20') + .5, .03)): dod(T, _sfx(z), a, g)
    dod(T, uderz(55, .6, .6), .0, .34); dod(T, uderz(70, .4, .5), SL('00', 2) - .03, .20); dod(T, uderz(50, .7, .8), CZ['P05s'][0], .30); podklad(dod, T, CZ['P05s'][0], CZ['P18'][0] - .1); podklad(dod, T, S_('20'), E_('25') - .2, .05); podklad(dod, T, CZ['P29'][0] + .1, KON - .2, .085, 1.12)
    for n, (a, b) in CZ.items():
        if n.endswith('s') and n not in ('P11s',): dod(T, swist(), a - .16, .07); dod(T, uderz(85, .25), a, .10)
        if n.endswith('s'): dod(T, projektor(b - a), a, .010)
    for n in ('P07', 'P14', 'P21', 'P23', 'P28'): dod(T, uderz(75, .3), CZ[n][0], .12)
    t = CZ['P05s'][0]; [dod(T, swist(.22, 200, 900), t + u, .05) for u in (.7, 1.45)]
    t = SL('11', 2) + .30; dod(T, uderz(120, .25, 1.2), t, .30); dod(T, brzek(), t + .02, .03)
    t = S_('17'); w = SL('17', 3); dod(T, szron(.55), w + .1, .06); t2 = SL('17', 7) - .15 + .55; dod(T, uderz(65, .45, .8), t2, .28); dod(T, brzek(), t2, .05)
    a, b = CZ['P18']; [dod(T, kap(), a + u, .07) for u in np.arange(.02, S_('18') - a, .19)]; dod(T, szron(.5), S_('18') - .3, .06); dod(T, uderz(60, .6, .8), S_('18') - .02, .25); q_ = S_('18') + 1.05; dod(T, uderz(95, .3, .9), q_, .20); [dod(T, kap(), q_ + v, .16) for v in (.0, .04, .09, .15, .24)]; dod(T, brzek(), q_ + .02, .05)   # słowo spada do kałuży
    t = NN = CZ['P13'][0]; f = np.linspace(620, 170, N_(.7)); dod(T, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.linspace(1, 0, len(f)) ** .5 * .8, t + .72, .05); dod(T, uderz(120, .25, 1.1), t + 1.08, .22); dod(T, brzek(), t + 1.09, .07); dod(T, brzek(), t + 1.2, .04)   # hulajnoga pada
    a, b = CZ['P25k']; [dod(T, brzek(), a + u, .05 * g) for u, g in ((.02, 1), (.22, .6), (.43, .8), (.66, .5), (.95, .35))]; dod(T, uderz(55, .7), a, .16)
    dod(T, _sfx('tykanie'), CZ['P26'][0], .05) if os.path.exists('../cache/sfx/tykanie.wav') else [dod(T, uderz(900, .03, 1.), CZ['P26'][0] + u, .05) for u in (.1, .6, 1.1)]
    dod(T, uderz(60, .6), KON - KARTA, .2)
import os
