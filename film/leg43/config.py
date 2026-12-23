"""LEGENDY GROZY · GŁOSÓWKA OD MAMY — noc w bloku, głosówka głosem mamy, ktoś pod drzwiami (podrobiony głos z telefonu)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'fake': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'fakek': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'obcy': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'fake': 'highpass=f=300,lowpass=f=3400,acrusher=bits=10:mix=0.25,acompressor=threshold=-24dB:ratio=3',
           'fakek': 'highpass=f=300,lowpass=f=3400,acrusher=bits=10:mix=0.25,acompressor=threshold=-24dB:ratio=3',
           'obcy': 'asetrate=48000*0.86,aresample=48000,atempo=1.1,highpass=f=60,aecho=0.6:0.4:50:0.2'}
VGAIN = {'fake': 1.2, 'fakek': 1.2}
TEMPO = {'lektor': 1.08}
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
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['karta', 0.15, '[tense] To jest głos z telefonu.'],
    ['karta', 1.3, '[whispering] Mówi się, że brzmi dokładnie jak ktoś, kogo kochasz. I zawsze prosi o jedno… żebyś otworzył drzwi.'],
    ['wyjscie', 0.3, 'Mama miała nocny dyżur w szpitalu.'],
    ['wyjscie', 2.2, 'Nikomu nie otwieraj. Mam klucze.', 'mama'],
    ['haslo', 0.3, 'A gdyby ktoś dzwonił, że to ja… nasze hasło to Burek.', 'mama'],
    ['gra', 0.3, 'Za dziewiętnaście dwunasta. Byłem sam. Telefon zawibrował.'],
    ['glos1', 0.2, 'Głosówka. Od mamy.'],
    ['glos1', 1.4, '[urgent] Kuba, otwórz. Zapomniałam kluczy.', 'fake'],
    ['pukanie', 0.6, '[whispering] I wtedy… pukanie. Za szybą stał cień.'],
    ['klucze', 0.3, 'Ale… haczyk na klucze był pusty. Mama je zabrała.'],
    ['glos2', 0.3, 'Napisałem: przecież masz klucze?'],
    ['glos2', 2.4, '[urgent] Zgubiłam. Szybko, zimno mi.', 'fake'],
    ['klamka', 1.4, '[scared] Klamka się ruszyła. Łańcuch się napiął.'],
    ['wizjer', 0.3, 'Włączyłem kamerę w domofonie.'],
    ['wizjer', 2.2, '[whispering] To nie była mama. Jego telefon grał jej głosem.'],
    ['pytanie', 1.2, '[scared] Mamo… jakie jest nasze hasło?', 'kuba'],
    ['cisza', 0.4, '[whispering] Cisza. Cień odszedł od drzwi.'],
    ['split', 0.3, 'Zadzwoniłem do mamy.'],
    ['split', 1.8, '[worried] Kuba? Jestem w szpitalu. Nic ci nie wysyłałam.', 'mama'],
    ['policja', 0.3, 'Zadzwoniłem na sto dwanaście. Po sześciu minutach przyjechała policja.'],
    ['klatka', 0.3, 'Nikogo nie było. Tylko telefon. Na wycieraczce.'],
    ['dyktafon', 0.3, 'Dyktafon. Nagrywał od czterech minut.'],
    ['dyktafon', 2.4, '[whispering] Nagrywał… mój głos.'],
    ['szpital', 0.3, 'Trzecia jeden. Mama sama na dyżurze. Głosówka. Ode mnie.'],
    ['zwrot', 0.3, 'Ktoś zapukał w drzwi oddziału.'],
    ['glos3', 1.2, '[urgent] Mamo, otwórz. Jestem pod drzwiami.', 'fakek'],
    ['zwrot', 1.0, '[scared] Jakie jest nasze hasło?', 'mama'],
    ['zwrot', 3.6, '[whispering] …Burek.', 'obcy'],
    ['epilog', 0.3, '[whispering] Mówi się, że wystarczą mu trzy sekundy twojego głosu. Potem dzwoni do tych, których kochasz… i prosi, żeby otworzyli drzwi.'],
    ['end', 0.4, '[whispering] Otwórz… Kuba.', 'obcy'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('wyjscie'), T('gra'), T('pukanie'), T('wizjer'), T('cisza'), T('split'), T('klatka'), T('szpital'), T('zwrot'), T('zwrot', 3.6), T('ciemnosc'), END],
                       [-20, -30, -28, -18, -12, -16, -18, -20, -14, -9, -6, -40, -40]),
           'drone': ([0, T('haslo', 2.6), T('pukanie'), T('wizjer'), T('split'), T('szpital'), T('zwrot'), T('end')], [-40, -26, -18, -8, -20, -16, -8, -30]),
           'roomtone': ([0, T('wyjscie'), T('ciemnosc'), END], [-30, -26, -90, -90]),
           'wind': ([0, T('klatka'), T('dyktafon'), T('szpital'), END], [-90, -30, -26, -90, -90])},
    heartbeat=([0, T('pukanie'), T('klamka'), T('wizjer'), T('cisza'), T('glos3'), T('zwrot', 3.6), T('ciemnosc'), END], [-90, -16, -10, -6, -12, -10, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'glos2', 'klucze')]
EXTRA += [(T('wyjscie', 4.8), 'door_lock', -6), (T('gra', 3.4), 'powiad', -6), (T('glos1', .6), 'powiad', -8), (T('pukanie', .6), 'pukanie', 0), (T('klamka', 1.4), 'klamka', -2), (T('klamka', 3.0), 'lancuch', -2),
          (T('wizjer', 2.2), 'sting', -4), (T('pytanie', 3.0), 'riser', -10), (T('split', .2), 'ring', -10), (T('split', 3.4), 'sting', -6), (T('policja', 3.2), 'kogut', -12),
          (T('dyktafon', 2.4), 'sting', -4), (T('szpital', 2.4), 'powiad', -6), (T('glos3', 1.2), 'sting', -6), (T('zwrot', .2), 'pukanie', -4), (T('zwrot', 2.0), 'riser', -4),
          (T('zwrot', 3.6), 'hit_low', 0), (T('zwrot', 3.6), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
