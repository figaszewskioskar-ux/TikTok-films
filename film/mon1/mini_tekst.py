"""python mini_tekst.py render.png wyjście.jpg 'LINIA 1' 'LINIA 2' ['pasek']"""
import sys; from PIL import Image, ImageDraw, ImageFont, ImageFilter; import numpy as np
im = Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS); x = np.asarray(im).astype('f4'); yy = np.mgrid[0:1920, 0:1080]; r = np.hypot((yy[1] / 1080 - .5) * 1.2, yy[0] / 1920 - .56); x = (x - 128) * 1.10 + 132; m = x.mean(-1, keepdims=True); x = (m + (x - m) * 1.12) * np.clip(1.22 - r * .95, .35, 1.05)[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1')).filter(ImageFilter.UnsharpMask(2, 60, 2))
F = lambda s: ImageFont.truetype('fonty/Bungee-Regular.ttf', s); L = sys.argv[3:5]
def linia(t, y, kol, szer=930):
    s = 230
    while F(s).getlength(t) > szer: s -= 2
    f = F(s); b = f.getbbox(t, anchor='ms'); w = Image.new('RGBA', im.size); d = ImageDraw.Draw(w); d.text((540, y - b[1]), t, font=f, fill=(0, 0, 0, 190), anchor='ms', stroke_width=20, stroke_fill=(0, 0, 0, 190)); im.paste(w.filter(ImageFilter.GaussianBlur(12)), (0, 10), w.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im); d.text((540, y - b[1]), t, font=f, fill=kol, anchor='ms', stroke_width=14, stroke_fill='#17110f'); return y + b[3] - b[1] + 34
y = linia(L[0], 372, '#ffffff'); y = linia(L[1], y, '#ffd95a')
if len(sys.argv) > 5: d = ImageDraw.Draw(im); q = ImageFont.truetype('fonty/Baloo2.ttf', 60); q.set_variation_by_axes([800]); l = q.getlength(sys.argv[5]); d.rounded_rectangle((540 - l / 2 - 34, 1478, 540 + l / 2 + 34, 1572), 46, fill='#e3342b', outline='#fff', width=5); d.text((540, 1525), sys.argv[5], font=q, fill='#fff', anchor='mm')
im.save(sys.argv[2], quality=94); print('tekst do y =', y)
