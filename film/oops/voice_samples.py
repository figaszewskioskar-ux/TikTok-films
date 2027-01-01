"""3 ElevenLabs narrator samples in the trend style: young, energetic, fast, very expressive.  ~130 characters each."""
import json, urllib.request, os, sys
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../wideo/OOPS_TOWN'); T = "[excited] In this town, umbrellas only open for TWO! [laughs] Two hands on the handle, and... POP! Only one hand? Ohhh no! You get SOAKED!"
V = dict(D_Liam_young_man=('TX3LPaxmHKxFdv7VOQHJ', 1.12), E_Jessica_playful_girl=('cgSgspJ2msm6clMCkdW9', 1.10), F_Laura_quirky=('FGY2WhTYpPnrIDTdsKH5', 1.12))
u = json.load(urllib.request.urlopen('https://api.elevenlabs.io/v1/user/subscription')); left = u['character_limit'] - u['character_count']; need = len(T) * len(V); print('credits left', left, 'need', need)
if left < need: sys.exit('Not enough credits: still the old account?')
for n, (v, sp) in V.items():
    b = json.dumps(dict(text=T, model_id='eleven_v3', voice_settings=dict(stability=.3, similarity_boost=.8, speed=sp))).encode(); q = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_192', b, {'Content-Type': 'application/json'}); open(f'{O}/VOICE_{n}.mp3', 'wb').write(urllib.request.urlopen(q).read()); print(n)
