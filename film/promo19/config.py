"""Story: sklep protokolocaleni.online – Warsztat Grozy (99,99 zł): jak robimy legendy grozy, plik od razu po płatności, link w bio."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'}
TEMPO = {'lektor': 1.05}
PREVIEW_NO_VOICE = False
TARGET = None   # story, nie odcinek
SQUEEZE = 0.85
SCENES = [('hak', 0, 3.6), ('warsztat', 3.6, 9.2), ('cta', 9.2, 13.6)]
SEG = [
    ['hak', 0.2, '[storytelling, tense] Chcesz robić takie legendy grozy jak my?'],
    ['warsztat', 0.3, '[storytelling] Warsztat Grozy. Poradnik krok po kroku, rozbiórka odcinka, dźwięki grozy i nasz silnik animacji.'],
    ['cta', 0.3, '[storytelling] Plik dostajesz od razu po płatności. Link w bio.'],
]
SKIP = ['tik']
AUDIO = dict(bed=([0, 13.59], [-30, -30]),
             loops={'tension': ([0, 3.6, 13.59], [-24, -30, -30]), 'drone': ([0, 9.2, 13.59], [-30, -28, -34]), 'roomtone': ([0, 13.59], [-40, -40])})
REALMAP = {'stab': [('boom', -6)], 'notif': [('notif', -9)], 'whoosh': [('whoosh', -16)], 'tap': [('tap', -8)]}
EXTRA = [(0.1, 'hit_low', -5), (3.6, 'hit_low', -6), (9.2, 'hit_low', -5)]
