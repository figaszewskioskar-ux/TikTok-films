"""python3 nagraj.py wersja głosH scena…  → glos/<scena><wersja>.mp3/.json/.stt.json (dialog całą sceną, stability 0)"""
import sys, json, base64, subprocess, urllib.request as U; from scenariusz import *
VO = dict(B='6qkrzTbAj75WW5U8X5mB', G='ny15MOyARAqlafkv8vfE'); w, g = sys.argv[1:3]; VOI = dict(H=VO[g], Z='o3G3wOQ1hQ513RtGHo6Z', M='JWUOwsYG4XgR9Od3eeon'); T = {k[0]: k for k in K}
for s in sys.argv[3:]:
    nr = SC[s]; r = U.Request('https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', json.dumps(dict(inputs=[dict(text=T[i][3], voice_id=VOI[T[i][1]]) for i in nr], model_id='eleven_v4_turbo', language_code='pl', settings=dict(stability=0.0))).encode(), {'xi-api-key': 'dummy', 'Content-Type': 'application/json'})
    try: o = U.urlopen(r, timeout=110)
    except U.HTTPError as e: sys.exit(e.read()[:400])
    c = o.headers.get('Character-Cost'); d = json.loads(o.read()); f = f'glos/{s}{w}'; open(f + '.mp3', 'wb').write(base64.b64decode(d.pop('audio_base64'))); d['nr'] = nr; json.dump(d, open(f + '.json', 'w'))
    q = json.loads(subprocess.run(['curl', '-s', '-m', '100', 'https://api.elevenlabs.io/v1/speech-to-text', '-H', 'xi-api-key: dummy', '--form-string', 'model_id=scribe_v2', '--form-string', 'language_code=pl', '--form', f'file=@{f}.mp3'], capture_output=True, text=True).stdout); json.dump(q, open(f + '.stt.json', 'w')); print(s, c, 'dł %.1f' % max(v['end_time_seconds'] for v in d['voice_segments']), q.get('text', q))
