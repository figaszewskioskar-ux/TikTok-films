# KUCHISAKE-ONNA 3D – kobieta w masce poluje na Kubę w Tokio
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'ona': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.12, 'babcia': 1.03}
TARGET = None
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .40
PRZERWY = {('karta', 2.0): {1: 1.15}, ('schody', .2): {1: .80}}
TEMPO_SCEN = {n: 1.0 for n in ('smiech', 'wagon', 'lampy', 'maska', 'automat', 'schody', 'foto', 'zwrot', 'epilog', 'end')}
SYNC = {
    'karta': [(4.42, 1, 1, 'k', .06), (5.05, 1, 1, 'k', .72)], 'podroz': [(4.02, 1, 0, 'k', -.32)], 'zdjecie': [(1.5, 0, 0, 'k', -.12)], 'drzwi': [(.95, 0, 0, 'k', -.25)],
    'smiech': [(2.3, 0, 1, 'k', -.75), (3.3, 0, 1, 'k', .15)], 'wagon': [(1.75, 0, 1, 'p', -.25), (2.35, 0, 1, 'k', .12)], 'ciach': [(1.7, 0, 1, 'p', -.08)], 'lampy': [(3.55, 0, 1, 'k', -.45), (4.35, 0, 1, 'k', .20)],
    'maska': [(3.35, 0, 0, 'k', .25)], 'automat': [(2.75, 0, 2, 'p', -.1), (3.0, 0, 2, 'k', .20)], 'cukierek': [(1.15, 0, 0, 'k', -.35)], 'schody': [(2.0, 0, 1, 'p', -.1), (3.62, 0, 2, 'k', .45)], 'foto': [(3.8, 0, 1, 'k', .05)],
    'end': [(2.80, 0, 1, 'k', .12), (3.55, 0, 1, 'k', .97)],
}
PREVIEW_NO_VOICE = False
import re as _re, os as _os, subprocess as _sp
_D = _os.path.dirname(_os.path.abspath(__file__))
_src = open(_os.path.join(_D, 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['karta', 0.1, '[whispering] Te potwory już znasz.'],
    ['karta', 2.0, '[tense] A to… jest Kuchisake-onna. Kobieta w masce.'],
    ['podroz', 0.2, 'Na ferie polecieliśmy na drugi koniec świata. Do Japonii.'],
    ['podroz', 3.7, 'Do Tokio.'],
    ['miasto', 0.1, 'Neony, deszcz i tysiące ludzi pod parasolami.'],
    ['zdjecie', 0.1, 'Zrobiliśmy sobie zdjęcie. Zapamiętaj je.'],
    ['sklep', 0.1, 'Trafiłem do starego sklepiku ze słodyczami.'],
    ['babcia', 0.1, '[old woman, slow, serious] Gdy zapyta, czy jest ładna… nie mów „tak”. I nie mów „nie”.', 'babcia'],
    ['babcia', 3.7, '[old woman, urgent, serious] Rzuć jej cukierek… i uciekaj!', 'babcia'],
    ['smiech', 0.1, 'Zaśmiałem się. I zjadłem prawie wszystkie cukierki.'],
    ['metro', 0.1, 'Wieczorem wracaliśmy metrem.'],
    ['drzwi', 0.4, '[scared] Drzwi się zamknęły. Rodzice zostali na peronie.'],
    ['wagon', 0.3, '[whispering] Myślałem, że jestem sam. Nie byłem.'],
    ['peron', 0.1, 'Ostatnia stacja. Za dwadzieścia dwunasta.'],
    ['uliczka', 0.2, 'Do hotelu była jedna, wąska uliczka.'],
    ['ciach', 0.1, '[whispering] I wtedy to usłyszałem. Ciach. Ciach.'],
    ['lampy', 0.2, '[scared] Latarnie gasły jedna po drugiej. A ona była coraz bliżej.'],
    ['pyta', 0.9, '[whispering, soft, eerie] Czy jestem… ładna?', 'ona'],
    ['tak', 0.7, '[terrified, stuttering] T-tak…', 'kuba'],
    ['maska', 2.2, '[whispering, menacing] A teraz?', 'ona'],
    ['ucieczka', 0.2, '[scared, breathing heavily] Biegłem. Nożyczki były tuż za mną.'],
    ['sciana', 0.2, '[whispering] Ostrza jechały po ścianie.'],
    ['automat', 0.3, '[whispering] Schowałem się za automatem. Kroki… ucichły.'],
    ['cukierek', 0.1, '[scared] Rzuciłem jej ostatni cukierek. Zatrzymała się.'],
    ['schody', 0.2, '[scared] Uciekłem schodami, przez czerwone bramy. Obejrzałem się. [whispering] Nikogo.'],
    ['rodzice', 0.2, 'Rodzice znaleźli mnie pod hotelem. Żyłem.'],
    ['foto', 0.2, '[whispering] Potem spojrzałem na nasze zdjęcie. Stała za nami.'],
    ['wszedzie', 0.1, '[whispering, tense] Cofnij film. Ona była tam przez cały dzień.'],
    ['mama', 1.7, '[whispering, sweet, eerie] Kubusiu… ładnie mi w tym płaszczu?', 'ona'],
    ['lazienka', 0.2, '[calling from another room] Kuba? Z kim ty rozmawiasz?', 'mama'],
    ['epilog', 0.2, '[whispering] Mówi się, że wciąż pyta. I że każda odpowiedź jest zła.'],
    ['end', 0.5, '[whispering, deep, raspy] A ty… co mi odpowiesz?', 'ona'],
]
SKIP = []
SFX = {
    'nozyce': (1.5, False, 'Large metal scissors snipping twice, close up, clean'),
    'deszcz': (8, True, 'Steady rain falling on a city street at night'),
    'tlum_tokio': (6, True, 'Busy city crossing at night, crowd footsteps and traffic'),
    'metro_jazda': (8, True, 'Inside a moving subway train, rails clacking'),
    'samolot': (6, True, 'Passenger jet airplane flying past, steady engine sound'),
    'zgrzyt': (3, False, 'Metal blade scraping along a concrete wall'),
}
_C = _os.path.join(_D, '..', 'cache', 'sfx')
for _f in sorted(_os.listdir(_os.path.join(_D, 'sfx'))) if _os.path.isdir(_os.path.join(_D, 'sfx')) else []:
    _w = _os.path.join(_C, _f[:-4] + '.wav')
    if not _os.path.exists(_w): _os.makedirs(_C, exist_ok=True); _sp.run(['ffmpeg', '-y', '-v', 'error', '-i', _os.path.join(_D, 'sfx', _f), '-ar', '48000', '-ac', '1', _w], check=True)
CISZA = -90


def _pl(*P):
    P = [(max(0, t), d) for t, d in P]; P.sort(key=lambda q: q[0]); return ([t for t, _ in P], [d for _, d in P])


_JUMP = [('smiech', 3.52, 3.3), ('wagon', 2.6, 2.35), ('lampy', 4.68, 4.35), ('automat', 3.95, 3.7), ('schody', 3.72, 3.3), ('foto', 4.42, 4.15), ('zwrot', 3.22, 2.85), ('end', 2.8, 2.5)]


def _cisza(P):   # tło milknie na chwilę przed każdym jumpscarem
    import numpy as _np
    tt, dd = P; Q = []; W = [(T(n, b), T(n, a)) for n, a, b in _JUMP]
    v = lambda x: float(_np.interp(x, tt, dd))
    for x, d in zip(tt, dd):
        if not any(a - .05 <= x <= b + .04 for a, b in W): Q.append((x, d))
    for a, b in W: Q += [(a - .04, v(a - .04)), (a, -60), (b - .02, -60), (b + .03, max(v(b), -14) if v(b) > -60 else v(b))]
    return _pl(*Q)


def _od(sc, *Q):   # głośność tylko w podanych scenach: (od, do, dB)
    P = [(0, CISZA)]
    for a, b, d in Q: P += [(a - .06, CISZA), (a + .06, d), (b - .06, d), (b + .06, CISZA)]
    return _pl(*P, (END, CISZA))


E = {n: b for n, a, b in SCENES}
AUDIO = dict(
    bed=([0, END], [-38, -38]),
    loops={
        'tension': _pl((0, -22), (T('karta', 4.2), -26), (T('karta', 4.5), -12), (T('podroz', .1), -44), (T('miasto'), -40), (T('zdjecie', 1.5), -30), (T('sklep'), -42), (T('babcia'), -28), (T('babcia', 3.4), -18), (T('smiech'), -40), (T('smiech', 2.2), -16), (T('metro'), -34), (T('drzwi'), -24), (T('wagon'), -22), (T('wagon', 2.3), -12), (T('peron'), -22), (T('uliczka'), -24),
                       (T('ciach'), -30), (T('ciach', 1.7), -16), (T('lampy'), -20), (T('lampy', 3.5), -9), (T('pyta', .2), -30), (T('pyta', 4.5), -20), (T('tak'), -26), (T('maska', 1.4), -18), (T('maska', 3.3), -10), (T('maska', 4.6), -8), (T('ucieczka'), -10), (T('automat'), -20), (T('automat', 2.6), -36), (T('automat', 3.0), -8), (T('cukierek'), -14), (T('cukierek', 1.4), -28), (T('schody'), -12),
                       (T('rodzice'), -50), (T('foto', 1.6), -34), (T('foto', 3.8), -12), (T('wszedzie'), -16), (E['wszedzie'], -10), (T('mama', .1), -34), (T('mama', 2.4), -20), (T('lazienka'), -30), (T('lazienka', 2), -14), (T('zwrot', 1.3), -12), (T('zwrot', 1.4), -34), (T('zwrot', 2.9), -14), (T('zwrot', 3.2), -6), (T('ciemnosc'), CISZA), (T('epilog', .3), -30), (T('epilog', 4), -20), (T('end', .3), -34), (T('end', 2.8), -14), (T('end', 3.5), CISZA), (END, CISZA)),
        'drone': _pl((0, -20), (T('podroz', .1), -38), (T('miasto'), -40), (T('babcia'), -26), (T('smiech'), -40), (T('smiech', 2.2), -16), (T('metro'), -34), (T('wagon'), -20), (T('peron'), -18), (T('uliczka'), -20), (T('ciach', 1.7), -14), (T('lampy'), -16), (T('lampy', 4), -9), (T('pyta', .3), -20), (T('maska', 3.3), -8), (T('ucieczka'), -11), (T('automat', 2.6), -24), (T('automat', 3), -8), (T('cukierek', 1.4), -20), (T('schody'), -12),
                     (T('rodzice'), -50), (T('foto', 1.6), -24), (T('foto', 3.8), -10), (T('wszedzie'), -12), (T('mama'), -20), (T('zwrot', 1.4), -20), (T('zwrot', 3.1), -8), (T('ciemnosc'), CISZA), (T('epilog', .2), -22), (T('end', 2.7), -24), (T('end', 3), -10), (T('end', 3.7), -34), (END, -34)),
        'deszcz': _pl((0, CISZA), (T('miasto', -.05), CISZA), (T('miasto', .05), -21), (T('sklep', -.05), -21), (T('sklep', .05), -34), (T('metro', -.05), -34), (T('metro', .05), CISZA), (T('uliczka', -.05), CISZA), (T('uliczka', .05), -17), (T('lampy', 4), -20), (T('pyta'), -27), (T('maska'), -27), (T('ucieczka'), -17), (T('automat', 2.6), -27), (T('schody'), -19), (T('rodzice', -.05), -19), (T('rodzice', .05), -37), (T('zwrot', 4.1), -37), (T('ciemnosc'), CISZA), (END, CISZA)),
        'wind': _od(0, (T('podroz'), T('podroz', 1.75), -15), (T('podroz', 1.75), T('miasto'), -24)),
        'samolot': _od(0, (T('podroz'), T('podroz', 1.75), -14), (T('podroz', 1.75), T('podroz', 3.7), -21)),
        'tlum_tokio': _od(0, (T('miasto'), E['zdjecie'], -17), (T('metro'), T('drzwi', 1), -28)),
        'metro_jazda': _pl((0, CISZA), (T('drzwi', 1.5), CISZA), (T('drzwi', 2.6), -16), (T('wagon'), -15), (T('wagon', 4.3), -17), (T('peron', .1), -16), (T('peron', 2.2), -34), (T('peron', 2.6), CISZA), (END, CISZA)),
        'pozytywka': _od(0, (T('end', 3.8), T('end', 5.9), -25)),
    },
    heartbeat=_pl((0, CISZA), (T('ciach', .4), CISZA), (T('ciach', 1), -12), (T('lampy'), -12), (T('lampy', 4), -4), (T('pyta'), -8), (T('tak'), -5), (T('maska', 2.8), -6), (T('maska', 3.2), CISZA), (T('automat', .1), CISZA), (T('automat', .4), -6), (T('automat', 2.8), -2), (T('automat', 3), CISZA), (T('foto', 1.5), CISZA), (T('foto', 2.4), -9), (T('wszedzie', 5), -5), (T('mama', .2), CISZA), (T('lazienka', 1.7), CISZA), (T('lazienka', 2), -5), (T('zwrot', 1.3), -3), (T('zwrot', 2.9), -2), (T('zwrot', 3), CISZA), (END, CISZA)),
)
for _k in ('tension', 'drone', 'deszcz', 'metro_jazda'): AUDIO['loops'][_k] = _cisza(AUDIO['loops'][_k])
AUDIO['heartbeat'] = _cisza(AUDIO['heartbeat'])
REALMAP = {'whoosh': [('whoosh', -13)]}
_OFF = (1.15, 2.05, 2.85, 3.55)
EXTRA = [(round(k * .46, 2), 'stuk', -10) for k in range(4)] + [(round(k * .46, 2), 'hit_low', -11) for k in range(4)]
EXTRA += [(T(n), 'hit_low', -9) for n in ('podroz', 'miasto', 'zdjecie', 'sklep', 'babcia', 'smiech', 'metro', 'drzwi', 'wagon', 'peron', 'uliczka', 'lampy', 'pyta', 'ucieczka', 'sciana', 'automat', 'cukierek', 'schody', 'foto', 'wszedzie')]
EXTRA += [
    (T('karta', 1.95), 'stuk', -4), (T('karta', 2.75), 'buzz', -24), (T('karta', 2.95), 'stuk', -12), (T('karta', 3.4), 'nozyce', -14), (T('karta', 4.42), 'krzyk_a', 5), (T('karta', 4.42), 'sting', -8, -.8), (T('karta', 4.4), 'hit_low', -3), (T('karta', 4.9), 'nozyce', -8), (T('karta', 6.18), 'sting', -16, -1.4),
    (T('podroz', 1.6), 'whoosh', -8), (T('podroz', 1.76), 'hit_low', -9), (T('podroz', 4.02), 'stuk', -5), (T('podroz', 4.04), 'hit_low', -6), (T('podroz', 4.55), 'dzwonek_ding', -18), (T('podroz', 5.6), 'whoosh', -11),
    (T('zdjecie', 1.5), 'pstryk', -4), (T('zdjecie', 1.55), 'hit_low', -8), (T('sklep', .15), 'dzwonek_ding', -10), (T('babcia', 1.7), 'buzz', -20), (T('babcia', 1.75), 'hit_low', -8), (T('babcia', 3.6), 'papier', -9),
    (T('smiech', .5), 'papier', -11), (T('smiech', 1.3), 'papier', -13), (T('smiech', 2.3), 'hit_low', -2), (T('smiech', 2.3), 'sting', -12, -1.2),
    (T('metro', .02), 'elev_ding', -10), (T('metro', .1), 'elev_doors', -9), (T('metro', .9), 'kroki_beton', -14), (T('drzwi', .1), 'elev_ding', -9), (T('drzwi', .5), 'elev_doors', -3), (T('drzwi', 1.0), 'box_kick', -9), (T('drzwi', 1.02), 'hit_low', -3), (T('drzwi', 1.4), 'pukanie', -10),
    (T('wagon', 1.2), 'buzz', -12), (T('wagon', 1.75), 'hit_low', -3), (T('wagon', 1.75), 'sting', -9, -1.2), (T('wagon', 2.35), 'stuk', -7), (T('wagon', 2.58), 'krzyk_c', 1), (T('wagon', 2.6), 'hit_low', 0), (T('wagon', 2.6), 'sting', -5, -.9), (T('wagon', 3.3), 'buzz', -14), (T('peron', .6), 'whoosh', -15), (T('peron', 1.9), 'buzz', -12), (T('peron', 2.24), 'hit_low', 0), (T('peron', 2.24), 'sting', -7, -.7), (T('peron', 2.62), 'stuk', -8), (T('uliczka', .5), 'kroki_beton', -12),
    (T('ciach', .5), 'nozyce', -9), (T('ciach', 1.7), 'hit_low', -2), (T('ciach', 1.85), 'nozyce', 0), (T('ciach', 2.9), 'nozyce', -2),
    *[(T('lampy', x), 'stuk', -5 + k) for k, x in enumerate(_OFF)], *[(T('lampy', x + .28), 'hit_low', -7 + 2 * k) for k, x in enumerate(_OFF)], (T('lampy', 3.83), 'sting', -7, -1.1), (T('lampy', -.6), 'riser', -14),
    (T('lampy', 4.35), 'stuk', -4), (T('lampy', 4.66), 'wdech', 0), (T('lampy', 4.68), 'hit_low', 0), (T('lampy', 4.68), 'sting', -4, -1.0), (T('smiech', 3.3), 'stuk', -4), (T('smiech', 3.3), 'buzz', -12), (T('smiech', 3.52), 'hit_low', 0), (T('smiech', 3.52), 'sting', -3, -1.1), (T('smiech', 3.6), 'wdech', -4),
    (T('tak', .05), 'hit_low', -10), (T('maska', 1.45), 'papier', -8), (T('maska', 2.0), 'hit_low', -1), (T('maska', 2.0), 'sting', -8, -1.2), (T('maska', 3.36), 'krzyk_a', -5), (T('maska', 4.40), 'krzyk_d', 1), (T('maska', 4.42), 'hit_low', 0), (T('maska', 4.42), 'sting', -6, -1.2), (T('maska', 3.36), 'hit_low', 0), (T('maska', 3.7), 'nozyce', -4), (T('maska', 4.35), 'nozyce', -3),
    (T('ucieczka', .05), 'run', -8), (T('ucieczka', .9), 'nozyce', -4), (T('ucieczka', 2.2), 'nozyce', -3), (T('ucieczka', 3.2), 'nozyce', -2), (T('sciana', .05), 'zgrzyt', -3), (T('automat', .7), 'kroki_beton', -9), (T('automat', 1.2), 'nozyce', -8), (T('automat', 3.02), 'hit_low', 0), (T('automat', 3.02), 'sting', -4, -1.1), (T('automat', 3.1), 'wdech', -6), (T('automat', 3.93), 'krzyk_c', 1), (T('automat', 3.95), 'hit_low', 0), (T('automat', 3.95), 'sting', -5, -1.0), (T('automat', 4.0), 'nozyce', -5),
    (T('cukierek', .5), 'whoosh', -8), (T('cukierek', 1.15), 'tap', -4), (T('cukierek', 1.4), 'tap', -7), (T('cukierek', 1.6), 'tap', -10), (T('cukierek', 2.85), 'hit_low', -6), (T('cukierek', 3.9), 'papier', -10),
    (T('schody', .05), 'run', -9), *[(T('schody', .3 + 1.15 * k), 'stuk', -9) for k in range(3)], (T('schody', 2.0), 'hit_low', -8), (T('schody', 3.70), 'krzyk_d', 1), (T('schody', 3.72), 'hit_low', 0), (T('schody', 3.72), 'sting', -5, -1.0), (T('rodzice', .05), 'door_bang', -10),
    (T('foto', 1.2), 'tap', -10), (T('foto', 1.7), 'riser', -9), (T('foto', 3.8), 'hit_low', -5), (T('foto', 4.0), 'kosci', -5), (T('foto', 4.40), 'krzyk_c', 1), (T('foto', 4.42), 'hit_low', 0), (T('foto', 4.42), 'sting', -5, -1.0), *[(T('wszedzie', 1.8 * k), 'pstryk', -8) for k in range(3)], *[(T('wszedzie', 1.8 * k + 1.2), 'hit_low', -3 + k) for k in range(3)],
    (T('mama', .3), 'klamka', -6), (T('mama', .75), 'drzwi_skrzyp', -4), (T('mama', 2.4), 'hit_low', -5), (T('lazienka', .05), 'hit_low', -9), (T('lazienka', .1), 'kapanie', -20), (T('lazienka', 1.9), 'hit_low', 0), (T('lazienka', 1.9), 'sting', -8, -1.1),
    (T('zwrot', .9), 'buzz', -10), (T('zwrot', 1.3), 'stuk', -3), (T('zwrot', 1.62), 'hit_low', -1), (T('zwrot', 2.0), 'papier', -10), (T('zwrot', 2.4), 'nozyce', -3), (T('zwrot', 3.02), 'krzyk_b', 1), (T('zwrot', 3.2), 'hit_low', 0), (T('zwrot', 3.22), 'sting', -5, -1.15), (T('zwrot', 4.18), 'nozyce', 0),
    (T('epilog', .1), 'hit_low', -8), (T('epilog', 1.8), 'hit_low', -12), (T('epilog', 3.6), 'buzz', -13), (T('epilog', 4.45), 'stuk', -4), (T('end', .05), 'hit_low', -4), (T('end', 2.78), 'krzyk_a', 1), (T('end', 2.8), 'sting', -8, -1.0), (T('end', 2.8), 'hit_low', 0), (T('end', 5.1), 'nozyce', -6),
]
