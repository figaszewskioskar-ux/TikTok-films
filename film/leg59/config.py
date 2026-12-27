"""NASZA HISTORIA · ZARAZ (2D) — miasteczko, w którym każde „zaraz” zabiera godzinę życia."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
_OL = ('0Wf1qAPYadufJQRrU48G', 'eleven_v3', V3)
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'olek': _OL, 'olek2': _OL, 'zegar': ('GYIFzZqrrlcE48raxPZg', 'eleven_v3', V3), 'mama': ('3U1eLgixPqHuRDH10Wyb', 'eleven_v3', V3), 'zbier': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
_O = 'asetrate=48000*1.05,aresample=48000,atempo=0.98,highpass=f=90,acompressor=threshold=-20dB:ratio=2.2'
VFILTER = {'lektor': _LEK, 'olek': _O, 'olek2': _O, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'zegar': 'highpass=f=80,acompressor=threshold=-20dB:ratio=2', 'mama': 'highpass=f=110,acompressor=threshold=-20dB:ratio=2', 'zbier': 'asetrate=48000*0.95,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2, 'olek': 1.08, 'zegar': 1.08, 'mama': 1.1, 'zbier': 1.05, 'kuba': 1.04}
MAXP = {'lektor': .32, 'olek': .36, 'zegar': .36, 'kuba': .34, 'zbier': .55}
PRZERWY = {}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'zbier': 1.4, 'zegar': 1.1, 'kuba': 1.12, 'olek': 1.08}
CZYTELNOSC = 14  # głos zawsze wyraźnie nad efektami
CZ_MAX = 24
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[intense, warning, accusing] Powiedziałeś dziś „zaraz”?'],
    ['hak', 2.35, '[grim, low, tense] To właśnie straciłeś godzinę życia.'],
    ['karta', 0.2, '[tense] To jest Zbieracz Godzin.'],
    ['kolega', 0.2, '[storytelling, quiet] Mój kolega mówił „zaraz” cały czas.', 'olek'],
    ['kolega', 3.6, '[tense, quiet] Do tamtego wtorku.', 'olek'],
    ['skad', 0.2, '[storytelling, tense] Kiedyś nasz zegar na wieży stanął.', 'olek'],
    ['skad', 2.75, '[storytelling, wry] Zegarmistrz powiedział: zaraz naprawię.', 'olek'],
    ['skad', 5.7, '[whispering, frightened] I wtedy… coś z niej wyszło.', 'olek'],
    ['znak', 0.2, '[whispering, tense] Poznasz go po zegarkach.', 'olek'],
    ['znak', 2.7, '[whispering, tense] Wszystkie idą… do tyłu.', 'olek'],
    ['zakaz', 0.4, '[serious, warning, low] U nas się nie mówi… zaraz.', 'zegar'],
    ['zakaz', 3.8, '[calling out, warm, then worried] Chłopcy, obiad! Tylko bez zaraz!', 'mama'],
    ['zaraz1', 0.15, '[cheerful, careless] Zaraz przyjdę!', 'kuba'],
    ['zaraz1', 3.1, '[whispering, shocked] I zabrało mu… jedną godzinę.', 'olek'],
    ['zupa', 0.15, '[quiet, tense] Zupa była gorąca.', 'olek'],
    ['zupa', 1.6, '[whispering, uneasy] Sekundę później… lodowata.', 'olek'],
    ['noc', 0.05, '[quiet, quick] Dzwoniła jego mama.', 'olek'],
    ['noc', 1.45, '[annoyed, careless] Zaraz oddzwonię.', 'kuba'],
    ['noc', 3.6, '[tense, whispering] Mrugnął. I była noc.', 'olek'],
    ['noc', 5.4, '[whispering, frightened] Rynek był pusty.', 'olek'],
    ['rosnie', 0.1, '[tense, building] Do północy powiedział to dwadzieścia trzy razy.', 'olek'],
    ['rosnie', 4.0, '[whispering, frightened] A moja mama… przestała go widzieć.', 'olek'],
    ['godzina', 0.2, '[whispering, tense] Została mu ostatnia godzina.', 'olek'],
    ['godzina', 6.0, '[whispering, creepy, slow, polite] Oddaj… godzinę.', 'zbier'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['teraz', 0.2, '[urgent, desperate] Nie oddawaj! Zrób to, co odkładałeś!', 'zegar'],
    ['teraz', 3.7, '[tense, quiet] Dwadzieścia dwa nieodebrane. Od mamy.', 'olek'],
    ['teraz', 6.35, '[determined, firm] Teraz.', 'kuba'],
    ['teraz', 7.5, '[warm, relieved, emotional] Cześć, mamo!', 'kuba'],
    ['teraz', 9.5, '[relieved, amazed] I wszystkie godziny… wróciły.', 'olek'],
    ['zwrot', 0.2, '[relieved, calm] Odetchnęliśmy.', 'olek'],
    ['zwrot', 2.65, '[calling out, cheerful, warm] Chłopcy, obiad!', 'mama'],
    ['zwrot', 4.35, '[uneasy, quiet] A ja odpowiedziałem…', 'olek'],
    ['zwrot', 5.8, '[cheerful, absent-minded, calling out] Zaraz!', 'olek2'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że w każdym zegarku tyka czyjeś „zaraz”.'],
    ['epilog', 3.0, '[whispering, slow] Rower. Babcia. Pies.'],
    ['epilog', 5.8, '[chilling whisper, slow] A jeden… wciąż jest pusty.'],
    ['end', 0.7, '[whispering, creepy, slow, polite] No… powiedz to jeszcze raz.', 'zbier'],
    ['wybor', 0.25, '[serious] Nigdy więcej „zaraz”… czy ryzykujesz i mówisz „za chwilę”? A… czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
_OFF = lambda n, d=0: ((_C(n, d - .05), -90),)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -12), (_C('hak', 2.2), -18), (_C('hak', 5.7), -11), (_C('karta', 2.1), -16), (_C('kolega'), -34), (_C('kolega', 4.4), -24), (_C('skad'), -24), (_C('skad', 5.5), -22), (_C('skad', 7.9), -13), (_C('znak'), -19), (_C('znak', 5.3), -14), (_C('zakaz'), -28), (_C('zakaz', 3.7), -34), (_C('zaraz1'), -34), (_C('zaraz1', 1.7), -16), (_C('zaraz1', 5.5), -18), (_C('zupa'), -30), (_C('zupa', 1.4), -18), (_C('noc'), -26), (_C('noc', 3.5), -15), (_C('noc', 7.1), -18), (_C('rosnie'), -18), (_C('rosnie', 3.5), -9), (_C('rosnie', 3.7), -22), (_C('godzina'), -20), (_C('godzina', 4.5), -12), (_C('godzina', 5.9), -20), (_C('godzina', 8.35), -7), (_C('promo', .05), -46), (_C('teraz', -.1), -46), (_C('teraz'), -16), (_C('teraz', 3.6), -20), (_C('teraz', 6.2), -14), (_C('teraz', 7.4), -30), (_C('teraz', 11.9), -40), (_C('zwrot'), -44), (_C('zwrot', 5.6), -40), (_C('zwrot', 6.6), -20), (_C('zwrot', 7.4), -11), (_C('zwrot', 9.15), -7), (_C('ciemnosc'), -80), (_C('epilog'), -26), (_C('epilog', 5.8), -19), (_C('epilog', 8.5), -11), (_C('end'), -17), (_C('end', 3.3), -14), (_C('end', 3.4), -50), (_C('wybor'), -28), (END, -31)),
        'drone': _K((0, -11), (_C('kolega'), -28), (_C('skad'), -20), (_C('skad', 5.5), -16), (_C('znak'), -16), (_C('zakaz'), -24), (_C('zaraz1'), -30), (_C('zaraz1', 1.7), -14), (_C('zupa'), -24), (_C('zupa', 1.4), -16), (_C('noc'), -24), (_C('noc', 3.5), -14), (_C('rosnie'), -17), (_C('rosnie', 3.5), -9), (_C('godzina'), -17), (_C('godzina', 8.35), -8), (_C('promo', .05), -46), (_C('teraz', -.1), -46), (_C('teraz'), -16), (_C('teraz', 7.4), -28), (_C('zwrot'), -44), (_C('zwrot', 6.6), -18), (_C('zwrot', 9.15), -8), (_C('ciemnosc'), -60), (_C('epilog'), -20), (_C('end'), -14), (_C('end', 3.3), -13), (_C('end', 3.4), -50), (_C('wybor'), -24), (END, -28)),
        'wind': _K((0, -20), (_C('karta'), -24), (_C('kolega'), -26), (_C('skad'), -18), (_C('znak'), -18), (_C('zakaz'), -36), (_C('zaraz1'), -28), (_C('zupa'), -40), (_C('noc'), -28), (_C('noc', 3.5), -14), (_C('rosnie', 3.5), -20), (_C('rosnie', 3.65), -40), (_C('godzina'), -36), (_C('promo'), -90), *_OFF('teraz', 9.2), (_C('teraz', 9.2), -18), (_C('zwrot'), -28), (_C('zwrot', 7.4), -18), (_C('ciemnosc'), -90), (END, -90)),
        'tykanie': _K((0, -14), (_C('hak', 5.7), -14), (_C('karta'), -20), (_C('kolega'), -90), *_OFF('znak'), (_C('znak'), -14), (_C('znak', 5.3), -10), (_C('zakaz'), -18), (_C('zakaz', 3.65), -18), (_C('zakaz', 3.7), -90), *_OFF('godzina'), (_C('godzina'), -11), (_C('godzina', 4.55), -9), (_C('godzina', 4.6), -90), *_OFF('teraz'), (_C('teraz'), -16), (_C('teraz', 6.3), -9), (_C('teraz', 6.35), -90), *_OFF('epilog'), (_C('epilog'), -16), (_C('epilog', 5.8), -90), *_OFF('epilog', 7.0), (_C('epilog', 7.0), -8), (_C('epilog', 8.6), -6), (_C('end', .05), -90), (END, -90)),
    },
    heartbeat=_K((0, -10), (_C('hak', 5.7), -7), (_C('karta'), -90), (_C('skad', 5.6), -90), (_C('skad', 5.8), -9), (_C('skad', 7.9), -4), (_C('znak'), -90), (_C('zaraz1', 2.9), -90), (_C('zaraz1', 3.1), -9), (_C('zupa'), -90), (_C('noc', 3.5), -90), (_C('noc', 3.7), -9), (_C('noc', 7.1), -6), (_C('rosnie', 3.5), -4), (_C('rosnie', 3.7), -9), (_C('godzina'), -7), (_C('godzina', 8.35), -2), (_C('promo'), -90), *_OFF('teraz'), (_C('teraz'), -7), (_C('teraz', 6.2), -5), (_C('teraz', 6.35), -90), (_C('zwrot', 6.9), -90), (_C('zwrot', 7.1), -6), (_C('zwrot', 9.15), -1), (_C('ciemnosc'), -90), (_C('epilog', 5.8), -90), (_C('epilog', 6), -9), (_C('end', 3.3), -5), (_C('end', 3.35), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
H = lambda n, d, g=-3, st=None: [(T(n, d), 'hit_low', g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
# ubyła godzina: mocny tik, uderzenie i gong wieży
UB = lambda n, d, g=0: [(T(n, d), 'tik', 4 + g), (T(n, d + .12), 'tik', 1 + g), (T(n, d + .24), 'tik', 1 + g), (T(n, d + .5), 'hit_low', -1 + g), (T(n, d + .5), 'dzwon_wies', -11 + g)]
EXTRA = [(.02, 'tik', 6), (.02, 'hit_low', 3), (.03, 'sting', -6), (.05, 'jolt', -5)] + [(.42 + k * .42, 'tik', 1) for k in range(3)] + H('hak', 1.72, 2, -7) + [(T('hak', 1.72), 'dzwon_wies', -8)] + H('hak', 2.32, -4) + H('hak', 4.1, -2, -9) + [(T(n), 'hit_low', -12) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'zwrot', 'zakaz')]
EXTRA += H('karta', 2.12, -3, -9) + H('kolega', 3.52, -8) + [(T('kolega', 4.5), 'dzwon_wies', -9)] + [(T('skad', 1.2), 'trzask_metal', -5)] + H('skad', 1.2, -5) + [(T('skad', 3.1), 'trzask_metal', -10), (T('skad', 2.65), 'tik', 0), (T('skad', 2.95), 'tik', 0), (T('skad', 5.6), 'drzwi_skrzyp', -6)] + H('skad', 6.82, -1, -8) + H('znak', 2.62, -5) + [(T('znak', 2.62 + k * .42), 'tik', 3) for k in range(5)] + H('znak', 4.36, -6)
EXTRA += H('zakaz', 3.72, -14) + UB('zaraz1', 1.75, 1) + H('zaraz1', 3.02, -5) + H('zupa', 1.4, -2, -11) + [(T('zupa', 1.38), 'szron', -3)]
EXTRA += [(T('noc', .02), 'vibrate', -4), (T('noc', .7), 'vibrate', -7)] + UB('noc', 2.35, -2) + [(T('noc', 3.5), 'pstryk', 2)] + H('noc', 3.5, 0, -9)
for _k in range(5): EXTRA += UB('rosnie', .72 * _k + .02, -3 + _k * .7)[:4]
EXTRA += [(T('rosnie', .8), 'riser', -10)] + H('rosnie', 3.55, 1, -8) + H('rosnie', 6.4, -7)
EXTRA += [(T('godzina', t), 'stuk', 5) for t in (3.0, 3.35, 3.7)] + [(T('godzina', t), 'hit_low', -5) for t in (3.0, 3.35, 3.7)] + [(T('godzina', 4.35), 'klamka', -2)] + H('godzina', 4.62, 0, -7) + [(T('godzina', 6.9), 'riser', -10)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += H('teraz', 3.62, -7) + [(T('teraz', 5.85), 'tap', 3)] + H('teraz', 6.22, -4) + [(T('teraz', 7.4), 'dzwonek_ding', -5), (T('teraz', 9.2), 'whoosh', -5), (T('teraz', 11.1), 'dzwon_wies', -5), (T('teraz', 11.25), 'door_bang', -8)] + [(T('teraz', 7.6 + k * .16), 'tik', -5) for k in range(10)]
EXTRA += [(T('zwrot', 6.35), 'pstryk', 2)] + UB('zwrot', 6.6, 1) + H('zwrot', 7.42, -5) + H('zwrot', 7.75, 1, -4) + [(T('zwrot', 7.75), 'jolt', -5), (T('ciemnosc', .05), 'hit_low', -1), (T('ciemnosc', .1), 'dzwon_wies', -8)]
EXTRA += [(T('epilog', t), 'pstryk', -6) for t in (.05, 2.95, 3.9, 4.85)] + H('epilog', 2.9, -9) + H('epilog', 5.8, -8) + H('epilog', 7.0, -1, -9) + [(T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -3), (T('end', 3.8), 'jolt', -2), (T('wybor', .12), 'hit_low', -7), (T('wybor', .37), 'hit_low', -7)]
