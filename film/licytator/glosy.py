# nagrania głosów (kilka kwestii w jednym ujęciu, żeby aktor grał ciągiem) + dokładne czasy liter. python3 licytator/glosy.py [ujęcie…]
import json, base64, os, sys, hashlib, time, urllib.request, urllib.error, concurrent.futures as cf
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'glosy')
VI, KU, TO = 'eodmrbuYw8DsHyDR5b6f', 'mr1ubFaLs5xVrh1EqWtc', 'JWUOwsYG4XgR9Od3eeon'
U = {  # ujęcie: (głos, stabilność, tekst; kwestie rozdziela „ | ”)
 'l1': (VI, .25, '[theatrical, pompous auctioneer] Waaarsztat Grozy, dwa zero! | [excited] Zestaw do robienia horrorów… z ej-aj! | [teasing] Kto da więcej?!'),
 'l2': (VI, .25, '[mocking, suspicious] A dlaczego… akurat TY? | [thinking] Hmmm… | [shouting happily] Umowa stoi!!!'),
 'l3': (VI, .3, '[smug] Na nowej stronie sam podajesz cenę! | [playful] Przesuwasz… i wysyłasz. | [mocking] Dajesz mało? Napisz, dlaczego TY! | [sarcastic] Zgodzimy się… albo nie. [snickers]'),
 'l4': (VI, .3, '[excited auctioneer, fast] W środku: poradnik, Kreator, silnik trzy de, dźwięki i polecenia dla AI! | [teasing] No to… ile dasz? | [deadpan] Tylko bez kanapek.'),
 'k1': (KU, .4, '[shy, hesitant] A mogę podać… swoją cenę? | [innocent] Bo potwora do filmu już mam. | [deadpan, annoyed] Młodszą siostrę.'),
 's0': (TO, .3, '[shouting, gruff monster] STÓWA!!!'),
 's1': (KU, .3, '[shouting, excited] Dwie stówy!!!'),
 's2': (TO, .3, '[shouting greedily] Dwie stówy… [proud] i kanapka!'),
}
def go(n):
    v, st, tx = U[n]; tx = tx.replace(' | ', '\n\n'); h = hashlib.md5((v + str(st) + tx).encode()).hexdigest(); p = os.path.join(D, n)
    if os.path.exists(p + '.json') and json.load(open(p + '.json'))['h'] == h: return n + ' jest'
    b = {'text': tx, 'model_id': 'eleven_v3', 'language_code': 'pl', 'voice_settings': {'stability': st, 'similarity_boost': .75, 'style': .6, 'use_speaker_boost': True}}
    for k in range(5):
        try: r = json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128', json.dumps(b).encode(), {'Content-Type': 'application/json', 'xi-api-key': 'dummy'}), timeout=100)); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 4: raise
            time.sleep(3 + 3 * k)
    open(p + '.mp3', 'wb').write(base64.b64decode(r['audio_base64'])); al = r['alignment']
    json.dump({'h': h, 'text': tx, 'c': al['characters'], 'a': al['character_start_times_seconds'], 'b': al['character_end_times_seconds']}, open(p + '.json', 'w'), ensure_ascii=False); return f"{n} {al['character_end_times_seconds'][-1]:.1f} s"
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True)
    with cf.ThreadPoolExecutor(2) as ex:
        for r in ex.map(go, sys.argv[1:] or U): print(r)
