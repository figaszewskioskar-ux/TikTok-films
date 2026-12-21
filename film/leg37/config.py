"""LEGENDY GROZY · BACKROOMS — szkoła po zajęciach, żółte korytarze bez końca. Złoczyńca: Uśmiechacz (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3), 'wozny': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3)}  # on = Uśmiechacz (Ksawery, obniżony)
VFILTER = {'wozny': 'asetrate=48000*0.9,aresample=48000,atempo=1.06,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5', 'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'on': 'asetrate=48000*0.88,aresample=48000,atempo=1.08,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'on': 2.2}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['karta', 0.15, '[tense] To są Backroomsy.'],
    ['karta', 1.3, '[whispering] Mówi się, że za każdą ścianą są żółte korytarze. Bez końca.'],
    ['mama', 0.2, '[serious] Tylko szybko, młody. I jak zamigają światła… nie opieraj się o ścianę.', 'wozny'],
    ['kubaOk', 0.2, '[laughs] Jasne, proszę pana.', 'kuba'],
    ['szkola', 0.3, 'Za dwadzieścia szósta. Wróciłem po plecak. Korytarz był pusty.'],
    ['swiatlo', 0.8, 'Świetlówki zaczęły gasnąć. Jedna po drugiej.'],
    ['swiatlo', 3.4, '[nervous] Oparłem się o ścianę.'],
    ['sciana', 0.8, '[whispering] A ściana… się ugięła.'],
    ['poziom0', 0.3, 'Żółte ściany. Mokra wykładzina. I to buczenie.'],
    ['telefon', 0.4, 'Brak zasięgu. Zegar stanął na siedemnastej czterdzieści trzy.'],
    ['korytarz', 0.3, 'Szedłem. Na ścianie ktoś namalował strzałkę.'],
    ['kartka', 0.3, 'Nie biegnij. Ono słyszy kroki.'],
    ['kartka', 2.6, '[whispering] Podpisane… K.'],
    ['buczenie', 0.3, 'Na końcu korytarza światła gasły. Coraz bliżej.'],
    ['usmiech', 0.4, '[whispering] A w ciemności… pojawił się uśmiech.'],
    ['blisko', 0.4, '[scared] Nie oddychaj. Nie ruszaj się.', 'kuba'],
    ['ucieczka', 0.2, 'Nie wytrzymałem. Zacząłem biec.'],
    ['wyjscie', 0.3, 'Poszedłem tam, gdzie było najciszej. Zielony napis. Wyjście.'],
    ['dom', 0.3, '[crying] Gdzie ty byłeś?! Szukaliśmy cię trzy dni!', 'mama'],
    ['zwrot', 0.3, 'W nocy lampa w moim pokoju zaczęła buczeć.'],
    ['zwrot', 2.6, '[whispering] Zostawiłeś… drzwi otwarte.', 'on'],
    ['epilog', 0.3, '[whispering] Mówi się, że za każdą ścianą są żółte korytarze bez końca. Kto stamtąd wyjdzie, nie zamyka drzwi. Ono idzie za nim.'],
    ['end', 0.4, '[whispering] Bzzzz… Wracaj.', 'on'],
    ['sciana', 2.3, '[scared] I wciągnęła mnie do środka.'],
    ['cisza', 0.2, 'Przypomniałem sobie kartkę. Nie biegnij. Wcisnąłem się we wnękę.'],
    ['cisza', 2.7, '[whispering] Spojrzało prosto na mnie…'],
    ['cisza', 4.1, '[whispering] …i poszło dalej.'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('mama'), T('szkola'), T('swiatlo'), T('poziom0'), T('usmiech'), T('ucieczka'), T('dom'), T('zwrot'), T('ciemnosc'), END],
                       [-20, -30, -22, -14, -12, -8, -7, -22, -6, -40, -40]),
           'drone': ([0, T('swiatlo'), T('poziom0'), T('usmiech'), T('dom'), T('zwrot'), T('end')], [-40, -20, -10, -6, -30, -8, -30]),
           'roomtone': ([0, END], [-30, -30])},
    heartbeat=([0, T('buczenie'), T('usmiech'), T('ucieczka'), T('dom'), T('zwrot', 2), T('ciemnosc'), END], [-90, -14, -6, -5, -90, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -6)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'telefon')]
EXTRA += [(T('swiatlo', 3.4), 'hit_low', -2), (T('sciana', 3.0), 'hit_low', 0), (T('sciana', 3.0), 'sting', -4), (T('kartka', 2.4), 'sting', -6), (T('usmiech', 2.4), 'sting', -3), (T('blisko', 3.0), 'hit_low', 0), (T('blisko', 3.0), 'sting', -2), (T('cisza', 2.6), 'hit_low', -1), (T('cisza', 2.6), 'sting', -5),
          (T('zwrot', 1.0), 'riser', -5), (T('zwrot', 2.4), 'hit_low', 0), (T('zwrot', 2.4), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
