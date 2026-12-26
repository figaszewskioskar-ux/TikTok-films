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
    ['karta', 0.2, '[tense] To jest Łopi. Kaszubski upiór.'],
    ['karta', 3.2, '[whispering] Budzi się w trumnie o północy. I zjada własną koszulę.'],
    ['wies', 0.2, 'Kaszuby. Dom babci pod Kartuzami. Kilka dni przed Sylwestrem.'],
    ['brat', 0.2, '[cheerful] Zaraz wracam!', 'brat'],
    ['brat', 1.9, 'Mój młodszy brat poszedł tylko do sąsiadów.'],
    ['zegar', 0.2, '[tense] Minęły dwie godziny. Nie wracał.'],
    ['okno', 0.9, '[whispering] I wtedy coś zapukało w szybę.'],
    ['glos', 0.3, '[scared, shivering] Otwórzcie! Zimno mi!', 'brat'],
    ['glos', 2.9, '[whispering] To był jego głos.'],
    ['usta', 0.2, 'Już otwierałem usta.'],
    ['usta', 1.9, '[whispering, urgent] Cicho!', 'babcia'],
    ['zakaz', 0.2, '[whispering, serious] Gdy Łopi puka w okno, nie odezwij się.', 'babcia'],
    ['zakaz', 3.6, '[whispering, serious] Jedno słowo ściągnie nieszczęście na cały dom.', 'babcia'],
    ['znak', 0.3, '[whispering] Ta dłoń miała za długie palce.'],
    ['dalej', 0.2, 'Pukanie ucichło. I poszło dalej. Od domu do domu.'],
    ['slady', 0.2, '[whispering] A na śniegu… ani jednego śladu.'],
    ['sasiad', 0.3, '[tense] Ktoś mu odpowiedział.'],
    ['sasiad', 2.5, '[whispering] Światła zgasły. Jedno po drugim.'],
    ['telefon', 0.2, 'Zadzwonił telefon.'],
    ['telefon', 2.7, '[whispering, scared] Staś?', 'kuba'],
    ['telefon', 4.2, '[sleepy] Kuba? Nocuję u sąsiadów. Zasypało drogę.', 'brat'],
    ['odezwal', 0.2, '[whispering, horrified] Kubuś… odezwałeś się.', 'babcia'],
    ['srodek', 0.3, '[whispering] Dotknąłem odcisku na szybie.'],
    ['srodek', 3.0, '[whispering, scared] Był po naszej stronie.'],
    ['zwrot', 1.0, '[flat, emotionless] Zimno mi…', 'lopi'],
    ['epilog', 0.3, '[whispering] Mówi się, że puka tam, gdzie na kogoś czekają. I zawsze zna jego głos.'],
    ['szron', 0.3, '[serious] Kto przetrwał, zostawia znak. Protokół.'],
    ['szron', 4.6, 'Tę legendę zrobiliśmy w Warsztacie Grozy. Ty też możesz zrobić własną. Link jest w bio. Promocja tylko do końca grudnia.'],
    ['wybor', 0.4, '[whispering] Milczysz… czy sprawdzasz?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -20), (T('karta', 3.2), -14), (T('wies'), -30), (T('brat'), -44), (T('zegar'), -26), (T('okno'), -18), (T('okno', 2.4), -10), (T('glos'), -16), (T('usta'), -14), (T('zakaz'), -22), (T('znak'), -16), (T('dalej'), -20), (T('slady'), -16), (T('sasiad'), -16), (T('sasiad', 2.6), -9), (T('telefon'), -30), (T('odezwal'), -14), (T('srodek'), -18), (T('srodek', 5.4), -6), (T('zwrot', .1), -60), (T('zwrot', .6), -60), (T('zwrot', .7), -8), (T('zwrot', 4.8), -3), (T('ciemnosc'), -60), (T('epilog'), -26), (T('szron'), -26), (T('szron', 4.6), -40), (T('wybor'), -22), (T('wybor', 5), -8), (T('wybor', 5.7), -60), (END, -60)),
        'drone': _K((0, -16), (T('wies'), -26), (T('brat'), -40), (T('zegar'), -22), (T('okno'), -16), (T('zakaz'), -20), (T('dalej'), -18), (T('sasiad', 2.6), -12), (T('telefon'), -26), (T('odezwal'), -16), (T('srodek', 5), -8), (T('zwrot', .1), -60), (T('zwrot', .7), -8), (T('ciemnosc'), -60), (T('epilog'), -22), (T('szron'), -20), (T('szron', 4.6), -32), (T('wybor'), -18), (T('wybor', 5.6), -8), (END, -60)),
        'wind': _K((0, -26), (T('wies'), -14), (T('brat'), -26), (T('zegar'), -26), (T('okno'), -18), (T('usta'), -26), (T('dalej', -.05), -26), (T('dalej'), -12), (T('sasiad', 5.9), -14), (T('telefon'), -30), (T('srodek'), -24), (T('ciemnosc'), -60), (T('epilog'), -22), (T('szron', 4.6), -40), (T('wybor'), -22), (END, -60)),
        'ogien': _K((0, -90), (T('brat', -.05), -90), (T('brat'), -16), (T('zegar'), -20), (T('okno'), -30), (T('zakaz'), -24), (T('znak'), -90), (T('odezwal', -.05), -90), (T('odezwal'), -24), (T('odezwal', 2.5), -60), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('okno', 2.5), -14), (T('glos'), -12), (T('usta'), -6), (T('zakaz'), -14), (T('dalej'), -20), (T('sasiad', 2.6), -10), (T('telefon'), -30), (T('odezwal'), -8), (T('srodek', 5), -3), (T('zwrot', .1), -90), (T('zwrot', .8), -6), (T('zwrot', 4.8), -2), (T('ciemnosc'), -90), (T('wybor', -.1), -90), (T('wybor'), -14), (T('wybor', 5), -4), (T('wybor', 5.7), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.05, 'hit_low', -6)] + [(T(n), 'hit_low', -11) for n in _H[1:] if n not in ('brat', 'zwrot', 'ciemnosc', 'szron', 'epilog')]
EXTRA += [(T('karta', 3.27), 'sting', -5), (T('karta', 3.27), 'hit_low', -2), (T('brat', .9), 'drzwi_skrzyp', -8), (T('brat', 3.8), 'door_bang', -10), (T('zegar', 2.4), 'hit_low', -4)]
EXTRA += [(T(n, d), 'stuk', g) for n, d, g in [('okno', .15, 2), ('okno', .5, 2), ('okno', .85, 3), ('zakaz', 5.55, 1), ('zakaz', 5.85, 1), ('zakaz', 6.15, 2), ('dalej', .9, -6), ('dalej', 1.1, -6), ('dalej', 2.3, -7), ('dalej', 2.5, -7), ('dalej', 3.8, -8), ('dalej', 4.0, -8), ('epilog', .45, -2), ('epilog', 2.2, -2), ('epilog', 3.95, -2), ('epilog', 5.7, 1), ('wybor', 2.6, 0), ('wybor', 2.95, 0), ('wybor', 3.3, 2)]]
EXTRA += [(T('okno', 2.5), 'jolt', -5), (T('okno', 2.5), 'hit_low', 0), (T('usta', 1.72), 'hit_low', -1), (T('usta', 1.72), 'wdech', -2), (T('znak', 1.9), 'sting', -9), (T('slady', 2.6), 'sting', -8), (T('slady', 2.6), 'hit_low', -3)] + [(T('sasiad', d), n, g) for d in (2.6, 3.2, 3.8) for n, g in (('pstryk', -1), ('hit_low', -3))]
EXTRA += [(T('karta', 4.76), 'hit_low', -5), (T('telefon', 8.0), 'radio_szum', -10), (T('telefon', 8.0), 'hit_low', -5), (T('szron', 6.5), 'whoosh', -8), (T('szron', 9.2), 'whoosh', -10), (T('telefon', .1), 'vibrate', -3), (T('telefon', 1.35), 'vibrate', -3), (T('telefon', 2.1), 'tap', 0), (T('odezwal', 2.5), 'pstryk', -8), (T('srodek', 3.0), 'hit_low', -1), (T('srodek', 3.0), 'sting', -7), (T('srodek', 4.0), 'paznokcie', -14), (T('srodek', 4.4), 'riser', -8), (T('zwrot', .62), 'jolt', 0), (T('zwrot', .62), 'sting', -1), (T('zwrot', .62), 'hit_low', 0), (T('zwrot', 2.9), 'kosci', -6), (T('zwrot', 4.15), 'krzyk_b', -4), (T('zwrot', 4.15), 'jolt', 0), (T('ciemnosc', .05), 'hit_low', 0),
          (T('szron', 1.5), 'paznokcie', -12), (T('szron', 3.5), 'hit_low', -2), (T('szron', 4.6), 'whoosh', -5), (T('szron', 11.4), 'tap', 2), (T('wybor', .25), 'hit_low', -5), (T('wybor', .55), 'hit_low', -5), (T('wybor', 3.6), 'riser', -6), (T('wybor', 5.0), 'jolt', 0), (T('wybor', 5.0), 'sting', 0), (T('wybor', 5.0), 'krzyk_b', -4), (T('wybor', 5.0), 'hit_low', 0)]
