"""Usta zgrane z prawdziwym głosem: python3 usta.py legN (po narr.py). Zapisuje legN/usta.js: czasy słów (jedno rozpoznanie mowy na cały film, z pamięcią) i głośność głosu co 20 ms."""
import sys, os, json, re, subprocess, wave, hashlib
import numpy as np
ep = sys.argv[1]; O = f'{ep}/out/narr'; L = json.load(open(f'{O}/lines.json')); SR = 48000; G = .7
A = []
for x in L:
    w = wave.open(x['file']); A.append(np.frombuffer(w.readframes(w.getnframes()), np.int16))
sk = hashlib.md5(b''.join(a.tobytes() for a in A)).hexdigest()[:10]; js = f'{O}/stt_{sk}.json'
if not os.path.exists(js):
    p = f'{O}/razem.wav'; b = np.concatenate([np.concatenate([a, np.zeros(int(G * SR), np.int16)]) for a in A])
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b.tobytes())
    r = subprocess.run(['curl', '-sS', '--fail-with-body', '-H', 'xi-api-key: dummy', '-F', 'model_id=scribe_v1', '-F', 'language_code=pl', '-F', 'tag_audio_events=false', '-F', f'file=@{p}', 'https://api.elevenlabs.io/v1/speech-to-text'], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stdout + r.stderr)
    open(js, 'w').write(r.stdout)
W = [w for w in json.load(open(js))['words'] if w['type'] == 'word' and re.sub(r'[^\w]', '', w['text'])]; out, t0 = [], 0
nz = lambda s: re.sub(r'[^\w]', '', s.lower())
for x, a in zip(L, A):
    d = len(a) / SR; ws = [w for w in W if t0 - .1 <= (w['start'] + w['end']) / 2 < t0 + d + G / 2]; my = [q for q in re.sub(r'\[[^\]]*\]', ' ', x['text']).split() if nz(q)]
    h = int(.02 * SR); f = a.astype(float); e = np.array([np.sqrt((f[max(0, i - h // 2):i + h + h // 2] ** 2).mean()) for i in range(0, len(f), h)]); e = np.clip(e / (np.percentile(e, 92) + 1e-9), 0, 1) ** .7
    ok = len(ws) == len(my); zle = [(m, w['text']) for m, w in zip(my, ws) if nz(m) != nz(w['text'])] if ok else (' '.join(my), ' '.join(w['text'] for w in ws))
    if zle: print('RÓŻNICA', x['scene'], zle)
    out.append({'e': [round(float(v), 2) for v in e], 'w': [[round(max(0, w['start'] - t0), 3), round(min(d, w['end'] - t0), 3), m] for m, w in zip(my, ws)] if ok else None}); t0 += d + G
open(f'{ep}/usta.js', 'w').write('window.USTA = ' + json.dumps(out, ensure_ascii=False) + ';\n'); print('usta.js:', sum(1 for o in out if o['w']), '/', len(out), 'kwestii ze słowami')
