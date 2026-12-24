# REKLAMA WARSZTATU GROZY 3D – animacja: z laptopa wyrasta film, potem zawartość paczki
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.35, 'use_speaker_boost': True}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True})}
TEMPO = {'lektor': 1.08}
TARGET = None  # reklama ok. 73 s
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .35
SYNC = {}
PREVIEW_NO_VOICE = False
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['stop', 0.15, '[whispering] Wpisałem jedno zdanie…', 'kuba'],
    ['stop', 2.0, '[scared] …i TO wyszło mi z laptopa!', 'kuba'],
    ['hak', 1.2, '[whispering] Ten potwór… nie istnieje.'],
    ['drut', 0.2, 'Stworzyliśmy go z pomocą AI.'],
    ['ty', 0.1, '[warm] Ty też możesz zrobić własny horror. Pokażę ci jak.'],
    ['tel', 0.1, 'Na laptopie. Albo z telefonu.'],
    ['pomysl', 0.1, 'Zaczynasz od pomysłu. Wystarczy jedno zdanie.'],
    ['scenariusz', 0.1, 'AI pomaga ci rozpisać scenariusz. Scena po scenie.'],
    ['postac', 0.1, 'Potem tworzysz postać. Kości. Skóra. I oczy.'],
    ['ruch', 0.1, 'Dodajesz ruch…'],
    ['glos', 0.1, '…głos lektora…'],
    ['dzwiek', 0.1, '[whispering] …i dźwięk.'],
    ['gotowe', 0.1, 'I masz gotowy film. Prosto na telefon.'],
    ['paczka', 0.1, 'W Warsztacie Grozy dostajesz:'],
    ['paczka', 1.8, 'poradnik krok po kroku,'],
    ['paczka', 3.1, 'szablony scenariuszy,'],
    ['paczka', 4.4, 'silnik animacji,'],
    ['paczka', 5.5, 'przykładowy odcinek,'],
    ['paczka', 6.8, 'dźwięki grozy'],
    ['paczka', 8.0, 'i gotowe polecenia dla AI.'],
    ['wyniki', 0.1, 'Tak robimy filmy na kanale Protokół Ocaleni.'],
    ['wyniki', 3.0, '4,7 miliona wyświetleń. W dwa miesiące.'],
    ['pomoc', 0.1, '[warm] Utkniesz? Napisz do nas. Pomożemy.'],
    ['cta', 0.1, 'Link znajdziesz w bio.'],
    ['cta', 3.0, '[whispering] Twój potwór… już czeka.'],
]
SKIP = []
def _pl(*P):
    return ([p[0] for p in P], [p[1] for p in P])
CISZA = -90
AUDIO = dict(
    bed=([0, END], [-38, -38]),
    loops={
        'tension': _pl((0, -12), (T('hak', 2.6), -16), (T('drut', 1.2), -26), (T('ty'), -36), (T('scenariusz'), -30), (T('postac'), -28), (T('postac', 5), -20), (T('ruch'), -30), (T('glos'), -34), (T('dzwiek'), CISZA), (T('dzwiek', 1.0), CISZA), (T('dzwiek', 1.05), -9), (T('dzwiek', 3.1), -12), (T('gotowe', .1), -40), (T('cta', 2.5), -36), (T('cta', 3.3), -14), (T('cta', 6.0), -12), (END, CISZA)),
        'drone': _pl((0, -12), (T('drut', 1.5), -20), (T('ty'), -28), (T('postac'), -20), (T('ruch'), -24), (T('dzwiek'), CISZA), (T('dzwiek', 1.0), CISZA), (T('dzwiek', 1.05), -10), (T('gotowe', .1), -28), (T('cta', 2.6), -26), (T('cta', 3.3), -12), (END, CISZA)),
        'pozytywka': _pl((0, CISZA), (T('drut', 2.4), CISZA), (T('ty', .2), -20), (T('glos', 3.3), -20), (T('dzwiek', .05), CISZA), (T('gotowe'), CISZA), (T('gotowe', .4), -18), (T('cta', 2.5), -20), (T('cta', 2.8), CISZA), (END, CISZA)),
        'olowek': _pl((0, CISZA), (T('scenariusz'), CISZA), (T('scenariusz', .1), -18), (T('scenariusz', 1.8), CISZA), (END, CISZA)),
        'drut': _pl((0, CISZA), (T('postac', .8), CISZA), (T('postac', .9), -13), (T('postac', 1.9), -14), (T('postac', 2.1), CISZA), (END, CISZA)),
        'papier': _pl((0, CISZA), (T('postac', 1.9), CISZA), (T('postac', 2.0), -14), (T('postac', 3.1), -14), (T('postac', 3.3), CISZA), (END, CISZA)),
        'kroki_kukla': _pl((0, CISZA), (T('ruch', -.02), CISZA), (T('ruch', .05), -10), (T('ruch', 3.35), -10), (T('glos'), CISZA), (END, CISZA)),
    },
    heartbeat=_pl((0, CISZA), (T('cta', 3.2), CISZA), (T('cta', 3.4), -8), (T('cta', 6.2), -6), (END, CISZA)),
)
REALMAP = {'whoosh': [('whoosh', -13)]}
EXTRA = [(T(n), 'whoosh', -13) for n in ('ty', 'tel', 'pomysl', 'scenariusz', 'postac', 'ruch', 'glos', 'gotowe', 'paczka', 'wyniki', 'pomoc', 'cta')]
EXTRA += [(0, 'hit_low', 0), (0, 'sting', -12, -1.3), (.1, 'drut', -12), (.6, 'drapanie', -10), (1.72, 'hit_low', -3), (1.75, 'whoosh', -10), (2.7, 'syk', -10), (3.4, 'drut', -13), (T('hak', -.02), 'hit_low', 0), (T('hak', .12), 'krzyk', -3), (T('hak', 1.35), 'hit_low', -5), (T('drut', .1), 'tapeta', -5), (T('drut', 1.5), 'whoosh', -6), (T('drut', 2.5), 'hit_low', -3)]
EXTRA += [(T('pomysl', .5 + .13 * k), 'tap', -17 - (k % 3)) for k in range(23)]
EXTRA += [(T('scenariusz', .15 + .28 * k), 'papier', -11) for k in range(6)]
EXTRA += [(T('postac', 3.35), 'hit_low', -1), (T('postac', 3.35), 'sting', -10, -1.3), (T('dzwiek', 1.05), 'krzyk', 1), (T('dzwiek', 1.05), 'hit_low', 0), (T('dzwiek', 1.1), 'jolt', -5), (T('gotowe', .8), 'elev_ding', -12)]
EXTRA += [(T('paczka', .35), 'stuk', -4), (T('paczka', .35), 'hit_low', -6), (T('paczka', .95), 'drzwi_skrzyp', -14)]
EXTRA += [(T('paczka', a), 'stuk', -8) for a in (1.75, 3.05, 4.35, 5.45, 6.75, 7.95)] + [(T('paczka', a), 'hit_low', -12) for a in (1.75, 3.05, 4.35, 5.45, 6.75, 7.95)]
EXTRA += [(T('wyniki', 2.6), 'whoosh', -6), (T('wyniki', 3.05), 'hit_low', -1), (T('tel', 1.4), 'whoosh', -10), (T('tel', 2.0), 'vibrate', -14), (T('cta', 2.7), 'pstryk', -3), (T('cta', 3.25), 'hit_low', -1), (T('cta', 3.25), 'sting', -9, -1.3), (T('cta', 6.1), 'hit_low', 0)]
