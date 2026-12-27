"""NASZA HISTORIA · NUMEREK (2D) — nocna przychodnia, w której numerek to godzina, o której po ciebie przyjdą."""
import os, re
VOICE = 'Xb7hH8MSUJpSbSDYk0k2'  # mama Kuby (narratorka)
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'mama': (VOICE, 'eleven_v3', V3), 'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'pan': ('GYIFzZqrrlcE48raxPZg', 'eleven_v3', V3), 'rn': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_M = 'highpass=f=90,acompressor=threshold=-20dB:ratio=2.4,aecho=0.5:0.3:35:0.07'
VFILTER = {'lektor': _M, 'mama': _M, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'pan': 'highpass=f=80,acompressor=threshold=-20dB:ratio=2', 'rn': 'asetrate=48000*1.02,aresample=48000,highpass=f=110,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.24, 'mama': 1.24, 'pan': 1.24, 'rn': 1.05, 'kuba': 1.04}
MAXP = {'lektor': .28, 'mama': .28, 'pan': .26, 'kuba': .34, 'rn': .55}
PRZERWY = {}
GAPY = {n: .24 for n in 'karta parking pan skad znak guzik wydruk tablica stempel drzwi korytarz wstaje kartka rolka swit zwrot epilog'.split()}; GAPY['hak'] = .02
TARGET = None
SQUEEZE = .78
SYNC = {}
VGAIN = {'rn': 1.4, 'pan': 1.1, 'kuba': 1.12, 'mama': 1.08}
CZYTELNOSC = 14  # głos zawsze wyraźnie nad efektami
CZ_MAX = 24
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[intense, urgent warning] NIE bierz tam numerka!', 'mama'],
    ['hak', 1.8, '[grim, low, tense] To nie miejsce w kolejce.', 'mama'],
    ['hak', 3.5, '[whispering, frightened, slow] To godzina, o której po ciebie przyjdą.', 'mama'],
    ['karta', 0.3, '[tense, low] To jest Rejestratorka Nocy.', 'mama'],
    ['parking', 0.15, '[storytelling, worried] Była prawie północ. Kubę rozbolał brzuch, więc pojechaliśmy na nocny dyżur.', 'mama'],
    ['pan', 0.15, '[storytelling, quiet] W poczekalni siedział tylko jeden starszy pan.', 'mama'],
    ['pan', 2.35, '[tense, quiet] Trzymał pustą dłoń w kieszeni i bardzo uważał na zegar.', 'mama'],
    ['pan', 5.1, '[urgent, hushed, speaking fast] Pani nie bierze numerka. Tu się puka do drzwi i czeka bez kartki.', 'pan'],
    ['skad', 0.1, '[hushed, speaking fast, storytelling] Kiedyś siedziała tu rejestratorka, która nie znosiła czekających.', 'pan'],
    ['skad', 3.2, '[hushed, tense, speaking fast] Mówiła, że każdemu wyznaczy godzinę.', 'pan'],
    ['znak', 0.1, '[hushed, tense, speaking fast] Poznasz ją po czerwonej pieczątce.', 'pan'],
    ['znak', 3.15, '[hushed, frightened, speaking fast] Jak usłyszysz łup, ktoś właśnie dostał swój termin.', 'pan'],
    ['guzik', 0.15, '[wry, dismissive] Uznałam, że pan majaczy.', 'mama'],
    ['guzik', 2.4, '[uneasy, tense] A Kuba… już nacisnął guzik.', 'mama'],
    ['wydruk', 1.25, '[cheerful, proud] Mamo, ja mam numer piętnaście!', 'kuba'],
    ['wydruk', 3.1, '[whispering, realizing, scared] To nie był numer. Obok dwóch zer stała piętnastka. Godzina.', 'mama'],
    ['tablica', 0.3, '[tense, whispering] Na tablicy pojawiło się jego imię.', 'mama'],
    ['tablica', 2.45, '[frightened, whispering] Nikt go nikomu nie podał.', 'mama'],
    ['stempel', 0.05, '[tense] Potem usłyszałam łup.', 'mama'],
    ['stempel', 1.65, '[shocked, frightened] Czerwony zegar wyskoczył Kubie na dłoni.', 'mama'],
    ['drzwi', 0.1, '[breathless, panicked] Chwyciłam go i wybiegłam.', 'mama'],
    ['drzwi', 2.55, '[whispering, horrified] Za drzwiami wyjściowymi była… ta sama poczekalnia.', 'mama'],
    ['korytarz', 0.2, '[whispering, tense] Światła gasły jedno po drugim.', 'mama'],
    ['korytarz', 2.75, '[whispering, frightened, slow] A na krzesłach siedzieli ci, których termin już minął.', 'mama'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?', 'mama'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.', 'mama'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.', 'mama'],
    ['wstaje', 3.9, '[whispering, creepy, slow, polite] Kuuuba… pańska kolej.', 'rn'],
    ['kartka', 0.1, '[urgent, frightened, speaking fast] Numerka nie wyrzucisz! Ale ona woła tylko tego, kto go trzyma!', 'pan'],
    ['kartka', 4.3, '[determined, emotional] Nie zastanawiałam się ani sekundy.', 'mama'],
    ['kartka', 6.4, '[determined, quiet] Zabrałam mu kartkę.', 'mama'],
    ['rolka', 3.4, '[determined, angry] Ona woła tego, kto trzyma?', 'kuba'],
    ['rolka', 5.05, '[determined, shouting] To niech trzyma sama!', 'kuba'],
    ['swit', 0.15, '[relieved, calm] O świcie obudziła nas zwykła pielęgniarka.', 'mama'],
    ['swit', 2.7, '[whispering, uneasy] Mówiła, że nocnego okienka nie ma tu od dwudziestu lat.', 'mama'],
    ['zwrot', 0.15, '[calm, relieved] W domu sięgnęłam do kieszeni.', 'mama'],
    ['zwrot', 2.65, '[whispering, horrified] Ktoś wydrukował nam… kontrolę.', 'mama'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że jeśli nocą usłyszysz łup…', 'mama'],
    ['epilog', 3.0, '[chilling whisper, slow] sprawdź kieszenie.', 'mama'],
    ['end', 0.8, '[whispering, creepy, slow, polite] Następny…', 'rn'],
    ['wybor', 0.2, '[serious, tense] A: oddajesz numerek obcemu i ratujesz siebie. B: trzymasz go i czekasz na swoją kolej. Pisz A albo B.', 'mama'],
    ['wybor', 6.9, '[whispering, tense] Obserwuj, zanim wywołają twój numer.', 'mama'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
_OFF = lambda n, d=0: ((_C(n, d - .05), -90),)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -12), (_C('hak', 2.2), -18), (_C('hak', 5.8), -11), (_C('karta', 2.1), -16), (_C('parking'), -28), (_C('pan'), -26), (_C('pan', 4.8), -19), (_C('skad'), -24), (_C('skad', 3), -16), (_C('znak'), -18), (_C('znak', 2.9), -10), (_C('znak', 3.2), -20), (_C('guzik'), -32), (_C('guzik', 2.3), -20), (_C('wydruk'), -26), (_C('wydruk', 3), -18), (_C('tablica'), -17), (_C('tablica', 4.3), -12), (_C('stempel'), -16), (_C('stempel', 1.4), -14), (_C('drzwi'), -14), (_C('drzwi', 2.4), -9), (_C('drzwi', 2.6), -18), (_C('korytarz'), -17), (_C('korytarz', 5.7), -7), (_C('promo', .05), -46), (_C('wstaje', -.1), -46), (_C('wstaje'), -16), (_C('wstaje', 2.9), -8), (_C('wstaje', 3.5), -22), (_C('wstaje', 6.3), -12), (_C('kartka'), -17), (_C('kartka', 4.2), -14), (_C('kartka', 8.5), -10), (_C('rolka'), -16), (_C('rolka', 6.7), -8), (_C('rolka', 6.9), -26), (_C('rolka', 8.1), -36), (_C('swit'), -44), (_C('swit', 4.2), -30), (_C('zwrot'), -40), (_C('zwrot', 2.4), -20), (_C('zwrot', 6.5), -6), (_C('ciemnosc'), -80), (_C('epilog'), -25), (_C('epilog', 4.9), -12), (_C('end'), -17), (_C('end', 2.8), -14), (_C('end', 2.9), -50), (_C('wybor'), -28), (END, -31)),
        'drone': _K((0, -11), (_C('parking'), -26), (_C('pan'), -22), (_C('skad'), -18), (_C('znak'), -15), (_C('guzik'), -26), (_C('wydruk', 3), -16), (_C('tablica'), -15), (_C('stempel'), -14), (_C('drzwi', 2.4), -10), (_C('korytarz'), -15), (_C('korytarz', 5.7), -8), (_C('promo', .05), -46), (_C('wstaje', -.1), -46), (_C('wstaje'), -14), (_C('wstaje', 2.9), -8), (_C('wstaje', 3.5), -18), (_C('kartka'), -16), (_C('rolka', 6.7), -9), (_C('rolka', 7), -24), (_C('swit'), -44), (_C('zwrot'), -36), (_C('zwrot', 2.4), -17), (_C('zwrot', 6.5), -8), (_C('ciemnosc'), -60), (_C('epilog'), -20), (_C('end'), -14), (_C('end', 2.8), -12), (_C('end', 2.9), -50), (_C('wybor'), -24), (END, -28)),
        'wind': _K((0, -30), (_C('parking'), -14), (_C('pan'), -30), (_C('drzwi', 1.1), -24), (_C('drzwi', 2.6), -34), (_C('korytarz'), -22), (_C('promo'), -90), *_OFF('wstaje'), (_C('wstaje'), -26), (_C('swit'), -34), (_C('zwrot'), -40), (_C('ciemnosc'), -90), (END, -90)),
        'jarz': _K((0, -24), (_C('karta'), -34), (_C('parking'), -90), *_OFF('pan'), (_C('pan'), -20), (_C('pan', 5), -28), (_C('skad'), -90), *_OFF('guzik'), (_C('guzik'), -22), (_C('wydruk', 1.2), -28), (_C('tablica'), -20), (_C('drzwi'), -24), (_C('korytarz'), -14), (_C('korytarz', 2.5), -26), (_C('korytarz', 2.6), -90), *_OFF('wstaje'), (_C('wstaje'), -24), (_C('kartka'), -30), (_C('rolka', 6.6), -28), (_C('rolka', 6.8), -12), (_C('rolka', 8.0), -90), (END, -90)),
        'tykanie': _K((0, -90), *_OFF('pan', 2.2), (_C('pan', 2.2), -13), (_C('pan', 4.8), -20), (_C('skad'), -90), *_OFF('wydruk', 3), (_C('wydruk', 3), -14), (_C('wydruk', 5.9), -12), (_C('tablica'), -90), *_OFF('wstaje'), (_C('wstaje'), -8), (_C('wstaje', 1.15), -8), (_C('wstaje', 3), -18), (_C('kartka'), -14), (_C('kartka', 8.5), -9), (_C('rolka'), -11), (_C('rolka', 6.7), -7), (_C('rolka', 6.75), -90), *_OFF('zwrot', 4.3), (_C('zwrot', 4.3), -9), (_C('zwrot', 6.5), -6), (_C('ciemnosc'), -90), *_OFF('wybor'), (_C('wybor'), -20), (END, -18)),
    },
    heartbeat=_K((0, -10), (_C('hak', 5.8), -7), (_C('karta'), -90), (_C('znak', 2.9), -90), (_C('znak', 3.1), -9), (_C('guzik'), -90), (_C('wydruk', 4), -90), (_C('wydruk', 4.2), -9), (_C('stempel'), -8), (_C('drzwi'), -5), (_C('korytarz'), -8), (_C('korytarz', 5.7), -3), (_C('promo'), -90), *_OFF('wstaje'), (_C('wstaje'), -7), (_C('kartka'), -6), (_C('rolka', 6.7), -2), (_C('rolka', 6.8), -90), (_C('zwrot', 2.3), -90), (_C('zwrot', 2.5), -8), (_C('zwrot', 6.5), -2), (_C('ciemnosc'), -90), (_C('epilog', 2.9), -90), (_C('epilog', 3.1), -9), (_C('end', 2.8), -5), (_C('end', 2.85), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
H = lambda n, d, g=-3, st=None: [(T(n, d), 'hit_low', g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
# ŁUP pieczątki
L = lambda n, d, g=0, st=None: [(T(n, d), 'lup', 6 + g), (T(n, d + .01), 'hit_low', g), (T(n, d + .03), 'trzask_metal', -10 + g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
EXTRA = [(.02, 'hit_low', 1), (.02, 'jolt', -4), (.03, 'elev_ding', -5)] + L('hak', .62, 2, -7) + H('hak', 2.32, -5) + L('hak', 4.35, 0, -10) + [(T(n), 'hit_low', -12) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'swit', 'zwrot', 'guzik')]
EXTRA += H('karta', 1.9, -3, -10) + [(T('parking', .1 + k * .62), 'kroki_beton', -12) for k in range(1)] + H('pan', 4.82, -5) + H('skad', 3.1, -2, -9) + [(T('skad', t), 'stuk', -7) for t in (.45, 1.4, 2.3)]
EXTRA += [(T('znak', 2.5), 'whoosh', -8)] + L('znak', 2.95, 3, -9) + [(T('guzik', 2.95), 'pstryk', 4), (T('guzik', 2.98), 'tap', 3), (T('guzik', 3.35), 'druk', -3), (T('wydruk', .02), 'druk', 1), (T('wydruk', .95), 'papier', -3)] + H('wydruk', 3.02, -8) + H('wydruk', 4.4, -3, -10)
EXTRA += [(T('tablica', .33), 'elev_ding', 1)] + [(T('tablica', .4 + k * .085), 'tik', -5) for k in range(11)] + H('tablica', 1.36, -1, -9) + H('tablica', 3.3, -7)
EXTRA += L('stempel', .95, 3, -8) + [(T('stempel', 1.9), 'szron', -4)] + H('stempel', 1.9, -3) + H('stempel', 3.32, -7)
EXTRA += [(T('drzwi', .02), 'run', -2), (T('drzwi', 1.1), 'door_bang', -3), (T('drzwi', 1.15), 'drzwi_skrzyp', -7), (T('drzwi', 1.3), 'riser', -14)] + H('drzwi', 2.52, 1, -7)
EXTRA += [(T('korytarz', .35 + k * .42), 'pstryk', 3) for k in range(6)] + [(T('korytarz', .35 + k * .42), 'hit_low', -8 + k) for k in range(6)] + [(T('korytarz', 3.2), 'kroki_beton', -8), (T('korytarz', 3.0), 'riser', -12)] + H('korytarz', 4.8, -1, -8)
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += [(T('wstaje', .3), 'tik', 4), (T('wstaje', 1.3), 'drzwi_skrzyp', -5), (T('wstaje', 1.25), 'riser', -13)] + H('wstaje', 3.02, 1, -6) + H('kartka', 1.7, -7) + H('kartka', 4.22, -5) + [(T('kartka', 4.92), 'papier', 1), (T('kartka', 6.7), 'szron', -4), (T('kartka', 7.2), 'elev_ding', -2)] + H('kartka', 6.7, -4) + H('kartka', 7.2, -1, -9)
EXTRA += [(T('rolka', .75), 'run', -4), (T('rolka', 1.5), 'druk', 2), (T('rolka', 2.4), 'druk', 1), (T('rolka', 3.2), 'papier', 2)] + H('rolka', 1.52, -5) + H('rolka', 3.42, -6) + [(T('rolka', 5.3), 'papier', 0), (T('rolka', 5.35), 'tap', 3), (T('rolka', 5.7), 'elev_ding', 0)] + H('rolka', 5.7, -4) + L('rolka', 6.75, 4, -6) + [(T('rolka', 7.0), 'whoosh', -3)]
EXTRA += [(T('swit', .1), 'dzwonek_ding', -14)] + H('swit', 2.62, -9) + [(T('zwrot', 2.02), 'papier', 1)] + H('zwrot', 2.02, -9) + H('zwrot', 3.25, -2, -9) + [(T('zwrot', 4.85), 'pstryk', 4)] + H('zwrot', 4.85, -4) + H('zwrot', 5.35, 0, -6) + L('zwrot', 6.05, 3) + [(T('zwrot', 6.05), 'jolt', -5), (T('ciemnosc', .05), 'hit_low', -1)]
EXTRA += [(T('epilog', .7 + k * .5), 'druk', -10) for k in range(0, 4, 2)] + H('epilog', 2.92, -8) + L('epilog', 4.3, 0, -10) + [(T('end', 3.22), 'hit_low', 2), (T('end', 3.22), 'sting', -3), (T('end', 3.22), 'jolt', -2), (T('wybor', .12), 'hit_low', -7), (T('wybor', .37), 'hit_low', -7)]
