"""Planned times -> cues, captions and lip movement, before any voice exists.   timeline.py ep04"""
import sys, json, os, importlib, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); EP = sys.argv[1]; S = importlib.import_module(f'episodes.{EP}_story'); C = []
for n, (i, a, b, e, t, k) in enumerate(S.PLAN):
    W = t.split(); w = [len(x.strip('.,!?')) ** .7 + .9 + (1.9 if x.endswith('...') else 1.1 if x[-1] in '.!?' else .5 if x[-1] == ',' else 0) * (j + 1 < len(W)) for j, x in enumerate(W)]; q = sum(w); T = [a + (b - a) * sum(w[:j]) / q for j in range(len(W))]; C.append(dict(id=i, text=t, a=round(a if n else 0., 3), v=a, d=round(b - a, 3), b=0., words=[[x, round(y, 3)] for x, y in zip(W, T)]))
for c, d in zip(C, C[1:] + [dict(a=S.END)]): c['b'] = d['a']
M = [0.] * (int(S.END * 60) + 60)
for c in C:
    if c['id'] in ('WF', 'PT'): continue
    for j, (w, t) in enumerate(c['words']):
        e = c['words'][j + 1][1] if j + 1 < len(c['words']) else c['v'] + c['d']; n = max(1, sum(x in 'aeiouy' for x in w.lower())); d = min(e - t, .17 * n + .10)
        for f in range(int(t * 60), int((t + d) * 60)): u = (f / 60 - t) / d; M[f] = round(100 * (.30 + .45 * abs(math.sin(math.pi * u * n))) * min(1, 6 * (1 - u), 8 * u + .2))
json.dump(C, open(f'{H}/episodes/{EP}_cues.json', 'w'), indent=0); json.dump(C, open(f'{H}/episodes/{EP}_voice.json', 'w'), indent=0); json.dump(M, open(f'{H}/episodes/{EP}_mouth.json', 'w')); print(len(C), 'kwestii,', len(S.CUTS), 'ujec, srednio', round(S.END / len(S.CUTS), 2), 's')
