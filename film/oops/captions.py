"""Big word-by-word captions inside the safe zone."""
import os, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
Y = 1335; SIZE = 96; MAXW = 860; MAXN = 4; HI = '#ffd93b'; EDGE = 13; FONT = ''; POP = 0.; BASE = 0; KEY = 1.; KEYS = {}      # BASE: baseline on screen; POP: each new word starts bigger and settles
class Captions:
    def __init__(s, cues, font):
        s.f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib', 'fonts', FONT) if FONT else font, SIZE); FONT or s.f.set_variation_by_axes([800]); s.c = {}; s.b = []; s.key = {}; n_ = 0
        for c in cues:
            g = []; L = []
            for w, t in c['words']:
                if g and (len(g) >= MAXN or s.f.getlength(' '.join([x[0] for x in g] + [w])) > MAXW * 1.5): L.append(g); g = []
                g.append((w, t))
                if w != 'Mr.' and (w.rstrip('"')[-1] in '.!?,' and len(g) > 1 or w.rstrip('"')[-1] in '.!?'): L.append(g); g = []
            if g: L.append(g)
            for i, g in enumerate(L):
                if g[0][0].lower().strip('".,!?;:…') in KEYS.get(c['id'], ()): s.key[len(s.b)] = ('#ffe600', '#7cff4a')[len(s.key) % 2]
                s.b.append((g[0][1] - .03, L[i + 1][0][1] - .03 if i + 1 < len(L) else min(c['b'], c['v'] + c['d'] + .30), g))
    def word(s, k, z):
        """one word, tight black edge, soft shadow; z = size"""
        q = (k, 'w', z)
        if q not in s.c:
            w = s.b[k][2][0][0]; hi = s.key.get(k, '#ffffff' if KEYS else HI); f = s.f.font_variant(size=int(round(SIZE * z))); w = w.replace('_', ' ') if w.startswith('PART') else w.strip('".,!?;:…'); W = int(f.getlength(w)) + 80; H_ = int(SIZE * 2.4); im = Image.new('RGBA', (W, H_)); o = (40, int(SIZE * 1.2)); e = int(round(EDGE * z)); sh = Image.new('RGBA', (W, H_)); ImageDraw.Draw(sh).text((o[0] + 5, o[1] + 7), w, font=f, fill=(0, 0, 0, 150), stroke_width=e, stroke_fill=(0, 0, 0, 150), anchor='ls'); im = sh.filter(ImageFilter.GaussianBlur(4)); t = Image.new('RGBA', (W, H_)); ImageDraw.Draw(t).text(o, w, font=f, fill=hi, stroke_width=e, stroke_fill='#000000', anchor='ls'); ImageDraw.Draw(t).text(o, w, font=f, fill=hi, anchor='ls'); im.alpha_composite(t); s.c[q] = np.asarray(im).astype('f')
        return s.c[q]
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
            if a <= t < b and BASE:
                z = (KEY if k in s.key else 1.) * (1 + POP * round(max(0., 1 - (t - a) / .12), 1)); q = s.word(k, z); h, w = q.shape[:2]; x0 = max(0, (1080 - w) // 2); y0 = BASE - int(SIZE * 1.2); q = q[:, :1080 - x0]; w = q.shape[1]; al = q[..., 3:] / 255; r = im[y0:y0 + h, x0:x0 + w]; im[y0:y0 + h, x0:x0 + w] = (r * (1 - al) + q[..., :3] * al).astype('u1'); break
            if a <= t < b:
                j = max(i for i, x in enumerate(g) if i == 0 or x[1] - .03 <= t); q = s.img(k, j); h, w = q.shape[:2]; x0 = (1080 - w) // 2; y0 = Y - h // 2; al = q[..., 3:] / 255; r = im[y0:y0 + h, x0:x0 + w]; im[y0:y0 + h, x0:x0 + w] = (r * (1 - al) + q[..., :3] * al).astype('u1'); break
        return im
