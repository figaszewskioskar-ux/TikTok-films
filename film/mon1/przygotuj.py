"""glos2/* → glosy/ID.wav (naturalne tempo, ściągnięte tylko długie cisze) + kwestie.json (głoski, słowa, pipnięcia)"""
import json, subprocess, numpy as np, re; from kwestie import *; from dialog import S as SC
SR = 44100
WERS = dict(A='A1', B='B1', C='C1', D='D1')
WYS = dict(H=.93, Z=.97, M=1., A=.93, D=1.); TEMPO = dict(H=1.21, Z=1.12, M=1.08, A=1.10, D=1.14); CISZA = dict(H=.13, Z=.20, M=.12, A=.12, D=.16); T_ = {'01': 1.27, '08': 1.27, '23': 1.20, '27': 1.25, '04': 1.24}
GRAN = {'23': (24.2, 32.06), '24': (32.06, 34.1)}
USUN = {'09': ('O', 'szóstej'), '23': ('Dwudziesta', 'pierwsza', 'dziewięć'), '08': ('No',), '36': ()}; BEZ = ('05', '11', '12', '13', '14', '32')   # słowa pominięte w montażu
NOWE = {'01': 'Zdzisiek! K***a, wstawaj! Ten z trójki stoi pod blokiem i drze mordę!', '02': 'Maaamo! Rzuć klucze!', '23': 'Osobnik uzbrojony w warzywo.', '03': 'Mm, co? Co się pali?!', '05': 'No to może zgubił.', '08': 'Ta z czerwonym czajnikiem! Wprowadziła się we wtorek, o szóstej czternaście.', '06': 'Zgubił to on włosy! Klucze mu zabrała ta nowa panna.', '07': 'Jaka panna?!', '14': 'Nie zepsuty. Zdzisiek w poniedziałek „naprawił”.', '18': 'Patrz, patrz! Szuka czegoś w reklamówce. Na pewno łom!', '20': 'Por?! Za moich czasów to porządny kawaler nosił kwiaty!', '26': 'Ała! Ożeż k***a!', '36': 'Kochanieńki, siadaj! Mam wszystko, jeszcze od kartek na cukier!'}
def wcz(f, r=1.): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-af', f'asetrate={int(SR * r)},aresample={SR}' if r != 1 else 'anull', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').copy()
def tempo(y, k): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={k}', '-f', 'f32le', '-'], input=y.astype('f4').tobytes(), capture_output=True).stdout, 'f4').copy()
def zrob():
    import soundfile as sf
    OUT = {}; NAP = {k[0]: k[3] for k in K}; NAP.update(NOWE)
    for a in SC:
        d = json.load(open(f'glos2/{WERS[a]}.json')); st = [w for w in json.load(open(f'glos2/{WERS[a]}.stt.json'))['words'] if w['type'] == 'word']; al = d['alignment']; Q = {}
        for v in d['voice_segments']: Q.setdefault(v['dialogue_input_index'], []).append(v)
        for k, (i, w, _) in enumerate(SC[a]):
            v0, v1 = Q[k][0], Q[k][-1]; r = WYS[w]; p, q = v0['start_time_seconds'], v1['end_time_seconds']; p, q = GRAN.get(i, (p, q)); X = wcz(f'glos2/{WERS[a]}.mp3', r); y = X[int(p / r * SR):int(q / r * SR)]; f = lambda t: (t - p) / r
            C = [(c, f(s), f(e)) for c, s, e in list(zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']))[v0['character_start_index']:v1['character_end_index']]]; W = [dict(t=z['text'], a=f(z['start']), b=f(z['end'])) for z in st if p <= (z['start'] + z['end']) / 2 <= q]
            h = int(.01 * SR); e = np.array([np.sqrt((y[j:j + h] ** 2).mean()) for j in range(0, len(y) - h, h)]); mx = np.percentile(e, 97); ci = e < mx * .055; zo = np.ones(len(e), bool); od = USUN.get(i, ())
            if od: zo[:int((W[len(od)]['a'] - .05) * 100)] = False
            j = 0; mc = CISZA[w]
            while j < len(e):
                if ci[j]:
                    n = j
                    while n < len(e) and ci[n]: n += 1
                    lim = 3 if (j == 0 or n == len(e)) else int(mc * 100)
                    if n - j > lim:
                        if j == 0: zo[:n - lim] = False
                        elif n == len(e): zo[j + lim + 4:] = False
                        else: zo[j + lim // 2:n - lim // 2] = False
                    j = n
                else: j += 1
            te = T_.get(i, TEMPO[w]); cum = np.r_[0, np.cumsum(zo)] * .01 / te; g = lambda t: float(np.interp(t, np.arange(len(cum)) * .01, cum)); pik = []
            for z in W:
                if z['t'].lower().strip('!?.,…')[-5:] == 'kurwa' or z['t'].lower().startswith('pierdol'):
                    x0, x1 = z['a'], z['b']
                    if z['t'].lower().startswith('ożeż'): x0 = x0 + (x1 - x0) * .45
                    # granice także z wyrównania liter
                    s = ''.join(c[0] for c in C).lower(); q0 = 'kurwa' if 'kurwa' in z['t'].lower() else 'pierdolony'; m_ = s.find(q0); x0, x1 = min(x0, C[m_][1]) if m_ >= 0 else x0, max(x1, C[m_ + len(q0) - 1][2]) if m_ >= 0 else x1; x0 -= .05; x1 += .05; y[int(max(0, x0) * SR):int(x1 * SR)] = 0; pik.append([g(x0), g(x1)])
            z_ = np.repeat(zo, h); y = y[:len(z_)]
            # sklejki bez trzasków
            B = np.nonzero(np.diff(np.r_[0, zo.astype(int), 0]))[0].reshape(-1, 2); L = []
            for u, v in B: s = y[u * h:v * h].copy(); n = min(180, len(s) // 2); s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n); L.append(s)
            y = tempo(np.concatenate(L), te); em = np.convolve(e, np.ones(5) / 5, 'same'); G = []; naw = 0
            for c, s, b in C:
                naw += c == '['
                if not naw and g(b) - g(s) > .003: G.append([round(g(s), 3), round(g(b), 3), c, round(float(np.clip(em[min(len(em) - 1, int((s + b) * 50))] / mx, 0, 1.15)), 2)])
                naw -= c == ']'
            W = W[len(od):]; N = NAP[i].split(' '); ok = len(W) == len(N); ws = [[round(g(W[j]['a']), 3), round(g(W[j]['b']), 3), N[j]] for j in range(len(N))] if ok else None
            if not ok:
                t0, t1 = g(W[0]['a']), g(W[-1]['b']); T = sum(len(x) + 1 for x in N); c = 0; ws = []
                for x in N: ws.append([round(t0 + (t1 - t0) * c / T, 3), round(t0 + (t1 - t0) * (c + len(x)) / T, 3), x]); c += len(x) + 1
            sf.write(f'glosy/{i}.wav', y, SR); OUT[i] = dict(kto=w, dl=round(len(y) / SR, 3), glo=G, sl=ws, pik=[[round(a_, 3), round(b_, 3)] for a_, b_ in pik]); print(i, w, 'z %.1f' % (q - p), '→ %.2f' % (len(y) / SR), 'słowa ok' if ok else f'słowa {len(W)}/{len(N)} ' + ' '.join(x['t'] for x in W), pik and 'PIP' or '')
    json.dump(OUT, open('kwestie.json', 'w'), ensure_ascii=False); print('razem', round(sum(v['dl'] for k, v in OUT.items() if k not in BEZ), 1))
if __name__ == '__main__': zrob()
