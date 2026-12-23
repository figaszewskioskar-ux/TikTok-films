# JÓLAKÖTTURINN 3D – nowa historia (kot poluje na Kubę)
VOICE = 'eodmrbuYw8DsHyDR5b6f'; MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.45, 'use_speaker_boost': True}
V3 = {'stability': 0.4, 'similarity_boost': 0.8, 'style': 0.4, 'use_speaker_boost': True}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'ciocia': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'kot': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3)}
TEMPO = {'lektor': 1.08}
TARGET = 118
SQUEEZE = 0.86
PREVIEW_NO_VOICE = True
import re as _re, os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), 'scenes.js'), encoding='utf-8').read()
SCENES = []; _t = 0.0
for _n, _d in _re.findall(r"\['(\w+)', ([\d.]+)\]", _re.search(r'const SCN = \[(.*?)\];', _src, _re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['karta', 0.1, '[whispering] Te potwory już znasz.'],
    ['karta', 2.0, '[tense] A to… jest Jólakötturinn. Islandzki Kot. Większy niż dom.'],
    ['mapa', 0.1, 'Na święta polecieliśmy do cioci na Islandię.'],
    ['wioska', 0.1, 'Mała wioska pod czarną górą.'],
    ['sklep', 0.1, 'W Wigilię cała wioska stała w kolejce. Po skarpetki.'],
    ['sprzedawca', 0.2, '[old man, slow, serious] Kto o północy nie ma na sobie nic nowego… tego zabierze Kot.', 'dziadek'],
    ['smiech', 0.1, 'Zaśmiałem się. Nikt inny się nie śmiał.'],
    ['skarpetki', 0.2, '[warm] Zrobiłam ci skarpetki, Kuba. Załóż je przed północą.', 'ciocia'],
    ['plecak', 0.1, 'Gryzły. Wcisnąłem je do plecaka i zostawiłem w aucie.'],
    ['okna', 0.1, 'W nocy w każdym oknie wisiało coś nowego. Żeby On widział.'],
    ['okna', 4.9, '[whispering] Tylko jedno okno było puste.'],
    ['gasnie', 0.1, '[tense] Za pięć dwunasta w całej wiosce zgasło światło.'],
    ['mruczy', 0.3, '[scared] Coś zaczęło mruczeć. Tak nisko, że z dachów spadał śnieg.'],
    ['gora', 0.2, '[whispering] Spojrzałem na czarną górę. Góra… otworzyła oczy.'],
    ['idzie', 0.3, '[scared] Szedł od domu do domu. Zaglądał w okna i wąchał.'],
    ['pusteok', 0.1, '[whispering] Przy pustym oknie się zatrzymał. Potem był tylko trzask.'],
    ['nowe', 0.1, '[scared, breathing heavily] Spojrzałem na siebie. Nic nowego. Skarpetki były w aucie.'],
    ['bieg', 0.1, '[scared] Biegłem przez śnieg i wpadłem w dziurę.'],
    ['slad', 0.2, '[whispering] To nie była dziura. To był ślad łapy.'],
    ['auto', 0.2, '[whispering] Znalazłem plecak. Mruczenie ucichło. Stał nade mną.'],
    ['stopy', 0.1, '[scared] Założyłem skarpetki i podniosłem nogi. Żeby zobaczył.'],
    ['wacha', 0.4, '[whispering] Powąchał. Spojrzał mi w oczy. I odszedł.'],
    ['rano', 0.2, 'Rano po domu z pustym oknem został tylko komin.'],
    ['sweter', 0.3, '[warm, smiling] Podobają się? Zrobiłam je ze starego swetra wujka.', 'ciocia'],
    ['wzor', 0.2, '[whispering] Na zdjęciu wujek miał ten sam wzór. Skarpetki… nie były nowe.'],
    ['mysz', 0.1, '[whispering] To dlaczego mnie puścił? Bo koty… najpierw bawią się z myszą.'],
    ['epilog', 0.2, '[whispering] Mówi się, że Kot zawsze wraca po to, co raz wypuścił.'],
    ['end', 0.5, '[whispering, deep, raspy] A ty… masz na sobie coś nowego?', 'kot'],
]
SKIP = []
AUDIO = dict(bed=([0, END], [-34, -34]), loops={}, heartbeat=([0, END], [-90, -90]))
REALMAP = {'whoosh': [('whoosh', -10)]}
EXTRA = []
