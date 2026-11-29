"""Story: przecena przed świętami – Warsztat Grozy 69,99 zł zamiast 99,99 zł, tylko do wtorku 1.12 23:59. Lektor Victor."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.06'}
TEMPO = {'lektor': 1.05}
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 0.85
SCENES = [('prezent', 0, 4.2), ('cena', 4.2, 8.6), ('srodek', 8.6, 13.0), ('licznik', 13.0, 16.4), ('cta', 16.4, 20.6)]
SEG = [
    ['prezent', 0.2, '[warm, storytelling, mysterious] Mam dla ciebie prezent… przed świętami.'],
    ['cena', 0.3, '[storytelling, excited] Warsztat Grozy. Zamiast dziewięćdziesięciu dziewięciu złotych… teraz tylko sześćdziesiąt dziewięć dziewięćdziesiąt dziewięć.'],
    ['srodek', 0.2, '[storytelling] Poradnik krok po kroku, nasz silnik animacji, dźwięki grozy i gotowe prompty. Wszystko, na czym robimy filmy z prawie milionem wyświetleń.'],
    ['licznik', 0.2, '[storytelling, urgent] Ale tylko do wtorku, do północy.'],
    ['cta', 0.2, '[warm, storytelling] Link w bio. Plik dostajesz od razu.'],
]
SKIP = ['tik']
AUDIO = dict(bed=([0, 20.59], [-30, -30]),
             loops={'tension': ([0, 4.2, 20.59], [-26, -34, -34]), 'drone': ([0, 13.0, 16.4, 20.59], [-34, -26, -34, -38]), 'wind': ([0, 20.59], [-32, -36]), 'roomtone': ([0, 20.59], [-42, -42])})
REALMAP = {'stab': [('boom', -8)], 'notif': [('notif', -9)], 'whoosh': [('whoosh', -14)]}
EXTRA = [(0.1, 'hit_low', -7), (2.9, 'hit_low', -4), (4.2, 'hit_low', -8), (8.6, 'hit_low', -8), (13.0, 'hit_low', -6), (16.4, 'hit_low', -7)]
