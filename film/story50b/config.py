# STORY: potwór zjadł połowę ceny (−50% do 31.12). Najpierw bez lektora, tekst lektora gotowy w SEG.
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.35, 'use_speaker_boost': True}
VOICES = {'kot': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', SETTINGS)}; TEMPO = {'lektor': 1.08, 'kot': 1.12}; TARGET = None; SQUEEZE = 0.9; GAP = .3; SYNC = {'cta': [(4.98, 1, 1, 'k', .18)]}
PREVIEW_NO_VOICE = False
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}; END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['metka', 1.35, '[whispering] Kot… zjadł pół ceny.'],
    ['paczka', 0.1, 'W Warsztacie Grozy masz wszystko, żeby zrobić własny horror.'],
    ['kalendarz', 0.1, 'Ale tylko do trzydziestego pierwszego grudnia.'],
    ['cta', 0.2, '[warm] Minus pięćdziesiąt procent. Link w bio.'],
    ['cta', 2.9, '[whispering, deep, raspy, menacing] Zanim znów… zgłodnieję.', 'kot'],
]
SKIP = []
def _pl(*P): return ([p[0] for p in P], [p[1] for p in P])
CISZA = -90
AUDIO = dict(bed=([0, END], [-38, -38]), loops={
    'wind': _pl((0, -20), (T('paczka', -.05), -24), (T('paczka', .1), CISZA), (T('cta', -.05), CISZA), (T('cta', .1), -26), (END, -22)),
    'tension': _pl((0, -13), (.4, -10), (.5, CISZA), (.8, CISZA), (T('cta', 2.7), CISZA), (T('cta', 3.2), -22), (T('cta', 4.9), -12), (T('cta', 5.0), CISZA), (END, CISZA)),
    'drone': _pl((0, -10), (.4, -8), (.5, CISZA), (.8, CISZA), (T('cta', 2.7), CISZA), (T('cta', 3.2), -18), (T('cta', 4.9), -10), (T('cta', 5.0), CISZA), (END, CISZA)),
    'pozytywka': _pl((0, CISZA), (T('paczka', -.1), CISZA), (T('paczka', .2), -16), (T('paczka', 4.6), -16), (T('paczka', 4.75), CISZA), (T('kalendarz', .1), CISZA), (T('kalendarz', .4), -25), (T('kalendarz', 3.2), -23), (T('cta', 2.4), -20), (T('cta', 2.8), CISZA), (END, CISZA)),
    'ogien': _pl((0, CISZA), (T('paczka', -.05), CISZA), (T('paczka', .1), -24), (T('cta', -.1), -24), (T('cta'), CISZA), (END, CISZA)),
}, heartbeat=_pl((0, -8), (.4, -7), (.5, CISZA), (T('cta', 3), CISZA), (T('cta', 3.4), -10), (T('cta', 4.95), -6), (T('cta', 5.0), CISZA), (END, CISZA)))
REALMAP = {'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', -6), (.04, 'warkot_olbrzym', -7), (.42, 'whoosh', -6), (.46, 'wrzask_kota', -2), (.80, 'hit_low', 0), (.88, 'papier', 2), (.86, 'kosci', -3)] + [(3.5, 'kosci', -14)]
EXTRA += [(T(n), 'whoosh', -10) for n in ('paczka', 'kalendarz', 'cta')] + [(T('paczka', .35), 'stuk', -6), (T('paczka', .45), 'drzwi_skrzyp', -16)] + [(T('paczka', .8 + .35 * k), 'stuk', -11) for k in range(6)] + [(T('paczka', 4.6), 'whoosh', -6), (T('paczka', 4.78), 'hit_low', 0), (T('paczka', 4.78), 'dom_trzask', -6)]
EXTRA += [(T('kalendarz', a), 'papier', 0) for a in (.55, 1.0, 1.45)] + [(T('kalendarz', 1.55), 'hit_low', -14), (T('kalendarz', 2.85), 'hit_low', -3), (T('kalendarz', 2.85), 'stuk', -4)]
EXTRA += [(T('cta', .25), 'hit_low', -3), (T('cta', .7), 'elev_ding', -14), (T('cta', 2.6), 'warkot_olbrzym', -12), (T('cta', 5.0), 'wrzask_kota', -3), (T('cta', 5.1), 'hit_low', -1), (T('cta', 5.1), 'sting', -9, -1.0)]

CZYTELNOSC = 9
VGAIN = {'lektor': 1.25, 'kot': 2.0}
