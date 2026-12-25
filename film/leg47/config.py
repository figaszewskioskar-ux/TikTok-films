# TRĘBACZ Z WIEŻY MARIACKIEJ 3D – hejnał, którego nie wolno dokończyć
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'trebacz': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3), 'dorozkarz': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.12, 'dorozkarz': 1.03}
TARGET = None
SQUEEZE = 1.0
PRZERWY = {('karta', 1.66): {0: .10, 1: .10, 2: .22}}
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .40
PREVIEW_NO_VOICE = False
import re as _re, os as _os, subprocess as _sp
_D = _os.path.dirname(_os.path.abspath(__file__))
_src = open(_os.path.join(_D, 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}; E = {n: b for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['karta', 0.1, '[whispering] Te potwory już znasz.'],
    ['karta', 1.66, '[tense] A to… jest Trębacz. Z wieży mariackiej.'],
    ['mapa', 0.0, 'W ferie jechaliśmy z mamą przez całą Polskę.'],
    ['mapa', 5.0, 'Do Krakowa.'],
    ['rynek', 0.1, 'Stoi tam wieża. Co godzinę gra z niej trębacz.'],
    ['wieza', 3.95, '[puzzled] I zawsze… urywa w pół nuty.'],
    ['pytanie', 0.3, 'Zapytałem dorożkarza, dlaczego.'],
    ['dawno', 0.2, '[old man, slow, serious] Dawno temu strażnik zobaczył wroga. I zagrał na alarm.', 'dorozkarz'],
    ['dawno', 4.9, '[old man, tense] Strzała trafiła go w gardło.', 'dorozkarz'],
    ['dawno', 9.0, '[old man, sad, slow] Ostatniej nuty nie zagrał.', 'dorozkarz'],
    ['ostrzega', 0.1, '[old man, serious] Nie wolno jej dogrywać, chłopcze.', 'dorozkarz'],
    ['ostrzega', 3.1, '[old man, whispering, tense] Kto ją zagra… po tego przyjdzie.', 'dorozkarz'],
    ['kram', 0.1, 'Kupiłem sobie małą trąbkę. I dla żartu…'],
    ['dokoncz', 2.3, '[whispering] …zagrałem ostatnią nutę.'],
    ['pokoj', 0.1, '[whispering] Trzecia w nocy. Obudził mnie hejnał.'],
    ['okno', 1.9, '[whispering, scared] Stał w wieży. I patrzył prosto na mnie.'],
    ['okno', 5.6, '[whispering] A potem… zniknął.'],
    ['schodzi', 0.2, '[scared] Schodził po mnie. Głową w dół.'],
    ['slady', 0.2, '[whispering] Ślady szły do naszych drzwi.'],
    ['mama', 0.1, '[scared] Budziłem mamę. Nic nie słyszała.'],
    ['cisza', 0.1, '[whispering] Stanął pod moimi drzwiami.'],
    ['cisza', 3.3, '[whispering] I… odszedł.'],
    ['ulga', 0.7, '[relieved, whispering] Tak myślałem.'],
    ['nuta', 0.2, '[whispering, menacing, slow, raspy] Oddaj… moją nutę.', 'trebacz'],
    ['nuta', 3.4, '[whispering, scared] I zabrał mi głos.'],
    ['rano', 0.4, '[worried] Kuba? Powiedz coś.', 'mama'],
    ['rano', 6.1, 'Została mi tylko trąbka.'],
    ['poludnie', 0.2, 'A w południe hejnał się nie urwał. Zagrał go… moim głosem.'],
    ['epilog', 0.2, '[whispering] Mówi się, że hejnał musi się urwać. Bo kto go dokończy… ten oddaje głos.'],
    ['end', 0.5, '[whispering, menacing, slow, raspy] Nie nuć go… w domu.', 'trebacz'],
    ['promo', 0.35, 'Stop. Chcesz robić takie filmy?'],
    ['promo', 2.7, 'Kup Warsztat Grozy na naszej stronie. Link jest w bio.'],
]
SKIP = []
SFX = {
    'kopyta': (5, True, 'Horse hooves walking slowly on cobblestones, single horse, clean'),
    'golebie': (3, False, 'Flock of pigeons suddenly taking off, wings flapping loudly'),
    'strzala': (1.5, False, 'Arrow whooshing past very close and hitting wood'),
    'kon_parska': (2, False, 'Horse snorting nervously, close'),
}
_C = _os.path.join(_D, '..', 'cache', 'sfx')
for _f in sorted(_os.listdir(_os.path.join(_D, 'sfx'))) if _os.path.isdir(_os.path.join(_D, 'sfx')) else []:
    _w = _os.path.join(_C, _f[:-4] + '.wav')
    if not _os.path.exists(_w): _os.makedirs(_C, exist_ok=True); _sp.run(['ffmpeg', '-y', '-v', 'error', '-i', _os.path.join(_D, 'sfx', _f), '-ar', '48000', '-ac', '1', _w], check=True)
CISZA = -90


def _pl(*P):
    P = [(max(0, t), d) for t, d in P]; P.sort(key=lambda q: q[0]); return ([t for t, _ in P], [d for _, d in P])


_JUMP = [('karta', 4.52, 4.3), ('dokoncz', 6.22, 5.7), ('promo', 5.55, .03), ('slady', 3.62, 3.2), ('korytarz', 3.57, 3.2), ('ulga', 3.45, 2.95), ('poludnie', 5.15, 4.9), ('end', 3.75, 3.45), ('end', 7.72, 7.2)]


def _cisza(P):   # tło milknie przed każdym jumpscarem
    import numpy as _np
    tt, dd = P; Q = []; W = [(T(n, b), T(n, a)) for n, a, b in _JUMP]
    v = lambda x: float(_np.interp(x, tt, dd))
    for x, d in zip(tt, dd):
        if not any(a - .05 <= x <= b + .04 for a, b in W): Q.append((x, d))
    for a, b in W: Q += [(a - .04, v(a - .04)), (a, -60), (b - .02, -60), (b + .03, max(v(b), -14) if v(b) > -60 else v(b))]
    return _pl(*Q)


def _od(sc, *Q):
    P = [(0, CISZA)]
    for a, b, d in Q: P += [(a - .06, CISZA), (a + .06, d), (b - .06, d), (b + .06, CISZA)]
    return _pl(*P, (END, CISZA))


Z = lambda sc, *Q: [(T(sc, a), d) for a, d in Q]
AUDIO = dict(
    bed=([0, END], [-38, -38]),
    loops={
        'tension': _pl((0, -22), *Z('karta', (4.5, -10), (6.38, -14)), *Z('mapa', (.05, -48)), *Z('rynek', (0, -42)), *Z('wieza', (0, -40), (3.95, -28)), *Z('pytanie', (0, -40)), *Z('dawno', (0, -22), (4.8, -14), (7.0, -7), (7.06, -60), (7.4, -26)), *Z('ostrzega', (0, -32), (3, -22), (5.7, -16)), *Z('kram', (.1, -48)), *Z('dokoncz', (2.2, -48), (2.35, -24), (5.6, -12)),
                       *Z('pokoj', (.1, -28)), *Z('okno', (0, -30), (2, -20), (5.4, -11), (5.6, -11), (5.75, -40), (7.5, -28)), *Z('schodzi', (0, -14), (4.3, -9)), *Z('slady', (0, -28), (3.1, -18)), *Z('mama', (0, -30), (2.9, -20)), *Z('korytarz', (0, -22), (5.1, -8)), *Z('cisza', (.05, -46), (2, -30), (3.4, -26), (4.7, -46)), *Z('ulga', (1.5, -46), (2.9, -18)), *Z('nuta', (0, -14), (1.8, -16), (6.6, -6), (7.0, CISZA)),
                       *Z('rano', (0, CISZA), (3.95, CISZA), (4.2, -26), (7.6, -24)), *Z('poludnie', (0, -40), (1.6, -28), (4.1, -10)), *Z('ciemnosc', (0, CISZA)), *Z('epilog', (0, CISZA), (.2, -24), (4.6, -20)), *Z('end', (0, -30), (3.2, -20), (4, -12), (4.8, -34)), (END, -34)),
        'drone': _pl((0, -20), *Z('mapa', (.05, -44)), *Z('pytanie', (0, -40)), *Z('dawno', (0, -18), (7.0, -10), (7.06, CISZA), (7.4, -24)), *Z('ostrzega', (3, -20)), *Z('kram', (.1, -46)), *Z('dokoncz', (2.3, -42), (2.5, -16), (5.6, -12)), *Z('pokoj', (0, -22)), *Z('okno', (2, -20), (5.6, -12), (5.75, -34)), *Z('schodzi', (0, -14)), *Z('slady', (0, -24)), *Z('korytarz', (0, -16), (5.1, -8)), *Z('cisza', (.05, -44), (2.0, -22), (4.7, -40)), *Z('ulga', (1.5, -40), (2.9, -16)), *Z('nuta', (0, -12), (6.6, -7), (7.0, CISZA)), *Z('rano', (0, CISZA), (3.95, CISZA), (4.2, -30)), *Z('poludnie', (0, -40), (4.1, -12)), *Z('ciemnosc', (0, CISZA)), *Z('epilog', (0, CISZA), (.2, -22)), *Z('end', (3.2, -24), (4, -14), (4.8, -36)), (END, -36)),
        'wind': _pl((0, CISZA), *Z('mapa', (0, CISZA), (.1, -24)), *Z('rynek', (0, -28)), *Z('dawno', (0, -20)), *Z('ostrzega', (0, -28)), *Z('kram', (-.02, -28), (.03, CISZA)), *Z('dokoncz', (0, CISZA), (.1, -30), (2.5, -18)), *Z('pokoj', (0, -20), (.05, CISZA)), *Z('okno', (.35, CISZA), (.7, -24), (4.6, -20)), *Z('schodzi', (0, -14)), *Z('slady', (0, -20), (4.2, -22)), *Z('mama', (.03, CISZA)), *Z('korytarz', (0, CISZA), (.05, -34)), *Z('cisza', (0, CISZA)), *Z('poludnie', (0, CISZA), (.05, -26)), *Z('ciemnosc', (0, CISZA)), (END, CISZA)),
        'silnik_jazda': _od(0, (T('mapa'), T('mapa', 5.0), -17)),
        'kopyta': _od(0, (T('rynek'), E['rynek'], -15), (T('pytanie'), T('pytanie', 1.4), -22)),
        'ogien': _od(0, (T('dawno'), E['dawno'], -17)),
        'tlum_tokio': _od(0, (T('rynek'), E['rynek'], -30), (T('kram'), E['kram'], -27)),
        'pozytywka': _od(0, (T('end', 4.9), T('end', 7.2), -22)),
    },
    heartbeat=_pl((0, CISZA), *Z('okno', (2.9, CISZA), (3.4, -10), (5.5, -5), (5.7, CISZA)), *Z('mama', (.5, CISZA), (1.2, -12)), *Z('korytarz', (0, -9), (5.1, -3)), *Z('cisza', (.1, -14), (3.6, -6), (4.2, -24)), *Z('ulga', (0, CISZA), (1.9, CISZA), (2.6, -8)), *Z('nuta', (0, -5), (5.6, -3), (6.3, -20), (6.4, CISZA)), (END, CISZA)),
)
for _k in ('tension', 'drone', 'wind'): AUDIO['loops'][_k] = _cisza(AUDIO['loops'][_k])
AUDIO['heartbeat'] = _cisza(AUDIO['heartbeat'])
REALMAP = {'whoosh': [('whoosh', -13)]}
EXTRA = [(round(k * .46, 2), 'stuk', -10) for k in range(4)] + [(round(k * .46, 2), 'hit_low', -11) for k in range(4)]
EXTRA += [(T(n), 'hit_low', -9) for n in ('mapa', 'rynek', 'pytanie', 'dawno', 'ostrzega', 'kram', 'pokoj', 'okno', 'schodzi', 'slady', 'mama', 'korytarz', 'nuta', 'poludnie')]
def skok(sc, t, k='krzyk_a', g=4): return [(T(sc, t - .02), k, g), (T(sc, t), 'hit_low', 2), (T(sc, t), 'sting', -2, -.8)]
EXTRA += [
    (T('karta', 1.95), 'stuk', -4), (T('karta', 2.75), 'buzz', -24), (T('karta', 2.95), 'stuk', -12), (T('karta', 3.5), 'kroki_beton', -14), *skok('karta', 4.52, 'krzyk_b'),
    (T('mapa', -.05), 'whoosh', -8), (T('mapa', 1.0), 'whoosh', -10), (T('mapa', 2.7), 'whoosh', -13), (T('mapa', 4.95), 'whoosh', -8), (T('mapa', 5.37), 'stuk', -2), (T('mapa', 5.37), 'hit_low', -4), (T('mapa', 5.7), 'dzwonek_ding', -15), (T('mapa', 6.3), 'whoosh', -7),
    (T('rynek', 1.0), 'golebie', -9), (T('rynek', .2), 'dzwonki', -22), (T('wieza', -.45), 'dzwon_wies', -16), (T('wieza', .3), 'hej_dzien', -3), (T('wieza', 1.35), 'whoosh', -12), (T('wieza', 3.96), 'hit_low', -5), (T('pytanie', 1.5), 'kon_parska', -11),
    (T('dawno', 1.7), 'hit_low', -6), (T('dawno', 1.75), 'wdech', -4), (T('dawno', 3.3), 'hej_alarm', -3), (T('dawno', 5.15), 'whoosh', -4), (T('dawno', 5.5), 'riser', -10, -2.4), (T('dawno', 6.55), 'strzala', 3), (T('dawno', 7.02), 'hit_low', 2), (T('dawno', 7.15), 'wdech', 0), (T('dawno', 7.9), 'whoosh', -13), (T('dawno', 9.35), 'stuk', -8),
    (T('ostrzega', 3.05), 'hit_low', -6), (T('ostrzega', 5.0), 'buzz', -20),
    (T('kram', .1), 'dzwonek_ding', -13), (T('kram', 2.6), 'whoosh', -15), (T('dokoncz', .05), 'hej_zabawka', -1), (T('dokoncz', 2.3), 'golebie', -2), (T('dokoncz', 2.32), 'hit_low', -3), (T('dokoncz', 2.5), 'kon_parska', -7), (T('dokoncz', 3.5), 'hit_low', -5), (T('dokoncz', 4.6), 'kosci', -3), *skok('dokoncz', 6.22, 'krzyk_d'),
    (T('pokoj', 0), 'hej_okno', -8), (T('pokoj', 1.95), 'papier', -9), (T('pokoj', 1.95), 'wdech', -4), (T('okno', .35), 'klamka', -8), (T('okno', .4), 'drzwi_skrzyp', -12), (T('okno', 1.9), 'hit_low', -6), (T('okno', 3.2), 'kosci', -7), (T('okno', 5.45), 'buzz', -7), (T('okno', 5.65), 'hit_low', 0),
    (T('schodzi', .1), 'drapanie', -4), *[(T('schodzi', .22 + .25 * k), 'stuk', -9 + .4 * k) for k in range(16)], *[(T('schodzi', .10 + .5 * k), 'tap', -8) for k in range(8)], (T('schodzi', 1.1), 'kosci', -8), (T('schodzi', 2.2), 'hit_low', -7), (T('schodzi', 2.3), 'drapanie', -2), (T('schodzi', 3.45), 'krzyk_stop', -1), (T('schodzi', 3.45), 'hit_low', 0),
    (T('promo', 0), 'tasma_stop', -3), (T('promo', .8), 'whoosh', -10), (T('promo', 4.2), 'pstryk', -6), (T('promo', 5.38), 'whoosh', -8), (T('promo', 5.4), 'tasma_start', -8),
    (T('slady', .1), 'bieg_snieg', -5), (T('slady', 1.9), 'hit_low', -7), (T('slady', 1.95), 'bieg_snieg', -7), (T('slady', 2.85), 'buzz', -10), (T('slady', 3.05), 'pstryk', -5), *skok('slady', 3.62, 'krzyk_a'), (T('mama', .5), 'papier', -13),
    (T('korytarz', .1), 'kroki_beton', -7), *[(T('korytarz', x), 'pstryk', -4) for x in (.85, 1.75, 2.65, 3.55)], *[(T('korytarz', x + .02), 'hit_low', -6 + 2 * k) for k, x in enumerate((.85, 1.75, 2.65, 3.55))], (T('korytarz', 1.2), 'riser', -10), (T('korytarz', 3.7), 'kosci', -4),
    (T('cisza'), 'hit_low', -3), (T('cisza', .9), 'wdech', -4), (T('cisza', 2.15), 'stuk', -1), (T('cisza', 2.5), 'stuk', 0), (T('cisza', 3.8), 'stuk', -5), (T('cisza', 4.15), 'stuk', -8), (T('ulga', .6), 'wdech', -9), (T('ulga', 2.75), 'kosci', -12), (T('ulga', 1.80), 'buzz', -12), (T('ulga', 1.95), 'hit_low', -8), (T('ulga', 3.43), 'door_bang', 2), (T('ulga', 3.45), 'hit_low', 3), (T('ulga', 3.45), 'kosci', 4), (T('ulga', 3.55), 'wdech', 4),
    (T('nuta', 2.75), 'whoosh', -4), (T('nuta', 2.95), 'hej_kradnie', -7), (T('nuta', 2.95), 'riser', -8), (T('nuta', 5.0), 'hit_low', -5), (T('nuta', 6.8), 'hit_low', 0),
    (T('rano', .05), 'drzwi_skrzyp', -14), (T('rano', 3.2), 'wdech', -8), (T('rano', 4.0), 'hej_krotki', 2), (T('rano', 4.02), 'hit_low', -3), (T('poludnie', -.35), 'dzwon_wies', -17), (T('poludnie', .05), 'hej_glos', -4), (T('poludnie', 1.5), 'hit_low', -5), (T('poludnie', 5.13), 'krzyk_kuba', 5), (T('poludnie', 5.15), 'hit_low', 3), (T('poludnie', 5.15), 'sting', -8, -.8),
    (T('epilog', .1), 'hit_low', -8), (T('epilog', 1.8), 'hit_low', -12), (T('epilog', 3.7), 'buzz', -13), (T('epilog', 4.6), 'stuk', -4), (T('end', .05), 'hit_low', -4), *[(T('end', .15 + .37 * k), 'stuk', -8 + k) for k in range(4)], (T('end', 3.2), 'kosci', -8), (T('end', 3.73), 'hej_ryk', 5), (T('end', 3.75), 'hit_low', 2), (T('end', 4.42), 'krzyk_b', 2), (T('end', 4.75), 'hit_low', -5), (T('end', 7.70), 'kosci', 3), (T('end', 7.72), 'hit_low', 3), (T('end', 7.72), 'wdech', 6),
]
