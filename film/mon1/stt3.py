import sys, json, subprocess
for f in sys.argv[1:]:
    r = subprocess.run(['curl', '-s', '-m', '100', 'https://api.elevenlabs.io/v1/speech-to-text', '-H', 'xi-api-key: dummy', '--form-string', 'model_id=scribe_v2', '--form-string', 'language_code=pl', '--form-string', 'timestamps_granularity=word', '--form', f'file=@glos3/{f}.mp3'], capture_output=True, text=True).stdout
    d = json.loads(r); json.dump(d, open(f'glos3/{f}.stt.json', 'w')); print(f, d.get('text', d))
