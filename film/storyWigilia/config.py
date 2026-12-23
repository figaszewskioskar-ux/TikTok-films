"""STORY: Warsztat Grozy – świąteczna promocja −50% do Wigilii (z lektorem)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'dz': ('pqHfZKP75CvOlQylNhV4', 'eleven_v3', V3), 'les': ('pqHfZKP75CvOlQylNhV4', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'les': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,aecho=0.6:0.5:120|260:0.35|0.2'}
TEMPO = {'lektor': 1.08, 'dz': 0.98}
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
SEG = [
    ['hak', 0.3, '[warm, excited] Świąteczna promocja! Warsztat Grozy jest teraz o połowę taniej.'],
    ['prezent', 0.4, 'Zrób sobie prezent. I nagraj swój pierwszy film grozy jeszcze w te święta.'],
    ['co', 0.4, 'W środku: poradnik krok po kroku, silnik animacji z gotowym odcinkiem, dźwięki grozy i szablon scenariusza.'],
    ['cena', 0.3, 'Zamiast dziewięćdziesięciu dziewięciu złotych, czterdzieści dziewięć pięćdziesiąt. Tylko do Wigilii.'],
    ['cta', 0.3, '[warm] Link znajdziesz w bio. Wesołych… i strasznych świąt.'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-30, -30]),
    loops={'pozytywka': ([0, 0.4, END - 0.8, END], [-90, -17, -17, -40]), 'dzwonki': ([0, END], [-30, -30]), 'roomtone': ([0, END], [-38, -38])},
)
REALMAP = {'stab': [('boom', -10)], 'hit': [('boom', -12)], 'jolt': [('jolt', -6)], 'whoosh': [('whoosh', -12)]}
EXTRA = [(T('hak', .35), 'dzwonek_ding', -6), (T('prezent', 1.0), 'dzwonek_ding', -8), (T('cena', 1.3), 'dzwonek_ding', -4), (T('cta', 2.2), 'dzwonek_ding', -8)]
