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
SCENES = [('karta', 0, 4.4), ('mama', 4.4, 8.8), ('kuba0', 8.8, 11.2), ('trening', 11.2, 14.8), ('bus', 14.8, 18.8), ('pomocy', 18.8, 22.2),
          ('grupa', 22.2, 25.8), ('idzie', 25.8, 29.4), ('szybciej', 29.4, 32.4), ('staje', 32.4, 36.6), ('kierowca', 36.6, 40.0), ('haslo', 40.0, 42.8),
          ('cisza', 42.8, 45.8), ('ucieczka', 45.8, 49.4), ('zamek', 49.4, 52.4), ('okno', 52.4, 56.0), ('sms', 56.0, 59.6), ('puk', 59.6, 63.2),
          ('mamatel', 63.2, 67.4), ('wizjer', 67.4, 70.6), ('oko', 70.6, 73.8), ('ciemnosc', 73.8, 76.2), ('epilog', 76.2, 81.4), ('end', 81.4, 86.4)]
SEG = [
    ['karta', 0.15, '[storytelling, tense, slow] To jest Biały Bus.'],
    ['karta', 2.2, '[whispering] Mówi się, że krąży pod szkołami. Bez szyb. Bez tablic.'],
    ['mama', 0.15, '[woman, serious, warning] Kuba, po treningu wracasz z chłopakami, nie sam. I omijaj biały bus bez szyb.', 'mama'],
    ['kuba0', 0.15, '[boy, laughing] Mamo, to fejk z Facebooka.', 'kuba'],
    ['trening', 0.15, '[storytelling] Po treningu wszystkich odebrali rodzice. Do domu wracałem sam.'],
    ['bus', 0.15, '[storytelling, tense] Pod szkołą stał biały bus. Bez szyb. Silnik był włączony.'],
    ['pomocy', 0.15, '[storytelling, tense, slow] Na brudnych tylnych drzwiach ktoś napisał palcem: pomocy.'],
    ['grupa', 0.15, '[storytelling, tense] Wtedy na grupie klasowej: Olek nie wrócił z treningu.'],
    ['idzie', 0.15, '[whispering] Ruszyłem. Bus też ruszył. Powoli. Za mną.'],
    ['szybciej', 0.15, '[storytelling, urgent] Przyspieszyłem. On też.'],
    ['staje', 0.15, '[storytelling, tense, slow] Bus stanął obok. Boczne drzwi się odsunęły. W środku leżał plecak Olka.'],
    ['kierowca', 0.15, '[whispering, eerie] Kuba? Mama prosiła, żebym cię odebrał.', 'on'],
    ['haslo', 0.15, '[boy, scared] To jakie jest nasze hasło?', 'kuba'],
    ['cisza', 0.15, '[whispering] Uśmiechnął się. I nic nie powiedział.'],
    ['ucieczka', 0.15, '[storytelling, urgent] Uciekłem. Do klatki. Na trzecie piętro.'],
    ['zamek', 0.15, '[storytelling, tense] Zamknąłem drzwi na oba zamki.'],
    ['okno', 0.15, '[storytelling, tense, slow] Bus stał pod moim blokiem. Bez świateł.'],
    ['sms', 0.15, '[whispering, slow] SMS od Olka: Tu jest ciemno. On mówi, że jesteś następny.'],
    ['puk', 0.9, '[woman, calm, sweet] Kuba, otwórz. To ja, mama.', 'mama'],
    ['mamatel', 0.15, '[storytelling, tense] W tej samej chwili zadzwoniła mama.'],
    ['mamatel', 1.9, '[woman, worried] Kuba? Jestem jeszcze w pracy. Co się dzieje?', 'mama'],
    ['wizjer', 0.15, '[whispering] Spojrzałem przez wizjer. Na korytarzu nikogo nie było.'],
    ['oko', 0.5, '[whispering, eerie] Jakie jest hasło, Kuba?', 'on'],
    ['epilog', 0.15, '[storytelling] Mówi się, że biały bus wciąż krąży pod szkołami. I zawsze zna twoje imię.'],
    ['end', 0.15, '[whispering, eerie] Wsiadaj.', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 86.39], [-34, -34]),
    loops={'groza': ([0, .2, 11.2, 18.8, 29.4, 42.8, 56.0, 63.2, 73.8, 86.39], [-60, -10, -28, -18, -10, -6, -6, -3, -16, -40]),
           'tension': ([0, 11.2, 22.2, 32.4, 45.8, 59.6, 73.8, 86.39], [-18, -32, -16, -10, -7, -3, -24, -40]),
           'drone': ([0, 22.2, 36.6, 52.4, 63.2, 73.8, 81.4], [-40, -22, -10, -6, -4, -26, -30]),
           'wind': ([0, 11.2, 29.4, 45.8, 49.4, 52.4, 56.0, 86.39], [-34, -18, -16, -16, -50, -26, -50, -60]),
           'roomtone': ([0, 86.39], [-36, -36])},
    heartbeat=([0, 29.4, 45.8, 59.6, 73.8, 86.39], [-90, -10, -8, -3, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'notif': [('notif', -8)], 'engine': [('wind', -6)], 'slide': [('scrape', -3)], 'knock': [('knock', -3)], 'lock': [('doorlock', -4)], 'ring': [('ring', -8)], 'run': [('run', -6)], 'whoosh': [('whoosh', -6)]}
EXTRA = [(0.1, 'hit_low', -4), (4.4, 'hit_low', -9), (14.8, 'hit_low', -3), (18.8, 'hit_low', -2), (22.2, 'hit_low', -4), (29.4, 'hit_low', -3), (32.6, 'hit_low', -1), (36.65, 'hit_low', 0), (36.65, 'sting', -3), (42.8, 'hit_low', -3), (45.8, 'hit_low', -2), (52.4, 'hit_low', -3), (56.0, 'hit_low', -2), (59.7, 'hit_low', -3), (63.2, 'hit_low', -1), (67.4, 'riser', -5), (70.65, 'hit_low', 0), (70.65, 'sting', 0), (73.85, 'hit_low', 0), (81.4, 'hit_low', -2)]
