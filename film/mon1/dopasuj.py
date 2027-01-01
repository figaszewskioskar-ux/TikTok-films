"""nowe nagrania (glos3) → glosy/<dokąd>/ID.wav dopasowane frazami do osi czasu z kwestie.json (usta i napisy zostają zgrane).
python3 dopasuj.py katalog ID=nagranie …"""
import sys, json, os, re, subprocess, numpy as np, soundfile as sf
SR = 44100; KW = json.load(open('kwestie.json'))
def ff(a, kod=None, wej=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', *a, '-f', 'f32le', '-'], input=wej, capture_output=True).stdout, 'f4').copy()
def wcz(f): return ff(['-i', f, '-ac', '1', '-af', 'adeclick=t=3,deesser=i=.25', '-ar', str(SR)])
def tempo(y, k): return y if abs(k - 1) < .012 else ff(['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={k}:transients=mixed:formant=preserved'], wej=y.astype('f4').tobytes())
def slowa(f, k):
    d = json.load(open(f'glos3/{f}.json')); q = [v for v in d['voice_segments'] if d['nr'][v['dialogue_input_index']] == k]; a, b = q[0]['start_time_seconds'], q[-1]['end_time_seconds']
    return [(w['start'], w['end'], w['text']) for w in json.load(open(f'glos3/{f}.stt.json'))['words'] if w['type'] == 'word' and a - .1 <= (w['start'] + w['end']) / 2 <= b + .1], a, b
def zrob(i, f, kat):
    Y = wcz(f'glos3/{f}.mp3'); W, p, q = slowa(f, i); T = [list(s) for s in KW[i]['sl']]; n = len(W)
    if len(T) != n:   # np. „'98” zamiast dwóch słów
        x = len(T) - n; j = next((j for j, w in enumerate(W) if re.search(r'\d', w[2])), n - 1); T = T[:j] + [[T[j][0], T[j + x][1], 'x']] + T[j + x + 1:]
    assert len(T) == n, (i, len(T), [w[2] for w in W])
    gr = [[0]]
    for j in range(1, n): (gr.append([j]) if T[j][0] - T[j - 1][1] > .10 or W[j][0] - W[j - 1][1] > .22 else gr[-1].append(j))
    o = np.zeros(int(KW[i]['dl'] * SR) + int(.35 * SR), 'f4'); D = []; R = []; pik = []; kon = 0
    for g_, g in enumerate(gr):
        a, b = W[g[0]][0], W[g[-1]][1]; c, d = T[g[0]][0], T[g[-1]][1]; nast = T[gr[g_ + 1][0]][0] if g_ + 1 < len(gr) else KW[i]['dl'] + .25
        k = (b - a) / (d - c); k = min(1.30, max(.84, k)); d = min(c + (b - a) / k, nast + .02); k = (b - a) / (d - c)   # wolniej niż w oryginale tylko do następnej frazy
        pa = min(.06, a - (W[g[0] - 1][1] if g[0] else p)) if g[0] else .10; pa = max(.015, pa); ob = (W[g[-1] + 1][0] - b) if g[-1] + 1 < n else q - b; pb = max(.02, min(.24, ob - .01, (nast - d) * k))
        s = tempo(Y[int(max(0, a - pa) * SR):int((b + pb) * SR)], k); m = min(int(.012 * SR), len(s) // 3); s[:m] *= np.linspace(0, 1, m); m = min(int(.05 * SR), len(s) // 3); s[-m:] *= np.linspace(1, 0, m); x = int((c - pa / k) * SR); s = s[max(0, -x):]; x = max(0, x); s = s[:len(o) - x]; o[x:x + len(s)] += s
        for j in g:
            z0, z1 = c + (W[j][0] - a) / k, c + (W[j][1] - a) / k; D += [z0 - T[j][0], z1 - T[j][1]]; W[j] = (*W[j], z0, z1)
        R.append(round(k, 2))
    for w in W:
        if re.match(r'kurw|pierdol', w[2].lower()): pik.append([w[3] - .05, w[4] + .05])
    # śmiech przed słowami (27): zachowany w całości, jeśli jest na niego miejsce
    if T[0][0] > .5: L = T[0][0] - .06; s = Y[int(max(p, W[0][0] - .06 - L) * SR):int((W[0][0] - .06) * SR)]; x = int(L * SR) - len(s); m = int(.03 * SR); s = s.copy(); s[:m] *= np.linspace(0, 1, m); o[x:x + len(s)] += s
    PK = KW[i]['pik']; os.makedirs(kat, exist_ok=True); sf.write(f'{kat}/{i}.wav', o, SR); return dict(i=i, tempo=R, dryf=(round(min(D), 2), round(max(D), 2)), pik=[[round(v, 2) for v in z] for z in pik], stare=PK)
if __name__ == '__main__':
    for a in sys.argv[2:]: i, f = a.split('='); print(zrob(i, f, sys.argv[1]))
