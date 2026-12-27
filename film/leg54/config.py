"""LEGENDY GROZY · LICZYRZEPA (2D) — zimowy szlak, mgła, starzec na kamieniu i okna, które mrugają."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'starzec': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'promo': _LEK, 'hook': _LEK, 'mama': 'highpass=f=90', 'starzec': 'asetrate=48000*0.84,aresample=48000,atempo=1.12,aecho=0.7:0.5:80|180:0.35|0.2'}
TEMPO = {'lektor': 1.1, 'promo': 1.3, 'hook': 1.25}   # stop-klatka ma zmieścić się w 10 s
PRZERWY = {('promo', 0.1): {0: .1}, ('promo', 1.85): {0: .08, 1: .12, 2: .08}, ('promo', 6.5): {0: .1, 1: .2}}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'starzec': 1.2}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[bold, intriguing] Kłamali Ci w szkole, że w górach ratuje Cię skrót… a gdyby właśnie ten skrót prowadził wprost do niego?', 'hook'],
    ['hak2', 0.1, '[tense, quiet] Kolega Kuby poszedł szybciej i już nie odpowiedział na żadną wiadomość. Bo zignorował starca przy kamieniu.', 'hook'],
    ['karta', 0.2, '[tense] To jest Liczyrzepa. Duch Gór.'],
    ['karta', 2.9, '[whispering] Prosi o pomoc. I patrzy, co zrobisz.'],
    ['schron', 0.2, 'Karkonosze. Kuba był z mamą w schronisku pod Śnieżką.'],
    ['mama', 0.2, '[serious, low voice] Gdy ktoś na szlaku prosi o pomoc, nie mijaj go. W tych górach to może być on.', 'mama'],
    ['zdjecie', 0.2, 'Zaśmiał się. I wyszedł zrobić jedno zdjęcie.'],
    ['mgla', 0.2, '[tense] Mgła spadła w minutę. Zniknęła Śnieżka. Potem znaki szlaku.'],
    ['stukot', 2.3, '[whispering] Stuk. Ktoś uderzał kijem o kamień.'],
    ['starzec', 0.3, '[deep, slow, tired whisper] Synku… pomożesz mi wstać?', 'starzec'],
    ['slady', 0.2, '[whispering] Wyciągnął pustą dłoń. A wokół niego… ani jednego śladu.'],
    ['drogi', 0.2, 'Wskazał długą drogę. A na skrócie zapaliły się okna schroniska.'],
    ['promo', 0.1, 'Stop. Chcesz robić takie filmy?', 'promo'],
    ['promo', 1.85, 'Do trzydziestego pierwszego grudnia: czterdzieści dziewięć pięćdziesiąt. Od stycznia: sześćdziesiąt dziewięć.', 'promo'],
    ['promo', 6.5, 'Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.', 'promo'],
    ['ktoredy', 0.3, '[deep, slow, menacing whisper] Ze mną… daleko. Tamtędy… blisko.', 'starzec'],
    ['tel', 0.3, '[tense] Mama napisała: w schronisku nie ma prądu. Nie świeci się żadne okno.'],
    ['okna', 0.2, '[whispering] Więc co… tam świeciło?'],
    ['okna', 2.7, '[whispering] Okna… mrugnęły.'],
    ['obie', 0.2, '[whispering] Kuba się obejrzał. Kamień był pusty.'],
    ['obie', 2.5, '[whispering] A on patrzył na niego… z obu dróg.'],
    ['epilog', 0.2, '[whispering] Mówi się, że rano na szlaku został tylko kostur. A ślady butów zatoczyły koło. I wróciły do kamienia.'],
    ['end', 0.7, '[deep, slow, creepy whisper] Dokąd… tak się spieszysz?', 'starzec'],
    ['epilog', 8.0, '[whispering] A tuż obok nich… szły drugie.'],
    ['wybor', 0.3, '[serious] Pomagasz mu, czy bierzesz skrót? A czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -17), (T('karta', 2.9), -13), (T('schron'), -34), (T('mama'), -27), (T('zdjecie'), -30), (T('mgla'), -20), (T('mgla', 5), -12), (T('stukot'), -36), (T('stukot', 2.3), -16), (T('starzec'), -20), (T('slady', 2.4), -12), (T('drogi'), -18), (T('drogi', 5.8), -8), (T('promo', .05), -60), (T('ktoredy', -.1), -60), (T('ktoredy'), -18), (T('tel'), -16), (T('okna'), -14), (T('okna', 2.2), -10), (T('okna', 3.2), -14), (T('okna', 5.5), -7), (T('obie'), -20), (T('obie', 5.5), -5), (T('ciemnosc'), -60), (T('epilog'), -24), (T('epilog', 11.2), -11), (T('end'), -22), (T('end', 3.2), -20), (T('end', 3.4), -60), (T('end', 3.78), -60), (T('end', 3.82), -10), (T('wybor'), -34), (END, -40)),
        'drone': _K((0, -14), (T('schron'), -28), (T('mama'), -24), (T('zdjecie'), -28), (T('mgla'), -16), (T('stukot'), -22), (T('starzec'), -18), (T('drogi'), -16), (T('promo', .05), -46), (T('ktoredy', -.1), -46), (T('ktoredy'), -14), (T('okna', 3.2), -12), (T('okna', 5.5), -6), (T('obie'), -18), (T('obie', 5.5), -6), (T('ciemnosc'), -60), (T('epilog'), -20), (T('end'), -14), (T('end', 3.2), -14), (T('end', 3.4), -60), (T('end', 3.78), -60), (T('end', 3.82), -8), (T('wybor'), -30), (END, -34)),
        'wind': _K((0, -12), (T('karta'), -24), (T('schron', -.05), -24), (T('schron'), -15), (T('schron', 1.9), -40), (T('zdjecie', -.05), -40), (T('zdjecie'), -14), (T('mgla', 1), -9), (T('stukot'), -20), (T('starzec'), -18), (T('promo'), -90), (T('ktoredy', -.05), -90), (T('ktoredy'), -17), (T('okna', 1.5), -12), (T('obie'), -16), (T('ciemnosc'), -90), (T('epilog', -.05), -90), (T('epilog'), -15), (T('end'), -24), (T('wybor'), -34), (END, -40)),
        'ogien': _K((0, -90), (T('schron', 1.85), -90), (T('schron', 1.95), -18), (T('mama'), -22), (T('zdjecie', -.05), -22), (T('zdjecie'), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('mgla', 3), -90), (T('mgla', 4), -10), (T('stukot'), -90), (T('stukot', 2.3), -8), (T('starzec'), -12), (T('slady', 3), -6), (T('drogi', 5.8), -4), (T('promo'), -90), (T('ktoredy', -.05), -90), (T('ktoredy'), -10), (T('okna'), -6), (T('okna', 2.3), -90), (T('okna', 3.2), -5), (T('obie', 5.6), -2), (T('ciemnosc'), -90), (T('end', .4), -90), (T('end', .8), -8), (T('end', 3.3), -5), (T('end', 3.4), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.03, 'hit_low', -3), (.05, 'sting', -14)] + [(T(n), 'hit_low', -11) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'schron', 'zdjecie')]
EXTRA += [(T('karta', 2.92), 'sting', -7), (T('karta', 2.92), 'hit_low', -2), (T('zdjecie', 3.2), 'pstryk', -2), (T('mgla', .2), 'whoosh', -4), (T('mgla', 2.6), 'hit_low', -6), (T('mgla', 4.2), 'hit_low', -5), (T('hak', .2), 'whoosh', -6), (T('hak', .5), 'riser', -14), (T('hak', 2.16), 'hit_low', -3), (T('hak', 4.11), 'hit_low', -1), (T('hak', 4.11), 'sting', -12), (T('hak2', .1), 'bieg_snieg', -14), (T('hak2', 2.15), 'tap', 0), (T('hak2', 2.4), 'tap', 0), (T('hak2', 2.85), 'tap', 0), (T('hak2', 4.51), 'hit_low', -2), (T('hak2', 4.51), 'sting', -13)]
EXTRA += [(T('stukot', t), 'stuk', 4) for t in (.45, 1.15, 1.85)] + [(T('stukot', t), 'hit_low', -7) for t in (.45, 1.15, 1.85)] + [(T('slady', 3.0), 'hit_low', -3), (T('slady', 3.0), 'sting', -13), (T('drogi', 2.8), 'pstryk', -4), (T('drogi', 2.8), 'hit_low', -4)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 1.85), 'whoosh', -8), (T('promo', 2.0), 'dzwonek_ding', -12), (T('promo', 6.5), 'whoosh', -8), (T('promo', 7.6), 'tap', 2), (T('promo', 8.4), 'dzwonek_ding', -10), (T('promo', 9.2), 'hit_low', -5), (T('promo', 9.75), 'tasma_start', -5)]
EXTRA += [(T('tel', .2), 'vibrate', -4), (T('tel', .92), 'tap', 0), (T('tel', .92), 'hit_low', -7), (T('tel', 2.92), 'tap', 0), (T('tel', 2.92), 'hit_low', -4), (T('okna', 2.45), 'hit_low', -2), (T('okna', 3.0), 'hit_low', -1), (T('okna', 3.0), 'sting', -8), (T('okna', 3.3), 'krok_olbrzym', -4), (T('okna', 4.3), 'warkot_olbrzym', -10), (T('okna', 4.6), 'hit_low', -2)]
EXTRA += [(T('obie', 2.52), 'hit_low', -3), (T('obie', 3.32), 'hit_low', -1), (T('obie', 1.8), 'riser', -8), (T('obie', 5.68), 'jolt', 0), (T('obie', 5.68), 'sting', 0), (T('obie', 5.68), 'krzyk_b', -7), (T('obie', 5.68), 'hit_low', 0), (T('ciemnosc', .05), 'hit_low', 0)]
EXTRA += [(T('epilog', 2.7 + .27 * k), 'tap', -12) for k in range(15)] + [(T('epilog', .5), 'stuk', 0), (T('epilog', 7.9), 'hit_low', -1)] + [(T('epilog', 7.9 + .11 * k), 'stuk', -12) for k in range(15)] + [(T('epilog', 9.7), 'hit_low', -3), (T('epilog', 10.95), 'hit_low', -4), (T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -6), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5), (T('wybor', 4.6), 'stuk', 0), (T('wybor', 5.2), 'stuk', 2)]
