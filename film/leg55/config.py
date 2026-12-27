"""LEGENDY GROZY · BIAŁA DAMA Z KÓRNIKA (2D) — pusta rama, trzask wachlarza, wyciągnięta dłoń i Kuba na płótnie."""
import os, re
VOICE = 'eodmrbuYw8DsHyDR5b6f'  # Victor
MODEL = 'eleven_v3'
SETTINGS = {'stability': 0.4, 'similarity_boost': 0.85}
V3 = {'stability': 0.5, 'similarity_boost': 0.8}
VOICES = {'dziadek': ('JWUOwsYG4XgR9Od3eeon', 'eleven_v3', V3), 'zosia': ('cgSgspJ2msm6clMCkdW9', 'eleven_v3', V3), 'dama': ('Xb7hH8MSUJpSbSDYk0k2', 'eleven_v3', {'stability': 0.35, 'similarity_boost': 0.8})}
_LEK = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08'
VFILTER = {'lektor': _LEK, 'dziadek': 'highpass=f=80,acompressor=threshold=-20dB:ratio=2', 'zosia': 'asetrate=48000*1.14,aresample=48000,atempo=0.94,highpass=f=150', 'dama': 'asetrate=48000*0.96,aresample=48000,highpass=f=110,aecho=0.7:0.6:70|170|290:0.4|0.28|0.18'}
TEMPO = {'lektor': 1.15, 'dziadek': 1.05}
MAXP = {'lektor': .34, 'dziadek': .42}
PRZERWY = {}
GAPY = {'hak': .02}
TARGET = None
SQUEEZE = 1.0
SYNC = {}
VGAIN = {'dama': 1.25, 'zosia': 1.1}
CZYTELNOSC = 9
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.js'), encoding='utf-8').read()
SCENES, _t = [], 0.0
for _n, _d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', _src, re.S).group(1)):
    SCENES.append((_n, round(_t, 2), round(_t + float(_d), 2))); _t += float(_d)
ST = {n: a for n, a, b in SCENES}
END = SCENES[-1][2]
T = lambda n, d=0: round(ST[n] + d, 2)
SEG = [
    ['hak', 0.05, '[tense, provocative] Uczą cię grzeczności? W tym zamku… może cię zgubić. [whispering] Kuba podał jej rękę.'],
    ['karta', 0.2, '[tense] To jest Biała Dama.'],
    ['karta', 2.15, '[whispering] Zjawa z zamku w Kórniku.'],
    ['skad', 0.2, '[storytelling, tense] Kórnik, niedaleko Poznania. W zamku naprawdę wisi jej portret. Tej sali pilnuje dziadek Kuby.'],
    ['diably', 0.2, '[storytelling, tense] Legenda mówi, że kazała rozebrać zameczek, gdzie diabły pilnowały skarbu. [whispering] Za karę… co noc schodzi z ramy.'],
    ['kustosz', 0.2, '[serious, warning, gravelly] Usłyszysz trzask wachlarza? Uciekaj. A gdy Dama wyciągnie dłoń… nie podawaj jej ręki. [low whisper] Choćby prosiła najgrzeczniej.', 'dziadek'],
    ['powrot', 0.2, '[storytelling, tense] Wieczorem siostra Kuby zauważyła, że w zamku został jej miś. Weszli na chwilę. [whispering] Drzwi zamknęły się same.'],
    ['polnoc', 0.2, '[whispering, tense] Północ. Trzask wachlarza.'],
    ['polnoc', 3.7, '[breathless whisper] A rama… była pusta.'],
    ['korytarz', 0.2, '[urgent, tense] Biegli korytarzem. A zbroje… odwracały za nimi głowy.'],
    ['korytarz', 4.5, '[whispering] Za oknem: kopyta.'],
    ['spotkanie', 0.2, '[whispering, tense] Stała na końcu. Z misiem.'],
    ['spotkanie', 3.3, '[whispering, creepy, slow, polite] Zgubiliście się? Proszę… podaj mi dłoń.', 'dama'],
    ['promo', 0.1, '[friendly, natural] Stop. Chcesz robić takie filmy?'],
    ['promo', 2.35, '[friendly, natural] Czterdzieści dziewięć pięćdziesiąt.'],
    ['promo', 4.6, '[friendly, cheeky] Możesz też zaproponować własną cenę. Zaakceptujemy… albo nie.'],
    ['dotyk', 0.2, '[tense whisper] Kuba podał jej rękę. Tylko na sekundę… żeby oddała misia.'],
    ['most', 0.2, '[urgent, tense] Uciekli przez most. A w parku czekał jeździec. Co noc przyjeżdża po Białą Damę.'],
    ['most', 5.8, '[whispering, slow] W hełmie… nie było nikogo.'],
    ['swit', 0.2, '[relieved, calm] Zaczęło świtać. Jeździec zniknął. Dziadek wpuścił ich do środka. A Dama… znów wisiała na ścianie.'],
    ['zwrot', 0.4, '[whispering, tense] Tylko że obok niej… ktoś stał.'],
    ['zwrot', 3.4, '[frightened, small voice] Kuba… to ty?', 'zosia'],
    ['zwrot', 5.2, '[chilling whisper] To kogo… trzyma za rękę?'],
    ['epilog', 0.2, '[storytelling, whispering] Mówi się, że Biała Dama nigdy nie wraca sama.'],
    ['epilog', 4.1, '[whispering] Najgrzeczniejsi… dostają miejsce obok niej.'],
    ['epilog', 7.8, '[chilling whisper, slow] Jedna rama… jest jeszcze pusta.'],
    ['end', 0.7, '[whispering, creepy, slow, polite] Podasz mi… dłoń?', 'dama'],
    ['wybor', 0.3, '[serious] Kuba wyciąga dłoń z ramy. Podajesz mu rękę? A… czy B?'],
]
SKIP = []
_K = lambda *p: ([x for x, _ in p], [d for _, d in p])
_C = lambda n, d=0: T(n, d)
AUDIO = dict(
    bed=([0, END], [-34, -34]),
    loops={
        'tension': _K((0, -13), (_C('hak', 2), -20), (_C('hak', 5.8), -11), (_C('karta', 2.1), -14), (_C('skad'), -26), (_C('diably'), -20), (_C('diably', 4.4), -15), (_C('kustosz'), -30), (_C('kustosz', 5), -21), (_C('powrot'), -30), (_C('powrot', 4.9), -17), (_C('polnoc'), -21), (_C('polnoc', 5.6), -13), (_C('polnoc', 5.9), -7), (_C('korytarz'), -13), (_C('korytarz', 4.4), -17), (_C('spotkanie'), -16), (_C('spotkanie', 3), -19), (_C('spotkanie', 8.2), -7), (_C('promo', .05), -60), (_C('dotyk', -.1), -60), (_C('dotyk'), -14), (_C('dotyk', 5.1), -9), (_C('dotyk', 5.35), -4), (_C('most'), -14), (_C('most', 5.6), -17), (_C('most', 8.2), -9), (_C('swit'), -40), (_C('swit', 5), -36), (_C('zwrot'), -26), (_C('zwrot', 1.5), -17), (_C('zwrot', 6.7), -8), (_C('zwrot', 8.8), -4), (_C('ciemnosc'), -60), (_C('epilog'), -25), (_C('epilog', 7.6), -18), (_C('epilog', 10.6), -12), (_C('end'), -20), (_C('end', 3.2), -18), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -34), (END, -40)),
        'drone': _K((0, -12), (_C('skad'), -20), (_C('kustosz'), -27), (_C('powrot'), -22), (_C('polnoc'), -15), (_C('korytarz'), -13), (_C('spotkanie'), -13), (_C('spotkanie', 8.2), -8), (_C('promo', .05), -46), (_C('dotyk', -.1), -46), (_C('dotyk'), -12), (_C('most'), -12), (_C('swit'), -34), (_C('zwrot'), -20), (_C('zwrot', 8.8), -5), (_C('ciemnosc'), -60), (_C('epilog'), -18), (_C('epilog', 10.6), -12), (_C('end'), -13), (_C('end', 3.2), -13), (_C('end', 3.4), -60), (_C('end', 3.78), -60), (_C('end', 3.82), -7), (_C('wybor'), -30), (END, -34)),
        'wind': _K((0, -90), (_C('skad', -.05), -90), (_C('skad'), -16), (_C('skad', 2.5), -18), (_C('skad', 2.7), -90), (_C('diably', -.05), -90), (_C('diably'), -17), (_C('kustosz', -.05), -15), (_C('kustosz'), -90), (_C('korytarz', 4.3), -90), (_C('korytarz', 4.4), -15), (_C('spotkanie'), -24), (_C('promo'), -90), (_C('dotyk'), -90), (_C('most', -.05), -90), (_C('most'), -12), (_C('swit', -.05), -14), (_C('swit'), -22), (_C('swit', 2.6), -90), (_C('epilog', -.05), -90), (_C('epilog'), -16), (_C('epilog', 3.8), -18), (_C('epilog', 4), -90), (END, -90)),
        'kopyta': _K((0, -90), (_C('korytarz', 4.3), -90), (_C('korytarz', 4.45), -10), (_C('korytarz', 6.5), -8), (_C('spotkanie'), -90), (_C('epilog', -.05), -90), (_C('epilog', .3), -16), (_C('epilog', 3.7), -18), (_C('epilog', 3.9), -90), (END, -90)),
    },
    heartbeat=_K((0, -90), (_C('polnoc', 3.5), -90), (_C('polnoc', 3.7), -8), (_C('korytarz'), -5), (_C('korytarz', 4.4), -9), (_C('spotkanie'), -6), (_C('spotkanie', 8.2), -2), (_C('promo'), -90), (_C('dotyk', -.05), -90), (_C('dotyk'), -4), (_C('dotyk', 5.2), -2), (_C('most', 2.4), -8), (_C('most', 8.2), -4), (_C('swit'), -90), (_C('zwrot', 2), -90), (_C('zwrot', 2.4), -9), (_C('zwrot', 8.8), -1), (_C('ciemnosc'), -90), (_C('end', .4), -90), (_C('end', .8), -8), (_C('end', 3.3), -5), (_C('end', 3.4), -90), (END, -90)),
)
REALMAP = {'stab': [('boom', -6)], 'hit': [('boom', -4)], 'jolt': [('jolt', -2)], 'whoosh': [('whoosh', -14)]}
_H = [n for n, a, b in SCENES]
EXTRA = [(.03, 'hit_low', -1), (.05, 'sting', -10), (T('hak', 2.02), 'hit_low', -3), (T('hak', 4.22), 'hit_low', -2), (T('hak', 4.1), 'whoosh', -10), (.3, 'wachlarz', -3), (.12, 'drzwi_skrzyp', -8)] + [(T(n), 'hit_low', -10) for n in _H[1:] if n not in ('ciemnosc', 'promo', 'swit')]
EXTRA += [(T('karta', .45), 'wachlarz', -5), (T('karta', 2.12), 'sting', -7), (T('karta', 2.12), 'hit_low', -2), (T('skad', 2.6), 'whoosh', -10), (T('skad', 4.15), 'hit_low', -5), (T('diably', 1.6), 'boom', -7), (T('diably', 2.1), 'boom', -9), (T('diably', 2.6), 'boom', -6), (T('diably', 3.2), 'monety', -13), (T('diably', 4.4), 'hit_low', -5), (T('kustosz', .1), 'keys', -14), (T('kustosz', 2.8), 'hit_low', -9), (T('kustosz', 5.6), 'hit_low', -8)]
EXTRA += [(T('powrot', 2.9 + .45 * k), 'tap', -9) for k in range(4)] + [(T('powrot', 5.02), 'door_bang', 0), (T('powrot', 5.02), 'hit_low', -3)]
EXTRA += [(T('polnoc', t), 'tik', -8) for t in (.1, .48)] + [(T('polnoc', .86), 'dzwon_wies', -5), (T('polnoc', 2.2), 'wachlarz', 3), (T('polnoc', 2.22), 'hit_low', -3), (T('polnoc', 3.62), 'hit_low', -3), (T('polnoc', 5.87), 'jolt', -1), (T('polnoc', 5.87), 'sting', -2), (T('polnoc', 5.87), 'hit_low', 0)]
EXTRA += [(T('korytarz', .15 + .24 * k), 'tap', -7) for k in range(10)] + [(T('korytarz', 3.02), 'zgrzyt', -8), (T('korytarz', 3.02), 'hit_low', -4), (T('korytarz', 3.32), 'zgrzyt', -7), (T('korytarz', 3.32), 'hit_low', -3), (T('korytarz', 5.5), 'kon_parska', -8)]
EXTRA += [(T('spotkanie', 1.05), 'hit_low', -2), (T('spotkanie', 2.05), 'hit_low', 0), (T('spotkanie', 2.05), 'sting', -9), (T('spotkanie', 6.0), 'riser', -8)]
EXTRA += [(T('promo', .02), 'tasma_stop', -2), (T('promo', .3), 'whoosh', -6), (T('promo', 2.2), 'whoosh', -8), (T('promo', 2.4), 'dzwonek_ding', -12), (T('promo', 4.5), 'whoosh', -8), (T('promo', 5.8), 'tap', 2), (T('promo', 6.6), 'dzwonek_ding', -10), (T('promo', 7.4), 'hit_low', -5), (T('promo', 8.95), 'tasma_start', -5)]
EXTRA += [(T('dotyk', .82), 'hit_low', 0), (T('dotyk', 2.8), 'szron', -5), (T('dotyk', 5.32), 'jolt', 0), (T('dotyk', 5.32), 'sting', 0), (T('dotyk', 5.32), 'krzyk_b', -8), (T('dotyk', 5.32), 'hit_low', 0)]
EXTRA += [(T('most', .1 + .24 * k), 'stuk', -10) for k in range(9)] + [(T('most', 2.42), 'hit_low', -3), (T('most', 3.0), 'kon_parska', -3), (T('most', 6.1), 'zgrzyt', -7), (T('most', 6.55), 'hit_low', -1), (T('most', 6.55), 'sting', -9)]
EXTRA += [(T('zwrot', 1.7), 'riser', -14), (T('zwrot', 2.0), 'hit_low', -2), (T('zwrot', 2.0), 'sting', -8), (T('zwrot', 5.55), 'szron', -5), (T('zwrot', 5.55), 'hit_low', -3), (T('zwrot', 6.8), 'hit_low', -5), (T('zwrot', 3.4), 'riser', -9), (T('swit', 2.6), 'drzwi_skrzyp', -10), (T('zwrot', 7.32), 'jolt', 0), (T('zwrot', 7.32), 'sting', 0), (T('zwrot', 7.32), 'hit_low', 1), (T('ciemnosc', .05), 'hit_low', 0), (T('ciemnosc', .4), 'wachlarz', -4)]
EXTRA += [(T('epilog', 3.9), 'hit_low', -7), (T('epilog', 7.6), 'hit_low', -5), (T('epilog', 8.95), 'hit_low', -1), (T('epilog', 8.95), 'sting', -10), (T('end', 2.7), 'wachlarz', -8), (T('end', 3.8), 'hit_low', 2), (T('end', 3.8), 'sting', -3), (T('end', 3.8), 'jolt', -2), (T('wybor', .12), 'hit_low', -5), (T('wybor', .37), 'hit_low', -5)]
