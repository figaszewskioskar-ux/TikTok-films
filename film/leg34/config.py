"""LEGENDY GROZY · NIEZNAJOMY Z KAMERKI — pokój Kuby (nocny live), blok naprzeciwko z pizzerią, przedpokój. Złoczyńca: Nieznajomy (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'nz': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'nz': 'asetrate=48000*0.92,aresample=48000,atempo=1.06,aecho=0.5:0.4:80:0.25'}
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
SEG = []
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('mama'), T('live'), T('czat1'), T('czat2'), T('wylacza'), T('okno'), T('rodzice'), T('noc2'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -28, -22, -12, -8, -8, -6, -20, -12, -5, -24, -40]),
           'drone': ([0, T('czat1'), T('czat2'), T('okno'), T('rodzice'), T('noc2'), T('zwrot'), T('end')], [-40, -18, -10, -6, -26, -12, -5, -30]),
           'roomtone': ([0, END], [-32, -32])},
    heartbeat=([0, T('czat2'), T('strach'), T('okno'), T('rodzice'), T('noc2'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -5, -90, -12, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'live', 'czat1', 'odwrot', 'czat2')]
EXTRA += [(T('czat1', .6), 'sting', -6), (T('czat2', 2.2), 'hit_low', 0), (T('czat2', 2.2), 'sting', -5), (T('wylacza', 2.4), 'hit_low', -2), (T('okno', 1.8), 'sting', -4), (T('policja', 2.4), 'hit_low', -2),
          (T('zwrot', .4), 'riser', -5), (T('zwrot', 4.6), 'hit_low', 0), (T('zwrot', 4.6), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
