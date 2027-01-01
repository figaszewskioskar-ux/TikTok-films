"""Profile picture and ep02 cover (our own sketch renderer).  stills.py avatar|cover out.png"""
import sys, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import episodes.ep02 as M; from lib.stage import *; from lib import cast; from sketch2 import sketch
MODE, OUT = sys.argv[1:3]; S = Stage(1080, 1920, who=M.WHO); M.extra(S); S.reset(); c70 = S.p['c70']; LK = dict(M.IN, amb=(.60, .56, .56), lamps=[((80, -3.2, 2.3), (1, .86, .66), 2.3), ((80, -.9, 1.9), (1, .7, .35), .7)])
def go(*n):
    S.use('party', *n)
    for k, h in S.c.items():
        if k in S.on: h.p = dict(cast.REST, f={})
import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
GR = dict(lid=1.02, brow=.35, mo=.62, sm=1.); OHNO = dict(lid=1.12, brow=.55, mo=.85, sm=.1, mw=1., pup=1.05)
if MODE == 'avatar':
    go('milo', 'baby'); S.town.use('none'); m, b = S.c['milo'], S.c['baby']
    m.p.update(pos=(79.75, -1.0, 0), yaw=.10, head=(0, 0, -.09), f=dict(OHNO, sm=.8)); b.p.update(pos=(80.25, -.84, .60), yaw=-.12, k=1.12, head=(0, 0, .10), f=GR)
    S.shot((80.0, -4.1, 1.28), (80.0, -1.0, 1.31), 32.5); S.finish(0); q = [np.asarray(sketch(1080, 1920, S.tgt, ss=2, **dict(LK, sky=(c, c))).convert('RGB')).astype('f') for c in ((0, 0, 0), (1, 1, 1))]
    a = 1 - np.clip((q[1] - q[0]).mean(2) / 235, 0, 1); yy, xx = np.mgrid[:1920, :1080]; th = np.arctan2(yy - 1000, xx - 540); r = np.hypot(yy - 1000, xx - 540) / 760; k = np.clip(np.sin(th * 11) * 14 * np.maximum(r, .05) + .5, 0, 1)[..., None]; bg = (np.array([255, 205, 40]) * k + np.array([255, 158, 24]) * (1 - k)) * (1.06 - .22 * r[..., None]); A = Image.fromarray((a * 255).astype('u1')); o = np.asarray(A.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))).astype('f')[..., None] / 255; im = bg * (1 - o) + 255 * o; a = a[..., None]; im = im * (1 - a) + q[0] * a; Image.fromarray(np.clip(im, 0, 255).astype('u1')).crop((0, 420, 1080, 1500)).save(OUT); sys.exit()
go('milo', 'baby', 'c70'); m, b = S.c['milo'], S.c['baby']; c70.at((80.02, .55, .752), 2.05); c70.lit(0, 0);
m.p.update(pos=(79.70, -1.55, 0), yaw=.24, head=(0, .05, -.10), f=OHNO, hr=('w', (79.30, -1.85, 1.30)), hl=('w', (80.0, -1.85, .86))); b.p.update(pos=(80.40, -1.0, .70), yaw=-.16, k=1.15, head=(0, 0, .12), f=GR, hr=(-.34, -.1, .5), hl=(.34, -.1, .5))
S.burst[0].tick(.22, (80.2, -.5, 2.0), 1.1); S.shot((79.97, -5.0, 1.05), (80.0, -1.0, 1.36), 34); S.finish(0); im = sketch(1080, 1920, S.tgt, ss=2, **LK).convert('RGB'); f = ImageFont.truetype(H + '/lib/fonts/Baloo2.ttf', 150); f.set_variation_by_axes([800]); L = Image.new('RGBA', (1000, 260)); d = ImageDraw.Draw(L); d.text((500, 120), 'BABY GRANDPA', font=f, anchor='mm', fill='#ffd93b', stroke_width=16, stroke_fill='#2a1b2c'); L = L.rotate(3, Image.BICUBIC, True); im.paste(L, (540 - L.width // 2, 300), L); im.save(OUT)
