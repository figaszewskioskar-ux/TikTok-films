# głos + napisy + ruch ust + miks: python3 licytator/glos.py  (najpierw glosy.py i dzwiek.py)
import json, os, sys, subprocess, wave, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import config as C
SR = 48000; N = int((C.END + .3) * SR); FPS = 30
def wczytaj(p, af='anull', ss=None, to=None):
    r = subprocess.run(['ffmpeg', '-v', 'error', *(['-ss', str(ss), '-to', str(to)] if to else []), '-i', p, '-af', af, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float)
POGLOS = np.exp(-np.arange(int(.5 * SR)) / SR * 11) * np.random.default_rng(1).standard_normal(int(.5 * SR)); POGLOS[:int(.012 * SR)] = 0; POGLOS /= np.sqrt((POGLOS ** 2).sum())
glos = np.zeros(N); LINES = []; G = {}; KTO = {}
for sc, a, who, tempo, wys, cz in C.KW:
    t0 = C.ST[sc] + a; t = 0; zd = []; buf = []
    for uj, od, do, nap, pauza in cz:
        x = wczytaj(os.path.join(D, 'glosy', uj + '.mp3'), f'rubberband=tempo={tempo}:pitch={wys}:formant={"shifted" if who.startswith("stwor") else "preserved"},highpass=f=80,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3.5:attack=4:release=90', od, do)
        f = int(.006 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); d = len(x) / SR
        if nap: zd.append([round(t, 2), round(t + d + (pauza if pauza else 0), 2), nap])
        buf += [x, np.zeros(int(pauza * SR))]; t += d + pauza
    x = np.concatenate(buf); akt = np.abs(x) > .02; x = x / np.sqrt((x[akt] ** 2).mean()) * .16; x = np.tanh(x * 1.6) / 1.6
    i = int(t0 * SR); n = min(len(x), N - i); glos[i:i + n] += x[:n]; print(f'{sc:7} {who:7} {t0:6.2f} → {t0 + n / SR:6.2f}   scena do {C.ST[sc] + C.KN[sc][-1][1]:.2f}')
    if zd: LINES.append({'t': round(t0, 3), 'dur': round(t, 2), 'text': ' '.join(z[2] for z in zd), 'who': who, 'zd': zd})
    u = KTO.setdefault(who, np.zeros(int(C.END * FPS) + 2)); e = np.array([np.sqrt((x[max(0, k):k + SR // FPS] ** 2).mean()) for k in range(0, n, SR // FPS)]); e = np.clip(e / (np.percentile(e, 90) + 1e-9), 0, 1.15) ** .8; e[e < .12] = 0
    k0 = int(round(t0 * FPS)); u[k0:k0 + len(e)] = np.maximum(u[k0:k0 + len(e)], e[:len(u) - k0])
tl = [{'name': n, 'oStart': o, 'oEnd': round(o + C.KN[n][-1][0], 2), 'start': a, 'end': b, 'knots': [[round(p, 4), round(q, 4)] for p, q in C.KN[n]]} for (n, a, b), o in zip(C.SCENES, np.cumsum([0] + [C.KN[n][-1][0] for n, _, _ in C.SCENES]).round(2).tolist())]
open(os.path.join(D, 'timeline.js'), 'w').write('window.TIMELINE = ' + json.dumps(tl) + ';\nwindow.LINES = ' + json.dumps(LINES, ensure_ascii=False) + ';\nwindow.USTA = ' + json.dumps({k: [round(float(q), 2) for q in v] for k, v in KTO.items()}) + ';\n')
m = wczytaj(os.path.join(D, 'out/szkic.wav'))[:N]; m = np.pad(m, (0, N - len(m)))
ok = int(.05 * SR); env = np.convolve(np.abs(glos), np.ones(ok) / ok, 'same'); zaj = np.convolve((env > .008).astype(float), np.ones(int(.28 * SR)) / int(.28 * SR), 'same'); duck = 1 - .68 * np.clip(zaj * 1.6, 0, 1)
L = N + len(POGLOS); pog = np.fft.irfft(np.fft.rfft(glos, L) * np.fft.rfft(POGLOS, L), L)[:N]
s = glos + .085 * pog + m * duck * .55; print('głos', round(20 * np.log10(np.sqrt((glos[env > .008] ** 2).mean())), 1), 'dB, tło pod głosem', round(20 * np.log10(np.sqrt(((m * duck * .55)[env > .008] ** 2).mean())), 1), 'dB'); s = np.tanh(s * 1.2); s = s / np.abs(s).max() * .89
with wave.open(os.path.join(D, 'out/miks.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype('<i2').tobytes())
print(C.END, 's')
