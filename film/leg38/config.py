"""LEGENDY GROZY · EL SILBÓN — wenezuelskie równiny nocą, gwizd z trawy. Złoczyńca: Silbón (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'wujek': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}  # wujek = Victor obniżony, on = Silbón (Ksawery, obniżony)
VFILTER = {'wujek': 'asetrate=48000*0.92,aresample=48000,atempo=1.05,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5', 'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'on': 'asetrate=48000*0.88,aresample=48000,atempo=1.08,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'on': 2.2}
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
    ['karta', 0.15, '[tense] To jest El Silbón.'],
    ['karta', 1.4, '[whispering] Mówi się, że chodzi po równinach i gwiżdże. Do, re, mi, fa, sol, la, si.'],
    ['droga', 0.3, 'Wakacje u wujka w Wenezueli. Ranczo na równinach. Do miasta sto kilometrów.'],
    ['rosa', 0.2, '[serious] Nie gwiżdż po zmroku, młody. Bo przyjdzie Silbón.', 'wujek'],
    ['regula', 0.3, 'Jeśli gwizd słychać blisko, on jest daleko.'],
    ['regula', 2.1, '[whispering] Jeśli ledwo go słychać… stoi tuż obok.'],
    ['kubaOk', 0.2, '[laughs] To tylko bajka.', 'kuba'],
    ['hamak', 0.3, 'Wieczorem leżałem w hamaku. I zagwizdałem.'],
    ['odpowiedz', 0.6, 'Z wysokiej trawy coś odgwizdało. Głośno. Blisko.'],
    ['psy', 0.2, 'Pies zaczął szczekać w ciemność…'],
    ['psy', 2.6, '[nervous] A potem zaskomlał i schował się pod hamak.'],
    ['latarka', 0.3, 'Wziąłem latarkę. Na płocie wisiała krowia czaszka.'],
    ['sylwetka', 0.4, 'Błyskawica. Między palmami stał ktoś wysoki jak drzewo.'],
    ['worek', 0.3, 'Na plecach miał worek. A w worku coś grzechotało.'],
    ['worek', 2.4, '[whispering] Kości.'],
    ['cicho', 0.3, 'Zniknął. Gwizd zrobił się cichy. Daleki.'],
    ['obok', 0.3, '[whispering] Czyli… był tuż obok mnie.'],
    ['ucieczka', 0.2, 'Biegłem do światła. A on robił jeden krok… na moje trzy.'],
    ['dom', 0.3, 'Wujek sypnął ostrą papryką w okno. Pies szczekał jak oszalały.'],
    ['liczy', 0.3, 'Pod palmą usiadł i zaczął liczyć kości. Jeden. Dwa. Trzy.'],
    ['zwrot', 0.2, 'O trzeciej przestał liczyć. I usłyszałem gwizd. Bardzo cichy.'],
    ['zwrot', 2.6, '[whispering] Teraz… liczę ciebie.', 'on'],
    ['epilog', 0.3, '[whispering] Mówi się, że na równinach wciąż słychać gwizd. Jeśli brzmi blisko, możesz spać. Jeśli ledwo go słychać… już stoi za tobą.'],
    ['end', 0.4, '[whispering] Do… re… mi…', 'on'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('droga'), T('hamak'), T('odpowiedz'), T('sylwetka'), T('obok'), T('ucieczka'), T('dom'), T('zwrot'), T('ciemnosc'), END],
                       [-22, -32, -26, -18, -12, -8, -7, -16, -6, -40, -40]),
           'drone': ([0, T('odpowiedz'), T('sylwetka'), T('obok'), T('dom'), T('zwrot'), T('end')], [-40, -22, -10, -6, -26, -8, -30]),
           'llanos': ([0, T('droga'), T('hamak'), T('obok'), T('ucieczka'), T('dom'), T('zwrot'), T('ciemnosc'), END], [-90, -24, -20, -24, -28, -34, -40, -90, -90])},
    heartbeat=([0, T('latarka'), T('sylwetka'), T('obok'), T('dom'), T('zwrot', 1), T('ciemnosc'), END], [-90, -16, -8, -5, -90, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'kubaOk', 'regula')]
EXTRA += [(T('karta', 1.6), 'silbon_daleko', -14), (T('hamak', 1.2), 'gwizd_kuba', -10), (T('odpowiedz', 1.0), 'silbon_gwizd', -6),
          (T('psy', .2), 'pies', -8), (T('psy', 2.6), 'skowyt', -14), (T('sylwetka', 1.4), 'hit_low', 0), (T('sylwetka', 1.4), 'sting', -4),
          (T('worek', 1.2), 'kosci', -6), (T('worek', 2.0), 'sting', -6), (T('cicho', 1.4), 'silbon_daleko', -16), (T('obok', 1.6), 'hit_low', 0), (T('obok', 1.6), 'sting', -2),
          (T('dom', .4), 'pies', -10), (T('liczy', 1.3), 'kosci', -14), (T('zwrot', .6), 'silbon_daleko', -22), (T('zwrot', 1.0), 'riser', -5),
          (T('zwrot', 2.4), 'hit_low', 0), (T('zwrot', 2.4), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3), (T('end', .2), 'silbon_gwizd', -16)]
