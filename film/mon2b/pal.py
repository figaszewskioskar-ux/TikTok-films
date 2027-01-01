import sys; import ujecia_r as UR; from ujecia_t import *
# warianty dłoni na jednym kadrze
W = [((-.15, -.36, .25), (.35, 1., -.55), .45, (-.3, .5, 1)), ((-.15, -.40, .25), (.5, .8, -.8), .75, (-1., .3, .5)), ((-.16, -.42, .27), (.5, .8, -.8), .35, (-1., 0, .2))]
i = int(sys.argv[1]); n, lk, g_, gz = W[i]; czysto(); ustawienia(360, 640, 4); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 1; c_ = s.cycles; c_.max_bounces = 3; c_.diffuse_bounces = c_.glossy_bounces = 1
p = okH(szer=False); kH_(.03, -1.02, .50, .49, 34, -.34); t = 1.3; hal(p, t, 'x', us=krz(t, 1.3), pitch=-.16, brew=.8, brewk=.45, szer=1., wych=.20); rekaS(p.H, 'l', (OX + .24, -.17, OZ + .16), 'luz', (-.3, -1, -.1), (0, -.3, 1), (1, .1, -.5)); palec(p, t, n, lk=lk, gora=g_, gz=gz); zrob(f'proby/pal{i}.png')
