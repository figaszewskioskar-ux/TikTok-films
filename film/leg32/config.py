"""LEGENDY GROZY · ŁOWCA SKÓR — Łódź, Bałuty: kamienica, pokój dziadka, klatka. Złoczyńca: fikcyjny ratownik (legenda inspirowana aferą łódzkiego pogotowia)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'dz': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'rat': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'zak': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'zak': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.5:80:0.3'}
VGAIN = {'zak': 2.0}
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
    ['karta', 0.15, '[tense] To jest Łowca skór.'],
    ['karta', 1.5, '[whispering] Mówi się, że w Łodzi na zmarłych mówiono „skóry”. I że ktoś na nie polował.'],
    ['dziadek', 0.15, 'Nocowałem u dziadka na Bałutach. Przy herbacie powiedział coś dziwnego.'],
    ['dziadek', 2.6, '[whispering] Jak przyjedzie karetka… nie zostawiaj mnie z nimi samego.', 'dz'],
    ['smiech', 0.3, 'Dziadku, to tylko bajki.', 'kuba'],
    ['serce', 0.15, '[urgent] O drugiej trzynaście dziadek złapał się za serce.'],
    ['telefon', 0.15, '[urgent] Wykręciłem dziewięć, dziewięć, dziewięć.'],
    ['okno', 0.3, '[tense] Karetka była pod blokiem po dwóch minutach. Za szybko.'],
    ['karawan', 0.15, '[whispering, tense] A za nią, bez świateł, wjechał czarny karawan.'],
    ['klatka', 0.15, '[tense] Ratownik szedł po klatce. Uśmiechał się.'],
    ['drzwi', 0.6, '[whispering] Spokojnie, synku.', 'rat'],
    ['usmiech', 0.3, '[whispering] Idź do kuchni. Zajmiemy się dziadkiem.', 'rat'],
    ['kuchnia', 0.15, '[whispering] Przez ścianę usłyszałem, jak dzwoni.'],
    ['szept', 0.4, '[whispering, eerie] Mam jedną skórę. Bałuty. Przyjeżdżajcie.', 'rat'],
    ['zakaz', 0.15, '[whispering, tense] Przypomniałem sobie słowa dziadka.'],
    ['swiatlo', 0.15, '[urgent] Wbiegłem do pokoju i zapaliłem światło.'],
    ['zostaje', 0.4, '[shouting] Ja zostaję!', 'kuba'],
    ['patrzy', 1.4, '[whispering, eerie] Szczęściarz z twojego dziadka.', 'rat'],
    ['odjazd', 0.15, 'Odjechali. Karetka i karawan. Razem.'],
    ['rano', 0.15, 'Rano dziadek żył.'],
    ['noc2', 0.15, '[whispering, tense] Następnej nocy zadzwonił jego stary telefon.'],
    ['zwrot', 0.5, '[whispering, eerie] Dobry wieczór… zakład pogrzebowy. Dzwonimy w sprawie Kuby.', 'zak'],
    ['okno2', 0.3, '[whispering] Pod oknem stał karawan. Kierowca do mnie machał.'],
    ['epilog', 0.15, 'Mówi się, że w Łodzi na zmarłych mówiono „skóry”. Gdy dzwonisz nocą po pomoc, nie zostawiaj chorego samego z obcymi. Bo karawan może już czekać.'],
    ['end', 0.6, '[whispering, eerie] Spokojnie… synku.', 'rat'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('dziadek'), T('serce'), T('okno'), T('klatka'), T('szept'), T('swiatlo'), T('odjazd'), T('rano'), T('noc2'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -26, -14, -10, -8, -6, -6, -16, -24, -12, -5, -24, -40]),
           'drone': ([0, T('serce'), T('klatka'), T('szept'), T('odjazd'), T('noc2'), T('zwrot'), T('end')], [-40, -18, -10, -6, -24, -12, -5, -30]),
           'wind': ([0, T('okno'), T('klatka'), T('odjazd'), T('rano'), T('okno2'), T('ciemnosc'), END], [-40, -18, -40, -18, -60, -16, -60, -60]),
           'roomtone': ([0, END], [-34, -34])},
    heartbeat=([0, T('serce'), T('klatka'), T('szept'), T('zostaje'), T('rano'), T('noc2'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -4, -6, -90, -12, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)], 'wind': [('wind', -8)],
           'click': [('tap', -6)], 'knock': [('door_lock', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end')]
EXTRA += [(T('serce', .2), 'sting', -6), (T('karawan', 2.8), 'hit_low', 0), (T('szept', .3), 'sting', -5), (T('swiatlo', 1.0), 'hit_low', 0), (T('patrzy', 1.4), 'hit_low', -2),
          (T('noc2', .6), 'ring', -8), (T('noc2', 2.2), 'ring', -8), (T('zwrot', 2.7), 'sting', -4), (T('okno2', .4), 'riser', -5), (T('okno2', 4.0), 'hit_low', 0), (T('okno2', 4.0), 'sting', 0),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
