"""zbliżenia: z.py Postać 'ustawienia' kamera:plik …  kamery: przod, trzy, profil, tyl, cala, calat, dlon"""
from obsada2 import *
S_ = '/tmp/claude-0/s/730368322119/scratchpad/'; W = int(os.environ.get('W', 700)); czysto(); ustawienia(W, int(W * 1.2), int(os.environ.get('SP', 6))); c_ = bpy.context.scene.cycles; c_.diffuse_bounces = c_.glossy_bounces = 1; c_.max_bounces = 3; bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 2
tlo('#7088b0', '#b8c0cc', .5); P = globals()[sys.argv[1]](); m = eval(sys.argv[2]); r = m.pop('rece', []); P.glowa(**m); [P.reka(*a) for a in r]
lampa('AREA', (-.75, -1.0, .85), 11, '#ffe6cc', .45, (0, 0, .1)); lampa('AREA', (.9, .5, .6), 14, '#9cbcff', .4, (0, 0, .1)); lampa('AREA', (.8, -.9, .1), 2.2, '#b8ccff', .7, (0, 0, .1)); lampa('AREA', (-.8, -2.2, -.2), 16, '#fff0e0', 1., (0, 0, -.7))
KM = dict(przod=((.05, -1.2, .15), (0, -.02, .12), 120), trzy=((.80, -.95, .20), (0, -.03, .12), 120), profil=((1.25, -.10, .15), (0, -.05, .12), 120), tyl=((.95, .8, .2), (0, 0, .10), 110), cala=((.7, -5.2, -.3), (0, 0, -.68), 78), calat=((-3.4, 4.0, -.3), (0, 0, -.68), 78), dlon=((.15, -1.5, .1), (0, -.15, -.30), 95))
for a in sys.argv[3:]: k, f = a.split(':'); c, t, mm = KM[k]; kamera(c, t, mm, False); zrob(S_ + f)
