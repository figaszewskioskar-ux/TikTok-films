# REKLAMA NA STORY „Aukcja u potworów” – zabawna, ok. 39 s (szkic bez lektora: python3 licytator/szkic.py)
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', SETTINGS)}   # głosy potworów wybieramy po akceptacji obrazu
TARGET = None; SQUEEZE = .9; GAP = .3; SYNC = {}; PREVIEW_NO_VOICE = True
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
# KN: chwila w scenes.js → chwila w gotowym filmie (obraz dopasowany do nagranego głosu)
KN = {'hak': [(.4, .4), (1.45, 1.3), (2.95, 4.35), (3.25, 4.5), (4.3, 5.5)], 'licyt': [(1.1, 1.0), (2.3, 2.45), (4.2, 4.8)], 'kuba': [(2.8, 2.95)], 'pyt': [(2.2, 2.5)],
      'strona': [(3.7, 3.3)], 'czat': [(5.0, 5.0), (6.6, 7.35)], 'paczka': [(.75, .74), (1.35, 1.16), (1.95, 1.76), (2.55, 2.57), (3.15, 3.24), (4.6, 4.75)], 'cta': [(4.0, 4.2)]}
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    KN[_n] = [(0.0, 0.0)] + KN.get(_n, [(float(_d), float(_d))]); _d = KN[_n][-1][1]
    SCENES.append((_n, round(_t, 2), round(_t + _d, 2))); _t += _d
ST = {n: a for n, a, b in SCENES}; END = SCENES[-1][2]
def nowy(n, x):
    K = KN[n]
    if x < 0: return x
    for (o0, n0), (o1, n1) in zip(K, K[1:]):
        if x <= o1: return n0 + (n1 - n0) * (x - o0) / (o1 - o0)
    return K[-1][1] + x - K[-1][0]
T = lambda n, d=0: round(ST[n] + nowy(n, d), 3)
# kwestie: scena, chwila w filmie, kto, tempo, wysokość głosu, [(ujęcie, od, do, napis, pauza po)]
_L = ('lektor', 1.17, 1.05); _K = ('kuba', 1.08, 1.08)
KW = [
    ['hak', .38, *_L, [('l1', .10, 2.34, 'Warsztat Grozy 2.0!', 0)]],
    ['hak', 2.3, 'lektor', 1.28, 1.05, [('l1', 2.92, 3.76, 'Zestaw do robienia', 0), ('l1', 3.76, 5.80, 'horrorów z AI!', 0)]],
    ['hak', 4.58, *_L, [('l1', 6.28, 7.36, 'Kto da więcej?', 0)]],
    ['licyt', .1, 'stwor0', 1.0, .80, [('s0', .20, 1.12, 'Stówa!', 0)]],
    ['licyt', 1.08, 'stwor1', 1.18, 1.32, [('s1', .10, 1.72, 'Dwie stówy!', 0)]],
    ['licyt', 2.55, 'stwor2', 1.12, .88, [('s2', .10, 1.36, 'Dwie stówy…', .15), ('s2', 1.55, 2.59, 'i kanapka!', 0)]],
    ['kuba', .3, *_K, [('k1', .10, 1.62, 'A mogę podać', .22), ('k1', 2.20, 3.34, 'swoją cenę?', 0)]],
    ['pyt', .08, *_L, [('l2', .20, 1.50, 'A dlaczego', 0), ('l2', 1.50, 2.95, 'akurat Ty?', 0)]],
    ['bo', .1, *_K, [('k1', 4.35, 5.02, 'Bo potwora', 0), ('k1', 5.02, 6.15, 'do filmu już mam.', 0)]],
    ['bo', 2.4, *_K, [('k1', 7.00, 8.05, 'Młodszą siostrę.', 0)]],
    ['deal', .1, *_L, [('l2', 4.25, 4.95, 'Hmm…', 0)]],
    ['deal', .87, *_L, [('l2', 5.72, 7.15, 'Umowa stoi!', 0)]],
    ['strona', .1, *_L, [('l3', .08, 1.10, 'Na nowej stronie', 0), ('l3', 1.10, 2.62, 'sam podajesz cenę.', 0)]],
    ['czat', .1, *_L, [('l3', 3.30, 4.16, 'Przesuwasz', .28), ('l3', 4.60, 5.85, 'i wysyłasz.', 0)]],
    ['czat', 2.3, *_L, [('l3', 6.74, 7.70, 'Dajesz mało?', .15), ('l3', 7.94, 9.55, 'Napisz, dlaczego Ty.', 0)]],
    ['czat', 4.9, *_L, [('l3', 10.66, 11.72, 'Zgodzimy się…', .30), ('l3', 12.20, 13.95, 'albo nie.', 0)]],
    ['paczka', .1, *_L, [('l4', .03, .83, 'W środku:', 0), ('l4', .83, 1.32, 'poradnik,', 0), ('l4', 1.32, 2.03, 'Kreator,', 0), ('l4', 2.03, 3.0, 'silnik 3D,', 0), ('l4', 3.0, 3.6, 'dźwięki', 0), ('l4', 3.6, 5.2, 'i polecenia dla AI.', 0)]],
    ['cta', .2, *_L, [('l4', 6.06, 7.62, 'No to… ile dasz?', 0)]],
    ['cta', 2.35, *_L, [('l4', 8.72, 10.05, '', 0)]],   # „Tylko bez kanapek” – bez napisu, na ekranie jest adres strony
]
