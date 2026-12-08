"""LEGENDY GROZY · TEKE TEKE — Łódź nocą, przystanek przy torach, klatka i mieszkanie Kuby. Złoczyńca: Teke Teke (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'tek': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'tek': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.5:80:0.3'}
VGAIN = {'tek': 2.0}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['karta', 0.15, '[tense] To jest Teke Teke.'],
    ['karta', 1.5, '[whispering] Mówi się, że nocą czeka przy torach. I przychodzi do tych, którzy stoją sami na przystanku.'],
    ['trening', 0.15, 'Wracałem z treningu. Za dziesięć jedenasta. Ostatni tramwaj.'],
    ['sms', 0.3, '[whispering] Mama napisała: nie czekaj sam, przyjadę po ciebie. Odpisałem, że dam radę.'],
    ['przystanek', 0.15, '[tense] Na przystanku nie było nikogo. Tablica: trzy minuty.'],
    ['tablica', 0.15, '[whispering, tense] Cztery minuty. Siedem. A potem… nieskończoność.'],
    ['dzwiek', 0.3, '[whispering] I wtedy usłyszałem z torów: teke… teke…'],
    ['telefon', 0.15, '[urgent] Zadzwoniłem do mamy. Abonent niedostępny.'],
    ['tory', 0.15, '[whispering, tense] Na torach coś się poruszyło. Szło na rękach.'],
    ['latarnie', 0.3, '[tense] Latarnie gasły jedna po drugiej. Coraz bliżej.'],
    ['blisko', 0.15, '[whispering] Dziewczyna w mundurku. Bez nóg. Uśmiechała się.'],
    ['ucieczka', 0.15, '[urgent] Uciekałem do domu, ile sił w nogach. Teke, teke, teke… tuż za mną.'],
    ['klatka', 0.15, '[tense] Trzecie piętro. Klucze wypadały mi z rąk.'],
    ['drzwi', 0.15, 'Zamknąłem drzwi na łańcuch.'],
    ['ulga', 0.15, '[whispering] Cisza. Udało się.'],
    ['okno', 0.4, '[whispering, tense] Wyjrzałem przez okno. Tablica na przystanku wciąż pokazywała nieskończoność.'],
    ['slady', 0.15, '[whispering] Rano na podłodze w przedpokoju były ślady dłoni. Prowadziły do mojego pokoju.'],
    ['pokoj', 0.3, '[whispering, tense] Trzecia w nocy. Spod łóżka: teke… teke…'],
    ['zwrot', 2.0, '[whispering, eerie] Czekałam na ciebie, Kuba.', 'tek'],
    ['epilog', 0.15, 'Mówi się, że Teke Teke czeka nocą przy torach tramwajowych. Kto stoi sam na przystanku i usłyszy: teke, teke… ten nie zdąży na ostatni tramwaj.'],
    ['end', 0.6, '[whispering, eerie] Teke… teke…', 'tek'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('trening'), T('dzwiek'), T('tory'), T('blisko'), T('ucieczka'), T('ulga'), T('okno'), T('slady'), T('pokoj'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -24, -16, -10, -7, -6, -20, -12, -12, -8, -5, -24, -40]),
           'drone': ([0, T('dzwiek'), T('blisko'), T('ulga'), T('okno'), T('pokoj'), T('zwrot'), T('end')], [-40, -18, -8, -26, -14, -8, -5, -30]),
           'wind': ([0, T('trening'), T('klatka'), T('drzwi'), END], [-40, -16, -18, -60, -60]),
           'roomtone': ([0, END], [-34, -34])},
    heartbeat=([0, T('dzwiek'), T('tory'), T('ucieczka'), T('ulga'), T('slady'), T('pokoj'), T('zwrot'), T('ciemnosc'), END], [-90, -16, -8, -4, -90, -12, -6, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -6)], 'wind': [('wind', -8)],
           'click': [('tap', -6)], 'knock': [('kamien', -6)], 'window': [('door_lock', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'cisza')]
EXTRA += [(T('tablica', 2.5), 'hit_low', -1), (T('dzwiek', .3), 'sting', -6), (T('blisko', .1), 'hit_low', 0), (T('twarz', .3), 'sting', -3), (T('twarz', .3), 'hit_low', 0),
          (T('okno', 2.6), 'hit_low', 0), (T('slady', 2.6), 'sting', -5), (T('zwrot', .4), 'riser', -5), (T('zwrot', 4.7), 'hit_low', 0), (T('zwrot', 4.7), 'sting', 0),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
