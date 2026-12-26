"""STORY 15 s · Skarbnik + Warsztat Grozy."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'gleb': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'skarbnik': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'dziadek': 'highpass=f=80', 'gleb': 'highpass=f=180,lowpass=f=3400,aecho=0.7:0.6:140|310|520:0.5|0.35|0.2', 'skarbnik': 'asetrate=48000*0.84,aresample=48000,atempo=1.12,aecho=0.7:0.5:80|180:0.35|0.2'}
TEMPO = {'lektor': 1.1}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'gleb': 1.15, 'skarbnik': 1.2}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['duch', 0.55, '[deep, slow, menacing whisper] Nie idź tam, synku.', 'skarbnik'],
    ['promo', 0.05, 'Zrób własną legendę w Warsztacie Grozy. Czterdzieści dziewięć pięćdziesiąt, tylko do końca grudnia.'],
    ['promo', 5.3, 'Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -12), (T('duch', 2.75), -5), (T('promo', .05), -60), (T('promo', .5), -36), (T('promo', 9.9), -32), (T('koniec'), -14), (END, -60)),
        'drone': _K((0, -10), (T('duch', 2.75), -6), (T('promo', .05), -50), (T('promo', .5), -28), (T('koniec'), -12), (END, -60)),
    },
    heartbeat=_K((0, -6), (T('duch', 2.75), -2), (T('promo'), -90), (T('koniec', -.05), -90), (T('koniec'), -6), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', -2), (T('duch', .95), 'jolt', -4), (T('duch', .95), 'hit_low', 0), (T('duch', 2.4), 'sting', -4), (T('promo', .02), 'whoosh', -5), (T('promo', 2.5), 'whoosh', -8), (T('promo', 2.6), 'dzwonek_ding', -12), (T('promo', 5.3), 'whoosh', -8), (T('promo', 6.45), 'tap', 3), (T('promo', 7.2), 'dzwonek_ding', -10), (T('promo', 8.0), 'hit_low', -6), (T('koniec', .1), 'hit_low', -1), (T('koniec', .3), 'gwizd_dol', -3)]
