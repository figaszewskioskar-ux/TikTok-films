"""LEGENDY GROZY · BACKROOMS: POZIOM 1 — survival horror (własne postacie i wygląd)."""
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
PREVIEW_NO_VOICE = True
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
    ['karta', 0.15, '[tense] To jest Poziom pierwszy.'],
    ['karta', 1.3, '[whispering] Mówi się, że pod żółtymi korytarzami jest betonowy magazyn. I ci, którzy nigdy nie wrócili.'],
    ['wozny', 0.2, '[serious] Jak tam kiedyś wrócisz, młody… nie wsiadaj do windy, jak ktoś w niej stoi.', 'wozny'],
    ['kubaOk', 0.2, '[nervous] Nigdy tam nie wrócę.', 'kuba'],
    ['pokoj', 0.3, 'Druga trzynaście. Lampa znowu zaczęła buczeć.'],
    ['pokoj', 2.6, '[whispering] A ściana… znowu się ugięła.'],
    ['upadek', 0.2, 'Tym razem spadłem niżej.'],
    ['poziom1', 0.3, 'Beton. Kapiąca woda. I cisza, która dzwoni w uszach.'],
    ['ekwipunek', 0.3, 'Sprawdziłem plecak. Latarka, klucze woźnego, kreda i kartka od K.'],
    ['kreda', 0.3, 'Znaczyłem drogę kredą, żeby nie chodzić w kółko.'],
    ['kreda', 2.8, '[whispering] Ale na ścianie była już strzałka. Podpisana… K.'],
    ['kamera', 0.3, 'Kamera pod sufitem wciąż nagrywała. Na końcu coś przeszło.'],
    ['zagubieni', 0.3, 'Zagubieni. Dzieci, które nigdy nie wróciły.'],
    ['zagubieni', 2.8, '[whispering] Nie mają twarzy. I nie znoszą światła.'],
    ['latarka', 0.3, '[nervous] A bateria siadała. Dziesięć procent.'],
    ['drzwi', 0.3, 'Magazyn trzy.'],
    ['skrzynka', 0.3, 'Skrzynka z bezpiecznikami. Zasilanie windy. Brakowało dwóch.'],
    ['znalezione', 0.3, 'Drugi był w szafce. Trzeci… w kałuży.'],
    ['pogon', 0.2, '[scared] Usłyszały mnie.'],
    ['prad', 0.3, 'Dźwignia w dół. Światła zapaliły się po kolei, aż do windy.'],
    ['winda', 0.3, 'Drzwi się otworzyły. Pusta. Sprawdziłem dwa razy.'],
    ['lustro', 0.4, '[whispering] Pojechałem w górę. A w lustrze…'],
    ['lustro', 2.7, '[whispering] Ktoś już stał.'],
    ['epilog', 0.3, '[whispering] Mówi się, że na Poziomie pierwszym winda zawsze przyjeżdża pusta. Ale nigdy nie jedziesz nią sam.'],
    ['end', 0.4, '[whispering] Który poziom?', 'on'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('wozny'), T('pokoj'), T('poziom1'), T('zagubieni'), T('pogon'), T('prad'), T('winda'), T('lustro'), T('ciemnosc'), END],
                       [-20, -30, -20, -16, -10, -7, -18, -14, -6, -40, -40]),
           'drone': ([0, T('pokoj'), T('poziom1'), T('zagubieni'), T('prad'), T('lustro'), T('end')], [-40, -22, -12, -6, -24, -8, -30]),
           'roomtone': ([0, END], [-30, -30])},
    heartbeat=([0, T('kreda'), T('zagubieni'), T('pogon'), T('prad'), T('lustro', 2.4), T('lustro', 4.2), T('ciemnosc'), END], [-90, -16, -8, -4, -12, -4, -90, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -6)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'ekwipunek', 'znalezione')]
EXTRA += [(T('pokoj', 3.6), 'hit_low', 0), (T('pokoj', 3.6), 'sting', -4), (T('kreda', 2.8), 'sting', -5), (T('zagubieni', 2.8), 'hit_low', -1), (T('zagubieni', 2.8), 'sting', -3),
          (T('latarka', 2.4), 'hit_low', -2), (T('pogon'), 'sting', -4), (T('lustro', 1.0), 'riser', -5), (T('lustro', 2.4), 'hit_low', 0), (T('lustro', 2.4), 'sting', 0), (T('lustro', 4.8), 'hit_low', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
