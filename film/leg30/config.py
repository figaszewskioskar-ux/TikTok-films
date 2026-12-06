"""LEGENDY GROZY · POŁUDNICA — wieś u babci latem, pole zboża w samo południe, kuchnia babci. Złoczyńca: Południca (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'bab': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'pol': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'bab': 'asetrate=48000*0.94,aresample=48000,atempo=1.04', 'pol': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.5:80:0.3'}
VGAIN = {'pol': 2.0}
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
    ['karta', 0.15, '[tense] To jest Południca.'],
    ['karta', 1.5, '[whispering] Mówi się, że w samo południe chodzi po polach. I zadaje zagadki tym, których spotka w zbożu.'],
    ['wies', 0.15, 'W lipcu byłem u babci na wsi. Upał, bociany, pole zboża tuż za płotem.'],
    ['babcia', 0.3, 'Nie chodź w zboże w południe!', 'bab'],
    ['pilka', 0.15, 'Śmiałem się z tego. Kopnąłem piłkę… i poleciała prosto w zboże.'],
    ['wejscie', 0.15, '[tense] Wszedłem w pole. Zboże było wyższe ode mnie.'],
    ['telefon', 0.15, '[whispering] Spojrzałem na telefon. Jedenasta pięćdziesiąt dziewięć… dwunasta.'],
    ['cisza', 0.15, '[whispering, tense] I nagle wszystko ucichło. Zboże przestało szumieć. Nawet ptaki.'],
    ['wianek', 0.15, '[whispering] Nad kłosami pojawił się wianek. Z maków i chabrów.'],
    ['postac', 0.3, '[tense, slow] Stała tam wysoka kobieta w białej sukni. Twarz miała bladą jak papier. W ręce trzymała sierp.'],
    ['twarz', 0.4, '[whispering, eerie] Zgadnij zagadkę, to cię puszczę.', 'pol'],
    ['zagadka', 0.4, '[whispering, eerie] Co ma zęby, ale nie je?', 'pol'],
    ['sierp', 0.15, '[urgent] Podniosła sierp. Nie wiedziałem.'],
    ['grabie', 0.15, '[urgent, whispering] I wtedy zobaczyłem w zbożu stare grabie.'],
    ['odp', 0.3, '[shouting] Grabie!', 'kuba'],
    ['znika', 0.3, '[whispering, eerie] Dobrze… Do jutra, Kuba.', 'pol'],
    ['ucieczka', 0.15, 'Wiatr szarpnął zbożem. Zniknęła. Uciekałem, ile sił w nogach.'],
    ['wieczor', 0.4, 'Kuba… skąd to masz?', 'bab'],
    ['noc', 0.15, '[whispering] W nocy nie mogłem zasnąć. A w polu, w świetle księżyca, ktoś stał.'],
    ['dzien2', 0.15, '[tense] Następnego dnia zasunąłem zasłony. Babcia poszła do sklepu. Byłem sam.'],
    ['zegar', 0.15, '[whispering, tense] Wskazówki zbliżały się do dwunastej.'],
    ['drzwi', 0.15, '[whispering] Drzwi się otworzyły. To była babcia… Chyba.'],
    ['zwrot', 2.2, '[whispering, eerie] Druga zagadka, Kuba.', 'pol'],
    ['epilog', 0.15, 'Mówi się, że Południca wciąż chodzi po polach w samo południe. Kto odgadnie zagadkę, może odejść. Ale ona zawsze wraca… po następną odpowiedź.'],
    ['end', 0.6, '[whispering, eerie] Zgadnij…', 'pol'],
    ['wieczor', 2.6, '[whispering] Na stole leżał wianek. A zegar stanął na dwunastej.'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('wies'), T('wejscie'), T('cisza'), T('postac'), T('sierp'), T('znika'), T('wieczor'), T('noc'), T('dzien2'), T('drzwi'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -26, -18, -10, -8, -6, -14, -12, -10, -12, -7, -5, -24, -40]),
           'drone': ([0, T('cisza'), T('postac'), T('ucieczka'), T('wieczor'), T('dzien2'), T('drzwi'), T('zwrot'), T('end')], [-40, -18, -8, -26, -14, -16, -6, -5, -30]),
           'wind': ([0, T('wies'), T('cisza', 1.0), T('znika', 2.2), T('ucieczka'), T('wieczor'), END], [-40, -18, -60, -10, -20, -60, -60]),
           'roomtone': ([0, END], [-34, -34])},
    heartbeat=([0, T('cisza'), T('zagadka'), T('odp'), T('znika'), T('dzien2'), T('drzwi'), T('zwrot'), T('ciemnosc'), END], [-90, -16, -6, -4, -90, -12, -5, -6, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)], 'wind': [('wind', -8)],
           'coin': [('keys', -8)], 'laugh': [('breath', -4)], 'tram': [('elev_doors', -16)], 'syk': [('syk', -8)], 'pisze': [('scrape', -10)], 'click': [('tap', -6)],
           'hoof': [('knock', -10)], 'knock': [('knock', -2)], 'window': [('creak', -5)], 'paper': [('paper', -5)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'cisza')]
EXTRA += [(T('telefon', 1.6), 'hit_low', -1), (T('postac', .15), 'hit_low', 0), (T('postac', .15), 'sting', -4), (T('sierp', .2), 'hit_low', -1), (T('grabie', .8), 'hit_low', -3),
          (T('wieczor', 2.8), 'sting', -5), (T('noc', 2.6), 'hit_low', 0), (T('zegar', 1.6), 'hit_low', 0), (T('drzwi', .8), 'sting', -4), (T('zwrot', .4), 'riser', -5), (T('zwrot', 1.6), 'hit_low', -1),
          (T('zwrot', 4.7), 'hit_low', 0), (T('zwrot', 4.7), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
