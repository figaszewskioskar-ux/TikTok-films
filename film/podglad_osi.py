"""Oś czasu do podglądu BEZ lektora: napisy z SEG w orientacyjnym tempie (ok. 15 znaków/s), scena po scenie w długości z SCN.
Użycie: python3 podglad_osi.py legN   (właściwą oś z nagraniami robi potem narr.py, po akceptacji obrazu)"""
import sys, os, re, json, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(H, sys.argv[1]); sp = importlib.util.spec_from_file_location('cfg', E + '/config.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
L = []
for i, s in enumerate(g.SEG):
    n = len(re.sub(r'\[[^\]]*\]', '', s[2]).strip()); d = max(1.0, n / 15 + .2); K = [b for a, b in [(q[1], q[1]) for q in g.SEG if q[0] == s[0] and q[1] > s[1]]]; e = dict((a, c - b) for a, b, c in g.SCENES)[s[0]]
    m = (min(K) if K else e) - s[1] - (.05 if K else .3)
    if d > m + .3: print('UWAGA za ciasno:', s[0], s[1], f'{d:.1f} > {m:.1f}')
    L.append({'t': round(g.ST[s[0]] + s[1], 3), 'dur': round(min(d, m), 3), 'text': s[2], 'who': s[3] if len(s) > 3 else 'lektor'})
L.sort(key=lambda x: x['t']); open(E + '/timeline.js', 'w').write('window.TIMELINE = null;\nwindow.LINES = ' + json.dumps(L, ensure_ascii=False) + ';\n'); print('czas', g.END)
