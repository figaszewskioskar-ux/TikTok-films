"""WSTAWKA PARTNERA 2"""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'ha': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'ha': 'asetrate=48000*1.02,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.3}
TARGET = None
SQUEEZE = .7
MAXP = {'ha': .32, 'lektor': .4}
SYNC = {}
VGAIN = {'ha': 1.35}
CZYTELNOSC = 13
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
GAPY = {'hak': .08, 'paczka': .05, 'cena': .9}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, 'Chcesz robić takie filmy jak ja?'],
    ['paczka', 0.02, 'Warsztat Grozy! Poradnik, szablony, silnik i dźwięki!'],
    ['cena', 0.45, 'Link w profilu!'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -20), (END, -30)),
        'drone': _K((0, -13), (END, -20)),
    },
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
PRZ = [(T('paczka', a + d), n, g) for a in (0, .46, .92, 1.38) for d, n, g in ((0, 'whoosh', -7), (.18, 'hit_low', -5))]
EXTRA = PRZ + [(0, 'hit_low', -2), (.02, 'lancuch', -4), (.5, 'hit_low', 0), (.95, 'hit_low', 1), (1.42, 'trzask_metal', -2), (1.45, 'hit_low', 2)] + [(T('cena', .02), 'whoosh', -3), (T('cena', .3), 'hit_low', 1), (T('cena', .34), 'dzwonek_ding', -6), (T('cena', .97), 'hit_low', -4), (T('cena', 1.0), 'monety', -8)]
