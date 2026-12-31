"""zbliżenia chwytów: walec, ołówek, płyta"""
import sys; sys.path += ['/home/user/TikTok-films/film/mon1']
from obsada2 import *; from chwyty import *
S_ = '/tmp/claude-0/s/730368322119/scratchpad/'; czysto(); ustawienia(620, 620, 12); tlo('#7088b0', '#b8c0cc', .7); H = globals()[sys.argv[1]](); H.glowa(); w = sys.argv[2]; c = V(-.22, -.32, -.05)
if w == 'walec': chwyc(H, 'p', c, (0, 0, 1), .026, (.9, -.45, .25), (-.45, -.9, 0), (-1, .1, -.6)); rura('w', [c + V(0, 0, z) for z in np.linspace(-.1, .1, 5)], .026, m_zwykly('#3f6f9a', .4), 24)
elif w == 'olowek':
    import rezyser as Rz; k = V(-.10, -.40, -.08); d = pisz(H, 'p', k, (.75, -.62, -.15), (-.45, -.25, .85), (-1, .1, -.6)); o = Rz.olowek(None); o.location = k; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y'); print(pioro_geo(H, 'p')); c = k + V(-.02, .02, .04); pudlo('p', .4, .3, .01, m_zwykly('#eeeee6', .8), k + V(0, 0, -.006))
lampa('AREA', (-.9, -1.2, .6), 9, '#fff4ea', .4, tuple(c)); lampa('AREA', (.6, -.8, .3), 4, '#9cbcff', .4, tuple(c)); K = [(-.35, -.75, .25), (.30, -.80, .10), (-.62, -.2, .15)][int(sys.argv[4])]; kamera(tuple(c + V(*K) * .62), tuple(c), 60, False); zrob(S_ + sys.argv[3])
