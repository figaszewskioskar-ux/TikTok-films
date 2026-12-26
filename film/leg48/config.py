"""LEGENDY GROZY · DZIECI O CZARNYCH OCZACH (2D) — Sylwester w bloku, dwoje dzieci pod drzwiami, jedno słowo za dużo."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'dzieci': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'dzieci': 'highpass=f=110,asplit=3[a][b][c];[a]asetrate=48000*1.18,aresample=48000,atempo=0.8475,rubberband=pitch=1.42:formant=preserved[x];[b]asetrate=48000*1.24,aresample=48000,atempo=0.8065,rubberband=pitch=1.62:formant=preserved,adelay=28,volume=0.75[y];[c]rubberband=pitch=0.72,volume=0.32[z];[x][y][z]amix=inputs=3:normalize=0,acompressor=threshold=-26dB:ratio=3,volume=15dB,alimiter=limit=0.8:level=disabled,aecho=0.8:0.8:23|61:0.22|0.13'}
TEMPO = {'lektor': 1.1}
TARGET = None
SQUEEZE = 1.0
SYNC = {'zdjecie': [(3.98, 1, 1, 'p', -.02)], 'zwrot': [(3.0, 0, 1, 'k', -.05)]}  # oczy na „I patrzyli…”, uśmiech po „zaprosiłeś”
VGAIN = {'dzieci': 1.15}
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
    ['karta', 0.2, '[tense] To są dzieci o czarnych oczach.'],
    ['karta', 2.9, '[whispering] Same nie wejdą. Muszą usłyszeć jedno słowo.'],
    ['balkon', 0.2, 'Sylwester. Równo północ. Całe osiedle strzelało.'],
    ['foto', 0.2, 'Zrobiliśmy sobie zdjęcie na balkonie.'],
    ['mama', 0.2, '[serious] Nikomu nie otwieraj. Nawet dzieciom.', 'mama'],
    ['mama', 3.0, '[serious] Jakby co, dzwoń do mnie. Albo na sto dwanaście.', 'mama'],
    ['przestroga', 0.1, 'Rodzice poszli do sąsiadów. Piętro niżej.'],
    ['salon', 0.3, 'Dwadzieścia po północy.'],
    ['salon', 2.1, '[tense] Dzwonek do drzwi.'],
    ['dojscie', 0.2, '[whispering] Pod drzwiami stały dwie pary małych butów.'],
    ['judasz', 0.2, '[whispering] Dwoje dzieci. Czapki nasunięte na oczy.'],
    ['judasz', 3.4, '[flat, emotionless] Zgubiliśmy się. Możemy wejść?', 'dzieci'],
    ['klatka', 0.2, '[scared] Zadzwonię po waszych rodziców!', 'kuba'],
    ['klatka', 2.6, '[flat, emotionless] Nie. Musimy wejść.', 'dzieci'],
    ['mroz', 0.2, '[whispering] Na klatce był mróz. Ale para z ust im nie leciała.'],
    ['gasnie', 0.9, '[whispering] Zgasło światło.'],
    ['balkon2', 0.2, 'Wyjrzałem z balkonu.'],
    ['slad0', 0.1, '[tense] Świeży śnieg przed klatką. I ani jednego śladu.'],
    ['zdjecie', 0.2, 'Otworzyłem zdjęcie z północy.'],
    ['zdjecie', 2.7, '[whispering, scared] Już tam stali. I patrzyli prosto na nas.'],
    ['oko', 0.1, '[whispering] Wróciłem do drzwi.'],
    ['blad', 0.1, '[scared] Szarpali za klamkę. Spanikowałem.'],
    ['blad', 2.8, '[shouting, scared] Wejdźcie do sąsiadów! Tam są moi rodzice!', 'kuba'],
    ['slowo', 0.4, '[whispering] Powiedziałem to słowo.'],
    ['pusto', 0.2, '[whispering] Cisza. Za drzwiami nikogo.'],
    ['slady', 0.3, '[whispering] Tylko że mokre ślady… były już w środku.'],
    ['wieszak', 0.3, '[whispering] A na wieszaku wisiały dwie obce czapki.'],
    ['telefon', 0.2, 'Zadzwoniła mama.'],
    ['telefon', 2.5, '[scared] Kuba… kto stoi za tobą?', 'mama'],
    ['zwrot', 0.9, '[whispering, flat] Dziękujemy… że nas zaprosiłeś.', 'dzieci'],
    ['epilog', 0.3, '[whispering] Mówi się, że pukają tylko tam, gdzie ktoś jest sam. I że nigdy nie wchodzą same.'],
    ['end', 0.9, '[whispering] Wpuścisz nas?', 'dzieci'],
    ['promo', 0.35, 'Stop. Chcesz robić takie filmy?'],
    ['promo', 2.6, 'Kup Warsztat Grozy na naszej stronie. Link jest w bio.'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('karta', 2.4), T('balkon'), T('salon', 1.9), T('judasz'), T('gasnie'), T('gasnie', 2.6), T('gasnie', 2.75), T('gasnie', 3), T('balkon2'), T('zdjecie', 3.9), T('oko', 1.4), T('oko', 1.6), T('promo'), T('blad'), T('slowo'), T('slowo', .9), T('pusto'), T('slady'), T('telefon'), T('telefon', 4.6), T('lustro'), T('lustro', 2.2), T('zwrot'), T('zwrot', 4.8), T('ciemnosc'), END], [-22, -16, -40, -34, -18, -12, -10, -50, -9, -20, -12, -10, -50, -34, -9, -8, -40, -30, -18, -20, -8, -14, -8, -7, -5, -60, -60]),
           'drone': ([0, T('balkon'), T('salon', 2), T('judasz'), T('oko'), T('promo'), T('blad'), T('slowo'), T('slady'), T('telefon'), T('zwrot'), T('ciemnosc'), T('epilog'), T('end'), T('end', 2.8), T('end', 3.4), END], [-22, -50, -26, -18, -12, -34, -10, -24, -16, -20, -7, -60, -26, -20, -8, -60, -60]),
           'roomtone': ([0, T('salon'), T('ciemnosc'), END], [-34, -26, -90, -90]),
           'fajerwerki': ([0, T('balkon', -.05), T('balkon'), T('foto', 3.6), T('przestroga'), T('salon'), T('dojscie'), T('klatka'), T('mroz'), T('balkon2', -.05), T('balkon2'), T('zdjecie'), T('zdjecie', .2), T('blad'), END], [-90, -90, -9, -10, -26, -22, -34, -30, -20, -34, -14, -18, -40, -90, -90]),
           'kapanie': ([0, T('slady', -.05), T('slady'), T('telefon'), T('telefon', .2), END], [-90, -90, -14, -16, -90, -90]),
           'wind': ([0, T('klatka'), T('mroz'), T('gasnie', 4.3), T('balkon2'), T('zdjecie'), T('zdjecie', .2), END], [-90, -30, -14, -20, -18, -20, -90, -90])},
    heartbeat=([0, T('dojscie'), T('gasnie'), T('balkon2'), T('oko'), T('promo'), T('blad'), T('slowo', .9), T('slady'), T('lustro'), T('zwrot', 4.6), T('ciemnosc'), END], [-90, -16, -10, -18, -8, -40, -8, -5, -12, -6, -3, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.05, 'hit_low', -10)] + [(T(n), 'hit_low', -11) for n in _H[1:] if n not in ('balkon', 'foto', 'przestroga', 'mama', 'salon', 'promo', 'ciemnosc', 'end')]
EXTRA += [(T('karta', 2.42), 'sting', -5), (T('karta', 2.42), 'hit_low', -3), (T('foto', 1.7), 'pstryk', -4), (T('przestroga', 2.75), 'door_lock', -5), (T('salon', 1.9), 'dzwonek2', -5), (T('dojscie', 2.5), 'pukanie', -3), (T('klatka', 2.5), 'hit_low', -4),
          (T('gasnie', .9), 'pstryk', -3), (T('gasnie', 2.78), 'jolt', -1), (T('gasnie', 2.78), 'sting', -3), (T('gasnie', 2.78), 'hit_low', 0), (T('zdjecie', 1.7), 'whoosh', -10), (T('zdjecie', 3.98), 'hit_low', -1), (T('zdjecie', 3.98), 'sting', -6),
          (T('oko', 1.64), 'jolt', 0), (T('oko', 1.64), 'hit_low', 0), (T('oko', 1.64), 'sting', -2), (T('promo', .02), 'tasma_stop', -6), (T('blad'), 'klamka', 1), (T('blad', .5), 'klamka', 1), (T('blad', 1.0), 'klamka', 1), (T('blad', 1.4), 'klamka', 1), (T('blad', .1), 'lancuch', -2), (T('blad', 1.0), 'lancuch', -2), (T('blad', 2.8), 'hit_low', -1),
          (T('slowo', .9), 'pstryk', -6), (T('slowo', .9), 'hit_low', -5), (T('wieszak', 1.9), 'sting', -6), (T('wieszak', 1.9), 'hit_low', -2), (T('telefon', .05), 'vibrate', -8), (T('telefon', 2.36), 'hit_low', -2), (T('telefon', 4.62), 'jolt', -2), (T('telefon', 4.62), 'sting', -3),
          (T('lustro', .55), 'stuk', -3), (T('lustro', 1.35), 'stuk', -3), (T('pusto', 1.8), 'stuk', -14), (T('lustro', 2.36), 'jolt', -1), (T('lustro', 2.36), 'hit_low', 0), (T('lustro', 2.6), 'riser', -5), (T('zwrot', .6), 'sting', -1), (T('zwrot', .6), 'hit_low', 0), (T('zwrot', 3.05), 'hit_low', -1), (T('zwrot', 2.2), 'riser', -8), (T('ciemnosc', .05), 'hit_low', 0),
          (T('end', .2), 'oddech_dz', -8), (T('end', 2.78), 'jolt', 0), (T('end', 2.78), 'sting', 0), (T('end', 2.78), 'hit_low', 0)]

# --- cisza przed każdym uderzeniem i spokojniejszy środek (miejsce na lektora) ---
import numpy as _np
_SK = [T('karta', 2.42), T('gasnie', 2.78), T('zdjecie', 3.98), T('oko', 1.64), T('telefon', 4.62), T('lustro', 2.36), T('zwrot', .6), T('end', 2.78)]
_CI = [(T('pusto', .1), T('slady', .3))]
def _cisza(P, zdejmij=0):
    tt, dd = P; v = lambda x: float(_np.interp(x, tt, dd)); W = [(t - .5, t - .02) for t in _SK] + _CI; Q = [(x, d) for x, d in zip(tt, dd) if not any(a - .08 <= x <= b + .06 for a, b in W)]
    for a, b in W: Q += [(max(0, a - .06), v(a - .06)), (a, -62), (b, -62), (b + .04, v(b + .04))]
    Q.sort(); g = lambda x: 5 if T('judasz') <= x < T('zdjecie', 3.5) else 0
    return ([x for x, _ in Q], [d - g(x) for x, d in Q])
AUDIO['loops'] = {k: (_cisza(v) if k != 'roomtone' else v) for k, v in AUDIO['loops'].items()}
AUDIO['heartbeat'] = _cisza(AUDIO['heartbeat']); AUDIO['bed'] = _cisza(AUDIO['bed'])
