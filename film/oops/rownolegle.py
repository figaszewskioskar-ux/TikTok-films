"""N processes on one computer share the episode (each its own CZESC=k/N), then one MP4 is put together.   python rownolegle.py 2
Finished frames are never lost: run it again and it goes on."""
import os, sys, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); N = int(sys.argv[1]) if len(sys.argv) > 1 else 2; OUT = os.environ.get('OOPS_OUT') or ('C:\\film_en' if os.name == 'nt' else os.path.join(H, 'out')); os.makedirs(OUT, exist_ok=True)
def go(k): f = open(os.path.join(OUT, f'czesc_{k}.log'), 'ab'); return subprocess.Popen([sys.executable, os.path.join(H, 'render_en.py'), 'film'], cwd=H, stdout=f, stderr=f, env=dict(os.environ, CZESC=f'{k}/{N}', BEZ_PYTANIA='1'))
P = {k: go(k) for k in range(1, N + 1)}; tries = dict.fromkeys(P, 1); sys.path.insert(0, H); import film
FR, _ = film.frames_dir(OUT); cnt = lambda: sum(f[:5].isdigit() and f.endswith('.jpg') and len(f) == 9 for f in os.listdir(FR)) if os.path.isdir(FR) else 0; t0 = time.time(); n0 = cnt()
try:
    while P:
        time.sleep(10)
        for k, p in list(P.items()):
            if p.poll() is None: continue
            if p.returncode == 0: del P[k]
            elif tries[k] < 3: tries[k] += 1; print(f'\nCzesc {k}: wznowienie', flush=True); P[k] = go(k)
            else: print(f'\nCzesc {k} nie dziala, zobacz czesc_{k}.log'); raise SystemExit(1)
        n = cnt(); r = (time.time() - t0) / max(1, n - n0); print(f'\r{n}/{film.NF} klatek  {r:.2f} s/klatke  zostalo ok. {(film.NF - n) * r / 60:.0f} min   ', end='', flush=True)
finally:
    for p in P.values(): p.poll() is None and p.terminate()
raise SystemExit(subprocess.call([sys.executable, os.path.join(H, 'render_en.py'), 'zloz'], cwd=H))
