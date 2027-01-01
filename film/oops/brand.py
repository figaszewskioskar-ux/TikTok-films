"""YouTube banner 2560x1440; everything important inside the central 1546x423 area"""
from lib.stage import *; from lib.moves import *; from PIL import Image, ImageDraw, ImageFont
def scene(s):
    s.reset(); s.use('square', 'otto', 'nia', 'biscotti', 'u_otto', 'u_nia'); o, n, b = s.c['otto'], s.c['nia'], s.c['biscotti']; y = -2.5
    o.p.update(pos=(-1.62, y, 0), yaw=.22, roll=.04, f=dict(lid=1.1, pup=.8, brow=.3, bang=-.25, look=(.5, .1), mo=.55, mw=1., sm=.1), head=(0, .1, .08)); put_umb(s.u['otto'], local(o, (-.30, -.42, .56), .05, .95)); s.u['otto'].shape(.03); o.p['hr'] = s.u['otto'].grip(.14); o.p['hl'] = s.u['otto'].grip(.56)
    n.p.update(pos=(1.42, y, .10), yaw=-.18, f=dict(HAPPY, mo=.8, look=(-.4, .2)), head=(-.04, -.05, -.10), hr=(-.40, -.25, .50), hl=(.40, -.25, .50)); b.p.update(pos=(2.02, y - .1, 1.06), yaw=-.35, wings=(1.2, 1.2), beak=.6, f=dict(lid=1.1, look=(-.6, 0), pup=.85), head=(0, 0, .1)); s.u['nia'].show(False)
    if not getattr(s, 'crate', None): c = mat('#c98a4b', .6); s.crate = [box(.52, .46, .52, c, None, T(2.02, y - .05, z), .03, org='b') for z in (0, .53)] + [box(.62, .5, .10, c, None, T(1.42, y, 0), .02, org='b')]
    s.shot((0, -10.5, 1.55), (0, y, 1.34), 45); s.finish(.8)
def letter(im):
    d = ImageDraw.Draw(im); F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib/fonts/Baloo2.ttf')
    def t(s, z, y, c, w): f = ImageFont.truetype(F, z); f.set_variation_by_axes([800]); d.text((1280, y), s, font=f, anchor='mm', fill=c, stroke_width=w, stroke_fill='#2a1b2c')
    t('OOPS', 200, 604, '#ffd93b', 18); t('TOWN', 200, 752, '#ffffff', 18); t('One weird rule. Every story.', 50, 880, '#ffffff', 9); return im
