import sys; from ludek import *; from miasto import gront, niebo
czysto(); ustawienia(540, 675, 16); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; niebo(.5); gront(); k = sys.argv[1]
L = ollie3((0, 0, .12), .28, .12, ((.75, .35), (-.35, 1.1)), mina=k); L.reka(-1, (-.95, -.95, 2.15), (.6, .5, -.8)); L.reka(1, (1.05, .35, 1.35), (.5, 1, .2)); L.gl.rotation_euler = (-.06, 0, -.15)
lampa('SUN', (-6, -3.5, 4.2), 4.6, '#ffc888', .03, (0, 0, 1.5)); kamera(*(((.4, -7, 2.2), (0, 0, 1.85), 58, False) if len(sys.argv) < 3 else ((.2, -5, 2.9), (0, 0, 2.75), 95, False))); s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = .2; zrob(f'/tmp/claude-0/s/730368322119/scratchpad/p3_{k}.png')
