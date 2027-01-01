"""Real narrator leads: shot times follow the recording.  voice_lead.py ep03 liam [pitch] [tempo] [longest pause]"""
import os, sys, json, subprocess, importlib; EP, V = sys.argv[1], sys.argv[2]; P, F, G = (float(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((3, 1.), (4, 1.15), (5, .22))); os.environ['EP'] = EP; os.environ.setdefault('ELEVENLABS_API_KEY', 'proxy-injected')
import voice_pc as v, numpy as np, soundfile as sf
S = importlib.import_module(f'episodes.{EP}_story'); H, SR = v.H, v.SR; os.makedirs(v.VD, exist_ok=True); T = 0.; C = []; v.credits(sum(map(len, S.EXPR.values())))
def squeeze(x, W):
    """long pauses -> G seconds; word times move along"""
    n = SR // 100; e = np.sqrt(np.convolve(x ** 2, np.ones(n * 2) / n / 2, 'same')); q = e < max(.005, e.max() * .035); k = np.ones(len(x), bool); i = 0
    while i < len(x):
        if q[i]:
            j = i
            while j < len(x) and q[j]: j += 1
            g = int(G * SR); m = j - i
            if m > g: k[i + g // 2: j - g // 2] = False
            i = j
        else: i += 1
    c = np.cumsum(k) / SR; return x[k], [[w, float(c[min(len(c) - 1, int(s * SR))])] for w, s in W]
# one take for the whole story = one even tone; then it is cut at the words
ALL, AW = v.speak(V, '\n'.join(S.EXPR[l[0]] for l in S.LINES)); assert len(AW) == sum(len(l[1].split()) for l in S.LINES), len(AW); K = 0; EN = np.sqrt(np.convolve(ALL ** 2, np.ones(SR // 12) / (SR // 12), 'same'))
def gap(k):
    """quietest spot just before word k"""
    if k <= 0: return 0
    if k >= len(AW): return len(ALL)
    b = int((AW[k][1] + .02) * SR); a = max(int((AW[k - 1][1] + .15) * SR), b - int(.9 * SR)); return a + int(EN[a:b].argmin()) if b > a else b
for i, text, pre, post in S.LINES:
    tk = text.split(); W = AW[K:K + len(tk)]; K += len(tk); i0, i1 = gap(K - len(tk)), gap(K); x = ALL[i0:i1].copy(); W = [[w, s - i0 / SR] for w, s in W]
    x, off = v.trim(x); W = [[w, max(0., s - off)] for w, s in W]; x, W = squeeze(x, W)
    y = np.frombuffer(subprocess.run([v.FF, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'asetrate={int(SR * P)},aresample={SR},atempo={F}', '-f', 'f32le', '-'], input=x.astype('<f4').tobytes(), stdout=subprocess.PIPE, check=True).stdout, '<f4'); y = v.loud(y); d = len(y) / SR; sf.write(f'{H}/voice/{EP}_{i}.wav', y, SR)
    a = round(T, 3); s0 = a + pre; b = round(s0 + d + post, 3); C.append(dict(id=i, text=text, a=a, v=round(s0, 3), d=round(d, 3), b=b, words=[[w, round(s0 + s / P / F, 3)] for w, (_, s) in zip(tk, W)])); T = b; print(f'{i} {b - a:.2f} s  {len(tk) / d * 60:.0f} wpm')
for n in ('cues', 'voice'): json.dump(C, open(f'{H}/episodes/{EP}_{n}.json', 'w'), indent=0)
print(f'TOTAL {T:.2f} s')
