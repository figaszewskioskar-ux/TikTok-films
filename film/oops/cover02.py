"""Episode 2 cover.  cover02.py out.png width spp"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import episodes.ep02 as M; from lib.stage import *; from lib import cast, dress; import pt; from PIL import Image, ImageDraw, ImageFont
CR = ['mayor', 'baker', 'mom', 'mail', 'pony', 'beard', 'kid1', 'bob', 'crank']; S = Stage(1080, 1920, who=['milo', 'baby'] + CR); M.extra(S); S.reset(); dress.dress(S.town)
CUR['col'] = S.town.c['square']; dress.bunting((-3.2, 0, 3.55), (3.4, .6, 3.75), .55, 13); pass
w = mat('#a8683a', .6); dress.B(.34, -2.35, .62, 1.9, 1.15, .09, '#c98a4b', None, .03); dress.B(.34, -2.35, .60, 1.98, 1.22, .12, '#f04848', None, .03); [dress.B(.34 + a * .85, -2.35 + b * .48, 0, .12, .12, .6, w, None, .02, org='b') for a in (-1, 1) for b in (-1, 1)]; CUR['col'] = None
S.use('square', 'milo', 'baby', 'c70', *CR)
for k, h in S.c.items():
    if k in S.on: h.p = dict(cast.REST, f={})
c = S.p['c70']; c.at((.05, -2.1, .675), 1.42); c.lit(0, 0); m, b = S.c['milo'], S.c['baby']
m.p.update(pos=(-.315, -3.75, .05), yaw=.16, head=(-.03, .04, -.12), f=dict(lid=1.18, brow=.6, mo=1., sm=-.1, mw=1.15, pup=.72), hr=('w', (-.62, -3.98, 1.02)))
b.p.update(pos=(.33, -3.30, .76), yaw=-.14, k=1.12, head=(-.12, 0, .12), f=dict(lid=1.02, brow=.35, mo=.65, sm=1.), hr=(-.34, -.14, .50), hl=(.36, -.1, .52))
for i, (n, x, y) in enumerate(zip(CR, (-1.15, 1.35, -.55, 2.1, .75, -1.75, 1.75, .1, -2.4), (-.7, -.7, .1, .7, .4, .5, -1.5, 1.2, 1.6))): S.c[n].p.update(pos=(x, y, .42), yaw=-.15 * x, f=(M.WOW, M.JOY)[i % 2], hr=(-.55, -.12, 1.0 + .1 * (i % 3)), hl=(.55, -.12, 1.1 - .1 * (i % 3)))
S.burst[0].tick(.22, (.1, -1.4, 2.1), .9); S.shot((0, -7.7, 1.10), (.01, -3.6, 1.43), 44.5); S.finish(0); W = int(sys.argv[2]); Hh = W * 16 // 9
S.p['tears'].root.matrix_basis = M.face_at(m, -.02, .10, .17) @ Sc(.9, .9, .9); bpy.context.view_layer.update()
q = dict(ap=.014, focus=4.05, sun=(-.45, -.85, .40), ex=.45, top=(.08, .50, 2.0), hor=(.85, 1.55, 2.3), amb=.55); im = pt.render(W, Hh, int(sys.argv[3]), **q); im = pt.finish(pt.clean(im, W, Hh, **q)).resize((1080, 1920), 3)
f = ImageFont.truetype(H + '/lib/fonts/Baloo2.ttf', 225); f.set_variation_by_axes([800]); L = Image.new('RGBA', (1060, 360)); d = ImageDraw.Draw(L); x = (1060 - f.getlength("HE'S 70?!")) / 2
for c, z in (('#20233c', 26), (None, 0)):
    u = x
    for t, g in (("HE'S ", '#ffffff'), ('70?!', '#ffd91f')): d.text((u, 50), t, font=f, fill=c or g, stroke_width=z, stroke_fill=c); u += f.getlength(t)
L = L.rotate(4, Image.BICUBIC, True); im.paste(L, (530 - L.width // 2, 300), L); im.save(sys.argv[1])
