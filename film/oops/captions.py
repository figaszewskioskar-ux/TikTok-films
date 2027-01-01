"""Big word-by-word captions inside the safe zone."""
import numpy as np; from PIL import Image, ImageDraw, ImageFont
Y = 1335; SIZE = 96; MAXW = 860; MAXN = 4; HI = '#ffd93b'; EDGE = 13
class Captions:
    def __init__(s, cues, font):
        s.f = ImageFont.truetype(font, SIZE); s.f.set_variation_by_axes([800]); s.c = {}; s.b = []
        for c in cues:
            g = []; L = []
            for w, t in c['words']:
                if g and (len(g) >= MAXN or s.f.getlength(' '.join([x[0] for x in g] + [w])) > MAXW * 1.5): L.append(g); g = []
                g.append((w, t))
                if w != 'Mr.' and (w.rstrip('"')[-1] in '.!?,' and len(g) > 1 or w.rstrip('"')[-1] in '.!?'): L.append(g); g = []
            if g: L.append(g)
            for i, g in enumerate(L): s.b.append((g[0][1] - .03, L[i + 1][0][1] - .03 if i + 1 < len(L) else min(c['b'], c['v'] + c['d'] + .30), g))
    def img(s, k, j):
        if (k, j) in s.c: return s.c[k, j]
        W = [x[0] for x in s.b[k][2]]; sp = s.f.getlength(' '); R = [[]]; x = 0; ln = lambda q: s.f.getlength(' '.join(q)); cut = min(range(1, len(W)), key=lambda c: max(ln(W[:c]), ln(W[c:]))) if len(W) > 1 and ln(W) > MAXW else -1
        for i, w in enumerate(W):
            l = s.f.getlength(w)
            if i == cut: R.append([]); x = 0
            R[-1].append((i, w, x + (sp if x else 0))); x = R[-1][-1][2] + l
        lh = 104; im = Image.new('RGBA', (1000, lh * len(R) + 50)); d = ImageDraw.Draw(im)
        for r, row in enumerate(R):
            o = (1000 - row[-1][2] - s.f.getlength(row[-1][1])) / 2
            for i, w, x in row: d.text((o + x, r * lh + 4), w, font=s.f, fill='#2a1b2c', stroke_width=EDGE, stroke_fill='#2a1b2c')
            for i, w, x in row: d.text((o + x, r * lh + 4), w, font=s.f, fill=HI if i == j else '#ffffff')
        a = np.asarray(im).astype('f'); s.c[k, j] = a; return a
    def draw(s, im, t):
        for k, (a, b, g) in enumerate(s.b):
            if a <= t < b:
                j = max(i for i, x in enumerate(g) if i == 0 or x[1] - .03 <= t); q = s.img(k, j); h, w = q.shape[:2]; x0 = (1080 - w) // 2; y0 = Y - h // 2; al = q[..., 3:] / 255; r = im[y0:y0 + h, x0:x0 + w]; im[y0:y0 + h, x0:x0 + w] = (r * (1 - al) + q[..., :3] * al).astype('u1'); break
        return im
