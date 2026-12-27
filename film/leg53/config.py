"""LEGENDY GROZY · ZŁOTA KACZKA (2D) — deszczowa Tamka, zalany loch, sto dukatów i brzęk monet spod kaptura."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'kaczka': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8}), 'zebrak': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'dziadek': 'highpass=f=80,acompressor=threshold=-20dB:ratio=2', 'kuba': 'highpass=f=110', 'kaczka': 'asetrate=48000*0.93,aresample=48000,highpass=f=90,aecho=0.7:0.6:90|210:0.4|0.25', 'zebrak': 'highpass=f=80,aecho=0.5:0.4:60:0.15'}
TEMPO = {'lektor': 1.1}
PRZERWY = {('hak', 0.05): {0: .1}, ('promo', 1.55): {0: .16}, ('promo', 5.5): {0: .16, 1: .2}}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'kaczka': 1.25, 'zebrak': 1.15}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d + (1.0 if n == 'glowa' and d > 0 else 0), 2)  # głowa: pierwsza sekunda to oddany dukat
SEG = [
    ['hak', 0.05, '[low, intriguing, fast] W Warszawie pomoc biednemu może zniszczyć Ci życie — w jeden wieczór.'],
    ['hak', 4.15, '[tense whisper, fast] Szewc ostrzegał: nikomu ani grosza.'],
    ['karta', 0.2, '[tense] To jest Złota Kaczka.'],
    ['karta', 2.15, '[whispering] Zaklęta królewna.'],
    ['skad', 0.2, 'Warszawa, ulica Tamka. Pod starym pałacem jest zalany loch. [whispering] A w nim… ona.'],
    ['warsztat', 0.2, '[gravelly, low, warning] Jak zejdziesz po sto dukatów, nie wolno ci oddać nikomu ani grosza. [frightened whisper] Nikomu.', 'dziadek'],
    ['buty', 0.2, 'Kuba miał dziurawe buty. I własny plan.'],
    ['buty', 2.7, '[cocky, amused] Sto dukatów? Dawaj!', 'kuba'],
    ['schody', 0.2, '[tense, quiet] Zszedł w nocy. Schody kończyły się w czarnej wodzie.'],
    ['woda', 0.2, '[whispering] Coś wypłynęło. Nie kwakało.'],
    ['woda', 3.2, '[trembling whisper] Słychać było tylko… brzęk monet.'],
    ['oferta', 0.4, '[cold, slow, sweet, seductive whisper] Wydaj wszystko do północy. Tylko… na siebie.', 'kaczka'],
    ['oferta', 5.6, '[whispering] A na każdym dukacie… była czyjaś twarz.'],
    ['zakupy', 0.2, '[lighter, ironic] Kupił nowe buty. Trzy pizze. A sakiewka… wciąż była pełna.'],
    ['bramy', 0.2, '[tense, building] Im bliżej północy, tym więcej dłoni. W każdej bramie.'],
    ['zegar', 0.2, '[urgent] Minuta do północy. Wydał prawie wszystko. [whispering] Został jeden dukat.'],
    ['zebrak', 1.8, '[weak, trembling, old, begging whisper] Daj grosz, synku… Jeden grosz.', 'zebrak'],
    ['promo', 0.1, '[friendly, natural] Chcesz robić takie filmy?'],
    ['promo', 1.55, '[friendly, natural] Warsztat Grozy. Do końca grudnia czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 5.5, '[friendly, cheeky] Możesz zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['glowa', 0.1, '[quiet, heavy] I Kuba… dał.'],
    ['glowa', 1.2, '[whispering, slow] Żebrak podniósł głowę. A spod kaptura…'],
    ['glowa', 5.6, '[breathless whisper] …brzęk monet.'],
    ['epilog', 0.2, '[whispering] Mówi się, że rano pod Tamką stały tylko nowe buty. Pełne wody.'],
    ['epilog', 4.6, '[whispering] Dziadek zszedł policzyć dukaty. Zawsze było ich sto.'],
    ['epilog', 8.9, '[chilling whisper] Teraz… jest sto jeden.'],
    ['end', 0.7, '[creepy, slow, amused whisper] Masz może… drobne?', 'kaczka'],
    ['wybor', 0.3, '[serious] Dajesz żebrakowi ten grosz? A — nie. B — tak.'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -15), (T('hak', 6), -12), (T('karta', 2.1), -14), (T('skad'), -24), (T('warsztat'), -30), (T('warsztat', 5), -22), (T('buty'), -34), (T('schody'), -20), (T('woda'), -17), (T('woda', 4.5), -11), (T('oferta'), -18), (T('oferta', 5.4), -12), (T('zakupy'), -34), (T('bramy'), -18), (T('bramy', 5), -9), (T('zegar'), -14), (T('zebrak'), -17), (T('zebrak', 5.4), -7), (T('promo', .05), -60), (T('glowa', -.1), -60), (T('glowa'), -15), (T('glowa', 4.2), -7), (T('glowa', 4.35), -18), (T('glowa', 5.9), -4), (T('ciemnosc'), -60), (T('epilog'), -26), (T('epilog', 8.8), -14), (T('end'), -20), (T('end', 3.2), -18), (T('end', 3.4), -60), (T('end', 3.78), -60), (T('end', 3.82), -9), (T('wybor'), -34), (END, -40)),
        'drone': _K((0, -12), (T('skad'), -20), (T('warsztat'), -28), (T('buty'), -30), (T('schody'), -14), (T('oferta'), -14), (T('zakupy'), -32), (T('bramy'), -16), (T('zegar'), -13), (T('zebrak', 5.4), -8), (T('promo', .05), -46), (T('glowa', -.1), -46), (T('glowa'), -13), (T('glowa', 5.9), -4), (T('ciemnosc'), -60), (T('epilog'), -20), (T('epilog', 8.8), -12), (T('end'), -13), (T('end', 3.2), -13), (T('end', 3.4), -60), (T('end', 3.78), -60), (T('end', 3.82), -7), (T('wybor'), -30), (END, -34)),
        'deszcz': _K((0, -90), (T('hak', 2.1), -90), (T('hak', 2.2), -12), (T('hak', 4.1), -22), (T('karta'), -90), (T('skad', -.05), -90), (T('skad'), -9), (T('warsztat'), -23), (T('buty'), -10), (T('schody', -.05), -12), (T('schody'), -34), (T('zakupy', -.05), -40), (T('zakupy'), -12), (T('bramy'), -10), (T('zebrak'), -13), (T('promo'), -90), (T('glowa', -.05), -90), (T('glowa'), -13), (T('glowa', 4.4), -24), (T('ciemnosc'), -90), (END, -90)),
        'kapanie': _K((0, -10), (T('hak', 2.1), -10), (T('hak', 2.2), -90), (T('schody', -.05), -90), (T('schody'), -6), (T('oferta', 5), -10), (T('zakupy'), -90), (T('epilog', -.05), -90), (T('epilog'), -12), (T('epilog', 4.4), -6), (T('end'), -12), (T('wybor'), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('schody', 2.6), -90), (T('schody', 3), -10), (T('woda', 4.4), -5), (T('oferta'), -90), (T('bramy', 2), -90), (T('bramy', 2.5), -9), (T('zegar'), -6), (T('zebrak'), -12), (T('zebrak', 5.4), -3), (T('promo'), -90), (T('glowa', -.05), -90), (T('glowa'), -9), (T('glowa', 4.2), -3), (T('glowa', 4.35), -90), (T('glowa', 4.8), -5), (T('glowa', 6), -2), (T('ciemnosc'), -90), (T('end', .4), -90), (T('end', .8), -8), (T('end', 3.3), -5), (T('end', 3.4), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.03, 'hit_low', -2), (.05, 'sting', -12), (.1, 'monety', -10), (1.25, 'moneta', -3), (T('hak', 2.16), 'hit_low', -3), (T('hak', 4.11), 'hit_low', -2), (T('hak', 4.0), 'whoosh', -10)] + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'buty', 'zakupy')]
EXTRA += [(T('karta', 2.12), 'sting', -7), (T('karta', 2.12), 'hit_low', -2), (T('karta', 2.6), 'monety', -8), (T('skad', 2.9), 'whoosh', -8), (T('skad', 3.7), 'hit_low', -5), (T('warsztat', .1), 'dzwonek_ding', -20), (T('buty', .5), 'tap', -6), (T('buty', 1.5), 'tap', -6)]
EXTRA += [(T('schody', t), 'tap', -8) for t in (.3, .8, 1.3, 1.8, 2.3)] + [(T('schody', 3.4), 'hit_low', -6), (T('woda', .6), 'riser', -13), (T('woda', 1.7), 'hit_low', -3), (T('woda', 4.62), 'hit_low', -1), (T('woda', 4.62), 'sting', -9), (T('woda', 4.65), 'monety', -1), (T('oferta', 3.0), 'hit_low', -5), (T('oferta', 4.9), 'monety', -8), (T('oferta', 5.4), 'whoosh', -8), (T('oferta', 6.6), 'hit_low', -3), (T('oferta', 6.6), 'moneta', -5)]
EXTRA += [(T('zakupy', .1), 'dzwonek_ding', -10), (T('zakupy', 2.6), 'boom', -10), (T('zakupy', 3.6), 'whoosh', -10), (T('zakupy', 3.9), 'monety', -8)] + [(T('bramy', .55 + .55 * k), 'hit_low', -10 + k) for k in range(6)] + [(T('bramy', .55 + .55 * k), 'whoosh', -14) for k in range(6)] + [(T('zegar', .05), 'dzwon_wies', -8), (T('zegar', 1.92), 'trzask_metal', -10), (T('zegar', 3.3), 'moneta', -2), (T('zebrak', 1.7), 'hit_low', -5), (T('zebrak', 3.9), 'riser', -8)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 1.5), 'whoosh', -8), (T('promo', 1.65), 'dzwonek_ding', -12), (T('promo', 5.4), 'whoosh', -8), (T('promo', 6.5), 'tap', 2), (T('promo', 7.3), 'dzwonek_ding', -10), (T('promo', 8.1), 'hit_low', -5), (T('promo', 9.35), 'tasma_start', -5)]
EXTRA += [(round(ST['glowa'] + .38, 2), 'moneta', 0), (T('glowa', 2.2), 'hit_low', -5), (T('glowa', 3.1), 'monety', -9), (T('glowa', 4.48), 'hit_low', -1), (T('glowa', 4.48), 'sting', -8), (T('glowa', 5.2), 'monety', 0), (T('glowa', 6.06), 'jolt', 0), (T('glowa', 6.06), 'sting', 0), (T('glowa', 6.06), 'krzyk_b', -8), (T('glowa', 6.06), 'hit_low', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('ciemnosc', .5), 'moneta', -8)]
EXTRA += [(T('epilog', 4.4), 'hit_low', -7), (T('epilog', 7.6), 'whoosh', -9), (T('epilog', 8.92), 'hit_low', -1), (T('epilog', 8.92), 'sting', -10), (T('epilog', 9.4), 'moneta', -6), (T('epilog', 9.85), 'moneta', -5), (T('epilog', 11.4), 'moneta', -8), (T('end', 2.4), 'monety', -10), (T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -5), (T('end', 3.82), 'monety', -2), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5), (T('wybor', 4.4), 'moneta', -3)]
