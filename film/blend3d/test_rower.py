import sys; from rower import *
S = '/tmp/claude-0/s/730368322119/scratchpad/r_'; czysto(); ustawienia(620, 440, 10); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 2; tlo(sila=1.1); plaszcz('g', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], m_zwykly('#6a6660', .9))
lampa('AREA', (-2.5, -3, 3.2), 160, '#ffe0b8', 1.4, (0, 0, .9)); lampa('AREA', (3, -1, 2), 50, '#a0b8ff', 1.4, (0, 0, .9))
R = Rower(); M = MamaR(); R.jedz(-1.05, 0, -.75, 1.0); M.na_rowerze(R, .5, usta=dict(open=.8), brew=.6, szer=.6)
K = Kurier(); K.g.location = (.55, .1, 1.5); K.nogi(); K.glowa(pitch=.05, usta=dict(open=.1), spoj=(.5, 0)); p = pelargonia(K.g); p.location = (.0, -.36, -.42); K.reka('p', (-.13, -.33, -.32), 'chwyt', (.3, -.8, .2), (-.8, 0, .4), (-1, .3, -.6)); K.reka('l', (.13, -.33, -.32), 'chwyt', (-.3, -.8, .2), (.8, 0, .4), (1, .3, -.6))
N = MamaR(gar=False); N.stoi(1.5, .2, .3); N.M.glowa(usta=dict(open=.3)); [N.M.reka(q, (z * .33, -.1, -.5), 'piesc', (0, -.2, -1), (z, 0, 0), (z, .5, 0)) for q, z in (('p', -1), ('l', 1))]
h = herbatnik(); h.location = (0, -1.2, .2); h.scale = (3,) * 3
kamera((.1, -5.2, 1.5), (.1, 0, .88), 60, False); zrob(S + 'a.png')
