"""LEGENDY GROZY · LESZY — wieś pod lasem, zimowy las, izba dziadka. Leszy woła głosem bliskich i prowadzi w kółko."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'dz': ('pqHfZKP75CvOlQylNhV4', 'eleven_v3', V3), 'les': ('pqHfZKP75CvOlQylNhV4', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'les': 'asetrate=48000*0.9,aresample=48000,atempo=1.08,aecho=0.6:0.5:120|260:0.35|0.2'}
TEMPO = {'lektor': 1.08, 'dz': 0.98}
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
    ['karta', 0.15, '[tense] To jest Leszy.'],
    ['karta', 1.5, '[whispering] Mówi się, że mieszka w starym lesie i woła ludzi głosem ich bliskich.'],
    ['przestroga', 0.2, 'Na święta pojechałem do dziadka. Wieczorem powiedział mi coś dziwnego.'],
    ['dziadekMowi', 0.2, '[whispering] W lesie nie odpowiadaj, jak ktoś cię woła po imieniu. A jak zabłądzisz… przewróć czapkę na lewą stronę.', 'dz'],
    ['smiech', 0.3, 'Dziadku, to bajki.', 'kuba'],
    ['wyjscie', 0.2, 'Następnego dnia poszliśmy do lasu po choinkę.'],
    ['las', 0.2, 'Dziadek piłował świerk. Ja poszedłem kawałek za tropami sarny.'],
    ['sam', 0.2, '[tense] Kiedy się odwróciłem, dziadka nie było.'],
    ['wola', 0.8, '[shouting] Kuba, tutaj!', 'les'],
    ['wola', 2.6, 'Dziadku! Idę!', 'kuba'],
    ['idzie', 0.2, '[tense] Poszedłem za głosem. Między drzewami stał ktoś w jego kurtce.'],
    ['slady', 0.2, '[whispering, tense] Po kwadransie zobaczyłem ślady na śniegu. Moje własne.'],
    ['kolo', 0.2, '[whispering] Chodziłem w kółko.'],
    ['drzewa', 0.4, '[whispering, eerie] Kuba… Kuba… Kuba…', 'les'],
    ['oczy', 0.2, '[whispering, tense] Głos dochodził ze wszystkich stron. A między świerkami coś na mnie patrzyło.'],
    ['czapka', 0.2, '[urgent] Przypomniałem sobie dziadka. Przewróciłem czapkę na lewą stronę.'],
    ['cisza', 0.2, '[whispering] I wszystko ucichło.'],
    ['sciezka', 0.2, 'Kilka kroków dalej była ścieżka. I prawdziwy dziadek, z latarką.'],
    ['nieWolal', 0.3, '[whispering] Kuba… ja nigdzie cię nie wołałem.', 'dz'],
    ['noc', 0.2, '[whispering, tense] Tej nocy obudziłem się o trzeciej siedem.'],
    ['glos', 0.6, '[whispering, eerie] Kuba… wyjdź na chwilę.', 'les'],
    ['chrapie', 0.2, '[whispering] To był głos dziadka. Ale dziadek chrapał w pokoju obok.'],
    ['slady2', 0.2, '[whispering, tense] Pod oknem były ślady. Ale to nie były buty.'],
    ['epilog', 0.15, 'Mówi się, że Leszy woła głosem kogoś, kogo kochasz. Kto mu odpowie, ten chodzi w kółko aż do zmroku… i już nie wraca z lasu.'],
    ['end', 0.6, '[whispering, eerie] Kuba… nie odpowiadaj.', 'les'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('przestroga'), T('sam'), T('slady'), T('drzewa'), T('oczy'), T('cisza'), T('sciezka'), T('noc'), T('glos'), T('zwrot', 3), T('ciemnosc'), END],
                       [-18, -26, -14, -10, -8, -6, -30, -24, -12, -8, -5, -24, -40]),
           'drone': ([0, T('sam'), T('drzewa'), T('oczy'), T('cisza'), T('noc'), T('zwrot'), T('end')], [-40, -18, -10, -6, -30, -12, -5, -30]),
           'wind': ([0, T('wyjscie'), T('las'), T('cisza'), T('sciezka'), T('noc'), T('glos'), T('ciemnosc'), END], [-40, -24, -14, -40, -20, -40, -16, -60, -60]),
           'roomtone': ([0, END], [-34, -34])},
    heartbeat=([0, T('sam'), T('slady'), T('oczy'), T('cisza'), T('noc'), T('glos'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -4, -90, -12, -6, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'wind': [('wind', -8)],
           'click': [('tap', -6)], 'knock': [('door_lock', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end')]
EXTRA += [(T('wola', .8), 'sting', -6), (T('slady', 1.6), 'hit_low', 0), (T('oczy', 3.2), 'sting', -4), (T('nieWolal', 1.0), 'hit_low', -2), (T('glos', .6), 'sting', -5),
          (T('zwrot', .2), 'riser', -5), (T('zwrot', 4.2), 'hit_low', 0), (T('zwrot', 4.2), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
