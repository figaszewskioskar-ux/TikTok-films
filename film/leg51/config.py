"""LEGENDY GROZY · SKARBNIK (2D) — familok nad starą kopalnią, marka nr 13 i puste miejsce na zdjęciu."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'gleb': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'skarbnik': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'dziadek': 'highpass=f=80', 'gleb': 'highpass=f=180,lowpass=f=3400,aecho=0.7:0.6:140|310|520:0.5|0.35|0.2', 'skarbnik': 'asetrate=48000*0.84,aresample=48000,atempo=1.12,aecho=0.7:0.5:80|180:0.35|0.2'}
TEMPO = {'lektor': 1.1}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'gleb': 1.15, 'skarbnik': 1.2}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['karta', 0.2, '[tense] To jest Skarbnik. Śląski duch kopalń.'],
    ['karta', 3.3, '[whispering] Wyprowadzi cię z ciemności. Ale zawsze bierze zapłatę.'],
    ['familok', 0.2, 'Śląsk. Dom dziadka stoi nad starą kopalnią.'],
    ['zdjecie', 0.2, 'Na ścianie wisiało zdjęcie. Dwunastu górników. I jedno puste miejsce.'],
    ['dziadek', 0.2, '[serious, low voice] Pod ziemią nie gwiżdż, synek. Bo Skarbnik pomyśli, że go wołasz.', 'dziadek'],
    ['schody', 0.2, 'Poszedłem do piwnicy. Tylko po węgiel.'],
    ['gwizd', 0.2, '[whispering] Bałem się. Więc zagwizdałem.'],
    ['odgwizd', 1.7, '[whispering] I ktoś odgwizdał. Zza ściany.'],
    ['sciana', 1.4, '[tense] Cegły runęły. Za nimi był stary chodnik.'],
    ['glos', 0.2, '[calling from far away] Kuba! Chodź tu, synek!', 'gleb'],
    ['glos', 2.6, '[whispering] Głos dziadka. Z głębi kopalni.'],
    ['promo', 0.1, 'Stop. Chcesz robić takie filmy?'],
    ['promo', 2.1, 'Do trzydziestego pierwszego grudnia: czterdzieści dziewięć pięćdziesiąt. Od stycznia: sześćdziesiąt dziewięć.'],
    ['promo', 8.5, 'Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['chodnik', 0.2, '[tense] Szedłem za głosem. Aż w ciemności zapaliło się zielone światło.'],
    ['lampa', 0.4, '[whispering] Szedł prosto na mnie. Bez odgłosu kroków.'],
    ['twarz', 0.3, '[deep, slow, menacing whisper] Nie idź tam, synku.', 'skarbnik'],
    ['przepasc', 0.2, '[tense] Uniósł lampę.'],
    ['przepasc', 1.9, '[calling, sweet] Kuba… jeszcze jeden krok.', 'gleb'],
    ['przepasc', 4.2, '[whispering] Tam nie było dziadka. Ani podłogi.'],
    ['strop', 0.3, '[urgent] Strop pękł. Biegłem, aż zobaczyłem schody.'],
    ['marka', 0.5, '[whispering] W dłoni miałem górniczą markę. Numer trzynaście.'],
    ['dziadek2', 2.1, '[frightened, slow] Tę markę dostaje ten… kto ma do niego wrócić.', 'dziadek'],
    ['puste', 0.3, '[whispering] Spojrzałem na zdjęcie. Puste miejsce… zniknęło.'],
    ['epilog', 0.3, '[whispering] Mówi się, że Skarbnik ratuje każdego. I dla każdego ma już markę.'],
    ['wybor', 0.4, '[serious] Kogo budzimy następnego? A czy B?'],
    ['wybor', 4.9, '[deep, slow, creepy whisper] Zagwiżdż… jeszcze raz.', 'skarbnik'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -20), (T('karta', 3.3), -13), (T('familok'), -30), (T('zdjecie'), -28), (T('dziadek'), -26), (T('schody'), -24), (T('gwizd', 1.9), -40), (T('odgwizd'), -34), (T('odgwizd', 1.5), -14), (T('sciana'), -14), (T('glos'), -20), (T('glos', 4.7), -10), (T('promo', .05), -60), (T('chodnik', -.1), -60), (T('chodnik'), -18), (T('lampa'), -14), (T('lampa', 4.8), -7), (T('twarz'), -18), (T('przepasc'), -14), (T('przepasc', 4), -9), (T('strop'), -10), (T('marka'), -26), (T('dziadek2'), -22), (T('puste'), -18), (T('puste', 3.9), -7), (T('puste', 6.5), -3), (T('ciemnosc'), -60), (T('epilog'), -24), (T('wybor'), -26), (T('wybor', 6.9), -8), (T('wybor', 8.2), -60), (END, -60)),
        'drone': _K((0, -16), (T('familok'), -26), (T('dziadek'), -24), (T('schody'), -20), (T('sciana'), -12), (T('glos'), -18), (T('promo', .05), -46), (T('chodnik', -.1), -46), (T('chodnik'), -14), (T('lampa', 4.8), -8), (T('twarz'), -16), (T('strop'), -8), (T('marka'), -24), (T('puste'), -16), (T('puste', 6.5), -6), (T('ciemnosc'), -60), (T('epilog'), -20), (T('wybor'), -22), (T('wybor', 7), -8), (T('wybor', 8.2), -60), (END, -60)),
        'wind': _K((0, -40), (T('familok', -.05), -40), (T('familok'), -13), (T('zdjecie'), -34), (T('chodnik', -.05), -60), (T('chodnik'), -20), (T('przepasc', 1.7), -12), (T('strop'), -30), (T('marka'), -60), (END, -60)),
        'ogien': _K((0, -90), (T('zdjecie', -.05), -90), (T('zdjecie'), -20), (T('schody'), -90), (T('marka', -.05), -90), (T('marka'), -20), (T('puste', 3.9), -30), (T('puste', 4), -90), (END, -90)),
        'kapanie': _K((0, -90), (T('schody', -.05), -90), (T('schody'), -16), (T('gwizd'), -12), (T('glos', 4.7), -12), (T('promo'), -90), (T('chodnik', -.05), -90), (T('chodnik'), -10), (T('strop', -.05), -12), (T('strop'), -90), (END, -90)),
        'dudnienie': _K((0, -90), (T('sciana', .5), -90), (T('sciana', .9), -6), (T('sciana', 2.4), -20), (T('glos'), -90), (T('przepasc', 4.4), -90), (T('przepasc', 6.3), -8), (T('strop'), -3), (T('strop', 2.6), -10), (T('strop', 4.3), -30), (T('marka'), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('odgwizd', 1), -90), (T('odgwizd', 1.4), -8), (T('sciana'), -10), (T('glos', 4.7), -4), (T('promo'), -90), (T('chodnik', -.05), -90), (T('chodnik'), -12), (T('lampa', 4.8), -2), (T('twarz'), -10), (T('przepasc', 6), -4), (T('strop'), -90), (T('puste', -.1), -90), (T('puste'), -10), (T('puste', 6.5), -1), (T('ciemnosc'), -90), (T('wybor', 4), -90), (T('wybor', 4.5), -8), (T('wybor', 8), -3), (T('wybor', 8.2), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.05, 'hit_low', -5)] + [(T(n), 'hit_low', -11) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'strop')]
EXTRA += [(T('karta', 3.36), 'sting', -7), (T('karta', 3.36), 'hit_low', -2), (T('zdjecie', 1.7), 'hit_low', -8), (T('zdjecie', 4.0), 'hit_low', -4), (T('schody', 1.6), 'pstryk', -6), (T('schody', 3.1), 'pstryk', -6), (T('schody', .3), 'kroki_beton', -10), (T('gwizd', 2.05), 'gwizd_kuba', -2), (T('odgwizd', .1), 'gwizd_dol', 2), (T('odgwizd', 2.7), 'zgrzyt', -14)]
EXTRA += [(T('sciana', .9), 'lawina', -3), (T('sciana', .9), 'kamien', 0), (T('sciana', .92), 'hit_low', 0), (T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.1), 'whoosh', -8), (T('promo', 2.3), 'dzwonek_ding', -12), (T('promo', 6.1), 'hit_low', -5), (T('promo', 8.5), 'whoosh', -8), (T('promo', 10.4), 'tap', 2), (T('promo', 11.0), 'dzwonek_ding', -10), (T('promo', 11.5), 'hit_low', -5), (T('promo', 12.3), 'tasma_start', -5)]
EXTRA += [(T('chodnik', .1), 'kroki_beton', -9), (T('chodnik', 3.0), 'sting', -11), (T('chodnik', 3.0), 'hit_low', -3), (T('lampa', .2), 'lancuch', -14), (T('lampa', 2.4), 'lancuch', -10), (T('lampa', 1.0), 'riser', -10), (T('twarz', .03), 'jolt', -3), (T('twarz', .03), 'hit_low', 0), (T('twarz', .03), 'sting', -4), (T('przepasc', 1.7), 'kamien', -5), (T('przepasc', 1.7), 'hit_low', -1), (T('strop', .03), 'lawina', 0), (T('strop', .03), 'hit_low', 0), (T('strop', .5), 'kamien', -2), (T('strop', 1.5), 'kamien', -2), (T('strop', 1.97), 'dzwonek_ding', -8), (T('strop', 1.97), 'hit_low', -1), (T('strop', 2.62), 'door_bang', -6)]
EXTRA += [(T('marka', 1.0), 'dzwonek_ding', -14), (T('marka', 1.0), 'hit_low', -4), (T('dziadek2', .3), 'wdech', -6), (T('puste', 1.0), 'riser', -9), (T('puste', 4.05), 'jolt', 0), (T('puste', 4.05), 'sting', -1), (T('puste', 4.05), 'hit_low', 0), (T('puste', 4.8), 'gwizd_dol', -3), (T('ciemnosc', .05), 'hit_low', 0)] + [(T('epilog', .38 * k + .2), 'tap', -5) for k in range(12)] + [(T('epilog', 5.6), 'hit_low', -1), (T('epilog', 5.6), 'lancuch', -9), (T('wybor', .3), 'hit_low', -5), (T('wybor', .6), 'hit_low', -5), (T('wybor', 4.0), 'gwizd_dol', -5), (T('wybor', 5.6), 'riser', -7), (T('wybor', 7.18), 'jolt', 0), (T('wybor', 7.18), 'sting', 0), (T('wybor', 7.18), 'krzyk_b', -6), (T('wybor', 7.18), 'hit_low', 0)]
