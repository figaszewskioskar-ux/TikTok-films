"""baner klimatyczny: noc, mgła, księżyc, las i stary blok z jednym oknem (2640x940 = 2 x 1320x470)"""
import math; from link import *
from scipy.ndimage import gaussian_filter as gf
D = os.path.dirname(os.path.abspath(__file__)); W, H, K = 2640, 940, 2; rs = np.random.RandomState(8)
Y, X = np.mgrid[0:H, 0:W].astype('f4'); mix = lambda a, b, t: a * (1 - t) + b * t; C = lambda *c: np.array(c, 'f4')
def frak(sx, sy, z, p=1.8):
    r = np.random.RandomState(z); f = np.hypot(np.fft.fftfreq(W * 2)[None] * W * 2 / sx, np.fft.fftfreq(H)[:, None] * H / sy); f[0, 0] = 1; n = np.fft.ifft2(np.fft.fft2(r.randn(H, W * 2)) * np.maximum(f, .7) ** -p).real[:, :W]; return ((n - n.mean()) / n.std()).astype('f4')
u = (Y / H)[..., None]; im = mix(C(7, 13, 22), C(38, 62, 78), np.clip(u * 1.5, 0, 1) ** 1.2)
mx, my, mr = 912 * K, 96 * K, 43 * K; r = np.hypot(X - mx, Y - my)
n1 = frak(3, 9, 1); im += (C(120, 150, 165) * (np.exp(-r / 210) * .85 + np.exp(-r / 750) * .33)[..., None])
m = np.clip((mr - r) / 2.5, 0, 1)[..., None]; pl = frak(30, 14, 4, 2.) ; im = mix(im, C(226, 220, 196) * (1 - .17 * np.clip(pl, 0, 2)[..., None]) * (1 - .10 * (r / mr).clip(0, 1)[..., None] ** 3), m)
ch = np.clip((n1 + .3 * frak(14, 30, 2, 1.5) + .1) / 1.8, 0, 1)[..., None] * np.clip(1.25 - u * 1.6, 0, 1); sw = np.exp(-r / 420)[..., None]; im = mix(im, C(20, 30, 42) + C(120, 135, 140) * sw, ch * (.70 - .35 * m))
def warstwa(kol, rys, rozm=0.):
    global im
    q = Image.new('L', (W * 2, H * 2), 0); rys(ImageDraw.Draw(q)); a = np.asarray(q.resize((W, H), Image.LANCZOS)).astype('f4') / 255; a = gf(a, rozm) if rozm else a; im = mix(im, C(*kol), a[..., None]); return a
def mgla(z, y0, sz, moc, kol=(112, 138, 150)):
    global im
    f = np.clip(.55 + .38 * frak(2.5, 9, z), 0, 1) * np.exp(-((Y - y0) / sz) ** 2) * moc; im = mix(im, C(*kol) * (.75 + .5 * np.exp(-np.abs(X - mx) / 900))[..., None], f[..., None])
def swierk(d, x, y, h, r):
    """świerk: pień i postrzępione, zwisające gałęzie"""
    d.polygon([(x - h * .010, y), (x + h * .010, y), (x, y - h)], fill=255); n = int(26 + h / 26)
    for i in range(n):
        t = (i + .5) / n; yy = y - h * (1 - t) * .97; L = h * (.015 + .20 * t ** .9) * r.uniform(.65, 1.15)
        for q in (-1, 1):
            l = L * r.uniform(.75, 1.1); o = l * r.uniform(.28, .5); P = [(x, yy - h * .012)]; P += [(x + q * l * k, yy + o * k ** 1.4) for k in (.35, .7, 1.)]; [P.append((x + q * l * k, yy + o * k ** 1.4 + h * r.uniform(.010, .036))) for k in (.88, .74, .6, .46, .3, .15)]; P.append((x, yy + h * .02)); d.polygon(P, fill=255)
def las(z, y, h, co, x0=0, x1=1320, luka=None):
    def f(d):
        r = np.random.RandomState(z); x = x0 - 20
        while x < x1 + 20:
            k = r.uniform(.6, 1.15) * (luka(x) if luka else 1); swierk(d, x * 4, (y + 40) * 4, h * k * 4, r); x += co * r.uniform(.5, 1.3)
        d.rectangle((0, min((y + 25) * 4, H * 2), W * 2, H * 2), fill=255)
    return f
warstwa((44, 66, 78), las(3, 335, 150, 17, luka=lambda x: .75 + .35 * math.sin(x * .008 + 1)), 1.6); mgla(11, 640, 120, .8)
warstwa((27, 44, 55), las(5, 372, 215, 27, luka=lambda x: .62 + .5 * (abs(x - 600) / 640) ** 1.3), .8); mgla(12, 720, 110, .72)
# stary blok po prawej
B = dict(x0=985, x1=1300, y0=196)
def blok(d):
    q = lambda *v: [k * 4 for k in v]; d.rectangle(q(B['x0'], B['y0'], B['x1'], 480), fill=255); d.rectangle(q(1160, 178, 1200, 200), fill=255); d.rectangle(q(1040, 186, 1056, 200), fill=255)
    for x, h in ((1085, 34), (1235, 44)): d.line(q(x, B['y0'], x, B['y0'] - h), fill=255, width=6); [d.line(q(x - 12 + 2 * i, B['y0'] - h + 5 * i, x + 12 - 2 * i, B['y0'] - h + 5 * i), fill=255, width=4) for i in range(4)]
a = warstwa((19, 29, 38), blok); d2 = Image.fromarray(im.clip(0, 255).astype('u1')); d = ImageDraw.Draw(d2, 'RGBA'); q = lambda *v: [k * K for k in v]
for j in range(7):
    y = B['y0'] + 12 + j * 42; d.line(q(B['x0'], y + 36, B['x1'], y + 36), fill=(6, 10, 15, 150), width=3)
    for i in range(8):
        x = B['x0'] + 10 + i * 39
        if j == 0: d.line(q(x + 33, B['y0'], x + 33, 480), fill=(6, 10, 15, 110), width=2)
        d.rectangle(q(x, y, x + 23, y + 26), fill=(8, 13, 19, 255)); d.rectangle(q(x + 1, y + 1, x + 22, y + 9), fill=(52, 72, 84, 60)); d.line(q(x + 11.5, y, x + 11.5, y + 26), fill=(28, 40, 50, 255), width=3); d.line(q(x - 1, y + 27, x + 24, y + 27), fill=(60, 80, 90, 120), width=2)
        if i % 3 == 1: d.rectangle(q(x - 6, y + 17, x + 29, y + 32), fill=(27, 39, 49, 255)); d.line(q(x - 6, y + 17, x + 29, y + 17), fill=(80, 102, 112, 170), width=2); [d.line(q(x - 6 + v, y + 18, x - 6 + v, y + 32), fill=(12, 18, 25, 160), width=2) for v in range(0, 36, 5)]
im = np.asarray(d2).astype('f4')
wx, wy = B['x0'] + 10 + 3 * 39, B['y0'] + 12 + 3 * 42  # jedyne zapalone okno
g = Image.new('RGB', (W, H)); d = ImageDraw.Draw(g); d.rectangle(q(wx, wy, wx + 23, wy + 26), fill=(255, 190, 92)); d.polygon(q(wx, wy, wx + 7, wy, wx + 3, wy + 26, wx, wy + 26), fill=(214, 128, 54)); d.polygon(q(wx + 23, wy, wx + 16, wy, wx + 20, wy + 26, wx + 23, wy + 26), fill=(214, 128, 54)); d.ellipse(q(wx + 8.6, wy + 8, wx + 14.6, wy + 15.5), fill=(26, 14, 10)); d.polygon(q(wx + 4.6, wy + 26, wx + 6, wy + 18, wx + 9.5, wy + 15, wx + 13.7, wy + 15, wx + 17.2, wy + 18, wx + 18.6, wy + 26), fill=(26, 14, 10)); d.line(q(wx + 11.5, wy, wx + 11.5, wy + 26), fill=(60, 34, 20), width=3); g = np.asarray(g).astype('f4'); mk = np.zeros((H, W), 'f4'); mk[wy * K:(wy + 26) * K, wx * K:(wx + 23) * K] = 1; im = mix(im, g, mk[..., None])
SW = (gf(mk, 14) * 1.1 + gf(mk, 48) * 2.6 + gf(mk, 120) * 5)[..., None] * C(255, 150, 60) * .62; mgla(13, 850, 150, .62, (78, 100, 112))
im += SW * (1 - .5 * mk[..., None])
# pierwszy plan
warstwa((7, 12, 18), las(9, 470, 330, 44, luka=lambda x: .30 + .85 * max(0, abs(x - 560) / 560 - .35) if x < 900 else .28 + .10 * math.sin(x)), 1.2); mgla(14, 900, 70, .35, (60, 80, 92))
# czytelność: przygaszenie pod napisami i pod nazwą profilu
nx, ny = (X / K - 540) / 440, (Y / K - 252) / 105; im *= (1 - .52 * np.exp(-(nx ** 4 + ny ** 4)))[..., None]; im *= (1 - .55 * np.clip((Y / K - 350) / 60, 0, 1) * np.clip((960 - X / K) / 120, 0, 1))[..., None]; im *= (1 - .30 * np.clip(np.abs(X / W - .5) * 2, 0, 1) ** 3)[..., None]
im = np.clip(im, 0, 255); gl = gf(np.where(im > 170, im, 0), (22, 22, 0)); im += gl * .10; im += gf(rs.randn(H, W), .7)[..., None] * 3.2
out = Image.fromarray(im.clip(0, 255).astype('u1'))
def napis(t, fn, szer, y, kol, od=0., wg=None, cien=9):
    global out
    F = lambda r: (lambda f: (f.set_variation_by_axes([wg]) if wg else None, f)[1])(ImageFont.truetype(D + '/' + fn, r)); L = lambda f: sum(f.getlength(c) + od * f.size for c in t) - od * f.size
    f = F(200); f = F(int(200 * szer * K / L(f))); m = Image.new('L', (W, H)); d = ImageDraw.Draw(m); x = CX * K - L(f) / 2
    for c in t: d.text((x, y * K), c, font=f, fill=255, anchor='ls'); x += f.getlength(c) + od * f.size
    a = np.asarray(m).astype('f4') / 255; o = np.asarray(out).astype('f4'); o *= (1 - np.clip(gf(a, cien) * 1.5 + gf(a, 3) * .8, 0, .88))[..., None]; o += gf(a, 26)[..., None] * C(90, 130, 150) * .35; yy = ((Y / K - (y - 46)) / 46).clip(0, 1)[..., None]; o = mix(o, mix(C(*kol[0]), C(*kol[1]), yy), a[..., None]); out = Image.fromarray(o.clip(0, 255).astype('u1'))
napis('PROTOKÓŁ OCALENI', 'Cinzel.ttf', 716, 243, ((255, 252, 240), (222, 216, 196)), .02, 800); napis(T, 'Spectral-SemiBold.ttf', 640, 311, ((255, 214, 132), (255, 196, 104)), .015)
out.save(L + 'BANER_KLIMAT_2640x940.png'); profil(out.resize((EW, EH), Image.LANCZOS), False).save(L + 'BANER_KLIMAT_podglad_profilu.jpg', quality=94)
