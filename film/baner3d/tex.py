"""tekstury banera: gałka oczna (rzut od przodu), elewacja nocą (kolor + światło)"""
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/tex/'; os.makedirs(D, exist_ok=True)
def fr(w, h, s, seed, wyk=1.8):
    r = np.random.RandomState(seed); f = np.hypot(np.fft.fftfreq(w)[None] * w / s, np.fft.fftfreq(h)[:, None] * h / s); f[0, 0] = 1; n = np.fft.ifft2(np.fft.fft2(r.randn(h, w)) * np.maximum(f, 1) ** -wyk).real; return (n - n.mean()) / n.std()
def oko(plik, ix, iy, seed, N=1536, R=.31):
    yy, xx = np.mgrid[0:N, 0:N] / N - .5; rr = np.hypot(xx, yy) * 2; n = fr(N, N, 5, seed); e = np.clip((rr - .45) / .6, 0, 1) ** 1.6
    c = np.array([240, 232, 220.]) * (1 - e[..., None]) + np.array([170, 62, 50.]) * e[..., None]; c *= (1 + .035 * n)[..., None]
    rs = np.random.RandomState(seed); im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im)
    def zyla(x, y, a, w, L, g=0):
        for k in range(int(L)):
            a += rs.randn() * .16; d2 = math.atan2(iy - y, ix - x); a += .05 * math.sin(d2 - a); x2, y2 = x + math.cos(a) * .008, y + math.sin(a) * .008
            if math.hypot(x2 - ix, y2 - iy) < R * .62: break
            q = w * (1 - .75 * k / L); d.line([(x + .5) * N, (y + .5) * N, (x2 + .5) * N, (y2 + .5) * N], fill=int(min(255, 150 + 45 * q)), width=max(1, int(q))); x, y = x2, y2
            if g < 3 and rs.rand() < .10: zyla(x, y, a + rs.choice([-1, 1]) * rs.uniform(.4, .9), q * .65, (L - k) * .7, g + 1)
    for i in range(30): f = i / 30 * 2 * math.pi + rs.randn() * .1; zyla(.52 * math.cos(f), .52 * math.sin(f), f + math.pi, rs.uniform(5, 12), rs.uniform(16, 42))
    v = np.asarray(im.filter(ImageFilter.GaussianBlur(1.1))).astype(float)[..., None] / 255; v2 = np.asarray(im.filter(ImageFilter.GaussianBlur(9))).astype(float)[..., None] / 255
    c = c * (1 - .55 * v2) + np.array([205, 70, 60.]) * .55 * v2; c = c * (1 - .9 * v) + np.array([150, 12, 16.]) * .9 * v
    dx, dy = xx - ix, yy - iy; r = np.hypot(dx, dy) / (R / 2 * 1.0); fi = np.arctan2(dy, dx)
    k = np.linspace(0, 1, 2048, endpoint=False); wl = np.random.RandomState(seed + 9); s1 = np.convolve(np.tile(wl.randn(2048), 3), np.hanning(9) / 4, 'same')[2048:4096]; s2 = np.convolve(np.tile(wl.randn(2048), 3), np.hanning(60) / 12, 'same')[2048:4096]; q = ((fi + .05 * np.sin(r * 9)) / 2 / np.pi % 1 * 2048).astype(int) % 2048; wf = s1[q] * .6 + s2[q] * .5
    rj = np.clip((r - .42) / .58, 0, 1); b = (1 - rj)[..., None]; ir = np.array([105, 0, 10.]) * (1 - b) + np.array([236, 20, 18.]) * b; ir *= np.clip(1 + .42 * wf, .25, 2)[..., None]; ir *= np.clip(1 - np.clip((r - .80) / .2, 0, 1) ** 1.5 * .93, 0, 1)[..., None]
    pu = np.clip((r - .40 - .012 * wf) / .035, 0, 1)[..., None]; ir = ir * pu + np.array([3, 1, 1.]) * (1 - pu); mi = np.clip((1.02 - r) / .05, 0, 1)[..., None]; sh = np.clip(1 - np.exp(-np.clip(r - 1, 0, 9) * 7) * .0 - .45 * np.exp(-np.clip(r - 1, 0, 9) * 9), 0, 1)[..., None]
    c = c * sh * (1 - mi) + ir * mi; Image.fromarray(c.clip(0, 255).astype('u1')).save(D + plik + '.png'); e = ir * mi * .9; Image.fromarray(e.clip(0, 255).astype('u1')).save(D + plik + '_e.png')
def elewacja(plik, nx, nz, seed, T=150, swiatla=.36, balk=True):
    rs = np.random.RandomState(seed); W, H = nx * T, nz * T; b = 96 + 9 * fr(W, H, 4, seed) + 5 * fr(W, H, 60, seed + 1, 1.2); st = fr(W, 1, 90, seed + 2, .7); c = np.dstack([b * 1.02, b * .98, b * .95]); g = np.linspace(0, 1, H)[:, None]; c *= (1 - .16 * np.clip(st, 0, 2) * g)[..., None]
    im = Image.fromarray(c.clip(0, 255).astype('u1')); e = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); f = ImageDraw.Draw(e)
    kol = [int(rs.choice([0, 0, 0, 1])) for _ in range(nx)]
    for i in range(nx):
        for j in range(nz):
            x, y = i * T, j * T; q = lambda *v: [x + v[0] * T, y + v[1] * T, x + v[2] * T, y + v[3] * T]
            t = rs.uniform(.90, 1.08); d.rectangle(q(0, 0, 1, .012), fill=(40, 37, 36)); d.rectangle(q(0, 0, .012, 1), fill=(40, 37, 36)); w = q(.22, .25, .78, .74); r = rs.rand(); d.rectangle(q(.19, .22, .81, .77), fill=(150, 145, 138)); d.rectangle(w, fill=(12, 14, 20))
            if r < swiatla:
                k = [(255, 190, 96), (255, 168, 70), (255, 208, 140), (255, 120, 60), (120, 165, 255)][rs.choice(5, p=[.38, .27, .2, .08, .07])]; f.rectangle(w, fill=k)
                g_ = Image.new('L', (T, T), 0); gd = ImageDraw.Draw(g_); 
                fir = tuple(int(v * .62) for v in k); s = rs.uniform(.08, .2); [f.polygon([(x + a * T, y + .25 * T), (x + b_ * T, y + .25 * T), (x + c_ * T, y + .74 * T), (x + a * T, y + .74 * T)], fill=fir) for a, b_, c_ in ((.22, .22 + s + .06, .22 + s * .5), (.78, .78 - s - .06, .78 - s * .5))]
                if rs.rand() < .22: X = rs.uniform(.40, .60); f.ellipse(q(X - .055, .38, X + .055, .51), fill=(14, 5, 4)); f.polygon([(x + (X - .12) * T, y + .74 * T), (x + (X - .10) * T, y + .54 * T), (x + X * T, y + .49 * T), (x + (X + .10) * T, y + .54 * T), (x + (X + .12) * T, y + .74 * T)], fill=(14, 5, 4))
                elif rs.rand() < .4: X = rs.uniform(.34, .66); f.ellipse(q(X - .05, .28, X + .05, .36), fill=(255, 244, 214))
            elif r < swiatla + .12: f.rectangle(w, fill=(10, 9, 14)); d.rectangle(w, fill=(26, 28, 36))
            for L, fi_ in ((d, (165, 160, 150)), (f, (0, 0, 0))): L.rectangle(q(.49, .25, .515, .74), fill=fi_); L.rectangle(q(.22, .36, .515, .378), fill=fi_)
            d.rectangle(q(.17, .77, .83, .80), fill=(120, 116, 110)); d.polygon([(x + .2 * T, y + .8 * T), (x + .8 * T, y + .8 * T), (x + .76 * T, y + .97 * T), (x + .25 * T, y + .92 * T)], fill=None)
            if balk and kol[i]: d.rectangle(q(.06, .66, .94, .97), fill=[(92, 60, 48), (60, 74, 70), (96, 84, 56)][i % 3]); f.rectangle(q(.06, .66, .94, .97), fill=(0, 0, 0)); [d.rectangle(q(a / 12 + .06, .66, a / 12 + .068, .97), fill=(30, 26, 24)) for a in range(11)]
    im.filter(ImageFilter.GaussianBlur(.6)).save(D + plik + '.png'); ee = np.asarray(e.filter(ImageFilter.GaussianBlur(.8))).astype(float); ee = ee * 1. + .20 * np.asarray(e.filter(ImageFilter.GaussianBlur(T * .16))).astype(float); Image.fromarray(ee.clip(0, 255).astype('u1')).save(D + plik + '_e.png')
if __name__ == '__main__':
    oko('okoL', .045, .055, 3); oko('okoP', -.045, .055, 8); elewacja('el1', 14, 7, 1); elewacja('el2', 10, 9, 5, swiatla=.30); elewacja('el3', 5, 8, 9, swiatla=.22, balk=False); elewacja('elB', 20, 7, 21, T=200, swiatla=.42)
    a = [Image.open(D + n).convert('RGB').resize((500, 500 if 'oko' in n else 250)) for n in ('okoL.png', 'okoL_e.png', 'elB.png', 'elB_e.png')]; o = Image.new('RGB', (2000, 500)); [o.paste(q, (i * 500, 0)) for i, q in enumerate(a)]; o.save('/tmp/claude-0/s/730368322119/scratchpad/ban/t.png')
