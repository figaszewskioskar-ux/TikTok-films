"""HISTORIE GROZY · HACHISHAKUSAMA (2D) — bardzo wysoka pani w słomkowym kapeluszu, lato na polskiej wsi; opowiada dziadek."""
import os, re
VOICE = 'GYIFzZqrrlcE48raxPZg'  # Dziadek Wiktor (narrator)
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'dziadek': (VOICE, 'eleven_v3', V3), 'dz2': (VOICE, 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8}), 'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'ha': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_M = 'highpass=f=90,acompressor=threshold=-20dB:ratio=2.4,aecho=0.5:0.3:35:0.07'
VFILTER = {'lektor': _M, 'dziadek': _M, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'dz2': 'asetrate=48000*0.94,aresample=48000,highpass=f=120,lowpass=f=3800,aecho=0.7:0.6:60|150|260:0.4|0.28|0.18', 'ha': 'asetrate=48000*1.02,aresample=48000,highpass=f=100,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.19, 'dziadek': 1.21, 'kuba': 1.04, 'dz2': 1.1, 'ha': 1.06}
MAXP = {'dziadek': .26, 'kuba': .34, 'ha': .5, 'dz2': .3}
PRZERWY = {}
TEMPO_K = {('hak', 0.05): 1.22, ('hak', 2.2): 1.06, ('hak', 3.8): 1.06}  # hook ma się zmieścić w 6 s
GAPY = {n: .24 for n in 'karta przyjazd skad znak macha cisza studnia okno zasada drzwi swit zwrot epilog'.split()}; GAPY['hak'] = .02
TARGET = None
SQUEEZE = .78
SYNC = {}
VGAIN = {'ha': 1.4, 'dz2': 1.15, 'kuba': 1.12, 'dziadek': 1.05}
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
    ['hak', 0.05, '[whispering, tense] Słyszysz po… po… po?', 'dziadek'],
    ['hak', 2.2, '[urgent, whispering] Nie podnoś wzroku.', 'dziadek'],
    ['hak', 3.8, '[grim, low, frightened] Ona już wybrała, kogo zabierze.', 'dziadek'],
    ['karta', 0.3, '[tense, low] To jest Hacziszakusama.', 'dziadek'],
    ['przyjazd', 0.15, '[warm, storytelling] Kuba przyjechał do mnie na całe wakacje.', 'dziadek'],
    ['przyjazd', 2.8, '[storytelling, uneasy] Mój płot ma ponad dwa metry. A coś nad nim wystawało.', 'dziadek'],
    ['skad', 0.1, '[serious, warning] Jak zobaczysz kapelusz, patrz w ziemię.', 'dziadek'],
    ['skad', 3.0, '[hushed, storytelling] Dawniej wsi pilnowały cztery kamienie.', 'dziadek'],
    ['skad', 5.25, '[tense, whispering] Ktoś przesunął jeden… i ona weszła.', 'dziadek'],
    ['znak', 0.1, '[whispering, tense] Poznasz ją po głosie.', 'dziadek'],
    ['znak', 1.4, '[whispering, creepy, slow] Po… po… po…', 'ha'],
    ['znak', 3.1, '[hushed, storytelling, frightened] Co noc na płocie przybywała kreska. Coraz wyżej.', 'dziadek'],
    ['macha', 0.1, '[sad, storytelling] A Kuba się śmiał. Wszedł na skrzynkę…', 'dziadek'],
    ['macha', 2.4, '[cheerful, shouting] Dzień dobry pani!', 'kuba'],
    ['macha', 4.4, '[whispering, horrified] I ona mu odmachała.', 'dziadek'],
    ['cisza', 0.15, '[tense, quiet] Wtedy zamilkły cykady.', 'dziadek'],
    ['cisza', 2.3, '[whispering, frightened] Wszystkie naraz.', 'dziadek'],
    ['studnia', 0.15, '[tense, whispering] Wieczorem stała już przy studni.', 'dziadek'],
    ['studnia', 2.6, '[whispering, frightened] Po naszej stronie płotu.', 'dziadek'],
    ['okno', 0.15, '[tense, whispering] W nocy zapukała w okno. Na piętrze.', 'dziadek'],
    ['okno', 3.7, '[whispering, gentle, unsettling, slow] Kuba, otwórz. To ja, dziadek.', 'dz2'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?', 'dziadek'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.', 'dziadek'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.', 'dziadek'],
    ['zasada', 0.15, '[determined, hushed] W każdy róg pokoju wsypałem sól.', 'dziadek'],
    ['zasada', 3.1, '[serious, urgent] Do świtu nie otwieraj nikomu. Nawet mnie.', 'dziadek'],
    ['zasada', 6.9, '[whispering] I zgasła lampa.', 'dziadek'],
    ['drzwi', 0.6, '[pleading, unsettling, slow] Kuba, wpuść dziadka…', 'dz2'],
    ['drzwi', 3.5, '[whispering, horrified] Tylko że ja… siedziałem obok niego.', 'dziadek'],
    ['drzwi', 6.9, '[whispering, creepy, slow] Kuuuba… po… po…', 'ha'],
    ['swit', 0.15, '[relieved, tired] Do rana sól zrobiła się czarna. Ale nie otworzył.', 'dziadek'],
    ['swit', 3.2, '[relieved, storytelling] O świcie wywiozłem go ze wsi. Ani razu nie podniósł oczu.', 'dziadek'],
    ['zwrot', 0.15, '[calm, relieved, warm] W mieście odetchnęliśmy. Czwarte piętro.', 'dziadek'],
    ['zwrot', 3.0, '[whispering, horrified] A za balkonem… przesunął się kapelusz.', 'dziadek'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że jeśli nagle cichną świerszcze…', 'dziadek'],
    ['epilog', 3.4, '[chilling whisper, slow] nie patrz w górę.', 'dziadek'],
    ['end', 0.9, '[whispering, creepy, very slow] Po…', 'ha'],
    ['wybor', 0.2, '[serious, tense] A: otwierasz, bo słyszysz głos bliskiej osoby. B: czekasz do świtu. Pisz A albo B.', 'dziadek'],
    ['wybor', 6.5, '[whispering, tense] Obserwuj, zanim zajrzy przez płot.', 'dziadek'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
_OFF = lambda n, d=0: ((_C(n, d - .05), -90),)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'cykady': _K((0, -15), (_C('hak', 3.8), -24), (_C('karta'), -34), (_C('przyjazd'), -14), (_C('skad'), -20), (_C('skad', 2.9), -40), (_C('znak'), -24), (_C('macha'), -15), (_C('macha', 4.2), -20), (_C('cisza'), -10), (_C('cisza', .95), -8), (_C('cisza', 1.0), -90), *_OFF('epilog'), (_C('epilog'), -12), (_C('epilog', 2.33), -9), (_C('epilog', 2.36), -90), (END, -90)),
        'tension': _K((0, -14), (_C('hak', 2.15), -16), (_C('hak', 5.8), -8), (_C('karta', 2.1), -16), (_C('przyjazd'), -34), (_C('przyjazd', 3.7), -22), (_C('skad'), -26), (_C('skad', 5.2), -14), (_C('znak'), -18), (_C('znak', 5.2), -12), (_C('macha'), -32), (_C('macha', 4.2), -18), (_C('macha', 6.2), -10), (_C('cisza'), -24), (_C('cisza', 1.0), -80), (_C('cisza', 1.9), -24), (_C('cisza', 4.5), -12), (_C('studnia'), -17), (_C('studnia', 4.7), -9), (_C('okno'), -18), (_C('okno', 3.3), -14), (_C('okno', 7.4), -9), (_C('promo', .05), -46), (_C('zasada', -.1), -46), (_C('zasada'), -20), (_C('zasada', 6.6), -16), (_C('drzwi'), -20), (_C('drzwi', 3.4), -16), (_C('drzwi', 6.3), -8), (_C('drzwi', 6.5), -18), (_C('drzwi', 9.4), -9), (_C('swit'), -36), (_C('swit', 3.2), -30), (_C('zwrot'), -44), (_C('zwrot', 2.4), -22), (_C('zwrot', 7.1), -6), (_C('ciemnosc'), -80), (_C('epilog', 2.4), -80), (_C('epilog', 3.2), -22), (_C('epilog', 5.5), -12), (_C('end'), -17), (_C('end', 2.5), -14), (_C('end', 2.6), -50), (_C('wybor'), -28), (END, -31)),
        'drone': _K((0, -12), (_C('przyjazd'), -34), (_C('przyjazd', 3.7), -18), (_C('skad'), -22), (_C('skad', 5.2), -13), (_C('znak'), -15), (_C('macha'), -30), (_C('macha', 4.2), -14), (_C('cisza'), -22), (_C('cisza', 1.0), -60), (_C('cisza', 1.9), -18), (_C('studnia'), -14), (_C('okno'), -15), (_C('okno', 7.4), -11), (_C('promo', .05), -46), (_C('zasada', -.1), -46), (_C('zasada'), -18), (_C('drzwi'), -16), (_C('drzwi', 6.3), -9), (_C('drzwi', 9.4), -10), (_C('swit'), -34), (_C('zwrot'), -40), (_C('zwrot', 2.4), -17), (_C('zwrot', 7.1), -8), (_C('ciemnosc'), -60), (_C('epilog'), -30), (_C('epilog', 3.2), -15), (_C('end'), -14), (_C('end', 2.5), -12), (_C('end', 2.6), -50), (_C('wybor'), -24), (END, -28)),
        'wind': _K((0, -28), (_C('przyjazd'), -34), (_C('znak', 3), -20), (_C('cisza', 1.9), -18), (_C('studnia'), -16), (_C('okno'), -14), (_C('okno', 3.3), -24), (_C('promo'), -90), *_OFF('zasada'), (_C('zasada'), -26), (_C('drzwi'), -22), (_C('swit'), -40), (_C('swit', 3.0), -90), *_OFF('zwrot', 2.4), (_C('zwrot', 2.4), -26), (_C('zwrot', 5), -14), (_C('ciemnosc'), -90), (END, -90)),
        'silnik_jazda': _K((0, -90), *_OFF('swit', 3.0), (_C('swit', 3.0), -17), (_C('zwrot', -.05), -20), (_C('zwrot'), -90), (END, -90)),
    },
    heartbeat=_K((0, -9), (_C('hak', 5.8), -5), (_C('karta'), -90), (_C('skad', 5.1), -90), (_C('skad', 5.3), -10), (_C('znak'), -90), (_C('macha', 4.9), -90), (_C('macha', 5.1), -8), (_C('cisza'), -90), (_C('cisza', 1.9), -9), (_C('studnia'), -8), (_C('okno'), -7), (_C('okno', 7.4), -3), (_C('promo'), -90), *_OFF('zasada', 6.6), (_C('zasada', 6.6), -8), (_C('drzwi'), -6), (_C('drzwi', 9.4), -2), (_C('swit'), -90), (_C('zwrot', 2.4), -90), (_C('zwrot', 2.6), -7), (_C('zwrot', 7.1), -2), (_C('ciemnosc'), -90), (_C('epilog', 3.1), -90), (_C('epilog', 3.3), -8), (_C('end', 2.5), -5), (_C('end', 2.55), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
H = lambda n, d, g=-3, st=None: [(T(n, d), 'hit_low', g)] + ([(T(n, d), 'sting', st)] if st is not None else [])
PO = lambda n, *t: [(T(n, x), 'gluche_po', 2) for x in t]  # głuche „po… po… po…”
EXTRA = [(.02, 'hit_low', 1), (.02, 'jolt', -4), (.05, 'drzwi_skrzyp', -6)] + PO('hak', .75, 1.1, 1.45) + H('hak', .8, -2, -9) + H('hak', 2.17, -2) + H('hak', 3.87, 0, -8) + [(T(n), 'hit_low', -12) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'swit', 'zwrot', 'przyjazd', 'macha', 'cisza')]
EXTRA += H('karta', 1.9, -3, -10) + [(T('przyjazd', .3), 'kroki_beton', -14), (T('przyjazd', 3.7), 'drzwi_skrzyp', -8)] + H('przyjazd', 3.75, -6) + PO('przyjazd', 4.3, 4.65, 5.0) + [(T('skad', 2.92), 'papier', -3), (T('skad', 5.3), 'kamien', -2)] + H('skad', 5.3, 0, -8)
EXTRA += PO('znak', 1.4, 1.9, 2.4) + [(T('znak', t), 'drapanie', -4) for t in (3.1, 3.7, 4.3, 5.3)] + H('znak', 5.3, -2, -10)
EXTRA += [(T('macha', .85), 'tap', 3), (T('macha', .9), 'drzwi_skrzyp', -9), (T('macha', 4.3), 'whoosh', -8)] + H('macha', 5.1, 0, -7) + H('cisza', 1.0, 0) + H('cisza', 1.95, -5) + [(T('cisza', 2.1 + k * .18), 'szron', -14 + k) for k in range(8)]
EXTRA += H('studnia', .72, -3, -10) + [(T('studnia', .9), 'drzwi_skrzyp', -10)] + H('studnia', 2.52, -2) + H('studnia', 3.3, -2, -10) + [(T('okno', .75 + k * .35), 'szyba_puk', 3) for k in range(3)] + H('okno', .75, -6) + H('okno', 3.32, -4) + [(T('okno', 3.4 + k * .3), 'szyba_puk', -4) for k in range(2)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += [(T('zasada', .5), 'syk', -14)] + H('zasada', 3.02, -7) + [(T('zasada', 7.1), 'syk', -6)] + H('zasada', 7.4, -1, -9) + [(T('drzwi', t), 'klamka', 1) for t in (.5, 1.5, 2.6)] + [(T('drzwi', .35), 'pukanie', -5)] + H('drzwi', 3.42, -5) + H('drzwi', 4.4, 0, -7) + [(T('drzwi', 5.2), 'riser', -13)] + H('drzwi', 6.42, 2, -5) + PO('drzwi', 8.0, 8.5)
EXTRA += [(T('swit', .1), 'kogut', -14)] + H('swit', .05, -9) + H('zwrot', 2.42, -8) + PO('zwrot', 2.9, 3.3, 3.7) + H('zwrot', 4.0, -2, -8) + H('zwrot', 5.02, 1, -5) + [(T('zwrot', 5.6), 'riser', -12), (T('ciemnosc', .05), 'hit_low', 1), (T('ciemnosc', .05), 'jolt', -5)]
EXTRA += H('epilog', 2.35, -2) + H('epilog', 3.22, -4) + PO('epilog', 4.4, 4.8) + [(T('end', 2.92), 'hit_low', 2), (T('end', 2.92), 'sting', -3), (T('end', 2.92), 'jolt', -2), (T('wybor', .12), 'hit_low', -7), (T('wybor', .37), 'hit_low', -7)]
