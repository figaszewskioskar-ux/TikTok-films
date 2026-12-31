from rdzen import *
czysto(); ustawienia(1000, 700, 10); tlo('#8090a8', '#c8c8c8', .5)
def mk(pl, waga=.3, **k):
    p = 'female' if pl == 'k' else 'male'; d = {f'caucasian-{p}-old': 1., f'universal-{p}-old-averagemuscle-averageweight': 1 - waga, f'universal-{p}-old-averagemuscle-maxweight': waga}
    for a, w in k.items(): d[a] = w
    return d
for i, (pl, w, x) in enumerate((('k', .5, -.28), ('m', .0, .28))):
    C = Cialo(mk(pl, w), .1 * 0 + 1., 1.35); F, FT = C.sciany(); g = pusty('g'); g.location = (x, 0, 0); obiekt('c', C.v, F, FT, C.d['T'], m_zwykly('#c08a70', .5), g, 2)
    for e in ('helper-l-eye', 'helper-r-eye'): f, ft = C.sciany(e); obiekt('o', C.v, f, ft, C.d['T'], m_zwykly('#f0f0f0', .2), g, 2)
    print(pl, C.v[C.g('body')].min(0), C.v[C.g('body')].max(0), 'bark', C.jo['upperarm01.L'], C.jo['lowerarm01.L'], C.jo['wrist.L'], 'oko', C.v[C.g('helper-l-eye')].mean(0), np.ptp(C.v[C.g('helper-l-eye')], 0))
lampa('AREA', (-.9, -1.2, .9), 14, '#ffffff', .4, (0, 0, .1)); lampa('AREA', (1.2, .3, .6), 20, '#a8c0ff', .4, (0, 0, .1)); kamera((0, -2.2, .14), (0, 0, .1), 85, False); zrob('/tmp/claude-0/s/730368322119/scratchpad/g.png')
