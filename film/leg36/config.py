"""LEGENDY GROZY · PAPA FRITA — śmieszno-straszna legenda z kuchni w bloku. Złoczyńca: Papa Frita (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'pf': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'pf2': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'pfm': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}  # Papa Fritas: polski głos (kAImil) podwyższony, bez obcego akcentu
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'pf': 'asetrate=48000*1.14,aresample=48000,atempo=0.95,acompressor=threshold=-22dB:ratio=3,aecho=0.6:0.45:55|130:0.22|0.12',
           'pf2': 'asetrate=48000*1.14,aresample=48000,atempo=0.95,highpass=f=250,lowpass=f=2200,aecho=0.7:0.6:90|200:0.35|0.25',
           'pfm': 'asetrate=48000*1.38,aresample=48000,atempo=0.85,aecho=0.6:0.4:40:0.2'}
VGAIN = {'pf': 1.5, 'pf2': 1.3, 'pfm': 1.3}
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
    ['karta', 0.15, '[tense] To jest Papa Fritas.'],
    ['karta', 1.3, '[whispering] Mówi się, że przychodzi do każdego, kto je frytki po północy.'],
    ['mama', 0.2, '[serious] Nie jedz frytek po północy. Bo przyjdzie Papa Fritas.', 'mama'],
    ['kubaOk', 0.2, '[laughs] Jasne, mamo.', 'kuba'],
    ['kubaOk', 1.7, '[sarcastic] Ziemniak. Z rączkami. Na pewno.'],
    ['noc', 0.3, 'Minutę po północy wymknąłem się do Frytek dwadzieścia cztery. Na ulicy nie było nikogo.'],
    ['frytki', 0.3, 'Za ladą też nikogo. Zamówiłem duże frytki w automacie. Numer trzynaście.'],
    ['jedzenie', 0.2, 'Były idealne. Chrupiące. Gorące.'],
    ['jedzenie', 2.6, '[whispering] I wtedy z kuchni ktoś zanucił… pa… pa…'],
    ['jedzenie', 4.0, '[nervous] A ziemniak z plakatu… patrzył na mnie.'],
    ['drzwi', 0.6, 'Drzwi do kuchni uchyliły się same.'],
    ['drzwi', 2.2, '[whispering] W szparze coś mrugnęło. I wytoczył się ziemniak.'],
    ['sos', 0.3, 'Ketchup czy majonez? Wybrałem majonez.'],
    ['sos', 2.8, '[nervous] To był błąd.'],
    ['frytownice', 0.9, 'W kuchni same włączyły się frytownice.'],
    ['frytownice', 3.0, '[whispering] A worki z ziemniakami… patrzyły.'],
    ['cien', 0.4, 'Na ścianie urósł okrągły cień. Z kiełkami.'],
    ['cien', 3.0, '[scared] Kto tam jest?', 'kuba'],
    ['papa', 0.5, '[excited] Pa-pa fri-tas!', 'pf'],
    ['papa', 3.4, '[shocked] I zaczął tańczyć. Z całą rodziną.'],
    ['glowa', 0.6, '[sad] To… moja rodzina.', 'pf'],
    ['glowa', 2.2, '[angry] Z majonezem?!', 'pf'],
    ['ucieczka', 0.2, 'Rzuciłem frytki i uciekłem. Małe ziemniaki skakały za mną aż pod blok.'],
    ['lozko', 0.3, 'Schowałem się pod kołdrę.'],
    ['lozko', 2.2, '[whispering] Pod drzwiami świeciło żółte światło. I coś okrągłego przeszło po korytarzu.'],
    ['telefon', 0.5, 'Przyszło powiadomienie z Frytek.'],
    ['telefon', 2.4, '[whispering] Papa Fritas odwiedzi cię…'],
    ['rano', 0.3, 'Rano mama robiła obiad.'],
    ['rano', 1.9, '[cheerful] Dziś ziemniaczki!', 'mama'],
    ['zwrot', 0.3, 'Jeden z nich otworzył oczy.'],
    ['zwrot', 2.6, '[whispering] Pa-pa… fri-tas.', 'pf'],
    ['epilog', 0.3, '[whispering] Mówi się, że Papa Fritas przychodzi do każdego, kto je frytki po północy. Ziemniaki pamiętają. Zwłaszcza… majonez.'],
    ['end', 0.4, '[whispering] Smacznego.', 'pf'],
    ['papa', 5.4, '[singing] Fri-tas, fri-tas! Pa-pa fri-tas!', 'pf'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('mama'), T('noc'), T('jedzenie', 2.6), T('frytownice'), T('papa'), T('ucieczka'), T('rano'), T('zwrot'), T('ciemnosc'), END],
                       [-20, -28, -20, -12, -9, -8, -10, -22, -6, -24, -40]),
           'drone': ([0, T('drzwi'), T('cien'), T('rano'), T('zwrot'), T('end')], [-40, -16, -8, -28, -6, -30]),
           'roomtone': ([0, END], [-32, -32])},
    heartbeat=([0, T('frytownice'), T('cien'), T('ucieczka'), T('rano'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -6, -8, -90, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'telefon')]
EXTRA += [(0.0, 'pf_intro', -18), (T('papa', .4), 'pf_dance', -11), (T('jedzenie', 2.6), 'sting', -6), (T('sos', 2.6), 'hit_low', -2), (T('cien', .4), 'sting', -5), (T('papa', .3), 'hit_low', 0), (T('glowa', 1.4), 'hit_low', 0), (T('glowa', 1.4), 'sting', -3),
          (T('jedzenie', 2.6), 'pf_radio', -19), (T('jedzenie', 3.4), 'pfv_kuchnia', -9), (T('drzwi', 1.5), 'pfv_chichot', -8), (T('frytownice', 1.9), 'pfv_frytownice', -8), (T('ucieczka', 2.2), 'pfv_mali', -8), (T('lozko', 4.4), 'pfv_drzwi', -9), (T('ucieczka', .2), 'pf_chase', -13), (T('lozko', 2.2), 'pf_slow', -21), (T('epilog', .2), 'pf_slow', -23), (T('zwrot', 1.0), 'riser', -5), (T('zwrot', 2.6), 'hit_low', 0), (T('zwrot', 2.6), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
