"""Moving sketch of an episode (no Blender rendering).  board.py ep02 frames k n fps outdir | board.py ep02 sheet out.png [ids]"""
import sys, os, json, importlib, math, bpy, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); EP = sys.argv[1]; C = json.load(open(f'{H}/episodes/{EP}_cues.json')); M = importlib.import_module('episodes.' + EP); from lib.stage import Stage; from lib import cast; from sketch2 import sketch
S = Stage(540, 960, who=M.WHO); M.extra(S); cur = [None]
def pose(g):
    c = next((x for x in C if g < x['b'] - 1e-6), C[-1]); w = lambda k: next(x[1] for x in c['words'] if x[0] == k) - c['a']
    if cur[0] != c['id']: S.reset(); S.fn = M.SHOTS[c['id']](S, c['b'] - c['a'], w); cur[0] = c['id']
    for n, h in S.c.items():
        if n in S.on: h.rest() if n == 'biscotti' else setattr(h, 'p', dict(cast.REST, f={}))
    S.p['notes'].show(False); t = g - c['a']; S.fn(t); S.finish(t); return c
def draw(g, w, h, ss): pose(g); return sketch(w, h, S.tgt, ss=ss, **{k: v for k, v in S.lk.items() if k != 'eev'})
if sys.argv[2] == 'frames':
    k, n, fps, out = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; N = int(C[-1]['b'] * fps); os.makedirs(out, exist_ok=True)
    only = [c for c in C if len(sys.argv) > 7 and c['id'] in sys.argv[7].split(',')]; F = [i for i in range(N) if not only or any(c['a'] <= i / fps < c['b'] for c in only)]
    for i in F[len(F) * k // n:len(F) * (k + 1) // n]: draw(i / fps, 540, 960, 2).save(f'{out}/{i:05d}.png')
else:
    from PIL import Image, ImageDraw; ids = sys.argv[4].split(',') if len(sys.argv) > 4 else [c['id'] for c in C]; I = []
    for c in C:
        if c['id'] in ids:
            for q in (.3, .62, .92): im = draw(c['a'] + (c['b'] - c['a']) * q, 216, 384, 2); ImageDraw.Draw(im).text((4, 2), c['id'], fill='red'); I.append(im)
    n = 9; Z = Image.new('RGB', (216 * n, 384 * math.ceil(len(I) / n))); [Z.paste(im, (i % n * 216, i // n * 384)) for i, im in enumerate(I)]; Z.save(sys.argv[3])
