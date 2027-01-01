"""Tekstury do przebitek (własne): kołdra, etykieta pudełka, tablice, deski."""
import numpy as np, os; from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = os.path.dirname(os.path.abspath(__file__)) + '/tex/'; os.makedirs(T, exist_ok=True); rs = np.random.RandomState(4); F = lambda s, f='Bungee-Regular': ImageFont.truetype(f'../mon1/fonty/{f}.ttf', s)
def ziarno(im, s=10): x = np.asarray(im).astype('f4'); return Image.fromarray((x + rs.randn(*x.shape[:2], 1) * s).clip(0, 255).astype('u1'))
im = Image.new('RGB', (1600, 1200)); d = ImageDraw.Draw(im); P = ['#b8493f', '#e7d9b8', '#4e6c8c', '#c99745', '#6f8a5a', '#8d5a76', '#d9c7a0', '#3f5564']
for i in range(8):
    for j in range(6):
        x, y = i * 200, j * 200; a, b = P[(i * 3 + j * 5) % 8], P[(i * 5 + j + 3) % 8]; d.rectangle((x, y, x + 200, y + 200), fill=a); k = (i + j * 2) % 4
        if k == 0: [d.ellipse((x + 30 + u * 50, y + 30 + v * 50, x + 46 + u * 50, y + 46 + v * 50), fill=b) for u in range(3) for v in range(3)]
        elif k == 1: [d.rectangle((x + u * 40, y, x + u * 40 + 14, y + 200), fill=b) for u in range(5)]
        elif k == 2: [d.rectangle((x + u * 50, y, x + u * 50 + 22, y + 200), fill=b) for u in range(4)], [d.line((x, y + v * 50 + 12, x + 200, y + v * 50 + 12), fill='#00000060', width=6) for v in range(4)]
        for q in range(0, 200, 22): d.line((x + q, y + 7, x + q + 11, y + 7), fill='#f6efdc', width=4); d.line((x + 7, y + q, x + 7, y + q + 11), fill='#f6efdc', width=4)
ziarno(im).save(T + 'koldra.png')
im = Image.new('RGB', (1400, 900), '#d9b04a'); d = ImageDraw.Draw(im); d.rectangle((40, 40, 1360, 860), outline='#7c1f1a', width=18); d.rectangle((75, 75, 1325, 825), outline='#7c1f1a', width=6); d.text((700, 250), 'ZAPAŁKI', font=F(210), fill='#8c1f1a', anchor='mm'); d.text((700, 690), 'sztuk 48 · osób 10', font=F(84, 'Baloo2'), fill='#3a2014', anchor='mm')
for z in (-1, 1): d.line((700 - z * 210, 560, 700 + z * 210, 400), fill='#f3e6c2', width=26); d.ellipse((700 + z * 210 - 34, 372, 700 + z * 210 + 34, 428), fill='#8c1f1a')
ziarno(im, 9).save(T + 'etykieta.png')
im = Image.new('RGB', (900, 560), '#8a5c34'); d = ImageDraw.Draw(im); [d.line((0, y, 900, y + 14 * np.sin(y)), fill='#6d4526', width=5) for y in range(20, 560, 46)]
def tab(n, a, b): q = im.copy(); e = ImageDraw.Draw(q); e.text((420, 190), a, font=F(150), fill='#fff3d6', anchor='mm', stroke_width=8, stroke_fill='#2c1a0e'); e.text((420, 385), b, font=F(130), fill='#ffd45a', anchor='mm', stroke_width=8, stroke_fill='#2c1a0e'); e.polygon([(790, 90), (870, 230), (820, 230), (820, 470), (760, 470), (760, 230), (710, 230)], fill='#fff3d6', outline='#2c1a0e', width=6); ziarno(q, 9).save(T + n)
tab('t_szkola.png', 'SZKOŁA', '40 KM'); tab('t_dom.png', 'DOM', '40 KM')
im = Image.new('RGB', (1200, 1200)); x = np.zeros((1200, 1200, 3), 'f4')
for i in range(8):
    u = np.cumsum(rs.randn(1200)) * .8; g = np.sin((np.arange(150)[None] + u[:, None] * .25) * .22 + i * 3) * 10 + rs.randn(1200, 150) * 5; c = np.array([118, 84, 55.]) * (.82 + .32 * rs.rand()); x[:, i * 150:i * 150 + 150] = c + g[..., None]; x[:, i * 150:i * 150 + 5] = 26
Image.fromarray(x.clip(0, 255).astype('u1')).save(T + 'deski.png')
im = Image.new('RGB', (900, 400), '#cbb27a'); d = ImageDraw.Draw(im); d.rectangle((14, 14, 886, 386), outline='#6b4a1e', width=10); d.text((450, 130), 'Halina i Zdzisiek', font=F(104, 'Baloo2'), fill='#3a2410', anchor='mm'); d.text((450, 275), 'MONITORING 24/7', font=F(66), fill='#3a2410', anchor='mm'); ziarno(im, 7).save(T + 'wizytowka.png')

# wariant dla sołtysa (jedna osoba w pudełku)
im = Image.new('RGB', (1400, 900), '#d9b04a'); d = ImageDraw.Draw(im); d.rectangle((40, 40, 1360, 860), outline='#7c1f1a', width=18); d.rectangle((75, 75, 1325, 825), outline='#7c1f1a', width=6); d.text((700, 250), 'ZAPAŁKI', font=F(210), fill='#8c1f1a', anchor='mm'); d.text((700, 690), 'sztuk 48 · osoba 1', font=F(84, 'Baloo2'), fill='#3a2014', anchor='mm')
for z in (-1, 1): d.line((700 - z * 210, 560, 700 + z * 210, 400), fill='#f3e6c2', width=26); d.ellipse((700 + z * 210 - 34, 372, 700 + z * 210 + 34, 428), fill='#8c1f1a')
ziarno(im, 9).save(T + 'etykieta1.png')
