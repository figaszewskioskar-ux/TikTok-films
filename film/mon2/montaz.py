"""python montaz.py katalog_klatek wyjście.mp4 [szerokość] [klatki: a b wynik.png …]"""
from pauzy import nowy, stary, RAZEM
import sys, os, json, glob, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
KL, WY = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; H = W * 16 // 9; S = W / 1080; FPS = 24; KON = 105.3 + RAZEM; OS = json.load(open('os.json')); rs = np.random.RandomState(1)
ST = [(int(f'{i:02d}'), 0) for i in ()]; ex = open('ujecia.py').read(); import re
CZ = {m[0]: (float(m[1]), float(m[2])) for m in re.findall(r"(?:uj|dwa|solo)\('(R\d\d)', ([\d.]+), ([\d.]+)", ex)}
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
    q = CH.resize((int(w * 2.2), int(H0 * 1.25)), Image.BILINEAR, (0, 0, 1600, 760)); o = int((i / FPS * w * .016 + int(n[1:]) * 97) % (w * 1.1)); q = np.asarray(q.crop((o, 0, o + w, H0))).astype('f4'); al = q[..., 3:] / 255 * m[:H0, :, None]; x[:H0] = x[:H0] * (1 - al) + q[..., :3] * al; return Image.fromarray(x.clip(0, 255).astype('u1'))
# szybkie najazdy na twarze: ujęcie -> [(czas, powiększenie)], środek kadru
ZOOM = {'R01': ([(1.72, 1.35)], .5, .52), 'R02': ([(3.35, 1.45)], .72, .42), 'R03': ([(7.95, 1.35)], .5, .40), 'R05': ([(11.6, 1.4)], .5, .40), 'R06': ([(14.0, 1.35)], .5, .40), 'R08': ([(18.45, 1.4)], .72, .42), 'R12': ([(29.45, 1.5)], .30, .42), 'R13': ([(32.6, 1.35)], .5, .40), 'R14': ([(35.0, 1.35)], .5, .40), 'R15': ([(37.35, 1.3)], .5, .40), 'R16': ([(41.0, 1.35)], .72, .42), 'R20': ([(52.2, 1.4)], .30, .42), 'R22': ([(57.3, 1.3), (58.1, 1.85)], .5, .40), 'R24': ([(62.2, 1.4)], .5, .40), 'R31': ([(81.9, 1.3)], .5, .40), 'R32': ([(86.65, 1.5)], .30, .42), 'R33': ([(88.6, 1.5)], .5, .34), 'R34': ([(92.4, 1.35)], .5, .40), 'R35': ([(95.0, 1.5)], .5, .40)}
yy, xx = np.mgrid[0:H, 0:W].astype('f4'); nx, ny = xx / W - .5, yy / H - .5; WIN = np.clip(1.10 - 1.05 * (nx ** 2 * 1.3 + ny ** 2 * 1.1), .55, 1)[..., None]
ZI = [rs.randn(H // 2 + 1, W // 2 + 1).astype('f4').repeat(2, 0).repeat(2, 1)[:H, :W, None] * 2.0 for _ in range(6)]
r1 = np.hypot((nx + .12) * 1.0, (ny + .03) * 16 / 9); r2 = np.hypot((nx - .12) * 1.0, (ny + .03) * 16 / 9); LOR = np.clip((.58 - np.minimum(r1, r2)) / .022, 0, 1)[..., None]; LOR2 = np.clip((np.minimum(r1, r2) - .46) / .14, 0, 1)[..., None]
def tx(d, x, y, t, f, k='#fff', o=6, a='mm', ok='#14100e'): d.text((x * S, y * S), t, font=f, fill=k, anchor=a, stroke_width=int(o * S), stroke_fill=ok)
KOL = dict(H='#ff9ec4', Z='#ffd95a', M='#8fe3b4', D='#8fe3b4', A='#ffb27a', K='#ffb27a')
def grupy():
    G = []; 
    for a, b, z, i, w in OS['napisy']:
        q = G[-1] if G else None
        if q and q[4] == i and len(q[2].split()) < 4 and len(q[2]) + len(z) < 19 and not re.search(r'[.?!…:]$', q[2]) and a - q[1] < .5: q[1] = b; q[2] += ' ' + z
        else: G.append([a, b, z, w, i])
    for q, r in zip(G, G[1:]): q[1] = min(max(q[1] + .25, q[0] + .3), r[0]) if r[0] - q[1] < .6 else q[1] + .3
    G[-1][1] += .35; return G
GR = grupy()
def napisy(im, t, Y=1450):
    for a, b, z, w, i in GR:
        if a <= t < b:
            d = ImageDraw.Draw(im); k = .86 + .14 * g((t - a) / .09); r = 78
            while F(int(r * k)).getlength(z) > 900 * S: r -= 4
            f = F(int(r * k)); L = f.getlength(z); x = W / 2 - L / 2
            for c in z.split(' '): zle = '*' in c; d.text((x, Y * S), c, font=f, fill='#ff4b3e' if zle else KOL[w], anchor='lm', stroke_width=int(9 * S), stroke_fill='#17110f'); x += f.getlength(c + ' ')
            return
def nakl(im, t):
    d = ImageDraw.Draw(im); cl = f'21:1{2 if t < 48 else 3}:{int(t * 1.0) % 60:02d}'
    d.ellipse((250 * S, 1212 * S, 274 * S, 1236 * S), fill='#ff3b30' if t % 1 < .6 else '#5a1410')
    tx(d, 290, 1224, 'MONITORING', F(38, 700), '#f4eee0', 3, 'lm'); tx(d, 830, 1224, cl, F(38, 700), '#f4eee0', 3, 'rm')
    for x, y, a, b in ((540, 900, 0, 0),): [d.line([(q * S) for q in l], fill=(255, 255, 255), width=max(1, int(3 * S))) for l in ((500, 930, 528, 930), (552, 930, 580, 930), (540, 890, 540, 918), (540, 942, 540, 970))]
def hak(im, t):
    d = ImageDraw.Draw(im); k = 1 + .12 * math.exp(-t * 7) + .012 * math.sin(t * 40); f = lambda r: F(int(r * k), 400, 'Bungee-Regular'); tx(d, 540, 420, 'ROWER', f(132), '#ffd95a', 13); tx(d, 540, 550, 'JEDZIE SAM!', f(112), '#ffffff', 13)
def tytul(im, t, a):
    d = ImageDraw.Draw(im, 'RGBA'); u = t - a; k = g(u / .16); z = lambda q: tuple(int(v * S) for v in q)
    for x, y, sx, sy in ((70, 330, 1, 1), (1010, 330, -1, 1), (70, 1590, 1, -1), (1010, 1590, -1, -1)): d.line(z((x, y, x + 90 * sx, y)), fill='#f4eee0', width=int(7 * S)); d.line(z((x, y, x, y + 90 * sy)), fill='#f4eee0', width=int(7 * S))
    if u % .8 < .5: d.ellipse(z((110, 372, 146, 408)), fill='#ff3b30')
    tx(d, 162, 391, 'REC  21:12', F(44, 700), '#f4eee0', 4, 'lm'); y = 575
    d.rounded_rectangle(z((70, y - 135 * k, 1010, y + 135 * k)), int(28 * S), fill=(20, 16, 14, 225), outline='#ffd95a', width=int(6 * S))
    if k > .8: tx(d, 540, y - 42, 'MONITORING', F(104, 400, 'Bungee-Regular'), '#fff7e6', 0); tx(d, 540, y + 66, '24/7', F(92, 400, 'Bungee-Regular'), '#ff5a48', 0)
    if u > .45: j = g((u - .45) / .2); d.rounded_rectangle(z((540 - 340 * j, 725, 540 + 340 * j, 810)), int(42 * S), fill='#ffd95a'); j > .9 and d.text((540 * S, 770 * S), 'odc. 2: Rower', font=F(58, 700), fill='#241a12', anchor='mm')
def pytanie(im, t, a):
    d = ImageDraw.Draw(im, 'RGBA'); u = t - a; z = lambda q: tuple(int(v * S) for v in q); k = g(u / .18); d.rounded_rectangle(z((60, 350 + 20 * (1 - k), 1020, 640 + 20 * (1 - k))), int(34 * S), fill=(24, 18, 15, 235), outline='#ffd95a', width=int(6 * S)); tx(d, 540, 445, 'Kogo mamy obserwować?', F(82), '#ffd95a', 0); u > .35 and tx(d, 540, 560, 'Pisz w komentarzu', F(62, 700), '#fff', 0)
    if u > 1.1: k = g((u - 1.1) / .2); d.rounded_rectangle(z((540 - 400 * k, 670, 540 + 400 * k, 760)), int(44 * S), fill='#ff9ec4'); k > .9 and d.text((540 * S, 717 * S), 'Stara gwardia pamięta', font=F(58, 700), fill='#241a12', anchor='mm')
    if u > 1.7: k = g((u - 1.7) / .2); d.rounded_rectangle(z((540 - 420 * k, 790, 540 + 420 * k, 940)), int(38 * S), fill='#e3342b', outline='#fff', width=int(5 * S)); k > .9 and (tx(d, 540, 840, 'OBSERWUJ', F(76), '#fff', 0), tx(d, 540, 907, 'cz. 3: Paczka', F(52, 700), '#ffe9a8', 0))
AV = Image.open('../reklama3d/img/avatar.png').convert('RGB')
def karta(t, a):
    u = t - a; im = Image.new('RGB', (W, H), '#000000'); d = ImageDraw.Draw(im, 'RGBA'); z = lambda q: tuple(int(v * S) for v in q)
    q = AV.resize((int(620 * S),) * 2); m = np.array(q).astype('f4'); r = np.hypot(*np.mgrid[-1:1:q.size[0] * 1j, -1:1:q.size[0] * 1j]); m *= np.clip((1 - r) / .25, 0, 1)[..., None]; im.paste(Image.fromarray(m.astype('u1')), z((230, 300)))
    k = g(u / .25); tx(d, 540, 1000 + 40 * (1 - k), 'WARSZTAT GROZY', F(92, 400, 'Bungee-Regular'), '#fff7e6', 0); u > .3 and tx(d, 540, 1115, 'protokolocaleni.online', F(74, 700), '#ffd95a', 0)
    if u > .6: k = g((u - .6) / .2); d.rounded_rectangle(z((540 - 210 * k, 1185, 540 + 210 * k, 1305)), int(60 * S), fill='#e3342b'); k > .9 and tx(d, 540, 1250, '49,50 zł', F(84), '#fff', 0)
    if u > 1.0: tx(d, 540, 1385, 'możesz zaproponować własną cenę,', F(56, 600), '#f4eee0', 0); tx(d, 540, 1452, 'zaakceptujemy albo nie', F(56, 600), '#f4eee0', 0)
    return im
def klatka(i):
    tn = i / FPS; t = stary(tn); n = next((k for k, (a, b) in CZ.items() if a <= t + 1e-6 < b), 'R37')
    if n == 'R37': return karta(t, CZ[n][0])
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
    x = np.asarray(im).astype('f4'); bl = np.asarray(Image.fromarray(np.clip((x - 190) * 3, 0, 255).astype('u1')).resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(7 * S)).resize((W, H))).astype('f4'); x = x + bl * .16; x = (x - 128) * 1.05 + 128; m = x.mean(-1, keepdims=True); x = m + (x - m) * 1.06; x = x * WIN
    if lo: x = x * LOR * (1 - .45 * LOR2)
    x += ZI[i % 6]; im = Image.fromarray(np.clip(x, 0, 255).astype('u1'))
    if lo: nakl(im, t)
    if t < 1.75: hak(im, t)
    if o.get('gwiazdki'):
        d = ImageDraw.Draw(im)
        for j in range(5): q = t * 5 + j * 1.257; px, py = 540 + 250 * math.cos(q), 330 + 55 * math.sin(q); R = 30 if math.sin(q) > 0 else 21; d.polygon([((px + R * (1 if v % 2 == 0 else .45) * math.sin(v * math.pi / 5 + q)) * S, (py - R * (1 if v % 2 == 0 else .45) * math.cos(v * math.pi / 5 + q)) * S) for v in range(10)], fill='#ffd95a', outline='#7a4a10')
    if o.get('dzwon') and (t - 85.3) % .62 < .42 and t > 85.3:
        d = ImageDraw.Draw(im); [d.arc([v * S for v in (540 - R, 800 - R, 540 + R, 800 + R)], a_, a_ + 50, fill='#ffd95a', width=int(9 * S)) for R in (330 + 12 * math.sin(t * 60), 400 + 12 * math.sin(t * 60)) for a_ in (-25, 155)]
    if o.get('plansza') == 'tytul': tytul(im, t, a)
    elif o.get('plansza') == 'pytanie': (pytanie(im, t, a), napisy(im, t))
    else: napisy(im, t)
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
