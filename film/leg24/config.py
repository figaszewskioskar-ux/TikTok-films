"""LEGENDY GROZY · LIST DO MIKOŁAJA — zimowe osiedle, stara skrzynka przy lesie, świąteczny pokój Kuby. Złoczyńca: Ten, który odpisuje."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'on': 'asetrate=48000*0.82,aresample=48000,atempo=1.12,highpass=f=90,aecho=0.7:0.6:70|160:0.5|0.35'}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.4), ('mama', 4.4, 8.8), ('kuba0', 8.8, 11.2), ('pisze', 11.2, 14.8), ('skrzynka', 14.8, 18.6), ('koperta', 18.6, 22.0), ('odpis', 22.0, 26.6), ('kuba1', 26.6, 29.4), ('szron', 29.4, 33.0), ('telefon', 33.0, 36.4), ('noc', 36.4, 40.0), ('latarnia', 40.0, 43.6), ('twarz', 43.6, 46.6), ('okno', 46.6, 50.2), ('prezent', 50.2, 54.0), ('zdjecie', 54.0, 57.6), ('ostatni', 57.6, 61.6), ('puk', 61.6, 65.2), ('klamka', 65.2, 68.6), ('drzwi', 68.6, 72.4), ('ciemnosc', 72.4, 74.8), ('epilog', 74.8, 80.0), ('end', 80.0, 85.0)]
SEG = [
    ['karta', 0.15, '[storytelling, tense, slow] To jest Ten, który odpisuje.'],
    ['karta', 2.4, '[whispering] Mówi się, że czyta listy do Mikołaja… zanim Mikołaj je dostanie.'],
    ['mama', 0.15, '[woman, serious, warning] Kuba, list wyślemy razem pocztą. Tylko nie wrzucaj go do tej starej skrzynki przy lesie.', 'mama'],
    ['kuba0', 0.15, '[boy, laughing] Mamo, to tylko skrzynka.', 'kuba'],
    ['pisze', 0.15, '[storytelling] Napisałem: chcę nowy telefon. Obiecuję, że będę grzeczny.'],
    ['skrzynka', 0.15, '[storytelling, tense] I wrzuciłem list do starej skrzynki przy lesie.'],
    ['koperta', 0.15, '[storytelling, tense] Następnego dnia na wycieraczce leżała koperta. Bez znaczka. Z czerwoną pieczęcią.'],
    ['odpis', 0.15, '[whispering, slow] Drogi Kubo. Wiem, czego chcesz. Przyjdę po to sam. Zostaw okno otwarte.'],
    ['kuba1', 0.15, '[storytelling] Pomyślałem, że to żart kolegów.'],
    ['szron', 0.15, '[storytelling, tense, slow] Wieczorem na szybie, w szronie, ktoś wypisał długimi palcami jedno słowo.'],
    ['telefon', 0.15, '[storytelling, tense] A potem przyszła wiadomość od nieznanego numeru: Widzę cię, Kuba.'],
    ['noc', 0.15, '[whispering] W noc przed Mikołajkami obudziły mnie dzwoneczki.'],
    ['latarnia', 0.15, '[storytelling, tense, slow] Pod latarnią stał ktoś bardzo wysoki. W czerwonym płaszczu. Z workiem, który się ruszał.'],
    ['okno', 0.15, '[storytelling, tense] Okno zamknąłem wieczorem na klucz. Teraz było otwarte.'],
    ['prezent', 0.15, '[storytelling] Przy łóżku stało pudełko z kokardą.'],
    ['zdjecie', 0.15, '[whispering, slow] W środku był nowy telefon. A w galerii jedno zdjęcie. Ja, śpiący. Zrobione z mojego pokoju… przed chwilą.'],
    ['ostatni', 0.15, '[whispering, eerie] Prezent dostałeś. Teraz ja wezmę swój.', 'on'],
    ['puk', 0.15, '[storytelling, tense] Ktoś zapukał do drzwi mojego pokoju. Trzy razy.'],
    ['klamka', 0.15, '[whispering] Klamka powoli poszła w dół.'],
    ['drzwi', 0.4, '[whispering, eerie] Byłeś grzeczny, Kuba?', 'on'],
    ['epilog', 0.15, '[storytelling] Mówi się, że on zawsze odpisuje. I zawsze przychodzi po swoją zapłatę. Nocą przed Mikołajkami.'],
    ['end', 0.15, '[whispering, eerie] Napisałeś już list?', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 84.99], [-34, -34]),
    loops={'groza': ([0, .2, 11.2, 18.6, 29.4, 40.0, 54.0, 61.6, 72.4, 84.99], [-60, -10, -28, -18, -10, -5, -6, -3, -16, -40]),
           'tension': ([0, 11.2, 22.0, 33.0, 43.6, 61.6, 72.4, 84.99], [-18, -32, -16, -10, -6, -3, -24, -40]),
           'drone': ([0, 22.0, 36.4, 50.2, 61.6, 72.4, 80.0], [-40, -22, -10, -6, -4, -26, -30]),
           'wind': ([0, 14.8, 18.6, 40.0, 46.6, 50.2, 84.99], [-34, -22, -50, -20, -14, -50, -60]),
           'roomtone': ([0, 84.99], [-36, -36])},
    heartbeat=([0, 36.4, 54.0, 61.6, 72.4, 84.99], [-90, -12, -6, -3, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'paper': [('paper', -6)], 'notif': [('notif', -8)], 'bells': [('keys', -6)], 'wind': [('wind', -4)], 'knock': [('knock', -3)], 'handle': [('handle', -4)], 'creak': [('creak', -4)]}
EXTRA = [(0.1, 'hit_low', -4), (4.4, 'hit_low', -9), (18.6, 'hit_low', -4), (22.0, 'hit_low', -6), (29.4, 'hit_low', -2), (33.6, 'hit_low', -3), (40.0, 'hit_low', -2), (43.65, 'hit_low', 0), (43.65, 'sting', -3), (50.2, 'hit_low', -3), (54.6, 'hit_low', -1), (57.6, 'riser', -6), (61.6, 'hit_low', 0), (61.6, 'sting', -4), (68.6, 'riser', -5), (71.2, 'hit_low', 0), (71.2, 'sting', 0), (72.45, 'hit_low', 0), (80.0, 'hit_low', -2)]
