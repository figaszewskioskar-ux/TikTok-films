"""python montaz.py katalog_klatek wyjście.mp4 [szerokość] [klatki: a b wynik.png …]"""
from plan import PLAN, KON, KARTA, SL; nowy = stary = lambda t: t
import sys, os, json, glob, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
KL, WY = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; H = W * 16 // 9; S = W / 1080; FPS = 24; KON = float(os.environ.get('KON', KON)); OS = json.load(open('os.json')); rs = np.random.RandomState(1)
import re; CZ = {n: (a, b) for n, a, b in PLAN}
g = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, x)))
@lru_cache(64)
def F(r, w=800, f='Baloo2'):
    q = ImageFont.truetype(f'fonty/{f}.ttf', int(r * S)); 
    if f != 'Bungee-Regular': q.set_variation_by_axes([w])
    return q
@lru_cache(4)
def lista(n): return sorted(int(os.path.basename(p)[:5]) for p in glob.glob(f'{KL}/{n}/[0-9]*.png'))
@lru_cache(4)
def opis(n): return json.load(open(f'{KL}/{n}/opis.json')), Image.open(f'{KL}/{n}/tlo.png').convert('RGB')
@lru_cache(3)
def maska(w, h, l, t, r, b):
    f = 8; x = np.ones((h, w), 'f4'); k = (np.arange(f) + 1) / (f + 1)
    if not l: x[:, :f] *= k
    if not r: x[:, -f:] *= k[::-1]
    if not t: x[:f] *= k[:, None]
    if not b: x[-f:] *= k[::-1][:, None]
    return Image.fromarray((x * 255).astype('u1'))
@lru_cache(3)
def zloz(n, i):
    o, T = opis(n); im = T.copy()
    if o['box'] and lista(n):
        L = [q for q in lista(n) if q <= i] or lista(n)[:1]; c = Image.open(f'{KL}/{n}/{L[-1]:05d}.png').convert('RGB'); x0, y0, x1, y1 = o['box']; c = c.resize((x1 - x0, y1 - y0)) if c.size != (x1 - x0, y1 - y0) else c; im.paste(c, (x0, y0), maska(x1 - x0, y1 - y0, x0 == 0, y0 == 0, x1 == im.width, y1 == im.height))
    return im
def fraktal(w, h, sx, sy, zi, wyk=1.9):
    r = np.random.RandomState(zi); f = np.hypot(np.fft.fftfreq(w)[None] * w / sx, np.fft.fftfreq(h)[:, None] * h / sy); f[0, 0] = 1; n = np.fft.ifft2(np.fft.fft2(r.randn(h, w)) * f ** -wyk).real; return (n - n.mean()) / n.std()
def chmury(w=1600, h=1000):
    n = fraktal(w, h, 2.0, 5.0, 5) ; d = fraktal(w, h, 6, 14, 8, 1.5) * .35; g_ = n + d; al = np.clip((g_ - .05) / 1.1, 0, 1) ** .8; sw = np.clip((np.roll(g_, 26, 0) - g_) * 1.4 + .5, 0, 1)[..., None]; c = np.array([108, 92, 132.]) * (1 - sw) + np.array([255, 176, 138.]) * sw; return Image.fromarray(np.dstack([c, al * 235]).clip(0, 255).astype('u1'), 'RGBA')
CH = chmury()
@lru_cache(3)
def niebo(n):
    p = f'{KL}/{n}/niebo.png'
    if not os.path.exists(p): return None
    a = 255 - np.asarray(Image.open(p).convert('RGBA'))[..., 3].astype('f4')
    if (a > 128).mean() < .012: return None
    return a / 255
def dodaj_chmury(n, im, i):
    m = niebo(n)
    if m is None: return im
    w, h = im.size; T = np.asarray(opis(n)[1].resize((w, h))).astype('f4'); x = np.asarray(im).astype('f4'); rr = np.abs(x - T).max(-1); rr = np.asarray(Image.fromarray(rr.clip(0, 255).astype('u1')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.6))).astype('f4'); m = m if m.shape == (h, w) else np.asarray(Image.fromarray((m * 255).astype('u1')).resize((w, h))).astype('f4') / 255; m = m * np.clip(1 - (rr - 14) / 16, 0, 1); ys = np.nonzero(m.max(1) > .5)[0]; H0 = max(ys.max() + 1, h // 6) if len(ys) else h // 4
    q = CH.resize((int(w * 2.2), int(H0 * 1.25)), Image.BILINEAR, (0, 0, 1600, 760)); o = int((i / FPS * w * .016 + sum(map(ord, n)) * 97) % (w * 1.1)); q = np.asarray(q.crop((o, 0, o + w, H0))).astype('f4'); al = q[..., 3:] / 255 * m[:H0, :, None]; x[:H0] = x[:H0] * (1 - al) + q[..., :3] * al; return Image.fromarray(x.clip(0, 255).astype('u1'))
# szybkie najazdy na twarze: ujęcie -> [(czas, powiększenie)], środek kadru
_bu = next(w[0] for w in OS['napisy'] if w[2].startswith('Burżuj'))
_uw = next(w[0] for w in OS['napisy'] if w[2].startswith('uważaj'))
ZOOM = {'P12s': ([(_uw - .05, 1.5)], .30, .50), 'P25k': ([(CZ['P25k'][0] + .55, 1.42)], .86, .64), 'P01': ([(SL('01', 4) - .05, 1.22)], .47, .95), 'P09': ([(0, 1.30)], .5, .30), 'P06': ([(_bu - .04, 1.5)], .80, .42)}   # szybki najazd na Zdziśka przy „Burżujka”
yy, xx = np.mgrid[0:H, 0:W].astype('f4'); nx, ny = xx / W - .5, yy / H - .5; WIN = np.clip(1.10 - 1.05 * (nx ** 2 * 1.3 + ny ** 2 * 1.1), .55, 1)[..., None]
ZI = [rs.randn(H // 2 + 1, W // 2 + 1).astype('f4').repeat(2, 0).repeat(2, 1)[:H, :W, None] * 2.0 for _ in range(6)]
r1 = np.hypot((nx + .12) * 1.0, (ny + .03) * 16 / 9); r2 = np.hypot((nx - .12) * 1.0, (ny + .03) * 16 / 9); LOR = np.clip((.58 - np.minimum(r1, r2)) / .022, 0, 1)[..., None]; LOR2 = np.clip((np.minimum(r1, r2) - .46) / .14, 0, 1)[..., None]
def tx(d, x, y, t, f, k='#fff', o=6, a='mm', ok='#14100e'): d.text((x * S, y * S), t, font=f, fill=k, anchor=a, stroke_width=int(o * S), stroke_fill=ok)
KOL = dict(H='#ff9ec4', Z='#ffd95a', M='#8fe3b4', D='#8fe3b4', A='#ffb27a')
def grupy():
    G = []
    for a, b, z, i, w in OS['napisy']:
        q = G[-1] if G else None
        if q and q[4] == i and len(q[5]) < 3 and len(q[2]) + len(z) < 17 and not re.search(r'[.?!…:]$', q[2]) and a - q[1] < .5: q[1] = b; q[2] += ' ' + z; q[5].append(a)
        else: G.append([a, b, z, w, i, [a]])
    for q in G: q.append(q[1])   # prawdziwy koniec wypowiedzi
    for q, r in zip(G, G[1:]): q[1] = min(max(q[1] + .25, q[0] + .3), r[0]) if r[0] - q[1] < .6 else q[1] + .3
    G[-1][1] += .35; return G
GR = grupy()
def napisy(im, t, Y=1440, od=0, szer=860, cx=540):
    """duże napisy po 1–3 słowa; wypowiadane słowo podświetlone kolorem postaci"""
    for a, b, z, w, i, c_, kon in GR:
        if a <= t < b and not (a < od - .02 and kon < od + .22):   # po cięciu nie zostaje napis z poprzedniego ujęcia
            d = ImageDraw.Draw(im); k = .84 + .16 * g((t - a) / .08); r = 104
            while F(int(r * k)).getlength(z) > szer * S: r -= 4
            f = F(int(r * k)); L = f.getlength(z); x = cx * S - L / 2; akt = sum(t >= q for q in c_) - 1
            for j, c in enumerate(z.split(' ')):
                l = f.getlength(c); zle = '*' in c; kol = '#ff4b3e' if zle else KOL[w]
                if j == akt: u = g((t - c_[j]) / .07); p = (14 + 4 * (1 - u)) * S; d.rounded_rectangle((x - p, (Y - r * .50) * S - p * .2, x + l + p, (Y + r * .46) * S + p * .2), int(22 * S), fill=kol, outline='#17110f', width=int(6 * S)); d.text((x, Y * S), c, font=f, fill='#fff' if zle else '#17110f', anchor='lm')
                else: d.text((x, Y * S), c, font=f, fill='#ffffff', anchor='lm', stroke_width=int(10 * S), stroke_fill='#17110f')
                x += f.getlength(c + ' ')
            return
PLAK = dict(P03s=('ZASIĘG', '3 osiedla, bez anteny'), P21s=('KOMPLET', '3 dzieci, 2 etaty, meble'), P05s=('PUDEŁKO', '10 osób, 1 koc'), P06t=('SOŁTYS', '1 osoba, całe pudełko'), P08s=('CENTRALNE', 'ogrzewanie z główki'), P10s=('OBIAD', 'danie: zapach'), P11s=('POST', 'sąsiad zamknął okno'), P12s=('ROSÓŁ', 'niedzielny, niewidzialny'), P14s=('DO SZKOŁY', 'i do domu też pod górę'), P16s=('NOGI', 'dziś ma je brat'), P17s=('ZIMA', 'słowo dojdzie w maju'), P23s=('WŁAMANIE', 'na plus: jeden koc'))
def plakietka(im, t, n, a):
    """podpis przebitki: tabliczka wpada z boku i lekko się kołysze"""
    u = t - a - .10
    if n not in PLAK or u < 0: return
    gl, po = PLAK[n]
    if n == 'P08s':   # „zużyta” dopiero po okrzyku Haliny, a ogrzewanie przy słowach o główce
        q_ = next(w[0] for w in OS['napisy'] if w[2].startswith('Ojciec')) - a - .10
        if u < q_: gl, po = 'ZAPAŁKA', 'zużyta, stan dobry'
        else: u -= q_
    w, h = int(780 * S), int(250 * S); p = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p); z = lambda q: tuple(int(v * S) for v in q); f1, f2 = F(92, 400, 'Bungee-Regular'), F(58, 700); l = max(f1.getlength(gl), f2.getlength(po)) / S / 2 + 44
    d.rounded_rectangle(z((390 - l, 20, 390 + l, 228)), int(18 * S), fill='#f2e3bf', outline='#3a2416', width=int(7 * S)); [d.ellipse(z((390 + q * (l - 24) - 7, 36, 390 + q * (l - 24) + 7, 50)), fill='#3a2416') for q in (-1, 1)]; d.text((390 * S, 92 * S), gl, font=f1, fill='#b3261c', anchor='mm'); d.text((390 * S, 182 * S), po, font=f2, fill='#3a2416', anchor='mm')
    k = g(u / .16); r = -3 + 9 * math.exp(-u * 7) * math.cos(u * 22); p = p.rotate(r, Image.BICUBIC); im.paste(p, (int((540 - 390 - 900 * (1 - k)) * S), int((720 if n == 'P21s' else 185) * S)), p)
def nakl(im, t):
    d = ImageDraw.Draw(im); cl = f'21:0{8 if t < 48 else 9}:{int(t * 1.0) % 60:02d}'
    d.ellipse((250 * S, 1212 * S, 274 * S, 1236 * S), fill='#ff3b30' if t % 1 < .6 else '#5a1410')
    tx(d, 290, 1224, 'MONITORING', F(38, 700), '#f4eee0', 3, 'lm'); tx(d, 830, 1224, cl, F(38, 700), '#f4eee0', 3, 'rm')
    for x, y, a, b in ((540, 900, 0, 0),): [d.line([(q * S) for q in l], fill=(255, 255, 255), width=max(1, int(3 * S))) for l in ((500, 930, 528, 930), (552, 930, 580, 930), (540, 890, 540, 918), (540, 942, 540, 970))]
HK = [(w[0], w[1], w[2].upper()) for w in OS['napisy'] if w[3] == '00']
def hak(im, t):
    """krzyk jako wielki napis: najpierw W PUDEŁKU, potem PO ZAPAŁKACH; wpada z uderzeniem i trzęsie się"""
    b = HK[2][0] - .03; a, z, kol = (0., ('W', 'PUDEŁKU'), '#ffd95a') if t < b else (b, ('PO', 'ZAPAŁKACH!'), '#ff5a48'); u = t - a; d = ImageDraw.Draw(im); q = F(200, 400, 'Bungee-Regular'); r = min(210, 200 * 800 * S / q.getlength(z[1])); k = 1 + .13 * math.exp(-u * 16) * (a > 0) + .015 * math.sin(t * 50); dx, dy = 7 * math.sin(t * 71), 6 * math.cos(t * 63)
    tx(d, 540 + dx, 262 + dy, z[0], F(int(150 * k), 400, 'Bungee-Regular'), '#ffffff', 15); tx(d, 540 + dx, 425 + dy, z[1], F(int(r * k), 400, 'Bungee-Regular'), kol, 17)
def tytul(im, t, a):
    """tytuł tylko jako nakładka na akcję (pierwsze ~2,6 s ujęcia)"""
    tn = nowy(t) - nowy(a); u = tn; d = ImageDraw.Draw(im, 'RGBA'); k = g(u / .16) * (1 - g((u - .98) / .14)); z = lambda q: tuple(int(v * S) for v in q)
    if k < .02: return
    d.rounded_rectangle(z((540 - 455 * k, 322, 540 + 455 * k, 446)), int(26 * S), fill=(20, 16, 14, 235), outline='#ffd95a', width=int(6 * S))
    if k > .85: q = F(76, 400, 'Bungee-Regular'); w1, w2 = q.getlength('MONITORING '), q.getlength('24/7'); x = W / 2 - (w1 + w2) / 2; d.text((x, 384 * S), 'MONITORING ', font=q, fill='#fff7e6', anchor='lm'); d.text((x + w1, 384 * S), '24/7', font=q, fill='#ff5a48', anchor='lm')
    if u > .12 and k > .5: j = g((u - .12) / .12) * k; d.rounded_rectangle(z((540 - 330 * j, 462, 540 + 330 * j, 540)), int(39 * S), fill='#ffd95a'); j > .9 and d.text((540 * S, 503 * S), 'Stara gwardia pamięta', font=F(56, 700), fill='#241a12', anchor='mm')
def pytanie(im, t, a):
    d = ImageDraw.Draw(im, 'RGBA'); u = t - a; z = lambda q: tuple(int(v * S) for v in q); k = g(u / .18); d.rounded_rectangle(z((60, 350 + 20 * (1 - k), 1020, 640 + 20 * (1 - k))), int(34 * S), fill=(24, 18, 15, 235), outline='#ffd95a', width=int(6 * S)); tx(d, 540, 445, 'Pudełko czy zapałka?', F(90), '#ffd95a', 0); u > .35 and tx(d, 540, 560, 'Jak TY spałeś? Pisz w komentarzu', F(56, 700), '#fff', 0)
    if u > 1.5: k = g((u - 1.5) / .2); d.rounded_rectangle(z((540 - 400 * k, 1390, 540 + 400 * k, 1480)), int(44 * S), fill='#ff9ec4'); k > .9 and d.text((540 * S, 1437 * S), 'Kogo mamy obserwować?', font=F(58, 700), fill='#241a12', anchor='mm')
    if u > .8: k = g((u - .8) / .2); d.rounded_rectangle(z((540 - 420 * k, 1210, 540 + 420 * k, 1360)), int(38 * S), fill='#e3342b', outline='#fff', width=int(5 * S)); k > .9 and (tx(d, 540, 1260, 'OBSERWUJ', F(76), '#fff', 0), tx(d, 540, 1327, 'cz. 2: Rower', F(52, 700), '#ffe9a8', 0))
AV = Image.open('../reklama3d/img/avatar.png').convert('RGB')
@lru_cache(1)
def _oczy():
    """awatar rozłożony na warstwy: białka bez tęczówek, sama tęczówka i maska oczu"""
    a = np.asarray(AV.resize((1240, 1240), Image.LANCZOS)).astype('f4'); yy, xx = np.mgrid[0:1240, 0:1240].astype('f4'); b = a.copy(); T = []
    for cx, cy, ix in ((356, 622, 402), (886, 622, 838)):
        w = np.clip((114 - np.hypot(xx - ix, yy - 720)) / 8, 0, 1)[..., None]; K = [(lambda r: (ix + 116 * math.cos(r), 720 + 116 * math.sin(r)))(2 * math.pi * k / 90) for k in range(90)]; L = np.array([np.median(a[int(y) - 3:int(y) + 4, int(x) - 3:int(x) + 4].reshape(-1, 3), 0) for x, y in K])
        L = np.stack([np.median(np.roll(L, q, 0), 0) if 0 else np.roll(L, q, 0) for q in range(-6, 7)]); L = np.median(L, 0); s = np.zeros_like(a[..., 0]); kol = np.zeros_like(a)   # wypełnienie z brzegu: żyłki pominięte
        y1, x1 = 720 - 122, ix - 122; Y, X = yy[y1:y1 + 244, x1:x1 + 244], xx[y1:y1 + 244, x1:x1 + 244]; ws = [1 / ((X - x) ** 2 + (Y - y) ** 2 + 60) for x, y in K]; kol[y1:y1 + 244, x1:x1 + 244] = sum(v[..., None] * l for v, l in zip(ws, L)) / sum(ws)[..., None]; b = b * (1 - w) + kol * w
        y0, x0 = 720 - 112, ix - 112; c = a[y0:y0 + 224, x0:x0 + 224]; rr = np.hypot(*np.mgrid[-112:112, -112:112]); T.append(Image.fromarray(np.dstack([c, np.clip(100.5 - rr, 0, 1) * 255]).clip(0, 255).astype('u1'), 'RGBA'))
    return Image.fromarray(b.clip(0, 255).astype('u1')), T
def oczy(u):
    """oczy na planszy żyją do ostatniej klatki: zerkają na boki i na cenę, mrugają"""
    b, T = _oczy(); im = b.copy(); K = [(0, 0, 0), (.45, 95, -95), (.95, -105, -70), (1.45, 0, 62), (2.05, 100, -20), (2.45, -100, -20), (2.85, 0, 20)]; dx = dy = 0.
    for q, x, y in K:
        e = g((u - q) / .13) if u > q else 0; dx += (x - dx) * e; dy += (y - dy) * e
    dx += 3 * math.sin(u * 23); dy += 3 * math.sin(u * 19 + 1); yy, xx = np.mgrid[0:1240, 0:1240].astype('f4')
    for (cx, ix), t_, s in zip(((356, 402), (886, 838)), T, (1, -1)):
        w = Image.new('RGBA', im.size, (0, 0, 0, 0)); px, py = ix + dx - (ix - cx) * min(1, abs(dx) / 90), 720 + dy; w = t_.transform(im.size, Image.AFFINE, (1, 0, -(px - 112), 0, 1, -(py - 112)), Image.BICUBIC)
        d = np.hypot((xx - cx) / 214, (yy - 622) / 266); al = np.asarray(w.getchannel('A')).astype('f4') * np.clip((1 - d) * 60, 0, 1); w.putalpha(Image.fromarray(al.astype('u1'))); im.paste(w, (0, 0), w)
    z = max([0] + [1 - abs(u - q) / .11 for q in (.85, 1.95, 2.15, 3.02)])   # mrugnięcia
    if z > 0:
        z = min(1, 1.35 * z); a = np.asarray(im).astype('f4'); ex = np.where(xx < 621, xx - 356, xx - 886) / 217; luk = np.sqrt(np.clip(1 - ex ** 2, 0, 1)); lid = 622 - 274 * luk + 400 * z * luk; dol = 622 + 274 * luk - 148 * z * luk; M = np.clip((lid - yy) / 4, 0, 1) + np.clip((yy - dol) / 4, 0, 1); im = Image.fromarray((a * (1 - np.clip(M, 0, 1)[..., None])).astype('u1'))
    return im
def karta(t, a):
    u = t - a; im = Image.new('RGB', (W, H), '#000000'); d = ImageDraw.Draw(im, 'RGBA'); z = lambda q: tuple(int(v * S) for v in q)
    q = oczy(u).resize((int(620 * S),) * 2, Image.LANCZOS); m = np.array(q).astype('f4'); r = np.hypot(*np.mgrid[-1:1:q.size[0] * 1j, -1:1:q.size[0] * 1j]); m *= np.clip((1 - r) / .25, 0, 1)[..., None]; im.paste(Image.fromarray(m.astype('u1')), z((230, 300)))
    k = g(u / .25); tx(d, 540, 1000 + 40 * (1 - k), 'WARSZTAT GROZY', F(92, 400, 'Bungee-Regular'), '#fff7e6', 0); u > .3 and tx(d, 540, 1115, 'protokolocaleni.online', F(74, 700), '#ffd95a', 0)
    if u > .6: k = g((u - .6) / .2); d.rounded_rectangle(z((540 - 210 * k, 1185, 540 + 210 * k, 1305)), int(60 * S), fill='#e3342b'); k > .9 and tx(d, 540, 1250, '49,50 zł', F(84), '#fff', 0)
    if u > 1.0: tx(d, 540, 1385, 'możesz zaproponować własną cenę,', F(56, 600), '#f4eee0', 0); tx(d, 540, 1452, 'zaakceptujemy albo nie', F(56, 600), '#f4eee0', 0)
    return im
KR = np.clip(1.25 - 1.9 * (np.abs(nx * 2) ** 5 * .55 + np.abs(ny * 2) ** 6 * .55) - .55 * (nx ** 2 + ny ** 2), 0, 1)[..., None]
def sepia(x, i):
    """stary film: brąz, drżenie jasności, rysy, zaokrąglone rogi"""
    x = np.clip(x * 1.14, 0, 255); r = np.random.RandomState(i // 2); L = (x @ np.array([.34, .54, .12], 'f4'))[..., None] / 255; L = np.clip((L - .5) * 1.12 + .54, 0, 1) ** .92; s = L * np.array([255, 226, 178], 'f4') + (1 - L) * np.array([26, 15, 8], 'f4'); s = s * .84 + x * .16; s = s * (1 + .035 * r.randn()) * KR
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(r.randint(0, 3)): a = r.randint(0, W); d.line([(a, 0), (a + r.randint(-6, 7) * S, H)], fill=int(r.randint(40, 95)), width=max(1, int(1.5 * S)))
    for _ in range(r.randint(1, 6)): a, b, q = r.randint(0, W), r.randint(0, H), r.randint(1, 5) * S; d.ellipse((a, b, a + q * 1.4, b + q), fill=int(r.randint(60, 150)))
    return s + np.asarray(im).astype('f4')[..., None] * .6
SN = np.random.RandomState(8).rand(260, 5)
def snieg(x, t):
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    for a, b, c, e, f in SN: q = .35 + c; X = ((a * 1.5 - t * (.55 + .5 * c) + .02 * math.sin(t * 4 + f * 6)) % 1.5 - .25) * W; Y = ((b + t * (.42 + .5 * c)) % 1.1 - .05) * H; z = (2 + 7 * c ** 3) * S; d.line([(X, Y), (X + 9 * q * S, Y - 9 * q * S)], fill=int(90 + 150 * e), width=max(1, int(z)))
    return x + (np.array([252, 240, 214], 'f4') - x) * (np.asarray(im.filter(ImageFilter.GaussianBlur(1.1 * S))).astype('f4')[..., None] / 255 * .85)
def odsun(im, q=.15):
    """szerszy kadr zapałki: obraz mniejszy i w lewo; dołożona podłoga i tak ginie w ciemnych rogach starego filmu"""
    x = np.asarray(im.convert('RGB')).astype('f4'); h, w = x.shape[:2]; d = int(w * q); g_, v = int(h * q * .5), int(h * q) - int(h * q * .5); k = x[:, -6:].mean(1); z = (k[:, 0] > 2. * k[:, 1:].max(1)) & (k[:, 0] > 40); z = np.convolve(z, np.ones(61), 'same') > 0; n_ = np.arange(h)
    for c in range(3): k[:, c] = np.interp(n_, n_[~z], k[~z, c])
    k = np.stack([np.convolve(np.pad(k[:, c], 12, 'edge'), np.ones(25) / 25, 'valid') for c in range(3)], 1); x = np.concatenate([x, np.repeat(k[:, None], d, 1)], 1); return Image.fromarray(np.pad(x, ((g_, v), (0, 0), (0, 0)), 'reflect').clip(0, 255).astype('u1'))
def klatka(i):
    tn = i / FPS; t = stary(tn); n = next((k for k, (a, b) in CZ.items() if a <= t + 1e-6 < b), 'S49')
    if n == 'S49': return karta(t, KON - KARTA)
    a, b = CZ[n]; im = dodaj_chmury(n, zloz(n, i), i); o = opis(n)[0]['op']; r = o.get('ruch', (1, 1.04)); u = (t - a) / (b - a); k = r[0] + (r[1] - r[0]) * (u if len(r) < 3 else g(u)); lo = o.get('lornetka'); kx = .010 * math.sin(t * 1.7) + .006 * math.sin(t * 4.1) if lo else .0015 * math.sin(t * 1.3); ky = .008 * math.sin(t * 2.3 + 1) + .004 * math.sin(t * 5.2) if lo else .0012 * math.sin(t * 1.7); k = k * (1.05 if lo else 1.006)
    zx, zy = .5, None
    if n in ZOOM:
        L, zx, zy = ZOOM[n]; p = 1.; c = 1.
        for q, v in L:
            if t >= q: e = (t - q); c = p + (v - p) * (1 + .10 * math.exp(-e * 14) * math.cos(e * 40)) * g(e / .09); p = v
        k *= max(1, c); f_ = min(1, (c - 1) / .25) if max(v for _, v in L) > 1 else 0; zx = .5 + (zx - .5) * f_; zy = .46 + (zy - .46) * f_
    if o.get('uderz'): e = t - o['uderz']; q = math.exp(-e * 11) if e >= 0 else 0; k *= 1 + .07 * q; kx += .012 * q * math.sin(e * 90); ky += .010 * q * math.cos(e * 77)
    k = max(k, 1 + 2 * max(abs(kx), abs(ky))); w, h = im.size; cw, ch = w / k, h / k; cx, cy = w * (zx + kx), h * ((zy if zy is not None else (.46 if not lo else .5)) + ky); x0 = min(max(0, cx - cw / 2), w - cw); y0 = min(max(0, cy - ch / 2), h - ch); im = im.resize((W, H), Image.LANCZOS, (x0, y0, x0 + cw, y0 + ch))
    if w < W: im = im.filter(ImageFilter.UnsharpMask(1.6 * S, 55, 2))
    if o.get('para'): d = Image.new('L', (W // 4, H // 4), 0); q = ImageDraw.Draw(d); [(lambda f: q.ellipse(((.80 - .06 * f + .02 * math.sin(f * 7 + j)) * W / 4 - 6 - 26 * f, (.42 - .30 * f) * H / 4 - 6 - 26 * f, (.80 - .06 * f + .02 * math.sin(f * 7 + j)) * W / 4 + 6 + 26 * f, (.42 - .30 * f) * H / 4 + 6 + 26 * f), fill=int(120 * (1 - f) * min(1, f * 6))))(((t * .55 + j / 9) % 1)) for j in range(9)]; d = d.filter(ImageFilter.GaussianBlur(9 * S * 1.5)).resize((W, H)); im.paste((255, 246, 236), (0, 0, W, H), d)
    x = np.asarray(im).astype('f4'); bl = np.asarray(Image.fromarray(np.clip((x - 190) * 3, 0, 255).astype('u1')).resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(7 * S)).resize((W, H))).astype('f4'); x = x + bl * .16; x = (x - 128) * 1.05 + 128; m = x.mean(-1, keepdims=True); x = (m + (x - m) * 1.05) * np.array([.985, 1., 1.02], 'f4'); x = x * WIN
    if o.get('sepia'): 
        cz = None
        if n in ('P06s', 'P08s'): cz = np.clip((x[..., :1] - 1.9 * x[..., 1:].max(-1, keepdims=True) - 12) / 30, 0, 1); x0_ = np.clip(x * 1.15, 0, 255); x = np.clip(x * 1.35, 0, 255)   # sama główka zapałki zostaje czerwona
        if n in ('P06s', 'P08s'): cz = cz * np.clip((nx - (.06 if n == 'P06s' else .10)) / .06, 0, 1)[..., None]
        if n == 'P17s': cz = np.clip((x[..., 2:] - x[..., :1] - 62) / 30, 0, 1); x0_ = np.clip(x * 1.12, 0, 255)   # zamarznięte słowo zostaje niebieskie
        x = sepia(x, i)
        if cz is not None: x = x * (1 - cz) + (x0_ * .9 + x * .1) * cz
    if o.get('snieg'): x = snieg(x, t)
    if lo: x = x * LOR * (1 - .45 * LOR2)
    x += ZI[i % 6]; im = Image.fromarray(np.clip(x, 0, 255).astype('u1'))
    if lo: nakl(im, t)
    if o.get('gwiazdki'):
        d = ImageDraw.Draw(im)
        for j in range(5): q = t * 5 + j * 1.257; px, py = 540 + 250 * math.cos(q), 330 + 55 * math.sin(q); R = 30 if math.sin(q) > 0 else 21; d.polygon([((px + R * (1 if v % 2 == 0 else .45) * math.sin(v * math.pi / 5 + q)) * S, (py - R * (1 if v % 2 == 0 else .45) * math.cos(v * math.pi / 5 + q)) * S) for v in range(10)], fill='#ffd95a', outline='#7a4a10')
    if o.get('dzwon') and (t - 85.3) % .62 < .42 and t > 85.3:
        d = ImageDraw.Draw(im); [d.arc([v * S for v in (540 - R, 800 - R, 540 + R, 800 + R)], a_, a_ + 50, fill='#ffd95a', width=int(9 * S)) for R in (330 + 12 * math.sin(t * 60), 400 + 12 * math.sin(t * 60)) for a_ in (-25, 155)]
    plakietka(im, t, n, a)
    if n == 'P05': hak(im, t); return im
    if n == 'P06': (tytul(im, t, CZ['P06'][0]), napisy(im, t, od=a))
    elif o.get('plansza') == 'pytanie': (pytanie(im, t, a), napisy(im, t, od=a))
    elif n == 'P18': pass   # przekleństwo jest z lodu, napis byłby podwójny
    else: napisy(im, t, 1125 if n in ('P05s', 'P06t') else 1540 if n in ('P17s', 'P16s', 'P19') else 930 if n == 'P25k' else 1440, a, 590 if n == 'P25k' else 860, 350 if n == 'P25k' else 540)   # napis „ZAPAŁKI” ma zostać czytelny
    return im
if __name__ == '__main__':
    if len(sys.argv) > 4:
        for q in sys.argv[4:]: a, p = q.split('='); klatka(int(float(a) * FPS)).save(p)
        sys.exit()
    from multiprocessing import Pool; N = int(KON * FPS); n = min(4, os.cpu_count())
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'dzwiek.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18' if W > 800 else '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', WY], stdin=subprocess.PIPE)
    def f(i): return klatka(i).tobytes()
    with Pool(n) as p:
        for x in p.imap(f, range(N), 24): ff.stdin.write(x)
    ff.stdin.close(); ff.wait(); print('film', WY)
