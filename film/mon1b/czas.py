"""Oś czasu: kwestie jedna po drugiej w tempie kłótni → glosy/ID.wav (suche), os.json (napisy, pipnięcia), mowa.json (głoski dla ust)."""
import json, os, sys, soundfile as sf; from glosy import *
WER = dict(A='A1', B='B1', C='C1', D='D1')
TEMPO = {'03': 1.22, '27': 1.2, '19': 1.08, '24': 1.1, '18': 1., '15': 1., '11': 1.18, '12': 1.18}; T0 = 1.20
# przerwa po kwestii (s); ujemna = wejście w słowo
PRZ = {'01': .02, '02': .05, '03': .10, '04': -.06, '05': -.04, '06': -.05, '07': .08, '08': .22, '09': -.05, '10': .05, '11': .12, '12': .20, '13': -.08, '14': .10, '15': -.02, '16': .22, '17': .45, '18': .50, '19': .30, '20': -.08, '21': .05, '22': .22, '23': .10, '24': .30, '25': 1.45, '27': .45, '28': .1}; START = .12
def tempo(y, k): return y if abs(k - 1) < .012 else ff(['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={k}:transients=mixed:formant=preserved:pitchq=quality'], wej=y.astype('f4').tobytes())
def licz():
    O = {}; [O.update(scena(s, WER[s][1:])) for s in 'ABCD']; os.makedirs('glosy', exist_ok=True); t = START; MO = dict(H=[], Z=[], M=[]); NA = []; PI = []; KW = {}
    for k in K:
        i = k[0]; o = O[i]; q = TEMPO.get(i, T0); y = tempo(o['y'], q); sf.write(f'glosy/{i}.wav', y, SR); f = lambda x: round(t + x / q, 3); w = k[1]
        if i != '18': MO[w] += [[f(a), f(b), c, g] for a, b, c, g in o['glo']]
        NA += [[f(a), f(b), z, i, w] for a, b, z in o['sl']]; PI += [[f(a), f(b), i] for a, b in o['pik']]; KW[i] = [round(t, 3), round(t + len(y) / SR, 3), w]; t += len(y) / SR + PRZ[i]
    json.dump(MO, open('mowa.json', 'w')); json.dump(dict(kwestie=KW, napisy=NA, pik=PI, koniec=t), open('os.json', 'w'), ensure_ascii=False, indent=0); return KW, t
if __name__ == '__main__': KW, t = licz(); [print(i, v) for i, v in KW.items()]; print('koniec %.2f' % t)
