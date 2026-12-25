# STRACH Z POLA – przykład 3D (24 s). Głosy: wpisz własne voice_id z ElevenLabs.
VOICE = 'WPISZ_VOICE_ID'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
PREVIEW_NO_VOICE = True     # True = podgląd bez lektora (nic nie kosztuje); False = po nagraniu lektora
TARGET = None               # w pełnym filmie wpisz np. 118, żeby oś czasu wydłużyła się do ok. 2 minut
CZYTELNOSC = 10             # głos ma być min. 10 dB głośniejszy od tła
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}; END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# lektor: [scena, sekunda w scenie, tekst]
SEG = [
    ['hak', 0.1, '[whispering, tense] Nigdy nie licz strachów na wróble po zmroku.'],
    ['pole', 0.2, 'Wracałem przez pole. Stały tam, jak zawsze.'],
    ['licze', 0.2, '[quietly] Policzyłem je dla zabawy.'],
    ['trzy', 0.1, 'Jeden. Dwa. Trzy.'],
    ['cztery', 0.3, '[whispering] Odwróciłem się jeszcze raz. Cztery.'],
    ['blizej', 0.2, '[whispering, scared] Czwarty stał bliżej.'],
]
# dźwięk: tło narasta, uderzenia na zmianach ujęć (pliki z katalogu ../dzwieki)
AUDIO = {'bed_file': 'tension', 'bed': ([0, T('trzy'), T('blizej'), T('skok', 1.1), T('skok', 1.15), END], [-24, -20, -12, -8, -70, -70])}
EXTRA = [(T('hak', 1.1), 'hit_low', -6), (T('pole'), 'hit_low', -9), (T('trzy'), 'jolt', -14), (T('trzy', 1.1), 'jolt', -13), (T('trzy', 2.2), 'jolt', -12),
         (T('cztery', 2.2), 'hit_low', -3), (T('blizej', 1.7), 'sting', -5), (T('skok', -2.0), 'riser', -10), (T('skok', .15), 'hit_low', -1), (T('skok', .15), 'sting', -2)]
SFX = {}                    # własne efekty: 'nazwa': (sekundy, czy_pętla, 'opis po angielsku') – generuje je sfx.py
SKIP = ['whoosh']
