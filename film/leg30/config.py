"""LEGENDY GROZY · BORUTA — zamek w Łęczycy, lochy, Łódź zimą (Piotrkowska, tramwaj, kamienica, podwórko-studnia). Złoczyńca: Boruta (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'tata': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3), 'prz': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'bor': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'bor': 'asetrate=48000*0.86,aresample=48000,atempo=1.1,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'bor': 2.3}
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
    ['karta', 0.15, '[tense] To jest Boruta.'],
    ['karta', 1.5, '[whispering] Najsłynniejszy polski diabeł. Mówi się, że mieszka w lochach zamku w Łęczycy i pilnuje skarbu.'],
    ['zamek', 0.15, 'Przed Mikołajkami pojechaliśmy z klasą na wycieczkę. Do zamku w Łęczycy, czterdzieści kilometrów od Łodzi.'],
    ['przewodnik', 0.3, 'Niczego tu nie dotykajcie!', 'prz'],
    ['lochy', 0.15, '[whispering] Zeszliśmy do lochów. Zimno, ciemno, czerwona cegła.'],
    ['szczelina', 0.15, '[whispering] W szczelinie muru coś błyszczało. Stara, złota moneta.'],
    ['kieszen', 0.15, '[whispering] Nikt nie patrzył. Schowałem ją do kieszeni.'],
    ['cien', 0.3, '[tense, slow] A wtedy w ciemności ktoś się zaśmiał.'],
    ['piotrkowska', 0.15, 'Wieczorem wracałem tramwajem przez Piotrkowską. Wszędzie świąteczne światełka.'],
    ['tramwaj', 0.15, '[tense] Naprzeciwko mnie stanął elegancki pan. W staroświeckim stroju. Z piórem przy czapce.'],
    ['odbicie', 0.15, '[whispering, tense] Spojrzałem w szybę. Jego odbicie miało rogi.'],
    ['pusto', 0.15, '[whispering] Mrugnąłem. Nikogo nie było. Tylko sadza. I ślady kopyt.'],
    ['kamienica', 0.15, 'Mieszkamy w starej kamienicy na Księżym Młynie.'],
    ['salon', 0.15, 'W domu było ciepło. Ubieraliśmy choinkę.', ],
    ['moneta', 0.15, '[whispering] Wyjąłem monetę z kieszeni. Była gorąca.'],
    ['lodowka', 0.15, '[tense, slow] Na moim liście do Mikołaja ktoś dopisał: Dukat za duszę. Umowa stoi.'],
    ['noc', 0.15, '[whispering] W nocy nie mogłem zasnąć.'],
    ['podworko', 0.15, '[tense] Na podwórku gasły okna. Jedno po drugim. A pod latarnią ktoś stał.'],
    ['klatka', 0.15, '[whispering, tense] Potem usłyszałem kopyta. Na schodach. Coraz bliżej.'],
    ['drzwi', 1.8, '[whispering, eerie] Kuba… oddaj, co moje.', 'bor'],
    ['okno', 0.15, '[urgent] Otworzyłem okno i wyrzuciłem monetę w śnieg.'],
    ['cisza', 0.15, '[whispering] Zrobiło się cicho.'],
    ['rano', 0.15, 'Rano były Mikołajki. Mama dała mi prezent. Od Mikołaja.'],
    ['prezent', 0.15, '[tense, slow] W środku leżała ta sama moneta. I kartka: Odsetki odbiorę w Wigilię.'],
    ['zwrot', 0.3, '[whispering, tense] W bombce na choince zobaczyłem odbicie pokoju. Za mną ktoś stał.'],
    ['epilog', 0.15, 'Mówi się, że Boruta wciąż pilnuje skarbu w lochach zamku w Łęczycy. A kto weźmie choć jedną monetę… zostaje jego dłużnikiem.'],
    ['end', 0.6, '[whispering, eerie] Oddaj, co moje.', 'bor'],
]
SKIP = []
_A, _B = T('piotrkowska'), T('noc')
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'groza': ([0, .2, T('zamek'), T('lochy'), T('cien'), _A, T('odbicie'), T('salon'), T('lodowka'), _B, T('drzwi'), T('cisza'), T('rano'), T('zwrot'), T('ciemnosc'), END], [-60, -10, -24, -14, -8, -24, -10, -30, -14, -12, -6, -30, -28, -6, -30, -40]),
           'tension': ([0, T('zamek'), T('lochy'), T('cien'), _A, T('odbicie'), T('salon'), T('lodowka'), _B, T('podworko'), T('drzwi'), T('cisza'), T('rano'), T('prezent'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -22, -16, -9, -22, -10, -28, -14, -14, -9, -6, -24, -26, -12, -5, -24, -40]),
           'drone': ([0, T('lochy'), T('cien'), _A, T('lodowka'), _B, T('drzwi'), T('rano'), T('zwrot'), T('end')], [-40, -22, -10, -30, -16, -12, -5, -34, -6, -30]),
           'wind': ([0, T('zamek'), T('lochy'), _A, T('salon'), T('okno'), T('cisza'), END], [-40, -16, -30, -24, -40, -14, -40, -60]),
           'roomtone': ([0, END], [-34, -34])},
    heartbeat=([0, T('lodowka'), T('klatka'), T('drzwi'), T('cisza'), T('rano'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -4, -6, -90, -8, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)], 'wind': [('wind', -8)],
           'coin': [('keys', -8)], 'laugh': [('breath', -4)], 'tram': [('elev_doors', -16)], 'syk': [('syk', -8)], 'pisze': [('scrape', -10)], 'click': [('tap', -6)],
           'hoof': [('knock', -10)], 'knock': [('knock', -2)], 'window': [('creak', -5)], 'paper': [('paper', -5)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'cisza')]
EXTRA += [(T('cien', 1.8), 'hit_low', -1), (T('cien', 1.8), 'sting', -4), (T('odbicie', 1.6), 'hit_low', -1), (T('lodowka', 3.4), 'sting', -5), (T('podworko', 2.8), 'hit_low', 0),
          (T('wizjer', .3), 'hit_low', 0), (T('wizjer', .3), 'sting', -3), (T('prezent', 1.9), 'hit_low', -2), (T('zwrot', .6), 'riser', -5), (T('zwrot', 4.6), 'hit_low', 0), (T('zwrot', 4.6), 'sting', 0),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
