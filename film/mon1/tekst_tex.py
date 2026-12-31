"""tekstury rekwizytów: koc, zeszyt (strony i okładka), kapeć"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter; import math, os
T = '../blend3d/tex/'; F = lambda s, w=600: (lambda f: (f.set_variation_by_axes([w]), f)[1])(ImageFont.truetype('fonty/Caveat.ttf', s))
def kr(n, pal, w=512):
    im = Image.new('RGB', (w, w), pal[0]); d = ImageDraw.Draw(im, 'RGBA')
    for a, b, k in pal[1]: d.rectangle((a, 0, b, w), fill=k); d.rectangle((0, a, w, b), fill=k)
    im.save(T + n)
kr('koc.png', ('#8c3a34', [(40, 200, (30, 60, 52, 150)), (260, 280, (235, 200, 90, 220)), (330, 350, (240, 232, 214, 200)), (400, 480, (24, 36, 60, 130))]))
kr('kapec.png', ('#5d6f8a', [(0, 128, (30, 40, 66, 150)), (256, 384, (30, 40, 66, 150)), (180, 196, (240, 226, 190, 200)), (436, 452, (200, 70, 60, 220))]))
def strona(n, L, ile=1e9):
    im = Image.new('RGB', (900, 1200), '#f4eeda'); d = ImageDraw.Draw(im)
    for y in range(150, 1180, 74): d.line((0, y, 900, y), fill='#a9c4dc', width=3)
    d.line((110, 0, 110, 1200), fill='#d98a8a', width=3); k = 0
    for i, (t, s, c) in enumerate(L):
        t2 = t[:max(0, int(ile - k))]; k += len(t); d.text((130, 150 + i * 74 - s * .80), t2, font=F(s, 700), fill=c)
    im.save(T + n)
A = '#22408a'; R = '#b02a2a'
strona('zesz_l.png', [('PONIEDZIAŁEK', 74, R), ('7:15 listonosz. Spóźniony.', 66, A), ('9:40 Kowalska – dywan!', 66, A), ('11:02 ktoś trzaska drzwiami', 66, A), ('13:30 obiad', 66, A), ('14:00 domofon naprawiony', 66, A), ('14:05 domofon nie działa', 66, A), ('', 60, A), ('WTOREK', 74, R), ('6:14  zzz…', 66, A), ('9:00 pobudka', 66, A), ('', 60, A)])
PR = [('ŚRODA', 74, R), ('8:20 gołębie. Trzy.', 66, A), ('17:45 pies Nowaka szczeka', 66, A), ('', 60, A), ('21:09', 92, R), ('Osobnik uzbrojony', 88, A), ('w warzywo.', 88, A)]
strona('zesz_p.png', PR[:4])
N = sum(len(t) for t, *_ in PR[4:]); b = sum(len(t) for t, *_ in PR[:4])
for i in range(N + 1): strona(f'zesz_p{i:02d}.png', PR, b + i)
strona('zesz_a.png', PR + [('AGRESYWNY!!!', 96, R)]); print(N)
im = Image.new('RGB', (900, 1200), '#2f5d50'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 90, 1200), fill='#1d3a32'); d.rounded_rectangle((190, 240, 780, 560), 24, fill='#f4eeda', outline='#c9a24a', width=8); d.text((485, 330), 'RAPORTY', font=F(150, 700), fill=R, anchor='mm'); d.text((485, 460), 'klatka III i okolice', font=F(72, 700), fill=A, anchor='mm'); im.save(T + 'zesz_ok.png')
