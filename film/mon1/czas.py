"""Oś czasu z naturalnych nagrań (przygotuj.py): głoski dla ust, pipnięcia i napisy na starej osi scen."""
import json, subprocess, numpy as np; from kwestie import *; from przygotuj import wcz, tempo, SR; from pauzy import nowy, stary, KW, SL, wyciete
def licz(zapis=True):
    O = {}; MO = {k: [] for k in 'HZMAD'}; PI = []; NA = []; AU = {}
    for i in sorted((i for i in KW if i in SL and SL[i] < 150 and not wyciete(SL[i])), key=SL.get):
        q = KW[i]; w = q['kto']; n0 = nowy(SL[i]); f = lambda s: round(stary(n0 + s), 3); AU[i] = (SL[i], wcz(f'glosy/{i}.wav')); O[i] = [SL[i], f(q['dl']), w]
        MO[w] += [[f(a), f(b), c, g] for a, b, c, g in q['glo'] if f(b) > f(a)]; PI += [[f(a), f(b), i] for a, b in q['pik']]; NA += [[f(a), f(b), z, i, w] for a, b, z in q['sl']]
    if zapis: json.dump(MO, open('mowa.json', 'w'), ensure_ascii=False); json.dump(dict(kwestie=O, pik=PI, napisy=NA, koniec=max(v[1] for v in O.values())), open('os.json', 'w'), ensure_ascii=False, indent=0)
    return O, PI, NA, AU, 0
if __name__ == '__main__': O, PI, NA, AU, _ = licz(); print(O, PI)
