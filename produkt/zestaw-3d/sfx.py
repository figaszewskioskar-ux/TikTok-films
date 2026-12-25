"""Własne efekty dźwiękowe (ElevenLabs Sound Effects). Wynik: cache/sfx/<nazwa>.wav (48 kHz mono)."""
import json, os, subprocess, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'cache', 'sfx')   # wspólna biblioteka efektów dla wszystkich odcinków
os.makedirs(OUT, exist_ok=True)

SFX = {}   # efekty wpisujesz w <odcinek>/config.py: SFX = {"nazwa": (sekundy, czy_pętla, "opis po angielsku")}


def gen(name, dur, loop, prompt):
    mp3 = os.path.join(OUT, name + '.mp3'); wav = os.path.join(OUT, name + '.wav')
    if not os.path.exists(mp3):
        body = {'text': prompt, 'duration_seconds': dur, 'prompt_influence': 0.45}
        if loop:
            body['loop'] = True
        req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128',
                                     data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'xi-api-key': os.environ.get('ELEVEN_API_KEY', 'proxy-injected')})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                open(mp3, 'wb').write(r.read())
        except urllib.error.HTTPError as e:
            if loop and e.code in (400, 422):  # model bez pętli — spróbuj bez niej
                return gen_noloop(name, dur, prompt)
            raise SystemExit(f'{name}: HTTP {e.code} {e.read()[:300]}')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-ar', '48000', '-ac', '1', wav], check=True)
    print('ok', name)


def gen_noloop(name, dur, prompt):
    return gen(name, dur, False, prompt)


import sys, importlib.util
for ep in sys.argv[1:]:  # efekty specyficzne dla odcinka: SFX w <odc>/config.py
    spec = importlib.util.spec_from_file_location('cfg', os.path.join(HERE, ep, 'config.py')); cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
    SFX.update(getattr(cfg, 'SFX', {}))
for n, (d, lp, pr) in SFX.items():
    gen(n, d, lp, pr)
