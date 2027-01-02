"""Own synthesized music, ambience and effects + narrator -> audio/epXX.wav (48 kHz stereo).  sound.py ep01"""
import sys, os, json, math, importlib, numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt, resample_poly, oaconvolve
cv = lambda x, k: oaconvolve(np.asarray(x, float), np.ones(k) / k, 'same')
H = os.path.dirname(os.path.abspath(__file__)); EP = sys.argv[1]; SR = 48000; G = np.random.default_rng(5); C = json.load(open(f'{H}/episodes/{EP}_cues.json')); DUR = C[-1]['b']; N = int(DUR * SR); ax = lambda d: np.arange(int(d * SR)) / SR; pi2 = 2 * np.pi
def flt(x, lo=None, hi=None, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos') if lo and hi else butter(o, lo or hi, 'high' if lo else 'low', fs=SR, output='sos'), x)
nz = lambda d: G.standard_normal(int(d * SR)); env = lambda t, a, d: np.minimum(1, t / a) * np.exp(-t / d); swp = lambda f: np.sin(pi2 * np.cumsum(f) / SR)
def cat(*q):
    n = max(int(a * SR) + len(x) for a, x in q); y = np.zeros(n)
    for a, x in q: i = int(a * SR); y[i:i + len(x)] += x
    return y
def voicey(f0, d, fm, vib=0., br=.05, a=.03):   # little formant "creature" voice
    t = ax(d); f = np.interp(t / d, np.linspace(0, 1, len(f0)), f0) * (1 + vib * np.sin(pi2 * 6 * t)); ph = np.cumsum(f) / SR; s = 2 * (ph % 1) - 1 + br * G.standard_normal(len(t)); y = sum(g * flt(s, lo, hi) for lo, hi, g in fm); return y * np.minimum(1, t / a) * np.minimum(1, (d - t) / .07)
AH = ((600, 1000, 1), (1100, 1600, .5)); OO = ((250, 500, 1), (700, 1000, .25)); MM = ((120, 420, 1), (900, 1200, .1)); EE = ((280, 450, 1), (2000, 2800, .4))
def pop(b=1.): t = ax(.5); return swp(180 * b + 620 * b * np.exp(-t * 38)) * env(t, .001, .07) + .5 * flt(nz(.5), 900, 6000) * env(t, .001, .025) + .35 * flt(nz(.5), 200, 900) * env(np.maximum(0, t - .03), .05, .10)
def bell(f, d=1.2): t = ax(d); return sum(g * np.sin(pi2 * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 4), (2.76, .35, 8), (5.4, .15, 14))) * np.minimum(1, t / .002)
def whoosh(d=.45, hi=3500): t = ax(d); e = np.sin(np.pi * t / d) ** 2; x = nz(d); return (flt(x, 300, 1200) * (1 - t / d) + flt(x, 900, hi) * t / d) * e
def splash(k=1.): t = ax(.9); return flt(nz(.9), 350, 5000) * env(t, .004, .14 * k) + .6 * swp(140 + 200 * np.exp(-t * 20)) * env(t, .003, .09) + sum(np.pad(bell(900 + 700 * G.random(), .12) * .12, (int((.1 + .4 * G.random()) * SR), 0))[:len(t)] if 0 else 0 for _ in range(1))
def step(): t = ax(.14); return flt(nz(.14), 150, 1400) * env(t, .002, .022) + .5 * flt(nz(.14), 2000, 6000) * env(t, .004, .03)
def steps(n, dt): return cat(*[(i * dt + .01 * G.random(), step() * (.8 + .4 * G.random())) for i in range(n)])
def creak(d=.5): t = ax(d); f = 260 + 160 * np.sin(pi2 * 2.1 * t) + 60 * t / d; p = np.cumsum(f * .18) / SR; x = (np.diff(np.floor(p), prepend=0) > 0) * 1.; return flt(x, 500, 2600) * 14 * np.sin(np.pi * t / d) ** .5
def snore(): return 0
B_ = lambda *q: cat(*q)
def brass(f, d): t = ax(d); return flt(np.sign(np.sin(pi2 * f * t + .02 * np.sin(pi2 * 5 * t))) * .6 + np.sin(pi2 * f * t), None, 900) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06)
SF = dict(pop=lambda: pop(), pop_s=lambda: pop(1.7) * .8, bigpop=lambda: B_((0, pop(.7) * 1.2), (.0, whoosh(.5)), (.02, swp(60 + 80 * np.exp(-ax(.6) * 9)) * env(ax(.6), .002, .2)), (.10, flt(nz(1.), 300, 2500) * env(ax(1.), .05, .2) * .3)), sparkle=lambda: B_(*[(i * .055, bell(f * 2, .9) * .35) for i, f in enumerate((659, 784, 988, 1319, 1568))]), chord=lambda: B_(*[(i * .03, bell(f, 2.2) * .5) for i, f in enumerate((262, 330, 392, 523, 659, 784))]), whoosh=lambda: whoosh(), steps=lambda: steps(5, .26), steps_run=lambda: steps(9, .155), splash=lambda: splash(1.4), splash_s=lambda: splash(.7) * .6, splat=lambda: B_((0, splash(1.)), (0, flt(nz(.2), None, 500) * env(ax(.2), .002, .05) * 2)), squelch=lambda: voicey([300, 700, 250], .18, OO, br=.6),
 strain=lambda: voicey([118, 150, 165, 120], .75, MM, .05, .12) * 1.6, strain_kid=lambda: voicey([300, 390, 420, 330], .6, MM, .05, .1) * 1.5, grumble=lambda: voicey([105, 88, 112, 84, 78], .9, MM, .10, .2) * 1.8, hmph=lambda: voicey([170, 130], .28, MM, 0, .5, .01) * 1.8, gasp=lambda: flt(nz(.4), 1200, 4200) * np.sin(np.pi * ax(.4) / .4) ** 2 * .8 + voicey([380, 560], .4, AH, 0, .3) * .5, giggle=lambda: B_(*[(i * .13, voicey([520 - 25 * i, 430 - 20 * i], .10, EE, 0, .2, .01)) for i in range(4)]), giggle_m=lambda: B_(*[(i * .16, voicey([190 - 8 * i, 150 - 6 * i], .12, AH, 0, .2, .01)) for i in range(4)]), sigh=lambda: voicey([210, 180, 130], .7, AH, .02, .9) * .9, sniff=lambda: B_((0, flt(nz(.16), 1500, 6000) * np.hanning(int(.16 * SR))), (.26, flt(nz(.2), 1800, 6500) * np.hanning(int(.2 * SR)))), aww=lambda: voicey([500, 560, 420], .6, AH, .03) * .7, gulp=lambda: B_((0, swp(190 + 260 * ax(.13) / .13) * np.hanning(int(.13 * SR))), (.17, swp(420 - 240 * ax(.16) / .16) * np.hanning(int(.16 * SR)) * 1.1)),
 coo=lambda: B_((0, voicey([330, 420, 400], .22, OO, .05, .08)), (.26, voicey([400, 470, 360], .40, OO, .09, .08))) * 1.4, coo_low=lambda: voicey([240, 300, 260, 200], .75, OO, .10, .1) * 1.5, birds=lambda: B_(*[(x, swp(2600 + 900 * np.sin(pi2 * 11 * ax(.16)) + y) * np.hanning(int(.16 * SR)) * .3) for x, y in ((0, 0), (.22, 500), (.9, 200), (1.1, 700))]), creak=lambda: creak(), snap=lambda: B_((0, flt(nz(.12), 800, 7000) * env(ax(.12), .001, .018) * 1.5), (0, swp(300 * np.exp(-ax(.2) * 12)) * env(ax(.2), .001, .05))), ding=lambda: bell(1047), ding_low=lambda: bell(262, 1.6) * .8, boing=lambda: (lambda t: swp(190 + 120 * t / .35 + 45 * np.sin(pi2 * 17 * t)) * env(t, .004, .13))(ax(.45)), rise=lambda: B_(*[(i * .08, bell(f, .7) * .5) for i, f in enumerate((392, 440, 523, 659))]), heart=lambda: B_((0, bell(523, 1.4) * .5), (.16, bell(784, 1.6) * .5)), clatter=lambda: B_(*[(x, bell(f, .2) * .35 + np.pad(step(), (0, int(.06 * SR)))[:int(.2 * SR)]) for x, f in ((0, 700), (.10, 860), (.17, 640), (.22, 760))]),
 thunder=lambda: (lambda t: np.tanh(flt(nz(2.4), None, 160, 3) * 7 * env(t, .01, .75)) + flt(nz(2.4), 300, 2500) * env(t, .002, .09) * .7)(ax(2.4)), rain_hit=lambda: flt(nz(.9), 1200, 7000) * np.sin(np.pi * ax(.9) / .9) ** 1.5 * .35, wind=lambda: flt(nz(1.8), 250, 700) * np.sin(np.pi * ax(1.8) / 1.8) ** 2, slip=lambda: swp(900 - 500 * ax(.32) / .32) * np.hanning(int(.32 * SR)) + .4 * whoosh(.32), sad=lambda: B_(*[(i * .24, bell(f, 1.3) * .55) for i, f in enumerate((440, 392, 349, 330))]), sadtrombone=lambda: B_((0, brass(233, .2)), (.22, brass(220, .2)), (.44, brass(208, .45))) * .6, tuba=lambda: B_((0, brass(87, .22)), (.26, brass(65, .5))) * .9, crickets=lambda: B_(*[(i * .32 + j * .045, np.sin(pi2 * 4300 * ax(.03)) * np.hanning(int(.03 * SR)) * .4) for i in range(3) for j in range(3)]), drumroll=lambda: (lambda t: flt(nz(.9), 180, 2500) * (.5 + .5 * np.sign(np.sin(pi2 * 21 * t))) * (t / .9) ** 1.2 * .7)(ax(.9)), cheer=lambda: sum(voicey([300 * k, 420 * k, 380 * k], 1.2, AH, .03, .3, .2) for k in (.6, .8, 1., 1.2, 1.5)) * .35, violin=lambda: B_(*[(i * .17, flt(voicey([f, f], .11, ((500, 3000, 1),), .02, .02, .01), 400, 4000) * .6) for i, f in enumerate((440, 466, 440, 466, 494, 523, 554, 587))]))
_t = lambda d, f0, f1, k, dec, a=.004: swp(f1 + (f0 - f1) * np.exp(-ax(d) * k)) * env(ax(d), a, dec)
SF.update(bum=lambda: _t(.7, 150, 62, 14, .16) + .35 * _t(.7, 300, 124, 14, .07), bumlow=lambda: _t(.9, 110, 44, 10, .24) + .45 * _t(.9, 220, 88, 10, .10), puf=lambda: cat((0, flt(nz(.5), 200, 1500) * env(ax(.5), .012, .10)), (0, _t(.3, 170, 70, 20, .07) * .7), (.10, flt(nz(.7), 1500, 5000) * np.sin(np.pi * ax(.7) / .7) ** 2 * .12)),
 hic=lambda: cat((0, voicey([360, 620, 820], .12, OO, 0., .03, .01) * 1.5), (.10, _t(.10, 900, 500, 30, .03) * .5)), plum=lambda: cat((0, bell(1046.5, 1.6) * .8), (.0, _t(.25, 900, 520, 30, .05) * .5), (.16, bell(1568., 1.4) * .35)),
 klik=lambda: cat((0, flt(nz(.05), 1200, 7000) * env(ax(.05), .0005, .008)), (.035, flt(nz(.06), 500, 3000) * env(ax(.06), .0005, .012) * .8)), rattle=lambda: cat(*[(i * .075 + .01 * G.random(), flt(nz(.04), 900, 5000) * env(ax(.04), .001, .007) * (.4 + .06 * i)) for i in range(14)]),
 chalk=lambda: cat(*[(i * .13, flt(nz(.10), 1800, 6000) * np.sin(np.pi * ax(.10) / .10) * (.5 + .5 * G.random())) for i in range(7)]), muffled=lambda: flt(bell(523., 1.) + .5 * bell(784., 1.), None, 900) * 1.2, softsteps=lambda: cat(*[(i * .21, flt(nz(.12), 120, 700) * env(ax(.12), .010, .025)) for i in range(8)]),
 fingers=lambda: cat(*[(i * .055 + .02 * G.random(), flt(nz(.03), 700, 3500) * env(ax(.03), .003, .006) * (.4 + .6 * G.random())) for i in range(14)]), blow=lambda: flt(nz(1.1), 500, 2600) * np.sin(np.pi * ax(1.1) / 1.1) ** 1.5 * .5, squeak=lambda: _t(.22, 480, 900, 12, .09, .03), tinyscream=lambda: flt(nz(1.0), 1800, 5200) * np.sin(np.pi * ax(1.0) / 1.0) * (.7 + .3 * np.sin(pi2 * 9 * ax(1.0))) * .5 + .25 * voicey([700, 860, 820], 1.0, OO, .03, .3),
 whoosh_low=lambda: flt(whoosh(1.1, 1200), None, 700) * 1.6, hum=lambda: voicey([95, 110, 104, 92], 1.1, MM, .02, .05) * 1.3, cheer_soft=lambda: flt(cat(*[(.12 * i * G.random(), SF['cheer']()) for i in range(2)]), None, 2600))
SF.update(woof=lambda: cat((0, voicey([560, 820, 420], .16, OO, 0., .10, .008) * 1.6), (.0, flt(nz(.10), 500, 2500) * env(ax(.10), .003, .02) * .5)), yips=lambda: cat(*[(i * .17 + .05 * G.random(), voicey([700 + 250 * G.random(), 1000, 620], .10, OO, 0., .08, .006) * (.5 + .5 * G.random())) for i in range(5)]), achoo=lambda: cat((0, voicey([420, 560], .20, EE, 0., .25, .05) * .8), (.24, flt(nz(.35), 1500, 8000) * env(ax(.35), .004, .07) * 1.2), (.26, _t(.2, 700, 300, 18, .05)), (.30, SF['sparkle']() * .6)))
# ---------- music: bouncy plucks + bass + shaker; minor in the sad part, big major after the pop ----------
def pluck(f, d=.55, br=.5):
    n = int(SR / f); b = flt(G.uniform(-1, 1, n * 3), None, 2600)[-n:]; L = int(d * SR); y = np.zeros(L); k = .996 - .002 * (f > 500); 
    for i in range(0, L, n): m = min(n, L - i); y[i:i + m] = b[:m]; b = k * (.5 * b + .5 * np.roll(b, 1))
    return y * np.minimum(1, (d - ax(d)) / .05)[:L]
PC = {}
def pl(m, d=.55): PC[m, d] = PC.get((m, d)) if (m, d) in PC else pluck(440 * 2 ** ((m - 69) / 12), d) / 1.0; return PC[m, d]
def music(sad0, pop_, sad_end):
    y = np.zeros((N + SR * 3, 2)); bt = 60 / BPM; add = lambda t, x, g, p=0.: (lambda i: np.add.at(y, (slice(i, i + len(x)),), np.c_[x * g * (1 - max(0, p)), x * g * (1 + min(0, p))]) if 0 <= i and i + len(x) < len(y) else None)(int(t * SR))
    A = ((60, 64, 67), (57, 60, 64), (65, 69, 72), (67, 71, 74)); S = ((57, 60, 64), (53, 57, 60), (57, 60, 64), (55, 59, 62)); ME = (76, None, 79, 76, 72, None, 74, None, 76, 79, 81, None, 79, None, None, None); sh = flt(nz(.05), 5000, 12000) * env(ax(.05), .002, .012); clap = flt(nz(.12), 900, 5000) * env(ax(.12), .001, .03)
    t = 0.; k = 0
    while t < DUR:
        sad = sad0 <= t < pop_ - .1; b = k // 2; ch = (S if sad else A)[(b // 4) % 4]
        if sad:
            if k % 2 == 0: add(t, pl(ch[(k // 2) % 3] + 12, 1.1), .30, .2)
            if k % 8 == 0: add(t, pl(ch[0] - 12, 1.1), .35)
        else:
            if k % 4 == 0: add(t, pl(ch[0] - 24 + 12 * 0 + (7 if k % 8 == 4 else 0), .5), .55)
            if k % 4 == 2: [add(t + j * .012, pl(c, .25), .22, .35) for j, c in enumerate(ch)]
            if k % 4 == 3: add(t, pl(ch[1], .2), .12, -.3)
            m = ME[k % 16]
            if m and (k // 16) % 2 == 0 or (m and t > pop_): add(t, pl(m + (0 if (k // 16) % 4 < 2 else -3 if m == 79 else 0), .45), .26, -.35)
            add(t + (k % 2) * .02, sh, .05 + .05 * (k % 2), .1)
            if k % 4 == 2: add(t, clap, .16 if t < pop_ else .24, .15)
            if k % 2 == 0: add(t, swp(50 + 90 * np.exp(-ax(.18) * 30)) * env(ax(.18), .002, .06), (.28 if t < pop_ else .42) if k % 4 == 0 else .0)
        t += bt / 2; k += 1
    y = y[:N]; e = np.ones(N); i = int((pop_ - .55) * SR); e[i:int(pop_ * SR)] = 0.; f = int(.15 * SR); e = cv(e, f); return y * e[:, None]
def calm(sad0, pop_, sad_end):
    """soft glass tones over long slow chords: no drums, no bass line; a mystery that stays friendly (own tune)"""
    y = np.zeros((N + SR * 6, 2)); bt = 1.72
    def tone(m, d, a=.05): t = ax(d); f = 440 * 2 ** ((m - 69) / 12); return (np.sin(pi2 * f * t) + .30 * np.sin(pi2 * 2 * f * t + .4) * np.exp(-t * 1.5) + .12 * np.sin(pi2 * 3 * f * t) * np.exp(-t * 3) + .5 * np.sin(pi2 * f * 1.003 * t)) * (1 - .22 * np.sin(pi2 * 5.2 * t) ** 2) * np.minimum(1, t / a) * np.exp(-t * .75) * np.minimum(1, (d - t) / .5)
    def add(t, x, g, p=0.):
        i = int(t * SR)
        if i + len(x) < len(y): y[i:i + len(x)] += np.c_[x * (1 - max(0, p)), x * (1 + min(0, p))] * g
    A = ((71, 76, 52), (74, 79, 55), (69, 76, 57), (67, 74, 55), (72, 79, 48), (71, 78, 59), (69, 72, 57), (71, 74, 52)); W_ = ((72, 76, 48), (74, 79, 55), (72, 81, 53), (71, 79, 55)); ME = (83, None, 79, None, 86, 84, None, None, 81, None, 83, None, 78, None, None, None); t = 0.; k = 0
    while t < DUR + 1:
        warm = t >= pop_ - .2; a, b, c = (W_[k % 4] if warm else A[k % 8]); add(t, tone(a, 3.2), .5, -.25); add(t + .02, tone(b, 3.2), .42, .25); add(t, tone(c, 3.6, .5), .10)
        for j in (0, 1):
            m = ME[(k * 2 + j) % 16]
            if m and not (sad0 <= t < pop_ and j): add(t + j * bt / 2 + .43, pl(m, 1.1) if 0 else tone(m, 1.8, .006), .17, .4 * (-1) ** j)
        t += bt; k += 1
    y = y + .35 * np.roll(y, int(.31 * SR), 0) + .2 * np.roll(y, int(.53 * SR), 0)[:, ::-1]; return y[:N]
def bed_track(ff, out, tr):
    """chosen music bed: laid under the finished mix at its own level (the file is already at -32 LUFS), looped, last 1.5 s faded; the voice stays where it was"""
    import subprocess; a = sf.read(out)[0]; d = len(a) / 48000; m = np.frombuffer(subprocess.run([ff, '-v', 'error', '-stream_loop', '-1', '-i', tr, '-t', f'{d:.4f}', '-ar', '48000', '-ac', '2', '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout, '<f4').reshape(-1, 2); n = min(len(a), len(m)); k = int(1.5 * 48000); g = np.ones(n); g[-k:] = np.cos(np.linspace(0, np.pi / 2, k)); E_ = getattr(importlib.import_module(f'episodes.{EP}_story'), 'MUSENV', None); g = g * (np.interp(np.arange(n) / 48000, *zip(*E_)) if E_ else 1); x = a[:n] + m[:n] * g[:, None]; assert np.abs(x).max() < .99, 'przester'; sf.write(out, x, 48000, subtype='PCM_16')
def mix_v2(ff, out, vo, ST):
    """from ep04 on: effects (already in out), Chek 12-14 dB under the voice, dipping 7 dB more under speech (150 ms in, 400 ms out), whole film at ST.LUFS, true peak <= -1 dBTP"""
    import subprocess, re; rd = lambda *q: np.frombuffer(subprocess.run([ff, '-v', 'error', *q, '-ar', '48000', '-ac', '2', '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout, '<f4').reshape(-1, 2).astype(float)
    def lufs(x): sf.write(out + '.m.wav', x, SR, subtype='FLOAT'); r = subprocess.run([ff, '-i', out + '.m.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; os.remove(out + '.m.wav'); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    fx = sf.read(out)[0]; n = len(fx); m = rd('-stream_loop', '-1', '-i', f'{H}/{ST.TRACK}', '-t', f'{n / SR + .1:.3f}')[:n]; g = np.interp(np.arange(n) / SR, *zip(*ST.MUSENV)) if getattr(ST, 'MUSENV', None) else np.ones(n); k = int(1.2 * SR); g[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)); on = (np.abs(vo) > .012).astype(float)[:n]; on = cv(on, 4800) > .02; d = np.zeros(n // 480 + 2); q = 0.
    for i in range(len(d)): q += (float(on[min(n - 1, i * 480)]) - q) * (1 - math.exp(-.01 / (.150 / 2.3 if on[min(n - 1, i * 480)] else .400 / 2.3))); d[i] = q
    duck = 10 ** (-7 * np.interp(np.arange(n) / 480, np.arange(len(d)), d) / 20); voice = np.abs(vo).max() > .2; V = vo[:n, None] * np.ones(2); m = m * (10 ** ((-23 - lufs(m)[0]) / 20))
    if voice: V = V * 10 ** ((-16 - lufs(V)[0]) / 20); sp = on; r_ = lambda x: 20 * np.log10(np.sqrt((x[sp] ** 2).mean())); m = m * 10 ** ((r_(V) - ST.VOICE_OVER - r_(m * (g * duck)[:, None])) / 20); print('glos nad muzyka: %.1f dB' % (r_(V) - r_(m * (g * duck)[:, None])))
    else: V = V * 0; m = m * 2
    x = V + m * (g * duck)[:, None] + fx * (.55 if voice else .9); want = ST.LUFS
    for _ in range(4): x = x * 10 ** ((want - lufs(x)[0]) / 20); pk = np.abs(resample_poly(x, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1)[:n]; lim = np.minimum(1, .84 / np.maximum(pk, 1e-6)); from scipy.ndimage import minimum_filter1d as mf; x = x * cv(mf(lim, 481), 241)[:n, None]
    sf.write(out, x.clip(-.89, .89), SR, subtype='PCM_24'); print('calosc: %.1f LUFS, true peak %.1f dBTP' % lufs(x.clip(-.89, .89)))
def main():
    os.makedirs(f'{H}/audio', exist_ok=True)
    global BPM; ST = importlib.import_module(f'episodes.{EP}_story'); BPM = getattr(ST, 'BPM', 124); CALM = getattr(ST, 'CALM', False); by = {c['id']: c for c in C}; W = lambda s, k: (lambda c: c['a'] + k if isinstance(k, float) else c['words'][k][1] if isinstance(k, int) and not isinstance(k, bool) and k < len(c['words']) and s == '26' else c['a'] + k if isinstance(k, int) else next(x[1] for x in c['words'] if x[0] == k))(by[s])
    NV = bool(os.environ.get('BEZ_LEKTORA')); vo = np.zeros(N)
    for c in [] if NV else [c for c in json.load(open(f'{H}/episodes/{EP}_voice.json')) if c['id'] not in ('WF', 'PT')]: a, r = sf.read(f"{H}/voice/{EP}_{c['id']}.wav"); a = resample_poly(a, SR, r); i = int(c['v'] * SR); m = min(len(a), N - i); vo[i:i + m] += a[:m]
    if NV: vo = np.zeros(N); vo[:2] = .125
    vo = vo if NV else flt(vo, 75, None); e = np.sqrt(flt(vo ** 2, None, 12, 1).clip(0)); vo = vo * np.minimum(1, (.10 / np.maximum(e, 1e-4)) ** .35); vo /= np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()) / .125
    duck = 1 - .72 * np.clip(cv(np.abs(vo) > .012, 9600) * 3, 0, 1); fx = np.zeros((N, 2)); cache = {}
    for s, k, n, g in [q if len(q) == 4 else (None, *q) for q in json.load(open(os.environ.get('SFX_FILE') or f'{H}/episodes/{EP}_sfx.json'))] + [[c['id'], 0, 'whoosh', .30] for c in (C[1:] if not CALM else []) if c['id'] != '26' and c['id'] != '23']:
        x = SF[n](); x = x / max(1e-6, np.abs(x).max()) * .34 * g; i = int((k if s is None else W(s, k)) * SR); m = min(len(x), N - i)
        if m > 0: p = .25 * math.sin(i); fx[i:i + m] += np.c_[x[:m] * (1 - max(0, p)), x[:m] * (1 + min(0, p))]
    TR = getattr(ST, 'TRACK', None); M = np.zeros((N, 2)) if TR else (calm if CALM else music)(*ST.MUSIC(by)); M = M / max(1e-9, np.sqrt((M ** 2).mean())) * (.030 if CALM else .050); R = np.zeros(N)
    for a, b, g in ST.RAIN(by): i, j = int(a * SR), int(min(DUR, b) * SR); R[i:j] = g
    f = int(.25 * SR); R = cv(R, f)[:N]; n2 = np.c_[flt(nz(DUR + .1)[:N], 900, 7500, 1), flt(nz(DUR + .1)[:N], 900, 7500, 1)]; n2 = n2 / n2.std() * .016; dr = np.zeros((N, 2))
    for _ in range(int(DUR * 16)): i = int(G.random() * (N - 4000)); x = np.sin(pi2 * (1200 + 2600 * G.random()) * ax(.02)) * np.hanning(int(.02 * SR)) * .03 * G.random(); dr[i:i + len(x), int(G.random() * 2)] += x
    town = np.zeros(N)   # quiet town: soft murmur + birds when it is dry
    mur = flt(nz(DUR + .1)[:N], 250, 900); mur *= .0035 / mur.std(); town += mur * (1 + .5 * np.sin(pi2 * .31 * np.arange(N) / SR))
    for q in np.arange(.5, DUR - 2, 3.1): i = int(q * SR); x = SF['birds']() * .035 * (R[i] < .3); town[i:i + len(x)] += x[:max(0, N - i)]
    GM, GF, GA = (float(x) for x in os.environ.get('MIX', '.86,.72,.95').split(',')); sm = cv(np.abs(vo) > .012, 24000).clip(0, .5) * 2; dm = 1 - .36 * sm; M = M if CALM else M - .55 * np.c_[flt(M[:, 0], 1300, 3800, 1), flt(M[:, 1], 1300, 3800, 1)]      # gentle dip, and room for speech in the music
    ST_ = dict(music=M * dm[:, None] * GM * 1.28, effects=fx * (.48 + .52 * duck[:, None]) * GF * (1.08 if not CALM else .62), ambience=((n2 + dr) * R[:, None] * (.72 + .28 * duck[:, None]) * 1.5 + town[:, None] * (2.6 if not CALM else 1.3)) * GA); sp_ = np.abs(vo) > .02; qi = cv(sp_, 9600) * 9600 < .5; vr = np.sqrt((vo[np.abs(vo) > .01] ** 2).mean())
    for k, x in ST_.items(): print(f'{k:9s} vs voice: while speaking {20 * np.log10(np.sqrt((x[sp_] ** 2).mean()) / vr):.1f} dB, in pauses {20 * np.log10(np.sqrt((x[qi] ** 2).mean()) / vr):.1f} dB')
    V2 = hasattr(ST, 'VOICE_OVER'); mix = (0 if NV or V2 else vo[:, None]) + sum(ST_.values()); mix = np.tanh(mix * 1.25) / 1.25; mix[-int(.03 * SR):] *= np.linspace(1, 0, int(.03 * SR))[:, None]; out = f'{H}/audio/{EP}.wav'; sf.write(out, mix * .0 + mix, SR, subtype='PCM_16')
    import imageio_ffmpeg, subprocess; ff = imageio_ffmpeg.get_ffmpeg_exe(); subprocess.check_call([ff, '-y', '-v', 'error', '-i', out, '-af', 'loudnorm=I=-19:TP=-1.2:LRA=9' if not V2 else 'volume=1', '-ar', '48000', out + '.t.wav']); os.replace(out + '.t.wav', out); mix_v2(ff, out, vo, ST) if hasattr(ST, 'VOICE_OVER') else TR and bed_track(ff, out, f'{H}/{TR}'); json.dump(dict(lektor=not NV), open(f'{H}/audio/{EP}.json', 'w')); r = subprocess.run([ff, '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; print([l.strip() for l in r.splitlines()[-14:] if 'I:' in l or 'Peak:' in l], 'len', sf.info(out).duration)
    rv = np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()); bed = mix - vo[:, None]; sp = np.abs(vo) > .02; print('voice above bed: %.1f dB' % (20 * np.log10(rv / np.sqrt((bed[sp] ** 2).mean()))))
if __name__ == '__main__': sys.path.insert(0, H); main()
