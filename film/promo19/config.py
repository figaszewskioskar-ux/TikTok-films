"""Story: sklep protokolocaleni.online – Warsztat Grozy (99,99 zł): jak robimy legendy grozy, plik od razu po płatności, link w bio."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'}
TEMPO = {'lektor': 1.05}
PREVIEW_NO_VOICE = True
TARGET = None   # story, nie odcinek
SQUEEZE = 0.85
SCENES = [('hak', 0, 3.6), ('wyniki', 3.6, 9.0), ('warsztat', 9.0, 14.6), ('wspolprace', 14.6, 19.0), ('cta', 19.0, 23.4)]
SEG = [
    ['hak', 0.2, '[storytelling, tense] Chcesz robić takie legendy grozy jak my?'],
    ['warsztat', 0.3, '[storytelling] Warsztat Grozy. Poradnik krok po kroku, rozbiórka odcinka, dźwięki grozy i nasz silnik animacji.'],
    ['cta', 0.3, '[storytelling] Plik dostajesz od razu po płatności. Link w bio.'],
    ['wyniki', 0.2, '[storytelling, excited] Zaczęliśmy niecały miesiąc temu. Dziś mamy ponad siedem tysięcy obserwujących, a jeden film ma prawie milion wyświetleń.'],
    ['wspolprace', 0.2, '[storytelling] Z takimi zasięgami możesz sprzedawać reklamy i współprace. W Warsztacie Grozy pokazujemy, jak robimy każdy film.'],
]
SKIP = ['tik']
AUDIO = dict(bed=([0, 23.39], [-30, -30]),
             loops={'tension': ([0, 3.6, 23.39], [-24, -30, -30]), 'drone': ([0, 9.0, 19.0, 23.39], [-30, -28, -30, -34]), 'roomtone': ([0, 23.39], [-40, -40])})
REALMAP = {'stab': [('boom', -6)], 'notif': [('notif', -9)], 'whoosh': [('whoosh', -16)], 'tap': [('tap', -8)]}
EXTRA = [(0.1, 'hit_low', -5), (3.6, 'hit_low', -6), (9.0, 'hit_low', -6), (14.6, 'hit_low', -6), (19.0, 'hit_low', -5)]
