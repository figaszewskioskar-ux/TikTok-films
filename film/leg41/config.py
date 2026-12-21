"""LEGENDY GROZY · LA LLORONA — Meksyk, rzeka, płacząca kobieta w bieli (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'wujek': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'ona': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}  # ona = La Llorona (głos kobiecy, obniżony, z pogłosem)
VFILTER = {'wujek': 'asetrate=48000*0.92,aresample=48000,atempo=1.05,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5', 'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'ona': 'asetrate=48000*0.9,aresample=48000,atempo=1.1,highpass=f=120,lowpass=f=6500,acompressor=threshold=-24dB:ratio=3,aecho=0.7:0.5:70|140:0.35|0.2'}
VGAIN = {'ona': 2.0}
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
    ['karta', 0.15, '[tense] To jest La Llorona.'],
    ['karta', 1.3, '[whispering] Mówi się, że w nocy płacze nad wodą. I szuka swoich dzieci.'],
    ['droga', 0.3, 'Święta w Meksyku. U wujka, w miasteczku na kanałach. Wujek wozi ludzi łodzią.'],
    ['wujek', 0.2, '[serious] Nie chodź nad kanał po zmroku. A jak usłyszysz płacz… nie idź za nim.', 'wujek'],
    ['kubaOk', 0.2, '[laughs] To tylko bajka, wujku.', 'kuba'],
    ['wieczor', 0.3, 'Za dwadzieścia dziesiąta. Znad kanału ktoś płakał.'],
    ['pies', 0.3, 'Pies skomlał i chował się w zaułku. A ja poszedłem za płaczem.'],
    ['sciezka', 0.3, 'Wzdłuż kanału. Obok wyspy z lalkami. Płacz był coraz bliżej.'],
    ['rzeka', 0.3, 'W wodzie stała kobieta. W białej, mokrej sukni.'],
    ['rzeka', 2.8, '[whispering] Płakała.'],
    ['pytanie', 0.5, '[crying] ¿Dónde están… mis hijos?', 'ona'],
    ['pytanie', 2.6, '[whispering] Gdzie są moje dzieci?'],
    ['odwraca', 0.6, '[whispering] Odwróciła się…'],
    ['ucieczka', 0.2, '[scared] Uciekałem. Nie odwracałem się.'],
    ['dom', 0.3, 'Wujek zamknął okiennice.'],
    ['dom', 2.4, '[angry] Poszedłeś za nią?!', 'wujek'],
    ['zdjecie', 0.3, '[sad] Tak zniknął mój brat. Tomás. Dziewięćdziesiąty ósmy.', 'wujek'],
    ['zdjecie', 2.8, '[whispering] A w tle zdjęcia… stała ona.'],
    ['noc', 0.3, 'Trzecia siedem. Płacz ucichł. Było za cicho.'],
    ['okno', 0.4, 'Coś stuknęło w szybę.'],
    ['okno', 2.7, '[whispering] Mokra dłoń. Od środka.'],
    ['slady', 0.3, 'Mokre ślady bosych stóp. Prosto do łazienki.'],
    ['slady', 3.2, '[whispering] A stamtąd… płacz.'],
    ['zwrot', 0.3, 'Wanna była pełna.'],
    ['zwrot', 2.9, '[whispering] Znalazłam… mojego syna.', 'ona'],
    ['epilog', 0.3, '[whispering] Mówi się, że nad kanałami Meksyku wciąż słychać płacz. Kto pójdzie za nim, ten już nigdy nie wraca do domu.'],
    ['end', 0.4, '[crying] ¿Dónde están… mis hijos?', 'ona'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('droga'), T('wieczor'), T('sciezka'), T('rzeka'), T('odwraca'), T('ucieczka'), T('dom'), T('okno'), T('zwrot'), T('ciemnosc'), END],
                       [-20, -30, -27, -21, -17, -9, -10, -22, -14, -8, -40, -40]),
           'drone': ([0, T('sciezka'), T('rzeka'), T('odwraca'), T('dom'), T('okno'), T('zwrot'), T('end')], [-40, -22, -12, -6, -28, -12, -8, -30]),
           'rzeka': ([0, T('wieczor'), T('sciezka'), T('rzeka'), T('ucieczka'), T('dom'), T('ciemnosc'), END], [-90, -32, -24, -16, -22, -90, -90, -90]),
           'placz_loop': ([0, T('wieczor'), T('pies'), T('sciezka'), T('rzeka'), T('odwraca'), T('ucieczka'), T('dom'), T('slady'), T('zwrot'), T('ciemnosc'), END], [-90, -16, -12, -9, -8, -90, -10, -90, -12, -10, -90, -90])},
    heartbeat=([0, T('sciezka'), T('rzeka'), T('odwraca'), T('dom'), T('slady'), T('zwrot', 2.4), T('ciemnosc'), END], [-90, -16, -10, -5, -90, -8, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'zdjecie')]
EXTRA += [(T('karta', 1.2), 'placz2_daleko', -4), (T('wieczor', 1.2), 'placz2_daleko', -2), (T('pies', .2), 'skowyt', -12), (T('pies', 1.4), 'placz2_daleko', 0),
          (T('sciezka', .6), 'placz2_daleko', 1), (T('rzeka', .4), 'placz2', -1), (T('pytanie', .2), 'placz2', 1),
          (T('odwraca', 1.2), 'riser', -6), (T('odwraca', 2.4), 'hit_low', 0), (T('odwraca', 2.4), 'sting', 0), (T('ucieczka', .3), 'placz2', 0),
          (T('zdjecie', 2.6), 'sting', -6), (T('okno', .2), 'placz2_daleko', -2), (T('okno', 2.6), 'hit_low', -1), (T('okno', 2.6), 'sting', -4), (T('slady', .2), 'kapanie', -10), (T('slady', 2.6), 'placz2', -3),
          (T('zwrot', .2), 'kapanie', -8), (T('zwrot', 1.0), 'riser', -5), (T('zwrot', 2.4), 'hit_low', 0), (T('zwrot', 2.4), 'sting', 0), (T('zwrot', 3.2), 'placz2', 1),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3), (T('end', .2), 'placz2', -3)]
