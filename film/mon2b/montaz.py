"""Montaż odc. 2. python montaz.py katalog_klatek wyjście.mp4 [szerokość] [klatki: a b wynik.png …]"""
from plan import PLAN, KON, KARTA, SL, POCZ, I5, I7; nowy = stary = lambda t: t
import sys, os, json, glob, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
KL, WY = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; H = W * 16 // 9; S = W / 1080; FPS = 24; OS = json.load(open('os.json')); rs = np.random.RandomState(1)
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
from scipy import ndimage
# szybkie najazdy w rytm słów
ZOOM = {'N05': ([(SL('N2', 8) - .05, 1.12)], .5, .62), 'N07': ([(SL('N3', 10) - .05, 1.07)], .5, .5), 'H10': ([(SL('04', 3) - .05, 1.16)], .5, .62), 'H18': ([(SL('07', 6) - .05, 1.18)], .5, .6), 'H27': ([(SL('10', 4) - .05, 1.16)], .5, .6), 'H33': ([(SL('12', 8) - .05, 1.10)], .5, .62), 'H37': ([(SL(I5, 1) - .05, 1.16)], .5, .62), 'H40': ([(SL(I7, 2) - .05, 1.10)], .5, .6)}
B_ = lambda r: F(r, 400, 'Bungee-Regular'); zS = lambda q: tuple(int(v * S) for v in q)
yy, xx = np.mgrid[0:H, 0:W].astype('f4'); nx, ny = xx / W - .5, yy / H - .5; WIN = np.clip(1.10 - 1.05 * (nx ** 2 * 1.3 + ny ** 2 * 1.1), .55, 1)[..., None]
ZI = [rs.randn(H // 2 + 1, W // 2 + 1).astype('f4').repeat(2, 0).repeat(2, 1)[:H, :W, None] * 1.3 for _ in range(6)]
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
def napisy(im, t, Y=1500, od=0, szer=860, cx=540):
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
def plyta(im, cx, cy, w, h, kat, rys, tlo_='#14100e', ob='#ffd95a', r=26, gr=7):
    """obrócona tabliczka z rysunkiem rys(d, w, h)"""
    W_, H_ = int((w + 60) * S), int((h + 60) * S); p = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.rounded_rectangle((30 * S, 30 * S, W_ - 30 * S, H_ - 30 * S), int(r * S), fill=tlo_, outline=ob, width=int(gr * S)); rys(d, W_, H_); p = p.rotate(kat, Image.BICUBIC); im.paste(p, (int(cx * S - W_ / 2), int(cy * S - H_ / 2)), p)
wsp = lambda u, a=16, f=26: math.exp(-u * a) * math.cos(u * f)
T_T = CZ['N03'][0] + .05   # tytuł wjeżdża z boku, kołysze się i kurczy do znaczka w rogu
def nakladka(im, t):
    """MONITORING 24/7 jako nakładka w ruchu: najpierw tabliczka, potem żywy znaczek kamery z zegarem"""
    u = t - T_T
    if u < 0: return
    k = g((u - 1.55) / .28); wj = g(u / .2); cx = -500 + (540 + 500) * wj; cx = cx + (262 - cx) * k; cy = 232 + (176 - 232) * k; sk = 1 + (.40 - 1) * k + .05 * wsp(u); kat = (-3 + 7 * wsp(u, 6, 18)) * (1 - k) + .8 * math.sin(t * 1.9) * k; cx += 5 * math.sin(t * 1.1) * k; cy += 4 * math.sin(t * 1.7) * k
    def r(d, w, h):
        f = B_(int(84 * sk)); a, b = f.getlength('MONITORING '), f.getlength('24/7'); R = 17 * S * sk; x = w / 2 - (a + b) / 2 + R * 1.6; d.ellipse((x - R * 3.2, h / 2 - R, x - R * 1.2, h / 2 + R), fill='#ff3b30' if t % .9 < .55 else '#5a1410'); d.text((x, h / 2), 'MONITORING ', font=f, fill='#fff7e6', anchor='lm'); d.text((x + a, h / 2), '24/7', font=f, fill='#ff5a48', anchor='lm')
    plyta(im, cx, cy, 980 * sk, 150 * sk, kat, r, (20, 16, 14, 235), '#ffd95a', 30 * sk, max(3, 7 * sk))
T_L = SL('N3', 1) - .02; T_K = CZ['Y43'][0] + .35   # licznik do odjazdu autobusu
def licznik(im, t):
    """czerwony zegar: ile zostało do autobusu z pieniędzmi"""
    u = t - T_L
    if u < 0: return
    z = max(0, 60 * (1 - (t - T_L) / (T_K - T_L))); z = math.ceil(z - 1e-6); k = g((u - 1.25) / .28); wj = g(u / .18); sk = (1 + (.50 - 1) * k) * (1 + .22 * math.exp(-u * 16)) + .03 * k * math.exp(-((t * 1.0) % 1) * 9) * (z <= 15); cx = 540 + (800 - 540) * k; cy = -160 + (395 + 160) * wj; cy += (176 - 395) * k; kat = (-2.5 + 6 * wsp(u, 6, 18)) * (1 - k); zly = z <= 15 and t % .5 < .25
    def r(d, w, h):
        f, f2 = B_(int(58 * sk)), B_(int(136 * sk)); s_ = f'{z // 60}:{z % 60:02d}'; a = f2.getlength(s_); d.text((w * .11, h * .37), 'AUTOBUS', font=f, fill='#fff7e6', anchor='lm'); d.text((w * .11, h * .64), 'ODJEŻDŻA ZA', font=F(int(58 * sk), 800), fill='#ffd95a', anchor='lm'); d.text((w * .90, h / 2), s_, font=f2, fill='#ffffff' if zly else '#ff4030', anchor='rm')
    plyta(im, cx, cy, 860 * sk, 232 * sk, kat, r, (20, 10, 10, 240), '#ff4030', 34 * sk, max(3, 8 * sk))
def odbicia(im, t):
    """dwie smugi światła na zamkniętej szybie"""
    d = Image.new('L', (W // 2, H // 2), 0); q = ImageDraw.Draw(d); o = 8 * math.sin(t * 2); [q.polygon([((x + o) * S / 2, 0), ((x + b + o) * S / 2, 0), ((x + b - 620 + o) * S / 2, H / 2), ((x - 620 + o) * S / 2, H / 2)], fill=v) for x, b, v in ((560, 120, 34), (720, 40, 26), (1210, 190, 24))]; d = d.filter(ImageFilter.GaussianBlur(3)).resize((W, H)); im.paste((226, 238, 255), (0, 0, W, H), d)
@lru_cache(1)
def okna():
    A, B = (opis(n)[1].resize((540, 960)) for n in ('Y28', 'Y28x')); D = np.abs(np.asarray(A).astype('f4') - np.asarray(B)).max(-1); M_ = ndimage.binary_dilation(ndimage.binary_closing(D > 26, iterations=3), iterations=4); L, n = ndimage.label(M_); q = ndimage.sum(M_, L, range(1, n + 1)); r = np.random.RandomState(4).permutation(n); return L, n, r, ndimage.gaussian_filter(M_.astype('f4'), 1.2)
def blok_sie_budzi(t, a):
    L, n, r, _ = okna(); A, B = (np.asarray(opis(q)[1]).astype('f4') for q in ('Y28', 'Y28x')); on = np.zeros(n + 1, 'f4')
    for i in range(n): u = t - a - .30 - .62 * r[i] / max(1, n); on[i + 1] = g(u / .05) * (1 + .25 * math.exp(-u * 9)) if u > 0 else 0
    m = on[L]; m = ndimage.gaussian_filter(m, 1.); m = np.asarray(Image.fromarray(m).resize((A.shape[1], A.shape[0]), Image.BILINEAR))[..., None]; return Image.fromarray((A + (B - A) * m).clip(0, 255).astype('u1'))
def krzyzyk(d, x, y, r, w): [d.line(zS((x - r * q, y - r, x + r * q, y + r)), fill='#ff3b30', width=int(w * S)) for q in (-1, 1)]
BRAK = [('ROWER', SL('11', 4)), ('ZIEMNIAKI', SL('11', 6)), ('GARNEK', SL('11', 9))]
def braki(im, t):
    for i, (z, a) in enumerate(BRAK):
        u = t - a
        if u < 0: continue
        def r(d, w, h, z=z): f = B_(64); d.text((w / 2, h / 2), z, font=f, fill='#3a2416', anchor='mm'); l = f.getlength(z) / 2 + 14 * S; v = g((u - .10) / .10); d.line((w / 2 - l, h / 2 + 12 * S, w / 2 - l + 2 * l * v, h / 2 + 12 * S - 24 * S * v), fill='#e3342b', width=int(15 * S))
        plyta(im, 300 + 10 * wsp(u, 8, 20), 330 + i * 132, 460 * (1 + .25 * math.exp(-u * 18)), 108, (-4, 3, -3)[i] + 8 * wsp(u, 9, 24), r, '#f2e3bf', '#3a2416', 16, 6)
KOLO = dict(Y12=(.60, .62, .20, .10, SL('05', 2)), Y34=(.60, .60, .13, .075, CZ['Y34'][0] + .95))
def kolko(im, t, n, im_):
    cx, cy, rx, ry, a = KOLO[n]; u = t - a
    if u < 0: return
    v = g(u / .28); d = ImageDraw.Draw(im); p = 1 + .05 * math.sin(t * 9); P = [(W * (cx + rx * p * math.cos(q)), H * (cy + ry * p * math.sin(q))) for q in np.linspace(-2.2, -2.2 + 6.6 * v, 60)]; d.line(P, fill='#17110f', width=int(24 * S), joint='curve'); d.line(P, fill='#ff2d20', width=int(14 * S), joint='curve')
def napis_u_gory(im, t, a, s_, kol='#ffd95a', y=330, kat=-3, rr=100):
    u = t - a
    if u < 0: return
    q = min(rr, rr * 860 * S / B_(rr).getlength(s_)); plyta(im, 540, y, 920, 190, kat + 8 * wsp(u, 8, 22), lambda d, w, h: d.text((w / 2, h / 2), s_, font=B_(int(q * (1 + .2 * math.exp(-u * 18)))), fill='#fff7e6', anchor='mm'), '#b3261c', kol, 28, 8)
def strzalki(im, t, a):
    u = t - a
    if u < 0: return
    for i, (z, s_) in enumerate((('WSIADŁ', -1), ('NIE', 1))):
        v = u - .12 * i
        if v < 0: continue
        def r(d, w, h, z=z, s_=s_):
            d.text((w / 2 - s_ * 36 * S, h / 2), z, font=B_(64), fill='#17110f', anchor='mm'); x = w / 2 + s_ * (165 + 8 * math.sin(t * 9)) * S; y = h / 2; q = 30 * S; d.polygon([(x + s_ * q, y), (x - s_ * q * .5, y - q), (x - s_ * q * .5, y + q)], fill='#b3261c')
        plyta(im, 540 + s_ * 232, 330, 440, 130, s_ * 2 + 7 * wsp(v, 8, 22), r, '#ffd95a', '#17110f', 40, 7)
def kurz(im, t, a):
    u = t - a - .15
    if u < 0: return
    d = Image.new('L', (W // 4, H // 4), 0); q = ImageDraw.Draw(d); r_ = np.random.RandomState(5)
    for j in range(16): b = r_.rand(4); v = (u - b[0] * .5); 
    for j in range(16):
        b = r_.rand(4); v = u - b[0] * .55
        if v > 0: R = (10 + 46 * v) * (.5 + b[1]); x = (.12 + .40 * b[2] + .10 * v) * W / 4; y = (.70 - .05 * b[3] - .05 * v) * H / 4; q.ellipse((x - R, y - R * .6, x + R, y + R * .6), fill=int(150 * max(0, 1 - v / .95)))
    d = d.filter(ImageFilter.GaussianBlur(7 * S * 1.4)).resize((W, H)); im.paste((214, 198, 176), (0, 0, W, H), d)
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
    u = t - a; im = Image.new('RGB', (W, H), '#000000'); d = ImageDraw.Draw(im, 'RGBA'); q = oczy(u).resize((int(620 * S),) * 2, Image.LANCZOS); m = np.array(q).astype('f4'); r = np.hypot(*np.mgrid[-1:1:q.size[0] * 1j, -1:1:q.size[0] * 1j]); m *= np.clip((1 - r) / .25, 0, 1)[..., None]; im.paste(Image.fromarray(m.astype('u1')), zS((230, 330)))
    k = .5 + .5 * g((u + .05) / .15); z = 1 + .03 * g(u / 2.); tx(d, 540, 1040, 'WARSZTAT GROZY', B_(int(92 * k * z)), '#fff7e6', 0); tx(d, 540, 1160, 'protokolocaleni.online', F(int(80 * k * z), 700), '#ffd95a', 0)
    k = g((u - .12) / .16); k > .02 and d.rounded_rectangle(zS((540 - 230 * k, 1240, 540 + 230 * k, 1372)), int(66 * S), fill='#e3342b'); k > .9 and tx(d, 540, 1310, '49,50 zł', F(int(94 * (1 + .04 * math.sin(u * 9)))), '#fff', 0); return im
def klatka(i):
    t = i / FPS; n = next((k for k, (a, b) in CZ.items() if a <= t + 1e-6 < b), None)
    if n is None: return karta(t, KON - KARTA)
    a, b = CZ[n]; im = dodaj_chmury(n, blok_sie_budzi(t, a) if n == 'Y28' else zloz(n, i), i); o = opis(n)[0]['op']; r = o.get('ruch', (1, 1.04)); u = (t - a) / (b - a); k = r[0] + (r[1] - r[0]) * (u if len(r) < 3 else g(u)); lo = o.get('lornetka'); kx = .010 * math.sin(t * 1.7) + .006 * math.sin(t * 4.1) if lo else .0022 * math.sin(t * 1.3); ky = .008 * math.sin(t * 2.3 + 1) + .004 * math.sin(t * 5.2) if lo else .0018 * math.sin(t * 1.7); k = k * (1.05 if lo else 1.006) * (1 + (.06 * math.exp(-(t - a) * 13) if t > .1 else 0)); zx, zy = .5, None
    if n in ZOOM:
        L, zx, zy = ZOOM[n]; p = 1.; c = 1.
        for q, v in L:
            if t >= q: e = (t - q); c = p + (v - p) * (1 + .10 * math.exp(-e * 14) * math.cos(e * 40)) * g(e / .09); p = v
        k *= max(1, c); f_ = min(1, (c - 1) / .1); zx = .5 + (zx - .5) * f_; zy = .46 + (zy - .46) * f_
    if o.get('uderz'): e = t - o['uderz']; q = math.exp(-e * 11) if e >= 0 else 0; k *= 1 + .07 * q; kx += .012 * q * math.sin(e * 90); ky += .010 * q * math.cos(e * 77)
    if o.get('drzy'): kx += .004 * math.sin(t * 83); ky += .004 * math.cos(t * 71)
    k = max(k, 1 + 2 * max(abs(kx), abs(ky))); w, h = im.size; cw, ch = w / k, h / k; cx, cy = w * (zx + kx), h * ((zy if zy is not None else (.46 if not lo else .5)) + ky); x0 = min(max(0, cx - cw / 2), w - cw); y0 = min(max(0, cy - ch / 2), h - ch); im = im.resize((W, H), Image.LANCZOS, (x0, y0, x0 + cw, y0 + ch))
    if w < W: im = im.filter(ImageFilter.UnsharpMask(1.5 * S, 45, 2))
    x = np.asarray(im).astype('f4'); bl = np.asarray(Image.fromarray(np.clip((x - 190) * 3, 0, 255).astype('u1')).resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(7 * S)).resize((W, H))).astype('f4'); x = x + bl * .18
    dwr = n[0] == 'Y' or n in ('N03', 'N04', 'N06')
    if dwr: x = 255 * (np.clip(x, 0, 255) / 255) ** .86
    x = (x - 128) * 1.07 + 129; m = x.mean(-1, keepdims=True); x = (m + (x - m) * (1.16 if dwr else 1.07)) * np.array([.99, 1., 1.015], 'f4'); x = x * WIN
    if lo: x = x * LOR * (1 - .45 * LOR2)
    x += ZI[i % 6]; im = Image.fromarray(np.clip(x, 0, 255).astype('u1'))
    if o.get('kurz'): kurz(im, t, a)
    if o.get('gwiazdki'):
        d = ImageDraw.Draw(im); X0, Y0 = GW
        for j in range(5): q = t * 5 + j * 1.257; px, py = X0 + 190 * math.cos(q), Y0 + 45 * math.sin(q); R = 32 if math.sin(q) > 0 else 22; d.polygon([((px + R * (1 if v % 2 == 0 else .45) * math.sin(v * math.pi / 5 + q)) * S, (py - R * (1 if v % 2 == 0 else .45) * math.cos(v * math.pi / 5 + q)) * S) for v in range(10)], fill='#ffd95a', outline='#7a4a10')
    if n == 'N01': odbicia(im, t)
    nakladka(im, t); licznik(im, t)
    if o.get('kolko'): kolko(im, t, n, im)
    if o.get('brak'): braki(im, t)
    if o.get('tajemnica'): napis_u_gory(im, t, a + .15, 'KTO TO?!')
    if o.get('pytanie') == 1: strzalki(im, t, SL(I7, 0) + .05)
    if o.get('koncowka'): napis_u_gory(im, t, a + .30, 'OBSERWUJ!', rr=120)
    napisy(im, t, {'N02': 330}.get(n, 1500), a); return im
GW = (540, 560); N0 = round(POCZ * FPS)
if __name__ == '__main__':
    if len(sys.argv) > 4:
        for q in sys.argv[4:]: a, p = q.split('='); klatka(int(float(a) * FPS) + N0).save(p)
        sys.exit()
    from multiprocessing import Pool; N = int(float(os.environ.get('ILE', KON - POCZ)) * FPS); n = min(4, os.cpu_count())
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'dzwiek.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18' if W > 800 else '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', WY], stdin=subprocess.PIPE)
    def f(i): return klatka(i).tobytes()
    with Pool(n) as p:
        for x in p.imap(f, range(N0, N0 + N), 24): ff.stdin.write(x)
    ff.stdin.close(); ff.wait(); print('film', WY)
