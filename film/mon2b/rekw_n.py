"""puszka po duńskich ciastkach z pieniędzmi, banknoty, autobus, przystanek, karton"""
from sceny import *; import sety as _SE
TN = os.path.dirname(os.path.abspath(__file__)) + '/tex_n/'
def m_nota(): return m_obraz(TN + 'banknot.png', .75, ems=.10)
def nota(rodzic=None, w=.15, fal=.02, z=0, nx=14, ny=5):
    """banknot w płaszczyźnie xz (przód w stronę -y), lekko pofalowany"""
    h = w / 2; u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing='ij'); o = siatka('nota', wyg(u, v, w, h, fal, z), siec(nx, ny), m_nota(), uv=np.stack([u, v], -1).reshape(-1, 2), rodzic=rodzic); o['w'] = w; return o
def wyg(u, v, w, h, fal, f): return np.stack([(u - .5) * w, fal * np.sin(u * 5.2 + f) * (.6 + .4 * v) + fal * .4 * np.sin(v * 3 + f * 1.7), (v - .5) * h], -1).reshape(-1, 3)
def faluj(o, w, fal, f, nx=14, ny=5): u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing='ij'); ustaw(o, wyg(u, v, w, w / 2, fal, f))
def puszka(rodzic=None, r=.118, h=.105):
    """okrągła niebieska puszka bez marki, otwarta, z plikami banknotów; karteczka NA POGRZEB z czterech stron"""
    g = pusty('puszka', rodzic); n = m_zwykly('#1f4fa8', .22, met=.35, lak=.9, szumk=.03); zl = m_zwykly('#e3b84e', .25, met=.9); wn = m_zwykly('#c9c4b4', .3, met=.8)
    toczone('pu', [(0, 0), (r * .98, 0), (r, .006), (r, h), (r * .97, h), (r * .965, .01), (0, .012)], n, 56, rodzic=g); [toczone('puz', [(r * 1.003, a), (r * 1.018, a + .004), (r * 1.018, a + .010), (r * 1.003, a + .014)], zl, 56, rodzic=g) for a in (.0, h - .014)]
    m = m_obraz(TN + 'etykieta.png', .85, ems=.12)
    for k in range(3):
        a0 = k * 2 * pi / 3 + pi; A = np.linspace(-.80, .80, 18); u, v = np.meshgrid(np.linspace(0, 1, 18), [0, 1], indexing='ij'); q = a0 + A[:, None].repeat(2, 1); Z = .020 + v * (h - .040); siatka('etyk', np.stack([(r + .0025) * np.sin(q), -(r + .0025) * np.cos(q), Z], -1).reshape(-1, 3), siec(18, 2), m, uv=np.stack([u, v], -1).reshape(-1, 2), rodzic=g)
    rs = np.random.RandomState(7); g['n'] = 1
    for i in range(20):
        a = rs.rand() * 6.28; q = .075 * rs.rand() ** .5; o = nota(g, .135, .012, rs.rand() * 6); o.location = (q * math.cos(a), q * math.sin(a), h - .004 + .035 * rs.rand()); o.rotation_euler = (rs.uniform(-.5, .5), rs.uniform(-.55, .55) + (pi / 2 if i % 2 else .2), rs.rand() * 6.28)
    w = pusty('wieko', g, (0, r * 1.02, h * .35)); toczone('wi', [(0, .012), (r * 1.03, .012), (r * 1.045, .006), (r * 1.045, -.016), (r * 1.03, -.016), (r * 1.02, .004), (0, .006)], n, 48, rodzic=w); w.rotation_euler = (-1.25, 0, 0); return g
class Lecace:
    """banknoty wyrywane z puszki pędem roweru: tor każdego policzony z czasu"""
    def __init__(s, n=14, okres=.14, zi=3, w=.15, zycie=1.5, wiatr=(-.9, 0, .0)): s.o = [nota(None, w, .022, i) for i in range(n)]; s.n, s.ok, s.zy, s.wi, s.zi, s.w = n, okres, zycie, V(*wiatr), zi, w
    def ustaw(s, t, zrodlo):
        """zrodlo(t) → punkt w świecie"""
        k0 = math.floor(t / s.ok)
        for i, o in enumerate(s.o):
            k = k0 - ((k0 - i) % s.n); t0 = k * s.ok; u = t - t0; H = lambda q: hsh(k * 3.7 + q * 11.3 + s.zi)
            if u > s.zy or u < 0: o.scale = (1e-4,) * 3; continue
            p = V(*zrodlo(t0)); v = s.wi + V((H(1) - .5) * .5, (H(2) - .5) * 1.5 - .35, .75 + .75 * H(3)); q = (1 - math.exp(-1.7 * u)) / 1.7; z = p[2] + v[2] * q * 1.25 - .42 * u * u; o.location = (p[0] + v[0] * q * 1.6 + .10 * math.sin(u * 6 + H(4) * 6), p[1] + v[1] * q, max(.07, z)); o.rotation_euler = (H(5) * 6 + u * (3 + 5 * H(6)), H(7) * 6 + u * 2.2, H(8) * 6 + u * (2 + 3 * H(9))); o.scale = (min(1, u / .06 + .2),) * 3
def autobus(x, y):
    """mały autokar z epoki, własny, bez marki; przód w stronę +x, drzwi od strony -y"""
    g = pusty('bus', None, (x, y, 0)); kr = m_zwykly('#efe6cf', .25, lak=.9, szumk=.04); cz = m_zwykly('#c23a2e', .25, lak=.9, szumk=.04); gu = m_zwykly('#1b1b1e', .7); ch = m_zwykly('#d2d2d6', .18, met=1.); sz = m_zwykly('#27333c', .06, lak=1.); ca = m_swieci('#ffce86', 1.5); L, W_, H_ = 7.2, 2.3, 2.75
    pudlo('dol', L, W_, 1.00, cz, (-L / 2, 0, .85), faz=.10, rodzic=g, seg=5); pudlo('gora', L - .06, W_ - .04, 1.55, kr, (-L / 2 - .01, 0, 1.98), faz=.24, rodzic=g, seg=7); rura('listwa', [(-L + .1, -W_ / 2 - .005, 1.34), (-.1, -W_ / 2 - .005, 1.34)], .022, ch, 10, rodzic=g); rura('zderz', krzywa([(-.25, -W_ / 2 - .03, .48), (.06, -W_ / 2 + .10, .48), (.08, 0, .48), (.06, W_ / 2 - .10, .48), (-.25, W_ / 2 + .03, .48)], 30), .065, ch, 14, rodzic=g)
    for i in range(5):   # okna boczne (drzwi z przodu)
        X = -2.0 - i * 1.02; pudlo('ok', .92, .02, .78, gu, (X, -W_ / 2 + .012, 1.92), faz=.008, rodzic=g); pudlo('os', .84, .02, .70, ca, (X, -W_ / 2 + .004, 1.92), faz=.006, rodzic=g); kula('zag', 1, m_zwykly('#3a2a26', .9), g, (X + .1, -W_ / 2 - .0005, 1.72), (.16, .012, .20), 20) if i in (1, 3) else None
    pudlo('dr', 1.0, .03, 2.05, gu, (-.92, -W_ / 2 + .008, 1.42), faz=.01, rodzic=g); pudlo('dw', .86, .03, 1.92, m_swieci('#ffdd9a', 2.6), (-.92, -W_ / 2 + .0, 1.42), faz=.01, rodzic=g); [pudlo('sch', .84, .05, .05, gu, (-.92, -W_ / 2 - .02 - .03 * j, .62 - .2 * j), rodzic=g) for j in range(2)]; [pudlo('skrz', .05, .42, 1.95, cz, (-.92 + q * .47, -W_ / 2 - .20, 1.42), (0, 0, q * .15), .01, g) for q in (-1, 1)]; rura('por', [(-.92, -W_ / 2 - .03, .8), (-.92, -W_ / 2 - .03, 2.2)], .018, ch, 10, rodzic=g)
    pudlo('psz', .03, 1.94, .98, sz, (-.010, 0, 1.72), (0, -.03, 0), .02, g); pudlo('pslup', .035, .05, .98, gu, (-.006, 0, 1.72), (0, -.03, 0), .01, g); [rura('wyc', [(.012, q * .5, 1.27), (.012, q * .5 + .35, 1.75)], .010, gu, 8, rodzic=g) for q in (-1, 1)]
    for z_, (a, b) in (('led', (2.05, .44)),): pudlo('ledr', .05, a + .08, b + .08, gu, (.0, 0, 2.46), faz=.02, rodzic=g); plaszcz('led', [(.030, -a / 2, 2.46 - b / 2), (.030, a / 2, 2.46 - b / 2), (.030, a / 2, 2.46 + b / 2), (.030, -a / 2, 2.46 + b / 2)], m_obraz(TN + 'led.png', .5, ems=3.2), rodzic=g)
    pudlo('ledb', 2.5, .04, .50, gu, (-3.1, -W_ / 2 - .0, 2.50), faz=.02, rodzic=g); plaszcz('led2', [(-3.1 - 1.2, -W_ / 2 - .025, 2.28), (-3.1 + 1.2, -W_ / 2 - .025, 2.28), (-3.1 + 1.2, -W_ / 2 - .025, 2.72), (-3.1 - 1.2, -W_ / 2 - .025, 2.72)], m_obraz(TN + 'led.png', .5, ems=3.2), rodzic=g)
    for q in (-1, 1): kula('lam', 1, m_swieci('#fff0c8', 9), g, (.02, q * .80, .80), (.05, .15, .15), 24); toczone('lamr', [(.15, 0), (.18, .01), (.18, .05), (.15, .05)], ch, 28, (-.01, q * .80, .80), g, (0, pi / 2, 0)); kula('kier', 1, m_swieci('#ff9a2a', 2.5), g, (.03, q * 1.02, .80), (.03, .04, .09), 14); rura('lus', krzywa([(-.05, q * 1.08, 2.2), (.22, q * 1.28, 2.25), (.24, q * 1.30, 2.0)], 12), .014, gu, 8, rodzic=g); pudlo('lu', .05, .20, .36, gu, (.24, q * 1.30, 1.88), faz=.02, rodzic=g)
    [pudlo('krat', .02, 1.0, .03, ch, (.012, 0, .68 + j * .07), rodzic=g) for j in range(4)]
    for X in (-1.95, -5.6): toczone('ko', [(0, -.12), (.30, -.12), (.44, -.10), (.47, -.04), (.47, .04), (.44, .10), (.30, .12), (0, .12)], gu, 40, (X, -W_ / 2 + .10, .47), g, (pi / 2, 0, 0)); toczone('fe', [(0, .03), (.10, .05), (.14, .02), (.26, .0), (.29, .03)], ch, 32, (X, -W_ / 2 - .03, .47), g, (pi / 2, 0, 0)); toczone('nad', [(.50, -.03), (.57, -.03), (.57, .03), (.50, .03)], gu, 40, (X, -W_ / 2 + .0, .47), g, (pi / 2, 0, 0))
    lampa('AREA', (-.92, -W_ / 2 - .5, 1.5), 22, '#ffd08a', .8, (-.92, -W_ / 2 - 2.5, .2), rodzic=g); return g
def przystanek(x, y, rot=0.):
    g = pusty('prz', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); rura('sl', [(0, 0, 0), (0, 0, 2.5)], .035, m_zwykly('#6f757a', .4, met=.6), 14, rodzic=g); pudlo('tab', .66, .04, .82, m_zwykly('#3a3d42', .5), (0, -.03, 2.12), faz=.02, rodzic=g); plaszcz('ta', [(-.31, -.055, 1.73), (.31, -.055, 1.73), (.31, -.055, 2.51), (-.31, -.055, 2.51)], m_obraz(TN + 'przystanek.png', .6, ems=.35), rodzic=g); return g
def karton(rodzic=None, w=.34, h=.215, gl=.17):
    g = pusty('karton', rodzic); m = m_zwykly('#b98a56', .85, szumk=.10, bump=.1); d = m_zwykly('#7d5730', .9); pudlo('k', w, gl, h, m, (0, 0, 0), faz=.004, rodzic=g); pudlo('wn', w * .94, gl * .9, .006, d, (0, 0, h / 2 + .002), rodzic=g); plaszcz('kn', [(-w / 2 + .004, -gl / 2 - .002, -h / 2 + .004), (w / 2 - .004, -gl / 2 - .002, -h / 2 + .004), (w / 2 - .004, -gl / 2 - .002, h / 2 - .004), (-w / 2 + .004, -gl / 2 - .002, h / 2 - .004)], m_obraz(TN + 'karton.png', .85), rodzic=g)
    for (x, y, a, b, r) in ((0, -gl / 2 - .035, w, .075, (.35, 0, 0)), (0, gl / 2 + .03, w, .075, (-.5, 0, 0)), (-w / 2 - .035, 0, .075, gl, (0, .4, 0)), (w / 2 + .035, 0, .075, gl, (0, -.4, 0))): pudlo('kl', a, b * (.55 if y < 0 else 1), .005, m, (x, y, h / 2 + (-.012 if y < 0 else .012)), r, .001, g)
    return g
