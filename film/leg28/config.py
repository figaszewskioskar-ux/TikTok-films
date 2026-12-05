"""LEGENDY GROZY · KRAMPUS — chata babci pod Tatrami, noc przed Mikołajkami: izba z piecem kaflowym, poddasze, sień, wioska z kapliczką. Złoczyńca: Krampus (własny wygląd)."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3),
          'falsz': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'falsz': 'asetrate=48000*0.94,aresample=48000,atempo=1.04,lowpass=f=2600,highpass=f=200,aecho=0.6:0.5:90:0.3',
           'on': 'asetrate=48000*0.86,aresample=48000,atempo=1.1,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'on': 2.3, 'falsz': 1.4}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.6), ('babcia', 4.6, 9.4), ('kuba0', 9.4, 12.0), ('wioska', 12.0, 16.0), ('poddasze', 16.0, 20.2), ('dzwonki', 20.2, 23.8),
          ('las', 23.8, 27.4), ('kapliczka', 27.4, 30.8), ('schody', 30.8, 34.0), ('sien', 34.0, 37.6), ('glos', 37.6, 42.4), ('split', 42.4, 46.0),
          ('szybka', 46.0, 50.0), ('klamka', 50.0, 52.8), ('ucieczka', 52.8, 56.0), ('dach', 56.0, 59.4), ('okno', 59.4, 64.2), ('szept', 64.2, 67.4),
          ('cisza', 67.4, 70.0), ('rano', 70.0, 72.8), ('babcia2', 72.8, 76.0), ('slady', 76.0, 81.4), ('but', 81.4, 85.6), ('zwrot', 85.6, 91.2),
          ('ciemnosc', 91.2, 93.6), ('epilog', 93.6, 99.6), ('end', 99.6, 104.6)]
SEG = [
    ['karta', 0.15, '[tense] To jest Krampus.'],
    ['karta', 1.6, '[whispering] Mówi się, że w noc przed Mikołajkami chodzi od domu do domu. I zabiera niegrzeczne dzieci.'],
    ['babcia', 0.15, 'Kuba, jak w nocy usłyszysz dzwonki, nie wyglądaj przez okno. I nikomu nie otwieraj.', 'babcia'],
    ['kuba0', 0.15, '[laughing] Babciu, to bajka dla małych dzieci.', 'kuba'],
    ['wioska', 0.15, 'Na Mikołajki pojechałem do babci. Do małej wioski pod Tatrami.'],
    ['poddasze', 0.15, '[whispering] W nocy nie mogłem zasnąć. Buty zostawiłem na parapecie. Na prezent.'],
    ['dzwonki', 0.15, '[tense] Wtedy usłyszałem dzwonki. Daleko. Od strony lasu.'],
    ['las', 0.15, '[tense, slow] Na skraju lasu coś stało. Wysokie. Z rogami.'],
    ['kapliczka', 0.15, '[whispering] Mrugnąłem. I było już przy kapliczce. Bliżej.'],
    ['schody', 0.15, '[tense] Na dole ktoś zapukał. Trzy razy.'],
    ['sien', 0.15, '[whispering] Zszedłem do sieni. Babcia mówiła, żeby nie otwierać.'],
    ['glos', 0.3, 'Kuba, otwórz. To ja, babcia. Zamknęłam się na dworze.', 'falsz'],
    ['split', 0.15, '[whispering] Ale babcia spała na górze. Słyszałem, jak chrapie.'],
    ['szybka', 0.15, '[tense, slow] Przez szybkę zobaczyłem worek. Wielki. I coś się w nim ruszało.'],
    ['klamka', 0.15, '[whispering] Klamka zaczęła się powoli ruszać.'],
    ['ucieczka', 0.15, '[urgent] Uciekłem na górę i schowałem się pod pierzyną.'],
    ['dach', 0.15, '[whispering] Dzwonki były teraz nad moją głową. Na dachu.'],
    ['okno', 0.15, '[tense, slow] Spojrzałem w okno. Z dachu, do góry nogami, patrzyła na mnie twarz z rogami.'],
    ['szept', 0.5, '[whispering, eerie] Byłeś niegrzeczny, Kuba.', 'on'],
    ['cisza', 0.15, '[whispering] Nie ruszałem się do rana.'],
    ['rano', 0.15, 'Rano babcia smażyła racuchy.'],
    ['babcia2', 0.15, 'Kuba, czemu w nocy otworzyłeś drzwi?', 'babcia'],
    ['slady', 0.15, '[tense, slow] W sieni leżał śnieg. A po schodach, prosto do mojego pokoju, szły ślady kopyt.'],
    ['but', 0.15, '[whispering] W moim bucie nie było prezentu. Była rózga. I mały, czarny dzwonek.'],
    ['zwrot', 0.3, '[whispering, tense] Dzwonek zadzwonił sam. A spod mojego łóżka… odpowiedział drugi.'],
    ['epilog', 0.15, 'Mówi się, że Krampus nie odchodzi po Mikołajkach. Zostawia dzwonek niegrzecznym dzieciom. A gdy zadzwoni sam… jest już w domu.'],
    ['end', 0.3, '[whispering, eerie] Słyszysz dzwonki?', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 104.6], [-34, -34]),
    loops={'groza': ([0, .2, 12.0, 20.2, 34.0, 46.0, 56.0, 67.4, 70.0, 81.4, 91.2, 104.6], [-60, -10, -26, -14, -10, -6, -4, -20, -30, -8, -16, -40]),
           'tension': ([0, 12.0, 20.2, 37.6, 50.0, 59.4, 67.4, 70.0, 85.6, 91.2, 104.6], [-18, -26, -14, -10, -6, -4, -10, -26, -5, -24, -40]),
           'drone': ([0, 16.0, 34.0, 50.0, 59.4, 70.0, 85.6, 99.6], [-40, -24, -12, -6, -4, -30, -6, -30]),
           'wind': ([0, 12.0, 16.0, 70.0, 76.0, 81.4, 104.6], [-40, -16, -30, -40, -18, -40, -60]),
           'roomtone': ([0, 104.6], [-34, -34])},
    heartbeat=([0, 46.0, 52.8, 59.4, 70.0, 85.6, 91.2, 104.6], [-90, -12, -6, -4, -90, -8, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)], 'stepsup': [('stairsup', -5)],
           'bells': [('bells', -5)], 'bellsq': [('bells', -19)], 'bell': [('bell1', -3)], 'bell2': [('bell1', -7)], 'chain': [('chain', -5)], 'knock': [('knock', -2)], 'handle': [('handle', -4)],
           'ceiling': [('ceiling', -4)], 'creak': [('creak', -5)], 'wind': [('wind', -8)]}
EXTRA = [(0.1, 'hit_low', -4), (4.6, 'hit_low', -9), (12.0, 'hit_low', -6), (20.2, 'hit_low', -3), (23.8, 'hit_low', -2), (28.3, 'hit_low', 0), (28.3, 'sting', -4),
         (30.8, 'hit_low', -5), (34.0, 'hit_low', -3), (37.6, 'hit_low', -2), (42.4, 'hit_low', -3), (46.0, 'hit_low', -1), (50.0, 'hit_low', -2), (56.0, 'hit_low', -3),
         (59.4, 'hit_low', -2), (61.2, 'hit_low', 0), (61.2, 'sting', -3), (64.7, 'hit_low', 0), (67.4, 'hit_low', -4), (72.8, 'hit_low', -6), (76.0, 'hit_low', -2),
         (81.4, 'hit_low', -3), (86.5, 'riser', -5), (90.5, 'hit_low', 0), (90.5, 'sting', 0), (91.25, 'hit_low', 0), (99.6, 'hit_low', -2)]
