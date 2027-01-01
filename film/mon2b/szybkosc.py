import sys, resource, time; from ujecia_t import *
czysto(); ustawienia(540, 960, 3); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 1; c = s.cycles; c.diffuse_bounces = c.glossy_bounces = 1; c.max_bounces = 3; c.use_adaptive_sampling = False; an, R, op = U['H06'][2](); print('wątki', s.render.threads, s.render.threads_mode, 'krzywe', bpy.context.scene.cycles_curves.shape, 'transp', c.transparent_max_bounces, 'caustics', c.caustics_reflective, 'lampy', len([o for o in s.objects if o.type == 'LIGHT']), flush=True)
def m(n):
    a = resource.getrusage(resource.RUSAGE_SELF).ru_utime; zrob(f'proby/sz_{n}.png'); print(n, round(resource.getrusage(resource.RUSAGE_SELF).ru_utime - a, 1), flush=True)
an(7.8); m('0'); m('baza')
s.cycles_curves.shape = 'RIBBONS'; s.cycles_curves.subdivisions = 2; m('wstazki')
c.use_denoising = False; m('bez_odszumiania'); c.use_denoising = True
c.transparent_max_bounces = 4; c.use_light_tree = False; m('bez_drzewa')
