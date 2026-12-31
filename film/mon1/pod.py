"""kadry próbne: python pod.py numer [w h probki]"""
import time; from rezyser import *
q = sys.argv[1]; w, h, n = (int(x) for x in (sys.argv[2:5] + [540, 960, 24][len(sys.argv[2:5]):])); czysto(); ustawienia(w, h, n); oswietlenie(); a = time.time(); T = 1.0
def kluczowe(c, m=1.): lampa('AREA', V(*c) + V(-1.6, -2.0, .9), 26 * m, '#ffd2a0', .9, c); lampa('AREA', V(*c) + V(1.8, -1.2, .3), 12 * m, '#8fa8ff', 1.2, c)
if q in '14':
    blok(range(-3, 2), 4, pomin=((-1, 1),)); pokoj(); zaslona('fir', OX - .95, OX - .62, OZ, OZ + 1.42, .24, m_obraz('firanka.png', .9, (1, 1), alfa=True), 5, .03, marsz=.35); zaslona('fir', OX + .95, OX + .62, OZ, OZ + 1.42, .24, m_obraz('firanka.png', .9, (1, 1), alfa=True), 5, .03, marsz=.35); p = Para(); kluczowe((OX, -.1, OZ + .5))
    if q == '1': p.halina(T, 'wskaz', yaw=.25, pitch=.10, us=dict(open=.7, wide=.3), brew=.5, spoj=(-.1, .15), wsk=(.25, -.6, -.55)); p.zdzisiek(T, 'zlozone', yaw=-.45, brew=.35, spoj=(-.25, 0), us=dict(open=.1)); kamera((OX + .12, -2.5, OZ + .56), (OX, 0, OZ + .43), 54, (OX, -.05, OZ + .5), 2.2)
    else: p.halina(T, 'lornetka', yaw=.18, pitch=.18, us=dict(open=.35, wide=.5), brew=.5, usm=.2); p.zdzisiek(T, 'wskaz', yaw=-.3, pitch=0, spoj=(-.3, 0), us=dict(open=.3), brew=.2); kamera((OX - .50, -1.75, OZ + .50), (OX - .36, 0, OZ + .50), 50, (OX - .44, -.15, OZ + .5), 2.)
if q in '23':
    podworko(); blok(range(-4, 5), 5); wejscie(); d = Dol(0, -4.4, 0); 
    if q == '2': d.mariusz(T, 'woła', us=dict(open=1., wide=.2), squint=.3, brew=.5); lampa('SPOT', (-3, -8.5, 4.5), 700, '#ffc070', .15, (0, -4.4, 1.2), kat=.6); lampa('AREA', (2.5, -7, 2.5), 60, '#86a4ff', 1.5, (0, -4.4, 1.2)); kamera((.5, -9.2, 1.0), (.25, 0, 2.0), 40, (0, -4.4, 1.5), 1.8)
    else: d.mariusz(T, 'krocze', siku=1, us=dict(open=.8, wide=.6), brew=.7, brewk=-.6); lampa('SPOT', (-3, -8.5, 4.5), 900, '#ffc070', .15, (0, -4.4, 1.2), kat=.6); kamera((OX + .6, -.4, OZ + .5), (0, -4.5, .85), 55, (0, -4.4, 1.2), 3.)
print('budowa', round(time.time() - a, 1)); a = time.time(); S = '/tmp/claude-0/s/730368322119/scratchpad/'; zrob(S + f'k{q}.png'); print('klatka 1', round(time.time() - a, 1))
if len(sys.argv) > 5:
    a = time.time(); s = bpy.context.scene
    if q in '14': p.halina(1.1, 'zlozone'); p.zdzisiek(1.1)
    else: d.mariusz(1.1)
    print('poza', round(time.time() - a, 2)); a = time.time(); zrob(S + 'x.png'); print('klatka 2', round(time.time() - a, 1)); s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = .2, .8, .3, .8; a = time.time(); zrob(S + 'x.png'); print('wycinek 30%', round(time.time() - a, 1))
