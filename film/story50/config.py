# STORY: potwór zjadł połowę ceny (−50% do 31.12). Najpierw bez lektora, tekst lektora gotowy w SEG.
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.35, 'use_speaker_boost': True}
VOICES = {}; TEMPO = {'lektor': 1.08}; TARGET = None; SQUEEZE = 0.9; GAP = .3; SYNC = {}
PREVIEW_NO_VOICE = True
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}; END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['metka', 2.1, '[whispering] Zjadł… pół ceny.'],
    ['paczka', 0.1, 'Warsztat Grozy. Wszystko, żeby zrobić własny horror.'],
    ['kalendarz', 0.1, 'Pięćdziesiąt procent taniej. Tylko do trzydziestego pierwszego grudnia.'],
    ['cta', 0.2, '[whispering] Link w bio. Zanim… znowu zgłodnieje.'],
]
SKIP = []
def _pl(*P): return ([p[0] for p in P], [p[1] for p in P])
CISZA = -90
AUDIO = dict(bed=([0, END], [-38, -38]), loops={
    'tension': _pl((0, -14), (1.3, -9), (1.45, CISZA), (1.7, CISZA), (1.75, -14), (2.6, -34), (T('cta', 3.5), -34), (T('cta', 3.75), -8), (END, -10)),
    'drone': _pl((0, -12), (1.3, -8), (1.45, CISZA), (1.7, CISZA), (1.75, -12), (2.6, -28), (T('cta', 3.5), -28), (T('cta', 3.75), -8), (END, -10)),
    'pozytywka': _pl((0, CISZA), (2.4, CISZA), (2.7, -13), (T('cta', 3.5), -13), (T('cta', 3.7), CISZA), (END, CISZA)),
}, heartbeat=_pl((0, -12), (1.4, -6), (1.5, CISZA), (END, CISZA)))
REALMAP = {'whoosh': [('whoosh', -13)]}
EXTRA = [(.02, 'hit_low', -4), (.45, 'warkot_olbrzym', -8), (1.5, 'whoosh', -6), (1.72, 'krzyk_a', -4), (1.75, 'hit_low', 0), (1.76, 'papier', 2), (1.85, 'kosci', -4)] + [(2.25 + .42 * k, 'kosci', -11) for k in range(4)] + [(2.2, 'hit_low', -6)]
EXTRA += [(T(n), 'whoosh', -9) for n in ('paczka', 'kalendarz', 'cta')] + [(T('paczka', .35), 'stuk', -4), (T('paczka', .4), 'drzwi_skrzyp', -14)] + [(T('paczka', .75 + .3 * k), 'stuk', -8) for k in range(6)]
EXTRA += [(T('kalendarz', a), 'papier', 0) for a in (.55, .95, 1.35)] + [(T('kalendarz', 1.45), 'hit_low', 0), (T('kalendarz', 1.5), 'elev_ding', -10)]
EXTRA += [(T('cta', .25), 'hit_low', -1), (T('cta', .6), 'elev_ding', -12), (T('cta', 3.73), 'krzyk_d', -3), (T('cta', 3.75), 'hit_low', 0)]
