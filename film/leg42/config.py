"""LEGENDY GROZY · MELON HEADS — leśna droga w Michigan nocą, zgaszony silnik, dzieci z wielkimi głowami (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'tata': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'ciocia': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'mh': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}  # mh = Melon Head (dziecięcy szept, podwyższony, z pogłosem)
VFILTER = {'tata': 'asetrate=48000*0.94,aresample=48000,atempo=1.04,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5', 'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'mh': 'asetrate=48000*1.12,aresample=48000,atempo=0.92,highpass=f=200,lowpass=f=7000,acompressor=threshold=-24dB:ratio=3,aecho=0.7:0.5:60|120:0.35|0.2'}
VGAIN = {'mh': 1.8}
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
    ['karta', 0.15, '[tense] To są Melon Heads.'],
    ['karta', 1.3, '[whispering] Mówi się, że mieszkają w lasach Michigan. I wychodzą na drogę… gdy komuś zgaśnie silnik.'],
    ['droga', 0.3, 'Święta u cioci w Michigan. Tata wiózł mnie skrótem przez las. W nocy.'],
    ['tata', 0.2, '[laughs] Ciocia mówiła, żeby nie jechać Dark Road. A jak zgaśnie silnik… nie otwierać okna.', 'tata'],
    ['kubaOk', 0.2, '[laughs] Melon Heads? To bajki, tato.', 'kuba'],
    ['znak', 0.3, 'Tabliczka: Dark Road. Cała podrapana.'],
    ['znak', 2.6, '[whispering] Małymi palcami.'],
    ['radio', 0.3, 'Za trzynaście jedenasta radio zaczęło trzeszczeć. Światła zamrugały.'],
    ['silnik', 1.3, '[scared] Silnik zgasł. Środek lasu. Zero zasięgu.'],
    ['reflektory', 0.3, 'Na skraju świateł…'],
    ['reflektory', 2.6, '[whispering] Coś stało na drodze.'],
    ['wiecej', 0.3, 'Nie jedno.'],
    ['wiecej', 3.0, '[whispering] Sześć. Wszystkie patrzyły na nas.'],
    ['lusterko', 0.3, 'W lusterku…'],
    ['lusterko', 2.4, '[whispering] …tuż za autem.'],
    ['okno', 0.6, 'Opuściłem szybę. Chciałem to nagrać.'],
    ['chichot', 0.3, '[whispering] Zewsząd chichot. Coś stuknęło w drzwi.'],
    ['ucieczka', 0.1, '[scared] Tata przekręcił kluczyk. Odpalił. Nie zatrzymał się ani razu.'],
    ['ciocia', 0.3, 'Dojechaliśmy.'],
    ['ciocia', 2.4, '[shocked] Jechaliście Dark Road?!', 'ciocia'],
    ['slady', 0.3, 'Rano na aucie były ślady. Małych dłoni. Wszędzie.'],
    ['noc', 0.3, 'Trzecia jeden. Nie mogłem spać. Obejrzałem nagranie.'],
    ['nagranie', 0.3, 'W odbiciu szyby…'],
    ['nagranie', 2.5, '[whispering] …na tylnym siedzeniu.'],
    ['zwrot', 0.3, 'Drzwi szafy się uchyliły.'],
    ['zwrot', 3.2, '[whispering, child, sweet, creepy] Zabrałeś mnie… do domu.', 'mh'],
    ['epilog', 0.3, '[whispering] Mówi się, że przy leśnych drogach wciąż czekają dzieci z wielkimi głowami. Jeśli zgaśnie ci silnik… nie otwieraj okna.'],
    ['end', 0.4, '[whispering, child, sweet, creepy] Otwórz…', 'mh'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('droga'), T('znak'), T('silnik'), T('reflektory'), T('chichot'), T('ucieczka'), T('ciocia'), T('noc'), T('zwrot'), T('ciemnosc'), END],
                       [-20, -30, -24, -18, -14, -9, -10, -24, -16, -8, -40, -40]),
           'drone': ([0, T('znak'), T('silnik'), T('reflektory'), T('ucieczka'), T('noc'), T('zwrot'), T('end')], [-40, -26, -16, -8, -18, -16, -8, -30]),
           'silnik_jazda': ([0, T('droga'), T('silnik', 1.2), T('silnik', 1.3), T('ucieczka', .9), T('ucieczka', 1.0), T('ciocia'), END], [-90, -16, -16, -90, -90, -14, -90, -90]),
           'wind': ([0, T('silnik'), T('reflektory'), T('ucieczka'), T('ciocia'), T('noc'), T('zwrot'), END], [-90, -26, -18, -24, -26, -28, -22, -90]),
           'chichot_loop': ([0, T('wiecej'), T('lusterko'), T('okno'), T('chichot'), T('chichot', 2.5), T('ucieczka'), T('zwrot', 2.4), T('ciemnosc'), END], [-90, -22, -18, -14, -8, -90, -16, -12, -90, -90])},
    heartbeat=([0, T('silnik'), T('reflektory'), T('okno'), T('ucieczka'), T('noc'), T('zwrot', 2.4), T('ciemnosc'), END], [-90, -16, -10, -6, -90, -10, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'lusterko')]
EXTRA += [(T('karta', 1.6), 'pfv_chichot', -10), (T('radio', 1.2), 'radio_szum', -6), (T('silnik', 1.0), 'silnik_gasnie', -3), (T('reflektory', 2.6), 'hit_low', -2),
          (T('wiecej', 1.8), 'pfv_chichot', -8), (T('lusterko', 1.4), 'riser', -8), (T('lusterko', 2.4), 'sting', -4), (T('okno', 1.0), 'szyba', -4),
          (T('chichot', 1.4), 'stuk', -1), (T('chichot', 1.0), 'riser', -6), (T('chichot', 2.6), 'hit_low', 0), (T('chichot', 2.6), 'sting', 0), (T('chichot', 2.7), 'pfv_chichot', 0),
          (T('ucieczka', .1), 'rozrusznik', -2), (T('ciocia', 2.4), 'sting', -8), (T('slady', 2.4), 'sting', -6), (T('nagranie', 2.8), 'hit_low', -1), (T('nagranie', 2.8), 'sting', -4),
          (T('zwrot', .8), 'drzwi_skrzyp', -4), (T('zwrot', 1.0), 'riser', -5), (T('zwrot', 2.4), 'hit_low', 0), (T('zwrot', 2.4), 'sting', 0), (T('zwrot', 2.6), 'pfv_chichot', -2),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3), (T('end', 1.2), 'pfv_chichot', -6)]
