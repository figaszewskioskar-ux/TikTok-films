"""LEGENDY GROZY · LALECZKA CHUCKY — strych babci w starym domu, pokój Kuby w kamienicy, szafa na klucz."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'babcia': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3), 'lalka': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'lalka': 'asetrate=48000*0.86,aresample=48000,atempo=1.1,highpass=f=140,aecho=0.7:0.6:60|140:0.45|0.3'}
TEMPO = {'lektor': 1.08, 'babcia': 1.03}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.4), ('strych', 4.4, 8.4), ('pudlo', 8.4, 11.6), ('babcia', 11.6, 16.0), ('kuba0', 16.0, 18.6), ('pokoj', 18.6, 22.4), ('dobranoc', 22.4, 25.6), ('zegar2', 25.6, 28.8), ('skrzyp', 28.8, 32.4), ('krzeslo', 32.4, 36.2), ('twarz', 36.2, 39.4), ('szafa', 39.4, 43.4), ('klucz', 43.4, 46.6), ('lozko', 46.6, 49.6), ('zegar3', 49.6, 52.4), ('smiech', 52.4, 56.0), ('rysy', 56.0, 59.6), ('dzwoni', 59.6, 62.6), ('babcia2', 62.6, 66.6), ('imie', 66.6, 69.8), ('otwarta', 69.8, 73.6), ('materac', 73.6, 76.6), ('obok', 76.6, 81.0), ('ciemnosc', 81.0, 83.4), ('epilog', 83.4, 88.6), ('end', 88.6, 93.6)]
SEG = [
    ['karta', 0.15, '[storytelling, tense, slow] To jest Laleczka Chucky.'],
    ['karta', 2.4, '[whispering] Mówi się, że jest tylko lalką… dopóki na nią patrzysz.'],
    ['strych', 0.15, '[storytelling] W wakacje pomagałem babci sprzątać strych w jej starym domu.'],
    ['pudlo', 0.15, '[storytelling, tense] W kącie stało pudełko z napisem: nie otwierać. W środku leżała lalka.'],
    ['babcia', 0.15, '[old woman, serious, warning] Kuba, odłóż ją. I nigdy nie mów do niej po imieniu.', 'babcia'],
    ['kuba0', 0.15, '[boy, laughing] Babciu, to tylko zabawka.', 'kuba'],
    ['pokoj', 0.15, '[storytelling] Zabrałem ją do domu i posadziłem na półce. Twarzą do ściany. Potem odwróciłem ją przodem.'],
    ['dobranoc', 0.3, '[boy, joking, sleepy] Dobranoc, Chucky.', 'kuba'],
    ['zegar2', 0.15, '[storytelling, tense] Obudziłem się o drugiej trzynaście.'],
    ['skrzyp', 0.15, '[whispering] Coś skrzypnęło. Półka była pusta.'],
    ['krzeslo', 0.15, '[storytelling, tense, slow] Lalka siedziała na krześle przy biurku. I patrzyła na mnie.'],
    ['szafa', 0.15, '[storytelling, urgent] Wrzuciłem ją do szafy.'],
    ['klucz', 0.15, '[storytelling, tense] I przekręciłem klucz.'],
    ['lozko', 0.15, '[storytelling, tense] Nie mogłem zasnąć. Patrzyłem na szafę.'],
    ['zegar3', 0.15, '[whispering] Punkt trzecia.'],
    ['smiech', 0.15, '[storytelling, tense] Z szafy dobiegł cichy śmiech. A potem pukanie. Od środka.'],
    ['rysy', 0.15, '[whispering, slow] Na drzwiach pojawiły się rysy. Jak od małych paznokci. I klucz zaczął się sam kręcić.'],
    ['dzwoni', 0.15, '[storytelling, urgent] Zadzwoniłem do babci.'],
    ['babcia2', 0.15, '[old woman, scared, whispering] Kuba… powiedziałeś jej imię?', 'babcia'],
    ['imie', 0.15, '[storytelling, tense, slow] Zamarłem. Powiedziałem jej: dobranoc.'],
    ['otwarta', 0.15, '[whispering] Drzwi szafy były otwarte. A szafa… pusta.'],
    ['materac', 0.15, '[storytelling, tense, slow] Wtedy poczułem, jak materac obok mnie się ugina.'],
    ['obok', 0.6, '[whispering, eerie] Pobawimy się?', 'lalka'],
    ['epilog', 0.15, '[storytelling] Mówi się, że lalka zawsze wraca tam, gdzie ktoś wypowiedział jej imię. Na dobranoc.'],
    ['end', 0.15, '[whispering, eerie] Teraz moja kolej.', 'lalka'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 93.59], [-34, -34]),
    loops={'groza': ([0, .2, 11.6, 18.6, 25.6, 49.6, 59.6, 69.8, 81.0, 93.59], [-60, -10, -28, -22, -10, -5, -14, -4, -16, -40]),
           'tension': ([0, 11.6, 25.6, 36.2, 49.6, 69.8, 81.0, 93.59], [-18, -32, -16, -9, -6, -3, -24, -40]),
           'drone': ([0, 25.6, 36.2, 52.4, 73.6, 81.0, 88.6], [-40, -20, -10, -6, -4, -26, -30]),
           'wind': ([0, 4.4, 18.6, 93.59], [-30, -26, -60, -60]),
           'roomtone': ([0, 93.59], [-36, -36])},
    heartbeat=([0, 36.2, 52.4, 73.6, 81.0, 93.59], [-90, -12, -6, -3, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'click': [('keyturn', -4)], 'ring': [('dial', -8)], 'squeak': [('creak', -6)], 'knock': [('knock', -3)], 'tick': [('tap', -10)]}
EXTRA = [(0.1, 'hit_low', -4), (8.5, 'hit_low', -3), (32.5, 'hit_low', -1), (36.25, 'hit_low', 0), (36.25, 'sting', -3), (43.4, 'hit_low', -3), (49.6, 'hit_low', -2), (50.8, 'riser', -7), (53.8, 'hit_low', -1), (56.0, 'hit_low', 0), (56.0, 'sting', -4), (66.6, 'hit_low', -2), (70.8, 'hit_low', 0), (73.0, 'riser', -5), (77.2, 'hit_low', 0), (77.2, 'sting', 0), (81.05, 'hit_low', 0), (88.6, 'hit_low', -2), (4.4, 'hit_low', -9), (18.6, 'hit_low', -9), (59.6, 'hit_low', -9)]
