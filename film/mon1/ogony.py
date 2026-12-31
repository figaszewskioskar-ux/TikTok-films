"""po przygotuj.py: dokłada ucięte końcówki słów i czyści resztki poprzedniej kwestii na początku (czasy w kwestie.json bez zmian)"""
import json, numpy as np, soundfile as sf; from przygotuj import *
def zrob():
    KW = json.load(open('kwestie.json'))
    for a in SC:
        d = json.load(open(f'glos2/{WERS[a]}.json')); Q = {}
        for v in d['voice_segments']: Q.setdefault(v['dialogue_input_index'], []).append(v)
        for k, (i, w, _) in enumerate(SC[a]):
            r = WYS[w]; q = GRAN.get(i, (0, Q[k][-1]['end_time_seconds']))[1]; X = wcz(f'glos2/{WERS[a]}.mp3', r); y, _s = sf.read(f'glosy/{i}.wav'); y = y.astype('f4')
            if len(y) > KW[i]['dl'] * SR + 50: print(i, 'już zrobione'); continue
            h = int(.01 * SR); s0 = int(q / r * SR); T = X[s0 - 5 * h:s0 + 17 * h]; e = np.array([np.sqrt((T[j:j + h] ** 2).mean()) for j in range(0, len(T) - h, h)]); mx = np.sqrt((y ** 2).mean()); m = 5
            while m < len(e) and e[m] > mx * .16 and not (m > 8 and e[m] > 1.5 * e[max(5, m - 4):m].min()): m += 1
            og = m - 5; te = T_.get(i, TEMPO[w])
            if og >= 2 and np.sqrt((y[-3 * h:] ** 2).mean()) > mx * .16: t = tempo(T[5 * h:m * h + h].copy(), te); n = min(len(t), 3 * h); t[-n:] *= np.linspace(1, 0, n); y = np.concatenate([y, t])
            else: og = 0
            p = int(max(0, KW[i]['sl'][0][0] - .07) * SR); b = 0
            if i not in ('03', '27') and p > 4 * h and np.sqrt((y[:2 * h] ** 2).mean()) > mx * .16:
                E = np.array([np.sqrt((y[j:j + h] ** 2).mean()) for j in range(0, min(p, 18 * h), h)]); c = int(E.argmin()) * h; y[:c] = 0; n = min(h, len(y) - c); y[c:c + n] *= np.linspace(0, 1, n); b = c / SR
            sf.write(f'glosy/{i}.wav', y, SR); print(i, w, 'ogon', og * 10, 'ms', 'początek −%.2f' % b if b else '')
if __name__ == '__main__': zrob()
