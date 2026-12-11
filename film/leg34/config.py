"""LEGENDY GROZY · NIEZNAJOMY Z KAMERKI — pokój Kuby (nocny live), blok naprzeciwko z pizzerią, przedpokój. Złoczyńca: Nieznajomy (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'nz': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'nz': 'asetrate=48000*0.92,aresample=48000,atempo=1.06,aecho=0.5:0.4:80:0.25'}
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
    ['karta', 0.15, '[tense] To jest Nieznajomy z kamerki.'],
    ['karta', 1.6, '[whispering] Mówi się, że ogląda nocne transmisje. I czeka, aż pokażesz za dużo.'],
    ['mama', 0.2, 'Wieczorem mama zobaczyła, że znowu szykuję live’a.'],
    ['mamaClose', 0.2, 'Kuba, nie pokazuj w internecie, gdzie mieszkasz. I nie rób live’ów w nocy.', 'mama'],
    ['kubaOk', 0.3, 'Mamo, wiem. Nic się nie stanie.', 'kuba'],
    ['setup', 0.2, '[tense] Za trzynaście dwunasta włączyłem kamerkę.'],
    ['live', 0.2, 'Na czacie sami znajomi. Aż ktoś napisał: cześć, Kuba.'],
    ['czat1', 0.4, '[whispering] Nie znałem go. Zapytał: kto stoi za tobą?'],
    ['odwrot', 0.2, '[tense] Odwróciłem się. Nikogo.'],
    ['odwrot', 2.7, '[whispering] Ale widzowie widzieli coś innego.'],
    ['czat2', 0.4, '[whispering, tense] Napisał, że mam fajny plakat… i że widzi pizzerię z mojego okna.'],
    ['strach', 0.3, '[whispering] Wiedział, gdzie mieszkam.'],
    ['naprzeciw', 0.3, '[whispering, eerie] A w bloku naprzeciwko ktoś oglądał mój live. Z bliska.'],
    ['wylacza', 0.2, '[urgent] Wyłączyłem transmisję. Ale zielona dioda dalej świeciła.'],
    ['naklejka', 0.3, 'Zakleiłem kamerkę. Wtedy przyszedł SMS.'],
    ['sms', 0.5, '[whispering, eerie] Nie zasłaniaj. Lubię patrzeć. Podejdź do okna, Kuba.', 'nz'],
    ['okno', 0.3, '[whispering, tense] W bloku naprzeciwko, w ciemnym oknie… ktoś do mnie machał.'],
    ['zaslony', 0.2, '[urgent] Zasunąłem zasłony i pobiegłem do rodziców.'],
    ['rodzice', 0.3, 'Powiedziałem im wszystko. Tata od razu zadzwonił na sto dwanaście.'],
    ['policja', 0.3, '[tense] Policja sprawdziła tamto okno. Mieszkanie było puste. Od roku nikt tam nie mieszka.'],
    ['noc2', 0.3, '[whispering] O trzeciej siedem dostałem powiadomienie. Nieznajomy rozpoczął transmisję.'],
    ['zwrot', 0.2, '[whispering, tense] Tytuł: kuba śpi. Na ekranie byłem ja. Z góry.'],
    ['zwrot', 3.0, '[whispering, eerie] Dobranoc, Kuba.', 'nz'],
    ['epilog', 0.15, 'Mówi się, że Nieznajomy ogląda każdy nocny live. Wystarczy plakat albo widok z okna… i już wie, gdzie mieszkasz.'],
    ['end', 0.6, '[whispering, eerie] Widzę cię.', 'nz'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('mama'), T('live'), T('czat1'), T('czat2'), T('wylacza'), T('okno'), T('rodzice'), T('noc2'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -28, -22, -12, -8, -8, -6, -20, -12, -5, -24, -40]),
           'drone': ([0, T('czat1'), T('czat2'), T('okno'), T('rodzice'), T('noc2'), T('zwrot'), T('end')], [-40, -18, -10, -6, -26, -12, -5, -30]),
           'roomtone': ([0, END], [-32, -32])},
    heartbeat=([0, T('czat2'), T('strach'), T('okno'), T('rodzice'), T('noc2'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -5, -90, -12, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'live', 'czat1', 'odwrot', 'czat2')]
EXTRA += [(T('czat1', .6), 'sting', -6), (T('czat2', 2.2), 'hit_low', 0), (T('czat2', 2.2), 'sting', -5), (T('wylacza', 2.4), 'hit_low', -2), (T('okno', 1.8), 'sting', -4), (T('policja', 2.4), 'hit_low', -2),
          (T('zwrot', .4), 'riser', -5), (T('zwrot', 4.6), 'hit_low', 0), (T('zwrot', 4.6), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
