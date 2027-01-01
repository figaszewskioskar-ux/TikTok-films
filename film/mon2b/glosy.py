"""nagrania scen → kwestie ze ściągniętymi ciszami (bez zmiany tempa i wysokości) + słowa, głoski i miejsca pipnięć"""
import json, numpy as np, re; from scenariusz import *; from akustyka import *
NAP = {k[0]: k for k in K}; CIS = dict(H=.16, Z=.24, M=.16)
def scena(s, w, tempo=None):
    f = f'glos/{s}{w}'; X = wcz(f + '.mp3'); d = json.load(open(f + '.json')); W = [z for z in json.load(open(f + '.stt.json'))['words'] if z['type'] == 'word']; al = d['alignment']; Q = {}; O = {}
    for v in d['voice_segments']: Q.setdefault(d['nr'][v['dialogue_input_index']], []).append(v)
    # granice kwestii: liczba słów z napisów, a cięcie w najcichszym miejscu między słowami
    nr = d['nr']; ob = lambda t: np.sqrt((X[int(t * SR):int((t + .02) * SR)] ** 2).mean()); LN = [len(NAP[i][2].split(' ')) for i in nr]; G = [0.]
    if sum(LN) != len(W): print('UWAGA', s, sum(LN), len(W))
    for i, j, c in zip(nr, nr[1:], np.cumsum(LN)):
        if sum(LN) == len(W): u, v = W[c - 1]['end'] - .02, W[c]['start'] + .02
        else: u = Q[j][0]['start_time_seconds'] - .25; v = u + .5
        T = np.arange(u, max(v, u + .03), .01); G.append(float(min(T, key=ob)))
    G.append(len(X) / SR)
    for i, p, q in zip(nr, G, G[1:]):
        kto = NAP[i][1]; y = X[int(p * SR):int(q * SR)].copy(); ws = [(z['start'] - p, z['end'] - p, z['text']) for z in W if p <= (z['start'] + z['end']) / 2 < q]; pik = [[a - .05, b + .06] for a, b, t in ws if re.match('kurw|pierdo', t.lower())]
        for a, b in pik: y[int(max(0, a) * SR):int(b * SR)] = 0
        h = int(.01 * SR); e = np.array([np.sqrt((y[k:k + h] ** 2).mean()) for k in range(0, len(y) - h, h)]); mx = np.percentile(e, 96); ci = e < mx * (.16 if i == 'N1' else .045); zo = np.ones(len(e), bool); k = 0
        for a, b in pik: ci[int(max(0, a) * 100):int(b * 100)] = False
        while k < len(e):
            if ci[k]:
                n = k
                while n < len(e) and ci[n]: n += 1
                if k == 0: zo[:max(0, n - 4)] = False
                elif n == len(e): zo[k + 8:] = False
                elif n - k > (cs := .07 if i in ('N2', 'N3') else CIS[kto]) * 100: m = int(cs * 50); zo[k + m:n - m] = False
                k = n
            else: k += 1
        cum = np.r_[0, np.cumsum(zo)] * .01; g = lambda t: float(np.interp(t, np.arange(len(cum)) * .01, cum)); B = np.nonzero(np.diff(np.r_[0, zo.astype(int), 0]))[0].reshape(-1, 2); L = []
        for u, v in B: z = y[u * h:v * h].copy(); n = min(260, len(z) // 2); z[:n] *= np.linspace(0, 1, n); z[-n:] *= np.linspace(1, 0, n); L.append(z)
        y = np.concatenate(L); v0, v1 = Q[i][0], Q[i][-1]; glo = []; naw = 0
        for c, a, b in list(zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']))[v0['character_start_index']:v1['character_end_index']]:
            naw += c == '['
            if not naw and g(b - p) > g(a - p) + .003: m = min(len(e) - 1, max(0, int(((a + b) / 2 - p) * 100))); glo.append([round(g(a - p), 3), round(g(b - p), 3), c.lower(), round(float(min(1.15, e[max(0, m - 2):m + 3].mean() / mx)), 2)])
            naw -= c == ']'
        N = NAP[i][2].split(' '); ok = len(N) == len(ws); sl = [[round(g(a), 3), round(g(b), 3), t] for (a, b, _), t in zip(ws, N)] if ok else []
        O[i] = dict(kto=kto, y=y, dl=len(y) / SR, sl=sl, glo=glo, pik=[[g(a), g(b)] for a, b in pik]); 
        if not ok: print('UWAGA słowa', i, len(ws), len(N), [z[2] for z in ws])
    return O
