import sys, json, base64, os, urllib.request as U, concurrent.futures as C; from kwestie import *
def g(k):
    i, w, t, n, p = k; f = f'glos/{i}.mp3'
    if os.path.exists(f) and i not in sys.argv[1:]: return
    v, s = GLOSY[w]; r = U.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128', json.dumps(dict(text=t, model_id='eleven_v3', language_code='pl', voice_settings=dict(stability=s, similarity_boost=.8))).encode(), {'xi-api-key': 'dummy', 'Content-Type': 'application/json'})
    try: d = json.loads(U.urlopen(r, timeout=90).read())
    except U.HTTPError as e: return print(i, e.read()[:300])
    open(f, 'wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['alignment'], open(f'glos/{i}.json', 'w'))
with C.ThreadPoolExecutor(3) as ex: list(ex.map(g, K))
print(len(os.listdir('glos')) // 2)
