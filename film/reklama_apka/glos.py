"""lektor: nagranie + czasy znaków -> glosy/N.mp3, glosy/N.json"""
import json,os,base64,subprocess
T=['[intrigued] Tego potwora nikt nie narysował ręcznie.','Zrobiła go sztuczna inteligencja. A następnego... możesz zrobić ty.','[confident] Warsztat Filmów to aplikacja, która prowadzi cię za rękę. Wybierasz postać. Klikasz hak. Kopiujesz gotowe polecenie.','Pięćdziesiąt kroków. Od pomysłu do publikacji. Nawet na telefonie.','Płacisz raz: czterdzieści dziewięć pięćdziesiąt. Albo podaj swoją cenę.','[calm, slow] Link jest w bio. [whispering] Twój potwór już czeka.']
for i,t in enumerate(T):
    if os.path.exists(f'glosy/{i}.mp3'):continue
    b=json.dumps({'text':t,'model_id':'eleven_v3','language_code':'pl','voice_settings':{'stability':.4,'similarity_boost':.85}})
    r=subprocess.run(['curl','-s','-m','60','-X','POST','-H','xi-api-key: dummy','-H','content-type: application/json','-d',b,'https://api.elevenlabs.io/v1/text-to-speech/eodmrbuYw8DsHyDR5b6f/with-timestamps?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
    d=json.loads(r)
    if 'audio_base64' not in d:print(d);break
    open(f'glosy/{i}.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];json.dump([a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']],open(f'glosy/{i}.json','w'),ensure_ascii=False);print(i,round(a['character_end_times_seconds'][-1],2))
