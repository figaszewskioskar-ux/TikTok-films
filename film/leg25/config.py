"""LEGENDY GROZY · BIAŁY BUS — szkoła zimą po treningu, garaże, blok Kuby, klatka i przedpokój. Złoczyńca: kierowca białego busa."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'on': 'asetrate=48000*0.82,aresample=48000,atempo=1.12,highpass=f=90,aecho=0.7:0.6:70|160:0.5|0.35'}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = True
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.4), ('mama', 4.4, 9.0), ('kuba0', 9.0, 11.6), ('okno1', 11.6, 15.2), ('szkola', 15.2, 18.6), ('przystanek', 18.6, 22.4),
          ('plakat', 22.4, 25.8), ('podjezdza', 25.8, 29.4), ('kabina', 29.4, 33.6), ('haslo', 33.6, 36.4), ('cisza', 36.4, 39.8), ('pomocy', 39.8, 43.2),
          ('dom', 43.2, 46.6), ('tel', 46.6, 50.6), ('puk', 50.6, 54.4), ('haslo2', 54.4, 57.2), ('szept', 57.2, 60.8), ('sms', 60.8, 64.6),
          ('wizjer', 64.6, 68.0), ('podoknem', 68.0, 73.0), ('klamka', 73.0, 76.0), ('ciemnosc', 76.0, 78.4), ('epilog', 78.4, 83.6), ('end', 83.6, 88.6)]
SEG = [
    ['karta', 0.15, '[storytelling, tense, slow] To jest Biały Bus.'],
    ['karta', 2.2, '[whispering] Mówi się, że zimą krąży pod szkołami. Bez szyb. Bez tablic.'],
    ['mama', 0.15, '[woman, serious, warning] Kuba, jak ktoś obcy powie, że to ja go przysłałam, zapytaj o nasze hasło.', 'mama'],
    ['kuba0', 0.15, '[boy, whispering] Wiem, mamo. Rudy kot.', 'kuba'],
    ['okno1', 0.15, '[whispering, slow] Nie wiedzieliśmy, że ktoś słucha.'],
    ['szkola', 0.15, '[storytelling] Następnego dnia trening skończył się po zmroku.'],
    ['przystanek', 0.15, '[storytelling, tense] Autobus odjechał mi sprzed nosa. Następny za czterdzieści minut.'],
    ['plakat', 0.15, '[storytelling, tense, slow] Na wiacie wisiał plakat. Zaginęła dziewczynka. Spod mojej szkoły.'],
    ['podjezdza', 0.15, '[storytelling, tense] Wtedy pod przystanek podjechał biały bus.'],
    ['kabina', 0.6, '[whispering, eerie] Kuba? Mama prosiła, żebym cię odebrał. Wsiadaj.', 'on'],
    ['haslo', 0.15, '[boy, scared] Jakie jest nasze hasło?', 'kuba'],
    ['cisza', 0.15, '[whispering] Uśmiechnął się. Zamknął szybę. I odjechał.'],
    ['pomocy', 0.15, '[storytelling, tense, slow] Na tylnych drzwiach ktoś napisał palcem: pomocy.'],
    ['dom', 0.15, '[storytelling, urgent] Pobiegłem do domu. Mamy jeszcze nie było.'],
    ['tel', 0.3, '[woman, calm] Jestem w pracy do dziesiątej. Zamknij się na klucz.', 'mama'],
    ['puk', 0.15, '[storytelling, tense] O dwudziestej trzeciej ktoś zapukał.'],
    ['puk', 1.7, '[woman, calm, sweet] Kuba, to ja. Zapomniałam kluczy.', 'mama'],
    ['haslo2', 0.15, '[boy, scared] Jakie jest nasze hasło?', 'kuba'],
    ['szept', 0.6, '[whispering, eerie] Rudy kot.', 'on'],
    ['sms', 0.15, '[whispering, slow] I wtedy SMS od mamy: Nadal jestem w pracy. Nie otwieraj nikomu.'],
    ['wizjer', 0.15, '[whispering] Spojrzałem przez wizjer.'],
    ['podoknem', 0.15, '[storytelling, tense, slow] Hasło znaliśmy tylko my dwoje. I ten, kto tamtego wieczoru stał pod naszym oknem.'],
    ['klamka', 0.15, '[whispering] Klamka powoli poszła w dół.'],
    ['epilog', 0.15, '[storytelling] Mówi się, że biały bus wciąż krąży pod szkołami. I zna każde hasło.'],
    ['end', 0.15, '[whispering, eerie] Wsiadaj.', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 88.59], [-34, -34]),
    loops={'groza': ([0, .2, 11.6, 18.6, 25.8, 39.8, 50.6, 60.8, 76.0, 88.59], [-60, -10, -24, -18, -10, -8, -6, -3, -16, -40]),
           'tension': ([0, 11.6, 22.4, 29.4, 43.2, 54.4, 64.6, 76.0, 88.59], [-18, -24, -16, -10, -14, -6, -3, -24, -40]),
           'drone': ([0, 11.6, 29.4, 50.6, 64.6, 76.0, 83.6], [-40, -26, -12, -8, -4, -26, -30]),
           'wind': ([0, 15.2, 43.2, 46.6, 68.0, 73.0, 88.59], [-40, -16, -16, -50, -18, -50, -60]),
           'roomtone': ([0, 88.59], [-36, -36])},
    heartbeat=([0, 29.4, 43.2, 54.4, 76.0, 88.59], [-90, -12, -90, -4, -90, -90]),
)
REALMAP = {'handle': [('handle', -4)], 'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'notif': [('notif', -8)], 'engine': [('wind', -6)], 'slide': [('scrape', -3)], 'knock': [('knock', -3)], 'lock': [('doorlock', -4)], 'ring': [('ring', -8)], 'run': [('run', -6)], 'whoosh': [('whoosh', -6)]}
EXTRA = [(0.1, 'hit_low', -4), (4.4, 'hit_low', -9), (11.6, 'hit_low', -4), (15.2, 'hit_low', -8), (22.4, 'hit_low', -2), (25.8, 'hit_low', -3), (30.0, 'hit_low', 0), (30.0, 'sting', -4), (36.4, 'hit_low', -3), (39.8, 'hit_low', -2), (46.6, 'hit_low', -6), (50.6, 'hit_low', -2), (57.8, 'hit_low', 0), (57.8, 'sting', -4), (60.8, 'hit_low', -1), (62.6, 'riser', -6), (65.6, 'hit_low', 0), (65.6, 'sting', 0), (68.0, 'hit_low', -2), (73.0, 'riser', -5), (75.6, 'hit_low', 0), (75.6, 'sting', 0), (76.05, 'hit_low', 0), (83.6, 'hit_low', -2)]
