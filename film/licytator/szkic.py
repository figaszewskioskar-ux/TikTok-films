# oś czasu bez lektora (napisy z przybliżonym czasem): python3 licytator/szkic.py
import json, os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import config as C
tl = [{'name': n, 'oStart': a, 'oEnd': b, 'start': a, 'end': b, 'knots': [[0, 0], [round(b - a, 4)] * 2]} for n, a, b in C.SCENES]
def linia(s):
    K = s[2].split('|'); d = s[4]; n = sum(map(len, K)); P = s[5] if len(s) > 5 else [sum(map(len, K[:i])) / n * d for i in range(len(K))]; P = P + [d]
    return {'t': C.T(s[0], s[1]), 'dur': d, 'text': ' '.join(K), 'who': s[3], 'zd': [[round(P[i], 2), round(P[i + 1], 2), q] for i, q in enumerate(K)]}
L = [linia(s) for s in C.SEG]
open(os.path.join(D, 'timeline.js'), 'w').write('window.TIMELINE = ' + json.dumps(tl) + ';\nwindow.LINES = ' + json.dumps(L, ensure_ascii=False) + ';\n'); print(C.END, 's')
