"""kolor, poświata, winieta i napis: python3 wykoncz.py wej wyj [słowo] [duże=1]"""
import sys, os, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
TU = os.path.dirname(os.path.abspath(__file__))
def kolor(im, sat=1.16, kon=1.06, wi=.20):
    a = np.asarray(im.convert('RGB')).astype('f4') / 255; h, w = a.shape[:2]; j = np.clip((a.max(2, keepdims=True) - .80) / .20, 0, 1) * a; g = np.asarray(Image.fromarray((j * 255).astype('u1')).filter(ImageFilter.GaussianBlur(w * .018))).astype('f4') / 255; g2 = np.asarray(Image.fromarray((j * 255).astype('u1')).filter(ImageFilter.GaussianBlur(w * .05))).astype('f4') / 255; a = 1 - (1 - a) * (1 - .15 * g * [1, .88, .70]) * (1 - .13 * g2 * [1, .85, .62]); l = a @ np.array([.3, .59, .11]); a = l[..., None] + (a - l[..., None]) * sat; a = (a - .5) * kon + .5 + np.array([.012, .002, -.012]); y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x / w - .5) * 1.0, (y / h - .5) * 1.05); a = a * (1 - wi * np.clip((r - .36) / .36, 0, 1) ** 1.6)[..., None]; return Image.fromarray((a.clip(0, 1) * 255).astype('u1'))
def napis(im, t, sk=1., y=.731):
    """jedno słowo: żółtozielone #E3FD00, czarny obrys, miękki cień, środek na 73% wysokości"""
    W, H = im.size; f = ImageFont.truetype(f'{TU}/fonty/Lexend.ttf', int(W * .082 * sk)); f.set_variation_by_axes([780]); wx = f.getbbox('x', anchor='ls'); yy = H * y + (wx[3] - wx[1]) / 2; x = W / 2; ob = int(W * .0095 * sk ** .5); c = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).text((x + W * .005, yy + W * .006), t, font=f, anchor='ms', fill=(0, 0, 0, 190), stroke_width=ob, stroke_fill=(0, 0, 0, 190)); c = c.filter(ImageFilter.GaussianBlur(W * .003)); im = Image.alpha_composite(im.convert('RGBA'), c); ImageDraw.Draw(im).text((x, yy), t, font=f, anchor='ms', fill=(227, 253, 0), stroke_width=ob, stroke_fill=(8, 8, 4)); return im.convert('RGB')
def ped(im, sila=.05, c=(.5, .50), r0=.30):
    """rozmycie pędu: od środka na zewnątrz, twarze zostają ostre"""
    W, H = im.size; a = np.asarray(im.convert('RGB')).astype('f4'); s = a * 0; n = 14
    for i in range(n): k = 1 - sila * i / n; x, y = W * c[0] * (1 - k), H * c[1] * (1 - k); s += np.asarray(im.convert('RGB').transform((W, H), Image.AFFINE, (k, 0, x, 0, k, y), Image.BICUBIC)).astype('f4')
    Y, X = np.mgrid[0:H, 0:W]; d = np.hypot((X / W - c[0]) * .9, (Y / H - c[1]) * 1.25); m = np.clip((d - r0) / .22, 0, 1)[..., None]; return Image.fromarray((a * (1 - m) + s / n * m).clip(0, 255).astype('u1'))
def cieplo(im):
    """złota mgiełka u góry po prawej, lekko podniesione czernie"""
    a = np.asarray(im.convert('RGB')).astype('f4') / 255; h, w = a.shape[:2]; Y, X = np.mgrid[0:h, 0:w]; d = np.hypot(X / w - .95, (Y / h - .32) * 1.5); g = np.exp(-(d / .55) ** 2)[..., None]; a = .018 + a * .982; a = 1 - (1 - a) * (1 - .15 * g * np.array([1., .80, .50])); return Image.fromarray((a.clip(0, 1) * np.array([1.02, 1., .955]) * 255).clip(0, 255).astype('u1'))
if __name__ == '__main__':
    im = Image.open(sys.argv[1]); im = ped(im) if os.environ.get('PED') else im; im = kolor(im); im = cieplo(im) if os.environ.get('PED') else im; im = napis(im, sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 1.) if len(sys.argv) > 3 else im; im.save(sys.argv[2], quality=95)
