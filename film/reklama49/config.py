"""REKLAMA WARSZTATU GROZY (2D) — dzieci o czarnych oczach rozebrane na warstwy i złożone z powrotem."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'dzieci': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'dzieci': 'highpass=f=110,asplit=3[a][b][c];[a]asetrate=48000*1.18,aresample=48000,atempo=0.8475,rubberband=pitch=1.42:formant=preserved[x];[b]asetrate=48000*1.24,aresample=48000,atempo=0.8065,rubberband=pitch=1.62:formant=preserved,adelay=28,volume=0.75[y];[c]rubberband=pitch=0.72,volume=0.32[z];[x][y][z]amix=inputs=3:normalize=0,acompressor=threshold=-26dB:ratio=3,volume=15dB,alimiter=limit=0.8:level=disabled,aecho=0.8:0.8:23|61:0.22|0.13'}
TEMPO = {'lektor': 1.1}
VGAIN = {'dzieci': 1.15}
TARGET = None
SQUEEZE = 1.0
GAP = .25
SYNC = {}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['atak', 0.15, '[whispering] Wpuścisz nas?', 'dzieci'],
    ['stop', 0.25, '[tense] Stop. One nie istnieją.'],
    ['rozbiorka', 0.1, 'Bez światła. Bez ścian. Został jeden pomysł.'],
    ['budowa', 0.1, 'Resztę zrobiła AI. Krok po kroku, z Warsztatem Grozy.'],
    ['sciana', 0.1, 'Tak powstają nasze filmy.'],
    ['paczka', 0.1, 'W paczce: poradnik, szablony, silnik animacji, dźwięki i polecenia dla AI.'],
    ['cena', 0.1, 'Do trzydziestego pierwszego grudnia: czterdzieści dziewięć pięćdziesiąt. Od stycznia: sześćdziesiąt dziewięć.'],
    ['cta', 0.1, 'Kup Warsztat Grozy na naszej stronie. Link jest w bio.'],
    ['koniec', 0.2, '[whispering, flat] Kliknij… czekamy.', 'dzieci'],
]
TEMPO_SCEN = {n: 1.0 for n in ('atak', 'stop', 'rozbiorka', 'budowa', 'sciana', 'paczka', 'cena', 'cta', 'koniec')}

_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-40, -40]),
    loops={
        'tension': _K((0, -12), (T('atak', 1.3), -12), (T('atak', 2.0), -4), (T('stop'), -90), (T('budowa', 2.4), -90), (T('budowa', 3.5), -20), (T('budowa', 4.8), -8), (T('sciana'), -30), (T('paczka'), -34), (T('cena'), -30), (T('cena', 4.3), -20), (T('cta'), -36), (T('koniec'), -22), (T('koniec', 2.6), -8), (T('koniec', 3.1), -60), (END, -90)),
        'drone': _K((0, -10), (T('atak', 2.4), -5), (T('stop'), -60), (T('stop', .9), -30), (T('rozbiorka', .4), -44), (T('budowa', 3.5), -30), (T('budowa', 3.6), -12), (T('sciana'), -18), (T('paczka'), -24), (T('cena'), -20), (T('cta'), -26), (T('koniec'), -14), (T('koniec', 2.7), -6), (T('koniec', 3.15), -60), (END, -60)),
        'wind': _K((0, -14), (T('stop'), -90), (T('budowa', 3.5), -90), (T('budowa', 3.7), -20), (T('sciana'), -90), (END, -90)),
        'olowek': _K((0, -90), (T('rozbiorka', 2.98), -90), (T('rozbiorka', 3.02), -8), (T('rozbiorka', 4.3), -8), (T('rozbiorka', 4.4), -90), (T('budowa', .1), -90), (T('budowa', .15), -90), (T('budowa', 1.35), -90), (T('budowa', 1.45), -90), (END, -90)),
        'pozytywka': _K((0, -90), (T('sciana', -.02), -90), (T('sciana'), -17), (T('paczka'), -19), (T('cta', 3.5), -19), (T('koniec', .2), -24), (T('koniec', 2.6), -24), (T('koniec', 2.7), -90), (END, -90)),
    },
    heartbeat=_K((0, -6), (T('atak', 2.4), -2), (T('stop'), -90), (T('budowa', 3.5), -90), (T('budowa', 3.6), -8), (T('sciana'), -20), (T('paczka'), -90), (T('cena', 4), -90), (T('cena', 4.4), -12), (T('cta'), -90), (T('koniec', .6), -12), (T('koniec', 2.7), -4), (T('koniec', 3.1), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(.02, 'hit_low', 0), (.02, 'sting', -7), (T('atak', 1.35), 'hit_low', -4), (T('atak', 1.78), 'jolt', 0), (T('atak', 1.78), 'krzyk_b', -7), (T('stop', .0), 'tasma_stop', -2), (T('stop', .88), 'whoosh', -6), (T('stop', .95), 'hit_low', -6),
         (T('rozbiorka', .42), 'pstryk', 2), (T('rozbiorka', .42), 'hit_low', -6), (T('rozbiorka', 1.58), 'papier', -3), (T('rozbiorka', 1.6), 'whoosh', -8), (T('rozbiorka', 2.2), 'whoosh', -8), (T('rozbiorka', 2.85), 'papier', -6),
         (T('budowa', .05), 'whoosh', -8), (T('budowa', .7), 'tap', 4), (T('budowa', .8), 'whoosh', -5), (T('budowa', 1.55), 'whoosh', -7), (T('budowa', 2.45), 'whoosh', -7), (T('budowa', 3.55), 'pstryk', 2), (T('budowa', 3.55), 'hit_low', 0), (T('budowa', 4.05), 'sting', -8), (T('sciana', .35), 'hit_low', -1), (T('sciana', .02), 'whoosh', -6),
         (T('paczka', .45), 'drzwi_skrzyp', -8), (T('paczka', .5), 'hit_low', -5)] + [(T('paczka', d), n, g) for d in (1.08, 1.9, 2.72, 4.06, 4.96) for n, g in (('tap', 2), ('whoosh', -10), ('hit_low', -11))]
EXTRA += [(T('cena', .05), 'papier', -4), (T('cena', 2.15), 'hit_low', 0), (T('cena', 2.15), 'dzwonek_ding', -10), (T('cena', 4.35), 'papier', 2), (T('cena', 4.42), 'hit_low', -3), (T('cena', 5.33), 'hit_low', -1), (T('cta', .02), 'whoosh', -5), (T('cta', .58), 'tap', 4), (T('cta', .6), 'dzwonek_ding', -10), (T('cta', 2.2), 'whoosh', -6), (T('cta', 2.42), 'tap', 3), (T('koniec', .48), 'tap', 4), (T('cena', .6), 'papier', -5), (T('cena', .9), 'papier', -5), (T('cena', 1.2), 'papier', -5),
          (T('koniec', .1), 'whoosh', -7), (T('koniec', .9), 'riser', -8), (T('koniec', 2.74), 'jolt', 0), (T('koniec', 2.74), 'sting', -1), (T('koniec', 2.74), 'hit_low', 0), (T('koniec', 2.76), 'krzyk_b', -5)]
