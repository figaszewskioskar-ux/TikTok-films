"""miniaturka odc. 1: krzyk Haliny + zdjęcie z pudełka.  python3 miniatura.py halina.png pudelko.png wyjście.jpg"""
import sys, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; FO = '../mon1/fonty/'; F = lambda s: ImageFont.truetype(FO + 'Bungee-Regular.ttf', s)
def B(s, w=800): f = ImageFont.truetype(FO + 'Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
a = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS); k = .96; dy = -60
im = a.crop((0, 0, W, H)).transform((W, H), Image.AFFINE, (1, 0, 20, 0, 1, -dy), Image.BICUBIC)
x = np.asarray(im).astype('f4'); yy, xx = np.mgrid[0:H, 0:W]; x = (x - 128) * 1.10 + 134; g = x.mean(2, keepdims=True); x = g + (x - g) * 1.15
r = np.hypot((xx / W - .5) * 1.1, yy / H - .42); x *= (1 - .55 * np.clip((r - .38) / .45, 0, 1) ** 1.5)[..., None]; x *= (1 - .75 * np.clip((yy - 1250) / 300, 0, 1))[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1'))
# zdjęcie: śpiący w pudełku
b = Image.open(sys.argv[2]).convert('RGB').resize((W, H), Image.LANCZOS); y0 = int(sys.argv[4]) if len(sys.argv) > 4 else 420; b = b.crop((0, y0, W, y0 + 640)); v = np.asarray(b).astype('f4'); l = v @ np.array([.3, .59, .11]); l = np.clip((l - np.percentile(l, 1)) / (np.percentile(l, 99.5) - np.percentile(l, 1)), 0, 1) ** .85; s = l[..., None] * np.array([255, 226, 178.]) + 8; v = s * .62 + np.clip(v * 1.25, 0, 255) * .38
b = Image.fromarray(v.clip(0, 255).astype('u1')).filter(ImageFilter.UnsharpMask(2, 60)).resize((900, 533), Image.LANCZOS); p = Image.new('RGBA', (948, 581), '#f6ecd6'); p.paste(b, (24, 24)); p = p.rotate(3.2, Image.BICUBIC, expand=True)
def wklej(o, x, y):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); m = Image.new('RGBA', o.size, (0, 0, 0, 200)); sh.paste(m, (x + 10, y + 18), o.split()[3]); im.paste(Image.new('RGB', (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)).split()[3]); im.paste(o, (x, y), o)
wklej(p, (W - p.size[0]) // 2, 1075)
def linia(t, y, kol, szer, mx=230, roll=-2.5):
    s = mx
    while F(s).getlength(t) > szer: s -= 2
    o = Image.new('RGBA', (W, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.text((540, 170), t, font=F(s), fill=kol, anchor='mm', stroke_width=20, stroke_fill='#17110f'); wklej(o.rotate(-roll, Image.BICUBIC), 0, y - 170)
linia('W PUDEŁKU', 345, '#ffffff', 830); linia('PO ZAPAŁKACH!', 505, '#ff4b3e', 900)
o = Image.new('RGBA', (560, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((6, 6, 554, 124), 30, fill='#ffd95a', outline='#17110f', width=8); d.text((280, 64), 'SPALIŚMY W 10!', font=B(66), fill='#17110f', anchor='mm'); wklej(o.rotate(-3, Image.BICUBIC, expand=True), 260, 1030)
im.save(sys.argv[3], quality=94)
