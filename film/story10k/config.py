"""STORY: 10 000 obserwujących – podziękowanie i -50% na Warsztat Grozy przez 3 dni.  (stary opis: 10 000 obserwujących = -50% na Warsztat Grozy. Bez lektora. (wzór z LESZY — wieś pod lasem, zimowy las, izba dziadka. Leszy woła głosem bliskich i prowadzi w kółko."""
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
    ['hak', 0.2, '[excited] Jest nas dziesięć tysięcy!'],
    ['dzieki', 0.3, '[warmly] Dziękuję. Każdy z was robi ten kanał. Dlatego mam dla was prezent.'],
    ['rabat', 0.2, '[excited] Minus pięćdziesiąt procent na Warsztat Grozy. Zamiast dziewięćdziesięciu dziewięciu złotych… czterdzieści dziewięć pięćdziesiąt.'],
    ['czas', 0.3, 'Ale tylko przez trzy dni. Do poniedziałku, do północy.'],
    ['cta', 0.2, 'Link w bio. [whispering] Dzięki, że jesteście.'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('dzieki'), T('rabat'), T('cta'), END], [-16, -18, -12, -14, -40]),
           'drone': ([0, END], [-18, -30]),
           'wind': ([0, END], [-22, -40])},
    heartbeat=([0, T('dzieki'), T('rabat'), T('cta', 4.2), END], [-14, -24, -10, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)]}
EXTRA = [(T('rabat', 2.6), 'elev_ding', -2), (T('rabat', 2.6), 'hit_low', -1), (T('czas', .4), 'hit_low', -1), (T('czas', .4), 'sting', -8), (T('rabat', 1.8), 'hit_low', -6), (T('hak', .2), 'riser', -10), (T('cta', .1), 'hit_low', -4), (T('cta', 4.3), 'sting', -2), (0.3, 'hit_low', 0), (0.3, 'sting', -6), (T('hak', 2.1), 'hit_low', -2), (T('rabat', .2), 'hit_low', 0), (T('rabat', .2), 'sting', -4), (T('cta', 3.0), 'riser', -8), (T('cta', 4.3), 'hit_low', -2)]
