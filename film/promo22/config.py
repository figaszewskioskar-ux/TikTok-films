"""Reklama 2: Warsztat Grozy – pokaz pracy z Claude, efekt, wyniki, paczka, cena 99 zł do 24.12 (od 25.12: 200 zł), CTA. Lektor Victor."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.06'}
TEMPO = {'lektor': 1.06}
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
SCENES = [('hak', 0, 4.5), ('claude', 4.5, 15.0), ('efekt', 15.0, 21.0), ('dowody', 21.0, 27.0), ('paczka', 27.0, 34.0), ('cena', 34.0, 40.0), ('cta', 40.0, 45.5)]
SEG = [
    ['hak', 0.3, '[whispering] Jedno zdanie.'],
    ['hak', 2.9, '[tense] Tyle wystarczy, żeby powstał taki horror.'],
    ['claude', 0.6, '[storytelling] Claude pisze scenariusz, rysuje postacie, buduje dekoracje, nagrywa lektora i dodaje dźwięk grozy.'],
    ['efekt', 0.3, '[storytelling, excited] A ty wrzucasz gotowy film. Nasz rekord? Ponad milion wyświetleń.'],
    ['dowody', 0.3, '[storytelling] Tak zbudowaliśmy kanał z ponad ośmioma tysiącami obserwujących.'],
    ['paczka', 0.3, '[confident] Całą tę metodę zamknęliśmy w Warsztacie Grozy. Poradnik, silnik animacji, dźwięki i gotowe prompty.'],
    ['cena', 0.3, '[excited] Do świąt tylko dziewięćdziesiąt dziewięć złotych. Od dwudziestego piątego grudnia… dwieście.'],
    ['cta', 0.3, '[warm, storytelling] Link w bio. Twoja pierwsza legenda może powstać jeszcze dziś.'],
]
SKIP = ['tik']
AUDIO = dict(bed=([0, 45.49], [-30, -30]),
             loops={'tension': ([0, 3.0, 4.5, 45.49], [-30, -14, -30, -36]), 'drone': ([0, 3.0, 4.5, 34.0, 45.49], [-36, -12, -32, -28, -36]), 'roomtone': ([0, 45.49], [-42, -42])})
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -3)], 'notif': [('notif', -12)], 'whoosh': [('whoosh', -10)], 'tap': [('tap', -6)]}
EXTRA = [(0.05, 'hit_low', -6), (3.0, 'hit_low', -1), (3.0, 'sting', -6), (4.5, 'hit_low', -8), (15.0, 'hit_low', -6), (21.0, 'hit_low', -8), (28.0, 'hit_low', -4), (34.0, 'hit_low', -5), (40.0, 'hit_low', -7)]
