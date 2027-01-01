"""Kadr haka: dzieciaki biegną uliczką z tortem. python hak3.py szer próbki plik"""
import sys, time, ludek; from ulica import *
t0 = time.time(); Z_ = .74
class Ludek(ludek.Ludek):
    def __init__(s, loc=(0, 0, 0), rot=0., skin='a', sz=1., pochyl=0.): super().__init__((loc[0] * Z_, loc[1] * Z_, loc[2] * Z_), rot, skin, sz * Z_, pochyl)
ludek.ollie3.__globals__['Ludek'] = Ludek; W, SP, PL = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; czysto(); ustawienia(W, W * 16 // 9, SP); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; niebo2(); ulica(); swiatlo()
def bieg(f): a = np.sin(f); return ((.15 + .75 * a, .35 + .55 * max(0, -a) + .2), (.15 - .75 * a, .35 + .55 * max(0, a) + .2))
o = ollie3((.05, .2, .10), .06, .16, bieg(1.2), mina='radosc', um=1.15); o.gl.rotation_euler = (-.16, .05, -.03); o.reka(-1, (-.80, -.18, 3.28), (1, -.2, .1)); o.reka(1, (.80, -.18, 3.32), (1, -.2, .1)); t = ciastko(o.g, (0, -.16, 3.62), 1.42); t.rotation_euler = (.10, .07, .3)
def dziecko(x, y, kol, pas, spod, wl, typ, skin, f, mina, sz=1., rot=0., rece=0, but='#f1ece0', znak=None, z=1, **k):
    L = Ludek((x, y, float(H(y * Z_)) / Z_ + .08 + .05 * (z % 3)), rot, skin, sz, .15); L.tors(kol, pas); L.nogi(spod, but, bieg(f), krotkie=z % 3 != 1); L.fryz(wl, typ, z, .75); L.twarz(mina, brw=wl, rzesy=typ == 'dlugie', **k); a = np.sin(f); L.gl.rotation_euler = (-.12, .06 * (-1) ** z, .1 * (-1) ** z)
    if znak: [blok('pa', 1.226, .626, .09, mata(znak, .2), L.g, (0, 0, zz), f=.01) for zz in (1.55, 1.80, 2.05)]
    if rece == 1: L.reka(-1, (-1.25, -.25, 3.2), (1, .3, 0)); L.reka(1, (1.2, -.3, 3.25), (1, .3, 0))
    elif rece == 2: L.reka(-1, (-1.0, .45 * a - .3, 1.55)); L.reka(1, (1.25, -.35, 3.2), (1, .3, 0))
    else: L.reka(-1, (-.85, -.85 * max(a * -1, .1) - .1, 1.75 + .3 * max(-a, 0))); L.reka(1, (.85, -.85 * max(a, .1) - .1, 1.75 + .3 * max(a, 0)))
    return L
dziecko(-2.15, 1.3, '#3f78b8', '#f4efe2', '#8a6a44', '#a8622a', 'krotkie', 'e', 2.4, 'smiech', .97, .12, 0, z=2, patrz=(.4, 0))
dziecko(2.15, 1.5, '#f6f0e2', '#2f8f5a', '#3a5a8a', '#1c1210', 'loki', 'd', .5, 'radosc', .98, -.10, 1, '#2f74b8', '#2f8f5a', z=4)
dziecko(-1.15, 3.3, '#d85a8a', '#fff', '#4a6a9a', '#5a2a14', 'dlugie', 'a', 1.0, 'radosc', .94, .05, 1, z=5) if 0 else dziecko(-1.15, 3.3, '#d85a8a', '#f4efe2', '#4a6a9a', '#5a2a14', 'dlugie', 'a', 1.0, 'radosc', .94, .05, 1, z=5)
dziecko(1.2, 3.6, '#4a9a78', '#f4efe2', '#6a5a4a', '#2a1a12', 'krotkie', 'c', 2.7, 'smiech', 1.02, -.05, 2, z=7)
dziecko(-2.7, 4.8, '#e8862e', '#f4efe2', '#54608a', '#1a1210', 'loki', 'b', .9, 'szok', .9, .15, 2, z=8)
dziecko(2.75, 5.2, '#8a68c0', '#f4efe2', '#4a6a5a', '#c88a3a', 'dlugie', 'e', 2.2, 'smiech', .92, -.1, 0, z=10)
# mieszkańcy przy domach
for i, (x, y, r) in enumerate(((-4.5, 6.2, .9), (4.6, 4.2, -.9), (4.5, 10.2, -.7), (-4.4, 10.5, .7), (4.7, 13.2, -.8))):
    L = Ludek((x * .93, y, float(H(y * Z_)) / Z_ + .32), r, 'eacbd'[i], (1.14, 1.1, 1.12, 1.1, 1.14)[i]); L.tors(('#f2ead8', '#7a9a5a', '#a04a3a', '#5a78a0', '#d8a84a')[i], '#f4efe2'); L.nogi(('#5a4a3a', '#3a4a6a', '#6a5a4a')[i % 3], '#3a2a22', krotkie=False); L.fryz(('#e8e4da', '#3a2418', '#1c1210', '#8a5a2a', '#2a1a12')[i], ('krotkie', 'dlugie', 'loki', 'krotkie', 'dlugie')[i], 20 + i, .6); L.twarz('smiech'); L.reka(-1, (-1.2, -.3, 3.15), (1, .3, 0)); L.reka(1, (.95, -.5, 1.45))
rs = np.random.RandomState(4)
for i in range(70): p = (rs.uniform(-3.4, 3.4), rs.uniform(-3, 9), rs.uniform(.4, 5.2)); w = rs.uniform(.03, .05); u, v = np.meshgrid(np.linspace(-1, 1, 4), (-.6, .6), indexing='ij'); o = siatka('kf', np.stack([u * w, v * w, .4 * w * np.cos(u * 2.4)], -1).reshape(-1, 3), siec(4, 2), mat(('#e0452e', '#f4b72a', '#2f8f5a', '#fff3dc', '#2f74b8')[i % 5], .6)); o.location = p; o.rotation_euler = rs.rand(3) * 6
kamera((.45, -6.1, 2.25), (-.05, 3., 2.0), 22, (0, -.2, 2.), 1.8, .03); print('budowa', time.time() - t0); zrob(PL); print('GOTOWE', time.time() - t0)
