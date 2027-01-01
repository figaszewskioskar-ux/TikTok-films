"""Automatic check + contact sheet from sketches (no rendering).  check.py ep01 out.png [per-shot frames] [ids]"""
import sys, os; os.environ['EP'] = sys.argv[1]
from lib.stage import *; import film; from sketch import sketch; from captions import Captions; from PIL import Image, ImageDraw
K = int(sys.argv[3]) if len(sys.argv) > 3 else 2; ids = sys.argv[4].split(',') if len(sys.argv) > 4 else None; import importlib; M = importlib.import_module('episodes.' + sys.argv[1]); st = Stage(who=getattr(M, 'WHO', None)); hasattr(M, 'extra') and M.extra(st); D = film.Director(st); S = []; cap = Captions(film.CUES, 'lib/fonts/Baloo2.ttf'); bad = []
for c in film.CUES:
    if ids and c['id'] not in ids: continue
    for k in range(K):
        g = lerp(c['a'], c['b'], (k + .5) / K); D.at(g); H = [(n, st.c[n]) for n in st.on if n != 'biscotti']
        for i, (n, h) in enumerate(H):
            if h.p['pos'][2] < -.01 - (h.leg - .05): bad.append((c['id'], n, 'under ground'))
            for m, q in H[i + 1:]:
                d = math.dist(h.p['pos'][:2], q.p['pos'][:2])
                if d < (h.tw + q.tw) * .46: bad.append((c['id'], n, m, f'too close {d:.2f}'))
        im = sketch(270, 480); big = np.zeros((1920, 1080, 3), 'u1'); S.append((c['id'], im, g))
W = 10; R = -(-len(S) // W); A = Image.new('RGB', (W * 274, R * 484)); d = ImageDraw.Draw(A)
for i, (n, im, g) in enumerate(S):
    a = np.asarray(im.resize((1080, 1920))).copy(); im = Image.fromarray(cap.draw(a, g)).resize((270, 480)); A.paste(im, (i % W * 274, i // W * 484)); d.text((i % W * 274 + 4, i // W * 484 + 2), f'{n} {g:.1f}', fill='red')
A.save(sys.argv[2]); print('length', film.DUR, 'frames', film.NF, 'problems:', bad or 'none')
