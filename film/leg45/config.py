"""LEGENDY GROZY · JÓLAKÖTTURINN — Wigilia u cioci w Islandii, skarpetki pod choinką, olbrzymi kot za oknem."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'ciocia': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'kot': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'kot': 'asetrate=48000*0.78,aresample=48000,atempo=1.2,highpass=f=50,acompressor=threshold=-24dB:ratio=3,aecho=0.8:0.6:60|140:0.35|0.2'}
VGAIN = {'kot': 1.5}
TEMPO = {'lektor': 1.08}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 1.0
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
# narracja (nagrywamy dopiero po akceptacji obrazu)
SEG = [
    ['karta', 0.15, '[tense] To jest Jólakötturinn. Kot Bożonarodzeniowy.'],
    ['karta', 1.8, '[whispering] Mówi się, że w Wigilię zjada każdego, kto nie dostał nic nowego do ubrania.'],
    ['przylot', 0.3, 'Święta u cioci w Islandii. Wigilia, osiemnasta.'],
    ['prezent', 0.3, 'Prezent od cioci.'],
    ['prezent', 2.4, 'Skarpetki.'],
    ['meh', 0.3, '[annoyed] Skarpetki? Serio?', 'kuba'],
    ['ciocia', 0.3, '[serious] Załóż je jeszcze dziś. Kto w Wigilię nie dostanie nic nowego… tego zje Kot.', 'ciocia'],
    ['kubaOk', 0.2, '[laughs] To tylko bajka, ciociu.', 'kuba'],
    ['kubaOk', 2.2, 'Rzuciłem je pod choinkę.'],
    ['wieczor', 0.3, 'Za dwadzieścia dwunasta wszyscy spali. Skarpetki leżały pod choinką.'],
    ['mruczy', 0.6, '[scared] Coś zaczęło mruczeć. Tak nisko, że drżały szklanki.'],
    ['okno', 0.3, '[whispering] W oknie… dwoje oczu. Większych niż talerze.'],
    ['wioska', 0.3, '[whispering] To był kot. Większy niż dom.'],
    ['oko', 0.3, '[whispering] Patrzył na mój sweter. Stary. Zeszłoroczny.'],
    ['skarpety', 0.3, '[scared] Czołgałem się do choinki.'],
    ['zaklada', 0.3, '[scared, breathing heavily] Ręce mi się trzęsły. Coś nowego. Coś nowego…'],
    ['jump', 2.2, '[whispering] Syczał mi prosto w twarz.'],
    ['cisza', 0.3, '[whispering] Spojrzał na skarpetki… i odszedł.'],
    ['rano', 0.3, 'Rano przed domem były ślady łap. Większe niż sanki.'],
    ['prezenty', 0.3, 'Policzyłem prezenty. Wszystkie były dla mnie. Dla cioci… nie było nic.'],
    ['zwrot', 0.3, 'Wieczorem ciocia robiła na drutach.'],
    ['zwrot', 1.4, '[warm, laughing softly] Mnie nie zje. Jestem za stara.', 'ciocia'],
    ['zwrot', 4.2, '[whispering] Miała na sobie stary sweter.'],
    ['epilog', 0.3, '[whispering] Mówi się, że w Wigilię zagląda w okna i sprawdza, kto ma coś nowego. A kto nie ma… tego już nikt nie zobaczy.'],
    ['end', 0.6, '[whispering, deep, raspy] Masz coś… nowego?', 'kot'],
]
SKIP = []
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'tension': ([0, T('przylot'), T('wieczor'), T('mruczy'), T('okno'), T('jump'), T('cisza'), T('rano'), T('zwrot'), T('zwrot', 4.2), T('ciemnosc'), END],
                       [-20, -32, -26, -16, -12, -8, -18, -26, -16, -6, -40, -40]),
           'drone': ([0, T('ciocia'), T('mruczy'), T('jump'), T('cisza'), T('zwrot'), T('end')], [-40, -26, -12, -8, -20, -8, -30]),
           'wind': ([0, T('przylot'), T('prezent'), T('wioska'), T('oko'), T('rano'), T('prezenty'), END], [-90, -20, -40, -20, -34, -22, -90, -90]),
           'dzwonki': ([0, T('przylot'), T('prezent'), T('ciocia'), T('kubaOk'), T('wieczor'), END], [-90, -18, -22, -90, -90, -90, -90]),
           'mruczenie': ([0, T('mruczy'), T('mruczy', .6), T('okno'), T('oko'), T('jump'), T('cisza'), T('rano'), T('zwrot', 3.0), T('zwrot', 3.8), T('ciemnosc'), END], [-90, -90, -6, -4, -4, -90, -10, -90, -90, -4, -90, -90])},
    heartbeat=([0, T('mruczy'), T('okno'), T('skarpety'), T('cisza'), T('zwrot', 3.2), T('ciemnosc'), END], [-90, -14, -8, -5, -90, -6, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('run', -8)], 'click': [('tap', -4)], 'buzz': [('vibrate', -4)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -12)] + [(T(n), 'hit_low', -9) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'meh', 'jump')]
EXTRA += [(T('karta', 3.0), 'syk', -8), (T('prezent', .9), 'papier', -4), (T('okno', 2.2), 'sting', -6), (T('wioska', 2.2), 'sting', -4), (T('oko', 2.4), 'hit_low', -3),
          (T('jump'), 'syk', 0), (T('jump'), 'hit_low', 0), (T('jump'), 'sting', 0), (T('cisza', 2.6), 'kroki_kot', -4), (T('rano', 2.0), 'sting', -6), (T('prezenty', 2.4), 'sting', -5),
          (T('zwrot', 2.0), 'riser', -4), (T('zwrot', 4.2), 'hit_low', 0), (T('zwrot', 4.2), 'sting', 0), (T('zwrot', 4.4), 'syk', -4),
          (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3), (T('end', 1.8), 'syk', -4)]
