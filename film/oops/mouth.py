"""loudness of the recording -> how far the mouth is open, 60 values per second (0..100).   mouth.py ep03"""
import sys, os, json, numpy as np, soundfile as sf; EP = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(f'{H}/episodes/{EP}_voice.json')); SR = 24000; A = np.zeros(int((C[-1]['b'] + 1) * SR), 'f')
for c in [c for c in C if c['id'] not in ('WF', 'PT')]: x, r = sf.read(f"{H}/voice/{EP}_{c['id']}.wav", dtype='float32'); assert r == SR; j = int(c['v'] * SR); A[j:j + len(x)] += x
h = SR // 60; n = len(A) // h; e = np.sqrt(np.convolve(A ** 2, np.hanning(960) / 480, 'same')); e = e[:n * h].reshape(n, h).mean(1); p = np.percentile(e[e > .01], 88); m = np.clip((e / p - .08) / .92, 0, 1.15) ** .75
json.dump([round(float(x) * 82) for x in m], open(f'{H}/episodes/{EP}_mouth.json', 'w')); print(n, round(float((m > .1).mean()), 2))
