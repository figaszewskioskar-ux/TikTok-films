"""One episode inside 60 minutes, from start to the finished MP4.
   python budzet.py                 measure -> forecast -> (PC, or PC + Kaggle) -> MP4 -> one number: the total time.  If the forecast is over the limit it stops BEFORE the render and says what is missing.
   python budzet.py test-kaggle     10 frames on Kaggle (2x T4), compared with the same frames from the PC; remembers the speed of Kaggle
Environment: EP, OOPS_OUT, N (Blenders at once on this card, default 2), LIMIT (minutes of the forecast, default 45), BEZ_KAGGLE=1"""
import os, sys, json, time, subprocess, glob, zipfile, shutil, re, threading, statistics
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); EP = os.environ.setdefault('EP', 'ep03'); import film
OUT = os.environ.setdefault('OOPS_OUT', 'C:\\film_en' if os.name == 'nt' else os.path.join(H, 'out'));  LIMIT = float(os.environ.get('LIMIT', 45)); HARD = 60.; FR, C = film.frames_dir(OUT); TAG = os.path.basename(FR); MEMO = os.path.join(OUT, 'budzet_pomiar.json'); REPO = 'https://github.com/figaszewskioskar-ux/TikTok-films'; SLUG = 'oops-klatki'
T0 = time.time(); LOG = None
def say(*a):
    x = f"[{(time.time() - T0) / 60:5.1f} min] " + ' '.join(map(str, a)); print(x, flush=True); LOG and LOG.write(x + '\n')
def memo(**k): m = json.load(open(MEMO)) if os.path.exists(MEMO) else {}; m.update(k); k and json.dump(m, open(MEMO, 'w'), indent=1); return m
N = int(os.environ.get('N') or memo().get('n', 2)); have = lambda i: film.whole(f'{FR}/{i:05d}.jpg'); name = lambda i: film.CUTS[film.sid(i)][0]
def repl(a, b):
    """os.replace, patient: on Windows somebody may be reading the file this very moment"""
    for k in range(40):
        try: return os.replace(a, b)
        except PermissionError: time.sleep(.05)
    os.replace(a, b)
def missing(idx=None): return [i for i in (range(film.NF) if idx is None else idx) if not have(i)]
# ---------- speed
def weights():
    """relative cost of a frame of every shot: measured on the last run of this episode, else the table in the repository, else all the same"""
    w = memo().get('wagi_' + EP); p = f'{H}/episodes/{EP}_koszt.json'; return w or (json.load(open(p)) if os.path.exists(p) else {})
class Speed:
    def __init__(s, Q): s.Q = Q; s.w = weights(); s.d = float(sum(s.w.values()) / len(s.w)) if s.w else 1.; s.f = {}; s.p = []; s.read()
    def cost(s, i): return float(s.w.get(name(i), s.d))
    def read(s):
        """P = preparation of a piece, K = a frame.  The first piece of every Blender also builds light meshes and shaders, so it does not count; the first frame of a piece loads the scene to the card"""
        s.f = {}; s.p = []; g = []
        for f in glob.glob(s.Q + '/tempo_*.txt'):
            n = 0; first = False
            for l in open(f):
                q = l.split()
                if len(q) < 3: continue
                if q[0] == 'P':
                    n += 1; first = True
                    if n > 1: s.p.append(float(q[2]))
                elif first: first = False; n > 1 and g.append((int(q[1]), float(q[2])))
                else: s.f[int(q[1])] = float(q[2])
        k = s.factor(); s.pr = (statistics.median(s.p) if s.p else 2.) + (max(0., statistics.median([d - s.cost(i) * k for i, d in g])) if g and k else 0.); return s
    def factor(s):
        """seconds per unit of cost for one Blender, while N of them work"""
        r = [d / s.cost(i) for i, d in s.f.items()]; return sum(r) / len(r) if r else None
    def minutes(s, idx, n):
        k = s.factor(); return None if not k else (sum(s.cost(i) for i in idx) * k + s.pr * len(film.blocks(idx))) / n / 60
    def shots(s):
        D = {}; [D.setdefault(name(i), []).append(d) for i, d in s.f.items()]; return {k: round(sum(v) / len(v), 3) for k, v in D.items()}
# ---------- this computer
class Here:
    def __init__(s, Q):
        [shutil.rmtree(q, ignore_errors=True) for q in glob.glob(Q + '_*')]; s.Q = Q = f'{Q}_{os.getpid()}'; os.makedirs(Q, exist_ok=True); os.makedirs(FR, exist_ok=True); open(FR + '/zaakceptowane.txt', 'w').write('ok'); s.plan = []; s.P = {}; s.tries = {}
    def write(s, blocks, last): s.plan = [[b[0], b[-1]] for b in blocks]; json.dump(dict(bloki=s.plan, koniec=last), open(s.Q + '/plan.tmp', 'w')); repl(s.Q + '/plan.tmp', s.Q + '/plan.json')
    def go(s, k): s.P[k] = subprocess.Popen([sys.executable, os.path.join(H, 'render_en.py'), 'film'], cwd=H, stdout=open(os.path.join(OUT, f'blender_{k}.log'), 'ab'), stderr=subprocess.STDOUT, env=dict(os.environ, KOLEJKA=s.Q, BEZ_PYTANIA='1')); s.tries[k] = s.tries.get(k, 0) + 1
    def free(s, pid): [os.remove(f) for f in glob.glob(s.Q + '/?????_?????') if open(f).read() == str(pid)]
    def watch(s):
        for k, p in list(s.P.items()):
            if p.poll() is None: continue
            del s.P[k]; s.free(p.pid)
            if p.returncode:
                if s.tries[k] < 4: say(f'Blender {k} przerwal prace (kod {p.returncode}), wznawiam; jego klatki wracaja do kolejki'); s.go(k)
                elif not s.P: raise SystemExit(f'Blender nie dziala: {OUT}/blender_{k}.log')
                else: say(f'Blender {k} nie dziala, dalej licza pozostale')
    def todo(s):
        """frames of pieces nobody has taken yet"""
        return {i for a, b in s.plan if not os.path.exists(f'{s.Q}/{a:05d}_{b:05d}') for i in range(a, b + 1)}
    def busy(s):
        """frames some Blender is working on right now: nobody else should get them"""
        L = {str(p.pid) for p in s.P.values() if p.poll() is None}; B = {}
        for f in glob.glob(s.Q + '/?????_?????'):
            try: k = open(f).read(); t = os.path.getmtime(f)
            except OSError: continue
            if k in L and t >= B.get(k, (0,))[0]: B[k] = (t, f)      # only the newest piece of each: the older ones are behind it
        return {i for _, f in B.values() for i in range(int(os.path.basename(f)[:5]), int(os.path.basename(f)[6:]) + 1)}
    def stop(s, sec=0):
        """no new pieces; up to sec seconds to finish the one in work, so that no picture is cut in half"""
        open(s.Q + '/STOP', 'w').close(); t = time.time()
        while time.time() - t < sec and any(p.poll() is None for p in s.P.values()): time.sleep(.3)
        [p.terminate() for p in s.P.values() if p.poll() is None]; [p.wait() for p in s.P.values()]; s.P = {}
# ---------- Kaggle
def kg(*a, **k): c = os.environ.get('KAGGLE_CMD'); return subprocess.run([*(c.split('|') if c else [sys.executable, '-m', 'kaggle']), *a], capture_output=True, text=True, errors='replace', env=dict(os.environ, PYTHONUTF8='1'), **k)
def git(*a):
    try: return subprocess.run(['git', '-C', H, *a], capture_output=True, text=True).stdout.strip()
    except FileNotFoundError: return ''
class Kaggle:
    def __init__(s): s.user = None; s.why = ''; s.st = ''; s.t = 0; s.on = False; s.idx = []
    def ready(s):
        d = os.path.join(os.path.expanduser('~'), '.kaggle')
        if os.environ.get('BEZ_KAGGLE'): s.why = 'Kaggle wylaczony (BEZ_KAGGLE=1)'; return False
        if not os.environ.get('KAGGLE_CMD'):
            if not (os.path.exists(d + '/kaggle.json') or os.path.exists(d + '/access_token') or os.environ.get('KAGGLE_API_TOKEN')): s.why = f'brak dostepu do Kaggle: na kaggle.com -> Settings -> API utworz token i zapisz plik w {d}'; return False
            if subprocess.run([sys.executable, '-c', 'import kaggle.cli'], capture_output=True).returncode and subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'kaggle']).returncode: s.why = 'nie udalo sie zainstalowac programu kaggle'; return False
        r = kg('config', 'view'); m = re.search(r'username: (\S+)', r.stdout); s.user = m and m[1]
        if not s.user or s.user == 'None': s.why = 'Kaggle nie przyjal tokenu: ' + (r.stderr or r.stdout)[-200:]; return False
        s.sha = os.environ.get('SHA') or git('rev-parse', 'HEAD')
        if not s.sha: s.why = 'folder z kodem nie jest kopia z gita, wiec Kaggle nie wie, ktora wersje pobrac (pobierz kod przez git clone; potrzebny jest program git)'; return False
        if not os.environ.get('SHA') and git('status', '--porcelain', '-uno', '--', 'lib', 'episodes', 'kaggle', 'film.py', 'render_en.py', 'egl_check.py'): s.why = 'kod na tym komputerze ma niezapisane zmiany, Kaggle policzylby co innego (git stash albo commit + push)'; return False
        if not os.environ.get('SHA') and not git('branch', '-r', '--contains', s.sha): s.why = 'tej wersji kodu nie ma jeszcze na GitHubie (git push)'; return False
        return True
    def push(s, blocks, minut, env=None):
        D = os.path.join(OUT, 'kaggle_wyslane'); shutil.rmtree(D, ignore_errors=True); os.makedirs(D); import importlib.metadata as im
        try: v = im.version('bpy')
        except Exception: v = '4.5.18'
        s.id = f'{time.time():.0f}'; Z = dict(id=s.id, repo=REPO, sha=s.sha, ep=EP, tag=TAG, bpy=v, bloki=[[b[0], b[-1]] for b in blocks], minut=minut, env=dict({k: os.environ[k] for k in ('PROBKI', 'SKALA') if k in os.environ}, **(env or {})))
        src = open(H + '/kaggle/klatki.py', encoding='utf-8').read().replace('\nZ = {}\n', f'\nZ = {json.dumps(Z)}\n', 1); open(D + '/klatki.py', 'w', encoding='utf-8').write(src)
        json.dump(dict(id=f'{s.user}/{SLUG}', title=SLUG, code_file='klatki.py', language='python', kernel_type='script', is_private=True, enable_gpu=True, enable_internet=True, machine_shape='NvidiaTeslaT4', dataset_sources=[], competition_sources=[], kernel_sources=[]), open(D + '/kernel-metadata.json', 'w'))
        r = kg('kernels', 'push', '-p', D, '--accelerator', 'NvidiaTeslaT4', '-t', str(int(minut * 60 + 900)))
        if r.returncode or 'error' in (r.stdout + r.stderr).lower(): s.why = 'Kaggle nie przyjal zadania: ' + (r.stdout + r.stderr)[-300:]; return False
        s.idx = [i for b in blocks for i in b]; s.on = True; s.t = time.time(); s.t1 = time.time(); return True
    def check(s):
        """-> None while it works, True when frames came back, False when it failed"""
        if getattr(s, 'th', None):      # downloading in the background, the Blenders here are still looked after
            if s.th.is_alive(): return None
            s.th = None; s.on = s.got is None; return s.got
        if time.time() - s.t < float(os.environ.get('KAGGLE_CO', 20)): return None
        s.t = time.time(); r = kg('kernels', 'status', f'{s.user}/{SLUG}'); m = re.search(r'status "([^"]+)"', r.stdout); st = (m[1] if m else '').split('.')[-1].lower(); s.bad = 0 if st else getattr(s, 'bad', 0) + 1
        if s.bad and s.bad % 5 == 0: say('Kaggle nie odpowiada:', (r.stderr or r.stdout).strip()[-200:])
        if st and st != s.st: say('Kaggle:', st); s.st = st
        if st in ('complete', 'error') or 'cancel' in st:
            def work():
                for k in range(3):
                    s.got = s.fetch()
                    if s.got is not False: return
                    time.sleep(5)
            s.got = False; s.th = threading.Thread(target=work, daemon=True); s.th.start()
    def fetch(s):
        """True: our frames; False: nothing usable; None: this is still the result of an older task"""
        D = os.path.join(OUT, 'kaggle_wynik'); shutil.rmtree(D, ignore_errors=True); os.makedirs(D, exist_ok=True); r = kg('kernels', 'output', f'{s.user}/{SLUG}', '-p', D); z = D + '/klatki.zip'; j = D + '/wynik.json'
        if not os.path.exists(z) or not os.path.exists(j): s.why = f'Kaggle nie oddal klatek, log jest w {D}'; return False
        try: s.res = json.load(open(j)); zipfile.ZipFile(z).close()
        except (ValueError, zipfile.BadZipFile): s.why = 'pobieranie z Kaggle sie urwalo'; return False
        s.dir = D
        if s.res.get('id') != s.id: return None
        if s.res['tag'] != TAG: s.why = 'Kaggle policzyl inna wersje scen: ' + s.res['tag']; return False
        return True
    def unpack(s, to):
        n = 0; os.makedirs(to, exist_ok=True)
        with zipfile.ZipFile(s.dir + '/klatki.zip') as z:
            for f in z.namelist():
                if re.fullmatch(r'\d{5}\.jpg', f) and not film.whole(f'{to}/{f}'): 
                    with open(f'{to}/{f}.part', 'wb') as q: q.write(z.read(f))
                    try: repl(f'{to}/{f}.part', f'{to}/{f}'); n += 1
                    except PermissionError: pass      # a Blender here is writing this very frame
        return n
    def learn(s):
        """seconds per unit of cost on one T4 and the time until the first frame, for the next forecast"""
        D = os.path.join(OUT, 'kaggle_tempo'); shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
        for k, L in s.res['tempo'].items(): open(f'{D}/tempo_{os.path.basename(k)[:20].replace("tempo_", "").replace(".txt", "")}.txt', 'w').write('\n'.join(' '.join(map(str, l)) for l in L))
        q = Speed(D); k = q.factor()
        if k: memo(kaggle=dict(k=k, start=s.res['start'] + 90, karty=s.res['karty'], prep=q.pr, czekanie=max(30, time.time() - s.t1 - s.res['razem'])))
def probes(n=5):
    """real frames of the film, nothing is wasted: with known costs from the four heaviest shots, otherwise from eight shots spread evenly over the film"""
    S = Speed('/nic'); T = range(len(film.CUTS)); R = []; fr = lambda k: int(film.CUTS[k][1] * film.FPS + .999)
    K = sorted(T, key=lambda k: -S.cost(fr(k) + 1))[:4] if S.w else [T[int((j + .5) * len(T) / 8)] for j in range(8)]
    for k in [K[0], *K]:      # the first piece of every Blender is only a warm-up
        u = {i for b in R for i in b}; a = fr(k); b = [i for i in range(a, min(film.NF, a + 3 * n)) if film.sid(i) == k and not have(i) and i not in u][:n]
        if len(b) > 2 and b[-1] - b[0] == len(b) - 1: R.append(b)
    return R
def montage_minutes(): return memo().get('montaz_min', 6.)
def wait(H_, cond):
    while not cond():
        H_.watch(); time.sleep(1)
DOWN = 1.5 / 1000      # minutes to fetch one frame from Kaggle (assumed: 0.7 MB a frame, 8 MB/s)
def split(todo, S, K, el):
    """frames (taken from the end) for Kaggle so that both finish together; -> (here, there, minutes)"""
    B = film.blocks(todo); k = K['k'] / K['karty']; off = (K['start'] + K['czekanie']) / 60; best = None; tot = S.minutes(todo, N)
    for j in range(len(B) + 1):
        h = [i for b in B[:j] for i in b]; g = B[j:]; x = S.minutes(h, N) if h else 0.; y = off + sum(S.cost(i) for b in g for i in b) * k / 60 + K['prep'] * len(g) / K['karty'] / 60 + DOWN * sum(map(len, g)) if g else 0.; m = max(x, y)
        if best is None or m < best[2]: best = (h, g, m, y)
    return best
def run():
    global LOG; os.makedirs(OUT, exist_ok=True); LOG = open(os.path.join(OUT, f'BUDZET_{EP}.txt'), 'a', encoding='utf-8', buffering=1); say(f'--- {EP}, wersja scen {TAG}, {film.NF} klatek, {N} x Blender na tym komputerze'); snd = subprocess.Popen([sys.executable, os.path.join(H, 'sound.py'), EP], cwd=H, stdout=subprocess.DEVNULL) if os.path.exists(H + '/sound.py') and not os.environ.get('BEZ_DZWIEKU') else None
    Q = os.path.join(OUT, 'kolejka'); Hr = Here(Q); K = Kaggle(); ok = False; left0 = len(missing())
    try:
        if left0:
            pr = probes() or film.blocks(missing(), 5)[:4]; Hr.write(pr, False); [Hr.go(k) for k in range(N)]; say('Buduje scene i mierze', sum(map(len, pr)), 'klatek z ujec:', ', '.join(name(b[0]) for b in pr)); flat = [i for b in pr for i in b]; wait(Hr, lambda: not missing(flat)); S = Speed(Hr.Q); el = (time.time() - T0) / 60; todo = missing(); M = montage_minutes(); pc = S.minutes(todo, N) or 0.
            say(f'Pomiar: {S.shots()} s/klatke w kazdym z {N} Blenderow; przygotowanie {S.pr:.1f} s na kawalek'); fc = el + pc + M; say(f'PROGNOZA sam PC: {fc:.0f} min (do teraz {el:.0f} + klatki {pc:.0f} + montaz {M:.0f})'); here, there = todo, []; kin = None
            if fc > LIMIT:
                mem = memo().get('kaggle'); rd = K.ready()
                if not rd or not mem: say(f'STOP przed renderem: limit to {LIMIT:.0f} min, a sam PC potrzebuje {fc:.0f} min.'); say('Brakuje:', K.why if not rd else 'pomiaru Kaggle - uruchom raz: ODCINEK_60MIN.bat ' + EP + ' test-kaggle'); return 2
                here, g, m, y = split(todo, S, mem, el); fc = el + m + M; say(f'PROGNOZA PC + Kaggle: {fc:.0f} min (PC {len(here)} klatek, Kaggle {len(todo) - len(here)})')
                if fc > LIMIT: say(f'STOP przed renderem: nawet z Kaggle wychodzi {fc:.0f} min, limit {LIMIT:.0f}. Brakuje ok. {(fc - LIMIT) / max(1, fc - el - M) * 100:.0f}% mocy: druga karta albo lzejsze ujecia: {", ".join(sorted(set(map(name, todo)), key=lambda n: -float(S.w.get(n, S.d)))[:6])}'); return 2
                if g:
                    if not K.push(g, y - DOWN * sum(map(len, g)) + 2): say('STOP przed renderem:', K.why); return 2
                    there = [i for b in g for i in b]; kin = time.time() + (y + 4) * 60; say('Kaggle dostal klatki', there[0], '-', there[-1])
            Hr.write(film.blocks(here), not there); last = warn = 0; t1 = time.time(); n1 = len(missing())
            while True:
                Hr.watch(); m = missing()
                if not m: break
                if K.on:
                    r = K.check()
                    if r: say('Kaggle oddal', K.unpack(FR), 'klatek'); K.learn(); m = missing()
                    late = K.on and time.time() > kin
                    if r is not None or late: say('Kaggle ' + ('skonczyl' if r else 'nie oddal klatek (' + K.why + ')' if r is False else 'sie spoznia') + ', reszte liczy PC'); kin = kin + 1e9; z = Hr.busy(); Hr.write(film.blocks([i for i in m if i not in z]), False); K.help = 0 if K.on else 1
                    elif not [i for i in here if not have(i)] and not getattr(K, 'help', 0): K.help = 1; say('PC skonczyl swoje, zaczyna od konca czesci Kaggle'); z = Hr.busy(); Hr.write(film.blocks([i for i in m if i not in z])[::-1], False)      # Kaggle goes from the front, this computer from the back
                elif not set(m) & (Hr.busy() | Hr.todo()): z = Hr.busy(); [os.remove(f) for f in glob.glob(Hr.Q + '/?????_?????') if set(range(int(os.path.basename(f)[:5]), int(os.path.basename(f)[6:]) + 1)) & set(m)]; Hr.write(film.blocks(m), False); Hr.tries = {}; [Hr.go(k) for k in range(N) if k not in Hr.P]      # something slipped through: once more
                if time.time() - last > float(os.environ.get('CO_ILE', 60)):
                    last = time.time(); S.read(); mine = [i for i in m if not (K.on and i in set(there))]; e = (time.time() - T0) / 60; end = e + max((S.minutes(mine, N) or 0.) if mine else 0., (kin - time.time()) / 60 if K.on and kin < time.time() + 1e8 else 0.) + M; say(f'{film.NF - len(m)}/{film.NF} klatek, tempo {(time.time() - t1) / max(1, n1 - len(m)):.2f} s/klatke, koniec w {end:.0f}. minucie')
                    if end > HARD and not warn: warn = 1; say(f'UWAGA: przy tym tempie limit {HARD:.0f} min zostanie przekroczony')
                time.sleep(1)
            S.read()
        if left0 and len(S.shots()) > .6 * len(film.CUTS):      # remembers the cost of the shots only after a nearly whole episode
            w = weights(); w = dict({k: float(v) for k, v in w.items()}); f = S.factor() or 1.; w.update({k: v / f for k, v in S.shots().items()}); memo(**{'wagi_' + EP: {k: round(v, 3) for k, v in w.items()}})
        ok = True
    finally: Hr.stop(60 if ok else 0)
    if missing(): say('Brakuje jeszcze', len(missing()), 'klatek, uruchom plik ponownie'); return 1
    if snd and snd.wait(): say('Dzwiek sie nie udal'); return 1
    say('Montaz ...'); t = time.time(); r = subprocess.call([sys.executable, os.path.join(H, 'render_en.py'), 'zloz'], cwd=H)
    if r: say('Montaz sie nie udal'); return 1
    memo(montaz_min=(time.time() - t) / 60 * 1.1); T = (time.time() - T0) / 60; say(f'CALKOWITY CZAS OD STARTU DO MP4: {T:.1f} min  ({"w limicie" if T <= HARD else "PONAD LIMIT"} {HARD:.0f} min, {left0} klatek policzonych w tym przebiegu)'); return 0
def test_kaggle():
    import numpy as np; from PIL import Image; K = Kaggle(); os.makedirs(OUT, exist_ok=True)
    if not K.ready(): say('Brakuje:', K.why); return 2
    S = Speed('/nic'); B = [b[:5] for b in (film.blocks(film.part('2/3'))[0], film.blocks(film.part('3/3'))[-1])]      # CZESC 2/3 for card 0, 3/3 for card 1
    if not K.push(B, 25): say(K.why); return 1
    say('Wyslane 10 klatek:', B, '- pierwsze uruchomienie trwa zwykle kilka-kilkanascie minut'); r = None
    while r is None:
        time.sleep(2); r = K.check()
        if time.time() - K.t1 > 2700: say('NIE UDALO SIE: Kaggle nie odpowiedzial przez 45 minut'); return 1
    if not r: say('NIE UDALO SIE:', K.why); return 1
    D = os.path.join(OUT, 'kaggle_klatki'); shutil.rmtree(D, ignore_errors=True); n = K.unpack(D); K.learn(); flat = [i for b in B for i in b]; say(f"Kaggle oddal {n} z 10 klatek, {K.res['karty']} karty, start {K.res['start']} s"); bad = n != 10
    for i in flat:
        im = Image.open(f'{D}/{i:05d}.jpg') if os.path.exists(f'{D}/{i:05d}.jpg') else None; bad |= im is None or im.size != (1080, 1920) and not os.environ.get('SKALA')
        if im is not None and have(i): d = float(np.abs(np.asarray(im.convert('RGB')).astype('f') - np.asarray(Image.open(f'{FR}/{i:05d}.jpg').convert('RGB'))).mean()); bad |= d > 1; say(f'klatka {i}: {im.size}, roznica wobec PC {d:.2f}/255')
        elif im is not None: say(f'klatka {i}: {im.size}, na PC jeszcze jej nie ma, wiec bez porownania')
    say('TEST KAGGLE:', 'ZLE' if bad else 'OK'); return int(bad)
if __name__ == '__main__': sys.exit(test_kaggle() if sys.argv[1:2] == ['test-kaggle'] else run())
