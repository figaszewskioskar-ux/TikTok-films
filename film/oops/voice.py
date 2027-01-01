"""Narrator.  voice.py ep01 [eleven|kokoro] [--fit]
 kokoro: free local model (needs OOPS_MODELS dir); eleven: ElevenLabs, key is injected by the environment.
 --fit keeps the existing shot times (no new render needed when only the voice changes)."""
import sys, os, json, re, difflib, importlib, subprocess, urllib.request, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); EP = sys.argv[1]; ENG = sys.argv[2] if len(sys.argv) > 2 else 'kokoro'; FIT = '--fit' in sys.argv; MD = os.environ.get('OOPS_MODELS', '/tmp/claude-0/s/110330463323/scratchpad/m')
ST = importlib.import_module(f'episodes.{EP}_story'); L = ST.LINES; SAY = getattr(ST, 'SAY', {}); SP = float(os.environ.get('SPEED', .93)); VO = H + '/voice'; CU = f'{H}/episodes/{EP}_cues.json'; VID = os.environ.get('VOICE', 'cgSgspJ2msm6clMCkdW9')
import sherpa_onnx; P = MD + '/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
REC = sherpa_onnx.OfflineRecognizer.from_transducer(P + 'encoder.int8.onnx', P + 'decoder.int8.onnx', P + 'joiner.int8.onnx', P + 'tokens.txt', model_type='nemo_transducer', num_threads=4)
if ENG == 'kokoro': import kokoro_onnx; K = kokoro_onnx.Kokoro(MD + '/kokoro-v1.0.onnx', MD + '/voices-v1.0.bin')
else:
    u = json.load(urllib.request.urlopen('https://api.elevenlabs.io/v1/user/subscription')); need = sum(len(x[1]) for x in L); left = u['character_limit'] - u['character_count']; print('ElevenLabs left', left, 'need', need)
    if left < need + 50: sys.exit('Not enough ElevenLabs credits - use kokoro.')
PITCH = float(os.environ.get('PITCH', 1))
def speak(i, txt):
    if ENG == 'kokoro':
        for x in sorted(SAY, key=len, reverse=True): txt = txt.replace(x, SAY[x])
        a, r = K.create(txt, voice=os.environ.get('KVOICE', 'af_heart'), speed=SP / PITCH, lang='en-us'); a = np.asarray(a, 'f')
        if PITCH != 1: a = np.interp(np.arange(0, len(a) - 1, PITCH), np.arange(len(a)), a).astype('f')      # younger, higher voice
        return a, r
    k = [x[0] for x in L].index(i); b = json.dumps(dict(text=txt, model_id='eleven_multilingual_v2', voice_settings=dict(stability=.45, similarity_boost=.8, style=.25), previous_text=L[k - 1][1] if k else None, next_text=L[k + 1][1] if k + 1 < len(L) else None)).encode()
    q = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VID}?output_format=pcm_24000', b, {'Content-Type': 'application/json'}); return np.frombuffer(urllib.request.urlopen(q).read(), '<i2').astype('f') / 32768, 24000
nz = lambda w: re.sub(r"[^a-z']", '', w.lower().replace('mr.', 'mister'))
def stt(a, r):
    s = REC.create_stream(); s.accept_waveform(r, np.r_[np.zeros(int(.3 * r), 'f'), a, np.zeros(int(.5 * r), 'f')]); REC.decode_stream(s); W = []
    for k, t in zip(s.result.tokens, s.result.timestamps):
        if k.startswith((' ', '▁')) or not W: W.append([k.strip(' ▁'), t - .3])
        else: W[-1][0] += k
    return s.result.text.strip(), [w for w in W if nz(w[0])]
old = {x['id']: x for x in json.load(open(CU))} if FIT else {}; t = 0.; out = []; warn = 0
for i, txt, pre, post in L:
    a, r = speak(i, txt); n = r // 50; e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, 'same')); q = np.where(e > .006)[0]; a = a[max(0, q[0] - 300): q[-1] + 1200].copy(); a[-700:] *= np.linspace(1, 0, 700)
    if FIT:
        slot = old[i]['b'] - old[i]['a'] - .12
        if len(a) / r > slot: f = len(a) / r / slot; sf.write('/tmp/_v.wav', a, r); import imageio_ffmpeg; subprocess.check_call([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-i', '/tmp/_v.wav', '-af', f'atempo={f:.4f}', '/tmp/_w.wav']); a, r = sf.read('/tmp/_w.wav', dtype='float32')
        t = old[i]['a']; pre = min(old[i]['v'] - t, slot - len(a) / r + .06)
    rms = np.sqrt((a[np.abs(a) > .01] ** 2).mean()); a = np.clip(a * .11 / rms, -.98, .98); sf.write(f'{VO}/{EP}_{i}.wav', a, r); d = len(a) / r; heard, W = stt(a, r); T = txt.split(); ws = [None] * len(T); hit = 0
    for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [nz(x) for x in T], [nz(w[0]) for w in W], autojunk=False).get_opcodes():
        if tag == 'equal' or (tag == 'replace' and a1 - a0 == b1 - b0):
            for k in range(a1 - a0): ws[a0 + k] = W[b0 + k][1]
            hit += (a1 - a0) * (tag == 'equal')
    ws[0] = 0. if ws[0] is None else min(.1, max(0, ws[0]))
    for k in range(1, len(T)):
        if ws[k] is None: m = next((m for m in range(k, len(T)) if ws[m] is not None), None); e1 = ws[m] if m is not None else d; m = len(T) if m is None else m; ws[k] = ws[k - 1] + (e1 - ws[k - 1]) / (m - k + 1)
    b = old[i]['b'] if FIT else t + pre + d + post; out.append(dict(id=i, text=txt, a=round(t, 3), v=round(t + pre, 3), d=round(d, 3), b=round(b, 3), words=[[w, round(t + pre + x, 3)] for w, x in zip(T, ws)])); t = b; ok = hit >= len(T) * .8; warn += not ok; print(i, f'{d:.2f}', heard, '' if ok else '  <-- CHECK', flush=True)
json.dump(out, open(CU.replace('_cues', '_voice'), 'w'), indent=0); FIT or json.dump(out, open(CU, 'w'), indent=0); print('TOTAL', round(t, 2), 's, words', sum(len(x[1].split()) for x in L), ', lines to check:', warn)
