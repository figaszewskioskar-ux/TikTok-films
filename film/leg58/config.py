"""NASZA HISTORIA · PIERWSZY GOŚĆ ROKU (2D) — kto pierwszy przejdzie próg w Nowy Rok, ten zostaje na rok."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'tata': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'gosc': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'tata': 'highpass=f=80,acompressor=threshold=-20dB:ratio=2', 'gosc': 'asetrate=48000*0.95,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2, 'tata': 1.05, 'kuba': 1.06}
MAXP = {'lektor': .32, 'tata': .4, 'kuba': .34, 'gosc': .55}
PRZERWY = {}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'gosc': 1.35, 'tata': 1.05, 'kuba': 1.12}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[tense, warning, intense] Nigdy nie otwieraj pierwszy w Nowy Rok.', 'kuba'],
    ['hak', 2.35, '[frightened, whispering] Ja otworzyłem. On już… nie wyszedł.', 'kuba'],
    ['karta', 0.2, '[tense] To jest Bosy Gość.'],
    ['skad', 0.2, '[storytelling, quiet, tense] Nowy Rok, świt, leśniczówka taty.', 'kuba'],
    ['skad', 3.1, '[whispering, tense] Kto pierwszy przejdzie próg, zostaje na cały rok.', 'kuba'],
    ['znak', 0.2, '[whispering, tense] Poznasz go po starym kapelusiku.', 'kuba'],
    ['znak', 2.7, '[whispering, tense] I po mokrych śladach. Idą tylko do środka.', 'kuba'],
    ['zakaz', 0.2, '[storytelling, tense] Tata kazał mi nie otwierać.', 'kuba'],
    ['zakaz', 2.2, '[serious, warning, low] Pierwszy przez próg… zostaje na rok.', 'tata'],
    ['zakaz', 5.3, '[quiet, uneasy] I zasnął przy piecu.', 'kuba'],
    ['pukanie', 0.9, '[whispering, frightened] Obudziło mnie pukanie.', 'kuba'],
    ['pukanie', 3.6, '[whispering, creepy, slow, sing-song] Kuuuba…', 'gosc'],
    ['pukanie', 5.3, '[whispering, tense] Znał moje imię.', 'kuba'],
    ['otwiera', 0.2, '[tense, quiet] Więc… otworzyłem.', 'kuba'],
    ['otwiera', 2.6, '[confused, whispering] A na progu… nikogo.', 'kuba'],
    ['slady', 0.2, '[whispering, tense] Tylko mokre, bose ślady.', 'kuba'],
    ['slady', 3.4, '[whispering, frightened] Weszły do środka.', 'kuba'],
    ['stol', 0.2, '[whispering, tense] Na stole były trzy nakrycia. A nas jest… dwóch.', 'kuba'],
    ['blizej', 0.2, '[whispering, tense] Na porożu wisiał kapelusik.', 'kuba'],
    ['blizej', 2.8, '[whispering, tense] Ślady szły po schodach.', 'kuba'],
    ['blizej', 5.5, '[chilling whisper, slow] Prosto do mojego pokoju.', 'kuba'],
    ['gosc', 0.2, '[whispering, frightened] Ktoś leżał w moim łóżku.', 'kuba'],
    ['gosc', 4.7, '[whispering, creepy, slow, polite] Już zostaję… na twoim miejscu.', 'gosc'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['piernik', 0.2, '[urgent, worried] Trzeba wpuścić nowego pierwszego gościa!', 'tata'],
    ['piernik', 3.0, '[tense, hopeful] Postawiliśmy na progu piernikowego kominiarza.', 'kuba'],
    ['piernik', 6.0, '[quiet, relieved] I Bosy Gość… wyszedł.', 'kuba'],
    ['zwrot', 0.2, '[relieved, calm] Tata odetchnął. Ja też.', 'kuba'],
    ['zwrot', 2.6, '[uneasy, whispering] Tylko że zniknęły moje buty.', 'kuba'],
    ['zwrot', 4.8, '[whispering, tense] Ich ślady odeszły w las.', 'kuba'],
    ['zwrot', 7.2, '[whispering, slow, frightened] A w lustrze… stałem boso.', 'kuba'],
    ['zwrot', 9.6, '[calm, flat, unsettling, whispering] To nie on wyszedł.', 'kuba'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że Bosy Gość ma już wiele rodzin.'],
    ['epilog', 3.1, '[whispering] Na każdym zdjęciu… ktoś stoi boso.'],
    ['epilog', 6.0, '[chilling whisper, slow] Sprawdź… swoje.'],
    ['end', 0.7, '[whispering, creepy, slow, polite] Otwórz. Już… świta.', 'gosc'],
    ['wybor', 0.25, '[serious] Czekasz do rana… czy otwierasz, bo słyszysz swoje imię? A… czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
_OFF = lambda n, d=0: ((_C(n, d - .05), -90),)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -10), (_C('hak', 2.2), -16), (_C('hak', 5.7), -9), (_C('karta', 2.1), -14), (_C('skad'), -30), (_C('skad', 3), -22), (_C('znak'), -18), (_C('znak', 5.3), -13), (_C('zakaz'), -32), (_C('zakaz', 2), -22), (_C('zakaz', 5.2), -30), (_C('pukanie'), -26), (_C('pukanie', .7), -17), (_C('pukanie', 7), -14), (_C('otwiera'), -17), (_C('otwiera', 2.3), -11), (_C('otwiera', 2.5), -26), (_C('slady'), -20), (_C('stol'), -19), (_C('stol', 1.3), -12), (_C('blizej'), -16), (_C('blizej', 7.9), -8), (_C('gosc'), -20), (_C('gosc', 3.6), -11), (_C('gosc', 4.4), -18), (_C('gosc', 8.55), -5), (_C('promo', .05), -46), (_C('piernik', -.1), -46), (_C('piernik'), -13), (_C('piernik', 5.8), -20), (_C('piernik', 9.2), -34), (_C('zwrot'), -40), (_C('zwrot', 2.6), -22), (_C('zwrot', 7), -15), (_C('zwrot', 9.4), -9), (_C('zwrot', 10.95), -7), (_C('ciemnosc'), -60), (_C('epilog'), -24), (_C('epilog', 5.8), -17), (_C('epilog', 8.5), -10), (_C('end'), -15), (_C('end', 3.4), -13), (_C('end', 3.5), -50), (_C('wybor'), -26), (END, -30)),
        'drone': _K((0, -9), (_C('skad'), -20), (_C('znak'), -15), (_C('zakaz'), -26), (_C('pukanie'), -20), (_C('otwiera'), -16), (_C('slady'), -17), (_C('stol'), -17), (_C('blizej'), -13), (_C('gosc'), -15), (_C('gosc', 8.55), -6), (_C('promo', .05), -46), (_C('piernik', -.1), -46), (_C('piernik'), -13), (_C('piernik', 9.2), -30), (_C('zwrot'), -34), (_C('zwrot', 2.6), -18), (_C('zwrot', 10.95), -8), (_C('ciemnosc'), -60), (_C('epilog'), -18), (_C('end'), -12), (_C('end', 3.4), -12), (_C('end', 3.5), -50), (_C('wybor'), -22), (END, -26)),
        'wind': _K((0, -14), (_C('hak', 4.1), -14), (_C('hak', 4.2), -34), (_C('karta'), -18), (_C('skad'), -10), (_C('znak'), -13), (_C('zakaz'), -34), (_C('pukanie'), -28), (_C('pukanie', 2.9), -14), (_C('pukanie', 5.2), -28), (_C('otwiera', 1.6), -26), (_C('otwiera', 2.0), -10), (_C('slady', 3.3), -14), (_C('slady', 3.4), -26), (_C('stol'), -34), (_C('gosc', 8.5), -34), (_C('promo'), -90), *_OFF('piernik', 2.9), (_C('piernik', 2.9), -14), (_C('piernik', 8.9), -10), (_C('piernik', 9.3), -36), (_C('zwrot', 4.7), -32), (_C('zwrot', 4.8), -11), (_C('zwrot', 7.1), -30), (_C('zwrot', 7.2), -90), (END, -90)),
        'ogien': _K((0, -90), *_OFF('zakaz'), (_C('zakaz'), -12), (_C('zakaz', 6.95), -10), (_C('pukanie'), -90), *_OFF('stol', 3), (_C('stol', 3), -16), (_C('blizej'), -90), *_OFF('zwrot'), (_C('zwrot'), -12), (_C('zwrot', 2.5), -90), (END, -90)),
        'tykanie': _K((0, -90), *_OFF('zakaz', 5.2), (_C('zakaz', 5.2), -8), (_C('pukanie'), -12), (_C('pukanie', 2.9), -90), *_OFF('stol'), (_C('stol'), -8), (_C('stol', 1.2), -6), (_C('stol', 1.25), -90), (END, -90)),
    },
    heartbeat=_K((0, -7), (_C('hak', 5.7), -5), (_C('karta'), -90), (_C('pukanie', .7), -90), (_C('pukanie', .9), -8), (_C('otwiera', 2.3), -4), (_C('otwiera', 2.5), -90), (_C('stol', 1.2), -90), (_C('stol', 1.4), -6), (_C('blizej', 7.9), -2), (_C('gosc'), -7), (_C('gosc', 8.55), 0), (_C('promo'), -90), *_OFF('piernik'), (_C('piernik'), -5), (_C('piernik', 5.8), -9), (_C('piernik', 5.9), -90), (_C('zwrot', 4.7), -90), (_C('zwrot', 4.9), -7), (_C('zwrot', 9.4), -2), (_C('zwrot', 10.95), 0), (_C('ciemnosc'), -90), (_C('epilog', 5.8), -90), (_C('epilog', 6), -7), (_C('end', 3.4), -3), (_C('end', 3.45), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
H = lambda n, d, g=-3, st=None: [(T(n, d), 'hit_low', g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
STOP = lambda n, T0, g=-6: [(T(n, t), 'plusk', g - 6) for t in T0] + [(T(n, t), 'tap', g) for t in T0]
EXTRA = [(.02, 'hit_low', 3), (.03, 'door_bang', -3), (.05, 'sting', -5), (.05, 'jolt', -4), (.3, 'drzwi_skrzyp', -4)] + H('hak', .95, -2, -9) + H('hak', 2.32, -1, -9) + H('hak', 3.17, -2, -12) + H('hak', 4.15, 0, -7) + [(T('hak', 4.12), 'door_bang', 1)] + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'zwrot', 'zakaz')]
EXTRA += H('karta', 2.12, -2, -8) + H('skad', 3.02, -5) + H('znak', 1.05, -1, -8) + H('znak', 2.62, -4) + STOP('znak', (2.9, 3.5, 4.1, 4.7), -5) + H('zakaz', 5.22, -8)
EXTRA += [(T('pukanie', .7), 'pukanie', 2), (T('pukanie', 3.1), 'pukanie', 3)] + H('pukanie', .72, -5) + H('pukanie', 2.92, -5) + H('pukanie', 5.22, -5) + [(T('otwiera', 1.05), 'klamka', 2), (T('otwiera', 1.55), 'drzwi_skrzyp', 2), (T('otwiera', .6), 'riser', -10)] + H('otwiera', 2.42, -3)
EXTRA += STOP('slady', (.55, 1.08, 1.6, 2.13, 2.65), 0) + H('slady', .55, -5) + H('slady', 1.08, -5) + H('slady', 1.6, -5) + H('slady', 3.32, -4) + STOP('slady', (3.4, 3.75, 4.1, 4.5, 4.9), -4)
EXTRA += H('stol', 1.27, 0, -7) + [(T('stol', 1.26), 'stuk', 2)] + H('stol', 3.02, -5) + H('blizej', .75, -3, -11) + [(T('blizej', .8), 'kapanie', -4)] + H('blizej', 2.72, -5) + STOP('blizej', (2.9, 3.2, 3.5, 3.8, 4.1, 4.4, 4.7), -4) + H('blizej', 5.42, -4) + STOP('blizej', (5.5, 5.75, 6.0, 6.25, 6.5), -2)
EXTRA += H('gosc', 2.32, -5) + H('gosc', 3.75, 2, -3) + [(T('gosc', 3.75), 'jolt', -4), (T('gosc', 2.6), 'riser', -8), (T('gosc', 6.6), 'riser', -8), (T('gosc', 7.8), 'wdech', -5)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += H('piernik', 2.92, -6) + [(T('piernik', 3.95), 'stuk', 1), (T('piernik', 6.0), 'drzwi_skrzyp', -5), (T('piernik', 9.2), 'door_bang', -1), (T('piernik', 9.45), 'door_lock', -3)] + H('piernik', 5.92, -5) + H('piernik', 9.22, -4)
EXTRA += H('zwrot', 2.52, -4) + [(T('zwrot', 3.2), 'kapanie', -4)] + H('zwrot', 4.72, -4) + H('zwrot', 7.12, -3) + H('zwrot', 9.5, 2, -1) + [(T('zwrot', 8.2), 'kapanie', -2), (T('zwrot', 7.4), 'riser', -7), (T('zwrot', 9.5), 'jolt', -3), (T('ciemnosc', .05), 'hit_low', 0), (T('ciemnosc', .3), 'door_lock', -5)]
EXTRA += [(T('epilog', t), 'pstryk', -5) for t in (.05, 2.95, 5.85)] + H('epilog', 2.9, -8) + H('epilog', 5.8, -7) + H('epilog', 7.2, 0, -7) + [(T('end', .2), 'pukanie', -8), (T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -3), (T('end', 3.8), 'jolt', -2), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5)]
