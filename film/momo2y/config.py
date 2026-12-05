"""LEGENDY GROZY · MOMO 2: GRA (YouTube 16:9) — film kinowy ok. 8 min. Kontynuacja Momo: blok Kuby, klatka, winda, piwnica, puste mieszkanie naprzeciwko. Złoczyńca: Momo / „Opiekun”."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'ewa': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3),
          'tata': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', V3), 'policjant': ('eodmrbuYw8DsHyDR5b6f', 'eleven_v3', V3),
          'bartek': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'momo': ('6qkrzTbAj75WW5U8X5mB', 'eleven_v3', V3)}
VFILTER = {'lektor': 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08',
           'ewa': 'asetrate=48000*1.04,aresample=48000,atempo=0.97',
           'bartek': 'asetrate=48000*1.06,aresample=48000,atempo=0.95,highpass=f=300,lowpass=f=3400',
           'momo': 'asetrate=48000*0.82,aresample=48000,atempo=1.15,highpass=f=120,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.5:80:0.3'}
VGAIN = {'momo': 2.2, 'bartek': 1.3}
TEMPO = {'lektor': 1.05}
MAXK = 1.6
PREVIEW_NO_VOICE = False
TARGET = None
SQUEEZE = 0.75
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['zimny1', 0.4, '[whispering] Czwarta dwadzieścia.'],
    ['zimny1', 2.2, '[whispering, eerie] Tęskniłeś, Kuba?', 'momo'],
    ['autokar', 0.4, '[tense] Ostatni dzień kolonii. Autokar wiózł nas do domu przez góry.'],
    ['busKuba', 0.3, '[whispering] Myślałem, że to już koniec. Że Momo została w ośrodku.'],
    ['tylna', 0.3, '[tense, slow] Ale za nami cały czas jechało jedno auto. Bez świateł.'],
    ['tylna2', 0.6, '[whispering] W środku zaświecił telefon. Ktoś nas nagrywał.'],
    ['parking', 0.6, 'Na parkingu czekała mama. Pani Ewa oddała jej mój stary telefon.'],
    ['ewa', 0.3, 'Był wyłączony całą noc. Nikt go nie dotykał.', 'ewa'],
    ['telStary', 0.3, '[whispering] Wyłączony… a jednak sam się włączył.'],
    ['mama1', 0.3, 'Wyrzucimy go. Masz nowy telefon i nowy numer. Nikt go nie zna.', 'mama'],
    ['blokNoc', 0.4, '[whispering] Tej nocy długo nie mogłem zasnąć.'],
    ['pokoj', 0.4, 'Rysowałem przy biurku. Wszystko wyglądało normalnie.'],
    ['okno1', 0.3, '[whispering] Podwórko było puste. Tylko śnieg i latarnia.'],
    ['okno2', 1.0, '[tense, slow] A potem ktoś stanął pod latarnią. I podniósł telefon. Prosto na moje okno.'],
    ['okno3', 0.6, '[whispering] Mrugnąłem. Nikogo nie było.'],
    ['spi', 0.4, '[whispering] W końcu zasnąłem.'],
    ['sms1', 1.2, '[tense] Ładny nowy numer, Kuba. Gramy dalej?', 'momo'],
    ['sms1', 4.8, '[whispering] Skąd znała numer, którego nikt nie znał?'],
    ['budzi', 0.3, '[urgent] Tym razem nie milczałem. Od razu obudziłem mamę.'],
    ['zrzut', 0.5, 'Mama zrobiła zrzuty ekranu. Zablokowała numer.'],
    ['mamaTel', 0.3, 'Dobrze, że mnie obudziłeś. Rano dzwonimy na policję.', 'mama'],
    ['kuchniaPol', 0.5, 'Policjant usiadł z nami w kuchni.'],
    ['pol2', 0.3, 'Nie odpisuj. Nie kasuj wiadomości. Rób zrzuty ekranu. I mów rodzicom o wszystkim. To nie twoja wina.', 'policjant'],
    ['klatka', 0.4, '[tense] Po szkole wracałem klatką schodową.'],
    ['rysunek', 0.5, '[whispering] Na ścianie ktoś narysował twarz. Tę twarz.'],
    ['strzalka', 0.4, '[whispering] A pod nią strzałka. W dół. Do piwnicy.'],
    ['powrot', 0.4, '[tense] Pod naszymi drzwiami leżała paczka. Bez nadawcy.'],
    ['paczka', 0.4, '[tense, slow] W środku była maska. I kartka. Zadanie pierwsze: zostaw drzwi otwarte o czwartej dwadzieścia.'],
    ['tata', 0.3, 'Nie dotykaj tego. Zamykamy drzwi na oba zamki. Dzwonię na policję.', 'tata'],
    ['zamki', 0.5, '[whispering] Tata zamknął drzwi. Nikt nie mógł wejść.'],
    ['winda1', 0.3, '[tense] O czwartej dwadzieścia winda ruszyła sama. Na nasze piętro.'],
    ['winda2', 1.0, '[whispering] Drzwi się otworzyły. W środku nikogo.'],
    ['slady', 0.8, '[tense, slow] Ale na podłodze były mokre ślady. Od windy… prosto do naszych drzwi.'],
    ['sms2', 0.6, '[whispering, eerie] Nie otworzyłeś. Zadanie drugie. Zgaś światło.', 'momo'],
    ['nieGasi', 0.4, '[whispering] Nie zgasiłem.'],
    ['prad', 2.4, '[tense] Prąd zgasł w całym bloku.'],
    ['tataLatarka', 0.3, 'Bezpieczniki są w piwnicy. Idziesz ze mną. Nie zostaniesz tu sam.', 'tata'],
    ['piwnica1', 0.6, '[whispering] Piwnica. Długi korytarz. Kapiąca woda. Kłódki.'],
    ['piwnica2', 0.8, '[tense] Na drzwiach komórek ta sama twarz. I godzina.'],
    ['piwnica3', 0.4, '[whispering] Jedna komórka była otwarta.'],
    ['bezp', 0.5, '[tense] Przy bezpiecznikach leżał telefon. Zaświecił, gdy podeszliśmy.'],
    ['galeria', 0.5, '[tense, slow] W galerii były setki zdjęć. Mnie. Z kolonii. Ze szkoły. Z mojego pokoju, gdy spałem.'],
    ['ostatnie', 0.4, '[whispering] Ostatnie zdjęcie zrobiono minutę temu. Tutaj. Z tyłu za nami.'],
    ['uciekaja', 0.2, '[urgent] Uciekliśmy na górę, nie oglądając się.'],
    ['kat', 0.4, '[tense] Policja przejrzała zdjęcia. Wszystkie były robione z jednego miejsca.'],
    ['split', 0.4, '[whispering] Z bloku naprzeciwko. Z okna, które zawsze było ciemne.'],
    ['naprzeciw', 0.4, 'Policjanci weszli do tego mieszkania. Puste od lat.'],
    ['sciana', 0.6, '[tense, slow] Na ścianie wisiały moje zdjęcia. Połączone czerwonymi nitkami.'],
    ['stol', 0.5, '[whispering] Na stole leżała maska Momo. A obok kubek herbaty. Jeszcze ciepłej.'],
    ['bartek', 0.6, '[tense] Wieczorem zadzwonił Bartek z kolonii.'],
    ['bartek2', 0.4, '[whispering, scared] Kuba… ja też dostałem zadanie. Mam ci coś przekazać.', 'bartek'],
    ['bartek2', 5.6, '[whispering] Ona już jest w twoim domu.', 'bartek'],
    ['rozlacz', 0.4, '[whispering] I się rozłączył.'],
    ['noc2', 0.4, 'Tej nocy pod blokiem stał radiowóz. Spałem z rodzicami.'],
    ['spia', 0.6, '[whispering] Pierwszy raz od dawna czułem się bezpiecznie.'],
    ['kuchniaTel', 1.7, '[tense, slow] O czwartej dwadzieścia w kuchni zaświecił telefon mamy.'],
    ['wyslana', 0.4, '[whispering] Mama spała obok mnie. A ktoś wysłał z jej telefonu wiadomość.'],
    ['wyslana', 5.1, '[whispering, eerie] Teraz twoja kolej, Kuba.', 'momo'],
    ['okno4', 0.6, '[whispering] W mieszkaniu naprzeciwko, na stole… maski już nie było.'],
    ['przedpokoj', 0.6, '[tense, slow] Wyszedłem do przedpokoju. Przy drzwiach… coś stało.'],
    ['twarz', 2.8, '[whispering, eerie] Zagramy?', 'momo'],
    ['epilog', 0.4, 'Mówi się, że Momo była tylko oszustwem z internetu. Ale ludzie, którzy piszą nocą do dzieci, są prawdziwi. Nie odpisuj. Rób zrzuty. Powiedz dorosłym.'],
    ['end', 0.5, '[whispering, eerie] Odpiszesz… mi?', 'momo'],
    ['tytul', 0.4, 'Zanim zaczniemy: chcesz robić takie filmy? Wszystko znajdziesz na stronie Protokół Ocaleni kropka online. Link masz w opisie.'],
    ['akt3', 0.2, 'Szybko: Warsztat Grozy, link w opisie. A teraz… wracamy.'],
    ['outro', 0.4, 'Chcesz zrobić własny horror? Wejdź na Protokół Ocaleni kropka online. Warsztat Grozy, link w opisie. Do zobaczenia.'],
]
SKIP = []
# dźwięk grozy: spokojniej w akcie I, narasta w II (piwnica), szczyt w końcówce III
_A1, _A2, _P, _A3, _K = T('akt1'), T('akt2'), T('piwnica1'), T('akt3'), T('kuchniaTel')
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={'groza': ([0, .2, T('tytul'), _A1, _A2, _P, T('uciekaja', 6), _A3, T('noc2'), _K, T('ciemnosc'), END], [-60, -10, -14, -24, -20, -8, -6, -22, -28, -8, -30, -40]),
           'tension': ([0, T('tytul'), _A1, T('okno2'), T('sms1'), _A2, T('winda1'), _P, T('uciekaja', 6), _A3, T('stol'), T('noc2'), _K, T('twarz'), T('ciemnosc'), END],
                       [-16, -12, -24, -14, -12, -22, -12, -8, -6, -20, -12, -26, -9, -6, -40, -40]),
           'drone': ([0, T('tylna'), T('okno2'), _A2, T('winda1'), _P, _A3, T('sciana'), _K, T('twarz'), T('ciemnosc')], [-30, -18, -14, -30, -14, -6, -24, -12, -10, -4, -40]),
           'wind': ([0, T('autokar'), T('busKuba'), T('parking'), T('mama1'), T('blokNoc'), T('pokoj'), END], [-60, -14, -30, -18, -40, -18, -40, -60]),
           'roomtone': ([0, END], [-32, -32])},
    heartbeat=([0, T('okno2'), T('okno3', 4), T('winda1'), T('prad', 7), _P, T('uciekaja', 6), T('przedpokoj'), T('ciemnosc'), END], [-90, -10, -90, -10, -90, -8, -90, -4, -90, -90]),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -6)], 'steps': [('stairs', -6)], 'stepsup': [('stairsup', -5)],
           'notif': [('notif', -4)], 'shot': [('tap', -4)], 'siren': [('siren', -14)], 'box': [('boxopen', -4)], 'paper': [('paper', -6)], 'lock': [('keyturn', -4)],
           'tik': [('timer', -6)], 'elev': [('elev_doors', -14)], 'ding': [('elev_ding', -6)], 'elevdoor': [('elev_doors', -6)], 'drip': [('kapanie', -6)],
           'buzz': [('buzz', -6)], 'poweroff': [('poweroff', -3)], 'click': [('tap', -6)], 'creak': [('creak', -5)], 'vib': [('vibrate', -4)], 'run': [('run', -4)],
           'ring': [('ring', -6)], 'hangup': [('send', -8)], 'send': [('send', -4)], 'wind': [('wind', -8)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(0.1, 'hit_low', -4)] + [(T(n), 'hit_low', -8) for n in _H[1:] if n not in ('ciemnosc', 'epilog', 'end', 'outro')]
EXTRA += [(T('tytul', 2.6), 'sting', -4), (T('okno3', .25), 'sting', -4), (T('sms2', 2.4), 'sting', -5), (T('odwrot', 1.4), 'hit_low', 0), (T('odwrot', 1.4), 'sting', -2),
          (T('ostatnie', 2.4), 'hit_low', -2), (T('stol', 4.8), 'sting', -6), (T('bartek2', 5.6), 'hit_low', -2), (T('wyslana', 5.1), 'hit_low', -2),
          (T('twarz', 1.6), 'riser', -5), (T('twarz', 5.6), 'hit_low', 0), (T('twarz', 5.6), 'sting', 0), (T('ciemnosc', .05), 'hit_low', 0), (T('end'), 'hit_low', -3)]
