import sys, time; from obsada import *
czysto(); ustawienia(540, 760, 20); tlo('#8090a8', '#d8c8b8', .6); kto = sys.argv[1]; S = '/tmp/claude-0/s/730368322119/scratchpad/'
p = dict(halina=Halina, zdzisiek=Zdzisiek, mariusz=Mariusz, mama=Mama)[kto]()
if kto in ('halina', 'mama'): p.reka('p', (-.08, -.30, -.36), 'luz', (.9, -.3, 0), (0, -.3, 1), (-1, .2, -.6)); p.reka('l', (.10, -.27, -.33), 'luz', (-.9, -.35, 0), (0, -.3, 1), (1, .2, -.6)); p.glowa(yaw=.2, pitch=.05, usta=dict(open=.5, wide=.3), brew=.4, spoj=(.2, 0))
elif kto == 'zdzisiek': p.reka('p', (-.22, -.28, -.18), 'wskaz', (0, -.4, 1), (0, 1, .4), (-.8, .4, -.8)); p.reka('l', (.16, -.28, -.40), 'chwyt', (-.8, -.5, .1), (0, -.6, 1), (.9, .3, -.5)); p.glowa(yaw=-.2, usta=dict(open=.2), brew=.2)
else: p.reka('p', (-.17, -.24, -.02), 'plask', (.35, -.2, 1), (-.8, .5, .2), (-1, .2, -.6)); p.reka('l', (.33, -.03, -.58), 'piesc', (0, -.1, -1), (1, 0, 0), (.5, .7, 0)); p.glowa(pitch=-.3, usta=dict(open=1., wide=.2), brew=.6, squint=.4)
lampa('AREA', (-1, -1.6, .9), 45, '#ffe0b8', .8, (0, 0, -.1)); lampa('AREA', (1.4, -.5, .4), 20, '#88a8ff', .8, (0, 0, -.1)); lampa('AREA', (.4, 1.2, .9), 45, '#ffd8a0', .7, (0, 0, 0))
c = sys.argv[2:] ; 
if kto == 'mariusz' and c: kamera((.5, -4.6, -.3), (0, 0, -.62), 75, False)
else: kamera((.2, -2.15, .1), (0, 0, -.10), 80, False)
a = time.time(); zrob(S + f'p_{kto}{"_c" if c else ""}.png'); print('czas', time.time() - a)
