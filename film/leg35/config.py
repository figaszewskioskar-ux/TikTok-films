"""LEGENDY GROZY · PUSTY TALERZ — Wigilia w chacie babci: izba ze stołem, sień, podwórze w śniegu. Złoczyńca: Wędrowiec (własny wygląd)."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'wd': ('pqHfZKP75CvOlQylNhV4', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'wd': 'asetrate=48000*0.88,aresample=48000,atempo=1.1,aecho=0.6:0.5:90|210:0.3|0.18'}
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
    ['karta', 0.15, '[tense] To jest Wędrowiec.'],
    ['karta', 1.4, '[whispering] Mówi się, że w Wigilię przychodzi do każdego domu, w którym czeka na niego pusty talerz.'],
    ['wioska', 0.2, 'Wigilię zawsze spędzaliśmy u babci, w chacie pod lasem.'],
    ['stol', 0.2, 'Dwanaście potraw, sianko pod obrusem… i jeden pusty talerz.'],
    ['babcia', 0.2, 'Ten talerz jest dla zbłąkanego wędrowca. Ale pamiętaj, Kuba: po północy nikomu nie otwieraj.', 'babcia'],
    ['kubaOk', 0.3, 'Babciu, to tylko taki zwyczaj.', 'kuba'],
    ['pasterka', 0.2, 'Przed północą wszyscy poszli na Pasterkę. Ja byłem chory, więc zostałem sam.'],
    ['sam', 0.3, '[tense] Kukułka wybiła północ.'],
    ['puk', 0.4, '[whispering] I wtedy ktoś zapukał.'],
    ['okienko', 0.3, '[whispering, tense] Przez szybkę zobaczyłem starego mężczyznę w kapeluszu, z latarnią.'],
    ['okienko', 2.8, '[whispering, eerie] Dobry wieczór. Przyszedłem po swój talerz.', 'wd'],
    ['para', 0.2, '[whispering] Na mrozie z moich ust leciała para. Z jego… nic.'],
    ['slady', 0.2, '[whispering, tense] Śnieg przed drzwiami był świeży. I nie było na nim ani jednego jego śladu.'],
    ['telefon', 0.3, 'Zadzwoniłem do mamy.'],
    ['telefon', 1.4, '[urgent] Nie otwieraj! Już wracamy!', 'mama'],
    ['cisza', 0.3, '[whispering] Pukanie ucichło. A płomienie świec pochyliły się… w stronę stołu.'],
    ['krzeslo', 0.4, '[whispering, scared] Z izby dobiegł skrzyp odsuwanego krzesła.'],
    ['gosc', 0.3, '[whispering, tense] Na miejscu dla wędrowca ktoś siedział. A przecież nie otworzyłem drzwi.'],
    ['glowa', 0.8, '[whispering, eerie] Talerz to zaproszenie, Kuba.', 'wd'],
    ['powrot', 0.3, 'Gdy rodzina wróciła z Pasterki, przy stole nie było nikogo.'],
    ['mokro', 0.3, '[whispering] Tylko na talerzu zostały okruszki. A krzesło było mokre od śniegu.'],
    ['zwrot', 0.2, '[whispering, tense] O trzeciej w nocy wyjrzałem przez okno. Ślady prowadziły tylko w jedną stronę. Do domu.'],
    ['zwrot', 4.2, '[whispering, eerie] Dziękuję za kolację.', 'wd'],
    ['epilog', 0.3, '[whispering] Mówi się, że Wędrowiec przychodzi do każdego domu, gdzie czeka pusty talerz. Nie musisz mu otwierać. Talerz to zaproszenie.'],
    ['end', 0.4, '[whispering, eerie] Nakryjesz dla mnie… za rok?', 'wd'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('stol'), T('puk'), T('okienko'), T('slady'), T('cisza'), T('gosc'), T('glowa'), T('powrot'), T('zwrot'), T('ciemnosc'), END],
                       [-18, -26, -14, -10, -8, -9, -6, -5, -20, -6, -24, -40]),
           'drone': ([0, T('puk'), T('okienko'), T('gosc'), T('powrot'), T('zwrot'), T('end')], [-40, -18, -10, -6, -24, -5, -30]),
           'roomtone': ([0, END], [-32, -32])},
    heartbeat=([0, T('okienko'), T('slady'), T('gosc'), T('powrot'), T('zwrot'), T('ciemnosc'), END], [-90, -14, -8, -5, -90, -5, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'stol', 'babcia', 'kubaOk')]
EXTRA += [(T('puk', .6), 'hit_low', -2), (T('okienko', 2.8), 'sting', -6), (T('slady', 2.4), 'hit_low', 0), (T('slady', 2.4), 'sting', -5), (T('gosc', 2.4), 'hit_low', -2),
          (T('glowa', .4), 'riser', -6), (T('glowa', 2.6), 'hit_low', 0), (T('glowa', 2.6), 'sting', -2), (T('zwrot', 1.2), 'sting', -6), (T('zwrot', 2.8), 'riser', -5), (T('zwrot', 4.0), 'hit_low', 0), (T('zwrot', 4.0), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
