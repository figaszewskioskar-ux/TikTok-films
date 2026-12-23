# NIEDOKOŃCZONY („Jak powstaje potwór”) – Kuba buduje potwora w piwnicy, a potwór zaczyna rysować
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.12}
TARGET = 118
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .40
SYNC = {}
PREVIEW_NO_VOICE = True
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.1, '[whispering] Wczoraj w nocy zrobiłem potwora.'],
    ['hak', 2.4, '[tense] Rano… hak był pusty.'],
    ['pokaze', 0.1, '[whispering] Pokażę ci, jak powstał.'],
    ['strach', 0.1, 'Każdy potwór zaczyna się od strachu. Mój… wisiał co noc na drzwiach.'],
    ['wieszak', 0.1, 'Zdjąłem płaszcz. Zabrałem wieszak.'],
    ['schody', 0.1, 'I zszedłem do piwnicy.'],
    ['piwnica', 0.9, 'Tam mam warsztat.'],
    ['szkic', 0.1, 'Najpierw szkic. Szyja za długa. Ręce aż do ziemi.'],
    ['kosci', 0.1, 'Kości z drutu. Ramiona z wieszaka.'],
    ['skora', 0.1, 'Skóra… z tapety z mojego pokoju.'],
    ['palce', 0.1, '[whispering] Palce z ołówków. Zapamiętaj je.'],
    ['kolana', 0.1, 'Kolana zgiąłem w złą stronę. Dlatego nie idzie jak człowiek.'],
    ['swiatlo', 0.1, 'Światło od góry: zwykła kukła. Światło od dołu… potwór.'],
    ['cisza', 0.1, 'Bez dźwięku… nikt się nie boi.'],
    ['dzwiek', 0.1, '[whispering] A teraz… posłuchaj.'],
    ['oczy', 0.1, 'Na końcu oczy. Każde inne. Od tej chwili… patrzył.'],
    ['usta', 0.1, 'Ust mu nie zrobiłem. Dlatego nazwałem go… Niedokończony.'],
    ['gasi', 0.1, 'Zgasiłem światło i poszedłem spać.'],
    ['skrobanie', 0.1, '[whispering] O trzeciej obudziło mnie skrobanie. Jakby ktoś… rysował.'],
    ['kartka', 0.1, '[whispering] Pod drzwiami leżała kartka. Dorysował sobie usta.'],
    ['plaszcz', 0.1, '[whispering] Na drzwiach wisiał płaszcz. Jak co noc.'],
    ['plaszcz', 2.6, '[whispering] Tylko… na czym on wisiał?'],
    ['rano', 0.1, 'Rano po płaszczu została kartka. Ktoś z telefonem. Narysowany od tyłu.'],
    ['cofnij', 0.1, '[whispering] Taka sama wisi w warsztacie od początku. Cofnij i sprawdź.'],
    ['epilog', 0.2, '[whispering] Mówi się, że rysuje każdego, kto za długo na niego patrzył.'],
    ['end', 0.5, '[whispering, deep, raspy] Nie odwracaj się… Jeszcze rysuję.', 'on'],
]
SKIP = []
# dźwięki tego odcinka są w repozytorium jako mp3 (cache/ nie jest) – brakujące wracają do biblioteki same
import subprocess as _sp
_D = _os.path.dirname(_os.path.abspath(__file__)); _C = _os.path.join(_D, '..', 'cache', 'sfx')
for _f in sorted(_os.listdir(_os.path.join(_D, 'sfx'))) if _os.path.isdir(_os.path.join(_D, 'sfx')) else []:
    _w = _os.path.join(_C, _f[:-4] + '.wav')
    if not _os.path.exists(_w): _os.makedirs(_C, exist_ok=True); _sp.run(['ffmpeg', '-y', '-v', 'error', '-i', _os.path.join(_D, 'sfx', _f), '-ar', '48000', '-ac', '1', _w], check=True)


def _pl(*P):   # pętla tła: (czas, dB), rosnąco
    P = [(max(0, t), d) for t, d in P]; P.sort(key=lambda q: q[0]); return ([t for t, _ in P], [d for _, d in P])


CISZA = -90
AUDIO = dict(
    bed=([0, END], [-38, -38]),
    loops={
        'tension': _pl((0, -20), (T('hak', 1.7), -16), (T('hak', 2.1), -34), (T('hak', 4.8), -20), (T('pokaze'), -22), (T('pokaze', 1.1), -12), (T('strach'), -26), (T('strach', 1.7), -22), (T('strach', 1.8), -14), (T('strach', 3.5), -12), (T('strach', 3.6), -34), (T('strach', 4.6), -34), (T('strach', 4.7), -12), (T('strach', 5.8), -9),
                       (T('wieszak'), -32), (T('schody'), -26), (T('piwnica'), -22), (T('szkic'), -34), (T('kosci'), -30), (T('skora'), -30), (T('palce'), -26), (T('kolana', .7), -24), (T('kolana', 2), -18), (T('swiatlo'), -34), (T('swiatlo', 2.8), -34), (T('swiatlo', 2.95), -10), (T('swiatlo', 5.5), -9), (T('cisza', .02), CISZA),
                       (T('dzwiek', 1.4), CISZA), (T('dzwiek', 1.65), -16), (T('dzwiek', 4.0), -9), (T('dzwiek', 5.2), -6), (T('dzwiek', 5.35), CISZA), (T('oczy', .2), -34), (T('oczy', 1.8), -28), (T('oczy', 3.0), -14), (T('oczy', 5.2), -14), (T('usta'), -20), (T('usta', 4.8), -24), (T('gasi', 1.15), -28), (T('gasi', 1.2), CISZA),
                       (T('gasi', 1.8), CISZA), (T('gasi', 2.0), -13), (T('gasi', 3.8), -11), (T('skrobanie', .05), -36), (T('skrobanie', 1.6), -26), (T('kartka'), -22), (T('kartka', 3.2), -20), (T('kartka', 3.4), -10), (T('plaszcz'), -24), (T('plaszcz', 2.3), -18), (T('plaszcz', 3.6), -14), (T('plaszcz', 6.4), -6), (T('zwrot'), -12), (T('zwrot', 1.0), -8),
                       (T('zwrot', 3.05), -5), (T('zwrot', 3.12), CISZA), (T('rano'), CISZA), (T('rano', .4), -36), (T('rano', 3.6), -30), (T('rano', 5.6), -18), (T('cofnij'), -24), (T('cofnij', 4.3), -12), (T('ciemnosc'), CISZA), (T('epilog', .3), -30), (T('epilog', 4.6), -20), (T('end', .3), -34), (T('end', 2.7), -28), (T('end', 3.0), -14), (T('end', 3.6), -10), (T('end', 3.75), CISZA), (END, CISZA)),
        'drone': _pl((0, -14), (T('hak', 2.05), -14), (T('hak', 2.2), -22), (T('pokaze'), -18), (T('strach'), -22), (T('strach', 1.8), -14), (T('strach', 3.6), -30), (T('strach', 4.7), -12), (T('wieszak'), -28), (T('schody'), -20), (T('piwnica'), -18), (T('szkic'), -30), (T('kosci'), -26), (T('skora'), -28), (T('palce'), -24), (T('kolana', 2), -16), (T('swiatlo'), -28), (T('swiatlo', 2.9), -11),
                     (T('cisza', .02), CISZA), (T('dzwiek', 1.4), CISZA), (T('dzwiek', 1.65), -14), (T('dzwiek', 5.3), -8), (T('dzwiek', 5.35), CISZA), (T('oczy', .2), -28), (T('oczy', 3), -16), (T('usta'), -18), (T('gasi', 1.15), -22), (T('gasi', 1.2), -34), (T('gasi', 2.0), -12), (T('skrobanie'), -28), (T('kartka'), -20), (T('plaszcz'), -20), (T('plaszcz', 6), -9), (T('zwrot', 1), -10), (T('zwrot', 3.1), CISZA),
                     (T('rano', .3), CISZA), (T('rano', 3.6), -26), (T('cofnij'), -20), (T('cofnij', 4.3), -14), (T('ciemnosc'), CISZA), (T('epilog', .2), -22), (T('end', .3), -26), (T('end', 3.0), -14), (T('end', 3.75), CISZA), (END, CISZA)),
        'lancuch_hak': _pl((0, -20), (T('hak', 2.0), -16), (T('hak', 2.3), -9), (T('hak', 4.4), -16), (T('pokaze'), CISZA), (T('kosci', -.05), CISZA), (T('kosci', .1), -20), (T('kosci', 2), -26), (T('skora', 1.5), CISZA), (T('oczy', 1.75), CISZA), (T('oczy', 1.9), -22), (T('usta', 4.7), -26), (T('gasi', 1.2), CISZA), (T('gasi', 2.6), CISZA), (T('gasi', 2.8), -14), (T('gasi', 3.75), -16), (T('skrobanie'), CISZA), (END, CISZA)),
        'olowek': _pl((0, CISZA), (T('szkic', -.03), CISZA), (T('szkic', .1), -10), (T('szkic', 3.75), -10), (T('szkic', 3.9), CISZA), (T('skrobanie', -.02), CISZA), (T('skrobanie', .05), -11), (T('skrobanie', 1.5), -9), (T('skrobanie', 4.2), -6), (T('skrobanie', 4.3), CISZA), (T('rano', 3.7), CISZA), (T('rano', 4.2), -26), (T('rano', 5.6), -18), (T('cofnij', .1), CISZA),
                         (T('epilog', .3), CISZA), (T('epilog', .5), -12), (T('epilog', 3.8), -10), (T('epilog', 3.95), CISZA), (T('end', .85), CISZA), (T('end', 1.0), -12), (T('end', 3.0), -4), (T('end', 3.6), -2), (T('end', 3.7), CISZA), (END, CISZA)),
        'drut': _pl((0, CISZA), (T('kosci', -.02), CISZA), (T('kosci', .15), -13), (T('kosci', 3.7), -12), (T('kosci', 4.0), CISZA), (T('kolana', 1.95), CISZA), (T('kolana', 2.1), -20), (T('kolana', 5), -18), (T('swiatlo'), CISZA), (T('swiatlo', 3.4), CISZA), (T('swiatlo', 3.6), -16), (T('swiatlo', 5.0), -20), (T('swiatlo', 5.5), CISZA), (T('plaszcz', 4.0), CISZA), (T('plaszcz', 4.2), -14), (T('plaszcz', 6.3), -12), (T('zwrot'), CISZA), (END, CISZA)),
        'papier': _pl((0, CISZA), (T('skora', 1.45), CISZA), (T('skora', 1.6), -14), (T('skora', 4.2), -14), (T('skora', 4.5), CISZA), (END, CISZA)),
        'kroki_beton': _pl((0, CISZA), (T('schody', -.02), CISZA), (T('schody', .05), -10), (T('piwnica'), -12), (T('piwnica', 1.5), -14), (T('piwnica', 1.6), CISZA), (END, CISZA)),
        'kroki_kukla': _pl((0, CISZA), (T('kolana', 1.98), CISZA), (T('kolana', 2.05), -9), (T('kolana', 4.95), -9), (T('swiatlo'), CISZA), (T('dzwiek', 1.6), CISZA), (T('dzwiek', 1.7), -14), (T('dzwiek', 4.0), -6), (T('dzwiek', 4.1), CISZA), (END, CISZA)),
        'drapanie': _pl((0, CISZA), (T('dzwiek', 1.58), CISZA), (T('dzwiek', 1.65), -12), (T('dzwiek', 3.9), -5), (T('dzwiek', 4.05), CISZA), (END, CISZA)),
        'wind': _pl((0, CISZA), (T('strach', .1), -34), (T('wieszak', 3.1), -36), (T('schody'), CISZA), (T('skrobanie', .1), -34), (T('plaszcz', 6), -30), (T('zwrot', 3.1), CISZA), (T('rano', .1), -36), (T('cofnij'), CISZA), (END, CISZA)),
        'pozytywka': _pl((0, CISZA), (T('end', 3.75), CISZA), (T('end', 4.1), -24), (T('end', 6.3), -28), (END, CISZA)),
    },
    heartbeat=_pl((0, CISZA), (T('strach', 1.75), CISZA), (T('strach', 2.0), -12), (T('strach', 3.5), -9), (T('strach', 3.6), CISZA), (T('strach', 4.65), CISZA), (T('strach', 4.8), -7), (T('strach', 5.75), -5), (T('wieszak'), CISZA), (T('skrobanie', 1.6), CISZA), (T('skrobanie', 2.0), -12), (T('kartka', 1.8), -10), (T('kartka', 4.8), -8),
                  (T('plaszcz'), -12), (T('plaszcz', 2.4), -6), (T('plaszcz', 4.0), -4), (T('plaszcz', 6.3), -4), (T('zwrot', 1.0), -5), (T('zwrot', 1.1), CISZA), (T('end', .4), CISZA), (T('end', .6), -14), (T('end', 2.9), -8), (T('end', 3.0), CISZA), (END, CISZA)),
)
REALMAP = {'whoosh': [('whoosh', -13)]}
EXTRA = [(T(n), 'hit_low', -9) for n in ('pokaze', 'strach', 'wieszak', 'schody', 'piwnica', 'szkic', 'kosci', 'skora', 'palce', 'kolana', 'swiatlo', 'oczy', 'usta', 'gasi', 'skrobanie', 'kartka', 'plaszcz', 'rano', 'cofnij')]
EXTRA += [
    # hak: światło mruga i nagle hak jest pusty
    (0, 'hit_low', -3), (T('hak', 1.72), 'buzz', -10), (T('hak', 2.05), 'hit_low', 0), (T('hak', 2.05), 'sting', -6, -1.35), (T('hak', 2.05), 'pstryk', -8),
    (T('pokaze', 1.05), 'hit_low', -2), (T('pokaze', 1.05), 'sting', -9, -1.3), (T('pokaze', 1.02), 'lancuch', -14),
    # płaszcz, który wygląda jak człowiek
    (T('strach', 1.75), 'hit_low', -1), (T('strach', 1.75), 'sting', -8, -1.35), (T('strach', 3.55), 'pstryk', -4), (T('strach', 4.65), 'pstryk', -4), (T('strach', 4.65), 'hit_low', -4),
    (T('wieszak', .62), 'whoosh', -9), (T('wieszak', 1.0), 'door_bang', -16), (T('wieszak', 1.05), 'stuk', -9), (T('wieszak', 1.55), 'stuk', -12), (T('wieszak', 1.56), 'hit_low', -10),
    *[(T('piwnica', a), 'pstryk', -9) for a in (.08, .40, .72, 1.04)], *[(T('piwnica', a), 'hit_low', -13) for a in (.08, .40, .72, 1.04)],
    (T('piwnica', 1.55), 'hit_low', -7), (T('piwnica', 1.70), 'buzz', -9), (T('piwnica', 2.20), 'buzz', -15), (T('piwnica', 2.72), 'drzwi_skrzyp', -8),
    (T('szkic', 3.92), 'papier', -8), (T('szkic', 3.95), 'hit_low', -8),
    # budowa
    (T('kosci', .1), 'lancuch', -12), (T('kosci', 2.1), 'whoosh', -15), (T('kosci', 2.95), 'stuk', -8), (T('skora', .12), 'tapeta', -2), (T('skora', 1.5), 'hit_low', -10),
    *[(T('palce', .38 + .47 * k), 'stuk', -7) for k in range(5)], *[(T('palce', .38 + .47 * k), 'hit_low', -14) for k in range(5)], (T('palce', 3.38), 'kosci', -4), (T('palce', 3.42), 'hit_low', -5),
    (T('kolana', .78), 'kosci', 1), (T('kolana', .80), 'hit_low', -1), (T('kolana', 2.0), 'hit_low', -7),
    (T('swiatlo', 2.45), 'pstryk', -3), (T('swiatlo', 2.87), 'buzz', -11), (T('swiatlo', 3.07), 'hit_low', 0), (T('swiatlo', 3.07), 'sting', -5, -1.0),
    # cisza, a potem dźwięk
    (T('dzwiek', 1.42), 'pstryk', -6), (T('dzwiek', 1.62), 'hit_low', 0), (T('dzwiek', 2.42), 'hit_low', 0), (T('dzwiek', 3.22), 'hit_low', 0), (T('dzwiek', 4.02), 'hit_low', 0), (T('dzwiek', 5.3), 'riser', -6, -3.9), (T('dzwiek', 4.05), 'oddech_olbrzym', -8), (T('dzwiek', 4.3), 'kosci', -5), (T('dzwiek', 5.3), 'jolt', -4),
    (T('oczy', .15), 'sloik', -4), (T('oczy', 1.0), 'sloik', -12), (T('oczy', 1.97), 'tap', -4), (T('oczy', 1.98), 'hit_low', -7), (T('oczy', 2.57), 'tap', -4), (T('oczy', 2.58), 'hit_low', -7), (T('oczy', 2.98), 'hit_low', -1), (T('oczy', 2.98), 'sting', -10, -1.3), *[(T('oczy', 3.6 + .42 * k), 'stuk', -17) for k in range(4)],
    (T('usta', 2.2), 'hit_low', -4), (T('usta', 2.6), 'lancuch', -16),
    (T('gasi', 1.18), 'pstryk', -1), (T('gasi', 1.95), 'hit_low', -2), (T('gasi', 1.95), 'sting', -9, -1.2), (T('gasi', 2.85), 'kosci', -10),
    # noc
    (T('skrobanie', 1.55), 'hit_low', -8), (T('skrobanie', 4.3), 'hit_low', -3), (T('kartka', .1), 'papier', -3), (T('kartka', 1.85), 'papier', -10), (T('kartka', 3.35), 'hit_low', -1), (T('kartka', 3.35), 'sting', -8, -1.35),
    (T('plaszcz', 2.35), 'hit_low', -5), (T('plaszcz', 3.6), 'hit_low', -6), *[(T('plaszcz', 4.15 + .36 * k), 'kosci', -5) for k in range(5)], *[(T('plaszcz', 4.15 + .36 * k), 'hit_low', -8 + k) for k in range(5)], (T('plaszcz', 4.72), 'sting', -9, -1.3), (T('plaszcz', 6.4), 'riser', -5, -3.9),
    (T('zwrot'), 'hit_low', -3), (T('zwrot', 1.05), 'hit_low', 0), (T('zwrot', 1.05), 'sting', -6, -1.35), (T('zwrot', 1.80), 'krzyk', 1), (T('zwrot', 1.82), 'jolt', -5), (T('zwrot', 3.1), 'hit_low', 0), (T('zwrot', 3.1), 'dom_trzask', -9),
    # rano i rysunek
    (T('rano', 1.95), 'papier', -9), (T('rano', 4.6), 'hit_low', -5), (T('cofnij', .3), 'papier', -9), (T('cofnij', 2.0), 'hit_low', -1), (T('cofnij', 2.0), 'sting', -9, -1.3), (T('cofnij', 4.35), 'pstryk', -3),
    (T('epilog', .1), 'hit_low', -8), (T('epilog', 4.35), 'buzz', -13), (T('epilog', 4.95), 'pstryk', -3), (T('end', .05), 'hit_low', -4), (T('end', 2.95), 'krzyk', -1), (T('end', 2.95), 'hit_low', -4), (T('end', 3.6), 'hit_low', 0), (T('end', 5.4), 'oddech_olbrzym', -19),
]
