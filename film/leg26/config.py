"""LEGENDY GROZY · GRYGLICKI — Tarchomin nocą: bloki nad Wisłą, krzaki przy wale, klatka, mieszkanie babci. Złoczyńca: Gryglicki (udaje głosy)."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'kuba2': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'babcia2': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'kuba2': 'highpass=f=200,lowpass=f=3200,aecho=0.6:0.5:40:0.3',
           'babcia2': 'highpass=f=150,lowpass=f=3500,aecho=0.7:0.6:80|160:0.4|0.25',
           'on': 'asetrate=48000*0.88,aresample=48000,atempo=1.08,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'on': 2.2}
TEMPO = {'lektor': 1.08, 'babcia': 1.03}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.4), ('babcia', 4.4, 9.0), ('kuba0', 9.0, 11.6), ('nagrywa', 11.6, 15.4), ('ekran', 15.4, 19.0), ('glos', 19.0, 22.6),
          ('okno', 22.6, 26.4), ('krzaki', 26.4, 29.6), ('ucieczka', 29.6, 33.0), ('klatka', 33.0, 36.4), ('dom', 36.4, 40.0), ('komentarz', 40.0, 43.8),
          ('klatki', 43.8, 47.6), ('twarz', 47.6, 50.6), ('noc', 50.6, 53.8), ('puk', 53.8, 57.8), ('idzie', 57.8, 61.0), ('krzyk', 61.0, 63.8),
          ('patrzy', 63.8, 67.2), ('zzadrzwi', 67.2, 70.8), ('cofa', 70.8, 74.4), ('ciemnosc', 74.4, 76.8), ('epilog', 76.8, 82.0), ('end', 82.0, 87.0)]
SEG = [
    ['karta', 0.15, '[tense] To jest Gryglicki.'],
    ['karta', 2.2, '[whispering] Mówi się, że nocą chodzi po Tarchominie. I mówi głosami ludzi, których znasz.'],
    ['babcia', 0.15, '[serious] Kuba, jak po zmroku ktoś zawoła cię z ciemności moim głosem, nie odpowiadaj.', 'babcia'],
    ['kuba0', 0.15, '[laughing] Babciu, to tylko trend z TikToka.', 'kuba'],
    ['nagrywa', 0.15, '[tense] Wieczorem poszedłem nad Wisłę nagrać film. Szukam Gryglickiego.'],
    ['ekran', 0.15, 'Nagrywałem selfie. Za mną nikogo nie było.'],
    ['glos', 0.4, '[calm] Kubuś, chodź tu. Mam coś dla ciebie.', 'babcia2'],
    ['okno', 0.15, '[tense] Ale babcia stała w oknie. Na jedenastym piętrze.'],
    ['ucieczka', 0.15, '[urgent] Uciekłem do klatki.'],
    ['klatka', 0.15, '[whispering] Światło na klatce zgasło. Ktoś szedł za mną po schodach.'],
    ['dom', 0.15, '[tense] Babcia zamknęła drzwi na łańcuch.'],
    ['komentarz', 0.15, '[whispering] Pod moim filmem był jeden komentarz. Z konta, które nie istnieje.'],
    ['klatki', 0.15, '[tense] Przewinąłem nagranie. Klatka po klatce.'],
    ['noc', 0.15, '[whispering] O drugiej w nocy ktoś zapukał.'],
    ['puk', 0.6, '[pleading] Babciu, otwórz. To ja, Kuba. Zgubiłem klucze.', 'kuba2'],
    ['idzie', 0.15, '[tense] Babcia wstała i poszła do drzwi.'],
    ['krzyk', 0.15, '[shouting, scared] Babciu, nie! Ja jestem tutaj!', 'kuba'],
    ['patrzy', 0.15, '[tense] Babcia spojrzała na mnie. Potem na drzwi.'],
    ['zzadrzwi', 0.3, '[crying] Babciu, to on jest Gryglickim. Nie wierz mu.', 'kuba2'],
    ['cofa', 0.15, '[whispering] Babcia powoli się ode mnie odsunęła. I sięgnęła do łańcucha.'],
    ['epilog', 0.15, 'Mówi się, że Gryglicki wciąż chodzi po Tarchominie. Mówi głosami tych, których kochasz. I czeka, aż ktoś mu otworzy.'],
    ['end', 0.15, '[whispering, eerie] Który z nas jest prawdziwy?', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 86.99], [-34, -34]),
    loops={'groza': ([0, .2, 11.6, 19.0, 26.4, 36.4, 43.8, 50.6, 63.8, 74.4, 86.99], [-60, -10, -24, -14, -8, -18, -8, -6, -3, -16, -40]),
           'tension': ([0, 11.6, 19.0, 29.6, 40.0, 53.8, 67.2, 74.4, 86.99], [-18, -26, -14, -8, -14, -6, -3, -24, -40]),
           'drone': ([0, 11.6, 26.4, 47.6, 61.0, 74.4, 82.0], [-40, -26, -10, -6, -4, -26, -30]),
           'wind': ([0, 11.6, 29.6, 33.0, 86.99], [-40, -16, -16, -50, -60]),
           'roomtone': ([0, 86.99], [-36, -36])},
    heartbeat=([0, 26.4, 36.4, 53.8, 74.4, 86.99], [-90, -10, -90, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'notif': [('notif', -8)], 'rustle': [('scrape', -8)], 'run': [('run', -6)], 'steps': [('stairs', -4)], 'chain': [('chain', -4)], 'knock': [('knock', -3)], 'lock': [('doorlock', -4)], 'off': [('poweroff', -6)], 'whoosh': [('whoosh', -6)], 'tap': [('tap', -8)]}
EXTRA = [(0.1, 'hit_low', -4), (4.4, 'hit_low', -9), (11.6, 'hit_low', -6), (19.0, 'hit_low', -3), (22.6, 'hit_low', -1), (26.45, 'hit_low', 0), (26.45, 'sting', -3), (33.0, 'hit_low', -3), (36.4, 'hit_low', -4), (40.0, 'hit_low', -3), (46.0, 'riser', -7), (47.65, 'hit_low', 0), (47.65, 'sting', -2), (50.6, 'hit_low', -3), (53.8, 'hit_low', -2), (61.0, 'hit_low', 0), (63.8, 'hit_low', -3), (67.2, 'hit_low', -2), (71.6, 'riser', -5), (74.45, 'hit_low', 0), (74.45, 'sting', 0), (82.0, 'hit_low', -2)]
