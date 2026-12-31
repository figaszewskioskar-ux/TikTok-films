"""baner z linkiem: napis dokładnie w wolnym miejscu profilu TikTok (iPhone 1320x2868: baner y 0–470, wolne x 160–920, y 170–340)"""
from PIL import Image, ImageDraw, ImageFont
import os; T = 'protokolocaleni.online'; L = '/home/user/TikTok-films/wideo/LOGO/'; FN = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; EW, EH = 1320, 470; CX, CY, SZ = 540, 255, 716
def plik(w, h, n):
    k = max(EW / w, EH / h); ox, oy = (w * k - EW) / 2, (h * k - EH) / 2; im = Image.new('RGB', (w, h), '#000'); f = ImageFont.truetype(FN, 100); b = f.getbbox(T); f = ImageFont.truetype(FN, int(100 * SZ / k / (b[2] - b[0]))); b = f.getbbox(T); ImageDraw.Draw(im).text(((CX + ox) / k - (b[0] + b[2]) / 2, (CY + oy) / k - (b[1] + b[3]) / 2), T, font=f, fill='#fff'); im.save(L + n + '.png'); return im.resize((round(w * k), round(h * k)), Image.LANCZOS).crop((round(ox), round(oy), round(ox) + EW, round(oy) + EH))
def profil(cr, ramka):
    im = Image.new('RGB', (1320, 1000), '#fff'); im.paste(cr, (0, 0)); d = ImageDraw.Draw(im); F = lambda s, g='Bold': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{g}.otf', s); d.rounded_rectangle((474, 42, 846, 152), 55, fill='#000', outline='#333', width=2); d.text((205, 70), '21:45', font=F(52, 'SemiBold'), fill='#fff')
    d.rounded_rectangle((1010, 76, 1062, 112), 8, fill='#fff'); d.rounded_rectangle((1130, 74, 1212, 114), 12, outline='#fff', width=4); d.rectangle((1137, 81, 1190, 107), fill='#fff')
    for x in (85,): d.ellipse((x - 48, 207, x + 48, 303), fill='#2c2c2c'); d.line((x - 18, 273, x + 18, 237), fill='#fff', width=9)
    for x in (985, 1110, 1235): d.ellipse((x - 48, 207, x + 48, 303), fill='#2c2c2c'); [d.ellipse((x + q - 5, 250, x + q + 5, 260), fill='#fff') for q in (-20, 0, 20)]
    d.ellipse((50, 355, 290, 595), fill='#111', outline='#fff', width=8); av = Image.open('/home/user/TikTok-films/film/reklama3d/img/avatar.png').convert('RGB').resize((224, 224)); m = Image.new('L', (224, 224)); ImageDraw.Draw(m).ellipse((0, 0, 223, 223), fill=255); im.paste(av, (58, 363), m); d.text((320, 362), 'Protokół Ocaleni', font=F(58), fill='#fff'); d.text((320, 500), '@protokolocaleni', font=F(40, 'Regular'), fill='#555'); d.text((60, 660), 'układ profilu narysowany z podanych wymiarów (nie zrzut)', font=F(34, 'Regular'), fill='#999')
    if ramka: d.rectangle((160, 170, 920, 340), outline='#22c55e', width=4)
    return im.crop((0, 0, 1320, 760))
R = [plik(*a) for a in ((1920, 1080, 'BANER_LINK_1920x1080'), (1080, 1920, 'BANER_LINK_1080x1920'), (2640, 940, 'BANER_LINK_DOKLADNY_2640x940'))]
import numpy as np; [print(np.argwhere(np.asarray(r.convert('L')) > 60).min(0)[::-1], np.argwhere(np.asarray(r.convert('L')) > 60).max(0)[::-1]) for r in R]
o = Image.new('RGB', (1320, 1540), '#ddd'); o.paste(profil(R[0], False), (0, 0)); o.paste(profil(R[1], True), (0, 780)); o.save(L + 'BANER_LINK_podglad_profilu.jpg', quality=93)
