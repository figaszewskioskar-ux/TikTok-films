"""Story: Warsztat Grozy – krótka zachęta do zakupu (ok. 15 s), postacie z legend, cena 99 zł do 24.12 (od 25.12: 200 zł). Najpierw bez lektora."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.06'}
TEMPO = {'lektor': 1.06}
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
END = SCENES[-1][2]
SEG = [
    ['hak', 0.2, '[whispering] Taki horror… zrobisz sam.'],
    ['potwory', 0.1, '[tense] Postacie. Dekoracje. Nocny strach. I zwrot akcji.'],
    ['paczka', 0.1, '[confident] Wszystko jest w Warsztacie Grozy. Poradnik, silnik animacji, dźwięki i gotowe prompty.'],
    ['cena', 0.1, '[excited] Do dwudziestego czwartego grudnia tylko dziewięćdziesiąt dziewięć złotych. Od świąt dwieście. Link w bio.'],
]
SKIP = []
AUDIO = dict(bed=([0, END], [-30, -30]),
             loops={'tension': ([0, 3.0, 3.2, 11.0, END], [-20, -8, -18, -24, -40]), 'drone': ([0, 3.0, 3.2, 11.0, END], [-30, -10, -22, -26, -40]), 'roomtone': ([0, END], [-42, -42])})
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -3)], 'whoosh': [('whoosh', -8)], 'tap': [('tap', -6)]}
EXTRA = [(0.05, 'hit_low', -4), (0.3, 'sting', -6), (3.2, 'hit_low', -4), (7.2, 'hit_low', -5), (11.0, 'hit_low', -3), (13.6, 'hit_low', -2), (13.6, 'sting', -4)]
