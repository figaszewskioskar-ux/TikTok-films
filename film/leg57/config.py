"""NASZA HISTORIA · WOSKOWA WRÓŻBA (2D) — drugie lanie wosku po północy, cień z dwiema głowami i Woskowy Gość."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'gosc': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'babcia': 'highpass=f=90,acompressor=threshold=-20dB:ratio=2', 'gosc': 'asetrate=48000*0.95,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2, 'babcia': 1.08}
MAXP = {'lektor': .32, 'babcia': .4, 'gosc': .55}
PRZERWY = {}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'gosc': 1.35, 'babcia': 1.05}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[tense, provocative] Ta wróżba powinna być… [low, intense] ZAKAZANA.'],
    ['hak', 2.4, '[frightened, whispering] Po niej mój cień… dostał drugą głowę.', 'kuba'],
    ['karta', 0.2, '[tense] To jest Woskowy Gość.'],
    ['skad', 0.2, '[storytelling, warm, then tense] Sylwester u babci. Gorący wosk, klucz z dużym uchem… i zimna woda.'],
    ['statek', 0.2, '[calm, warm] Pierwsza wróżba: statek. Będzie podróż!'],
    ['znak', 0.2, '[whispering, tense] Ale czasem z wosku… wychodzi ktoś. Poznasz go po płonącym knocie.'],
    ['zakaz', 0.2, '[serious, warning] Po dwunastej wosku się nie leje! [whispering] Bo wtedy to on… wróży z ciebie.', 'babcia'],
    ['nagranie', 0.2, '[excited, playful] Babciu, jeszcze raz! Do nagrania!', 'kuba'],
    ['nagranie', 2.9, '[ominous, low] Było pięć po dwunastej. Babcia… uległa.'],
    ['cien', 0.3, '[storytelling, tense] Z wosku wyszedł człowieczek.'],
    ['cien', 2.9, '[whispering, slow] A jego cień… miał dwie głowy.'],
    ['cien', 5.3, '[whispering, tense] I Kuby… też.'],
    ['cisza', 0.3, '[whispering, tense] Zegar stanął. Fajerwerki zawisły… i zgasły.'],
    ['rosnie', 0.2, '[whispering, tense] A figurka rosła, kiedy nikt nie patrzył.'],
    ['rosnie', 3.5, '[whispering, slow] Trzy.'],
    ['rosnie', 4.7, '[whispering, slow] Dwa.'],
    ['rosnie', 5.9, '[chilling whisper, slow] Jeden.'],
    ['klatka', 0.3, '[storytelling, tense] Ktoś zapukał do drzwi.'],
    ['klatka', 2.8, '[calm, flat, unsettling] Babciu… to ja, Kuba. Otwórz.', 'kuba'],
    ['klatka', 6.0, '[chilling whisper] Tylko że Kuba… stał obok niej.'],
    ['gosc', 0.2, '[whispering, tense] W judaszu… nikogo. Bo on był już w środku.'],
    ['gosc', 3.6, '[whispering, creepy, slow, polite] Teraz… moja kolej.', 'gosc'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['gasi', 0.2, '[tense, urgent] Kuba zdmuchnął knot.'],
    ['gasi', 2.7, '[tense] I wrzucił figurkę do zimnej wody.'],
    ['gasi', 5.3, '[relieved, calm] Zegar ruszył.'],
    ['zwrot', 0.2, '[relieved, calm] Cień Kuby znów miał jedną głowę.'],
    ['zwrot', 2.6, '[warm, gentle] Już po wszystkim, Kubusiu.', 'babcia'],
    ['zwrot', 5.2, '[chilling whisper, slow] A cień babci… wciąż miał knot.'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że Woskowy Gość nigdy nie gaśnie.'],
    ['epilog', 3.1, '[whispering] Przechodzi tylko… na następną świecę.'],
    ['epilog', 6.0, '[chilling whisper, slow] Aż trafi… na twoją.'],
    ['end', 0.7, '[whispering, creepy, slow, polite] Pokaż mi… swój cień.', 'gosc'],
    ['wybor', 0.25, '[serious] Gasisz świecę… czy patrzysz, co wyjdzie z wosku? A… czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
_OFF = lambda n, d=0: ((_C(n, d - .05), -90),)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -10), (_C('hak', 2), -17), (_C('hak', 5.7), -10), (_C('karta', 2.1), -14), (_C('skad'), -32), (_C('skad', 5), -24), (_C('statek'), -36), (_C('znak'), -20), (_C('znak', 5.5), -12), (_C('zakaz'), -28), (_C('zakaz', 3.2), -17), (_C('nagranie'), -40), (_C('nagranie', 2.8), -22), (_C('nagranie', 6.3), -17), (_C('cien'), -22), (_C('cien', 3.4), -13), (_C('cien', 6.9), -9), (_C('cisza'), -30), (_C('cisza', 1.05), -34), (_C('cisza', 4.9), -20), (_C('rosnie'), -20), (_C('rosnie', 3.4), -14), (_C('rosnie', 7.3), -5), (_C('klatka'), -26), (_C('klatka', 5.8), -20), (_C('klatka', 8.5), -11), (_C('gosc'), -22), (_C('gosc', 2.1), -15), (_C('gosc', 3.4), -19), (_C('gosc', 6.5), -10), (_C('gosc', 8.55), -4), (_C('promo', .05), -60), (_C('gasi', -.1), -60), (_C('gasi'), -10), (_C('gasi', 1.15), -9), (_C('gasi', 1.25), -26), (_C('gasi', 5.2), -40), (_C('zwrot'), -38), (_C('zwrot', 5), -24), (_C('zwrot', 7.3), -12), (_C('zwrot', 9.35), -3), (_C('ciemnosc'), -60), (_C('epilog'), -23), (_C('epilog', 6), -17), (_C('epilog', 8.5), -11), (_C('end'), -20), (_C('end', 3.2), -18), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -32), (END, -38)),
        'drone': _K((0, -10), (_C('skad'), -28), (_C('znak'), -17), (_C('zakaz'), -22), (_C('nagranie'), -34), (_C('nagranie', 2.8), -17), (_C('cien'), -16), (_C('cisza'), -20), (_C('rosnie'), -14), (_C('klatka'), -16), (_C('gosc'), -14), (_C('gosc', 8.55), -6), (_C('promo', .05), -46), (_C('gasi', -.1), -46), (_C('gasi'), -12), (_C('gasi', 1.25), -24), (_C('gasi', 5.2), -36), (_C('zwrot'), -34), (_C('zwrot', 5), -18), (_C('zwrot', 9.35), -5), (_C('ciemnosc'), -60), (_C('epilog'), -17), (_C('epilog', 8.5), -11), (_C('end'), -13), (_C('end', 3.2), -13), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -28), (END, -32)),
        'fajerwerki': _K((0, -90), *_OFF('skad'), (_C('skad'), -9), (_C('skad', 2.1), -11), (_C('skad', 2.3), -26), (_C('znak'), -30), (_C('znak', .1), -90), *_OFF('zakaz'), (_C('zakaz'), -25), (_C('nagranie'), -20), (_C('nagranie', 2.7), -26), (_C('cien'), -28), (_C('cien', 3), -36), (_C('cisza'), -22), (_C('cisza', 1.03), -20), (_C('cisza', 1.06), -90), (_C('gasi', 5.2), -90), (_C('gasi', 5.45), -12), (_C('zwrot'), -20), (_C('zwrot', 5), -30), (_C('zwrot', 5.1), -90), (END, -90)),
        'tykanie': _K((0, -90), *_OFF('zakaz'), (_C('zakaz'), -14), (_C('nagranie'), -18), (_C('cien'), -20), (_C('cisza', -.05), -20), (_C('cisza'), -3), (_C('cisza', 1.03), -2), (_C('cisza', 1.06), -90), (_C('gasi', 5.2), -90), (_C('gasi', 5.3), -5), (_C('zwrot'), -18), (_C('zwrot', 5), -20), (_C('zwrot', 5.1), -90), (END, -90)),
        'ogien': _K((0, -20), (_C('karta'), -20), (_C('skad', 2.3), -20), (_C('cisza'), -26), (_C('rosnie'), -18), (_C('rosnie', 7.3), -9), (_C('klatka'), -22), (_C('gosc', 2.2), -15), (_C('promo'), -90), *_OFF('gasi'), (_C('gasi'), -12), (_C('gasi', 1.12), -12), (_C('gasi', 1.18), -90), (_C('zwrot', 5), -90), (_C('zwrot', 5.6), -14), (_C('zwrot', 9.35), -9), (_C('ciemnosc'), -90), *_OFF('epilog'), (_C('epilog'), -18), (_C('end', 3.3), -14), (_C('wybor'), -90), (END, -90)),
        'wind': _K((0, -90), *_OFF('klatka'), (_C('klatka'), -18), (_C('klatka', 5.8), -24), (_C('klatka', 5.9), -90), (END, -90)),
    },
    heartbeat=_K((0, -7), (_C('hak', 5.7), -5), (_C('karta'), -90), (_C('cien', 3.3), -90), (_C('cien', 3.5), -7), (_C('cien', 6.9), -4), (_C('cisza'), -90), (_C('cisza', 1.4), -90), (_C('cisza', 1.6), -5), (_C('rosnie', 7.3), -2), (_C('klatka'), -90), (_C('klatka', 5.9), -90), (_C('klatka', 6), -5), (_C('gosc'), -7), (_C('gosc', 8.55), 0), (_C('promo'), -90), *_OFF('gasi'), (_C('gasi'), -4), (_C('gasi', 1.2), -4), (_C('gasi', 2.6), -90), (_C('zwrot', 5.2), -90), (_C('zwrot', 5.5), -8), (_C('zwrot', 9.35), -1), (_C('ciemnosc'), -90), (_C('end', .4), -90), (_C('end', .8), -8), (_C('end', 3.3), -5), (_C('end', 3.4), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
H = lambda n, d, g=-3, st=None: [(T(n, d), 'hit_low', g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
EXTRA = [(.03, 'hit_low', 2), (.05, 'sting', -5), (.05, 'jolt', -4)] + H('hak', .95, -2, -9) + H('hak', 2.32, -1, -9) + H('hak', 4.0, -4) + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'statek', 'nagranie')]
EXTRA += H('karta', 2.12, -2, -8) + [(T('skad', 2.22), 'whoosh', -12), (T('skad', 3.0), 'syk', -12), (T('skad', 3.4), 'kapanie', -8), (T('statek', .1), 'dzwonek_ding', -12)] + H('znak', 2.72, -4) + H('znak', 3.92, -1, -8) + H('zakaz', 3.02, -4)
EXTRA += [(T('nagranie', .1), 'tap', -8), (T('nagranie', 2.72), 'dzwon_wies', -10), (T('cien', .1), 'syk', -10), (T('cien', .5), 'kapanie', -6)] + H('nagranie', 2.72, -4) + H('cien', 2.62, -5) + H('cien', 3.42, -1, -8) + H('cien', 5.22, -5) + H('cien', 6.0, -1, -9)
EXTRA += H('cisza', 1.05, 0) + [(T('cisza', 2.0), 'szron', -8)] + H('cisza', 4.1, -5) + H('rosnie', 1.72, -2, -10) + H('rosnie', 3.45, -3) + H('rosnie', 4.65, -2) + H('rosnie', 5.85, -1, -8) + [(T('rosnie', 3.4), 'riser', -9)] + [(T('rosnie', t), 'pstryk', -4) for t in (1.7, 3.42, 4.62, 5.82)]
EXTRA += [(T('klatka', 1.4), 'pukanie', 1), (T('klatka', 3.0), 'pukanie', -10), (T('klatka', 5.2), 'pukanie', -5)] + H('klatka', 2.62, -6) + H('klatka', 5.92, 0, -7)
EXTRA += H('gosc', 2.22, 1, -5) + [(T('gosc', 2.3), 'jolt', -5), (T('gosc', 5.4), 'kapanie', -8)] + H('gosc', 6.62, -2, -11) + [(T('gosc', 6.7), 'wdech', -5), (T('gosc', 5.0), 'riser', -8)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += [(T('gasi', .1), 'wdech', -4), (T('gasi', .6), 'whoosh', -3), (T('gasi', 1.18), 'syk', -4)] + H('gasi', 1.17, -2) + [(T('gasi', 3.6), 'plusk', 0), (T('gasi', 3.75), 'syk', -5)] + H('gasi', 3.6, -5)
EXTRA += H('zwrot', 5.3, -3) + H('zwrot', 7.32, 0, -1) + [(T('zwrot', 5.4), 'riser', -7), (T('zwrot', 7.32), 'jolt', -3), (T('ciemnosc', .05), 'hit_low', 0), (T('ciemnosc', .35), 'syk', -8)]
EXTRA += [(T('epilog', t), 'whoosh', -9) for t in (.95, 3.85)] + [(T('epilog', t), 'pstryk', -8) for t in (1.35, 4.25)] + H('epilog', 2.9, -8) + H('epilog', 5.8, -7) + H('epilog', 7.1, -1) + [(T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -3), (T('end', 3.8), 'jolt', -2), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5)]
