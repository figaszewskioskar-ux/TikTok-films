"""STORY 15 s: Hachishakusama i Warsztat Grozy (relacja 9:16)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'ha': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'ha': 'asetrate=48000*1.02,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2}
TARGET = None
SQUEEZE = .88
MAXP = {'ha': .32, 'lektor': .4}
GAPY = {'plot': .3, 'promo': .3}
SYNC = {}
VGAIN = {'ha': 1.35}
CZYTELNOSC = 13
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['plot', 1.7, '[whispering, creepy, slow] Kuuuba… po… po…', 'ha'],
    ['promo', 0.05, 'Zrób własną legendę w Warsztacie Grozy. Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 5.3, 'Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'cykady': _K((0, -13), (T('plot', 1.25), -11), (T('plot', 1.3), -90), (END, -90)),
        'tension': _K((0, -12), (T('plot', 3.85), -5), (T('promo', .05), -60), (T('promo', .5), -36), (T('promo', 9.9), -32), (T('koniec'), -14), (END, -60)),
        'drone': _K((0, -10), (T('plot', 3.85), -6), (T('promo', .05), -50), (T('promo', .5), -28), (T('koniec'), -12), (END, -60)),
    },
    heartbeat=_K((0, -6), (T('plot', 3.85), -2), (T('promo'), -90), (T('koniec', -.05), -90), (T('koniec'), -6), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', -1), (.02, 'sting', -9), (.1, 'drzwi_skrzyp', -5), (.35, 'gluche_po', 2), (.65, 'gluche_po', 2), (.95, 'gluche_po', 3), (T('plot', 1.32), 'hit_low', 1), (T('plot', 1.32), 'sting', -9), (T('promo', .02), 'whoosh', -5), (T('promo', 2.5), 'whoosh', -8), (T('promo', 2.6), 'dzwonek_ding', -12), (T('promo', 5.3), 'whoosh', -8), (T('promo', 6.45), 'tap', 3), (T('promo', 7.2), 'dzwonek_ding', -10), (T('promo', 8.0), 'hit_low', -6), (T('koniec', .1), 'hit_low', 1), (T('koniec', .3), 'gluche_po', 3)]
