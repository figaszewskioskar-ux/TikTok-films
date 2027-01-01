import sys; from sceny import *
k = sys.argv[1]; czysto(); ustawienia(540, 960, int(os.environ.get('SP', 6))); bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 4; c_ = bpy.context.scene.cycles; c_.diffuse_bounces = c_.glossy_bounces = 1; c_.max_bounces = 3
S = '/tmp/claude-0/s/730368322119/scratchpad/'
if k == 'okno': p = okno('hz', hx=-.34, zx=.36); kDwa(); p.halina(4, 'zlozone', yaw=.2, pitch=.1, us=dict(open=.9, wide=.4), brew=.3); p.zdzisiek(4, 'zlozone', yaw=-.2, pitch=.1, us={}, brew=.2, brewl=-.4)
else: d = dol(); sw_mar(); kamera((MX + .3, MY + 2.6, 2.3), (MX, MY, 1.25), 42, (MX, MY, 1.5), 4.); d.mariusz(4, 'woła', us=dict(open=.9))
zrob(S + f't_{k}.png')
