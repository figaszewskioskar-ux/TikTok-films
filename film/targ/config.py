# TARG Z POTWOREM – nowa strona i czat z ceną (zapowiedź ok. 51 s)
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.35, 'use_speaker_boost': True}
VOICES = {}
TEMPO = {'lektor': 1.08}
TARGET = None
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .35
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
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', .3, '[whispering] Ile mi dasz… za moje sekrety?'],
    ['targ', .1, 'Od dziś możesz się targować. Z potworem.'],
    ['strona', .1, 'Na naszej nowej stronie sam podajesz cenę za Warsztat Grozy.'],
    ['kwota', .1, 'Wpisujesz kwotę…'],
    ['werdykt', .1, '[whispering] …i czekasz.'],
    ['zgoda', .15, 'Zgoda? Płacisz dokładnie tyle i pobierasz paczkę.'],
    ['malo', .9, 'Za mało? Możemy odmówić.'],
    ['list', .1, 'Ale możesz nas przekonać. Napisz, dlaczego właśnie ty.'],
    ['paczka', .1, 'A w nowym Warsztacie czekają:'],
    ['paczka', 1.6, 'większy poradnik,'], ['paczka', 2.9, 'kreator pomysłów,'], ['paczka', 4.1, 'silnik 3D,'], ['paczka', 5.2, 'dwa odcinki do przerobienia,'], ['paczka', 6.6, 'dźwięki'], ['paczka', 7.5, 'i gotowe polecenia dla AI.'],
    ['raz', .2, '[whispering] Tylko pamiętaj… masz jedną próbę.'],
    ['cta', .1, 'Link znajdziesz w bio.'],
    ['cta', 3.4, '[whispering] To jak… ile dajesz?'],
]
SKIP = []
