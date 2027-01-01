"""miniaturka odc. 2: krzyk Haliny + puszka NA POGRZEB na rowerze.  python3 miniatura.py halina.png puszka.png wyjście.jpg"""
import sys, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; FO = 'fonty/'; F = lambda s: ImageFont.truetype(FO + 'Bungee-Regular.ttf', s)
def B(s, w=800): f = ImageFont.truetype(FO + 'Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
a = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS); q = np.asarray(a); dy = 232; im = Image.fromarray(np.concatenate([q[dy:], q[-dy:][::-1]], 0))
x = np.asarray(im).astype('f4'); yy, xx = np.mgrid[0:H, 0:W]; x = (x - 128) * 1.10 + 134; g = x.mean(2, keepdims=True); x = g + (x - g) * 1.15
r = np.hypot((xx / W - .5) * 1.1, yy / H - .42); x *= (1 - .55 * np.clip((r - .38) / .45, 0, 1) ** 1.5)[..., None]; x *= (1 - .75 * np.clip((yy - 1350) / 300, 0, 1))[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1'))
# zdjęcie: puszka z pogrzebowymi odjeżdża na rowerze
b = Image.open(sys.argv[2]).convert('RGB').resize((W, H), Image.LANCZOS).crop((30, 640, 1080, 1290)); v = np.asarray(b).astype('f4'); v = (v - 110) * 1.16 + 136; l = v.mean(2, keepdims=True); v = l + (v - l) * 1.18
b = Image.fromarray(v.clip(0, 255).astype('u1')).filter(ImageFilter.UnsharpMask(2, 60)).resize((727, 450), Image.LANCZOS); p = Image.new('RGBA', (775, 498), '#f6ecd6'); p.paste(b, (24, 24)); p = p.rotate(3.2, Image.BICUBIC, expand=True)
def wklej(o, x, y):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); m = Image.new('RGBA', o.size, (0, 0, 0, 200)); sh.paste(m, (x + 10, y + 18), o.split()[3]); im.paste(Image.new('RGB', (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)).split()[3]); im.paste(o, (x, y), o)
wklej(p, (W - p.size[0]) // 2, 1150)
def linia(t, y, kol, szer, mx=230, roll=-2.5):
    s = mx
    while F(s).getlength(t) > szer: s -= 2
    o = Image.new('RGBA', (W, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.text((540, 170), t, font=F(s), fill=kol, anchor='mm', stroke_width=20, stroke_fill='#17110f'); wklej(o.rotate(-roll, Image.BICUBIC), 0, y - 170)
linia('MÓJ POGRZEB', 312, '#ffffff', 850); linia('ODJECHAŁ!', 462, '#ff4b3e', 900)
o = Image.new('RGBA', (560, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((6, 6, 554, 124), 30, fill='#ffd95a', outline='#17110f', width=8); d.text((280, 64), '40 TYSIĘCY!', font=B(66), fill='#17110f', anchor='mm'); wklej(o.rotate(-3, Image.BICUBIC, expand=True), 450, 1085)
im.save(sys.argv[3], quality=94)
