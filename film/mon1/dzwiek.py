"""Ścieżka dźwiękowa: głosy z pipami, osiedle, własna muzyczka komediowa (tuba, pizzicato, klarnet)."""
import numpy as np, subprocess, sys, json; from czas import *; from pauzy import nowy, stary, RAZEM, wyciete
from scipy.signal import butter, sosfilt, fftconvolve
O, PI, NA, AU, t_ = licz(); CZ = 103.3 + RAZEM; N = int(CZ * SR); mix = np.zeros((N, 2)); gl = np.zeros(N); rs = np.random.RandomState(3)
pas = lambda x, a, b, r=2: sosfilt(butter(r, [a, b], 'band', fs=SR, output='sos'), x)
dol = lambda x, f, r=2: sosfilt(butter(r, f, 'low', fs=SR, output='sos'), x); gor = lambda x, f, r=2: sosfilt(butter(r, f, 'high', fs=SR, output='sos'), x)
def dod(B, x, t, g=1., p=0., M=True):
    if M and wyciete(t): return
    t = nowy(t) if M else t; i = int(t * SR); x = x[:max(0, N - i)]; 
    if i < 0: x = x[-i:]; i = 0
    B[i:i + len(x), 0] += x * g * min(1, 1 - p); B[i:i + len(x), 1] += x * g * min(1, 1 + p)
def norm(x, r=.12): e = np.sqrt((x[np.abs(x) > .02 * np.abs(x).max()] ** 2).mean()); return x * r / e
echo = np.zeros(int(.5 * SR)); echo[0] = 1; [echo.__setitem__(int(d * SR), a) for d, a in ((.09, .22), (.17, .14), (.29, .08))]; pokoj = np.exp(-np.arange(int(.18 * SR)) / (.035 * SR)) * rs.randn(int(.18 * SR)) * .035; pokoj[0] = 1
POZ = dict(H=.13, Z=.13, M=.115, A=.125, D=.115); PAN = dict(H=-.12, Z=.12, M=0, A=.1, D=.05)
G = np.zeros((N, 2))
for i, (t, y) in AU.items():
    w = O[i][2]; y = norm(gor(y, 90), POZ[w]); y = np.tanh(y * 1.6) / 1.6
    if w in 'MA': y = fftconvolve(y, echo)[:len(y) + int(.4 * SR)]
    elif w == 'D': y = np.tanh(pas(y, 380, 3200, 3) * 3.4) / 2.2 + .0035 * pas(rs.randn(len(y)), 600, 4000)
    else: y = fftconvolve(y, pokoj)[:len(y) + 4000]
    if i in ('33', '34'): y = y * .82
    dod(G, y, t, 1, PAN[w])
# pełna cisza głosu pod pipnięciem (także pogłosu), 1 kHz
for a, b, _ in PI:
    i, j = int(nowy(a) * SR), int(nowy(b) * SR); G[i:j] = 0; n = j - i; s = np.sin(2 * np.pi * 1000 * np.arange(n) / SR) * .20; f = int(.004 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); mix[i:j] += s[:, None]
# zapowiedź krzyku w pierwszej sekundzie (z daleka)
t, y = AU['02']; y = fftconvolve(dol(norm(y[:int(.62 * SR)]), 2300), echo); dod(G, y, .0, .95, .10)
mix += G
# ---------- efekty ----------
SF = lambda n: wcz(f'../cache/sfx/{n}.wav')
def sf(n, t, g=.1, p=0, od=0, dl=None, tempo_=None):
    x = SF(n); x = x[int(od * SR):]; x = x[:int(dl * SR)] if dl else x
    if tempo_: x = np.interp(np.arange(0, len(x), tempo_), np.arange(len(x)), x)
    if len(x) < 100: return
    f = min(len(x) // 4, int(.03 * SR)); x = x.copy(); x[-f:] *= np.linspace(1, 0, f); x = x / (np.abs(x).max() + 1e-9) * g; dod(mix, x, t, 1, p)
szum = dol(rs.randn(N), 420) * .006 + pas(rs.randn(N), 200, 900) * .0015 * (1 + np.sin(np.arange(N) / SR * .7)); ZEW = [(0, 8.55), (13.3, 82.6), (86.6, 88.35), (94.1, 98.3)]; ob = np.zeros(N); [ob.__setitem__(slice(int(nowy(a) * SR), int(nowy(b) * SR)), 1) for a, b in ZEW]; ob = np.convolve(ob[::441], np.ones(12) / 12, 'same').repeat(441)[:N]; ob = np.pad(ob, (0, N - len(ob))); mix += (szum * (.35 + .65 * ob))[:, None]
[sf('golebie', a, .05, p) for a, p in ((6.9, -.5), (14.8, .5), (31.9, .6), (45.0, -.5), (58.2, .4), (78.5, -.4))]
[sf('pies', a, .035, .7) for a in (7.6, 60.0)]
def trzep(t, g=.12): x = np.exp(-np.arange(int(.22 * SR)) / (.030 * SR)) * dol(rs.randn(int(.22 * SR)), 900); dod(mix, fftconvolve(x / np.abs(x).max(), echo), t, g, -.55)
[trzep(a, .05) for a in (6.95, 7.45, 7.95, 8.4, 28.3, 28.8, 29.3, 44.5, 45.0, 45.5)]
sf('silnik_jazda', 6.4, .03, .4, dl=3); sf('whoosh', 1.9, .06); sf('whoosh', 8.5, .06); sf('stuk', 6.8, .16); sf('tykanie', 8.6, .05, dl=1.8); sf('skrzyp' if 0 else 'drzwi_skrzyp', 8.85, .03, dl=.5); sf('papier', 24.15, .16, dl=.6); sf('papier', 24.6, .14, dl=.6)
def iskra(t): x = gor(rs.randn(int(.09 * SR)), 2500) * np.exp(-np.arange(int(.09 * SR)) / (.018 * SR)); dod(mix, x, t, .035, .2)
[iskra(37.35 + q) for q in (0, .11, .3, .55, .63, .9, 1.1)]; sf('kapanie', 40.6, .05, dl=1.5); sf('papier', 44.5, .08, dl=1.2); sf('papier', 45.4, .07, dl=.8)
[sf('olowek', a, .12, dl=.9) for a in (56.0, 57.2, 58.0, 58.9)]; sf('whoosh', 61.05, .16); 
[sf('whoosh', 61.5 + q * .38, .05, (-1) ** q * .4, tempo_=.55) for q in range(4)]; [sf('keys', a, .10, dl=.5) for a in (61.15, 61.7, 62.4, 64.70)]
def gwizd(t0, t1, f0, f1, g): n = int((t1 - t0) * SR); f = np.geomspace(f0, f1, n); x = np.sin(2 * np.pi * np.cumsum(f + 12 * np.sin(np.arange(n) / SR * 38)) / SR); x *= np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (.03 * SR)); dod(mix, x, t0, g)
gwizd(61.6, 64.60, 1750, 480, .030)
UD = 64.62; x = np.sin(2 * np.pi * np.cumsum(95 * np.exp(-np.arange(int(.3 * SR)) / (.05 * SR)) + 55) / SR) * np.exp(-np.arange(int(.3 * SR)) / (.07 * SR)); dod(mix, x, UD, .55); sf('stuk', UD, .5); y = np.sin(2 * np.pi * 420 * np.arange(int(.7 * SR)) / SR * 1) * np.exp(-np.arange(int(.7 * SR)) / (.16 * SR)); dod(mix, y + .5 * np.sin(2 * np.pi * 1130 * np.arange(len(y)) / SR) * np.exp(-np.arange(len(y)) / (.1 * SR)), UD, .10)
[(lambda k: gwizd(65.15 + k * .16, 65.15 + k * .16 + .12, 2300 + 500 * (k % 2), 2500 + 500 * (k % 2), .012))(k) for k in range(6)]
sf('whoosh', 80.5, .18); [sf('papier', 80.75 + q * .35, .05, dl=.4) for q in range(4)]; sf('buzz', 85.30, .20, dl=.42); sf('buzz', 85.92, .20, dl=.42); sf('klamka', 86.45, .10, dl=.4); sf('pstryk', 88.35, .08); sf('powiad', 94.2, .12); sf('stuk', 94.15, .2); sf('dzwonek_ding', 98.35, .14)
# ---------- gagi ----------
def boing(t, g=.2, f0=180, dl=.6): n = int(dl * SR); k = np.arange(n) / SR; f = f0 * (1 + .45 * np.exp(-k * 5) * np.sin(2 * np.pi * 17 * k)) * (1 + .5 * k); ph = 2 * np.pi * np.cumsum(f) / SR; dod(mix, (np.sin(ph) + .5 * np.sin(2.01 * ph) + .25 * np.sin(3.98 * ph)) * np.exp(-k * 5.5) * np.minimum(1, k / .004), t, g)
def pop(t, g=.14, f0=420): n = int(.09 * SR); k = np.arange(n) / SR; dod(mix, np.sin(2 * np.pi * np.cumsum(f0 + 5200 * k) / SR) * np.exp(-k * 45), t, g)
def wah(t, L, g=.12):
    for f0, d in L: n = int(d * SR); k = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f0 * h * k * (1 - .03 * k / d)) / h for h in range(1, 14)); m = .5 - .5 * np.cos(2 * np.pi * np.minimum(1, k / d * 1.0)); y = pas(x, 250, 700) * (1 - m) + pas(x, 500, 2300) * m; dod(mix, y * np.minimum(1, k / .02) * np.minimum(1, (d - k) / .05) * .5, t, g); t += d
def skrzydla(t, n=6, g=.10): [dod(mix, pas(rs.randn(int(.05 * SR)), 300, 2500) * np.hanning(int(.05 * SR)), t + i * .075, g, .2) for i in range(n)]
def chrap(t, d=.75, g=.10): n = int(d * SR); k = np.arange(n) / SR; x = pas(rs.randn(n), 120, 900) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 27 * k))) * np.sin(np.pi * k / d) ** .7; dod(mix, x / np.abs(x).max(), t, g, .15)
from pauzy import nowy
[pop(q, .13) for q in (18.95, 43.35, 63.65, 79.55, 84.55, 88.95)]; [sf('whoosh', q - .05, .10) for q in (1.45, 26.55, 49.66, 75.80, 77.53)]; boing(9.1, .10, 240, .4)
skrzydla(28.45, 8, .10); pop(29.05, .16, 700); boing(29.08, .12, 330, .35); sf('golebie', 29.3, .09); sf('golebie', 32.5, .10)
chrap(46.35, .62, .16); sf('syk' if 0 else 'wdech', 47.0, .05, dl=.3); sf('stuk', 47.42, .30); boing(47.44, .12, 150, .35)
[(sf('hit_low', q, v), sf('stuk', q, v * .8)) for q, v in ((52.80, .22), (53.12, .28), (53.42, .36))]
boing(UD, .30, 170, .8); skrzydla(UD - .08, 10, .16); sf('golebie', UD + .1, .08); sf('miau_dal', 78.75, .20, -.3, dl=1.2); wah(78.36, [(233, .20), (175, .34)] if 0 else [(220, .28)], .07); boing(75.80, .07, 420, .25); sf('wrzask_krotki' if 0 else 'miau_dal', 7.3, .04, .4, dl=.9)
# ---------- muzyka: własna polka „podglądacza” ----------
BPM = 116; B = 60 / BPM; nuta = lambda m: 440 * 2 ** ((m - 69) / 12)
def pizz(m, d=.5, g=1.): 
    f = nuta(m); n = int(SR / f); L = int(d * SR); b = dol(rs.uniform(-1, 1, n), 3800); o = np.zeros(L); o[:n] = b
    from scipy.signal import lfilter
    x = np.zeros(L); x[:n] = b; o = lfilter([1], np.r_[1, np.zeros(n - 1), -.4965, -.4965], x); return o / np.abs(o).max() * g * np.exp(-np.arange(L) / (.22 * SR))
def tuba(m, d=.24): L = int(d * SR); k = np.arange(L) / SR; f = nuta(m); x = sum(a * np.sin(2 * np.pi * f * h * k) for h, a in ((1, 1), (2, .55), (3, .32), (4, .14), (5, .06))); return x * np.minimum(1, k / .015) * np.minimum(1, (d - k) / .05) * .5
def klar(m, d): L = int(d * SR); k = np.arange(L) / SR; f = nuta(m) * (1 + .004 * np.sin(2 * np.pi * 5.5 * k) * np.minimum(1, k / .2)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .45 * np.sin(3 * ph) + .18 * np.sin(5 * ph) + .05 * np.sin(7 * ph); return x * np.minimum(1, k / .03) * np.minimum(1, np.maximum(0, d - k) / .06) * .4
AK = [(45, 57, 60, 64), (45, 57, 60, 64), (40, 56, 59, 62), (45, 57, 60, 64), (50, 57, 62, 65), (45, 57, 60, 64), (40, 56, 59, 62), (45, 57, 60, 64)]
ME = [[(0, 76, .5), (.5, 75, .5), (1, 76, .5), (1.5, 72, .5), (2, 69, 1)], [(0, 72, .5), (.5, 71, .5), (1, 72, .5), (1.5, 69, .5), (2, 64, 1)], [(0, 68, .5), (.5, 71, .5), (1, 74, .5), (1.5, 71, .5), (2, 68, 1)], [(0, 69, .5), (.5, 71, .5), (1, 72, 1), (2.5, 76, .5)], [(0, 77, .5), (.5, 76, .5), (1, 77, .5), (1.5, 74, .5), (2, 69, 1)], [(0, 76, .5), (.5, 75, .5), (1, 76, .5), (1.5, 72, .5), (2, 69, 1)], [(0, 71, .5), (.5, 74, .5), (1, 71, .5), (1.5, 68, .5), (2, 64, .5), (2.5, 68, .5)], [(0, 69, 1), (2, 69, .5)]]
MU = np.zeros((N, 2)); TK = 4 * B * .75 * 1; TK = 3 * B if 0 else 4 * B * .5 * 2
def takt(t, i, mel=0, bas=1, g=1.):
    a = AK[i % 8]; [dod(MU, tuba(a[0] - (0 if q == 0 else 5)), t + q * 2 * B, .30 * g * bas, -.1, M=False) for q in (0, 1)]
    [[dod(MU, pizz(m, .3), t + (q * 2 + 1) * B, .10 * g, .25, M=False) for m in a[1:]] for q in (0, 1)]
    for b, m, d in ME[i % 8]:
        if mel == 1: dod(MU, pizz(m, .5), t + b * B * 1.33, .22 * g, .1, False)
        if mel == 2: dod(MU, klar(m - 12, d * B * 1.2), t + b * B * 1.33, .15 * g, -.2, False)
i = 0; t = 6.78
while t < CZ - 1:
    m = 1 if t < 9 or 30 < t < 34 or 66 < t < 72 or t > 89 else (2 if 18 < t < 24 or 44 < t < 48 or 80 < t < 84 else 0); takt(t, i, m); i += 1; t += TK
CISZ = [(0, 6.78), (52.6, 53.9), (61.3, 66.0), (85.2, 86.6), (42.3, 43.2), (80.3, 80.7)]; e = np.ones(N); [e.__setitem__(slice(int(nowy(a) * SR), int(nowy(b) * SR)), 0) for a, b in CISZ]; e = np.convolve(e[::441], np.ones(8) / 8, 'same').repeat(441)[:N]; e = np.pad(e, (0, N - len(e)), mode='edge')
[dod(MU, pizz(m, .4), 62.0 + k * .22, .10 + .012 * k, 0) for k, m in enumerate((57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67))]
le = np.abs(G).max(1)[::441]; le = np.convolve(le, np.ones(30) / 30, 'same'); du = 1 - .55 * np.clip(le / .05, 0, 1); du = du.repeat(441)[:N]; du = np.pad(du, (0, N - len(du)), mode='edge'); e2 = e.copy(); e2[int(nowy(61.9) * SR):int(nowy(64.6) * SR)] = 1
mix += MU * (e2 * du)[:, None] * .52
mix[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]; mix = np.tanh(mix * 1.5) / 1.5
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'out_surowy.wav'], input=mix.astype('f4').tobytes())
import re; q = subprocess.run(['ffmpeg', '-i', 'out_surowy.wav', '-af', 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140,loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(q[q.rfind('{'):q.rfind('}') + 1])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'out_surowy.wav', '-af', f"acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140,loudnorm=I=-14:TP=-1.2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", '-ar', '48000', 'dzwiek.wav'])
q = subprocess.run(['ffmpeg', '-i', 'dzwiek.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(re.findall(r'I:\s+(-?[\d.]+) LUFS', q)[-1], 'LUFS')
