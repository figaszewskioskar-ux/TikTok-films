"""własne tekstury: żartobliwy banknot (gołąb w koronie), etykieta puszki, tablica autobusu, przystanek, karton"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter; import math, os; os.makedirs('tex_n', exist_ok=True)
def F(n, s, w=800):
    f = ImageFont.truetype(f'fonty/{n}.ttf', s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def banknot():
    W, H = 1280, 640; im = Image.new('RGB', (W, H), '#cfe3c0'); d = ImageDraw.Draw(im)
    for k in range(46):
        P = [(x, H / 2 + (k - 23) * 15 + 26 * math.sin(x / 70 + k * .33) + 12 * math.sin(x / 23 - k * .2)) for x in range(0, W + 8, 8)]; d.line(P, fill=('#a9cf9a', '#b9d8a0', '#9cc6a4')[k % 3], width=4)
    d.rectangle((14, 14, W - 15, H - 15), outline='#2f6a42', width=12); d.rectangle((34, 34, W - 35, H - 35), outline='#4f8c5c', width=4)
    for r, c in ((232, '#dcebc9'), (218, '#8dbb86'), (206, '#e6f0d4')): d.ellipse((870 - r, 320 - r, 870 + r, 320 + r), fill=c)
    g = '#2f5e44'; d.ellipse((770, 300, 980, 500), fill=g); d.ellipse((800, 190, 910, 300), fill=g); d.polygon([(830, 260), (905, 260), (930, 400), (800, 400)], fill=g); d.polygon([(802, 236), (758, 252), (803, 262)], fill='#c98a2c'); d.ellipse((826, 222, 850, 246), fill='#f4f2d8'); d.ellipse((832, 228, 844, 240), fill='#1a2a20'); d.polygon([(806, 196), (802, 138), (830, 168), (854, 126), (878, 168), (906, 138), (904, 196)], fill='#c98a2c', outline='#7a5212'); d.polygon([(950, 380), (1060, 470), (960, 480)], fill=g)
    d.text((360, 290), '100', font=F('Bungee-Regular', 300), fill='#215c38', anchor='mm', stroke_width=6, stroke_fill='#eef5dd'); d.text((360, 480), 'STO ZŁOTYCH', font=F('Baloo2', 84), fill='#215c38', anchor='mm'); d.text((360, 105), 'MONITORING 24/7', font=F('Baloo2', 52), fill='#3b7a50', anchor='mm'); d.text((1170, 560), '100', font=F('Bungee-Regular', 76), fill='#215c38', anchor='mm'); d.text((1170, 90), '100', font=F('Bungee-Regular', 76), fill='#215c38', anchor='mm'); im.save('tex_n/banknot.png')
def etykieta():
    im = Image.new('RGB', (900, 300), '#f3ead0'); d = ImageDraw.Draw(im); [d.line((0, y, 900, y + 6), fill='#e6dabb', width=3) for y in range(0, 300, 14)]; d.text((125, 155), 'NA', font=F('Caveat', 150, 700), fill='#1d1a2e', anchor='mm', stroke_width=5, stroke_fill='#1d1a2e'); d.text((570, 150), 'POGRZEB', font=F('Caveat', 185, 700), fill='#1d1a2e', anchor='mm', stroke_width=6, stroke_fill='#1d1a2e'); im.save('tex_n/etykieta.png')
def led(n, t, W, H, s):
    """wyświetlacz kierunku: bursztynowe diody na czarnym tle"""
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); f = F('Baloo2', s, 800)
    while f.getlength(t) > W - 60: s -= 4; f = F('Baloo2', s, 800)
    d.text((W / 2, H / 2), t, font=f, fill=255, anchor='mm'); k = 10; m = im.resize((W // k, H // k), Image.BOX).resize((W, H), Image.NEAREST); im = Image.blend(im, m, .35); o = Image.new('RGB', (W, H), '#0b0908'); p = Image.new('RGB', (W, H), '#ffb02a'); s_ = Image.new('L', (W, H), 150); q = ImageDraw.Draw(s_); [q.ellipse((x + 1, y + 1, x + k - 1, y + k - 1), fill=255) for x in range(0, W, k) for y in range(0, H, k)]; from PIL import ImageChops; o.paste(p, (0, 0), ImageChops.multiply(im, s_)); o.save(n)
def przyst():
    im = Image.new('RGB', (512, 640), '#f4efe0'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 512, 190), fill='#c8322c'); d.text((256, 98), 'BUS', font=F('Bungee-Regular', 150), fill='#fff6e0', anchor='mm'); d.text((256, 290), 'Ciechocinek', font=F('Baloo2', 84), fill='#1c1a18', anchor='mm'); d.text((256, 400), 'za 1 minutę', font=F('Baloo2', 78), fill='#c8322c', anchor='mm'); [d.line((60, y, 452, y), fill='#b8b0a0', width=8) for y in (490, 530, 570)]; im.save('tex_n/przystanek.png')
def karton():
    im = Image.new('RGB', (1000, 640), '#b98a56'); d = ImageDraw.Draw(im); [d.line((x, 0, x, 640), fill='#b08150' if x % 24 else '#c0935f', width=3) for x in range(0, 1000, 12)]; d.text((500, 190), 'BANANY', font=F('Bungee-Regular', 150), fill='#5b7a2c', anchor='mm'); d.line((90, 215, 910, 165), fill='#1b1512', width=26); d.text((500, 430), 'HALINA', font=F('Caveat', 270, 700), fill='#1b1512', anchor='mm', stroke_width=10, stroke_fill='#1b1512'); im.save('tex_n/karton.png')
banknot(); etykieta(); led('tex_n/led.png', 'CIECHOCINEK', 1000, 220, 190); przyst(); karton()
