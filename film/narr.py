"""Narracja lektora (styl oryginału: jeden głos opowiada całą historię).
1) generuje każdy fragment głosem z ElevenLabs (cache w out/narr),
2) liczy, ile trzeba rozciągnąć każdą scenę, żeby narracja się zmieściła,
3) zapisuje <odc>/timeline.js i <odc>/out/narr/lines.json.
Użycie: python3 narr.py odc2"""
import json, os, subprocess, urllib.request

import sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
EP = sys.argv[1] if len(sys.argv) > 1 else 'odc1'
EPD = os.path.join(HERE, EP)
spec = importlib.util.spec_from_file_location('cfg', os.path.join(EPD, 'config.py')); cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
OUT = os.path.join(EPD, 'out', 'narr')
os.makedirs(OUT, exist_ok=True)
VOICE, MODEL, SETTINGS, SCENES, SEG = cfg.VOICE, cfg.MODEL, cfg.SETTINGS, cfg.SCENES, cfg.SEG
VOICES = getattr(cfg, 'VOICES', {})  # kto -> (voice_id, model, settings) dla kwestii postaci

def tts(text, prev, nxt, path, voice=None, model=None, settings=None):
    voice, model, settings = voice or VOICE, model or MODEL, settings or SETTINGS
    body = {'text': text, 'model_id': model, 'voice_settings': settings, 'language_code': 'pl'}
    if model == 'eleven_v3':
        prev = nxt = None
    if prev: body['previous_text'] = prev
    if nxt: body['next_text'] = nxt
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128',
                                 data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'xi-api-key': os.environ.get('ELEVEN_API_KEY', 'proxy-injected')})
    with urllib.request.urlopen(req, timeout=180) as r:
        open(path, 'wb').write(r.read())


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def zdania(p, minp=.15, prog=-24):
    """Kawałki mowy w nagraniu: [(początek, koniec), …] rozdzielone przerwami dłuższymi niż minp."""
    import wave, numpy as np
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; sr = w.getframerate(); h = int(sr * .01); m = 3
    e = np.array([np.sqrt((a[max(0, i - m * h // 2):i + m * h] ** 2).mean() + 1e-12) for i in range(0, len(a), h)]); cicho = 20 * np.log10(e / (np.percentile(e, 95) + 1e-9)) < prog
    out, i, od = [], 0, 0.0
    while i < len(cicho):
        if cicho[i]:
            j = i
            while j < len(cicho) and cicho[j]: j += 1
            if (j - i) * .01 >= minp and i * .01 > .05 and j < len(cicho): out.append((round(od, 2), round(i * .01, 2))); od = j * .01
            i = j
        else: i += 1
    return out + [(round(od, 2), round(len(a) / sr, 2))]


def ustaw_przerwy(p, spec):
    """Zmienia długość wybranych przerw w nagraniu (spec: numer przerwy -> sekundy); głos zostaje bez zmian."""
    import wave, numpy as np
    z = zdania(p); w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).copy(); sr = w.getframerate(); out, poz = [], 0
    for k, cel in sorted(spec.items()):
        k0, k1 = z[k][1], z[k + 1][0]; sr2 = (k0 + k1) / 2; ile = cel - (k1 - k0)
        c0 = int((sr2 + min(0, ile) / 2) * sr); c1 = int((sr2 - min(0, ile) / 2) * sr); f = int(.012 * sr); cz = a[poz:c0].astype(float); cz[-f:] *= np.linspace(1, 0, f); out.append(cz)
        if ile > 0: out.append(np.zeros(int(ile * sr)))
        a = a.astype(float); a[c1:c1 + f] *= np.linspace(0, 1, f); poz = c1
    out.append(a[poz:].astype(float)); b = np.concatenate(out).astype('<i2')
    with wave.open(p, 'wb') as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(sr); q.writeframes(b.tobytes())


def napisy(text, z):
    """Dzieli tekst na kawałki odpowiadające zdaniom w nagraniu: [[od, do, tekst], …] – napisy idą równo z głosem."""
    import re, itertools
    czysty = re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', '', text)).strip(); K = [k for k in re.findall(r'[^.,!?…:]+[.,!?…:]*\s*', czysty) if k.strip()]; n = len(z)
    if n < 2 or len(K) < n: return None
    D = [b - a for a, b in z]; sD = sum(D); naj = None
    for c in itertools.combinations(range(1, len(K)), n - 1):
        g = (0, *c, len(K)); T = [''.join(K[g[i]:g[i + 1]]).strip() for i in range(n)]; sT = sum(len(q) for q in T); w = sum((len(q) / sT - d / sD) ** 2 for q, d in zip(T, D))
        if naj is None or w < naj[0]: naj = (w, T)
    return [[a, b, q] for (a, b), q in zip(z, naj[1])]


PRZERWY, SYNC, TEMPO_SCEN = getattr(cfg, 'PRZERWY', {}), getattr(cfg, 'SYNC', {}), getattr(cfg, 'TEMPO_SCEN', {})
segs = []
for i, seg in enumerate(SEG):
    sc, a, text = seg[:3]
    who = seg[3] if len(seg) > 3 else 'lektor'
    v, m, st = VOICES.get(who, (VOICE, MODEL, SETTINGS))
    key = text + v + m + json.dumps(st)
    # nagrania zapisywane po treści (hash), nie po numerze: zmiana kolejności SEG nie wymusza ponownego nagrania
    import hashlib, glob, shutil
    mp3 = os.path.join(OUT, 'h_' + hashlib.md5(key.encode()).hexdigest()[:12] + '.mp3'); meta = mp3 + '.txt'; wav = mp3[:-4] + '.wav'
    if not os.path.exists(mp3):
        for mt in glob.glob(os.path.join(OUT, 'n*.mp3.txt')):
            if open(mt).read() == key and os.path.exists(mt[:-4]):
                shutil.copy(mt[:-4], mp3); open(meta, 'w').write(key); break
    nb = lambda j: SEG[j][2] if 0 <= j < len(SEG) and (len(SEG[j]) < 4 or SEG[j][3] == who) else None
    if not (os.path.exists(mp3) and os.path.exists(meta) and open(meta).read() == key):
        tts(text, nb(i - 1), nb(i + 1), mp3, v, m, st)
        open(meta, 'w').write(key)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse' + (f",atempo={getattr(cfg, 'TEMPO', {}).get(who, 1.0)}" if getattr(cfg, 'TEMPO', {}).get(who) else ''),
                    '-ar', '48000', '-ac', '1', wav], check=True)
    if who in getattr(cfg, 'MAXP', {}):   # najdłuższa dopuszczalna przerwa w kwestii danego głosu (sekundy)
        z = zdania(wav); mx = cfg.MAXP[who]; ustaw_przerwy(wav, {k: mx for k in range(len(z) - 1) if z[k + 1][0] - z[k][1] > mx})
    if (sc, a) in getattr(cfg, 'TEMPO_K', {}):   # dodatkowe tempo jednej kwestii: (scena, a) -> mnożnik
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-af', f"atempo={cfg.TEMPO_K[(sc, a)]}", '-ar', '48000', '-ac', '1', wav + '.t.wav'], check=True); os.replace(wav + '.t.wav', wav)
    if (sc, a) in PRZERWY: ustaw_przerwy(wav, PRZERWY[(sc, a)])
    segs.append({'scene': sc, 'a': a, 'text': text, 'file': wav, 'dur': dur(wav), 'who': who, 'zdania': zdania(wav)})

# rozciąganie scen odcinkami: każdy odcinek między kolejnymi wejściami lektora dostaje tyle czasu,
# ile trwa jego kwestia; odcinki bez narracji są lekko przyspieszane
SQUEEZE = getattr(cfg, 'SQUEEZE', 0.75)
timeline, t = [], 0.0
for name, s0, s1 in SCENES:
    L = s1 - s0
    ss = sorted([x for x in segs if x['scene'] == name], key=lambda x: x['a'])
    olds = [0.0] + [x['a'] for x in ss] + [L]
    news = [0.0]
    if name in SYNC or name in TEMPO_SCEN:   # dokładna zgodność obrazu z głosem: (chwila w scenie, nr kwestii, nr zdania, 'p'oczątek/'k'oniec, przesunięcie)
        K = TEMPO_SCEN.get(name, SQUEEZE); P = [(0.0, 0.0)]; f = olds[1]
        if f > 0: P.append((f, f if f <= 1.5 else max(f * K, 1.5)))
        for j, x in enumerate(ss):
            s0n = P[-1][1]; x['rel'] = s0n; do = olds[j + 2]
            for o, jj, z, gdzie, d in sorted(SYNC.get(name, [])):
                if jj != j: continue
                tn = s0n + x['zdania'][z][0 if gdzie == 'p' else 1] + d
                assert o > P[-1][0] and tn > P[-1][1] + .02, (name, o, tn, P)
                P.append((o, tn))
            P.append((do, max(P[-1][1] + (do - P[-1][0]) * K, s0n + x['dur'] + (getattr(cfg, 'GAP', .5) if j == len(ss) - 1 else .22))))
        if not ss: P[-1] = (L, L * K)
        timeline.append({'name': name, 'oStart': s0, 'oEnd': s1, 'start': round(t, 3), 'end': round(t + P[-1][1], 3), 'knots': [[round(o, 4), round(n, 4)] for o, n in P]})
        for x in ss: x['t'] = round(t + x['rel'], 3)
        t += P[-1][1]; continue
    for j in range(len(olds) - 1):
        o = olds[j + 1] - olds[j]
        if j == 0:
            n = o if o <= 1.5 else max(o * SQUEEZE, 1.5)
        else:
            x = ss[j - 1]
            n = max(o * SQUEEZE, x['dur'] + (getattr(cfg, 'GAPY', {}).get(name, 0.5) if j == len(olds) - 2 else 0.22))
        news.append(news[-1] + n)
    knots = [[round(o, 4), round(n, 4)] for o, n in zip(olds, news)]
    timeline.append({'name': name, 'oStart': s0, 'oEnd': s1, 'start': round(t, 3), 'end': round(t + news[-1], 3), 'knots': knots})
    for j, x in enumerate(ss):
        x['t'] = round(t + news[j + 1], 3)
    t += news[-1]
# wydłużenie do docelowej długości (TARGET w config.py): równe rozciągnięcie scen, max MAXK razy
TARGET = getattr(cfg, 'TARGET', 118)   # domyślnie każda nowa część ma ok. 2 minut
if TARGET and t < TARGET:
    k = min(getattr(cfg, 'MAXK', 1.4), TARGET / t)
    t2 = 0.0
    for sc in timeline:
        sc['knots'] = [[o, round(n * k, 4)] for o, n in sc['knots']]
        L = sc['knots'][-1][1]
        old = sc['start']; sc['start'] = round(t2, 3); sc['end'] = round(t2 + L, 3)
        for x in segs:
            if x['scene'] == sc['name']:
                x['t'] = round(t2 + (x['t'] - old) * k, 3)
        t2 += L
    print(f'wydłużono x{k:.2f}: {t:.1f} s -> {t2:.1f} s')
    t = t2
for x in timeline:
    print(f"{x['name']:8s} {x['oEnd'] - x['oStart']:5.1f}s -> {x['end'] - x['start']:5.1f}s")
print(f'RAZEM {t:.1f} s')
json.dump(segs, open(os.path.join(OUT, 'lines.json'), 'w'), indent=1, ensure_ascii=False)
LINES = [{'t': x['t'], 'dur': round(x['dur'], 3), 'text': x['text'], 'who': x.get('who', 'lektor')} for x in segs]
if getattr(cfg, 'SYNC', None) is not None:   # nowe filmy: napisy zdanie po zdaniu
    for q, x in zip(LINES, segs):
        zd = napisy(x['text'], x['zdania'])
        if zd: q['zd'] = zd
open(os.path.join(EPD, 'timeline.js'), 'w').write('window.TIMELINE = ' + json.dumps(timeline) + ';\nwindow.LINES = ' + json.dumps(LINES, ensure_ascii=False) + ';\n')
