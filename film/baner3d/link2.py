from link import *
D = os.path.dirname(os.path.abspath(__file__)); K = 2; W, H = 2640, 940
im = Image.new('RGB', (W, H), '#000'); d = ImageDraw.Draw(im)
def napis(t, fn, szer, y, kol, od=0.):
    f = ImageFont.truetype(fn, 200); L = lambda f: sum(f.getlength(c) + od * f.size for c in t) - od * f.size if od else f.getlength(t); f = ImageFont.truetype(fn, 200 * szer * K / L(f)); x = CX * K - L(f) / 2
    if od:
        for c in t: d.text((x, y * K), c, font=f, fill=kol, anchor='ls'); x += f.getlength(c) + od * f.size
    else: d.text((x, y * K), t, font=f, fill=kol, anchor='ls')
napis('Stara gwardia pamięta', D + '/Poppins-Medium.ttf', 500, 221, '#d6d6d6', .03); napis(T, D + '/Poppins-SemiBold.ttf', 722, 300, '#ffffff')
im.save(L + 'BANER_LINK_HASLO_2640x940.png'); r = im.resize((EW, EH), Image.LANCZOS); a = np.argwhere(np.asarray(r.convert('L')) > 40); print('x,y od', a.min(0)[::-1], 'do', a.max(0)[::-1]); profil(r, False).save(L + 'BANER_LINK_HASLO_podglad_profilu.jpg', quality=94)
