"""Rysowane tekstury (własne): tkaniny, firanka, tapeta, dywan, ceratka, zeszyt, tynk itd."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import random, math, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex/'); F = lambda s, n='DejaVuSans-Bold': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/{n}.ttf', s)
def kwiat(d, x, y, r, k, sr, n=5, a=0):
    for i in range(n): q = a + i * 2 * math.pi / n; cx, cy = x + math.cos(q) * r * .62, y + math.sin(q) * r * .62; d.ellipse((cx - r * .48, cy - r * .48, cx + r * .48, cy + r * .48), fill=k)
    d.ellipse((x - r * .3, y - r * .3, x + r * .3, y + r * .3), fill=sr)
def lisc(d, x, y, r, a, k): P = [(x + math.cos(a) * r * t + math.cos(a + 1.57) * r * .28 * math.sin(math.pi * t) * z, y + math.sin(a) * r * t + math.sin(a + 1.57) * r * .28 * math.sin(math.pi * t) * z) for z, ts in ((1, range(11)), (-1, range(10, -1, -1))) for t in (q / 10 for q in ts)]; d.polygon(P, fill=k)
def kwiecisty(n, tlo, kwiaty, liscie, N=1024, ile=46, r=(38, 78), s=3):
    random.seed(s); im = Image.new('RGB', (N, N), tlo); d = ImageDraw.Draw(im); pts = []
    for _ in range(4000):
        x, y, q = random.random() * N, random.random() * N, random.uniform(*r)
        if all(min(abs(x - a), N - abs(x - a)) ** 2 + min(abs(y - b), N - abs(y - b)) ** 2 > (q + c) ** 2 * .8 for a, b, c in pts): pts.append((x, y, q))
        if len(pts) >= ile: break
    for _ in range(160): x, y = random.random() * N, random.random() * N; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=random.choice(kwiaty)[1])
    for x, y, q in pts:
        a0 = random.random() * 6; k = random.choice(kwiaty); la = [(a0 + i * 2.1, random.choice(liscie)) for i in range(3)]
        for dx in (-N, 0, N):
            for dy in (-N, 0, N):
                for a, l in la: lisc(d, x + dx, y + dy, q * 1.5, a, l)
                kwiat(d, x + dx, y + dy, q, k[0], k[1], a=a0); kwiat(d, x + dx, y + dy, q * .55, k[2], k[1], a=a0 + .6)
    im.filter(ImageFilter.GaussianBlur(.8)).save(T + n)
kwiecisty('podomka.png', '#33549b', [('#e9577f', '#ffd35a', '#f58fab'), ('#f4efe2', '#f0a93a', '#e2dac6'), ('#f29a3f', '#7a2f1c', '#ffc070')], ['#3f8f6c', '#5fae7f'])
kwiecisty('mama_blu.png', '#8a3c5a', [('#d98fa8', '#f3e0a8', '#e8b3c4'), ('#b8587a', '#f0c890', '#cf7f9b')], ['#5a2740'], ile=60, r=(24, 44), s=8)
kwiecisty('poduszka.png', '#ead7b4', [('#c4564a', '#f3d27a', '#dd8073'), ('#6f8f9e', '#f3e7c0', '#9ab4bf')], ['#8a9a62'], ile=30, r=(40, 70), s=5)
kwiecisty('ceratka.png', '#f3ecd6', [('#d8433c', '#ffe08a', '#ee7a6a'), ('#e8a63a', '#9a3a1f', '#f6cb7a')], ['#5c9a58', '#86b86a'], ile=26, r=(40, 66), s=11)
def tapeta():
    N = 1024; im = Image.new('RGB', (N, N), '#d8c39a'); d = ImageDraw.Draw(im)
    for i in range(8): x = i * 128; d.rectangle((x, 0, x + 63, N), fill='#d2bb8f'); d.line((x, 0, x, N), fill='#c3a877', width=3); d.line((x + 63, 0, x + 63, N), fill='#c3a877', width=3)
    for i in range(4):
        for j in range(4):
            x, y = i * 256 + 160 + (j % 2) * 0, j * 256 + 128 + (i % 2) * 128
            for yy in (y, y - N): 
                for q in range(6): lisc(d, x, yy, 60, q * math.pi / 3, '#b98f5c')
                kwiat(d, x, yy, 30, '#a8683f', '#e3c98f', 6)
    im.filter(ImageFilter.GaussianBlur(1)).save(T + 'tapeta.png')
def firanka():
    N = 1024; im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im)
    for i in range(0, N, 8): d.line((i, 0, i, N), fill=120, width=2); d.line((0, i, N, i), fill=120, width=2)
    for i in range(4):
        for j in range(3): x, y = i * 256 + 128 * (j % 2) + 64, j * 300 + 120; [kwiat(d, x + dx, y, 74, 235, 150, 6) for dx in (0, -N)]; [lisc(d, x + dx, y, 120, q, 225) for dx in (0, -N) for q in (.5, 2.6, 4.7)]
    for i in range(16): x = i * 64 + 32; d.ellipse((x - 34, N - 78, x + 34, N - 8), fill=245); d.ellipse((x - 14, N - 56, x + 14, N - 30), fill=70)
    d.rectangle((0, N - 90, N, N - 50), fill=245); im = im.filter(ImageFilter.GaussianBlur(.7)); o = Image.new('RGBA', (N, N), (244, 240, 230, 0)); o.putalpha(im); o.save(T + 'firanka.png')
def dywan():
    W, H = 1400, 1000; im = Image.new('RGB', (W, H), '#7a1f24'); d = ImageDraw.Draw(im)
    for i, k in enumerate(('#d9b26a', '#2a2f52', '#d9b26a', '#7a1f24', '#e6d3a4', '#7a1f24')): q = 16 + i * 26; d.rectangle((q, q, W - q, H - q), outline=k, width=20)
    for i in range(18): x = 110 + i * 69.5; [kwiat(d, x, y, 22, '#e6d3a4', '#7a1f24', 6) for y in (92, H - 92)]
    for i in range(12): y = 140 + i * 65.5; [kwiat(d, x, y, 22, '#e6d3a4', '#7a1f24', 6) for x in (92, W - 92)]
    for r, k in ((330, '#d9b26a'), (310, '#2a2f52'), (240, '#e6d3a4'), (222, '#8f2a2c'), (120, '#d9b26a'), (100, '#2a2f52')): d.polygon([(W / 2 + math.cos(q * math.pi / 16) * r * (1.35 if q % 2 else 1.5), H / 2 + math.sin(q * math.pi / 16) * r * (.9 if q % 2 else 1.04)) for q in range(32)], fill=k)
    for q in range(12): a = q * math.pi / 6; kwiat(d, W / 2 + math.cos(a) * 240, H / 2 + math.sin(a) * 170, 30, '#d9b26a', '#7a1f24', 6)
    kwiat(d, W / 2, H / 2, 60, '#e6d3a4', '#7a1f24', 8); im.save(T + 'dywan.png')
def koszulka(szer=2048, wys=1024):
    """maska podkoszulka: u = kąt wokół tułowia (0..1, 0 = +X, .75 = przód), v = wysokość od góry"""
    im = Image.new('L', (szer, wys), 0); px = im.load()
    for x in range(szer):
        a = (x / szer * 2 * math.pi); s, c = math.sin(a), math.cos(a); przod = s < 0; ax = abs(c)
        # ax: 0 = środek przodu/pleców, 1 = bok; granica góry koszulki
        y = .33 if ax < .16 else .33 - .19 * ((ax - .16) / .30) ** 1.4 if ax < .46 else .08 if ax < .66 else .08 + .42 * min(1, (ax - .66) / .30) ** .55
        if not przod and ax < .46: y -= .12 * (1 - ax / .46)
        for j in range(int(y * wys), wys): px[x, j] = 255
    a = im.filter(ImageFilter.GaussianBlur(4)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.2)); kr = a.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(9)); o = Image.new('RGB', (szer, wys), '#ece7da'); d = ImageDraw.Draw(o)
    for x in range(0, szer, 10): d.line((x, 0, x, wys), fill='#dcd6c6', width=3)
    o.paste(Image.new('RGB', (szer, wys), '#cfc8b6'), (0, 0), Image.eval(kr, lambda v: 255 - v)); d.ellipse((1500, 760, 1560, 840), fill='#d8bf8c'); d.ellipse((1548, 820, 1572, 852), fill='#d8bf8c'); o = o.convert('RGBA'); o.putalpha(a); o.save(T + 'podkoszulek.png')
tapeta(); firanka(); dywan(); koszulka()

def napis(n, W, H, tlo, linie, ramka=None):
    im = Image.new('RGB', (W, H), tlo); d = ImageDraw.Draw(im)
    if ramka: d.rectangle((8, 8, W - 9, H - 9), outline=ramka, width=8)
    for (x, y), t, r, k in linie: d.text((x, y), t, font=F(r, 'DejaVuSans-Bold'), fill=k, anchor='mm')
    im.save(T + n)
napis('kiosk.png', 1024, 200, '#1f5f9a', [((512, 100), 'KIOSK', 150, '#fff3c8')], '#fff3c8')
napis('numer.png', 256, 256, '#2456a0', [((128, 128), '7', 190, '#ffffff')], '#ffffff')
napis('ogloszenie.png', 400, 560, '#f3efe2', [((200, 90), 'UWAGA', 70, '#b3261e'), ((200, 200), 'NIE KARMIĆ', 44, '#222222'), ((200, 260), 'GOŁĘBI', 44, '#222222'), ((200, 420), 'Administracja', 34, '#444444')])
def domofon():
    im = Image.new('RGB', (600, 900), '#8f959b'); d = ImageDraw.Draw(im)
    for i in range(0, 900, 3): d.line((0, i, 600, i), fill=random.choice(['#8a9096', '#949aa0', '#8f959b']))
    for i in range(9): d.rounded_rectangle((110, 50 + i * 22, 490, 60 + i * 22), 5, fill='#23262a')
    for i in range(10):
        y = 290 + (i % 5) * 116; x = 40 + (i // 5) * 290; d.rounded_rectangle((x, y, x + 180, y + 84), 8, fill='#f4efdc', outline='#5a5f64', width=4); d.text((x + 90, y + 42), str(i + 1), font=F(52), fill='#2a2a2a', anchor='mm')
    im.save(T + 'domofon.png')
domofon()
def gazety():
    im = Image.new('RGB', (1024, 512), '#d8d2c2'); d = ImageDraw.Draw(im); random.seed(3)
    for i in range(8):
        for j in range(3): x, y = 10 + i * 127, 8 + j * 168; k = random.choice(['#d8433c', '#e8a63a', '#3f7fb0', '#f3efe2', '#5c9a58', '#b8587a']); d.rectangle((x, y, x + 116, y + 156), fill=k); d.rectangle((x + 8, y + 10, x + 108, y + 40), fill='#fff6d8'); d.ellipse((x + 26, y + 54, x + 90, y + 118), fill='#e8b394'); [d.rectangle((x + 10, y + 126 + q * 9, x + 104, y + 130 + q * 9), fill='#333333') for q in range(3)]
    im.save(T + 'gazety.png')
gazety()
