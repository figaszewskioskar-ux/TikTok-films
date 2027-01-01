"""Episode 2 cover.  cover02.py out.png width spp"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import episodes.ep02 as M; from lib.stage import *; from lib import cast, dress; import pt; from PIL import Image, ImageDraw, ImageFont
CR = ['mayor', 'baker', 'mom', 'mail', 'pony', 'beard', 'kid1', 'bob', 'crank']; S = Stage(1080, 1920, who=['milo', 'baby'] + CR); M.extra(S); S.reset(); dress.dress(S.town)
CUR['col'] = S.town.c['square']; dress.bunting((-3.2, 0, 3.55), (3.4, .6, 3.75), .55, 13); dress.puff(-3.9, 30, 13.2, 1.15, 11); dress.puff(5.0, 32, 15.5, 1.3, 12)
w = mat('#a8683a', .6); dress.B(.34, -2.35, .62, 1.9, 1.15, .09, '#c98a4b', None, .03); dress.B(.34, -2.35, .60, 1.98, 1.22, .12, '#f04848', None, .03); [dress.B(.34 + a * .85, -2.35 + b * .48, 0, .12, .12, .6, w, None, .02, org='b') for a in (-1, 1) for b in (-1, 1)]; CUR['col'] = None
S.use('square', 'milo', 'baby', 'c70', *CR)
for k, h in S.c.items():
    if k in S.on: h.p = dict(cast.REST, f={})
c = S.p['c70']; c.at((.05, -2.1, .675), 1.42); c.lit(0, 0); m, b = S.c['milo'], S.c['baby']
m.p.update(pos=(-.40, -3.75, 0), yaw=.22, head=(-.02, .05, -.10), f=dict(lid=1.15, brow=.55, mo=.9, sm=.05, mw=1.05, pup=.95), hr=('w', (-.70, -3.95, 1.30)))
b.p.update(pos=(.50, -2.95, .69), yaw=-.16, k=1.15, head=(-.12, 0, .11), f=dict(lid=1.02, brow=.35, mo=.65, sm=1.), hr=(-.34, -.1, .52), hl=(.34, -.1, .52))
for i, (n, x, y) in enumerate(zip(CR, (-1.15, 1.35, -.55, 2.1, .75, -1.75, 1.75, .1, -2.4), (-.7, -.7, .1, .7, .4, .5, -1.5, 1.2, 1.6))): S.c[n].p.update(pos=(x, y, .42), yaw=-.15 * x, f=(M.WOW, M.JOY)[i % 2], hr=(-.55, -.12, 1.0 + .1 * (i % 3)), hl=(.55, -.12, 1.1 - .1 * (i % 3)))
S.burst[0].tick(.22, (.3, -2.0, 2.0), .9); S.shot((0, -7.7, 1.02), (.02, -3, 1.47), 32.5); S.finish(0); W = int(sys.argv[2]); im = pt.render(W, W * 16 // 9, int(sys.argv[3]), ap=.009, focus=4.1, sun=(-.45, -.85, .40), ex=.45, top=(.10, .55, 1.9), hor=(1.05, 1.65, 2.1), amb=.55); im = pt.finish(im).resize((1080, 1920), 3)
f = ImageFont.truetype(H + '/lib/fonts/Baloo2.ttf', 132); f.set_variation_by_axes([800]); L = Image.new('RGBA', (1060, 260)); d = ImageDraw.Draw(L); d.text((530, 128), 'BABY GRANDPA', font=f, anchor='mm', fill='#ffffff', stroke_width=17, stroke_fill='#20233c'); L = L.rotate(3, Image.BICUBIC, True); im.paste(L, (540 - L.width // 2, 400), L); im.save(sys.argv[1])
