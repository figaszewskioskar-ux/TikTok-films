"""STORY: kanał kupującego Warsztat Grozy (relacja 9:16)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'ha': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'ha': 'asetrate=48000*1.02,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2}
TARGET = None
SQUEEZE = .7
MAXP = {'ha': .32, 'lektor': .4}
GAPY = {'kot': .45, 'marek': .35, 'promo': .3}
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
    ['kot', 0.1, 'Kojarzysz tego kota?'],
    ['marek', 0.1, 'Ta osoba kupiła Warsztat Grozy dwudziestego trzeciego grudnia.'],
    ['marek', 3.2, 'Pięć dni później wrzuca film. W dwa dni osiem filmów i ponad półtora miliona wyświetleń!'],
    ['promo', 0.1, 'Ty też możesz zacząć. Najważniejsza jest kreatywność.'],
    ['promo', 2.7, 'Warsztat Grozy, czterdzieści dziewięć pięćdziesiąt. Link w bio.'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -22), (T('promo'), -30), (T('koniec'), -16), (END, -60)),
        'drone': _K((0, -16), (T('promo'), -26), (T('koniec'), -12), (END, -60)),
    },
    heartbeat=_K((0, -14), (T('promo', -.1), -14), (T('promo'), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', 0), (.05, 'whoosh', -5), (.55, 'dzwonek_ding', -8), (T('marek', .02), 'whoosh', -6), (T('marek', .75), 'hit_low', -5), (T('marek', 1.9), 'whoosh', -8), (T('marek', 3.2), 'hit_low', -4), (T('marek', 5.4), 'riser', -12), (T('marek', 6.4), 'dzwonek_ding', -6), (T('marek', 6.4), 'hit_low', -1), (T('promo', .02), 'whoosh', -6), (T('promo', 1.95), 'tap', 3), (T('promo', 2.4), 'dzwonek_ding', -8), (T('koniec', .1), 'hit_low', 0), (T('koniec', .15), 'dzwonek_ding', -8)]
