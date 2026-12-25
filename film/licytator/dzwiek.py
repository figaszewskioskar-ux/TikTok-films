# ścieżka szkicu: zabawna skradająca się muzyczka (pizzicato + ksylofon) i efekty, wszystko liczone lokalnie. python3 licytator/dzwiek.py
import os, sys, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import config as C
SR = 48000; N = int((C.END + .3) * SR); mus = np.zeros(N); fx = np.zeros(N); T = C.T; rng = np.random.default_rng(4); P2 = 2 * np.pi
def wloz(b, s, t, g=1.0):
    i = int(t * SR)
    if i < 0: s = s[-i:]; i = 0
    n = min(len(s), len(b) - i)
    if n > 0: b[i:i + n] += s[:n] * g
tt = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pizz(m, d=.45): x = tt(d); f = hz(m); return sum(np.sin(P2 * f * k * x) * np.exp(-x * (7 + 5 * k)) / k ** 1.2 for k in range(1, 7)) * np.minimum(1, x * 400) * .5
def ksyl(m, d=.4): x = tt(d); f = hz(m); return (np.sin(P2 * f * x) * np.exp(-x * 11) + .35 * np.sin(P2 * f * 3.93 * x) * np.exp(-x * 26)) * .5
def szum(d): return rng.standard_normal(int(d * SR))
def dolno(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def szczotka(): x = tt(.07); s = szum(.07); return (s - dolno(s, 6)) * np.exp(-x * 70) * .16
def plik(n):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(D, '../cache/sfx', n + '.wav'), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    s = np.frombuffer(r, np.int16) / 32768; return s / (np.abs(s).max() + 1e-9)
def mlotek(): x = tt(.35); return (np.sin(P2 * 210 * x * (1 - .5 * x)) * np.exp(-x * 26) + .7 * np.sin(P2 * 620 * x) * np.exp(-x * 60) + .5 * szum(.35) * np.exp(-x * 160)) * .9 + .5 * np.sin(P2 * 85 * x) * np.exp(-x * 16)
def pop(f=420): x = tt(.13); return np.sin(P2 * np.cumsum(f + 1500 * x / .13 * .6) / SR) * np.exp(-x * 26) * .8
def slajd(a, b, d): x = tt(d); f = a * (b / a) ** (x / d); return np.sin(P2 * np.cumsum(f * (1 + .012 * np.sin(P2 * 7 * x))) / SR) * np.minimum(1, np.minimum(x * 40, (d - x) * 25)) * .4
def swierszcz(d): x = tt(d); o = ((x * 2.1) % 1 < .42) * (np.sin(P2 * 21 * x) > 0); return np.sin(P2 * 4300 * x) * dolno(o.astype(float), 180) * .30
def brzdek(f=2100): x = tt(.9); return sum(np.sin(P2 * f * k * x) * np.exp(-x * (5 + 3 * k)) for k in (1, 1.51, 2.7)) * .22
def plask(): x = tt(.22); return dolno(szum(.22), 14) * np.exp(-x * 30) * 2.2
def tlum(d):   # wesoły krzyk potworów: kilkanaście głosów z formantami i oklaski
    x = tt(d); o = np.zeros_like(x)
    for k in range(14):
        f0 = [95, 130, 180, 240, 310, 420][k % 6] * rng.uniform(.9, 1.1); f = f0 * (1 + .25 * np.exp(-((x - .25) / .3) ** 2) + .02 * np.sin(P2 * rng.uniform(4, 7) * x + k)); ph = P2 * np.cumsum(f) / SR
        g = sum(np.sin(ph * h) * np.exp(-((f0 * h - 720) / 330) ** 2 - .0) + .5 * np.sin(ph * h) * np.exp(-((f0 * h - 1200) / 260) ** 2) for h in range(1, 14)); o += g * np.clip((x - rng.uniform(0, .15)) * 9, 0, 1)
    o = o / np.abs(o).max() * .5
    for _ in range(int(60 * d)): wloz(o, (lambda s: (s - dolno(s, 30)) * np.exp(-np.arange(len(s)) / SR * 90))(szum(.05)), rng.uniform(.1, d - .1), rng.uniform(.05, .13))
    return o * np.clip((d - x) * 1.6, 0, 1)
def fanfara(t0):
    for dt, ms, d in ((0, (60, 64, 67), .16), (.16, (60, 64, 67), .16), (.32, (64, 67, 72), .8)):
        x = tt(d); s = sum(sum(np.sin(P2 * hz(m) * h * x) / h ** .9 for h in range(1, 9)) for m in ms) * np.minimum(1, x * 60) * np.exp(-x * 1.8) * np.clip((d - x) * 20, 0, 1); wloz(mus, s, t0 + dt, .075)
# --- muzyka: 132 uderzenia/min, a-moll, cisza na zwrocie ---
B = 60 / 132; BAS = [45, 52, 45, 52, 43, 50, 40, 47]; MEL = [69, None, 72, 71, 69, None, 64, None, 67, None, 71, 69, 68, None, 64, None]
def gra(a, b, wes=False, g=1.0):
    k = 0; t = a
    while t < b - .05:
        i = k // 2
        if k % 2 == 0: wloz(mus, pizz((48, 55, 53, 55, 52, 55, 50, 55)[i % 8] if wes else BAS[i % 8]), t, .42 * g)
        else: wloz(mus, szczotka(), t, .8 * g); wloz(mus, pizz((64, 67, 65, 67)[i % 4] if wes else (60, 64, 59, 62)[i % 4], .2), t, .13 * g)
        m = ([76, None, 79, 76, 74, 72, 74, None, 77, None, 76, 74, 72, None, 67, None] if wes else MEL)[k % 16]
        if m: wloz(mus, ksyl(m + 0), t, .24 * g)
        k += 1; t = a + k * B / 2
gra(.42, T('cisza') - .02); gra(T('pyt', .1), T('bo', 1.9), g=.62)
wloz(mus, pizz(45, .8), T('bo', 2.02), .5); wloz(mus, pizz(57, .8), T('bo', 2.02), .4)
gra(T('deal', 1.7), T('cta', 3.35), True, .8); fanfara(T('deal', .9)); fanfara(T('cta', 3.38))
# werbel przed młotkiem
x = tt(.75); wloz(fx, (lambda s: s - dolno(s, 9))(szum(.75)) * (.5 + .5 * np.sign(np.sin(P2 * 19 * x))) * np.linspace(.05, .5, len(x)), T('deal', .08), .28)
# --- efekty ---
M = mlotek(); wloz(fx, M, .28, 1); wloz(fx, M, 3.25, .8); wloz(fx, W0 := plik('whoosh'), 1.33, .22); wloz(fx, brzdek(1700), 1.6, .4); wloz(fx, M, T('deal', .85), 1.1)
for a, f in ((.02, 380), (1.12, 520), (2.32, 300), (3.15, 640)): wloz(fx, pop(f), T('licyt', a), .55)
W = plik('whoosh')
for n in ('licyt', 'strona', 'paczka', 'cta'): wloz(fx, W, T(n, -.12), .22)
wloz(fx, slajd(500, 900, .4), T('kuba', .2), .3); wloz(fx, swierszcz(2.3), T('cisza', .05), .5); wloz(fx, slajd(1300, 300, .40), T('cisza', .78), .30); wloz(fx, plask(), T('cisza', 1.18), .9); wloz(fx, slajd(900, 1900, .16), T('cisza', 1.73), .25); wloz(fx, brzdek(), T('cisza', 2.07), .8)
wloz(fx, slajd(280, 420, .5), T('pyt', .1), .3); wloz(fx, slajd(350, 1500, .3), T('bo', 1.98), .45); wloz(fx, pop(700), T('bo', 2.2), .5)
wloz(fx, tlum(1.9), T('deal', .95), .62); wloz(fx, pop(300), T('deal', .88), .7)
wloz(fx, pop(500), T('strona', 1.35), .5); wloz(fx, brzdek(1500), T('strona', 1.5), .22)
for i in range(8): wloz(fx, ksyl(84 - i, .1), T('czat', .55 + i * .11), .16)
wloz(fx, plik('tap'), T('czat', 1.95), .7); wloz(fx, plik('tap'), T('czat', 5.0), .7); wloz(fx, plik('elev_ding'), T('czat', 5.25), .25); [wloz(fx, plik('tap')[:3000], T('czat', 2.78 + i * .075), .16 + .05 * (i % 3)) for i in range(21)]; wloz(fx, slajd(300, 800, .4), T('paczka', .22), .3)
for i, a in enumerate((.75, 1.35, 1.95, 2.55, 3.15)): wloz(fx, pop(400 + i * 70), T('paczka', a), .5); wloz(fx, ksyl(72 + [0, 4, 7, 12, 16][i]), T('paczka', a), .5)
wloz(fx, pop(450), T('cta', 1.9), .6); wloz(fx, brzdek(1800), T('cta', 1.95), .3); wloz(fx, ksyl(96, .3), T('cta', 2.92), .3)
s = np.tanh((mus * .85 + fx * .9) * 1.1); s = s / np.abs(s).max() * .89; os.makedirs(os.path.join(D, 'out'), exist_ok=True)
with wave.open(os.path.join(D, 'out/szkic.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype('<i2').tobytes())
