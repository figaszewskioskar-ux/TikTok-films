"""STORY: Warsztat Grozy -50% do świąt (z lektorem)."""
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
    ['hak', 0.2, 'Promocja nadal trwa. Warsztat Grozy jest o połowę taniej, aż do świąt.'],
    ['co', 0.2, 'W środku pokazuję, jak robię te animacje. Poradnik, rozbiórka odcinka, szablony, dźwięki i silnik animacji.'],
    ['cena', 0.2, 'Zamiast dziewięćdziesięciu dziewięciu złotych, czterdzieści dziewięć pięćdziesiąt. Do dwudziestego czwartego grudnia.'],
    ['cta', 0.2, 'Link znajdziesz w bio. Wesołych Świąt!'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-30, -30]),
    loops={'roomtone': ([0, END], [-36, -36])},
)
REALMAP = {'stab': [('boom', -10)], 'hit': [('elev_ding', -8)], 'jolt': [('jolt', -6)], 'whoosh': [('whoosh', -10)]}
EXTRA = []
