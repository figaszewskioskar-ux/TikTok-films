"""LEGENDY GROZY · ŁOPI (2D) — Kaszuby między świętami a Sylwestrem, pukanie w szybę głosem brata."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'brat': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'lopi': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'babcia': 'highpass=f=90', 'brat': 'highpass=f=130,rubberband=pitch=1.22:formant=preserved', 'lopi': 'highpass=f=110,asplit=3[a][b][c];[a]asetrate=48000*1.18,aresample=48000,atempo=0.8475,rubberband=pitch=1.42:formant=preserved[x];[b]asetrate=48000*1.24,aresample=48000,atempo=0.8065,rubberband=pitch=1.62:formant=preserved,adelay=28,volume=0.75[y];[c]rubberband=pitch=0.72,volume=0.32[z];[x][y][z]amix=inputs=3:normalize=0,acompressor=threshold=-26dB:ratio=3,volume=15dB,alimiter=limit=0.8:level=disabled,aecho=0.8:0.8:23|61:0.22|0.13'}
TEMPO = {'lektor': 1.1}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'lopi': 1.2, 'brat': 1.05}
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
    ['puk', 0.35, '[scared, shivering] Otwórzcie! Zimno mi!', 'brat'],
    ['promo', 0.03, 'Tę legendę zrobiliśmy w Warsztacie Grozy. Ty też możesz zrobić własną. Link jest w bio. Promocja tylko do końca grudnia.'],
    ['koniec', 0.1, '[flat, emotionless] Zimno mi…', 'lopi'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -14), (T('puk', 3.3), -6), (T('skok'), -4), (T('skok', .88), 0), (T('skok', .92), -60), (T('promo', .4), -40), (T('promo', 7), -34), (T('koniec'), -14), (T('koniec', 1.15), -6), (T('koniec', 1.7), -90), (END, -90)),
        'drone': _K((0, -12), (T('skok'), -6), (T('skok', .92), -60), (T('promo', .4), -30), (T('koniec'), -12), (T('koniec', 1.7), -60), (END, -90)),
        'wind': _K((0, -14), (T('skok'), -30), (T('promo'), -40), (T('koniec'), -18), (END, -60)),
    },
    heartbeat=_K((0, -8), (T('puk', 3), -2), (T('skok', .88), -2), (T('promo'), -90), (T('koniec', -.05), -90), (T('koniec'), -6), (T('koniec', 1.7), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(T('puk', d), 'stuk', 3) for d in (.04, .18, .32)] + [(T('puk', .48), 'hit_low', 0), (T('puk', .48), 'jolt', -6), (T('skok', .03), 'jolt', 0), (T('skok', .03), 'sting', -1), (T('skok', .03), 'hit_low', 0), (T('skok', .1), 'krzyk_b', -5), (T('promo', .02), 'whoosh', -5), (T('promo', 2.0), 'whoosh', -8), (T('promo', 4.5), 'whoosh', -9), (T('promo', 6.7), 'tap', 3), (T('koniec', 1.22), 'jolt', 0), (T('koniec', 1.22), 'hit_low', 0), (T('koniec', 1.22), 'sting', 0)]
