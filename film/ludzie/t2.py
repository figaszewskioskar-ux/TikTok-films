from rdzen import *
czysto(); ustawienia(1500, 1300, 6); tlo('#8090a8', '#c8c8c8', .5); bpy.context.scene.render.film_transparent = False
d = {'caucasian-male-old': 1., 'universal-male-old-averagemuscle-averageweight': 1}
E = ['mouth-open', 'mouth-parling', 'mouth-retraction', 'mouth-pursing', 'mouth-protusion', 'mouth-corner-puller', 'mouth-elevation', 'mouth-depression', 'mouth-compression', 'mouth-eversion', 'mouth-upward-retraction', 'mouth-part-later', 'mouth-depression-retraction', 'eyebrows-*-up', 'eyebrows-*-down', 'eyebrows-*-inner-up', 'eyebrows-*-extern-up', 'eye-*-closure', 'eye-*-slit', 'eye-*-opened-up', 'nose-*-elevation', 'nose-compression', 'JAW', 'JAW2']
m = m_zwykly('#c08a70', .5); b = m_zwykly('#f0f0f0', .2); mz = m_zwykly('#e8d8b0', .3); mj = m_zwykly('#b04040', .4)
for i, e in enumerate(E):
    k = dict(d); R = {}
    if e.startswith('JAW'): R = {'jaw': obrot((1, 0, 0), .4 if e == 'JAW' else .7)}
    elif '*' in e: k['expr/' + e.replace('*', 'left')] = k['expr/' + e.replace('*', 'right')] = 1.
    else: k['expr/' + e] = 1.
    C = Cialo(k, 1., 1.35); v = C.skin(C.v, C.W, C.poza(R)); F, FT = C.sciany('body', C.gm > .3); g = pusty('g'); g.location = ((i % 6 - 2.5) * .24, 0, -(i // 6) * .30); obiekt('c', v, F, FT, C.d['T'], m, g, 1)
    for n, mt in (('helper-l-eye', b), ('helper-r-eye', b), ('helper-upper-teeth', mz), ('helper-lower-teeth', mz), ('helper-tongue', mj)): f, ft = C.sciany(n); obiekt('o', v, f, ft, C.d['T'], mt, g, 1)
lampa('SUN', (0, 0, 0), 2.5, '#ffffff', .2, (.6, .8, -.6)); c = kamera((0, -9, -.31), (0, 0, -.31), 250, False); zrob('/tmp/claude-0/s/730368322119/scratchpad/g.png')
