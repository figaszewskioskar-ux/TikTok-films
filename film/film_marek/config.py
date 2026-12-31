"""FILM: kanał kupującego Warsztat Grozy."""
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
SYNC = {}
VGAIN = {'ha': 1.35}
CZYTELNOSC = 13
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
GAPY = {n: .28 for n, _, _ in SCENES} | {'koniec': .9}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['kot', 0.1, 'Kojarzysz tego kota?'],
    ['feed', 0.1, 'Mógł ci wyskoczyć na TikToku w tym tygodniu.'],
    ['kal', 0.1, 'Ta osoba dwudziestego trzeciego grudnia kupiła nasz Warsztat Grozy.'],
    ['kal', 3.3, 'Pięć dni później wrzuciła film.'],
    ['marek', 0.1, 'Ponad siedemset tysięcy wyświetleń!'],
    ['marek', 2.95, 'W dwa dni osiem filmów. Razem ponad półtora miliona wyświetleń!'],
    ['prawda', 0.15, 'Czy każdy tak będzie miał? Nie, i nikt ci tego nie obieca.'],
    ['prawda', 3.1, 'Ale ty też możesz zacząć.'],
    ['robi', 0.15, 'W Warsztacie masz poradnik krok po kroku, szablony, silnik animacji i dźwięki.'],
    ['robi', 4.5, 'Bohatera wymyślasz sam. Najważniejsza jest kreatywność.'],
    ['my', 0.15, 'Tak pracujemy na naszym kanale. Prawie pięć milionów wyświetleń.'],
    ['cena', 0.1, 'Możesz nawet zaproponować własną cenę.'],
    ['koniec', 0.2, 'Link w bio. A jaki byłby twój bohater? Napisz w komentarzu!'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -24), (T('kal'), -26), (T('prawda'), -20), (T('prawda', 3), -34), (END, -60)),
        'drone': _K((0, -16), (T('prawda'), -14), (T('prawda', 3), -26), (T('koniec'), -20), (END, -60)),
    },
    heartbeat=_K((0, -12), (T('marek', -.1), -10), (T('marek'), -90), (T('prawda'), -8), (T('prawda', 2.9), -8), (T('prawda', 3), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', 0), (.05, 'whoosh', -5), (.55, 'dzwonek_ding', -8)] + [(T('feed', x), 'whoosh', -9) for x in (0, .55, 1.05, 1.5)] + [(T('feed', 2.4), 'tap', 4), (T('feed', 2.4), 'dzwonek_ding', -9), (T('kal', .02), 'whoosh', -7), (T('kal', 1.5), 'hit_low', 0)] + [(T('kal', 3.3 + .24 * i), 'tap', 3) for i in range(5)] + [(T('kal', 4.75), 'hit_low', 0), (T('kal', 4.75), 'dzwonek_ding', -8), (T('marek', .02), 'whoosh', -7), (T('marek', 2.2), 'dzwonek_ding', -8), (T('marek', 3), 'hit_low', -3), (T('marek', 5.2), 'hit_low', 0), (T('marek', 6.3), 'dzwonek_ding', -6), (T('prawda', .02), 'hit_low', 1), (T('prawda', .02), 'sting', -12), (T('prawda', 3.2), 'dzwonek_ding', -7), (T('robi', .02), 'whoosh', -7)] + [(T('robi', x), 'tap', 3) for x in (.9, 2, 3.1, 4.2)] + [(T('robi', 2.4), 'whoosh', -10), (T('my', .02), 'whoosh', -7), (T('my', .9), 'hit_low', -1), (T('my', 2.3), 'dzwonek_ding', -7), (T('cena', .02), 'whoosh', -7), (T('cena', 1.2), 'tap', 4), (T('cena', 1.9), 'dzwonek_ding', -9), (T('koniec', .1), 'hit_low', 0), (T('koniec', .15), 'dzwonek_ding', -8)]
