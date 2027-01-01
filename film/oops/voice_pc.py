"""Narrator on the owner's PC.   voice_pc.py samples            -> 3 MP3 samples in OUT/voices
                               voice_pc.py episode  -> narrator + sound + montage, MP4 (finished frames are reused)
The key is read from ELEVENLABS_API_KEY only. It is never printed, never saved, and not passed on to other programs."""
import os, sys, json, re, time, base64, hashlib, subprocess, glob, math, importlib, urllib.request, urllib.error
KEY = os.environ.pop('ELEVENLABS_API_KEY', '').strip()
import numpy as np, soundfile as sf, imageio_ffmpeg
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); OUT = os.environ.get('OOPS_OUT') or ('C:\\film_en' if os.name == 'nt' else H + '/out'); EP = os.environ.get('EP', 'ep01'); SR = 24000; FF = imageio_ffmpeg.get_ffmpeg_exe(); VD = os.path.join(OUT, 'voices')
RE = json.load(open(H + '/voice_recipe.json')); os.environ.get('ZAPAS') and RE.update(RE['backup']); VOICES = dict(oops=RE['voice_id']); TEMPO = float(os.environ.get('TEMPO', RE['tempo'])); MODEL = RE['model']; SET = {k: RE[k] for k in ('stability', 'similarity_boost', 'style', 'use_speaker_boost', 'speed') if k in RE}      # the only narrator: Oops Milo Narrator v1
def stop(m): print('\n' + m, flush=True); sys.exit(1)
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None          # the key goes to api.elevenlabs.io and nowhere else
NET = urllib.request.build_opener(NoRedirect)
def api(path, body=None):
    for k in range(5):
        try:
            q = urllib.request.Request('https://api.elevenlabs.io/v1/' + path, json.dumps(body).encode() if body else None, {'xi-api-key': KEY, 'Content-Type': 'application/json'}); return json.load(NET.open(q, timeout=120))
        except urllib.error.HTTPError as e:
            m = e.read().decode('utf8', 'replace').replace(KEY, '***')[:300]
            if e.code == 401: stop('ElevenLabs odrzucil klucz lub klucz nie ma uprawnien (401). ' + m)
            if e.code not in (429, 500, 502, 503, 504) or k == 4: stop(f'ElevenLabs: blad {e.code}. {m}')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if k == 4: stop(f'Brak polaczenia z api.elevenlabs.io: {getattr(e, "reason", type(e).__name__)}')
        time.sleep(3 * 2 ** k)
def credits(need):
    u = api('user/subscription'); left = u['character_limit'] - u['character_count']; print(f"ElevenLabs: zostalo {left} znakow, potrzeba ok. {need}", flush=True)
    if left < need: stop('Za malo znakow na koncie.')
def speak(voice, text):
    """-> audio, [(word, start)]; finished lines are kept, so a second run costs nothing"""
    d = os.path.join(VD, 'cache'); os.makedirs(d, exist_ok=True); p = os.path.join(d, hashlib.md5(json.dumps([voice, text, MODEL, SET, RE.get('seed')]).encode()).hexdigest()[:16])
    if not (os.path.exists(p + '.json') and os.path.exists(p + '.wav')):
        r = api(f'text-to-speech/{VOICES[voice]}/with-timestamps?output_format=mp3_44100_128', dict(text=text, model_id=MODEL, voice_settings=SET, seed=RE['seed'])); a = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', '-', '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], input=base64.b64decode(r['audio_base64']), stdout=subprocess.PIPE, check=True).stdout, '<i2'); al = r.get('alignment') or {}; W = []; tag = False; new = True
        for ch, t in zip(al.get('characters', []), al.get('character_start_times_seconds', [])):
            if ch == '[': tag = True
            elif ch == ']': tag = False; new = True
            elif tag: pass
            elif ch.isspace(): new = True
            elif new: W.append([ch, t]); new = False
            else: W[-1][0] += ch
        sf.write(p + '.wav', a, SR, subtype='PCM_16'); json.dump(W, open(p + '.json', 'w'))
    return sf.read(p + '.wav', dtype='float32')[0], json.load(open(p + '.json'))
def trim(a):
    """cut silence at both ends -> audio, seconds removed at the start"""
    n = SR // 50; e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, 'same')); q = np.where(e > max(.004, e.max() * .03))[0]
    if not len(q): return a, 0.
    i = max(0, q[0] - 240); b = a[i:q[-1] + 1200].copy(); f = min(400, len(b) // 4); b[-f:] *= np.linspace(1, 0, f); return b, i / SR
def finish(a, f=None, p=None):
    """the approved treatment: faster and a little higher, formants move with the pitch"""
    return np.frombuffer(subprocess.run([FF, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f"rubberband=tempo={f or RE['tempo']}:pitch={p or RE['pitch']}:formant=shifted", '-f', 'f32le', '-'], input=a.astype('<f4').tobytes(), stdout=subprocess.PIPE, check=True).stdout, '<f4').copy()
def tempo(a, f):
    if abs(f - 1) < .01: return a
    return np.frombuffer(subprocess.run([FF, '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={min(2., f):.4f}', '-f', 'f32le', '-'], input=a.astype('<f4').tobytes(), stdout=subprocess.PIPE, check=True).stdout, '<f4').copy()
loud = lambda a: np.clip(a * .11 / max(1e-5, np.sqrt((a[np.abs(a) > .01] ** 2).mean())), -.98, .98)
bare = lambda s: re.sub(r'\[[^\]]*\]', ' ', s).split(); nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def samples():
    t = "[excited] In this town, umbrellas only open for TWO! Two hands on the handle, and... [laughs] POP! Only one hand? [gasps] Ohhh no! You get SOAKED!"; credits(len(t) * 3)
    for v in VOICES:
        a = loud(tempo(trim(speak(v, t)[0])[0], TEMPO)); p = os.path.join(VD, f'SAMPLE_{v.capitalize()}.mp3'); subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2', '-ar', '44100', '-b:a', '192k', p], input=a.astype('<f4').tobytes(), check=True); print(f'Gotowe: {p}  ({len(a) / SR:.1f} s)', flush=True)
def frames():
    """finished frames of the episode -> folder, step"""
    import film
    for d in sorted(glob.glob(os.path.join(OUT, f'frames_{EP}_*')), key=lambda d: (d.endswith('773f9817'), os.path.getmtime(d)), reverse=True):
        for s in (1, 2):
            if all(os.path.exists(f'{d}/{i:05d}.jpg') for i in range(0, film.NF, s)): return d, s
    stop(f'Nie ma kompletu klatek w {OUT}\\frames_{EP}_... Najpierw uruchom render_en.bat z paczki v3.')
def episode(voice):
    import film; t0 = time.time(); FR, step = frames(); print(f'Klatki: {FR} (co {step}.)', flush=True); S = importlib.import_module(f'episodes.{EP}_story'); C = json.load(open(f'{H}/episodes/{EP}_cues.json')); os.makedirs(H + '/voice', exist_ok=True); os.makedirs(H + '/audio', exist_ok=True)
    for c in C: assert [nz(x) for x in bare(S.EXPR[c['id']])] == [nz(x) for x in c['text'].split()], c['id']
    credits(sum(len(x) for x in S.EXPR.values())); out = []; warn = []
    for c in C:
        i = c['id']; T = c['text'].split(); raw, W = speak(voice, S.EXPR[i]); old = [x[1] for x in c['words']]; cut = [0] + S.SPLIT.get(i, [])
        if len(W) != len(T): warn.append(f'{i}: brak dokladnych czasow slow'); z = np.cumsum([0] + [len(w) + 1 for w in T]); a, s0 = trim(raw); ws = [s0 + len(a) / SR * x / z[-1] for x in z[:-1]]; cut = [0]
        else: ws = [w[1] for w in W]
        slot = np.zeros(int((c['b'] - c['a']) * SR) + SR, 'f'); words = []; end = 0.; fm = 1.
        for k, w0 in enumerate(cut):              # every phrase starts where the picture expects it
            w1 = cut[k + 1] if k + 1 < len(cut) else len(T); i0 = 0 if w0 == 0 else max(0, int((ws[w0] - .05) * SR)); i1 = int((ws[w1] - .05) * SR) if w1 < len(T) else len(raw); a, off = trim(raw[i0:i1]); at = old[w0] - c['a'] - (.03 if w0 else 0); room = (old[w1] - c['a'] - .05 if w1 < len(T) else c['b'] - c['a'] - .06) - at; f = max(TEMPO, len(a) / SR / room); a = tempo(a, f); a = a[:int(room * SR) + 200]; fm = max(fm, f); j = int(at * SR); slot[j:j + len(a)] += a; end = at + len(a) / SR
            words += [[T[m], round(c['a'] + at + max(0., ws[m] - i0 / SR - off) / f, 3)] for m in range(w0, w1)]
        v0 = old[0] - c['a']; a = loud(slot[int(v0 * SR):int(end * SR)]); sf.write(f'{H}/voice/{EP}_{i}.wav', a, SR); out.append(dict(id=i, text=c['text'], a=c['a'], v=old[0], d=round(len(a) / SR, 3), b=c['b'], words=words)); print(f"{i} {len(a) / SR:.2f} s, tempo {fm:.2f}  {c['text']}", flush=True)
        if fm > 1.45: warn.append(f'{i}: bardzo szybko (x{fm:.2f})')
    json.dump(out, open(f'{H}/episodes/{EP}_voice.json', 'w'), indent=0); tv = time.time() - t0; e = dict(os.environ, EP=EP)
    if FR.endswith('64006dbd'): e['SFX_FILE'] = f'{H}/episodes/{EP}_sfx_v1.json'; print('Uwaga: to klatki z pierwszej paczki, bez trzech gagow (ryba, kolo, chlapniecie).', flush=True)
    print('Dzwiek ...', flush=True); subprocess.run([sys.executable, H + '/sound.py', EP], cwd=H, env=e, check=True); t = time.time(); p = film.montage(OUT, FR, step, {}, f'EPISODE_{EP[2:]}.mp4'); r = subprocess.run([FF, '-i', p], capture_output=True, text=True, errors='replace').stderr; d = re.search(r'Duration: (\S+),', r); L = [f'lektor: {tv:.0f} s', f'montaz: {time.time() - t:.0f} s', f'razem: {time.time() - t0:.0f} s', 'dlugosc filmu: ' + (d.group(1) if d else '?')] + ['SPRAWDZ ' + x for x in warn]
    open(os.path.join(OUT, f'TIMES_VOICE_{EP[2:]}_{voice.upper()}.txt'), 'w', encoding='utf-8').write('\n'.join(L)); print('\n' + '\n'.join(L) + f'\n\nFILM: {p}')
if __name__ == '__main__':
    if not RE['approved'] and not os.environ.get('SZKIC'): print('\nLektor czeka na zatwierdzona recepture glosu (voice_recipe.json), wiec nic nie nagrywam. Film jest bez lektora.'); sys.exit(0)
    if not KEY: stop('Brak zmiennej ELEVENLABS_API_KEY w tym oknie. Ustaw ja i uruchom ten plik w NOWYM oknie. Klucza nie wpisuj do czatu.')
    os.makedirs(VD, exist_ok=True); m = sys.argv[1] if len(sys.argv) > 1 else 'samples'; v = (sys.argv[2] if len(sys.argv) > 2 else 'oops').lower()
    if m == 'samples': samples()
    elif v not in VOICES: stop('Nieznany glos. Jedyny lektor to: oops.')
    else: episode(v)
