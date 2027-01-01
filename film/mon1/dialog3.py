"""Nowe nagrania Haliny: krzyk z okna zamiast czytania. python3 dialog3.py wersja głos nr nr …  → glos3/<wersja>.mp3/.json"""
import sys, json, base64, urllib.request as U
VO = dict(B='6qkrzTbAj75WW5U8X5mB', G='ny15MOyARAqlafkv8vfE')
H = {
 '01': '[screaming across the yard, hoarse old woman, panicking] ZDZISIEK!!! KURWA, WSTAWAJ!!! [out of breath, fast] Ten z trójki stoi pod blokiem i drze mordę!',
 '04': '[shouting back, excited, fast] Nic! Gorzej! Czterdzieści lat kawaler... i kluczy nie ma!',
 '06': '[snorts, mocking, loud] Zgubił to on WŁOSY! Klucze mu zabrała... ta nowa panna.',
 '08': '[gossiping fast, breathless, agitated] Ta z czerwonym czajnikiem! Wprowadziła się we wtorek, o szóstej czternaście!',
 '10': '[exploding with rage, screaming, voice cracking] BO SPAŁEŚ NA ZMIANIE, TY PIERDOLONY ANCYMONIE!!!',
 '14': '[snickering, sly, grumbling] Nie zepsuty. Zdzisiek w poniedziałek... „naprawił”.',
 '18': '[gasps, agitated, hoarse, fast] Patrz, patrz! Szuka czegoś w reklamówce... NA PEWNO ŁOM!',
 '20': '[outraged, yelling, hoarse] POR?! Za moich czasów to porządny kawaler nosił KWIATY!',
 '25': '[awed, hoarse, stretching vowels] Leeeci... leeeeci...',
 '27': '[bursts out laughing, wheezing, coughing] O rety! Prosto w ten łysy łeb! Jak w dziewięćdziesiątym ósmym!',
 '29': '[screaming with rage, hoarse] BO PRZYSZEDŁEŚ O CZWARTEJ NAD RANEM, KURWA MAĆ!!!',
 '36': '[suddenly sweet, delighted, loud into a bad intercom] Kochanieeeńki, siadaj! Mam wszystko... jeszcze od kartek na cukier!'}
if __name__ == '__main__':
    w, g = sys.argv[1:3]; nr = sys.argv[3:]
    r = U.Request('https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', json.dumps(dict(inputs=[dict(text=H[i], voice_id=VO[g]) for i in nr], model_id='eleven_v4_turbo', language_code='pl', settings=dict(stability=0.0))).encode(), {'xi-api-key': 'dummy', 'Content-Type': 'application/json'})
    try: o = U.urlopen(r, timeout=110)
    except U.HTTPError as e: sys.exit(e.read()[:400])
    print({k: v for k, v in o.headers.items() if 'char' in k.lower() or 'cost' in k.lower()}); d = json.loads(o.read()); open(f'glos3/{w}.mp3', 'wb').write(base64.b64decode(d.pop('audio_base64'))); d['nr'] = nr; json.dump(d, open(f'glos3/{w}.json', 'w'))
    for v in d['voice_segments']: print(nr[v['dialogue_input_index']], round(v['start_time_seconds'], 2), round(v['end_time_seconds'], 2))
