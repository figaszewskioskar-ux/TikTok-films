import sys, time; from postac import *
czysto(); ustawienia(540, 720, 12); tlo('#8090a8', '#d8c8b8', .6)
kto = sys.argv[1] if len(sys.argv) > 1 else 'halina'
import obsada; g = obsada.GL[kto](None)
u = [dict(), dict(open=.8, wide=.2), dict(open=.5, round=.9), dict(smile=.9, open=.25)][int(sys.argv[2]) if len(sys.argv) > 2 else 0]; g.set(usta=u, brew=.3)
lampa('AREA', (-.6, -.9, .7), 14, '#ffe0b8', .5, (0, 0, 0)); lampa('AREA', (.9, -.3, .4), 8, '#88a8ff', .6, (0, 0, 0)); lampa('AREA', (.2, .9, .8), 16, '#ffd8a0', .5, (0, 0, 0))
kamera((.16, -1.25, .03), (0, 0, .0), 85, False); a = time.time(); zrob(sys.argv[3] if len(sys.argv) > 3 else '/tmp/claude-0/s/730368322119/scratchpad/g.png'); print('czas', time.time() - a)
