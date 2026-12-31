"""Oś czasu: przycina kwestie, układa je po kolei, liczy głoski dla ust, miejsca piknięć i napisy."""
import json, subprocess, numpy as np, wave, re; from kwestie import *
SR = 44100; TE = {}
def wcz(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').copy()
TEMPO = dict(H=1.42, Z=1.20, M=1.18, A=1.18, D=1.24); CISZA = .09
ZOSTAW = {'17': .45, '34': .30, '23': .22, '36': .22}
def tempo(y, k):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={k}', '-f', 'f32le', '-'], input=y.astype('f4').tobytes(), capture_output=True).stdout, 'f4').copy()
SLOT = json.load(open('sloty.json')); KL_ = sorted((k for k in SLOT if k[0] != '_'), key=SLOT.get)
def licz(zapis=True):
    t = 0; O = {}; MO = {}; PI = []; NA = []; AU = {}; TE.clear()
    for i, w, tx, na, pr in K:
        x = wcz(f'glos/{i}.mp3'); d = json.load(open(f'glos/{i}.stt.json')); W = [q for q in d['words'] if q['type'] != 'spacing']; al = json.load(open(f'glos/{i}.json'))
        a, b = W[0]['start'], W[-1]['end']
        if i == '31': a, b = [q for q in W][0]['start'], [q for q in W][len(W) // 2 - 1]['end']
        h = int(.01 * SR); e = np.array([np.sqrt((x[k:k + h] ** 2).mean()) for k in range(0, len(x) - h, h)]); g = e > e.max() * .035; lo, hi = max(0, int(a * 100) - 12), min(len(e), int(b * 100) + 25)
        idx = np.nonzero(g[lo:hi])[0]; a, b = (lo + idx[0]) / 100 - .03, (lo + idx[-1]) / 100 + .08
        if i == '31': b = min(b, W[len(W) // 2 - 1]['end'] + .06)
        a = max(0, a); t = SLOT[i]; nast = KL_[KL_.index(i) + 1] if i != KL_[-1] else '_koniec'; miejsce = SLOT[nast] - t - .05 + (.35 if nast == '_koniec' else 0); y = x[int(a * SR):int(b * SR)]; y[:int(.01 * SR)] *= np.linspace(0, 1, int(.01 * SR)); n = int(.04 * SR); y[-n:] *= np.linspace(1, 0, n)
        # skracanie ciszy w środku kwestii + tempo; prz(x) = nowy czas dla starego
        ee = np.array([np.sqrt((y[k:k + h] ** 2).mean()) for k in range(0, len(y) - h, h)]); ci = ee < ee.max() * .03; zo = np.ones(len(ee), bool); k = 0; mc = ZOSTAW.get(i, CISZA) * TEMPO[w]
        while k < len(ci):
            if ci[k]:
                j = k
                while j < len(ci) and ci[j]: j += 1
                if (j - k) > mc * 100: q = int(mc * 50); zo[k + q:j - q] = False
                k = j
            else: k += 1
        cie = [k for k, z in enumerate(W) if re.sub(r'\W', '', z['text']) in WYTNIJ.get(i, ())]
        if cie: zo[int((W[cie[0]]['start'] - a - .04) * 100):int((W[cie[-1] + 1]['start'] - a - .04) * 100)] = False
        te = max(TEMPO[w], zo.sum() * .01 / miejsce); TE[i] = te; cum = np.concatenate([[0], np.cumsum(zo)]) * .01 / te; prz = lambda q: float(np.interp(q, np.arange(len(cum)) * .01, cum))
        cz = ''.join(al['characters']); S_, E_ = al['character_start_times_seconds'], al['character_end_times_seconds']; em = np.convolve(e, np.ones(5) / 5, 'same'); mx = np.percentile(em[g], 90); naw = 0; L = []
        for c, s, f in zip(cz, S_, E_):
            naw += c == '['
            if not naw and prz(f - a) - prz(s - a) > .003 and s >= a - .05 and f <= b + .1: gg = float(np.clip(em[min(len(em) - 1, int((s + f) * 50))] / mx, 0, 1.15)); L.append([round(t + prz(s - a), 3), round(t + prz(f - a), 3), c, round(gg, 2)])
            naw -= c == ']'
        for q in WUL:
            j = cz.lower().rfind(q) if q in tx.lower() else -1
            if j >= 0:
                s1 = [z for z in W if z['text'].lower()[:4] == q[:4]][0]; p, r = min(S_[j], s1['start']) - .07, max(E_[j + len(q) - 1], s1['end']) + .05
                if i == '01': p, r = s1['start'] - .10, s1['end'] + .08
                PI.append([round(t + prz(p - a), 3), round(t + prz(r - a), 3), i]); u, v = int((p - a) * SR), int((r - a) * SR); y[max(0, u):v] = 0
        y = np.concatenate([y[k * h:k * h + h] for k in range(len(ee)) if zo[k]]); y = tempo(y, te)
        MO.setdefault('M' if w == 'D' else w, []).extend([] if w == 'D' else L); MO.setdefault('D', []).extend(L if w == 'D' else []); AU[i] = (t, y); O[i] = [round(t, 3), round(t + len(y) / SR, 3), w]
        # napisy: słowa z czasami z rozpoznania (równy podział po znakach)
        ws = na.split(' '); dl = sum(len(z) + 1 for z in ws); c = 0; ST = [q for k, q in enumerate(W) if q['type'] == 'word' and k not in cie]; T0 = ST[0]['start'] - a; T1 = (ST[-1]['end'] if i != '31' else ST[len(ST) // 2 - 1]['end']) - a
        ok = len(ST) == len(ws)
        for k, z in enumerate(ws): NA.append([round(t + prz(ST[k]['start'] - a if ok else T0 + (T1 - T0) * c / dl), 3), round(t + prz(ST[k]['end'] - a if ok else T0 + (T1 - T0) * (c + len(z)) / dl), 3), z, i, w]); c += len(z) + 1
        t += len(y) / SR
    if zapis: json.dump(MO, open('mowa.json', 'w'), ensure_ascii=False); json.dump(dict(kwestie=O, pik=PI, napisy=NA, koniec=t), open('os.json', 'w'), ensure_ascii=False, indent=0)
    return O, PI, NA, AU, t
if __name__ == '__main__':
    O, PI, NA, AU, t = licz(); [print(i, *O[i], round(O[i][1] - O[i][0], 2), 'tempo', round(TE[i], 2)) for i in O]; print('koniec dialogu', round(t, 2)); print(PI)
