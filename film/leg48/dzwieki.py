"""Własne dźwięki odcinka (bez kredytów): fajerwerki (pętla 12 s), dzwonek do drzwi, oddech dzieci. Zapis do ../cache/sfx."""
import numpy as np, wave, os
SR = 48000; r = np.random.default_rng(31); O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache', 'sfx'); os.makedirs(O, exist_ok=True)
def f(x, lo, hi):   # filtr pasmowy na FFT
    n = len(x); q = np.fft.rfftfreq(n, 1 / SR) + 1e-6; return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / q) ** 4) / np.sqrt(1 + (q / hi) ** 4), n)
def zap(n, x):
    x = np.tanh(x / np.abs(x).max() * 1.4) * .85
    with wave.open(os.path.join(O, n + '.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
N = 12 * SR; x = np.zeros(N + 4 * SR)
for k in range(26):   # wybuch: głuchy huk, echo od bloków, trzask iskier
    t0 = int(r.uniform(0, 12) * SR); d = r.uniform(.15, 1); t = np.arange(int(2.6 * SR)) / SR
    b = f(r.standard_normal(len(t)), 35, 260) * np.exp(-t * 5) * 5 + f(r.standard_normal(len(t)), 300, 1800) * np.exp(-t * 17) * 1.6
    for e, g in ((0, 1), (.19, .4), (.43, .22), (.8, .1)):
        i = t0 + int(e * SR); x[i:i + len(t)] += b[:len(x) - i] * g * d
    if r.random() < .55:
        for q in range(70):
            i = t0 + int((.35 + r.exponential(.4)) * SR); n = int(.012 * SR)
            if i + n < len(x): x[i:i + n] += f(r.standard_normal(n), 1800, 7000) * np.exp(-np.arange(n) / 90) * d * r.uniform(.3, 1.1)
    if r.random() < .3:
        t = np.arange(int(.9 * SR)) / SR; i = max(0, t0 - len(t)); fr = 900 + 1500 * t; x[i:i + len(t)] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / .9) ** 2 * .10 * d
x[:4 * SR] += x[N:]; zap('fajerwerki', x[:N])
t = np.arange(int(1.9 * SR)) / SR; y = np.zeros(len(t))   # stary dzwonek „bim-bam”
for t0, fr in ((0, 659.3), (.55, 523.3)):
    u = np.clip(t - t0, 0, None); on = t >= t0
    y += on * sum(a * np.sin(2 * np.pi * fr * m * u) * np.exp(-u * k) for m, a, k in ((1, 1, 3.2), (2.76, .35, 7), (5.4, .16, 13), (1.005, .5, 3)))
zap('dzwonek2', y)
t = np.arange(int(2.2 * SR)) / SR   # dwa nierówne oddechy naraz
o = sum(f(r.standard_normal(len(t)), a, b) * np.exp(-((t - c) / w) ** 2) * g for a, b, c, w, g in ((500, 2600, .45, .22, .7), (260, 1500, 1.25, .34, 1), (700, 3200, .62, .2, .5), (350, 1900, 1.5, .3, .8)))
zap('oddech_dz', o)
