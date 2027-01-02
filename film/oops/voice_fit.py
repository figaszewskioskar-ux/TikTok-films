"""One take of the whole story, cut at the words and laid on the planned times (S.PLAN), so the picture keeps its cuts.   voice_fit.py ep04"""
import os, sys, json, importlib; EP = sys.argv[1]; os.environ['EP'] = EP; os.environ.setdefault('ELEVENLABS_API_KEY', 'proxy-injected')
import voice_pc as v, numpy as np, soundfile as sf
S = importlib.import_module(f'episodes.{EP}_story'); H, SR = v.H, v.SR; os.makedirs(v.VD, exist_ok=True); os.makedirs(H + '/voice', exist_ok=True); P = [p for p in S.PLAN if p[0] in S.EXPR]; v.credits(sum(map(len, S.EXPR.values()))); G = S.PAUSE
def squeeze(x, W):
    n = SR // 100; e = np.sqrt(np.convolve(x ** 2, np.ones(n * 2) / n / 2, 'same')); q = e < max(.005, e.max() * .035); k = np.ones(len(x), bool); i = 0
    while i < len(x):
        j = i
        while j < len(x) and q[j]: j += 1
        g = int(G * SR)
        if j - i > g: k[i + g // 2: j - g // 2] = False
        i = max(j, i + 1)
    c = np.cumsum(k) / SR; return x[k], [[w, float(c[min(len(c) - 1, int(s * SR))])] for w, s in W]
ALL, AW = v.speak('oops', '\n'.join(S.EXPR[p[0]] for p in P)); assert len(AW) == sum(len(p[4].split()) for p in P), len(AW); ALL = v.finish(ALL); AW = [[w, s / v.RE['tempo']] for w, s in AW]; EN = np.sqrt(np.convolve(ALL ** 2, np.ones(SR // 12) / (SR // 12), 'same')); K = 0; C = {c['id']: c for c in json.load(open(f'{H}/episodes/{EP}_cues.json'))}
def gap(k):
    if k <= 0: return 0
    if k >= len(AW): return len(ALL)
    b = int((AW[k][1] + .02) * SR); a = max(int((AW[k - 1][1] + .15) * SR), b - int(.9 * SR)); return a + int(EN[a:b].argmin()) if b > a else b
nx = {p[0]: S.PLAN[i + 1][1] if i + 1 < len(S.PLAN) else S.END for i, p in enumerate(S.PLAN)}
for i, a, b, e, text, k in P:
    tk = text.split(); W = AW[K:K + len(tk)]; K += len(tk); i0, i1 = gap(K - len(tk)), gap(K); x = ALL[i0:i1].copy(); x, off = v.trim(x); W = [[w, max(0., s - i0 / SR - off)] for w, s in W]; x, W = squeeze(x, W); room = nx[i] - a - .22; f = max(1., len(x) / SR / room); y = v.loud(v.tempo(x, f)); d = len(y) / SR; sf.write(f'{H}/voice/{EP}_{i}.wav', y, SR)
    C[i].update(v=a, d=round(d, 3), words=[[w, round(a + s / f, 3)] for w, (_, s) in zip(tk, W)]); print(f'{i} plan {b - a:.2f}  glos {len(x) / SR:.2f}  x{f:.2f}', '<-- szybko' if f > 1.12 else '', flush=True)
for n in ('cues', 'voice'): json.dump(list(C.values()), open(f'{H}/episodes/{EP}_{n}.json', 'w'), indent=0)
