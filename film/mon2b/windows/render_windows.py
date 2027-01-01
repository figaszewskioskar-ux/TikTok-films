"""Render odc. 2 na karcie NVIDIA (Windows). Wznawialny: gotowe klatki są pomijane. Uruchamia go render_windows.bat.
   python render_windows.py            cały film 1080×1920, 24 kl./s
   python render_windows.py szybko     to samo w 12 kl./s (kontrola)"""
import os, sys, json, time, subprocess, glob, shutil, math
TU = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(TU, 'film', 'mon2b'); KL = os.path.join(M, 'klatki'); LOG = os.path.join(TU, 'logi'); os.makedirs(LOG, exist_ok=True); os.makedirs(KL, exist_ok=True)
KROK = 2 if 'szybko' in sys.argv else 1; NARAZ = int(os.environ.get('NARAZ', 2)); SZ = os.environ.get('SZ', '1080'); PY = os.environ.get('PY_BLENDER', sys.executable)
if os.name == 'nt':
    import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)   # komputer nie zaśnie w trakcie
    import imageio_ffmpeg; b = os.path.join(TU, 'narzedzia', 'bin'); os.makedirs(b, exist_ok=True); f = os.path.join(b, 'ffmpeg.exe')
    if not os.path.exists(f): shutil.copy(imageio_ffmpeg.get_ffmpeg_exe(), f)
    os.environ['PATH'] = b + os.pathsep + os.environ['PATH']
sys.path.insert(0, M); from plan import PLAN, KON, POCZ
U = {n: (a, b) for n, a, b in PLAN}; U['Y28x'] = U['Y28']
if os.environ.get('UJECIA'): U = {k: U[k] for k in os.environ['UJECIA'].split(',')}
def ile(n):
    """(gotowe, potrzebne) klatki ujęcia"""
    D = os.path.join(KL, n)
    if n in ('Y28', 'Y28x'): return int(os.path.exists(D + '/opis.json') and os.path.exists(D + '/tlo.png')), 1
    a, b = U[n]; i0, i1 = math.ceil(a * 24 - 1e-6), math.ceil((b - 1e-6) * 24 - 1e-4); L = range(i0, i1, KROK); return sum(os.path.exists(f'{D}/{i:05d}.png') for i in L) if os.path.exists(D + '/opis.json') else 0, len(L)
NOWE = dict(N06=2, Y41=2, Y43=2, Y24=2, Y25=2, Y30=2, Y30b=2)   # ujęcia poprawione po pierwszej paczce
def odswiez():
    """kasuje tylko klatki ujęć, które zmieniły się w nowej paczce (raz, potem zostaje znacznik wersji)"""
    for n, w in NOWE.items():
        D = os.path.join(KL, n); f = os.path.join(D, 'wersja.txt')
        if os.path.exists(f) and open(f).read().strip() == str(w): continue
        for p in glob.glob(D + '/*.png') + glob.glob(D + '/opis.json'): os.remove(p)
        os.makedirs(D, exist_ok=True); open(f, 'w').write(str(w)); print('Przeliczam od nowa ujęcie', n, flush=True)
def start(n):
    e = dict(os.environ, KL=KL, GPU='1', PR='3', KROK=str(KROK), SZ=SZ, TR=os.environ.get('TR', '3'), SZYBKO='1', PYTHONUTF8='1'); e.pop('PYTHONPATH', None); return subprocess.Popen([PY, 'kadry.py', 'film', n], cwd=M, env=e, stdout=open(os.path.join(LOG, n + '.log'), 'w', encoding='utf-8'), stderr=subprocess.STDOUT)
suma = lambda: [sum(x) for x in zip(*(ile(n) for n in U))]
def main():
    odswiez()
    K = [n for n in U if ile(n)[0] < ile(n)[1]]; P = {}; proby = {}; t0 = time.time(); g0, N = suma(); karta = False; print(f'Ujęć do policzenia: {len(K)} z {len(U)}, klatek: {N - g0} z {N}', flush=True)
    while K or P:
        while K and len(P) < NARAZ: n = K.pop(0); P[n] = start(n); time.sleep(4)
        for n, p in list(P.items()):
            if p.poll() is None: continue
            del P[n]; a, b = ile(n)
            if a < b:
                proby[n] = proby.get(n, 0) + 1
                if proby[n] < 3: K.append(n); print(f'\n{n}: przerwane, spróbuję jeszcze raz', flush=True)
                else: print(f'\n{n}: nie udało się 3 razy, szczegóły w logi/{n}.log', flush=True)
        if not karta:
            for f in glob.glob(LOG + '/*.log'):
                for l in open(f, encoding='utf-8', errors='replace'):
                    if l.startswith('GPU') and os.path.getmtime(f) > t0: print('\nLiczy:', l.strip(), flush=True); karta = True; break
                if karta: break
        g, N = suma(); dt = time.time() - t0; r = (g - g0) / dt if g > g0 else 0; print(f'\r{g}/{N} klatek ({g / N:.0%})' + (f', {1 / r:.1f} s na klatkę, zostało ok. {(N - g) / r / 60:.0f} min   ' if r else '   '), end='', flush=True); time.sleep(5)
    zle = [n for n in U if ile(n)[0] < ile(n)[1]]
    if zle: print('\nBrakuje ujęć:', *zle, '\nUruchom skrypt jeszcze raz. Gotowe klatki zostają.'); return 1
    if os.environ.get('UJECIA'): print('\nUjęcia gotowe (bez montażu).'); return 0
    print('\nMontaż i dźwięk (kilka minut)…', flush=True); s = os.path.join(TU, 'surowy.mp4'); w = os.path.join(TU, 'MONITORING_02.mp4'); subprocess.check_call([sys.executable, 'montaz.py', KL, s, '1080'], cwd=M, env=dict(os.environ, PYTHONUTF8='1')); subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-i', s, '-c:v', 'libx264', '-preset', 'medium', '-b:v', '7800k', '-maxrate', '12000k', '-bufsize', '16000k', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', w]); print('\nGOTOWE:', w); return 0
if __name__ == '__main__': sys.exit(main())
