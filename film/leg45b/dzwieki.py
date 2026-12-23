"""Dźwięki Jólakötturinna: składa gotowe efekty z surowych nagrań (katalog podany w argumencie) i zapisuje je
do cache/sfx/*.wav oraz leg45b/sfx/*.mp3 (te są w repozytorium, bo cache/ nie jest).  python3 dzwieki.py KATALOG"""
import sys, os, subprocess, wave
import numpy as np
SR = 48000; SRC = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); CA = os.path.join(HERE, '..', 'cache', 'sfx'); MP = os.path.join(HERE, 'sfx'); os.makedirs(MP, exist_ok=True)
rng = np.random.default_rng(45)


def rd(p, af=None):
    p = p if os.path.isabs(p) else os.path.join(SRC, p + '.wav')
    a = ['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ar', str(SR), '-ac', '1', '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, dtype='<f4').astype(float)


lib = lambda n, af=None: rd(os.path.join(CA, n + '.wav'), af)
wolniej = lambda k, extra='': f'aresample=48000,asetrate={int(48000 * k)},aresample=48000' + (',' + extra if extra else '')   # niżej i wolniej = większy zwierz
db = lambda d: 10 ** (d / 20)
norm = lambda x, d=0: x / (np.abs(x).max() + 1e-9) * db(d)
cut = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()


def fade(x, i=.01, o=.1):
    x = x.copy(); n = min(len(x), int(i * SR)); m = min(len(x), int(o * SR)); x[:n] *= np.sin(np.linspace(0, np.pi / 2, n)) ** 2; x[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2; return x


def mix(L, *P):   # długość [s], potem (sygnał, start, dB)
    o = np.zeros(int(L * SR))
    for x, t, d in P:
        i = int(t * SR); x = x[:max(0, len(o) - i)]; o[i:i + len(x)] += x * db(d)
    return o


def bas(L, f0, f1, tau):   # podbicie: spadający ton
    t = np.arange(int(L * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 7); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / tau) * (1 - np.exp(-t * 400))


def pasmo(L, lo, hi):   # szum w paśmie
    n = int(L * SR); X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= (1 / (1 + (lo / (f + 1e-3)) ** 6)) * (1 / (1 + (f / hi) ** 6)); return norm(np.fft.irfft(X, n))


def wr(n, x, d=-1, sat=1.0):
    x = np.tanh(norm(x) * sat) if sat != 1 else x; x = norm(x, d); p = os.path.join(CA, n + '.wav')
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-b:a', '160k', os.path.join(MP, n + '.mp3')], check=True); print(f'{n:16s} {len(x) / SR:5.2f} s')


# 1. mruczenie olbrzyma: prawdziwe kocie mruczenie, na przemian dwie wysokości, płynne przejścia
a = norm(rd('g2')); b = norm(rd('g2', wolniej(.955))); X = int(1.1 * SR); out = np.zeros(0)
for k in range(5):
    s = (a if k % 2 == 0 else b).copy(); r = np.linspace(0, np.pi / 2, X)
    if len(out): s[:X] *= np.sin(r); out[-X:] *= np.cos(r); out[-X:] += s[:X]; out = np.concatenate([out, s[X:]])
    else: out = s
wr('mruk_olbrzym', out, -1)
# 2. wąchanie i oddech
w = rd('wech1', wolniej(.62, 'highpass=f=90,acompressor=threshold=-30dB:ratio=4:attack=4:release=80')); w = norm(w)
wr('wech_olbrzym', mix(1.9, (fade(cut(w, .15, .75), .03, .16), 0, 0), (fade(cut(w, 1.35, 2.05), .03, .2), .82, 1), (fade(pasmo(.5, 140, 900), .12, .3), .05, -13), (fade(pasmo(.55, 140, 900), .12, .3), .88, -12)))
od = norm(rd('wech2', wolniej(.66)))
wr('oddech_olbrzym', fade(cut(od, 1.0, 3.6), .08, .5))
# 3. warkot, ryk i syk
g = norm(rd('warkot1', wolniej(.6, 'equalizer=f=90:t=q:w=1.2:g=5')));
wr('ryk_olbrzym', fade(cut(norm(rd('ryk1', wolniej(.85))), .05, 3.1), .02, .8))   # sam ryk: domieszki basu i miauku robiły z niego krowę
wr('miau_dal', fade(cut(norm(rd('ryk2', 'highpass=f=180,lowpass=f=3200,aecho=0.8:0.75:180|420|760:0.5|0.35|0.22')), .05, 3.6), .15, 1.2))
wr('warkot_olbrzym', fade(cut(g, 2.7, 6.2), .3, .8))
wr('wrzask_kota', fade(cut(norm(rd('ryk2')), .05, 2.1), .01, .7))
# 4. krok olbrzyma w głębokim śniegu
k1 = norm(rd('krok1', wolniej(.68))); k0 = norm(rd('krok'))
wr('krok_olbrzym', mix(2.4, (fade(cut(k1, 0, 1.3), .004, .5), .0, -3), (fade(cut(k0, 0, .7), .003, .3), 0, -2), (bas(1.6, 82, 31, .42), 0, 0), (fade(pasmo(1.6, 40, 190), .01, 1.3), .02, -9)), -1, 1.5)
# 5. zrywany dach i zmiażdżony dom
d1 = norm(rd('dach1', wolniej(.86))); d2 = norm(rd('dach2', wolniej(.8)))
wr('dach_rwie', mix(4.6, (fade(cut(d2, 1.45, 4.2), .02, .6), 0, 0), (fade(cut(d1, .3, 4.4), .5, 1.0), .25, -2), (fade(cut(d1, 2.6, 5.0), .1, .8), 1.5, -3), (fade(pasmo(4.2, 35, 120), .4, 1.4), .1, -8), (bas(1.4, 70, 30, .5), 1.65, -2)), -1, 1.4)
wr('dom_trzask', mix(3.4, (fade(cut(d2, 1.6, 3.4), .003, .7), 0, 0), (fade(cut(d1, .05, 3.2), .003, 1.2), .03, 0), (norm(lib('box_kick')), 0, -4), (bas(1.8, 88, 28, .55), 0, 1)), -1, 1.6)
# 6. śnieg z dachu, dudnienie ziemi, bieg w śniegu
la = norm(rd('lawina')); wr('lawina', fade(cut(la, 0, 3.6), .25, .5))
du = pasmo(9, 26, 88) * (1 + .5 * np.interp(np.arange(9 * SR), np.linspace(0, 9 * SR, 60), rng.random(60))); wr('dudnienie', du, -1, 1.6)
bi = norm(rd('bieg', 'highpass=f=120,lowpass=f=7000')); wr('bieg_snieg', fade(cut(bi, .1, 4.1), .02, .1))
# 7. dzwon i drżący kubek
wr('dzwon_wies', fade(norm(rd('dzwon', wolniej(.84))), .002, 1.5)); wr('kubek_drzy', fade(cut(norm(rd('brzek')), 0, 2.8), .1, .4))
