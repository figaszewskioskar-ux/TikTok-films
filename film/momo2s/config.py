"""MOMO 2 · zapowiedź na story. Wzięte z: LEGENDY GROZY · MOMO 2: GRA — film kinowy ok. 8 min. Kontynuacja Momo: blok Kuby, klatka, winda, piwnica, puste mieszkanie naprzeciwko. Złoczyńca: Momo / „Opiekun”."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'ewa': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'tata': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3), 'policjant': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3),
          'bartek': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'momo': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'ewa': 'asetrate=48000*1.04,aresample=48000,atempo=0.97',
           'bartek': 'asetrate=48000*1.06,aresample=48000,atempo=0.95,highpass=f=300,lowpass=f=3400',
           'momo': 'asetrate=48000*0.82,aresample=48000,atempo=1.15,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.5:80:0.3'}
VGAIN = {'momo': 2.2, 'bartek': 1.3}
TEMPO = {'lektor': 1.05}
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
    ['tel', 0.5, '[whispering, eerie] Tęskniłeś, Kuba?', 'momo'],
    ['twarzS', 0.2, '[tense] Myślałeś, że to koniec? Momo wraca.'],
    ['kor', 0.2, '[whispering] Cały film… dziś o siedemnastej. Na YouTube.'],
    ['karta', 0.9, 'Link w bio. Nie oglądaj sam.'],
]
SKIP = []
AUDIO = dict(bed=([0, END], [-34, -34]), loops={'tension': ([0, END - 6, END - 5.5, END], [-12, -6, -16, -30]), 'drone': ([0, END - 6, END], [-14, -6, -30]), 'roomtone': ([0, END], [-32, -32])},
             heartbeat=([0, END - 6, END - 5.5, END], [-10, -6, -90, -90]))
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'notif': [('notif', -4)], 'creak': [('creak', -5)]}
EXTRA = [(0.1, 'hit_low', -4)] + [(a, 'hit_low', -6) for n, a, b in SCENES[1:]] + [(T('karta'), 'sting', -3)]
