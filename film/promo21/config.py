"""Story/reklama: Warsztat Grozy – zwiastun z ujęć naszych filmów + kanał, metoda, zawartość, cena 99 zł do 24.12 (od 25.12: 200 zł), CTA. Lektor Victor."""
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.45, 'similarity_boost': 0.85}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.06'}
TEMPO = {'lektor': 1.06}
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
SCENES = [('intro', 0, 7.0), ('kanal', 7.0, 11.6), ('jak', 11.6, 16.6), ('srodek', 16.6, 21.8), ('cena', 21.8, 27.4), ('cta', 27.4, 32.4)]
SEG = [
    ['intro', 0.4, '[whispering, tense] Ten horror obejrzało ponad milion osób.'],
    ['intro', 3.7, '[storytelling, slow] Nie mamy animatora. Nie mamy montażysty.'],
    ['kanal', 0.2, '[storytelling] Robimy je sami, z pomocą Claude. I mamy już ponad osiem tysięcy obserwujących.'],
    ['jak', 0.2, '[storytelling] Ty wymyślasz historię. Claude buduje film: postacie, tła, lektora i dźwięk grozy.'],
    ['srodek', 0.2, '[storytelling, confident] W Warsztacie Grozy dostajesz całą naszą metodę. Poradnik, silnik animacji, dźwięki i gotowe prompty.'],
    ['cena', 0.3, '[excited] Do świąt kosztuje tylko dziewięćdziesiąt dziewięć złotych. Od dwudziestego piątego grudnia… dwieście.'],
    ['cta', 0.2, '[warm, storytelling] Link w bio. Plik dostajesz od razu po zakupie.'],
]
SKIP = ['tik']
AUDIO = dict(bed=([0, 32.39], [-30, -30]),
             loops={'tension': ([0, 7.0, 32.39], [-16, -32, -36]), 'drone': ([0, 6.6, 7.0, 21.8, 32.39], [-14, -10, -34, -30, -36]), 'roomtone': ([0, 32.39], [-42, -42])},
             heartbeat=([0, 6.8, 7.0, 32.39], [-14, -8, -90, -90]))
REALMAP = {'stab': [('boom', -6)], 'notif': [('notif', -9)], 'whoosh': [('whoosh', -10)], 'tap': [('tap', -6)]}
EXTRA = [(0.05, 'hit_low', -2), (2.2, 'hit_low', -3), (3.0, 'hit_low', -4), (3.8, 'hit_low', -3), (4.6, 'hit_low', -4), (5.4, 'hit_low', -3), (6.2, 'sting', -6), (6.2, 'hit_low', -1), (7.0, 'hit_low', -6), (11.6, 'hit_low', -8), (16.6, 'hit_low', -8), (21.8, 'hit_low', -5), (27.4, 'hit_low', -7)]
