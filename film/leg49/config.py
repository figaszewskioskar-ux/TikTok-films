"""LEGENDY GROZY · MAMUNA (2D) — czerwona wstążka, kołysanka nad rzeką i chłopiec, który przestał rzucać cień."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'mamuna': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08', 'mamuna': 'rubberband=pitch=0.84,acompressor=threshold=-24dB:ratio=3,aecho=0.7:0.6:47|113:0.35|0.22'}
TEMPO = {'lektor': 1.1, 'babcia': 1.05}
TARGET = None
SQUEEZE = 1.0
SYNC = {'cienie': [(1.7, 0, 1, 'p', -.05)], 'epilog': [(2.5, 0, 1, 'p', -.1), (3.7, 0, 2, 'p', -.05), (5.75, 0, 3, 'p', .35)]}  # babcia na „Babcia miała cień”, zdjęcia zmieniają się ze zdaniami, palce dopiero po „nie rzuca cienia”
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['karta', 1.15, '[tense] To jest Mamuna.'],
    ['karta', 2.5, '[whispering] Zabiera człowieka. A zostawia kogoś, kto wygląda tak samo.'],
    ['wies', 0.2, 'Ferie u babci. Stary dom nad rzeką.'],
    ['kolyska', 0.2, 'Nad kołyską mojej siostry wisiała czerwona wstążka.'],
    ['babcia', 0.2, '[serious] Nie zdejmuj jej. Bo przyjdzie Mamuna i podmieni.', 'babcia'],
    ['babcia', 4.1, 'Pomyślałem: bajki.'],
    ['sanki', 1.15, 'Zerwał mi się sznurek od sanek.'],
    ['zabral', 0.2, '[tense] Wziąłem wstążkę. Tylko na chwilę.'],
    ['noc', 0.9, '[whispering] W nocy ktoś nucił kołysankę.'],
    ['mamaspi', 0.2, '[whispering] Myślałem, że mama. Ale mama spała.'],
    ['sien', 0.2, '[tense] Wstążka! Została na sankach.'],
    ['podworko', 2.2, '[whispering] Już jej tam nie było.'],
    ['nadrzeka', 0.3, '[whispering] Ktoś stał nad rzeką. I kołysał puste zawiniątko.'],
    ['obrot', 1.2, '[tender, slow] Zgubiłeś coś, synku?', 'mamuna'],
    ['bieg', 0.3, '[scared] Biegłem. A ona była coraz bliżej.'],
    ['powrot', 0.4, '[whispering] Potem byłem już w domu. Ze wstążką w ręce.'],
    ['parzy', 0.4, '[tense] Nie mogłem jej zawiązać. Parzyła.'],
    ['parzy', 3.2, 'Zrobiła to babcia.'],
    ['ulga', 0.2, 'Siostra była bezpieczna.'],
    ['kot', 0.2, 'Rano kot nie chciał do mnie podejść.'],
    ['kubek', 0.6, '[tense] A babcia spojrzała na podłogę.'],
    ['cienie', 0.5, '[whispering] Mama miała cień. Babcia miała cień.'],
    ['cienie', 3.3, '[whispering] Ja nie.'],
    ['cofnij', 0.2, '[whispering] Cofnij film i sprawdź. Od kiedy go nie ma?'],
    ['zabrany', 0.3, '[whispering] Mamuna nie przyszła po siostrę.'],
    ['zabrany', 2.8, '[whispering] Przyszła po Kubę.'],
    ['zwrot', 0.3, '[flat, whispering] A ja… uczę się mówić jego głosem.'],
    ['epilog', 0.3, '[whispering] Mówi się, że wraca co pokolenie. Zabiera jedno dziecko. A to, które zostawia… nie rzuca cienia.'],
    ['end', 0.9, '[tender, whispering] Śpij, synku…', 'mamuna'],
    ['promo', 0.35, 'Stop. Chcesz robić takie filmy?'],
    ['promo', 2.36, 'Kup Warsztat Grozy na naszej stronie. Link jest w bio.'],
]
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'kolysanka': _K((0, -12), (T('karta', .82), -10), (T('karta', .86), -90), (T('noc'), -90), (T('noc', .8), -22), (T('mamaspi'), -18), (T('sien'), -20), (T('sien', 2), -14), (T('podworko'), -13), (T('nadrzeka'), -9), (T('obrot'), -5), (T('obrot', .5), -5), (T('obrot', .55), -90), (T('epilog'), -90), (T('epilog', .8), -18), (T('epilog', 5), -14), (T('epilog', 7.1), -10), (T('epilog', 7.2), -60), (T('end'), -9), (T('end', 2.3), -6), (T('end', 2.34), -90), (END, -90)),
        'tension': _K((0, -30), (T('karta', .9), -14), (T('wies'), -42), (T('babcia'), -36), (T('babcia', 3), -22), (T('babcia', 3.9), -40), (T('sanki'), -44), (T('zabral'), -26), (T('zabral', 1.35), -16), (T('zjazd'), -44), (T('noc'), -30), (T('mamaspi'), -22), (T('sien'), -20), (T('podworko', 2.2), -14), (T('nadrzeka'), -16), (T('obrot'), -12), (T('obrot', 1), -8), (T('bieg'), -7), (T('chwyt'), -5), (T('promo'), -50), (T('cisza', -.05), -40), (T('cisza'), -4), (T('cisza', .48), -3), (T('cisza', .5), -90), (T('powrot'), -40), (T('powrot', 3), -26), (T('parzy', 1), -18), (T('ulga'), -40), (T('kot', 1.5), -18), (T('kubek'), -22), (T('cienie'), -16), (T('cofnij'), -12), (T('zabrany'), -13), (T('zwrot'), -14), (T('zwrot', 4.5), -6), (T('ciemnosc'), -60), (END, -60)),
        'drone': _K((0, -20), (T('wies'), -50), (T('babcia', 2), -28), (T('sanki'), -50), (T('zabral', 1.4), -20), (T('zjazd'), -50), (T('noc'), -24), (T('nadrzeka'), -15), (T('obrot', .9), -9), (T('bieg'), -8), (T('chwyt'), -6), (T('promo'), -34), (T('cisza', -.05), -40), (T('cisza'), -4), (T('cisza', .48), -3), (T('cisza', .5), -90), (T('powrot'), -28), (T('parzy'), -20), (T('ulga'), -40), (T('kubek'), -20), (T('cienie'), -14), (T('cofnij'), -13), (T('zabrany'), -12), (T('zwrot'), -14), (T('zwrot', 4.6), -5), (T('ciemnosc'), -60), (T('epilog'), -26), (T('end'), -20), (T('end', 2.8), -8), (T('end', 3.4), -60), (END, -60)),
        'roomtone': _K((0, -34), (T('ciemnosc'), -28), (T('ciemnosc', .1), -90), (END, -90)),
        'rzeka': _K((0, -20), (T('wies', -.05), -20), (T('wies'), -30), (T('kolyska'), -90), (T('nadrzeka', -.05), -90), (T('nadrzeka'), -15), (T('bieg'), -24), (T('promo'), -90), (T('zabrany', -.05), -90), (T('zabrany'), -14), (T('zwrot'), -90), (END, -90)),
        'ogien': _K((0, -90), (T('kolyska', -.05), -90), (T('kolyska'), -20), (T('sanki', -.05), -22), (T('sanki'), -90), (T('mamaspi', -.05), -90), (T('mamaspi'), -22), (T('sien'), -90), (T('parzy', -.05), -90), (T('parzy'), -20), (T('kot'), -90), (T('epilog'), -90), (T('epilog', .2), -22), (T('end'), -90), (END, -90)),
        'wind': _K((0, -24), (T('wies'), -26), (T('kolyska'), -90), (T('sanki'), -28), (T('zabral'), -90), (T('zjazd'), -16), (T('noc'), -34), (T('sien', 1.5), -30), (T('sien', 2.4), -14), (T('podworko'), -16), (T('nadrzeka'), -22), (T('bieg'), -12), (T('promo'), -90), (T('powrot', -.05), -90), (T('powrot'), -14), (T('powrot', 4.1), -34), (T('parzy'), -90), (T('zabrany', -.05), -90), (T('zabrany'), -18), (T('zwrot'), -90), (END, -90)),
        'bieg_snieg': _K((0, -90), (T('wies', -.03), -90), (T('wies'), -17), (T('kolyska', -.03), -17), (T('kolyska'), -90), (T('podworko', -.03), -90), (T('podworko'), -12), (T('podworko', 1.95), -12), (T('podworko', 2), -90), (T('nadrzeka', -.03), -90), (T('nadrzeka'), -14), (T('nadrzeka', 2.5), -14), (T('nadrzeka', 2.6), -90), (T('bieg', -.03), -90), (T('bieg'), -3), (T('chwyt', -.03), -3), (T('chwyt'), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (T('sien'), -90), (T('podworko', 2.2), -14), (T('nadrzeka'), -9), (T('bieg'), -4), (T('chwyt'), -3), (T('promo'), -40), (T('cisza', -.05), -40), (T('cisza'), -4), (T('cisza', .48), -3), (T('cisza', .5), -90), (T('kubek'), -90), (T('cienie'), -12), (T('cofnij'), -8), (T('zwrot'), -8), (T('zwrot', 4.5), -3), (T('ciemnosc'), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(0.05, 'hit_low', -10)] + [(T(n), 'hit_low', -11) for n in ('sien', 'podworko', 'nadrzeka', 'bieg', 'parzy', 'cofnij', 'zabrany', 'epilog')]
EXTRA += [(T('karta', .88), 'sting', -5), (T('karta', .88), 'hit_low', -2), (T('kolyska', 2.2), 'hit_low', -8), (T('babcia', 2.6), 'hit_low', -8), (T('sanki', 1.0), 'drut', -2), (T('sanki', 1.02), 'stuk', -4),
          (T('zabral', 1.35), 'hit_low', -3), (T('zabral', 1.35), 'whoosh', -10), (T('zjazd', .3), 'stuk', -12), (T('zjazd', 1.0), 'whoosh', -6), (T('zjazd', 2.4), 'whoosh', -8), (T('mamaspi', 1.95), 'hit_low', -5), (T('sien', 1.45), 'drzwi_skrzyp', -3), (T('podworko', 2.35), 'hit_low', -2), (T('podworko', 2.35), 'sting', -11),
          (T('nadrzeka', 2.6), 'hit_low', -3), (T('obrot', .88), 'jolt', -1), (T('obrot', .88), 'sting', -2), (T('obrot', .88), 'hit_low', 0), (T('bieg', 1.45), 'hit_low', -1), (T('bieg', 1.45), 'jolt', -6), (T('bieg', 2.9), 'hit_low', 0), (T('bieg', 2.9), 'jolt', -3), (T('bieg', .1), 'riser', -4), (T('chwyt', .05), 'sting', -4),
          (T('promo', .02), 'tasma_stop', -6), (T('cisza'), 'tasma_start', -8), (T('cisza', .02), 'krzyk_b', -4), (T('cisza', .46), 'hit_low', 0), (T('powrot', .05), 'drzwi_skrzyp', -12), (T('powrot', 3.95), 'door_lock', -6), (T('parzy', .85), 'syk', -4), (T('parzy', 1.1), 'hit_low', -3), (T('kot', 1.52), 'wrzask_krotki', -2), (T('kot', 1.52), 'hit_low', -5),
          (T('kubek', 1.0), 'hit_low', -8), (T('kubek', 2.77), 'szyba', 0), (T('kubek', 2.77), 'hit_low', -2), (T('cienie', 1.5), 'hit_low', -8), (T('cienie', 2.95), 'hit_low', 0), (T('cienie', 2.95), 'sting', -5)]
EXTRA += [(T('epilog', d), 'stuk', -10) for d in (1.2, 2.6, 3.7, 4.9)] + [(T('epilog', 6.0), 'hit_low', -5), (T('epilog', 7.05), 'hit_low', -2)]
EXTRA += [(T('cofnij', k * 1.15), 'tasma_start', -10) for k in range(4)] + [(T('cofnij', k * 1.15 + .2), 'hit_low', -5) for k in range(4)]
EXTRA += [(T('zabrany', 2.42), 'sting', -5), (T('zabrany', 2.42), 'hit_low', -1), (T('zwrot', 1.0), 'riser', -7), (T('zwrot', 2.0), 'hit_low', -7), (T('zwrot', 2.9), 'hit_low', -5), (T('zwrot', 3.5), 'hit_low', -4), (T('zwrot', 4.62), 'jolt', -1), (T('zwrot', 4.62), 'sting', -2), (T('zwrot', 4.62), 'hit_low', 0), (T('ciemnosc', .05), 'hit_low', 0),
          (T('end', 2.78), 'jolt', 0), (T('end', 2.78), 'sting', 0), (T('end', 2.78), 'hit_low', 0), (T('end', 2.8), 'krzyk_b', -5)]
# --- cisza przed każdym uderzeniem ---
import numpy as _np
_SK = [T('karta', .88), T('obrot', .88), T('kubek', 2.77), T('cienie', 2.95), T('zabrany', 2.42), T('zwrot', 4.62), T('end', 2.78)]
def _cisza(P):
    tt, dd = P; v = lambda x: float(_np.interp(x, tt, dd)); W = [(t - .42, t - .02) for t in _SK]; Q = [(x, d) for x, d in zip(tt, dd) if not any(a - .08 <= x <= b + .06 for a, b in W)]
    for a, b in W: Q += [(max(0, a - .06), v(a - .06)), (a, -62), (b, -62), (b + .04, v(b + .04))]
    Q.sort(); return ([x for x, _ in Q], [d for _, d in Q])
AUDIO['loops'] = {k: (_cisza(v) if k not in ('roomtone', 'kolysanka') else v) for k, v in AUDIO['loops'].items()}
AUDIO['heartbeat'] = _cisza(AUDIO['heartbeat']); AUDIO['bed'] = _cisza(AUDIO['bed'])
