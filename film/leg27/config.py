"""LEGENDY GROZY · JEFF THE KILLER — nocny pociąg do Zakopanego: peron, przedział z kuszetkami, korytarz wagonu, mijane stacje, Zakopane rano. Złoczyńca: Jeff (własny wygląd)."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'on': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'on': 'asetrate=48000*0.9,aresample=48000,atempo=1.06,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22'}
VGAIN = {'on': 2.2}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = 118
SQUEEZE = 0.75
SCENES = [('karta', 0, 4.4), ('mama', 4.4, 9.0), ('kuba0', 9.0, 11.6), ('peron', 11.6, 15.2), ('przedzial', 15.2, 18.8), ('stacja1', 18.8, 22.6),
          ('stacja2', 22.6, 26.2), ('tel', 26.2, 29.6), ('szyba', 29.6, 33.4), ('korytarz', 33.4, 37.4), ('udaje', 37.4, 40.6), ('drzwi', 40.6, 44.0),
          ('rzesy', 44.0, 48.0), ('blisko', 48.0, 51.2), ('szept', 51.2, 54.4), ('cisza', 54.4, 57.6), ('rano', 57.6, 61.2), ('mama2', 61.2, 65.0),
          ('zdjecie', 65.0, 68.8), ('zakopane', 68.8, 72.6), ('okno', 72.6, 76.2), ('ciemnosc', 76.2, 78.6), ('epilog', 78.6, 83.8), ('end', 83.8, 88.8)]
SEG = [
    ['karta', 0.15, '[tense] To jest Jeff.'],
    ['karta', 2.2, '[whispering] Mówi się, że przychodzi do tych, którzy nie śpią po północy.'],
    ['mama', 0.15, 'Kuba, o północy śpisz. I nie wychodź w nocy na korytarz.', 'mama'],
    ['kuba0', 0.15, '[laughing] Mamo, w pociągu nic się nie stanie.', 'kuba'],
    ['peron', 0.15, 'Jechaliśmy nocnym pociągiem do Zakopanego.'],
    ['przedzial', 0.15, '[whispering] O drugiej wszyscy spali. Ja scrollowałem.'],
    ['stacja1', 0.15, '[tense] Za oknem mignęła pusta stacja. Na peronie ktoś stał. W białej bluzie.'],
    ['stacja2', 0.15, '[tense, slow] Dziesięć minut później… znowu on. Na następnej stacji. I machał.'],
    ['tel', 0.15, '[whispering] Przyszła wiadomość: Czemu nie śpisz, Kuba?'],
    ['szyba', 0.15, '[tense] Na zaparowanej szybie w drzwiach ktoś pisał palcem. Od strony korytarza.'],
    ['korytarz', 0.15, '[whispering] Wyjrzałem. Lampy na korytarzu gasły jedna po drugiej. Coraz bliżej.'],
    ['udaje', 0.15, '[urgent] Wskoczyłem na kuszetkę i udawałem, że śpię.'],
    ['drzwi', 0.15, '[whispering] Drzwi przedziału powoli się odsunęły.'],
    ['rzesy', 0.15, '[tense, slow] Przez rzęsy zobaczyłem kogoś w białej bluzie. Stał nad mamą. I patrzył na mnie.'],
    ['szept', 0.5, '[whispering, eerie] Idź spać.', 'on'],
    ['cisza', 0.15, '[whispering] Nie oddychałem. Aż do świtu.'],
    ['mama2', 0.15, 'Kuba, czemu w nocy wysłałeś mi zdjęcie?', 'mama'],
    ['zdjecie', 0.15, '[tense, slow] Na zdjęciu spałem. Zrobione z góry. Znad mojej kuszetki.'],
    ['zakopane', 0.15, 'W Zakopanem wysiedliśmy z pociągu.'],
    ['okno', 0.15, '[whispering] A w oknie naszego przedziału ktoś do mnie machał.'],
    ['epilog', 0.15, 'Mówi się, że Jeff jeździ nocnymi pociągami. Zagląda do przedziałów, w których ktoś nie śpi. I czeka, aż zamkniesz oczy.'],
    ['end', 0.15, '[whispering, eerie] Idź spać.', 'on'],
]
SKIP = ['tik']
AUDIO = dict(
    bed=([0, 88.79], [-34, -34]),
    loops={'groza': ([0, .2, 11.6, 18.8, 29.6, 40.6, 51.2, 57.6, 68.8, 76.2, 88.79], [-60, -10, -26, -14, -8, -5, -3, -22, -8, -16, -40]),
           'tension': ([0, 11.6, 18.8, 33.4, 44.0, 54.4, 57.6, 72.6, 76.2, 88.79], [-18, -26, -14, -8, -4, -10, -24, -4, -24, -40]),
           'drone': ([0, 15.2, 33.4, 44.0, 57.6, 72.6, 83.8], [-40, -24, -10, -5, -30, -6, -30]),
           'wind': ([0, 11.6, 15.2, 57.6, 68.8, 88.79], [-40, -18, -50, -50, -20, -60]),
           'roomtone': ([0, 88.79], [-34, -34])},
    heartbeat=([0, 37.4, 44.0, 54.4, 57.6, 88.79], [-90, -10, -4, -6, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'jolt': [('jolt', -2)], 'notif': [('notif', -8)], 'slide': [('scrape', -3)], 'tap': [('tap', -8)], 'off': [('poweroff', -6)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)]}
EXTRA = [(0.1, 'hit_low', -4), (4.4, 'hit_low', -9), (11.6, 'hit_low', -6), (18.8, 'hit_low', -3), (20.4, 'hit_low', -1), (22.6, 'hit_low', -2), (24.2, 'hit_low', 0), (24.2, 'sting', -4), (29.6, 'hit_low', -2), (33.4, 'hit_low', -2), (40.6, 'hit_low', -3), (44.05, 'hit_low', 0), (44.05, 'sting', -3), (51.7, 'hit_low', 0), (54.4, 'hit_low', -4), (61.2, 'hit_low', -6), (65.0, 'hit_low', -1), (71.2, 'riser', -5), (73.2, 'hit_low', 0), (73.2, 'sting', 0), (76.25, 'hit_low', 0), (83.8, 'hit_low', -2)]
