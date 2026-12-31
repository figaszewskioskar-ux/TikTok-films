from obsada2 import *
S_ = '/tmp/claude-0/s/730368322119/scratchpad/'; W = int(os.environ.get('W', 700)); czysto(); ustawienia(W, int(W * 1.2), int(os.environ.get('SP', 14))); tlo('#7088b0', '#b8c0cc', .5); P = globals()[sys.argv[1]](); m = eval(sys.argv[3]) if len(sys.argv) > 3 else {}; r = m.pop('rece', []); P.glowa(**m); [P.reka(*a) for a in r]
lampa('AREA', (-.75, -1.0, .85), 11, '#ffe6cc', .45, (0, 0, .1)); lampa('AREA', (.9, .5, .6), 14, '#9cbcff', .4, (0, 0, .1)); lampa('AREA', (.8, -.9, .1), 2.2, '#b8ccff', .7, (0, 0, .1)); w = os.environ.get('KAM', 'twarz')
if w == 'twarz': kamera((.12, -1.35, .12), (0, 0, .10), 95, (0, -.13, .12), 5.6)
elif w == 'bok': kamera((1.1, -.9, .15), (0, 0, .10), 95, False)
elif w == 'oko': kamera((.10, -.9, .16), (0, 0, .13), 170, (0.04, -.13, .15), 8)
elif w == 'cala': kamera((.5, -5.2, -.35), (0, 0, -.62), 85, False)
else: kamera((.2, -2.4, .1), (0, 0, -.10), 75, False)
zrob(S_ + sys.argv[2])
