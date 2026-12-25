# Dźwięk szkicu bez lektora: tło grozy + efekty dopasowane do kroków i akcji. python3 petryk/dzwiek.py → petryk/out/audio.wav
import json, re, subprocess, wave, numpy as np
from pathlib import Path
D = Path(__file__).parent; SR = 48000; src = (D / 'timeline.js').read_text(); TL = json.loads(re.search(r'TIMELINE = (.*?);\n', src).group(1)); S = {x['name']: x['start'] for x in TL}; END = TL[-1]['end']; N = int(END * SR) + SR // 4
bed = np.zeros((N, 2)); fx = np.zeros((N, 2)); rng = np.random.default_rng(7); P2 = 2 * np.pi; C = {}
def pl(n):
    if n not in C:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(D / f'../cache/sfx/{n}.wav'), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout; s = np.frombuffer(r, np.int16) / 32768; C[n] = s / (np.abs(s).max() + 1e-9)
    return C[n]
def w(s, t, g=1., pan=0., b=None):
    b = fx if b is None else b; i = max(0, int(t * SR)); n = min(len(s), N - i)
    if n > 0: b[i:i + n, 0] += s[:n] * g * (1 - max(0, pan)); b[i:i + n, 1] += s[:n] * g * (1 + min(0, pan))
def cut(s, a, d, fi=.01, fo=.08):
    a = 0 if a * SR >= len(s) - 100 else a
    s = s[int(a * SR):int((a + d) * SR)].copy(); k = min(len(s), int(fi * SR)); s[:k] *= np.linspace(0, 1, k); k = min(len(s), int(fo * SR)); s[-k:] *= np.linspace(1, 0, k); return s
def ton(s, r): return np.interp(np.arange(0, len(s) - 1, r), np.arange(len(s)), s)
def petla(n, a, b, g, fi=.4, fo=.4, r=1.):
    s = pl(n); s = ton(s, r) if r != 1 else s; L = int((b - a) * SR); x = min(len(s) // 4, SR // 2); st = len(s) - x; o = np.zeros(L + len(s)); e = s.copy(); e[:x] *= np.sin(np.linspace(0, np.pi / 2, x)); e[-x:] *= np.cos(np.linspace(0, np.pi / 2, x))
    for i in range(0, L, st): o[i:i + len(e)] += e
    w(cut(o, 0, b - a, fi, fo), a, g, b=bed)
tt = lambda d: np.arange(int(d * SR)) / SR
def dol(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def snieg(g=1.): x = tt(.20); n = rng.standard_normal(len(x)); n = dol(n, 5) - dol(n, 40); gr = np.abs(dol(rng.standard_normal(len(x)), 90)); return n * gr / gr.max() * np.minimum(1, x * 90) * np.exp(-x * 13) * 1.6 * g
def krok(f=95): x = tt(.16); return np.sin(P2 * f * x * (1 - x)) * np.exp(-x * 38) * .8 + dol(rng.standard_normal(len(x)), 12) * np.exp(-x * 60) * 1.3
def chrup():
    x = tt(.32); o = np.zeros(len(x))
    for _ in range(26): i = int(rng.beta(1.5, 3) * .26 * SR); m = min(700, len(x) - i); q = rng.standard_normal(m); o[i:i + m] += (q - dol(q, 7)) * np.exp(-np.arange(m) / rng.uniform(40, 190)) * rng.uniform(.2, .8)
    return o * .6
def pop(f=420): x = tt(.13); return np.sin(P2 * np.cumsum(f + 6900 * x) / SR) * np.exp(-x * 26) * .7
def mruk(f0, sy, d=.17):  # „głos” Papy: mrukliwe sylaby bez słów
    o = []
    for k in range(sy):
        x = tt(d * rng.uniform(.8, 1.25)); f = f0 * (1 + .12 * np.sin(k * 2.1) - .1 * x / d); ph = P2 * np.cumsum(f * (1 + .02 * np.sin(P2 * 27 * x))) / SR; F = [(520, 950), (380, 1700), (620, 1150)][k % 3]; s = sum(np.sin(ph * h) * (np.exp(-((f0 * h - F[0]) / 170) ** 2) + .5 * np.exp(-((f0 * h - F[1]) / 220) ** 2) + .12 / h) for h in range(1, 26)); o += [s * np.abs(np.sin(np.pi * x / x[-1])) ** .6, np.zeros(int(.045 * SR))]
    s = np.concatenate(o); return s / np.abs(s).max()
hit = lambda t, g=.5: w(pl('hit_low'), t, g)
k = S['karta']; kk = k - .6; e = S['epilog']; sk = S['skok1']; en = S['end']
# --- tło ---
petla('tension', 0, S['promo'], .085); petla('tension', S['promo'] + 5.3, S['ciemnosc'], .10); petla('tension', e, en + 5.2, .12); petla('drone', 0, S['promo'], .13); petla('drone', sk, S['ciemnosc'], .13); petla('drone', e, END, .15)
petla('kapanie', S['wejscie'], S['promo'], .10); petla('roomtone', S['klatka'], S['promo'], .16); petla('wind', S['podworko'], S['ciemnosc'], .15); petla('pfv_frytownice', S['budka'] + 2.4, S['ciemnosc'], .085, 1.5); petla('pfv_kuchnia', S['mem'], S['klatka'], .16); petla('heartbeat', S['ciemno'] + 1, S['promo'] + .3, .30); petla('heartbeat', S['zatoba'], S['umowa'] + 2.6, .22); petla('heartbeat', en, en + 4.2, .30)
petla('pf_radio', S['budka'] + .3, S['papa'] + 1.0, .10, 2., .1)   # radyjko w budce gaśnie, gdy się odwraca
# --- galeria ---
for i in range(5): w(pl('whoosh'), k + i * .37 - .05, .22); hit(k + i * .37 + .16, .35 + .06 * i)
w(cut(pl('drzwi_skrzyp'), 0, 1.4), kk + 3.6, .30); [w(cut(pl('kosci'), a, .5), kk + t, .35) for a, t in ((0, 3.8), (.3, 4.6))]; w(krok(70), kk + 5.65, .9); w(krok(66), kk + 6.15, .9); w(krok(80), kk + 6.62, .6); w(krok(80), kk + 7.05, .6); w(cut(pl('riser'), max(0, len(pl('riser')) / SR - 1.6), 1.6), kk + 5.75, .35); w(cut(pl('krzyk_a'), 0, 1.0, .01, .1), kk + 7.3, .60); w(pl('sting'), kk + 7.32, .35); hit(kk + 7.32, .8); w(cut(pl('drzwi_skrzyp'), .2, 1.2), kk + 4.6, .22); w(krok(55), kk + 5.05, 1.0)
# --- telefon, klatka, piwnica ---
w(pl('powiad'), S['mem'] + .15, .3); w(pop(500), S['mem'] + 1.6, .35); w(pop(380), S['mem'] + 2.6, .35); hit(S['mem'], .3); hit(S['klatka'], .4)
for i in range(6): w(krok(105), S['klatka'] + .25 + i * .60, .5)
w(cut(pl('drzwi_skrzyp'), 0, 1.6), S['klatka'] + 2.9, .32); hit(S['wejscie'], .45); w(cut(pl('oddech_olbrzym'), 0, 2.2, .3, .5), S['wejscie'] + 2.0, .22); hit(S['wejscie'] + 2.5, .5); hit(S['zart'], .3); w(cut(pl('oddech_olbrzym'), 0, 1.2, .2, .3), S['ignor'], .2); w(cut(pl('kosci'), 0, .3), S['ignor'] + 1.32, .3); hit(S['drugi'], .4)
w(cut(pl('kosci'), 0, 1.6), S['drugi'] + 1.5, .42); w(cut(pl('kosci'), .2, 1.0), S['drugi'] + 2.7, .36); hit(S['drugi'] + 2.6, .55); [w(pl('pstryk'), S['drugi'] + a, .35) for a in (3.75, 3.95, 4.2)]; hit(S['ciemno'] + .02, .6); w(pl('pstryk'), S['ciemno'] + 1.0, .4); w(cut(pl('drapanie'), 0, 1.2), S['ciemno'] + 3.0, .35, .5); w(cut(pl('drapanie'), 0, 2.6), S['sufit'] + .3, .42); hit(S['sufit'], .5); w(cut(pl('warkot_olbrzym'), 0, 1.6, .2, .3), S['sufit'] + 1.6, .32); w(cut(pl('riser'), max(0, len(pl('riser')) / SR - 2.2), 2.2), S['sufit'] + 1.0, .32)
p = S['promo']; w(pl('tasma_stop'), p, .5); w(pl('whoosh'), p + .7, .4); [w(pop(500 + 60 * i), p + 1.1 + i * .2, .35) for i in range(5)]; w(pl('pstryk'), p + 3.95, .5); w(pl('tasma_start'), p + 5.0, .35); petla('pf_dance', p + .8, p + 5.0, .13, .2, .2)
# --- skok i pościg ---
w(cut(pl('krzyk_b'), 0, 1.0, .01, .1), sk, .75); w(pl('sting'), sk, .4); hit(sk, .9); u = S['ucieczka']; f = 10.5 / np.pi
for i in range(int(3.6 * f)): w(krok(120), u + (i + .5) / f, .6, -.2)
for i in range(int(3.6 * 12 / np.pi)): w(krok(62), u + i * np.pi / 12, .5, .3)
w(cut(pl('warkot_olbrzym'), 0, 2.8, .1, .3), u + .3, .42); hit(u, .55); hit(u + 1.4, .5); z = S['podworko']; hit(z, .4)
for i in range(int(3.8 * f)): w(snieg(), z + (i + .5) / f, .8)
w(cut(pl('trzask_metal'), 0, .8), z, .25); hit(S['slady'], .35); hit(S['slady'] + 1.7, .35); w(snieg(1.8), S['slady'] + 2.33, 1.2); w(krok(58), S['slady'] + 2.35, .9); w(snieg(1.8), S['slady'] + 2.88, 1.2); hit(S['slady'] + 2.9, .55); b = S['budka']; hit(b, .35)
for i in range(int(2.9 * 5.3 / np.pi)): w(snieg(), b + (i + .5) * np.pi / 5.3, .7)
# --- budka ---
l = S['lada']; hit(l, .35); w(mruk(92, 2), l + .35, .42); w(mruk(88, 5), l + 1.1, .42); hit(l + 2.3, .35); q = S['frytka']; w(cut(pl('pfv_chichot'), 0, 1.2, .02, .3), q + 1.0, .28); [w(pop(700 + 90 * i), q + 1.0 + i * .45, .22) for i in range(5)]; g = S['papa']; [w(pl('pstryk'), g + a, .35) for a in (1.0, 1.2)]; w(cut(pl('kosci'), 0, .9), g + .7, .25); hit(g + 1.8, .7); w(pl('sting'), g + 1.8, .22); w(mruk(74, 7, .2), g + 2.6, .5)
h = S['zatoba']; hit(h + .9, .7); w(cut(pl('oddech_olbrzym'), 0, 2.4, .2, .4), h + 1.4, .30)
for i in range(4): w(snieg(1.2), h + 2.95 + i * np.pi / 5.0, .5 + .06 * i)
m = S['umowa']
for i in range(4): w(snieg(1.3), m + .3 + i * np.pi / 4.9, .8 - .1 * i, .3 - .2 * i)
w(cut(pl('oddech_olbrzym'), 0, 1.6, .2, .4), m + .8, .34); hit(m + 2.9, .4); w(mruk(80, 4, .19), m + 3.3, .42); w(pop(330), m + 4.8, .3); c = S['chrup']; hit(c, .35)
for i in range(6): w(chrup(), c + .12 + i * np.pi / 7.5, .75)
hit(c + 2.6, .9); w(pl('sting'), c + 2.6, .30); r = S['roleta']; hit(r + .05, .6); w(pl('whoosh'), r + 1.3, .5); w(krok(80), r + 1.55, 1.); hit(r + 1.6, .7); w(cut(pl('pfv_chichot'), 0, .9, .05, .3), r + 1.9, .22); w(cut(pl('lancuch'), 0, 1.1), r + 2.5, .4); w(pl('trzask_metal'), r + 3.58, .75); hit(r + 3.6, 1.); [w(cut(pl('door_bang'), 0, .3), r + 3.85 + i * .35, .5) for i in range(3)]; w(pl('pstryk'), r + 4.9, .5); hit(r + 4.92, .4)
# --- epilog, koniec ---
hit(e, .4); [w(pl('pstryk'), e + a, .25) for a in (4.6, 4.85, 5.1)]; w(cut(pl('kosci'), 0, 1.8), en + 1.3, .42); w(cut(pl('oddech_olbrzym'), 0, 2.0, .2, .3), en + 2.6, .38); w(cut(pl('riser'), max(0, len(pl('riser')) / SR - 3.4), 3.4, .5, .02), en + .9, .45); w(cut(pl('krzyk_c'), 0, 1.0, .01, .1), en + 4.3, .8); w(pl('sting'), en + 4.3, .45); hit(en + 4.3, 1.); w(pl('pstryk'), en + 8.38, .4); hit(en + 8.42, .55); w(cut(pl('pfv_chichot'), 0, 1.4, .1, .5), en + 7.2, .25)
# krótka cisza tuż przed uderzeniami, żeby skok bardziej uderzał
for t0 in (sk, kk + 7.3, en + 4.3): a, b2 = int((t0 - .22) * SR), int(t0 * SR); bed[a:b2] *= .12; fx[a:b2] *= .35
a = int((en + 5.05) * SR); q = np.linspace(1, .04, SR // 5)[:, None]; bed[a:a + SR // 5] *= q; fx[a:a + SR // 5] *= q; bed[a + SR // 5:a + SR] *= .04; fx[a + SR // 5:a + SR] *= .04
o = np.tanh((bed * .62 + fx * .95) * 1.0); (D / 'out').mkdir(exist_ok=True); o = o / np.abs(o).max() * .92
with wave.open(str(D / 'out/audio.wav'), 'wb') as f2: f2.setnchannels(2); f2.setsampwidth(2); f2.setframerate(SR); f2.writeframes((o * 32767).astype(np.int16).tobytes())
r10 = [round(20 * np.log10(np.sqrt((o[int(i * SR):int((i + 5) * SR)] ** 2).mean()) + 1e-9)) for i in range(0, int(END), 5)]; print('RMS co 5 s:', r10)
