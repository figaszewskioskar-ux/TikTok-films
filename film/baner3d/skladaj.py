"""mgła, księżycowa poświata, bloom, cząstki, ziarno: skladaj.py A|B pion|poziom wyjście.png"""
import sys, os, numpy as np; from PIL import Image, ImageFilter; from tex import fr
D = os.path.dirname(os.path.abspath(__file__)); V, U, WY = sys.argv[1:4]; PI = U == 'pion'; W, H = (1080, 1920) if PI else (2560, 1440); q = f'{D}/tmp/{V}_{U}'
x = np.asarray(Image.open(q + '.png').convert('RGB').resize((W, H), Image.LANCZOS)).astype('f4') / 255; m = np.asarray(Image.open(q + '_m.png').convert('RGB').resize((W, H), Image.BILINEAR)).astype('f4') / 255
from scipy.ndimage import gaussian_filter, zoom
def bl(a, s):
    k = max(1, int(s / 4)); w, h = W // k, H // k
    def f(c):
        q = Image.fromarray(np.ascontiguousarray(c, 'f4')).resize((w, h), Image.BOX); return np.asarray(Image.fromarray(gaussian_filter(np.asarray(q), s / k)).resize((W, H), Image.BICUBIC))
    return f(a) if a.ndim == 2 else np.dstack([f(a[..., i]) for i in range(3)])
gl, po, na = m[..., 0] * 120, m[..., 1], m[..., 2]; niebo = np.clip((m[..., 0] - .93) / .06, 0, 1); yy, xx = np.mgrid[0:H, 0:W]; u, v = xx / W, yy / H
cx, cy = (.5, .285) if PI else (.378, .485); HOR = {('A', 1): .80, ('A', 0): .74, ('B', 1): .455, ('B', 0): .655}[(V, int(PI))]
a = 1 if PI else W / H; rr = np.hypot((u - cx) * (W / H) * (1.0 if PI else .62), (v - cy)); pos = np.exp(-(rr / (.34 if PI else .42)) ** 2); pos2 = np.exp(-(rr / (.62 if PI else .75)) ** 2)
N_ = 2048; cw = int(N_ * (.24 if PI else .85)); wy_ = lambda q: np.asarray(Image.fromarray(q[:, 300:300 + cw].astype('f4')).resize((W, H), Image.BICUBIC)); n1 = wy_(fr(N_, N_, 4.2, 4, 1.95)); n2 = wy_(fr(N_, N_, 9, 12, 1.8))
chm = np.clip(.5 + .28 * n1 + .16 * n2, 0, 1.3)
kol = lambda *c: np.array(c, 'f4')
tl = kol(.055, .008, .018) + pos2[..., None] * chm[..., None] * kol(.46, .030, .055) + (pos * chm ** 1.6)[..., None] * kol(.62, .10, .09); fi = np.arctan2(v - cy, (u - cx) * W / H); ram = np.convolve(np.tile(np.random.RandomState(3).randn(720), 3), np.hanning(16) / 8, 'same')[720:1440]; pr = np.clip(ram[((fi / 2 / np.pi) % 1 * 720).astype(int) % 720], 0, 2); tl += (bl(pr.astype('f4'), 5) * pos2 * np.clip(rr * 3, 0, 1) * .16)[..., None] * kol(1, .16, .16)
x = x * (1 - niebo[..., None]) + tl * niebo[..., None]
# mgła w głębi
g0, g1 = (15, 75) if V == 'A' else (22, 62); f = np.clip((gl - g0) / (g1 - g0), 0, 1) ** 1.1 * po * (1 - niebo); dol = np.exp(-((v - HOR - .01) / (.10 if V == 'A' else .06)) ** 2) if V == 'A' else np.clip((v - .80) / .16, 0, 1); mg = np.clip(f * (.42 + .30 * chm) + dol * np.clip((gl - 9) / 16, 0, 1) * po * .40 * chm, 0, .86); mk = kol(.40, .045, .07) * (.55 + .9 * pos2[..., None]) + kol(.10, .02, .03); x = x * (1 - mg[..., None]) + mk * mg[..., None]
if V == 'B': 
    k = np.exp(-((v - HOR + .012) / .035) ** 2) * np.clip(.35 + .5 * n2, 0, 1) * (1 - na) * .42 * (gl > 36); x = x * (1 - k[..., None]) + kol(.52, .07, .09) * k[..., None]
# cień napisu
cz = bl(np.roll(na, (int(H * .010), int(H * .004)), (0, 1)), H * .008); cz2 = bl(na, H * .030); x *= (1 - np.clip(cz * .72 + cz2 * .55, 0, .86) * (1 - na))[..., None]
# bloom
j = np.clip(x - .62, 0, 1); cr = np.clip(x[..., :1] - x[..., 1:2] * 1.5 - .25, 0, 1) * x; b = bl(j, H * .006) * .55 + bl(j, H * .022) * .5 + bl(j, H * .06) * .45 + bl(cr, H * .018) * .55 + bl(cr, H * .05) * .6; x = 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(b, 0, .9) * kol(1, .72, .68))
# pył i iskry
rs = np.random.RandomState(6); py = np.zeros((H, W), 'f4')
for i in range(260 if not PI else 170):
    X, Y = rs.randint(6, W - 6), rs.randint(6, H - 6); R = rs.choice([1, 1, 2, 3]); py[Y - R:Y + R, X - R:X + R] = rs.uniform(.25, 1)
py = bl(py, 1.4) + bl(py, 6) * 2.5; x += (py * (1 - na) * .6)[..., None] * kol(1, .38, .26)
vg = 1 - .62 * np.clip((np.hypot((u - .5) * 1.25, (v - .5) * 1.12) - .38) / .42, 0, 1) ** 1.6; x *= (vg + (1 - vg) * na * .8)[..., None]
x = np.clip(x, 0, 1); x = x + .10 * (x - .5) * 4 * x * (1 - x); x += rs.randn(H, W, 1) * .014; Image.fromarray((np.clip(x, 0, 1) * 255).astype('u1')).save(WY)
