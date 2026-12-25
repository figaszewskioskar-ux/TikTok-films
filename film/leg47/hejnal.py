"""Hejnał (melodia ludowa, domena publiczna) grany z próbek trąbki FluidR3 (MIT): wersje do filmu -> leg47/sfx/*.mp3
hej_dzien (urywa się), hej_noc (daleki, nie urywa się), hej_piaty (tuż za drzwiami, rozstrojony), hej_zabawka (Kuba dogrywa koniec)."""
import numpy as np, subprocess, os
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
def wczyt(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
MID = {'C4': 60, 'F4': 65, 'A4': 69, 'C5': 72, 'F5': 77}; S = {n: wczyt(f'{D}/dane/t_{n}.mp3') for n in MID}
for n in S: x = S[n]; i = np.argmax(np.abs(x) > .05 * np.abs(x).max()); S[n] = x[max(0, i - 200):]
def nuta(n, d, cent=0, glis=0, gl=1., legato=.96, ciach=False):
    x = S[n]; N = int(d * legato * SR); t = np.arange(N) / SR; vib = 1 + .0035 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - .35) / .4, 0, 1)
    r = 2 ** ((cent + glis * (t / max(d, .01)) ** 2) / 1200) * vib; p = np.cumsum(r)
    a, b = int(.35 * SR), int(1.0 * SR); L = b - a; p = np.where(p < b, p, a + (p - a) % L)   # pętla środka dla długich nut
    y = np.interp(p, np.arange(len(x)), x)
    q = np.where(np.cumsum(r) > b, 1, 0)
    fr = ((np.cumsum(r) - a) % L) / L; w = np.clip((fr - .8) / .2, 0, 1) * q; y = y * (1 - w) + np.interp(np.clip(p - L, 0, len(x) - 1), np.arange(len(x)), x) * w
    e = np.ones(N); at = min(N, int(.012 * SR)); e[:at] = np.linspace(0, 1, at); rl = min(N, int((.004 if ciach else .05) * SR)); e[-rl:] *= np.linspace(1, 0, rl); y = y * e * gl * (.86 + .14 * np.clip(t / .25, 0, 1)); return y / (np.abs(S[n]).max() + 1e-9)
# (nuta, ćwierćnuty)
F1 = [('F4', 2), ('A4', .25), ('C5', .25), ('F5', 2), ('C5', .5), ('A4', .5), ('F4', .5), ('C5', .75), ('C5', .25), ('C5', 2)]
F2 = [('A4', .5), ('C5', .5), ('A4', .5), ('C5', .5), ('F5', 1.5), ('C5', .5), ('A4', .5), ('F4', .5)]
KON = [('C4', .5), ('F4', .5), ('A4', .5), ('C5', 1.1)]                    # tu się urywa
FIN = [('C4', .5), ('F4', .5), ('A4', .5), ('C5', .75), ('C5', .25), ('F5', 3.4)]  # a tak nie powinien brzmieć nigdy
def graj(M, bpm, cent=None, glis_end=0, ciach=False):
    q = 60 / bpm; Y = np.zeros(int((sum(d for _, d in M) * q + .3) * SR)); p = 0
    for i, (n, d) in enumerate(M):
        y = nuta(n, d * q, cent(i) if cent else 0, glis_end if i == len(M) - 1 else 0, ciach=ciach and i == len(M) - 1); Y[p:p + len(y)] += y; p += int(d * q * SR)
    return Y[:p + int(.02 * SR)]
rng = np.random.default_rng(4)
def pogl(x, sek, jasn=.5, mokro=.35, pre=.02):
    n = int(sek * SR); t = np.arange(n) / SR; h = rng.standard_normal(n) * np.exp(-6.9 * t / sek); H = np.fft.rfft(h); f = np.fft.rfftfreq(n, 1 / SR); H *= 1 / (1 + (f / (1200 + 7000 * jasn)) ** 2); h = np.fft.irfft(H, n); h /= np.sqrt((h ** 2).sum())
    L = len(x) + n; N = 1 << int(np.ceil(np.log2(L))); w = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[:L]; w = np.concatenate([np.zeros(int(pre * SR)), w]); y = np.zeros(len(w)); y[:len(x)] = x * (1 - mokro); return y + w * mokro
def filtr(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))
def zapis(n, x, pk=.85):
    x = x / np.abs(x).max() * pk; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '160k', f'{D}/sfx/{n}.mp3'], input=x.astype(np.float32).tobytes(), check=True)
    w = f'{D}/../cache/sfx/{n}.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/sfx/{n}.mp3', '-ar', '48000', '-ac', '1', w], check=True); print(n, round(len(x) / SR, 2))
d = graj(F1[:4] + KON, 118, ciach=True); zapis('hej_dzien', pogl(d, 1.6, .7, .20)); print('urywa sie po', len(d) / SR)
noc = lambda i: -28 + 14 * np.sin(i * 1.7)
zapis('hej_noc', filtr(pogl(graj(F1 + F2 + FIN, 104, noc, -60), 4.2, .35, .55, .05), 160, 3800))
for k, (a, b) in enumerate([(0, 4), (4, 10)]): pass
strona = graj(F1[:4] + [('C5', .5), ('A4', .5), ('F4', 1.2)], 128, noc)
zapis('hej_strona', filtr(pogl(strona, 3.4, .45, .45, .04), 150, 4600))
p5 = graj(F1[:4] + FIN[3:], 92, lambda i: -70 + 22 * np.sin(i * 2.3), -240); p5b = np.interp(np.arange(len(p5)) * .5, np.arange(len(p5)), p5)[:len(p5)]; p5 = np.tanh((p5 + .35 * p5b) * 2.2)
zapis('hej_piaty', pogl(p5, 1.2, .6, .22, .01), .95)
z = graj(FIN[:5] + [('F5', 1.6)], 150, lambda i: 40 * np.sin(i * 3.1)); z = np.interp(np.arange(0, len(z), 1.0), np.arange(len(z)), z); zapis('hej_zabawka', filtr(pogl(z, .5, .8, .15), 700, 9000))
