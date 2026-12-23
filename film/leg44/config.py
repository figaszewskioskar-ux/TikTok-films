"""LEGENDY GROZY · BANSHEE — ferie u wujka w Irlandii, srebrny grzebień na murku, krzyk w nocy."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'wujek': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'bs': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'wujek': 'asetrate=48000*0.94,aresample=48000,atempo=1.04,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5',
           'bs': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.8:0.6:80|160|300:0.4|0.25|0.15'}
VGAIN = {'bs': 1.6}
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
    ['karta', 0.15, '[tense] To jest Banshee.'],
    ['karta', 1.3, '[whispering] Mówi się, że jej krzyk słychać noc przed czyjąś śmiercią. A swój grzebień… zawsze odbiera.'],
    ['przylot', 0.3, 'Ferie u wujka w Irlandii. Wujek pracuje tu od dziesięciu lat.'],
    ['wujek', 0.3, '[serious] Tu mówią: jak znajdziesz srebrny grzebień… nie podnoś go.', 'wujek'],
    ['kubaOk', 0.2, '[laughs] To tylko grzebień, wujku.', 'kuba'],
    ['droga', 0.3, 'Za dziesięć szósta wracałem ze sklepu. Na murku coś błysnęło.'],
    ['grzebien', 0.3, 'Srebrny grzebień.'],
    ['grzebien', 2.2, '[whispering] Z długimi, siwymi włosami.'],
    ['podnosi', 1.6, 'Podniosłem go. Był lodowaty.'],
    ['wieczor', 0.3, 'Nie powiedziałem wujkowi.'],
    ['krzyk', 1.2, '[scared] O drugiej obudził mnie krzyk. Pies zawył.'],
    ['okno', 0.3, '[whispering] Na murku ktoś siedział. Czesała włosy… palcami.'],
    ['odwraca', 1.2, '[whispering] Odwróciła głowę. Oczy czerwone od płaczu.'],
    ['jump', 2.4, '[whispering, raspy, crying] Oddaj.', 'bs'],
    ['paznokcie', 0.3, '[scared] Paznokcie. Po szybie.'],
    ['budzi', 1.0, '[shocked] Co ty masz w ręce?!', 'wujek'],
    ['szczypce', 0.3, 'Wujek oddał go przez okno. Szczypcami do kominka.'],
    ['szczypce', 1.8, '[whispering] Nigdy ręką.', 'wujek'],
    ['cisza', 0.3, '[whispering] Cisza. Szczypce były powyginane.'],
    ['rano', 0.3, 'Rano na szybie były ślady dłoni. Od zewnątrz.'],
    ['dom', 0.3, 'Polska. Tydzień później. Trzecia jeden. Na umywalce leżał srebrny grzebień.'],
    ['zwrot', 0.3, '[warm] Znalazłam w twojej walizce. Ładny, prawda?', 'mama'],
    ['zwrot', 4.2, '[whispering, raspy, crying] Miałam… dwa.', 'bs'],
    ['epilog', 0.3, '[whispering] Mówi się, że jej krzyk słychać noc przed czyjąś śmiercią. A kto weźmie jej grzebień… do tego wróci. Choćby za morze.'],
    ['end', 0.4, '[whispering, raspy] Oddaj…', 'bs'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('przylot'), T('droga'), T('krzyk'), T('jump'), T('paznokcie'), T('cisza'), T('dom'), T('zwrot'), T('zwrot', 4.2), T('ciemnosc'), END],
                       [-20, -30, -24, -14, -8, -12, -22, -16, -10, -6, -40, -40]),
           'drone': ([0, T('grzebien'), T('krzyk'), T('jump'), T('cisza'), T('dom'), T('zwrot'), T('end')], [-40, -24, -14, -8, -22, -18, -8, -30]),
           'morze': ([0, T('przylot'), T('wujek'), T('droga'), T('wieczor'), T('okno'), T('dom'), END], [-90, -14, -30, -20, -34, -24, -90, -90]),
           'wind': ([0, T('przylot'), T('droga'), T('krzyk'), T('rano'), T('dom'), END], [-90, -22, -18, -20, -24, -90, -90]),
           'ogien': ([0, T('wujek'), T('droga'), T('wieczor'), T('krzyk'), T('rano'), END], [-90, -22, -90, -18, -28, -90, -90]),
           'keening': ([0, T('okno'), T('odwraca'), T('jump'), T('paznokcie'), T('szczypce'), T('cisza'), T('zwrot', 2.6), T('ciemnosc'), END], [-90, -16, -12, -90, -16, -14, -90, -12, -90, -90])},
    heartbeat=([0, T('krzyk'), T('okno'), T('paznokcie'), T('cisza'), T('zwrot', 2.6), T('ciemnosc'), END], [-90, -14, -8, -6, -90, -6, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'jump')]
EXTRA += [(T('karta', 3.4), 'banshee_krzyk', -10), (T('krzyk', 1.0), 'banshee_krzyk', 0), (T('krzyk', 3.0), 'skowyt', -6), (T('jump'), 'banshee_krzyk', 0), (T('jump'), 'hit_low', 0), (T('jump'), 'sting', 0),
          (T('paznokcie', .2), 'paznokcie', -2), (T('paznokcie', 2.6), 'paznokcie', -3), (T('szczypce', 3.4), 'trzask_metal', 0), (T('szczypce', 3.4), 'banshee_krzyk', -6), (T('cisza', 1.8), 'sting', -6),
          (T('rano', 2.2), 'sting', -6), (T('dom', 2.2), 'sting', -5), (T('zwrot', 2.0), 'riser', -4), (T('zwrot', 4.2), 'hit_low', 0), (T('zwrot', 4.2), 'sting', 0), (T('zwrot', 4.4), 'banshee_krzyk', -3),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3), (T('end', 1.6), 'banshee_krzyk', -6)]
