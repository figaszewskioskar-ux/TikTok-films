import sys; from rowerzysci import *
S = 'proby/ob_'; czysto(); ustawienia(560, 420, 8); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 2; tlo(sila=1.1); plaszcz('g', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], m_zwykly('#6a6660', .9))
lampa('AREA', (-2.5, -3, 3.2), 160, '#ffe0b8', 1.4, (0, 0, .9)); lampa('AREA', (3, -1, 2), 50, '#a0b8ff', 1.4, (0, 0, .9)); w = sys.argv[1]
R = Rower('#7d6a3c'); R.jedz(-1.0, 0, -.75, 1.0); X = dict(k=ksiadzR, m=mamaR, z=zdzisiekR)[w](); X.na_rowerze(R, .5, usta=dict(open=.5), brew=.4, szer=.5)
if w == 'z': G = garnek(X.M.gl.g, 1.2); G.location = (0, .04, .34); p = pelargonia(R.kier); p.location = (0, -.19, .24); q = walizka(R.g); q.location = (0, .54, .575)
Y = dict(k=ksiadzR, m=lambda: mamaR(False), z=zdzisiekR)[w](); Y.stoi(1.1, .2, .3); Y.M.glowa(usta=dict(open=.3)); w_dol(Y.M)
kamera((.1, -5.2, 1.5), (.1, 0, .95), 60, False); zrob(S + w + '.png')
