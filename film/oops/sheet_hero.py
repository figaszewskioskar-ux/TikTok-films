"""Character card: front with measured proportions, 3/4, side, back, arm up, six faces.   sheet_hero.py out.png [design]"""
import sys, os, math, tempfile; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import bpy
from lib.core import *; from lib.stage import *; import lib.bloc; from lib import hero; from PIL import Image, ImageDraw, ImageFont
OUT, DES = sys.argv[1], (sys.argv[2:] or ['a'])[0]; W, TMP = 1080, tempfile.mkdtemp(); setup(540, 760, 8); sk = Sky(); c = camera(); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.use_denoising = True; S.render.film_transparent = True; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.use_file_extension = False
sk.k.default_value = .55; sk.l.data.energy = 3.4; sk.l.rotation_euler = Vector((-.45, .75, -.60)).to_track_quat('-Z', 'Y').to_euler(); m = hero.Hero('milo', DES); m.show(True); c.data.type = 'ORTHO'; c.data.sensor_fit = 'VERTICAL'
WARM_ = dict(lid=1.1, brow=.4, mo=.5, sm=1.)
def pic(w, h, span, z, cx=0., **p):
    """orthographic: h pixels = span metres, picture centre at height z"""
    S.render.resolution_x, S.render.resolution_y = w, h; c.data.ortho_scale = span; aim(c, (cx, -8, z), (cx, 0, z), 50); c.data.type = 'ORTHO'; c.data.ortho_scale = span; m.p.update(dict(pos=(0, 0, 0), yaw=0., lean=0., head=(0, 0, 0), hr=None, hl=None, f=WARM_)); m.p.update(p); m.apply(0.); S.render.filepath = TMP + '/x.png'; bpy.ops.render.render(write_still=True); return Image.open(TMP + '/x.png').convert('RGBA').copy()
def F(s): f = ImageFont.truetype(H + '/lib/fonts/Baloo2.ttf', int(s * 1.25)); f.set_variation_by_axes([800]); return f
Z = Image.new('RGB', (W, 1920), '#f4ead8'); d = ImageDraw.Draw(Z); d.rectangle((0, 0, W, 118), fill='#12a594'); d.text((W / 2, 58), 'MILO  ·  STRÓJ A v2', font=F(54), fill='#fff6e4', anchor='mm')
K = 400.; bw, bh = 610, 860; span = bh / K; z0 = span / 2 - .12; a = pic(bw, bh, span, z0); Z.paste(a, (-50, 46), a); y = lambda z: 46 + bh / 2 - (z - z0) * K; leg, to, hh = m.leg, m.torso, m.head[2]; x = lambda u: bw / 2 - 50 + u * K
zs = lambda o: [(o.matrix_world @ Vector(v.co)).z for v in o.data.vertices]; bpy.context.view_layer.update(); _, up, cu, ha, *_ = m.ar[1]; tt = leg + to; a1, a0 = max(zs(up)), min(zs(ha))
def dim(px, z1, z2, t, col, side=1):
    d.line((px, y(z1), px, y(z2)), fill=col, width=5); [d.line((px - 12, y(z), px + 12, y(z)), fill=col, width=5) for z in (z1, z2)]; d.text((W * (.2 + .3 * side), 160), f'{t} {abs(y(z1) - y(z2)):.0f} px', font=F(36), fill=col, anchor='mm')
bb = a.getbbox(); red, blu, grn = '#d8402f', '#2b6fd8', '#2f8f4a'; top, bot = bb[1], bb[3]; dim(x(.60), tt, leg, 'tułów', red, 0); dim(x(.60), leg, 0, 'nogi', blu, 1); dim(x(-.60), a0, a1, 'ręce', grn, 2); print('px', dict(torso=to * K, legs=leg * K, arm=(a1 - a0) * K, head_w=m.head[0] * K, head_h=hh * K, full=bot - top, torso_w=m.tw * K, arm_w=m.armw * K))
b = pic(540, 860, span, z0, .12, yaw=.45, hl=(.70, -.06, .97)); Z.paste(b, (540, 46), b); d.text((W - 24, 874), 'pozdrowienie, 3/4', font=F(24), fill='#7a5a3a', anchor='rm')
for i, (yw, n) in enumerate(((pi / 2, 'bok'), (pi, 'tył'), (-.55, '3/4 w lewo'))): q = pic(360, 440, 1.78, .78, yaw=yw); print('wysokosc', n, q.getbbox()[3] - q.getbbox()[1]); Z.paste(q, (i * 360, 880), q); d.text((i * 360 + 180, 1318), n, font=F(24), fill='#7a5a3a', anchor='mm')
TH, PX = 282, 610.      # one face tile: height, pixels per metre
FC = (('radość', dict(arc=1., brow=.4, mo=.7, sm=.9), {}), ('szok', dict(lid=1.15, brow=.0, mo=.9, sm=0., mw=.8, pup=.8), {}), ('czkawka', dict(lid=1.15, brow=-.1, mo=.36, mw=.32, sm=0., puff=1.), {}),
      ('smutek', dict(lid=.80, tilt=-.16, brow=-.55, bang=-.50, mo=0., mw=.85, sm=-.95, look=(0, -.25)), {}), ('spryt', dict(lid=.7, brow=.2, bang=.2, mo=0., sm=1.), {}), ('strach', dict(lid=1.06, brow=-.10, bang=-.34, pup=.50, mo=.035, mw=1.45, sm=-.2, wob=53., sweat=1.), dict(shr=.055)))
fc = m.face; zf = leg + to + .004; y1, y0 = fc.zc + fc.eh * 1.12, 0.; print('twarz brwi-broda', round((y1 - y0) * PX), 'px =', round(100 * (y1 - y0) * PX / TH), '% kafelka; oko', round(fc.eh * 1.2 * PX), 'px')
for i, (n, f, p) in enumerate(FC):
    q = pic(340, TH, TH / PX, zf + .155, yaw=.12, f=f, **p); X, Y = (i % 3) * 360 + 10, 1344 + (i // 3) * (TH + 8); mk = Image.new('L', (340, TH), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 339, TH - 1), 22, fill=255); t = Image.new('RGBA', (340, TH), '#cfe6f5'); t.alpha_composite(q); Z.paste(t, (X, Y), mk); d.rounded_rectangle((X + 6, Y + TH - 40, X + 22 + d.textlength(n, font=F(21)), Y + TH - 6), 14, fill='#fff6e4'); d.text((X + 14, Y + TH - 22), n, font=F(21), fill='#3a2a1c', anchor='lm')
    if n == 'czkawka': d.ellipse((X + 246, Y + 8, X + 334, Y + 68), fill='#ffffff', outline='#2a1b2c', width=3); d.polygon(((X + 262, Y + 58), (X + 282, Y + 66), (X + 254, Y + 84)), fill='#ffffff', outline='#2a1b2c'); d.polygon(((X + 265, Y + 54), (X + 284, Y + 62), (X + 262, Y + 68)), fill='#ffffff'); d.text((X + 290, Y + 38), 'hic!', font=F(26), fill='#d8402f', anchor='mm')
Z.save(OUT)
