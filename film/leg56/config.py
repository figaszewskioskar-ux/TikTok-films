"""LEGENDY GROZY · DZIKI GON (2D) — zostawione pranie, dzwoneczek Łowczego i jedna czerwona skarpetka."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'kuba': ('mr1ubFaLs5xVrh1EqWtc', 'eleven_v3', V3), 'mama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', V3), 'zosia': ('cgSgspJ2msm6clMCkdW9', 'eleven_v3', V3), 'lowczy': ('bX8ZXtFbQtanSpI1KPZ1', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'kuba': 'asetrate=48000*1.1,aresample=48000,atempo=0.96,highpass=f=100', 'mama': 'highpass=f=90,acompressor=threshold=-20dB:ratio=2', 'zosia': 'asetrate=48000*1.14,aresample=48000,atempo=0.94,highpass=f=150', 'lowczy': 'asetrate=48000*0.95,aresample=48000,highpass=f=90,acompressor=threshold=-26dB:ratio=3:makeup=2,aecho=0.7:0.6:70|170|290:0.35|0.24|0.15'}
TEMPO = {'lektor': 1.2, 'zosia': 1.18, 'mama': 1.05}
MAXP = {'lektor': .32, 'mama': .4, 'zosia': .25, 'lowczy': .55}
PRZERWY = {}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'lowczy': 1.35, 'zosia': 1.1}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[tense, provocative] Nie wieszaj dziś prania. [whispering] Oni… po nie wrócą.'],
    ['hak', 4.1, '[whispering, tense] Kuba zostawił je na jedną noc.'],
    ['karta', 0.2, '[tense] To jest Łowczy Dzikiego Gonu.'],
    ['skad', 0.2, '[storytelling, tense] Mówi się, że od świąt do Trzech Króli po niebie pędzi widmowy orszak. [whispering] Konie, psy… i on.'],
    ['znak', 0.2, '[storytelling, tense] Na porożu nosi dzwoneczki. Zna każdy z nich. [whispering] I słyszy… gdy jednego brakuje.'],
    ['zakaz', 0.2, '[serious, warning] Kuba, ściągnij pranie przed zmrokiem! Bo Gon się w nie zaplącze… i zostanie przy naszym domu.', 'mama'],
    ['gra', 0.15, '[carefree, playful] Zaraz, mamo! Jeszcze jeden poziom!', 'kuba'],
    ['gra', 2.75, '[ominous, low] Poziom się skończył. Dzień… też.'],
    ['dzwonki', 0.2, '[storytelling, tense] Reks szczekał na niebo. I nagle… ucichł.'],
    ['dzwonki', 4.25, '[whispering] A z góry… dzwoneczki.'],
    ['podworko', 0.2, '[urgent, tense] Kuba wybiegł po pranie. Nie było wiatru.'],
    ['podworko', 3.2, '[whispering, tense] A jedno prześcieradło… się szarpało.'],
    ['dzwonek', 0.2, '[storytelling, tense] W materiale utknął dzwoneczek. Kuba go odplątał… i zabrał do domu.'],
    ['cienie', 0.6, '[whispering, tense] W nocy po ścianie przebiegły cienie koni.'],
    ['cienie', 3.85, '[chilling whisper] A pokój Kuby… jest na piętrze.'],
    ['nucenie', 0.15, '[singing softly, eerie, childlike] Dzyń, dzyń, trzeci dzyń… ktoś po swoje przyszedł dziś.', 'zosia'],
    ['nucenie', 4.6, '[whispering] Nie mogła przestać.'],
    ['nucenie', 5.8, '[whispering, slow] Trzy.'],
    ['nucenie', 6.9, '[whispering, slow] Dwa.'],
    ['nucenie', 8.0, '[chilling whisper, slow] Jeden.'],
    ['okno', 0.15, '[whispering, tense] Okno otworzyło się samo.'],
    ['okno', 2.7, '[whispering, creepy, slow, polite] Kuba… Mam ich tysiąc. Brakuje mi… jednego.', 'lowczy'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['oddanie', 0.2, '[tense whisper] Kuba oddał dzwonek. [relieved] I ściągnął pranie. Prawie całe.'],
    ['oddanie', 5.0, '[relieved, calm] Dziki Gon odleciał.'],
    ['zwrot', 0.3, '[calm, then uneasy] Rano na sznurze wisiała skarpetka siostry. [whispering] Tylko jedna.'],
    ['zwrot', 4.7, '[frightened, small voice] Kuba… a gdzie druga?', 'zosia'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że Łowczy nigdy nie bierze wszystkiego.'],
    ['epilog', 3.5, '[whispering] Zawsze zostawia jedną rzecz.'],
    ['epilog', 6.9, '[chilling whisper, slow] Żeby mieć… po co wrócić.'],
    ['end', 0.7, '[whispering, creepy, slow, polite] Śliczne pranie… Twoje?', 'lowczy'],
    ['wybor', 0.25, '[serious] W nocy słyszysz dzwonki. Zamykasz okna… czy sprawdzasz, kto dzwoni? A… czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -11), (_C('hak', 2), -19), (_C('hak', 5.8), -11), (_C('karta', 2.1), -14), (_C('skad'), -23), (_C('znak'), -19), (_C('znak', 5.2), -13), (_C('zakaz'), -32), (_C('zakaz', 3.5), -21), (_C('zakaz', 5.3), -25), (_C('gra'), -40), (_C('gra', 2.7), -24), (_C('dzwonki'), -24), (_C('dzwonki', 2.5), -40), (_C('dzwonki', 4.2), -17), (_C('podworko'), -18), (_C('podworko', 3.1), -13), (_C('podworko', 5.9), -9), (_C('dzwonek'), -24), (_C('dzwonek', 3.7), -17), (_C('cienie'), -26), (_C('cienie', 1.1), -14), (_C('cienie', 5.6), -11), (_C('nucenie'), -22), (_C('nucenie', 5.6), -15), (_C('nucenie', 8.8), -6), (_C('okno'), -20), (_C('okno', 2.2), -17), (_C('okno', 6.4), -10), (_C('okno', 8.5), -4), (_C('promo', .05), -60), (_C('oddanie', -.1), -60), (_C('oddanie'), -14), (_C('oddanie', 2.4), -20), (_C('oddanie', 5), -36), (_C('zwrot'), -34), (_C('zwrot', 2.4), -18), (_C('zwrot', 6.4), -16), (_C('zwrot', 7.6), -9), (_C('zwrot', 8.9), -3), (_C('ciemnosc'), -60), (_C('epilog'), -23), (_C('epilog', 6.6), -17), (_C('epilog', 9.3), -11), (_C('end'), -20), (_C('end', 3.2), -18), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -32), (END, -38)),
        'drone': _K((0, -11), (_C('skad'), -18), (_C('zakaz'), -28), (_C('gra'), -34), (_C('gra', 2.7), -18), (_C('dzwonki', 2.5), -30), (_C('dzwonki', 4.2), -14), (_C('podworko'), -14), (_C('dzwonek'), -18), (_C('cienie'), -15), (_C('nucenie'), -15), (_C('okno'), -12), (_C('okno', 8.5), -7), (_C('promo', .05), -46), (_C('oddanie', -.1), -46), (_C('oddanie'), -14), (_C('oddanie', 5), -30), (_C('zwrot'), -26), (_C('zwrot', 8.9), -5), (_C('ciemnosc'), -60), (_C('epilog'), -17), (_C('epilog', 9.3), -11), (_C('end'), -13), (_C('end', 3.2), -13), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -28), (END, -32)),
        'wind': _K((0, -16), (_C('hak', 5.9), -14), (_C('karta'), -24), (_C('skad'), -14), (_C('zakaz', -.05), -18), (_C('zakaz'), -90), (_C('zakaz', 3.35), -90), (_C('zakaz', 3.45), -13), (_C('zakaz', 5.15), -13), (_C('zakaz', 5.25), -90), (_C('dzwonki', -.05), -90), (_C('dzwonki'), -17), (_C('dzwonki', 6.1), -14), (_C('podworko', 1.5), -14), (_C('podworko', 1.7), -90), (_C('dzwonek', 3.55), -90), (_C('dzwonek', 3.7), -15), (_C('cienie', -.05), -16), (_C('cienie'), -90), (_C('okno', .2), -90), (_C('okno', .6), -12), (_C('okno', 8.5), -14), (_C('promo'), -90), (_C('oddanie', -.05), -90), (_C('oddanie'), -17), (_C('zwrot', -.05), -20), (_C('zwrot'), -24), (_C('zwrot', 8.9), -14), (_C('ciemnosc'), -90), (_C('epilog', -.05), -90), (_C('epilog'), -17), (_C('epilog', 9.3), -17), (_C('end'), -90), (END, -90)),
        'kopyta': _K((0, -90), (_C('hak', 1.95), -90), (_C('hak', 2.05), -13), (_C('hak', 4), -13), (_C('hak', 4.1), -90), (_C('skad', -.05), -90), (_C('skad', .2), -16), (_C('skad', 5.9), -12), (_C('znak'), -90), (_C('cienie', 1.0), -90), (_C('cienie', 1.15), -8), (_C('cienie', 3.7), -12), (_C('cienie', 5.7), -10), (_C('nucenie'), -90), (_C('oddanie', 4.9), -90), (_C('oddanie', 5.05), -14), (_C('oddanie', 6.8), -26), (_C('zwrot'), -90), (END, -90)),
        'dzwonki': _K((0, -90), (_C('znak', -.05), -90), (_C('znak', .1), -20), (_C('znak', 3.2), -17), (_C('znak', 3.35), -90), (_C('dzwonki', 4.15), -90), (_C('dzwonki', 4.4), -13), (_C('dzwonki', 6.1), -17), (_C('podworko', .8), -90), (_C('okno', .4), -90), (_C('okno', .8), -16), (_C('okno', 2.3), -20), (_C('okno', 2.6), -40), (_C('okno', 6.3), -30), (_C('promo'), -90), (_C('zwrot', 6.4), -90), (_C('zwrot', 6.6), -14), (_C('zwrot', 8.9), -10), (_C('ciemnosc'), -90), (END, -90)),
    },
    heartbeat=_K((0, -8), (_C('hak', 5.9), -6), (_C('karta'), -90), (_C('podworko', 1.9), -90), (_C('podworko', 2.1), -7), (_C('podworko', 5.9), -4), (_C('dzwonek'), -90), (_C('cienie', 1.1), -90), (_C('cienie', 1.3), -8), (_C('nucenie', 5.6), -8), (_C('nucenie', 8.9), -3), (_C('okno', 2.2), -7), (_C('okno', 8.5), -1), (_C('promo'), -90), (_C('oddanie', -.05), -90), (_C('oddanie'), -5), (_C('oddanie', 2.4), -90), (_C('zwrot', 4.6), -90), (_C('zwrot', 4.8), -9), (_C('zwrot', 8.9), -1), (_C('ciemnosc'), -90), (_C('end', .4), -90), (_C('end', .8), -8), (_C('end', 3.3), -5), (_C('end', 3.4), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.03, 'hit_low', 0), (.05, 'sting', -8), (.3, 'dzwonek2', -8), (T('hak', 2.02), 'hit_low', -3), (T('hak', 2.4), 'kon_parska', -10), (T('hak', 4.12), 'hit_low', -1), (T('hak', 4.12), 'sting', -9)] + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'zakaz')]
EXTRA += [(T('karta', .4), 'dzwonek2', -8), (T('karta', 2.12), 'hit_low', -2), (T('karta', 2.12), 'sting', -8), (T('skad', 3.42), 'hit_low', -3), (T('skad', 3.6), 'kon_parska', -7), (T('znak', 1.6), 'hit_low', -7), (T('znak', 3.32), 'hit_low', -2), (T('znak', 3.32), 'sting', -10), (T('zakaz', 3.42), 'hit_low', -5), (T('gra', .5), 'tap', -12), (T('gra', .8), 'tap', -12), (T('gra', 1.3), 'tap', -12), (T('gra', 2.62), 'hit_low', -4)]
EXTRA += [(T('dzwonki', .1), 'pies', -5), (T('dzwonki', 2.45), 'skowyt', -8), (T('dzwonki', 4.22), 'hit_low', -4)]
EXTRA += [(T('podworko', .1 + .3 * k), 'tap', -8) for k in range(5)] + [(T('podworko', 2.02), 'hit_low', -1), (T('podworko', 2.02), 'sting', -9), (T('podworko', 3.22), 'hit_low', -2), (T('podworko', 3.3), 'bieg_snieg', -12), (T('podworko', 5.02), 'wdech', -6)]
EXTRA += [(T('dzwonek', .1), 'dzwonek2', -5), (T('dzwonek', 2.4), 'dzwonek_ding', -8), (T('dzwonek', 3.62), 'hit_low', -5), (T('cienie', 1.12), 'hit_low', -2), (T('cienie', 1.12), 'sting', -10), (T('cienie', 3.82), 'hit_low', -2)]
EXTRA += [(T('nucenie', t), 'dzwonek_ding', -4 + q) for q, t in enumerate((5.72, 6.82, 7.92))] + [(T('nucenie', t), 'hit_low', -3 + q) for q, t in enumerate((5.72, 6.82, 7.92))] + [(T('nucenie', 7.92), 'sting', -8), (T('nucenie', 5.0), 'riser', -10)]
EXTRA += [(T('okno', .25), 'drzwi_skrzyp', -5), (T('okno', 2.22), 'hit_low', 0), (T('okno', 2.22), 'sting', -8), (T('okno', 5.6), 'riser', -8), (T('okno', 6.42), 'hit_low', -2), (T('okno', 6.5), 'wdech', -6)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += [(T('oddanie', 1.45), 'dzwonek2', -5), (T('oddanie', 1.45), 'hit_low', -4), (T('oddanie', 3.52), 'hit_low', -6)] + [(T('oddanie', 2.3 + .3 * k), 'whoosh', -13) for k in range(4)]
EXTRA += [(T('zwrot', 2.42), 'hit_low', -2), (T('zwrot', 2.42), 'sting', -9), (T('zwrot', 5.9), 'dzwonek2', -9), (T('zwrot', 5.5), 'riser', -6), (T('zwrot', 7.5), 'hit_low', 0), (T('zwrot', 7.5), 'sting', -1), (T('zwrot', 7.5), 'jolt', -3), (T('ciemnosc', .05), 'hit_low', 0), (T('ciemnosc', .4), 'dzwonek2', -6)]
EXTRA += [(T('epilog', 3.4), 'hit_low', -7), (T('epilog', 6.6), 'hit_low', -5), (T('epilog', 8.15), 'hit_low', -1), (T('epilog', 8.15), 'dzwonek2', -8), (T('end', 2.75), 'dzwonek2', -10), (T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -3), (T('end', 3.8), 'jolt', -2), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5)]
