"""Episode engine: frames (resumable) + captions + sound -> EPISODE_xx.mp4"""
import os, sys, json, time, importlib, subprocess, math, io
H = os.path.dirname(os.path.abspath(__file__)); EP = os.environ.get('EP', 'ep01'); FPS = 24; CUES = json.load(open(f'{H}/episodes/{EP}_cues.json')); DUR = CUES[-1]['b']; _S = importlib.import_module(f'episodes.{EP}_story'); FPS = getattr(_S, 'FPS', FPS); CUTS = getattr(_S, 'CUTS', None); NF = round(DUR * FPS)
class Director:
    def __init__(s, st): s.st = st; s.m = importlib.import_module(f'episodes.{EP}'); s.cur = None
    def at(s, g):
        if CUTS: return s.cut(g)
        c = next((x for x in CUES if g < x['b'] - 1e-6), CUES[-1])
        if s.cur != c['id']: s.st.reset(); s.f = s.m.SHOTS[c['id']](s.st, c['b'] - c['a'], s.word(c)); s.cur = c['id']
        for n, h in s.st.c.items():
            if n in s.st.on: h.rest() if n == 'biscotti' else setattr(h, 'p', dict(__import__('lib.cast', fromlist=['REST']).REST, f={}))
        s.st.rain.sh = []; t = g - c['a']; s.f.sky = {}; s.f(t); s.st.finish(t, **s.f.sky); return c['id']
    def cut(s, g):
        """many shots, free of the narration lines: CUTS says where each one starts"""
        from lib import motion, fast, core; i = max(k for k, (n, a) in enumerate(CUTS) if a <= g + 1e-6); n, a = CUTS[i]; b = CUTS[i + 1][1] if i + 1 < len(CUTS) else DUR; by = {c['id']: c for c in CUES}
        if s.cur != n:
            fast.undo(); u = getattr(s.st, 'undo', None); u and u(); s.st.undo = None; core.later(); s.st.reset(); s.st.g0 = a; s.st.sid = n; s.cur = None; s.f = s.m.SHOTS[n](s.st, b - a, lambda c, k: by[c]['words'][k][1] - a); s.cur = n; fast.shot(s.st, lambda t: (motion.play(s.st, s.f, t), core.flush(), s.st.finish(t)), b - a)
        motion.play(s.st, s.f, g - a); core.flush(); s.st.finish(g - a); return n
    @staticmethod
    def word(c):
        def w(k):
            if isinstance(k, int): return c['words'][k][1] - c['a']
            return next(x[1] for x in c['words'] if x[0] == k) - c['a']
        return w
VIG = []
GRADE = getattr(importlib.import_module(f'episodes.{EP}_story'), 'GRADE', None)
TONE = None
def toned(im, g):
    """every shot has the brightness and colour of the accepted frame v6 (constants from light.py)"""
    global TONE
    from lib import tone
    if TONE is None: p = f'{H}/episodes/{EP}_light.json'; TONE = json.load(open(p)) if os.path.exists(p) else {}
    n = CUTS[max(k for k, (_, a) in enumerate(CUTS) if a <= g + 1e-6)][0] if CUTS else ''; return tone.apply(im, TONE[n]['tone']) if n in TONE else look(im)
def look(im):
    """film finish: soft glow of bright areas, warm tint, gentle contrast and vignette (same as the approved still)"""
    import numpy as np; from PIL import Image, ImageFilter; w, h = im.size
    if GRADE:      # colours of the accepted frame v6 (same as grade.py)
        a = np.asarray(im).astype('f'); L = (a @ np.array([.2126, .7152, .0722], 'f'))[..., None]; b = L + (a - L) * GRADE; b = np.where(b > 205, 205 + (b - 205) * .62, b); b = np.where(b < 90, b - (90 - b) * .10, b); return np.clip(b, 0, 255).astype('u1')
    if not VIG: y, x = np.mgrid[0:h, 0:w]; d = ((x / w - .5) ** 2 * 1.1 + (y / h - .5) ** 2) * 2; VIG.append(((1 - .30 * d[..., None] ** 1.4) * np.array([1.025, 1., .945])).astype('f'))
    g = np.asarray(im.resize((w // 8, h // 8), 2).filter(ImageFilter.GaussianBlur(9))).astype('f'); g = np.clip(g - 150, 0, 255) * .22; g = np.asarray(Image.fromarray(g.astype('u1')).resize((w, h), 2)).astype('f'); a = np.asarray(im).astype('f') * VIG[0]; a = 255 - (255 - a) * (1 - g / 255); q = a / 255 - .5; return np.clip(a + 255 * .12 * q * (1 - np.abs(2 * q)), 0, 255).astype('u1')
big = lambda im: im if im.size == (1080, 1920) else im.resize((1080, 1920))      # only for small test runs (SKALA)
INSERT = dict(at=None, size=(1080, 580), x=0, slide=0., file=f'{H}/wstawka/WSTAWKA_SAMOLOT_EN.mov', y=126, h=580, sec=4.)      # the owner's plane banner: ep03 = last 4 s, full size; from ep04 on each story says where (INSERT): the middle, smaller, sliding in and out at the top
INSERT.update({k: v for k, v in getattr(_S, 'INSERT', {}).items() if k != 'crop'}); INS_AT = round(INSERT['at'] * FPS) if INSERT['at'] is not None else None
def insert(OUT):
    """the banner as plain RGBA frames on the disk (each worker only maps the file)"""
    import imageio_ffmpeg, numpy as np
    if not os.path.exists(INSERT['file']): raise RuntimeError('Brak wstawki: ' + INSERT['file'])
    p = os.path.join(OUT, f"wstawka_{FPS}_{INSERT['size'][0]}.rgba"); n = round(INSERT['sec'] * FPS); W, Hh = INSERT['size']; size = n * W * Hh * 4
    if not os.path.exists(p) or os.path.getsize(p) != size:
        r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', INSERT['file'], '-vf', f"fps={FPS},crop=1080:580:0:126:exact=1" + ('' if W == 1080 else f',format=rgba,scale={W}:{Hh}'), '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True)
        if len(r.stdout) != size: raise RuntimeError('Zla wstawka: ' + r.stderr.decode(errors='replace')[-300:])
        open(p + '.part', 'wb').write(r.stdout); os.replace(p + '.part', p)
    return p
W_ = {}
def finished(a):
    """one finished picture: brightness of the shot, caption, banner (runs in several processes at once)"""
    import numpy as np; from PIL import Image; i, j, FR, ins, tones = a
    if 'cap' not in W_:
        global TONE
        import captions; captions.__dict__.update(getattr(importlib.import_module(f'episodes.{EP}_story'), 'CAP', {})); W_['cap'] = captions.Captions(json.load(open(f'{H}/episodes/{EP}_voice.json')), H + '/lib/fonts/Baloo2.ttf'); TONE = tones; W_['ins'] = np.memmap(ins, 'u1', 'r').reshape(-1, INSERT['size'][1], INSERT['size'][0], 4)
    im = Image.open(f'{FR}/{j:05d}.jpg').convert('RGB'); im = toned(big(im), j / FPS) if EP != 'ep01' else np.asarray(im); im = W_['cap'].draw(np.array(im), i / FPS)
    k = i - (NF - len(W_['ins']) if INS_AT is None else INS_AT)
    if 0 <= k < len(W_['ins']):
        q = W_['ins'][k]; w, h = INSERT['size']; x, y = INSERT['x'], INSERT['y']; u = k / FPS; d = INSERT['slide']
        if d: y = round(-h + min(1., u / d) * (y + h)) if u < d else round(y - (u - INSERT['sec'] + d) / d * (y + h)) if u > INSERT['sec'] - d else y
        a_, b_ = max(0, y), min(1920, y + h)
        if b_ > a_: q = q[a_ - y:b_ - y]; r = im[a_:b_, x:x + w]; al = q[..., 3:].astype('f') / 255; im[a_:b_, x:x + w] = (r * (1 - al) + q[..., :3] * al + .5).astype('u1')
    return im.tobytes()
def montage(OUT, FR, step, log, name=None, OD=0):
    import imageio_ffmpeg, multiprocessing as mp; ff = imageio_ffmpeg.get_ffmpeg_exe(); global TONE
    if TONE is None: p = f'{H}/episodes/{EP}_light.json'; TONE = json.load(open(p)) if os.path.exists(p) else {}
    J = f'{H}/audio/{EP}.json'; lek = not os.path.exists(J) or json.load(open(J))['lektor']; out = os.path.join(OUT, name or f'EPISODE_{EP[2:]}' + ('' if lek else '_BEZ_LEKTORA') + '.mp4'); tmp = os.path.join(OUT, 'work.mp4'); ins = insert(OUT); t0 = time.time(); ok = False; enc = ['?']
    os.environ['OOPS_MONTAZ'] = '1'; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]; n = max(2, min(12, (os.cpu_count() or 4) - 1)); pool = mp.get_context('spawn').Pool(n)
    try:
        for enc in (['h264_nvenc', '-preset', 'p5', '-rc', 'vbr', '-cq', '19', '-b:v', '12M', '-maxrate', '18M', '-bufsize', '24M'], ['libx264', '-preset', 'veryfast', '-crf', '18']):
            if subprocess.run([ff, '-v', 'quiet', '-f', 'lavfi', '-i', 'color=black:s=256x256:d=0.2', '-c:v', enc[0], '-f', 'null', '-']).returncode: print(f'Koder {enc[0]} nie dziala na tym komputerze, biore nastepny', flush=True); continue
            p = subprocess.Popen([ff, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-ss', f'{OD / FPS:.3f}', '-i', f'{H}/audio/{EP}.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', *enc, '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{(NF - OD) / FPS:.3f}', tmp], stdin=subprocess.PIPE)
            try:
                for a in range(OD, NF, 4 * n):      # a few pictures ahead, never the whole film in memory
                    P = pool.map(finished, [(i, i // step * step, FR, ins, TONE) for i in range(a, min(NF, a + 4 * n))], 1)      # a broken picture stops everything with its own message
                    try: [p.stdin.write(b) for b in P]
                    except OSError: break      # the encoder gave up
                    print(f'\rMontaz {(a - OD) * 100 // (NF - OD)}%  ', end='', flush=True)
                else: p.stdin.close(); ok = p.wait() == 0
            finally:
                if p.poll() is None: p.kill(); p.wait()
            if ok: break
            print('\nTen koder nie dziala, probuje nastepny', flush=True)
    finally: pool.terminate(); os.environ.pop('OOPS_MONTAZ', None)
    if not ok: raise RuntimeError('Kodowanie filmu nie udalo sie')
    os.replace(tmp, out); print(f'\rMontaz: {NF - OD} klatek, {time.time() - t0:.0f} s, {enc[0]}, {n} procesow', flush=True); return out
def reuse(OUT, FR):
    """new package, same film: take over finished frames of every shot that did not change"""
    import shutil; p = f'{H}/episodes/{EP}_reuse.json'
    if not os.path.exists(p): return
    R = json.load(open(p)); n = 0; SH = [(c['id'], c['a'], c['b']) for c in CUES] if 'changed' in R else [(x, a, CUTS[i + 1][1] if i + 1 < len(CUTS) else DUR) for i, (x, a) in enumerate(CUTS)]
    for o in R['old'] if isinstance(R['old'], list) else [R['old']]:
        O = os.path.join(OUT, f'frames_{EP}_{o}')
        if not os.path.isdir(O) or os.path.abspath(O) == os.path.abspath(FR): continue
        for x, a_, b_ in SH:
            if x in R.get('changed', ()) or ('keep' in R and x not in R['keep']): continue
            for i in range(math.ceil(a_ * FPS - 1e-6), math.ceil(b_ * FPS - 1e-6)):
                a, b = f'{O}/{i:05d}.jpg', f'{FR}/{i:05d}.jpg'
                if os.path.exists(a) and not os.path.exists(b): shutil.copy2(a, b); n += 1
    print(f'Przejete gotowe klatki z poprzedniej paczki: {n}', flush=True)
def calibrate(OUT, FR):
    """brightness of the accepted frame v6, measured on the finished frames: middle frame of every shot -> constants per shot, table and contact sheet"""
    global TONE
    import light; from lib import tone; from PIL import Image, ImageDraw; toned(Image.new('RGB', (8, 8)), 0); rows, bad, A = ['ujecie  p5  mediana  p95  nasycenie  wynik'], 0, Image.new('RGB', (12 * 180, -(-len(CUTS) // 12) * 340), '#111'); d = ImageDraw.Draw(A)
    for i, (n, a) in enumerate(CUTS):
        b = CUTS[i + 1][1] if i + 1 < len(CUTS) else DUR; f = f'{FR}/{int((a + b) / 2 * FPS):05d}.jpg'
        if not os.path.exists(f): continue
        im = Image.open(f).convert('RGB').resize((540, 960), Image.BOX); TONE.setdefault(n, {})['tone'] = t = tone.fit(im.resize((120, 213), Image.BOX), light.T(n)); x = tone.apply(im, t); m = tone.measure(x); ok = tone.ok(m, light.T(n)); bad += not ok; rows.append(f"{n:>5} {m[0]:5.0f} {m[1]:6.0f} {m[2]:6.0f}   {m[3]:.2f}   {'OK' if ok else 'POZA'}{'  noc' if n in light.NI else ''}"); A.paste(Image.fromarray(x).resize((180, 320)), (i % 12 * 180, i // 12 * 340 + 20)); d.text((i % 12 * 180 + 4, i // 12 * 340 + 4), n, fill='white'); print(f'\rJasnosc ujec {i + 1}/{len(CUTS)}  ', end='', flush=True)
    rows.append(f'poza zakresem: {bad}'); open(os.path.join(OUT, f'JASNOSC_{EP}.txt'), 'w', encoding='utf-8').write('\n'.join(rows)); A.save(os.path.join(OUT, f'KADRY_{EP}.jpg'), quality=92); print('\n' + '\n'.join(rows), flush=True)
def part(q=None):
    """CZESC=3/6: frames of that part (whole shots side by side, balanced by measured cost); OD / DO: plain frame range"""
    q = q or os.environ.get('CZESC', '1/1'); k, n = (int(x) for x in q.split('/')); assert 1 <= k <= n, q
    if os.environ.get('OD') or os.environ.get('DO'): return range(int(os.environ.get('OD') or 0), min(NF, int(os.environ.get('DO') or NF - 1) + 1))
    if n == 1: return range(NF)
    p = f'{H}/episodes/{EP}_koszt.json'; K = json.load(open(p)) if os.path.exists(p) else {}; name = lambda i: CUTS[max(j for j, (_, a) in enumerate(CUTS) if a <= i / FPS + 1e-6)][0] if CUTS else ''; c = [float(K.get(name(i), 1.)) for i in range(NF)]; T = sum(c); e = [0]; s = 0.
    for i, x in enumerate(c):
        s += x
        while len(e) < n and s >= T * len(e) / n: e.append(i + 1)
    e += [NF] * (n + 1 - len(e)); return range(e[k - 1], e[k])
def frames_dir(OUT, M=None):
    import hashlib, glob; X = importlib.import_module(f'episodes.{EP}_story'); C = dict(samples=int(os.environ.get('PROBKI', {'ep01': 12, 'ep02': 20, 'ep03': 20}.get(EP, 16))), step=int(os.environ.get('CO', 1 if GRADE else 2)))
    h = hashlib.md5(b''.join(open(f, 'rb').read().replace(b'\r\n', b'\n') for f in sorted((q for q in glob.glob(H + '/lib/*.py') if EP == 'ep05' or os.path.basename(q) not in ('sea.py', 'reef.py')), key=os.path.basename) + [f'{H}/episodes/{EP}.py', f'{H}/episodes/{EP}_cues.json'] + ([f'{H}/episodes/{EP}_story.py', f'{H}/episodes/{EP}_light.json'] if CUTS else []))).hexdigest()[:8] + f"_p{C['samples']}_co{C['step']}"; h += '' if os.environ.get('SKALA', '100') == '100' else '_proba' + os.environ['SKALA']; return os.path.join(OUT, f'frames_{EP}_{h}'), C
def join(OUT):
    """all parts are in one folder -> brightness, captions, sound, one MP4 (no scene needed)"""
    FR, C = frames_dir(OUT); miss = [i for i in range(0, NF, C['step']) if not whole(f'{FR}/{i:05d}.jpg')]
    if miss: sys.exit(f'Brakuje {len(miss)} klatek z {NF}, pierwsze: {miss[:9]}  ({FR})')
    if CUTS and os.path.exists(f'{H}/episodes/{EP}_light.json'): calibrate(OUT, FR)
    out = montage(OUT, FR, C['step'], {}); print('\nFILM:', out); return out
def extras(OUT, st, D, shoot):
    """cover and Story card: two clean high-quality stills + lettering"""
    import bpy, numpy as np; from PIL import Image, ImageDraw, ImageFont; import importlib; X = importlib.import_module(f'episodes.{EP}_story').STILLS; bpy.context.scene.eevee.taa_render_samples = 32
    for name, g, L in X:
        t = os.path.join(OUT, 'still.png'); D.cur = None; D.at(g); shoot(t, 'PNG'); im = Image.open(t).convert('RGB'); d = ImageDraw.Draw(im)
        for txt, size, y, fill, box in L:
            f = ImageFont.truetype(H + '/lib/fonts/Baloo2.ttf', size); f.set_variation_by_axes([800]); b = d.textbbox((540, y), txt, font=f, anchor='mm')
            if box: d.rounded_rectangle((b[0] - 34, b[1] - 22, b[2] + 34, b[3] + 22), 34, fill=box); d.text((540, y), txt, font=f, anchor='mm', fill=fill)
            else: d.text((540, y), txt, font=f, anchor='mm', fill=fill, stroke_width=size // 8, stroke_fill='#2a1b2c')
        im.save(os.path.join(OUT, name), quality=95); os.remove(t); print('Gotowe:', name, flush=True)
def accept(OUT, mins=0):
    """the long render starts only after a person has looked at the test frames"""
    if os.environ.get('BEZ_PYTANIA'): return
    print(f'\nCaly film policzy sie w ok. {mins:.0f} min.')
    print(f'\nObejrzyj TEST_{EP[2:]}_1, _2 i _3 w folderze {OUT}.\nDobre: wpisz T i Enter, rusza caly film.  Zle: wpisz N i Enter, nic wiecej sie nie liczy.', flush=True)
    if os.name == 'nt': os.startfile(OUT)
    while True:
        try: a = input('T/N: ').strip().lower()
        except EOFError: a = 'n'
        if a in ('t', 'tak'): return
        if a in ('n', 'nie'): print('Zatrzymane przed renderem. Klatki probne zostaja w folderze.'); sys.exit(3)
def whole(p):
    """a finished JPEG ends with FF D9; a picture cut off by a crash does not"""
    if not os.path.exists(p) or os.path.getsize(p) < 3000: return False
    with open(p, 'rb') as f: f.seek(-2, 2); return f.read() == b'\xff\xd9'
def sid(i): return max((j for j, (_, a) in enumerate(CUTS) if a <= i / FPS + 1e-6), default=0)
def blocks(idx, n=48):
    """frames -> pieces of one shot, at most n frames long (one piece = what a worker takes at a time)"""
    R = []
    for i in idx: R[-1].append(i) if R and i == R[-1][-1] + 1 and sid(i) == sid(R[-1][-1]) and len(R[-1]) < n else R.append([i])
    return R
def queue(Q, FR):
    """shared list of pieces in Q/plan.json ([first, last] ... in the order of work); a piece belongs to the worker that creates its file. STOP file = no new pieces"""
    me = str(os.getpid()); seen = set()
    while True:
        if os.path.exists(f'{Q}/STOP'): return
        plan = json.load(open(f'{Q}/plan.json')); got = None
        for a, b in plan['bloki']:
            if (a, b) in seen: continue
            seen.add((a, b))
            try: fd = os.open(f'{Q}/{a:05d}_{b:05d}', os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, me.encode()); os.close(fd)
            except OSError: continue
            got = [i for i in range(a, b + 1) if not whole(f'{FR}/{i:05d}.jpg')]
            if got: break
        if got: yield got
        elif plan.get('koniec'): return
        else: seen = {x for x in seen if os.path.exists(f'{Q}/{x[0]:05d}_{x[1]:05d}')}; time.sleep(1)
def main(OUT, shoot, gpu_name, anim=None):
    import bpy; M = importlib.import_module(f'episodes.{EP}'); from lib.stage import avatar; from lib import stage; Stage = getattr(M, 'Stage', stage.Stage); X = importlib.import_module(f'episodes.{EP}_story')
    if EP == 'ep01' and not os.path.exists(PRO := os.path.join(OUT, 'PROFILE_v3.png')): print('Zdjecie profilowe...', flush=True); q = Stage(1080, 1080, 32); avatar(q); shoot(PRO, 'PNG'); print('Gotowe:', PRO, flush=True)
    FR, C = frames_dir(OUT); PT = part(); os.makedirs(FR, exist_ok=True); reuse(OUT, FR); SF = FR + '/settings.json'; log = {}; t0 = time.time(); st = Stage(1080, 1920, 12, getattr(M, 'WHO', None)); bpy.context.scene.render.resolution_percentage = int(os.environ.get('SKALA', 100)); hasattr(M, 'extra') and M.extra(st); D = Director(st); log['scena'] = time.time() - t0; ev = bpy.context.scene.eevee; fn = lambda i: f'{FR}/{i:05d}.jpg'; BUD = float(os.environ.get('MINUT', 18)) * 60
    OK_ = FR + '/zaakceptowane.txt'      # measured on GTX 1660 Ti: 0.98 s per frame at 12 samples
    for k, (i, q) in enumerate(getattr(X, 'TEST', []), 1):
        p = os.path.join(OUT, f'TEST_{EP[2:]}_{k}.png')
        if not os.path.exists(OK_): ev.taa_render_samples = 32; D.at(next(c['a'] for c in CUES if c['id'] == i) + q); tt = time.time(); shoot(p, 'PNG'); print(f'Klatka probna: {p}  {time.time() - tt:.1f} s', flush=True)
    if getattr(X, 'TEST', []) and not os.path.exists(OK_): accept(OUT, tt * C['samples'] / 32 * NF / C['step'] / 60); open(OK_, 'w').write('ok')
    ev.taa_render_samples = C['samples']; step = C['step']; todo = [i for i in PT if i % step == 0 and not whole(fn(i))]; print(f"Karta: {gpu_name()}\nKlatek do policzenia: {len(todo)} z {len(PT)} (klatki {PT[0]}-{PT[-1]}, {C['samples']} probek, co {step}. klatka)", flush=True); t = time.time()
    COST = {}; Q = os.environ.get('KOLEJKA')
    if Q:      # a worker of budzet.py: takes pieces from the shared list until it is empty
        from lib import cache; cache.save(); print('Karta:', gpu_name(), flush=True); open(f'{Q}/gotowy_{os.getpid()}', 'w').write(gpu_name()); f = open(f'{Q}/tempo_{os.getpid()}.txt', 'a', buffering=1)
        for r_ in queue(Q, FR):
            t1 = time.time(); D.at(r_[0] / FPS); f.write(f'P {r_[0]} {time.time() - t1:.3f}\n'); anim(FR, r_, FPS, D, lambda i, dt: f.write(f'K {i} {dt:.3f}\n'), lambda i: not whole(fn(i)))
            for i in r_:
                if not whole(fn(i)): D.cur = None; D.at(i / FPS); shoot(fn(i))
        cache.save(); print('ROBOTNIK GOTOWY', flush=True); return
    if anim and CUTS and step == 1 and os.environ.get('CIAGLY', '1') != '0':      # one unbroken run per shot; resumes at the first missing frame
        sh = lambda i: max(j for j, (_, a) in enumerate(CUTS) if a <= i / FPS + 1e-6); R_ = []; done = [0]
        for i in todo: R_[-1].append(i) if R_ and i == R_[-1][-1] + 1 and sh(i) == sh(R_[-1][-1]) else R_.append([i])
        def tick(i, dt):
            done[0] += 1; COST.setdefault(CUTS[sh(i)][0], []).append(dt)
            if done[0] % 5 == 0: r = (time.time() - t) / done[0]; sys.stderr.write(f'\r{done[0]}/{len(todo)}  {r:.2f} s/klatke  zostalo {(len(todo) - done[0]) * r / 60:.1f} min   '); sys.stderr.flush()
        for r_ in R_: D.at(r_[0] / FPS); anim(FR, r_, FPS, D, tick, lambda i: not whole(fn(i)))
        todo_ = [i for i in todo if not whole(fn(i))]      # anything that failed is tried again one by one
    else: todo_ = todo
    for k, i in enumerate(todo_):
        for pr in range(3):
            try: t1 = time.time(); q = D.at(i / FPS); shoot(fn(i)); COST.setdefault(str(q), []).append(time.time() - t1); break
            except RuntimeError as e:
                if pr == 2: raise
                D.cur = None
        if k % 5 == 4: r = (time.time() - t) / (k + 1); print(f'\r{k + 1}/{len(todo)}  {r:.2f} s/klatke  zostalo {(len(todo) - k - 1) * r / 60:.1f} min   ', end='', flush=True)
    from lib import cache; cache.save(); log['render'] = time.time() - t; json.dump(COST, open(f'{FR}/czas_{PT[0]:05d}.json', 'w')); miss = [i for i in PT if i % step == 0 if not os.path.exists(fn(i))]
    if miss: raise RuntimeError(f'Brakuje klatek: {miss[:9]}')
    print('\ns/klatke wg ujec:', {k: round(sum(v) / len(v), 2) for k, v in COST.items()})
    if os.environ.get('CZESC') or any(not os.path.exists(fn(i)) for i in range(0, NF, step)): print(f'\nCZESC GOTOWA: klatki {PT[0]}-{PT[-1]} w {FR}'); return
    t = time.time(); out = join(OUT) if CUTS else montage(OUT, FR, step, log); log['montaz'] = time.time() - t; log['razem'] = time.time() - t0
    extras(OUT, st, D, shoot); import imageio_ffmpeg; r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-i', out], capture_output=True, text=True, errors='replace').stderr; i = [l.strip() for l in r.splitlines() if 'Duration' in l or 'Stream' in l]; L = [f'{k}: {v:.1f} s' for k, v in log.items()] + [f"{len(todo)} klatek, {log['render'] / max(1, len(todo)):.2f} s na klatke, {C}", 'Karta: ' + gpu_name()] + i; open(os.path.join(OUT, 'TIMES_FILM.txt'), 'w', encoding='utf-8').write('\n'.join(L)); print('\n'.join(L)); print('\nFILM:', out)
