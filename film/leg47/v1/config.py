# TRĘBACZ Z WIEŻY MARIACKIEJ 3D – hejnał, którego nie wolno dokończyć
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'dorozkarz': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.12, 'dorozkarz': 1.03}
TARGET = None
SQUEEZE = 0.9
CZYTELNOSC = 12; CZ_MAX = 22
GAP = .40
PREVIEW_NO_VOICE = True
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
    ['karta', 2.0, '[tense] A to… jest Trębacz. Z wieży mariackiej.'],
    ['droga', 0.1, 'W ferie jechaliśmy przez całą Polskę.'],
    ['mapa', 0.5, 'Znad samego morza…'],
    ['mapa', 5.7, 'aż do Krakowa.'],
    ['rynek', 0.1, 'Śnieg, dorożki i wieża, z której co godzinę gra trębacz.'],
    ['wieza', 3.95, '[puzzled] Urwał. W pół nuty.'],
    ['dorozkarz', 0.3, '[old man, slow, serious] Tak ma być, chłopcze. Kiedyś strzała trafiła go w gardło.', 'dorozkarz'],
    ['dawno', 0.3, '[tense] Ostrzegał miasto. Nie zdążył dokończyć.'],
    ['ostrzega', 0.1, '[old man, serious] Gra na cztery strony świata.', 'dorozkarz'],
    ['ostrzega', 3.9, '[old man, whispering, tense] Gdyby kiedyś dokończył… nie licz do pięciu.', 'dorozkarz'],
    ['kram', 0.1, 'Kupiłem sobie małą trąbkę. I dla żartu…'],
    ['dokoncz', 2.4, '[whispering] …dokończyłem hejnał.'],
    ['pokoj', 0.1, '[whispering] Trzecia w nocy. Hejnał. Tym razem… się nie urwał.'],
    ['mama', 0.2, '[scared] Mama spała. Jakby nic nie słyszała.'],
    ['strony', 0.15, '[whispering] Południe.'],
    ['strony', 1.85, '[whispering] Zachód.'],
    ['strony', 3.55, '[whispering] Północ.'],
    ['strony', 5.25, '[whispering, scared] Wschód.'],
    ['zaslony', 0.8, '[whispering] Cztery. Tylko cztery.'],
    ['schodzi', 0.2, '[scared] A wtedy zszedł z wieży. Głową w dół.'],
    ['slady', 0.2, '[whispering] Ślady prowadziły do naszych drzwi.'],
    ['cisza', 0.3, '[whispering] I nagle… cisza.'],
    ['piaty', 2.3, '[scared] Piąty raz. Za moimi drzwiami.'],
    ['otwiera', 0.2, '[whispering] Otworzyłem.'],
    ['srodek', 0.4, '[scared] Nie było korytarza. Była wieża.'],
    ['zwrot', 0.2, '[whispering, menacing] Są cztery strony świata. Piąta… to ta, po której stoisz ty.'],
    ['rano', 0.25, '[worried, calling] Kuba? Kubuś?', 'mama'],
    ['poludnie', 0.2, 'Od tamtej nocy w południe gra ktoś… trochę niższy.'],
    ['cofnij', 0.1, '[whispering, tense] Cofnij film. Stał za nim od początku.'],
    ['epilog', 0.2, '[whispering] Mówi się, że hejnał musi się urwać. Bo dokończy go ten… kto słucha.'],
    ['end', 0.5, '[whispering, deep, raspy] Teraz ty… dokończ.'],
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


_JUMP = [('karta', 4.52, 4.3), ('strony', 8.28, 7.55), ('piaty', .5, -2.0), ('zwrot', 6.25, 5.55), ('end', 2.85, 2.25), ('srodek', 4.85, 4.3), ('cofnij', 4.0, 3.8), ('end', 6.62, 5.9)]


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


AUDIO = dict(
    bed=([0, END], [-38, -38]),
    loops={
        'tension': _pl((0, -22), (T('karta', 4.5), -10), (E['karta'], -14), (T('droga', .1), -46), (E['mapa'], -46), (T('rynek'), -40), (T('wieza'), -38), (T('wieza', 3.95), -24), (T('dorozkarz'), -34), (T('dorozkarz', 3), -26), (T('dawno'), -16), (T('dawno', 3.9), -8), (T('dawno', 4.05), -60), (T('dawno', 4.3), -22), (T('ostrzega'), -32), (T('ostrzega', 4), -20), (E['ostrzega'], -15),
                       (T('kram', .1), -46), (T('dokoncz', 2.2), -46), (T('dokoncz', 2.35), -24), (E['dokoncz'], -10), (T('pokoj', .1), -28), (T('mama', 3), -20), (T('okno'), -36), (T('okno', 4), -26), (T('kon'), -28), (E['kon'], -20), (T('strony'), -26), (T('strony', 5), -18), (T('strony', 7.4), -9), (E['strony'], -10), (T('zaslony'), -34), (E['zaslony'], -30), (T('schodzi'), -16), (E['schodzi'], -9), (T('slady'), -30), (E['slady'], -26), (T('korytarz'), -22), (E['korytarz'], -8), (T('cisza', .1), -50), (T('piaty', .5), -16), (E['piaty'], -20), (T('otwiera'), -26), (T('otwiera', 2.5), -14), (T('srodek'), -34), (T('zwrot'), -30), (T('zwrot', 2.6), -24), (T('zwrot', 5.8), -8), (E['zwrot'], -9),
                       (T('rano', .1), -46), (T('rano', 2.4), -30), (T('poludnie'), -38), (T('poludnie', 3.5), -16), (T('cofnij'), -18), (T('cofnij', 4.4), -8), (T('cofnij', 4.46), CISZA), (T('epilog'), CISZA), (T('epilog', .2), -24), (T('epilog', 4.6), -20), (T('end'), -30), (T('end', 2.5), -22), (T('end', 3), -12), (T('end', 3.8), -34), (END, -34)),
        'drone': _pl((0, -20), (T('droga', .1), -42), (T('dorozkarz', 3), -30), (T('dawno'), -16), (T('dawno', 4.0), -10), (T('dawno', 4.1), CISZA), (T('dawno', 4.3), -24), (T('ostrzega', 4), -20), (T('kram', .1), -44), (T('dokoncz', 2.3), -40), (T('dokoncz', 2.5), -16), (T('pokoj'), -20), (T('okno'), -28), (T('okno', 4), -22), (T('strony'), -22), (T('strony', 7.9), -8), (T('zaslony'), -30), (T('schodzi'), -14), (T('slady'), -26), (T('korytarz'), -16), (E['korytarz'], -8), (T('cisza', .1), -50), (T('piaty', .5), -12), (T('otwiera'), -20), (T('srodek'), -28), (T('zwrot'), -24), (T('zwrot', 2.7), -16), (T('zwrot', 5.8), -8), (T('rano', .1), -44), (T('poludnie', 3.5), -14), (T('cofnij', 4.4), -8), (T('cofnij', 4.46), CISZA), (T('epilog'), CISZA), (T('epilog', .2), -22), (T('end', 2.7), -24), (T('end', 3), -14), (T('end', 3.8), -36), (END, -36)),
        'wind': _pl((0, CISZA), (T('droga'), CISZA), (T('droga', .05), -26), (T('rynek'), -28), (T('dawno'), -18), (E['dawno'], -20), (T('ostrzega', .05), -30), (T('ostrzega', 1.7), -22), (T('ostrzega', 4), -28), (T('kram', -.02), -28), (T('kram', .03), CISZA), (T('dokoncz', 2.2), CISZA), (T('dokoncz', 2.5), -18), (T('pokoj'), -20), (T('pokoj', .05), CISZA), (T('okno', .3), CISZA), (T('okno', .7), -22), (T('strony'), -20), (E['strony'], -20), (T('zaslony', .3), CISZA), (T('schodzi'), CISZA), (T('schodzi', .05), -13), (T('slady'), -20), (E['slady'], -22), (T('korytarz', .05), -36), (T('cisza'), CISZA), (T('otwiera', 1.3), CISZA), (T('otwiera', 2.2), -13), (T('srodek'), -18), (T('zwrot', 2.4), -24), (T('zwrot', 2.7), -30), (T('rano'), CISZA), (T('poludnie'), CISZA), (T('poludnie', .05), -26), (T('poludnie', 3.6), -20), (T('cofnij'), CISZA), (END, CISZA)),
        'silnik_jazda': _od(0, (T('droga'), E['droga'], -15), (T('mapa'), T('mapa', 2.7), -24), (T('mapa', 4.7), T('mapa', 6.1), -26)),
        'morze': _od(0, (T('mapa'), T('mapa', 2.8), -15)),
        'kopyta': _od(0, (T('rynek'), E['rynek'], -15), (T('dorozkarz'), T('dorozkarz', 1.2), -22)),
        'ogien': _od(0, (T('dawno'), T('dawno', 4.02), -14)),
        'tlum_tokio': _od(0, (T('rynek'), E['rynek'], -30), (T('kram'), E['kram'], -27)),
        'pozytywka': _od(0, (T('end', 3.9), T('end', 5.9), -22)),
    },
    heartbeat=_pl((0, CISZA), (T('mama', 1), CISZA), (T('mama', 2), -12), (T('okno', 4), -8), (T('strony', 5), -8), (T('strony', 7.8), -4), (T('zaslony'), -8), (T('schodzi'), -8), (T('korytarz'), -9), (E['korytarz'], -3), (T('cisza', .2), -16), (T('cisza', 1.0), -40), (T('cisza', 1.1), CISZA), (T('piaty', 1.0), CISZA), (T('piaty', 1.6), -6), (E['otwiera'], -7), (T('srodek', 2), -14), (T('zwrot', 2.7), -8), (T('zwrot', 5.8), -3), (E['zwrot'], CISZA), (END, CISZA)),
)
for _k in ('tension', 'drone', 'wind'): AUDIO['loops'][_k] = _cisza(AUDIO['loops'][_k])
AUDIO['heartbeat'] = _cisza(AUDIO['heartbeat'])
REALMAP = {'whoosh': [('whoosh', -13)]}
EXTRA = [(round(k * .46, 2), 'stuk', -10) for k in range(4)] + [(round(k * .46, 2), 'hit_low', -11) for k in range(4)]
EXTRA += [(T(n), 'hit_low', -9) for n in ('droga', 'rynek', 'dorozkarz', 'dawno', 'ostrzega', 'kram', 'pokoj', 'mama', 'okno', 'kon', 'strony', 'zaslony', 'schodzi', 'slady', 'korytarz', 'otwiera', 'srodek', 'zwrot', 'poludnie', 'cofnij')]
EXTRA += [
    (T('karta', 1.95), 'stuk', -4), (T('karta', 2.75), 'buzz', -24), (T('karta', 2.95), 'stuk', -12), (T('karta', 3.5), 'kroki_beton', -14), (T('karta', 4.52), 'krzyk_b', 4), (T('karta', 4.52), 'sting', -8, -.8), (T('karta', 4.5), 'hit_low', -2),
    (T('droga', .75), 'whoosh', -7), (T('mapa', -.05), 'whoosh', -8), (T('mapa', 2.50), 'whoosh', -13), (T('mapa', 4.40), 'whoosh', -13), (T('mapa', 6.10), 'whoosh', -8), (T('mapa', 6.47), 'stuk', -2), (T('mapa', 6.47), 'hit_low', -4), (T('mapa', 6.80), 'tap', -8), (T('mapa', 6.85), 'dzwonek_ding', -15),
    (T('rynek', 1.0), 'golebie', -9), (T('rynek', .2), 'dzwonki', -22), (T('wieza', -.45), 'dzwon_wies', -16), (T('wieza', .3), 'hej_dzien', -3), (T('wieza', 1.35), 'whoosh', -12), (T('wieza', 3.96), 'hit_low', -5),
    (T('dorozkarz', 1.4), 'kon_parska', -11), (T('dorozkarz', 2.3), 'hit_low', -9), (T('dawno', .1), 'hej_dzien', -10), (T('dawno', 1.9), 'whoosh', -6), (T('dawno', 3.15), 'strzala', 1), (T('dawno', 4.02), 'hit_low', 0), (T('dawno', 4.5), 'whoosh', -14),
    (T('ostrzega', 1.7), 'whoosh', -8), (T('ostrzega', 1.72), 'hej_krotki', -9), (T('ostrzega', 4.0), 'hit_low', -7), (T('ostrzega', 5.75), 'hit_low', -5), (T('ostrzega', 6.6), 'buzz', -20),
    (T('kram', .1), 'dzwonek_ding', -13), (T('kram', 2.6), 'whoosh', -15), (T('dokoncz', .05), 'hej_zabawka', -1), (T('dokoncz', 2.3), 'golebie', -2), (T('dokoncz', 2.32), 'hit_low', -3), (T('dokoncz', 2.5), 'kon_parska', -7), (T('dokoncz', 3.5), 'hit_low', -5), (T('dokoncz', 4.0), 'sting', -11, -1.2), (T('dokoncz', 4.1), 'kosci', -8),
    (T('pokoj', 0), 'hej_noc2', -8), (T('pokoj', 1.95), 'papier', -9), (T('pokoj', 1.95), 'wdech', -4), (T('mama', .5), 'papier', -13), (T('okno', .25), 'klamka', -8), (T('okno', .4), 'drzwi_skrzyp', -12),
    *[(T('okno', x), 'pstryk', -8) for x in (1.7, 2.1, 2.5, 2.85, 3.2, 3.5)], *[(T('okno', x), 'hit_low', -11 + k) for k, x in enumerate((1.7, 2.1, 2.5, 2.85, 3.2, 3.5))], (T('kon', .3), 'kon_parska', -5), (T('kon', 1.6), 'buzz', -18), (T('kon', 1.9), 'stuk', -12),
    (T('strony'), 'hej_s1', -4), (T('strony', 1.7), 'hej_s1', -4), (T('strony', 3.4), 'hej_s1', -3), (T('strony', 5.1), 'hej_s4', -2), *[(T('strony', 1.7 * k), 'whoosh', -9) for k in range(1, 4)], *[(T('strony', 1.7 * k), 'hit_low', -5) for k in range(1, 4)], (T('strony', 6.6), 'kosci', -4), (T('strony', 8.26), 'krzyk_a', 2), (T('strony', 8.28), 'hit_low', 0), (T('strony', 8.28), 'sting', -4, -.9),
    (T('zaslony', .35), 'lancuch', -14), (T('zaslony', .4), 'papier', -4), (T('schodzi', .1), 'drapanie', -4), *[(T('schodzi', .05 + .36 * k), 'stuk', -12 + .5 * k) for k in range(12)], (T('schodzi', 1.1), 'kosci', -8), (T('schodzi', 2.2), 'hit_low', -7), (T('schodzi', 2.3), 'drapanie', -2), (T('schodzi', 3.2), 'krzyk_d', -4), (T('schodzi', 3.2), 'hit_low', -2),
    (T('slady', .1), 'bieg_snieg', -5), (T('slady', 1.9), 'hit_low', -7), (T('slady', 1.95), 'bieg_snieg', -7), (T('slady', 2.85), 'buzz', -10), (T('slady', 3.05), 'pstryk', -5), 
    (T('korytarz', .1), 'kroki_beton', -7), *[(T('korytarz', x), 'pstryk', -4) for x in (.85, 1.75, 2.65, 3.55)], *[(T('korytarz', x + .02), 'hit_low', -6 + 2 * k) for k, x in enumerate((.85, 1.75, 2.65, 3.55))], (T('korytarz', 1.2), 'riser', -10), (T('korytarz', 3.7), 'kosci', -4),
    (T('cisza'), 'hit_low', -3), (T('cisza', 1.4), 'wdech', -4), (T('cisza', 2.55), 'stuk', -6), (T('piaty', .5), 'hej_piaty', 1), (T('piaty', .5), 'hit_low', 0), (T('piaty', .5), 'door_bang', -2), (T('piaty', .52), 'sting', -8, -1.0),
    (T('otwiera', .9), 'klamka', -3), (T('otwiera', 1.35), 'drzwi_skrzyp', -2), (T('otwiera', 2.1), 'hit_low', -3), (T('srodek', 2.2), 'hit_low', -7), (T('srodek', 2.25), 'whoosh', -8), 
    (T('zwrot', 2.5), 'buzz', -10), (T('zwrot', 2.75), 'stuk', -3), (T('zwrot', 3.1), 'kosci', -4), (T('zwrot', 4.4), 'hit_low', -3), (T('zwrot', 4.42), 'lancuch', -9), (T('zwrot', 6.23), 'krzyk_c', 2), (T('zwrot', 6.25), 'hit_low', 0), (T('zwrot', 6.25), 'sting', -4, -.9),
    (T('rano', .05), 'drzwi_skrzyp', -14), (T('rano', 2.4), 'hit_low', -5), (T('rano', 2.45), 'sting', -16, -1.4), (T('poludnie', -.35), 'dzwon_wies', -17), (T('poludnie', .05), 'hej_kuba', -3), (T('poludnie', 3.5), 'hit_low', -5), (T('poludnie', 3.9), 'sting', -13, -1.2),
    (T('cofnij', .0), 'buzz', -10), (T('cofnij', 1.1), 'riser', -8, -3.3), (T('cofnij', 3.5), 'hit_low', -2), (T('cofnij', 3.6), 'kosci', -4), (T('cofnij', 4.45), 'hit_low', 0), 
    # skoki bez zapowiedzi
    (T('mapa', 7.48), 'krzyk_d', 4), (T('mapa', 7.5), 'hit_low', 2), (T('mapa', 7.5), 'sting', -2, -.8), (T('mapa', 7.5), 'door_bang', 0),
    (T('mama', 3.18), 'krzyk_c', 2), (T('mama', 3.2), 'hit_low', 2), (T('mama', 3.2), 'sting', -2, -.8), (T('mama', 3.2), 'kosci', 0),
    (T('slady', 3.6), 'krzyk_a', 4), (T('slady', 3.62), 'hit_low', 2), (T('slady', 3.62), 'sting', -2, -.8), (T('srodek', 4.83), 'krzyk_b', 4), (T('srodek', 4.85), 'hit_low', 2), (T('srodek', 4.85), 'sting', -2, -.8),
    (T('poludnie', 4.70), 'krzyk_d', 3), (T('poludnie', 4.72), 'hit_low', 2), (T('poludnie', 4.72), 'sting', -3, -.8), (T('cofnij', 3.98), 'krzyk_a', 4), (T('cofnij', 4.0), 'hit_low', 2), (T('cofnij', 4.0), 'sting', -2, -.8),
    (T('end', 6.6), 'krzyk_c', 5), (T('end', 6.62), 'hit_low', 3), (T('end', 6.62), 'sting', -1, -.8),
    (T('epilog', .1), 'hit_low', -8), (T('epilog', 1.8), 'hit_low', -12), (T('epilog', 3.7), 'buzz', -13), (T('epilog', 4.6), 'stuk', -4), (T('end', .05), 'hit_low', -4), (T('end', 2.83), 'krzyk_b', 3), (T('end', 2.85), 'hit_low', 0), (T('end', 2.85), 'sting', -5, -1.0), (T('end', 3.6), 'hit_low', -5),
]
