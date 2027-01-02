"""Every narrator take: what was really said (speech to text), pitch and loudness next to the rest.   check_voice.py ep03"""
import sys, os, json, re, subprocess, difflib, numpy as np, soundfile as sf; EP = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); C = [c for c in json.load(open(f'{H}/episodes/{EP}_cues.json')) if c['id'] not in ('WF', 'PT')]; SR = 24000; A = np.zeros(int(C[-1]['b'] * SR) + SR, 'f'); R = {}
def f0(x):
    o = []
    for i in range(0, len(x) - 1200, 480):
        w = x[i:i + 1200] * np.hanning(1200)
        if np.sqrt((w ** 2).mean()) < .02: continue
        c = np.fft.irfft(np.abs(np.fft.rfft(w, 4096)) ** 2)[:600]; k = 48 + int(c[48:300].argmax())
        if c[k] > .45 * c[0]: o.append(SR / k)
    return np.median(o) if o else 0
for c in C: x = sf.read(f"{H}/voice/{EP}_{c['id']}.wav", dtype='float32')[0]; j = int(c['v'] * SR); A[j:j + len(x)] += x; R[c['id']] = (f0(x), len(x) / SR)
p = f'/tmp/{EP}_all.wav'; sf.write(p, A, SR); r = json.loads(subprocess.run(['curl', '-s', 'https://api.elevenlabs.io/v1/speech-to-text', '-H', 'xi-api-key: proxy-injected', '-F', 'model_id=scribe_v1', '-F', 'language_code=eng', '-F', 'tag_audio_events=false', '-F', f'file=@{p}'], capture_output=True, text=True).stdout); os.remove(p); W = [w for w in r.get('words', []) if w['type'] == 'word']
if not W: sys.exit(str(r)[:300])
n = lambda s: re.sub(r"[^a-z0-9 ]", '', s.lower()).split(); m = np.median([v[0] for v in R.values() if v[0]])
for c in C:
    h = ' '.join(w['text'] for w in W if c['a'] - .05 <= (w['start'] + w['end']) / 2 < c['b'] + .05); q = difflib.SequenceMatcher(None, n(c['text']), n(h)).ratio(); d = 12 * np.log2(R[c['id']][0] / m) if R[c['id']][0] else 0; t = [abs(w['start'] - x[1]) for x in c['words'] for w in W if n(w['text']) == n(x[0]) and abs(w['start'] - x[1]) < 1.]
    print(c['id'], f'zgodność {q:.2f}  wysokość {d:+.1f} pt  czasy ±{np.mean(t) if t else -1:.2f}', '' if q > .95 else f'| tekst: {c["text"]} | słychać: {h}')
