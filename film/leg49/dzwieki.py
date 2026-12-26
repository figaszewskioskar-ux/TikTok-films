"""Nucona kołysanka Mamuny (własna melodia, synteza lokalna – bez kredytów). Wynik: cache/sfx/kolysanka.wav (pętla) i kolysanka_urwana.wav."""
import numpy as np, os, wave
SR = 48000; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache', 'sfx'); R = np.random.default_rng(49)
def pas(x, lo, hi): q = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6; return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / q) ** 4) / np.sqrt(1 + (q / hi) ** 4), len(x))
def splot(a, b): n = len(a) + len(b) - 1; return np.fft.irfft(np.fft.rfft(a, n) * np.fft.rfft(b, n), n)
# (półton od a, ile ćwierćnut): kołysanie na 3, moll
N = [(0, 2), (3, 1), (2, 2), (0, 1), (7, 2), (5, 1), (3, 3), (5, 2), (3, 1), (2, 2), (-1, 1), (0, 3), (None, 1.5)]
Q = .56; f0 = 220.0
def nuc(kon=1.0):
    n = int(sum(d for _, d in N) * Q * SR); f = np.zeros(n); a = np.zeros(n); p = 0; last = f0
    for s, d in N:
        m = int(d * Q * SR)
        if s is not None:
            g = f0 * 2 ** (s / 12); k = min(int(.13 * SR), m); f[p:p + m] = g; f[p:p + k] = last + (g - last) * (1 - np.cos(np.linspace(0, np.pi, k))) / 2
            e = np.ones(m); q = int(.10 * SR); e[:q] = np.linspace(.35, 1, q); e[-q:] = np.linspace(1, .35, q); a[p:p + m] = e * (.8 + .2 * np.sin(np.linspace(0, np.pi, m))); last = g
        else: f[p:p + m] = last; a[p:p + m] = np.linspace(.35, 0, m) ** 2
        p += m
    t = np.arange(n) / SR; vib = 1 + .010 * np.sin(2 * np.pi * 5.1 * t + .6 * np.sin(2 * np.pi * .3 * t)) * np.clip(np.sin(2 * np.pi * .4 * t) + .8, 0, 1) + .003 * np.interp(t, np.arange(0, t[-1] + .1, .05), R.normal(0, 1, len(np.arange(0, t[-1] + .1, .05))))
    ph = 2 * np.pi * np.cumsum(f * vib) / SR; x = np.zeros(n)
    for h in range(1, 15):  # „mmm”: mocny dół, nosowe wzmocnienia ok. 270 i 2200 Hz
        fh = f * h; G = np.exp(-((fh - 270) / 190) ** 2) + .16 * np.exp(-((fh - 1050) / 260) ** 2) + .07 * np.exp(-((fh - 2250) / 420) ** 2) + .012; x += G * np.sin(ph * h + h)
    odd = pas(R.normal(0, 1, n), 500, 3800) * .035; x = (x + odd) * a
    wd = int(.5 * SR); w = pas(R.normal(0, 1, wd), 900, 5200) * np.sin(np.linspace(0, np.pi, wd)) ** 2 * .09; x[-wd - int(.05 * SR):-int(.05 * SR)] += w
    return x
def poglos(x, s=2.4, mix=.42):
    k = int(s * SR); ir = R.normal(0, 1, k) * np.exp(-np.linspace(0, 6.5, k)); ir = pas(ir, 200, 3200); ir /= np.sqrt((ir ** 2).sum()); return np.concatenate([x, np.zeros(k)]) * (1 - mix) + mix * splot(np.concatenate([x, np.zeros(k)]), ir)[:len(x) + k]
def zapis(n, x):
    x = x / np.abs(x).max() * .7; w = wave.open(os.path.join(D, n), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close(); print(n, round(len(x) / SR, 2), 's')
x = nuc(); y = poglos(x); z = y[:len(x)].copy(); z[:len(y) - len(x)] += y[len(x):]; zapis('kolysanka.wav', z)
