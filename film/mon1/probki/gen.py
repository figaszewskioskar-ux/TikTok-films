"""3 próbki głosu dla Haliny i Zdziśka (ta sama kwestia)"""
import json, base64, urllib.request as U, concurrent.futures as C, sys, os
H = 'No i co się gapisz, stary pierniku?! Czterdzieści lat chłop ma… i znowu bez kluczy! Ja nie mogę!'
Z = 'Daj ty mi spokój, kobieto… Całą noc na posterunku siedzę! A herbaty to kto mi zrobi, co?!'
L = [('halina_A', 'ny15MOyARAqlafkv8vfE', '[hoarse old woman, bickering, fed up] ' + H, .0), ('halina_B', '6qkrzTbAj75WW5U8X5mB', '[very old, hoarse, scolding her husband, irritated] ' + H, .0), ('halina_C', 'DCOSBwCoQcrLth8OVv5v', '[raspy, cackling, bickering, speaking native Polish] ' + H, .0),
     ('zdzisiek_A', 'o3G3wOQ1hQ513RtGHo6Z', '[grumpy, hoarse, bickering with his wife] ' + Z, .0), ('zdzisiek_B', 'GYIFzZqrrlcE48raxPZg', '[grumpy old man, gravelly, annoyed, groaning] ' + Z, .0), ('zdzisiek_C', 'pqHfZKP75CvOlQylNhV4', '[grumpy old man, wheezing, smoker voice, speaking native Polish] ' + Z, .0)]
def g(k):
    n, v, t, s = k; r = U.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128', json.dumps(dict(text=t, model_id=sys.argv[1], language_code='pl', voice_settings=dict(stability=s, similarity_boost=.8))).encode(), {'xi-api-key': 'dummy', 'Content-Type': 'application/json'})
    try: d = json.loads(U.urlopen(r, timeout=90).read())
    except U.HTTPError as e: return print(n, e.read()[:300])
    open(n + '.mp3', 'wb').write(base64.b64decode(d['audio_base64'])); print(n, round(d['alignment']['character_end_times_seconds'][-1], 1))
W = sys.argv[2:]; [print(end='')]; list(C.ThreadPoolExecutor(3).map(g, [k for k in L if not W or k[0] in W]))
