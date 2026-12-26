"""LEGENDY GROZY · RUSAŁKA (2D) — „piołun czy pietruszka?”, pomost u babci, dziewczyna w wodzie."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'rusalka': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'ona': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'babcia': 'highpass=f=90', 'rusalka': 'highpass=f=140,asplit=2[a][b];[b]rubberband=pitch=1.06:formant=preserved,adelay=22,volume=0.5[y];[a][y]amix=inputs=2:normalize=0,aecho=0.8:0.7:70|190|360:0.35|0.25|0.15,volume=1.2', 'ona': 'highpass=f=200,rubberband=pitch=1.2:formant=preserved,lowpass=f=5200,aecho=0.7:0.6:50|120:0.3|0.2'}
TEMPO = {'lektor': 1.1}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'rusalka': 1.2, 'ona': 1.25}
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
    ['hak', 0.1, '[eerie, soft, alluring] Piołun… czy pietruszka?', 'rusalka'],
    ['hak2', 0.1, '[tense] Odpowiedz dobrze. Bo od tego zależy, czy wrócisz do domu.'],
    ['karta', 0.2, '[tense] To jest Rusałka. Duch dziewczyny, która utonęła.'],
    ['karta', 3.6, '[whispering] Mówi się, że po zmroku wraca nad wodę. I zadaje jedno pytanie.'],
    ['chata', 0.2, 'To było u babci. Nad jeziorem.'],
    ['babcia', 0.2, '[serious, low voice] Po zmroku nie chodź nad wodę. Ona zapyta cię o dwa zioła.', 'babcia'],
    ['ziola', 0.2, '[tense] Piołun ją odpędza.'],
    ['ziola', 2.5, '[whispering] A pietruszka? Pietruszka znaczy, że jesteś jej.'],
    ['sciezka', 0.2, 'Śmiałem się. A potem zobaczyłem, że na pomoście został mój telefon.'],
    ['pomost', 0.2, 'Leżał na samym końcu. I świecił.'],
    ['krople', 0.2, '[whispering] Kap. Kap.'],
    ['krople', 2.2, '[whispering] Nie padało. To kapało… z góry.'],
    ['galaz', 1.7, '[whispering] Siedziała na gałęzi. Mokre włosy sięgały jej aż do wody.'],
    ['pytanie', 0.5, '[eerie, soft, alluring] Piołun… czy pietruszka?', 'rusalka'],
    ['druga', 0.2, '[tense] Już miałem krzyknąć: piołun!'],
    ['druga', 2.6, '[whispering] I wtedy z wody wynurzyła się druga dziewczyna.'],
    ['promo', 0.1, 'Stop. Chcesz robić takie filmy?'],
    ['promo', 2.1, 'Do trzydziestego pierwszego grudnia: czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 6.6, 'Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['wlosy', 0.2, '[tense] Nie mogła wyjść. Mokre włosy trzymały ją za ręce.'],
    ['piolun', 0.2, '[tense] Jeśli powiem: piołun… rusałka ucieknie. I zabierze ją ze sobą.'],
    ['pietr', 0.2, '[tense] Jeśli powiem: pietruszka… mogę ją wyciągnąć. Ale zostanę tu ja.'],
    ['szept', 0.3, '[whispering, sad, scared] Ja… też chciałam kogoś uratować.', 'ona'],
    ['usta', 0.2, '[whispering] Rusałka nachyliła się. Czekała. Otworzyłem usta…'],
    ['epilog', 0.3, '[whispering] Mówi się, że rano na pomoście są mokre ślady. Prowadzą prosto do wody. Żadne nie wracają.'],
    ['end', 0.7, '[eerie, soft, alluring] Piołun… czy pietruszka?', 'rusalka'],
    ['wybor', 0.3, '[serious] A czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -16), (T('karta'), -22), (T('karta', 3.5), -15), (T('chata'), -34), (T('babcia'), -28), (T('ziola'), -24), (T('sciezka'), -24), (T('pomost'), -20), (T('krople'), -22), (T('galaz'), -14), (T('pytanie'), -18), (T('druga'), -16), (T('druga', 5.5), -8), (T('promo', .05), -60), (T('wlosy', -.1), -60), (T('wlosy'), -16), (T('piolun'), -16), (T('pietr'), -14), (T('szept'), -22), (T('usta'), -14), (T('usta', 4.28), -4), (T('ciemnosc'), -60), (T('epilog'), -24), (T('end'), -18), (T('end', 3.7), -5), (T('end', 4.3), -60), (T('wybor'), -30), (END, -34)),
        'drone': _K((0, -12), (T('chata'), -28), (T('babcia'), -24), (T('sciezka'), -18), (T('galaz'), -12), (T('druga', 5.5), -8), (T('promo', .05), -46), (T('wlosy', -.1), -46), (T('wlosy'), -13), (T('szept'), -20), (T('usta', 4.28), -5), (T('ciemnosc'), -60), (T('epilog'), -19), (T('end', 3.7), -6), (T('end', 4.3), -60), (T('wybor'), -24), (END, -26)),
        'wind': _K((0, -22), (T('karta'), -34), (T('chata', -.05), -34), (T('chata'), -16), (T('babcia'), -40), (T('sciezka', -.05), -40), (T('sciezka'), -15), (T('krople'), -24), (T('galaz'), -20), (T('promo'), -60), (T('wlosy', -.05), -60), (T('wlosy'), -22), (T('ciemnosc'), -60), (T('epilog'), -16), (T('end'), -40), (END, -60)),
        'rzeka': _K((0, -20), (T('karta'), -30), (T('chata'), -26), (T('babcia'), -60), (T('sciezka', -.05), -60), (T('sciezka'), -26), (T('pomost'), -18), (T('galaz'), -20), (T('druga', 2.6), -13), (T('druga', 4), -18), (T('promo'), -60), (T('wlosy', -.05), -60), (T('wlosy'), -16), (T('piolun', 1.4), -18), (T('piolun', 3), -8), (T('piolun', 5), -18), (T('usta'), -22), (T('ciemnosc'), -60), (T('epilog'), -20), (T('end'), -40), (END, -50)),
        'kapanie': _K((0, -14), (T('karta'), -90), (T('krople', -.05), -90), (T('krople'), -8), (T('galaz'), -12), (T('druga'), -16), (T('promo'), -90), (T('wlosy', -.05), -90), (T('wlosy'), -16), (T('ciemnosc'), -90), (T('epilog', 5.4), -90), (T('epilog', 5.6), -8), (T('end'), -14), (T('end', 3.6), -90), (END, -90)),
        'ogien': _K((0, -90), (T('babcia', -.05), -90), (T('babcia'), -24), (T('ziola'), -28), (T('sciezka'), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('hak2', 1.8), -90), (T('hak2', 2), -8), (T('karta'), -90), (T('krople', 1.8), -90), (T('krople', 2.2), -12), (T('galaz'), -8), (T('druga', 5.5), -3), (T('promo'), -90), (T('wlosy', -.05), -90), (T('wlosy'), -10), (T('pietr'), -7), (T('usta', 4.28), 0), (T('ciemnosc'), -90), (T('end'), -90), (T('end', .5), -8), (T('end', 3.7), -2), (T('end', 4.2), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.03, 'hit_low', -3)] + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo')]
EXTRA += [(T('hak2', 1.9), 'hit_low', -3), (T('hak2', 1.9), 'sting', -9), (T('karta', 3.51), 'hit_low', -2), (T('karta', 3.51), 'sting', -8), (T('ziola', 2.36), 'hit_low', -5), (T('sciezka', .2), 'kroki_beton', -14), (T('pomost', .1), 'kroki_beton', -9), (T('pomost', .9), 'drzwi_skrzyp', -16), (T('pomost', 2.6), 'vibrate', -10), (T('krople', .63), 'tap', 0), (T('krople', 1.53), 'tap', 0), (T('krople', 2.18), 'tap', -2)]
EXTRA += [(T('galaz', .7), 'wdech', -6), (T('galaz', 1.7), 'hit_low', -1), (T('galaz', 1.7), 'sting', -6), (T('pytanie', .15), 'whoosh', -8), (T('druga', 2.5), 'hit_low', -1), (T('druga', 2.7), 'sting', -7), (T('druga', 3.4), 'riser', -12), (T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.1), 'whoosh', -8), (T('promo', 2.3), 'dzwonek_ding', -12), (T('promo', 6.6), 'whoosh', -8), (T('promo', 7.9), 'tap', 2), (T('promo', 8.6), 'dzwonek_ding', -10), (T('promo', 9.35), 'hit_low', -5), (T('promo', 11.7), 'tasma_start', -5)]
EXTRA += [(T('wlosy', 3.0), 'hit_low', -5), (T('piolun', .7), 'whoosh', -6), (T('piolun', .9), 'krzyk_b', -14), (T('piolun', 2.75), 'hit_low', -2), (T('pietr', 2.8), 'hit_low', -3), (T('pietr', 3.8), 'sting', -5), (T('szept', 3.7), 'wdech', -6), (T('usta', .4), 'riser', -6), (T('usta', 2.2), 'hit_low', -4), (T('usta', 4.34), 'jolt', 0), (T('usta', 4.34), 'sting', 0), (T('usta', 4.34), 'hit_low', 0), (T('usta', 4.36), 'krzyk_b', -6), (T('ciemnosc', .05), 'hit_low', 0)] + [(T('epilog', .6 + .51 * k), 'tap', -9) for k in range(9)] + [(T('epilog', 5.8), 'hit_low', -5), (T('end', 1.0), 'riser', -8), (T('end', 3.72), 'jolt', 0), (T('end', 3.72), 'sting', 0), (T('end', 3.72), 'hit_low', 0), (T('wybor', .35), 'hit_low', -5)]
