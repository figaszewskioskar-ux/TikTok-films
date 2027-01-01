"""Głos z miejsca zamiast z mikrofonu: odjęcie bliskości, kierunek ust, odbicia od ściany bloku, pokoju i bloku naprzeciwko."""
import numpy as np, subprocess; from scipy.signal import butter, sosfilt, fftconvolve, iirpeak, lfilter, firwin2
SR = 44100
def ff(a, wej=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', *a, '-f', 'f32le', '-'], input=wej, capture_output=True).stdout, 'f4').copy()
def wcz(f): return ff(['-i', f, '-ac', '1', '-af', 'adeclick=t=4,deesser=i=.35', '-ar', str(SR)])
def eq(x, P):   # krzywa (Hz, dB) → filtr liniowofazowy, opóźnienie usunięte
    f = np.r_[0, [p[0] for p in P], SR / 2]; g = 10 ** (np.r_[P[0][1], [p[1] for p in P], P[-1][1]] / 20); h = firwin2(1025, f / (SR / 2), g); return fftconvolve(x, h)[512:512 + len(x)]
def _szum(n, t60, lo, hi, z):
    r = np.random.RandomState(z); x = sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), r.randn(n)); return x * 10 ** (-3 * np.arange(n) / SR / t60)
def odp(M):
    """odpowiedź miejsca: M = okno | dwor | pokoj; energia odbić podana w dB względem dźwięku bezpośredniego"""
    n = int(1.3 * SR); h = np.zeros(n); h[0] = 1; E = lambda x, db: x / np.sqrt((x ** 2).sum()) * 10 ** (db / 20)
    if M == 'okno':    # stoją w otwartym oknie: parapet i ościeża, pokój za plecami, blok naprzeciwko
        for ms, a in ((1.9, .28), (3.4, -.20), (6.1, .22), (9.8, .16), (14.5, .12), (21, .09)): h[int(ms * SR / 1000)] += a
        o = np.zeros(n); k = int(.006 * SR); o[k:] = _szum(n - k, .38, 180, 4200, 1); h += E(o, -9); ech = ((.215, -21), (.262, -25), (.41, -29)); t = .9, -22
    elif M == 'dwor':  # z dołu, 12 m od okna: ściana za plecami i cały dziedziniec
        for ms, a in ((4.5, .45), (11, .26), (19, .22), (33, .17), (52, .13)): h[int(ms * SR / 1000)] += a
        ech = ((.168, -15), (.235, -18), (.37, -22)); t = 1.2, -13
    else:
        for ms, a in ((2.6, .30), (4.9, .26), (8.2, .2), (13, .16)): h[int(ms * SR / 1000)] += a
        o = np.zeros(n); k = int(.004 * SR); o[k:] = _szum(n - k, .45, 150, 5000, 2); h += E(o, -6); ech = (); t = .5, -40
    for s, db in ech: o = np.zeros(n); k = int(s * SR); m = int(.02 * SR); o[k:k + m] = _szum(m, .05, 250, 2200, int(s * 1e4)); h += E(o, db)
    o = np.zeros(n); k = int(.03 * SR); o[k:] = _szum(n - k, t[0], 250, 2600, 7); return h + E(o, t[1])
IR = {m: odp(m) for m in ('okno', 'dwor', 'pokoj')}
KRZ = dict(  # bliski mikrofon → kilka metrów: bez dołu i bez „powietrza”
    okno=((120, -26), (190, -12), (280, -6), (450, -2), (900, 0), (1800, 2.5), (3000, 2.5), (4500, .5), (7000, -5), (11000, -15)),
    dwor=((150, -26), (240, -13), (380, -6), (700, 0), (1500, 2), (2600, 1), (4000, -6), (6500, -15), (10000, -28)),
    pokoj=((110, -24), (180, -10), (300, -5), (600, -1), (1500, 1), (3000, 1), (5000, -4), (8000, -12), (12000, -22)))
def miejsce(x, m):
    y = fftconvolve(eq(x, KRZ[m]), IR[m])[:len(x) + int(.9 * SR)]; return y
