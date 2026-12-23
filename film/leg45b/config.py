# JÓLAKÖTTURINN 3D – nowa historia (kot poluje na Kubę)
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'ciocia': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'kot': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.12, 'dziadek': 1.05}
TARGET = 118
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .40   # przerwa po ostatniej kwestii w scenie
TEMPO_SCEN = {'wstaje': 1.0, 'zwrot': 1.0, 'epilog': 1.0, 'end': 1.0, 'slad': .95, 'wacha': .95}
# długość przerw w nagraniach: (scena, a) -> {nr przerwy: sekundy}
PRZERWY = {('karta', 2.0): {0: .20, 1: .26, 2: .95}, ('sklep', .1): {0: .36}, ('plecak', .1): {0: .48}, ('gora', .2): {0: .48, 1: .28}, ('pusteok', .1): {0: .72}, ('auto', .2): {0: .62, 1: .50}, ('stopy', .1): {0: .34},
           ('wacha', .4): {0: 1.0, 1: .80}, ('wzor', .2): {0: .52}, ('mysz', .1): {0: .85}, ('end', .5): {0: .42, 1: .25}}
# obraz zgodny z głosem: scena -> [(chwila w scenie, nr kwestii, nr zdania, początek/koniec zdania, przesunięcie)]
SYNC = {
    'karta': [(4.42, 1, 2, 'k', .05), (5.05, 1, 2, 'k', .68)],                 # wrzask i skok z ramy po „Islandzki Kot.”, potem „Większy niż dom.”
    'mapa': [(2.25, 0, 0, 'k', -.42)],                                          # pinezka na słowo „Islandię”
    'sprzedawca': [(4.0, 0, 1, 'k', .05)], 'smiech': [(1.35, 0, 1, 'p', -.05)], 'skarpetki': [(2.35, 0, 1, 'p', -.05)], 'plecak': [(2.5, 0, 1, 'p', 1.45)],
    'gasnie': [(1.80, 0, 0, 'k', -.97)],                                        # światła gasną na „zgasło światło”
    'mruczy': [(2.3, 0, 1, 'p', .85)],                                          # dachy na „z dachów spadał śnieg”
    'gora': [(2.35, 0, 2, 'k', -.22), (2.95, 0, 2, 'k', .38)],                  # oczy otwierają się na „otworzyła oczy”
    'idzie': [(2.35, 0, 1, 'p', -.05)], 'pusteok': [(1.36, 0, 0, 'k', .05), (2.42, 0, 1, 'k', .03)],   # trzask zaraz po słowie „trzask”
    'nowe': [(2.5, 0, 2, 'p', -.05)], 'bieg': [(2.2, 0, 0, 'k', -.55), (2.84, 0, 0, 'k', .06)], 'slad': [(2.75, 0, 0, 'k', .22)],
    'auto': [(1.5, 0, 1, 'p', -.35), (1.62, 0, 1, 'p', -.23), (2.05, 0, 1, 'k', .05), (2.88, 0, 2, 'k', -.12), (3.4, 0, 2, 'k', .40)],   # mruczenie cichnie, „ucichło”, oczy na „nade mną”
    'stopy': [(1.75, 0, 0, 'k', -.87), (3.35, 0, 1, 'k', .05)], 'wacha': [(2.3, 0, 1, 'p', -.05), (3.75, 0, 2, 'p', -.05)],
    'sweter': [(1.55, 0, 1, 'p', -.05)], 'wzor': [(2.5, 0, 0, 'k', .05), (3.55, 0, 2, 'p', -.05)], 'mysz': [(2.05, 0, 0, 'k', .25)],
    'end': [(2.70, 0, 2, 'k', .12), (3.55, 0, 2, 'k', .97)],                    # skok dopiero po szepcie
}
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
    ['karta', 0.1, '[whispering] Te potwory już znasz.'],
    ['karta', 2.0, '[tense] A to… jest Jólakötturinn. Islandzki Kot. Większy niż dom.'],
    ['mapa', 0.1, 'Na święta polecieliśmy do cioci na Islandię.'],
    ['wioska', 0.1, 'Mała wioska pod czarną górą.'],
    ['sklep', 0.1, 'W Wigilię cała wioska stała w kolejce. Po skarpetki.'],
    ['sprzedawca', 0.2, '[old man, slow, serious] Kto o północy nie ma na sobie nic nowego… tego zabierze Kot.', 'dziadek'],
    ['smiech', 0.1, 'Zaśmiałem się. Nikt inny się nie śmiał.'],
    ['skarpetki', 0.2, '[warm] Zrobiłam ci skarpetki, Kuba. Załóż je przed północą.', 'ciocia'],
    ['plecak', 0.1, 'Gryzły. Wcisnąłem je do plecaka i zostawiłem w aucie.'],
    ['okna', 0.1, 'W nocy w każdym oknie wisiało coś nowego. Żeby On widział.'],
    ['okna', 4.9, '[whispering] Tylko jedno okno było puste.'],
    ['gasnie', 0.1, '[tense] Za pięć dwunasta w całej wiosce zgasło światło.'],
    ['mruczy', 0.3, '[scared] Coś zaczęło mruczeć. Tak nisko, że z dachów spadał śnieg.'],
    ['gora', 0.2, '[whispering] Spojrzałem na czarną górę. Góra… otworzyła oczy.'],
    ['idzie', 0.3, '[scared] Szedł od domu do domu. Zaglądał w okna i wąchał.'],
    ['pusteok', 0.1, '[whispering] Przy pustym oknie się zatrzymał. Potem był tylko trzask.'],
    ['nowe', 0.1, '[scared, breathing heavily] Spojrzałem na siebie. Nic nowego. Skarpetki były w aucie.'],
    ['bieg', 0.1, '[scared] Biegłem przez śnieg i wpadłem w dziurę.'],
    ['slad', 0.2, '[whispering] To nie była dziura. To był ślad łapy.'],
    ['auto', 0.2, '[whispering] Znalazłem plecak. Mruczenie ucichło. Stał nade mną.'],
    ['stopy', 0.1, '[scared] Założyłem skarpetki i podniosłem nogi. Żeby zobaczył.'],
    ['wacha', 0.4, '[whispering] Powąchał. Spojrzał mi w oczy. I odszedł.'],
    ['rano', 0.2, 'Rano po domu z pustym oknem został tylko komin.'],
    ['sweter', 0.3, '[warm, smiling] Podobają się? Zrobiłam je ze starego swetra wujka.', 'ciocia'],
    ['wzor', 0.2, '[whispering] Na zdjęciu wujek miał ten sam wzór. Skarpetki… nie były nowe.'],
    ['mysz', 0.1, '[whispering] To dlaczego mnie puścił? Bo koty… najpierw bawią się z myszą.'],
    ['epilog', 0.2, '[whispering] Mówi się, że Kot zawsze wraca po to, co raz wypuścił.'],
    ['end', 0.5, '[whispering, deep, raspy] A ty… masz na sobie coś nowego?', 'kot'],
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
        # mruczenie: portret, potem narasta od domu do domu, urywa się przy aucie i wraca w finale
        'mruk_olbrzym': _pl((0, CISZA), (T('karta', 1.85), CISZA), (T('karta', 2.3), -12), (T('karta', 2.8), -8), (T('karta', 4.3), -5), (T('karta', 4.4), -24), (T('karta', 5.4), -20), (T('karta', 6.0), -11), (T('karta', 6.15), -12), (T('mapa', .1), CISZA),
                            (T('mruczy', .25), CISZA), (T('mruczy', .9), -17), (T('mruczy', 2.2), -9), (T('mruczy', 3.4), -7), (T('gora', .2), -10), (T('gora', 1.8), -10), (T('gora', 2.4), -6), (T('wstaje', .2), -9), (T('wstaje', 2.7), -10),
                            (T('idzie', .3), -10), (T('idzie', 2.4), -9), (T('pusteok', 1.2), -8), (T('pusteok', 1.38), CISZA), (T('nowe', 2.3), CISZA), (T('nowe', 2.7), -12), (T('bieg', .5), -9), (T('bieg', 2.2), -13), (T('slad', .3), -19),
                            (T('slad', 3.9), -16), (T('auto', .3), -11), (T('auto', 1.5), -10), (T('auto', 1.62), CISZA), (T('wacha', 3.7), CISZA), (T('wacha', 4.6), -15), (T('wacha', 5.7), -26), (T('rano'), CISZA),
                            (T('mysz', 1.95), CISZA), (T('mysz', 2.5), -15), (T('mysz', 4.6), -6), (T('zwrot', 1.4), -6), (T('zwrot', 2.8), -5), (T('zwrot', 2.95), CISZA), (T('end', .1), CISZA), (T('end', .5), -11), (T('end', 2.6), -7), (T('end', 2.7), CISZA), (END, CISZA)),
        'tension': _pl((0, -24), (T('karta', 1.7), -24), (T('karta', 2.2), -42), (T('karta', 4.3), -38), (T('karta', 4.6), -22), (T('karta', 6.0), -22), (T('mapa', .3), -40), (T('sprzedawca'), -34), (T('sprzedawca', 5), -22), (T('smiech', .2), -40), (T('smiech', 1.4), -20), (T('skarpetki', .2), -44), (T('plecak'), -34),
                       (T('okna'), -28), (T('okna', 4.8), -18), (T('gasnie', 1.4), -22), (T('mruczy', .3), -30), (T('mruczy', .9), -40), (T('gora', .3), -36), (T('gora', 2.2), -16), (T('gora', 2.6), -10), (T('wstaje', 3.6), -14), (T('idzie'), -17), (T('pusteok', 1.4), -24), (T('pusteok', 2.4), -11), (T('nowe'), -18),
                       (T('bieg'), -13), (T('bieg', 2.8), -10), (T('slad'), -26), (T('slad', 2.6), -14), (T('auto', 1.6), -40), (T('auto', 2.8), -34), (T('auto', 3.0), -11), (T('stopy'), -14), (T('wacha'), -17), (T('wacha', 2.3), -12), (T('wacha', 3.8), -28),
                       (T('rano'), -30), (T('sweter'), -50), (T('wzor'), -34), (T('wzor', 2.4), -16), (T('wzor', 5), -12), (T('mysz'), -30), (T('mysz', 2.2), -40), (T('mysz', 4.4), -30), (T('mysz', 5.1), -16), (T('zwrot', 2.9), -14), (T('zwrot', 3.0), -40), (T('zwrot', 3.4), -22), (T('zwrot', 4.1), -14), (T('zwrot', 4.4), -8), (T('ciemnosc'), CISZA),
                       (T('epilog', .3), -30), (T('epilog', 4), -20), (T('end', .3), -38), (T('end', 2.5), -36), (T('end', 2.8), -18), (T('end', 3.4), -12), (T('end', 3.6), CISZA), (END, CISZA)),
        'drone': _pl((0, -20), (T('karta', 1.7), -20), (T('karta', 2.2), -42), (T('karta', 4.3), -36), (T('karta', 4.6), -18), (T('karta', 6), -22), (T('mapa'), -40), (T('wioska'), -30), (T('sklep'), -44), (T('sprzedawca', 1.9), -24), (T('smiech', 1.4), -24), (T('skarpetki'), -46), (T('plecak'), -30), (T('okna', 4.8), -20), (T('gasnie', 1.6), -16), (T('mruczy', .2), -28), (T('mruczy', 1), -40), (T('gora', 1.2), -34), (T('gora', 2.4), -13),
                     (T('wstaje', 1), -8), (T('idzie'), -14), (T('pusteok', 2.4), -9), (T('nowe'), -18), (T('bieg'), -12), (T('slad'), -20), (T('slad', 2.6), -12), (T('auto', 1.6), -28), (T('auto', 3), -10), (T('stopy'), -14), (T('wacha', 2.4), -14), (T('rano'), -24), (T('sweter'), -50), (T('wzor'), -32), (T('wzor', 2.4), -14),
                     (T('mysz'), -32), (T('mysz', 2), -42), (T('mysz', 4.4), -34), (T('mysz', 5.1), -18), (T('zwrot', 2.9), -14), (T('zwrot', 3.3), -22), (T('zwrot', 4.3), -12), (T('ciemnosc'), CISZA), (T('epilog', .2), -22), (T('end', .3), -40), (T('end', 2.5), -38), (T('end', 2.8), -16), (T('end', 3.5), -12), (T('end', 3.7), -34), (END, -34)),
        'wind': _pl((0, CISZA), (T('mapa', .1), -26), (T('wioska'), -21), (T('sklep', -.05), -22), (T('sklep', .1), CISZA), (T('plecak', -.05), CISZA), (T('plecak', .1), -18), (T('okna'), -20), (T('gasnie'), -18), (T('mruczy', -.05), -18), (T('mruczy', .1), -44), (T('mruczy', 2.25), -44), (T('mruczy', 2.4), -32),
                    (T('gora'), -30), (T('gora', 2.4), -22), (T('wstaje', 1), -15), (T('idzie'), -19), (T('pusteok', 1.4), -30), (T('pusteok', 2.5), -10), (T('pusteok', 4.4), -18), (T('bieg'), -16), (T('slad'), -20), (T('slad', 3), -13), (T('auto', 1.7), -24), (T('stopy'), -24), (T('wacha', 3.8), -17), (T('rano'), -17), (T('sweter', -.05), -20), (T('sweter', .1), CISZA),
                    (T('mysz', -.05), CISZA), (T('mysz', .1), -32), (T('zwrot', .4), -28), (T('zwrot', 1.6), -13), (T('zwrot', 3.2), -18), (T('zwrot', 4.4), -16), (T('ciemnosc'), CISZA), (END, CISZA)),
        'dzwonki': _pl((0, CISZA), (T('mapa', .1), -22), (T('wioska'), -22), (T('sklep', .2), -30), (T('smiech', 1.3), -30), (T('smiech', 1.36), CISZA), (T('skarpetki'), -29), (T('plecak'), CISZA), (T('sweter', -.1), CISZA), (T('sweter', .1), -29), (T('wzor'), -34), (T('wzor', 1), CISZA), (END, CISZA)),
        'ogien': _pl((0, CISZA), (T('skarpetki', -.05), CISZA), (T('skarpetki', .1), -24), (T('plecak', -.05), -24), (T('plecak', .05), CISZA), (T('sweter', -.05), CISZA), (T('sweter', .1), -22), (T('wzor', 5), -26), (T('mysz', .05), CISZA), (END, CISZA)),
        'silnik_jazda': _pl((0, CISZA), (T('wioska', -.05), CISZA), (T('wioska', .2), -20), (T('wioska', 2.6), -27), (T('sklep', .05), CISZA), (END, CISZA)),
        'dudnienie': _pl((0, CISZA), (T('gora', 2.3), CISZA), (T('gora', 2.6), -20), (T('wstaje', .4), -8), (T('wstaje', 2.4), -14), (T('wstaje', 2.8), -26), (T('idzie', .2), -30), (T('pusteok', 1.4), CISZA), (T('mysz', 4.2), CISZA), (T('mysz', 5.1), -18), (T('zwrot', 1), -9), (T('zwrot', 2.9), CISZA), (END, CISZA)),
        'bieg_snieg': _pl((0, CISZA), (T('bieg', -.02), CISZA), (T('bieg', .05), -13), (T('bieg', 2.5), -13), (T('bieg', 2.6), CISZA), (END, CISZA)),
        'kubek_drzy': _pl((0, CISZA), (T('mruczy', .6), CISZA), (T('mruczy', 1.1), -26), (T('mruczy', 2.25), -23), (T('mruczy', 2.3), CISZA), (END, CISZA)),
        'pozytywka': _pl((0, CISZA), (T('end', 3.6), CISZA), (T('end', 4.0), -24), (T('end', 5.9), -28), (END, CISZA)),
    },
    heartbeat=_pl((0, CISZA), (T('gora', 2.4), CISZA), (T('gora', 4.2), -14), (T('gora', 4.4), -8), (T('wstaje', .2), -20), (T('idzie'), -14), (T('pusteok', 1.4), -9), (T('pusteok', 1.5), -4), (T('pusteok', 2.44), -4), (T('pusteok', 2.5), -16), (T('nowe', .2), -9), (T('bieg'), -8), (T('bieg', 2.6), CISZA),
                  (T('auto', 1.6), CISZA), (T('auto', 1.9), -7), (T('auto', 4), -5), (T('stopy'), -6), (T('wacha'), -6), (T('wacha', 2.3), -3), (T('wacha', 3.7), -7), (T('wacha', 5.5), CISZA), (T('wzor', 3.4), CISZA), (T('wzor', 3.7), -8), (T('wzor', 5.1), -8), (T('mysz', .1), CISZA), (T('zwrot', 1.2), CISZA), (T('zwrot', 2.7), -10), (T('zwrot', 2.95), -3), (T('zwrot', 3.25), -4), (T('zwrot', 3.35), CISZA), (T('ciemnosc'), CISZA), (END, CISZA)),
)
REALMAP = {'whoosh': [('whoosh', -13)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(round(k * .46, 2), 'stuk', -10) for k in range(4)] + [(round(k * .46, 2), 'hit_low', -11) for k in range(4)]
EXTRA += [(T(n), 'hit_low', -9) for n in ('mapa', 'wioska', 'sklep', 'sprzedawca', 'smiech', 'skarpetki', 'plecak', 'gasnie', 'mruczy', 'wstaje', 'nowe', 'bieg', 'auto', 'rano', 'sweter', 'wzor', 'mysz')]
EXTRA += [
    # galeria: portret ożywa
    (T('karta', 1.95), 'stuk', -4), (T('karta', 1.95), 'hit_low', -13), (T('karta', 2.75), 'buzz', -24), (T('karta', 2.95), 'stuk', -12),  (T('karta', 4.42), 'wrzask_krotki', 0), (T('karta', 4.4), 'hit_low', -8), (T('karta', 6.18), 'sting', -16, -1.4),
    *[(T('karta', 3.9 + .2 * k), 'tap', -20) for k in range(5)],
    # podróż i wioska
    (T('mapa', 2.25), 'stuk', -6), (T('mapa', 2.27), 'hit_low', -8), (T('sklep', .1), 'dzwonek_ding', -10),
    (T('sprzedawca', .3), 'buzz', -20), (T('sprzedawca', 1.95), 'hit_low', -8), (T('sprzedawca', 4.0), 'warkot_olbrzym', -12), (T('sprzedawca', 4.05), 'hit_low', -4),
    (T('smiech', 1.35), 'hit_low', -3), (T('smiech', 1.8), 'tap', -16), (T('smiech', 2.8), 'tap', -16), (T('skarpetki', 2.35), 'hit_low', -12),
    (T('plecak', 1.0), 'papier', -9), (T('plecak', 1.5), 'papier', -11), (T('plecak', 2.84), 'door_bang', -6),
    (T('okna'), 'hit_low', -10), (T('okna', 1.25), 'hit_low', -10), (T('okna', 2.45), 'hit_low', -10), (T('okna', 4.75), 'hit_low', -2), (T('okna', 4.75), 'sting', -13, -1.4),
    # światło gaśnie rząd po rzędzie
    (T('gasnie', .12), 'dzwon_wies', -5), (T('gasnie', 1.45), 'silnik_gasnie', -10), *[(T('gasnie', 1.80 + .3 * k), 'stuk', -8 + k) for k in range(5)], *[(T('gasnie', 1.80 + .3 * k), 'hit_low', -11 + k) for k in range(5)],
    (T('gasnie', 3.0), 'miau_dal', -8), (T('mruczy', .95), 'hit_low', -12), (T('mruczy', 2.3), 'hit_low', -7), (T('mruczy', 2.45), 'lawina', -4), (T('mruczy', 3.05), 'box_kick', -9),
    # góra otwiera oczy i wstaje
    (T('gora', -1.55), 'riser', -7), (T('gora', 2.38), 'hit_low', 0), (T('gora', 2.38), 'sting', -5, -1.1), (T('gora', 3.3), 'hit_low', -3), (T('gora', 4.3), 'hit_low', -8),
    (T('wstaje', .3), 'lawina', -2), (T('wstaje', .9), 'krok_olbrzym', -2), (T('wstaje', 2.0), 'krok_olbrzym', 0), (T('wstaje', 2.72), 'ryk_olbrzym', 0), (T('wstaje', 2.8), 'hit_low', -4),
    # od domu do domu
    (T('idzie', .02), 'krok_olbrzym', -1), (T('idzie', .98), 'krok_olbrzym', 0), (T('idzie', 2.14), 'krok_olbrzym', 0), (T('idzie', 2.35), 'hit_low', -8), (T('idzie', 2.55), 'wech_olbrzym', -4), (T('idzie', 4.2), 'wech_olbrzym', -6),
    (T('pusteok', .1), 'hit_low', -8), (T('pusteok', 1.36), 'hit_low', -3), (T('pusteok', 1.7), 'oddech_olbrzym', -14), (T('pusteok', 2.42), 'dom_trzask', 0), (T('pusteok', 2.45), 'hit_low', 0), (T('pusteok', 2.5), 'whoosh', -6), (T('pusteok', 2.75), 'dach_rwie', -9),
    (T('nowe', 2.5), 'hit_low', -3), (T('nowe', 3.2), 'whoosh', -11), (T('nowe', 3.4), 'buzz', -19),
    (T('bieg', .85), 'krok_olbrzym', -3), (T('bieg', 2.5), 'whoosh', -7), (T('bieg', 2.84), 'box_kick', -5), (T('bieg', 2.86), 'hit_low', -2), (T('bieg', 2.9), 'lawina', -14),
    (T('slad', -.9), 'riser', -15), (T('slad', 1.35), 'whoosh', -10), (T('slad', 2.75), 'hit_low', 0), (T('slad', 2.75), 'sting', -7, -1.2), (T('slad', 3.5), 'krok_olbrzym', -11),
    # mruczenie cichnie, stoi nad Kubą
    (T('auto', .25), 'papier', -11), (T('auto', .7), 'papier', -11), (T('auto', 2.05), 'hit_low', -10), (T('auto', 2.88), 'hit_low', 0), (T('auto', 2.88), 'sting', -4, -1.1), (T('auto', 3.7), 'oddech_olbrzym', -7), (T('auto', 4.6), 'warkot_olbrzym', -7),
    (T('stopy', .1), 'papier', -11), (T('stopy', .82), 'papier', -7), (T('stopy', 1.75), 'hit_low', -3), (T('stopy', 1.9), 'whoosh', -13), (T('stopy', 3.35), 'wech_olbrzym', -3),
    (T('wacha', .15), 'wech_olbrzym', -1), (T('wacha', 1.5), 'oddech_olbrzym', -10), (T('wacha', 2.3), 'hit_low', -5), (T('wacha', 3.75), 'krok_olbrzym', -4), (T('wacha', 4.9), 'krok_olbrzym', -8), (T('wacha', 5.75), 'krok_olbrzym', -13),
    # rano, zdjęcie, wzór
    (T('rano', .15), 'dzwon_wies', -9), (T('rano', 2.2), 'dzwon_wies', -13), (T('wzor', 1.75), 'whoosh', -17), (T('wzor', 2.5), 'hit_low', -3), (T('wzor', 2.5), 'sting', -9, -1.15), (T('wzor', 3.55), 'hit_low', -5),
    # kot i mysz
    *[(T('mysz', .3 + .5 * k), 'tap', -21) for k in range(4)], (T('mysz', 2.05), 'hit_low', -7), (T('mysz', 2.5), 'stuk', -12), (T('mysz', 3.4), 'stuk', -10), (T('mysz', 4.4), 'dach_rwie', -19), (T('mysz', 4.6), 'stuk', -8),
    # zwrot: zdejmuje dach
    (T('zwrot'), 'hit_low', -1), (T('zwrot', .05), 'dach_rwie', 0), (T('zwrot', .35), 'lawina', -8), (T('zwrot', 1.0), 'dom_trzask', -6), (T('zwrot', .45), 'riser', -9), (T('zwrot', 3.32), 'ryk_olbrzym', 2), (T('zwrot', 3.75), 'whoosh', -10),
    (T('zwrot', 4.4), 'hit_low', 0), (T('zwrot', 4.4), 'sting', -5, -1.35), (T('zwrot', 4.4), 'dom_trzask', -5),
    # pusta rama i szept
    (T('epilog', .1), 'hit_low', -8), (T('epilog', 3.6), 'buzz', -13), (T('epilog', 4.45), 'stuk', -4), (T('end', .05), 'hit_low', -4), (T('end', 2.70), 'wrzask_kota', 0), (T('end', 2.7), 'hit_low', -9), (T('end', 3.4), 'hit_low', 0), (T('end', 5.0), 'oddech_olbrzym', -19),
]
