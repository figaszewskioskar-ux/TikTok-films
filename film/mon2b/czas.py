"""Oś czasu: mówi tylko Halina, linijka za linijką, przerwy tylko tam, gdzie obraz niesie gag → glosy/ID.wav, os.json, mowa.json"""
import json, os, soundfile as sf; from glosy import *
TEMPO = {'14': .88, '16': .90}; T0 = .91
PRZ = {'01': .05, '02': .22, '03': .25, '04': .20, '05': .22, '06': .95, '07': .90, '08': .22, '09': .75, '10': .25, '11': .25, '12': .28, '13': .55, '14': .28, '15': 1.6, '16': .25, '17': 1.3}   # dłuższe = gag z dźwiękiem (dzwonek, upadek, brzdęk garnka, echo)
WST = {'12': {3: .10}, '15': {3: .15}}
def tempo(y, k): return y if abs(k - 1) < .012 else ff(['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={k}:transients=mixed:formant=preserved:pitchq=quality'], wej=y.astype('f4').tobytes())
def licz():
    O = {}; [O.update(scena(s, '1')) for s in 'ABC']; os.makedirs('glosy', exist_ok=True); t = 0.; MO = dict(H=[], Z=[], M=[]); NA = []; PI = []; KW = {}
    for k in K:
        i, w = k[0], k[1]; o = O[i]; q = TEMPO.get(i, T0); ob = max(0, o['sl'][0][0] - .06); y = tempo(o['y'][int(ob * SR):], q); c = []; L = []; p = 0
        for n, d in sorted(WST.get(i, {}).items()):
            if d: x = (o['sl'][n][0] - ob) / q - .05; c.append((x, d)); m = int(x * SR); a = y[p:m].copy(); a[-200:] *= np.linspace(1, 0, 200); L += [a, np.zeros(int(d * SR))]; p = m
        L.append(y[p:]); y = np.concatenate(L); sf.write(f'glosy/{i}.wav', y, SR)
        f = lambda x: (lambda z: round(t + z + sum(d for u, d in c if z >= u - 1e-6), 3))(max(0, (x - ob) / q))
        MO[w] += [[f(a), f(b) if f(b) - f(a) < .6 else f(a) + .1, z, g] for a, b, z, g in o['glo']]; NA += [[f(a), f(b) if f(b) - f(a) < 1.2 else f(a) + .4, z, i, w] for a, b, z in o['sl']]; PI += [[f(a), f(b), i] for a, b in o['pik']]; KW[i] = [round(t, 3), round(t + len(y) / SR, 3), w]; t += len(y) / SR + PRZ[i]
    json.dump(MO, open('mowa.json', 'w')); json.dump(dict(kwestie=KW, napisy=NA, pik=PI, koniec=t), open('os.json', 'w'), ensure_ascii=False, indent=0); return KW, t
if __name__ == '__main__': KW, t = licz(); [print(i, v) for i, v in KW.items()]; print('koniec %.2f' % t)
