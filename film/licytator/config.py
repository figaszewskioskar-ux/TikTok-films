# REKLAMA NA STORY „Aukcja u potworów” – zabawna, ok. 39 s (szkic bez lektora: python3 licytator/szkic.py)
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', SETTINGS)}   # głosy potworów wybieramy po akceptacji obrazu
TARGET = None; SQUEEZE = .9; GAP = .3; SYNC = {}; PREVIEW_NO_VOICE = True
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}; END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [  # scena, chwila, tekst, kto, długość napisu w szkicu
    ['hak', .4, 'Warsztat Grozy 2.0!', 'lektor', 1.0],
    ['hak', 1.5, 'Zestaw do robienia|horrorów z AI!', 'lektor', 1.2],
    ['hak', 3.3, 'Kto da więcej?', 'lektor', .55],
    ['licyt', .1, 'Stówa!', 'stwor0', .9],
    ['licyt', 1.2, 'Dwie stówy!', 'stwor1', 1.0],
    ['licyt', 2.4, 'Dwie stówy…|i kanapka!', 'stwor2', 1.7],
    ['kuba', .35, 'A mogę podać|swoją cenę?', 'kuba', 2.2],
    ['pyt', .15, 'A dlaczego|akurat Ty?', 'lektor', 1.9],
    ['bo', .1, 'Bo potwora|do filmu już mam.', 'kuba', 1.8],
    ['bo', 2.3, 'Młodszą siostrę.', 'kuba', 1.3],
    ['deal', .87, 'Umowa stoi!', 'lektor', 1.6],
    ['strona', .1, 'Na nowej stronie|sam podajesz cenę.', 'lektor', 3.0],
    ['czat', .1, 'Przesuwasz|i wysyłasz.', 'lektor', 1.9],
    ['czat', 2.35, 'Dajesz mało?|Napisz, dlaczego Ty.', 'lektor', 2.4],
    ['czat', 5.0, 'Zgodzimy się…|albo nie.', 'lektor', 1.5],
    ['paczka', .1, 'W środku:|poradnik,|Kreator,|silnik 3D,|dźwięki|i polecenia dla AI.', 'lektor', 4.2, [0, .65, 1.25, 1.85, 2.45, 3.05]],
    ['cta', .25, 'No to… ile dasz?', 'lektor', 1.5],
]
SKIP = []
