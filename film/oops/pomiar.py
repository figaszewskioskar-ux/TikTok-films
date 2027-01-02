"""Honest measurement on this computer (GTX 1660 Ti): real frames of shots 1, 15, 38, 65 (ep04: 1, 2, 30, 51) at 1080x1920 with the samples of the episode (16 from ep04 on), one Blender and two Blenders at once, difference to the old frames,
and - only for comparison - 75% size (810x1440) enlarged with Lanczos.   python pomiar.py      -> POMIAR.txt; remembers how many Blenders are the fastest for budzet.py
STARE = folder with the frames of the previous render (default frames_ep03_2d5a327a_p20_co1 in OOPS_OUT)"""
import os, sys, json, time, shutil
import budzet as B, film
import numpy as np; from PIL import Image
SH = os.environ.get('UJECIA', '1,15,38,65' if B.EP == 'ep03' else '1,2,30,51').split(','); K = int(os.environ.get('ILE', 5)); OLD = os.environ.get('STARE', os.path.join(B.OUT, 'frames_ep03_2d5a327a_p20_co1')); L = []
def say(*a): x = ' '.join(map(str, a)); print(x, flush=True); L.append(x); open(os.path.join(B.OUT, 'POMIAR.txt'), 'w', encoding='utf-8').write('\n'.join(L))
def first(n): a = dict(film.CUTS)[n]; e = min([b for _, b in film.CUTS if b > a] + [film.DUR]); return int((a + e) / 2 * film.FPS)
def go(n, off, N, fr):
    """-> {shot: s per finished frame}, wall time; the frames go to folder fr"""
    bl = [list(range(first(s) + off, first(s) + off + K)) for s in SH for _ in range(1)] if N == 1 else [list(range(first(s) + off + j * K, first(s) + off + j * K + K)) for s in SH for j in range(N)]; bl = [[i for i in b if film.sid(i) == film.sid(b[0])] for b in bl]; B.FR = fr; [os.remove(f'{fr}/{i:05d}.jpg') for b in bl for i in b if os.path.exists(f'{fr}/{i:05d}.jpg')]
    Q = os.path.join(B.OUT, 'pomiar_kolejka'); H = B.Here(Q); H.write(bl, True); t = time.time(); [H.go(k) for k in range(N)]
    while H.P: H.watch(); time.sleep(.5)
    S = B.Speed(H.Q); return {k: round(v / N, 3) for k, v in S.shots().items()}, time.time() - t, [i for b in bl for i in b], S.pr
def diff(a, b): return float(np.abs(np.asarray(a).astype('f') - np.asarray(b)).mean())
def main():
    os.makedirs(B.OUT, exist_ok=True); FR = B.FR; os.environ['SKALA'] = '100' if os.environ.get('SKALA') is None else os.environ['SKALA']; say('Wersja scen', B.TAG); R = {}
    for N, off in ((1, 0), (2, K)):
        R[N], w, F, p = go(SH, off, N, FR); m = sum(R[N].values()) / len(R[N]); say(f'{N} x Blender: s/klatke {R[N]}, srednio {m:.2f}; razem z budowa sceny {w:.0f} s; przygotowanie ujecia {p:.1f} s'); R[N] = m
        D = [(i, diff(Image.open(f'{FR}/{i:05d}.jpg').convert('RGB'), Image.open(f'{OLD}/{i:05d}.jpg').convert('RGB'))) for i in F if os.path.exists(f'{OLD}/{i:05d}.jpg')]
        say('   roznica wobec poprzedniego renderu: ' + (', '.join(f'{i}: {d:.2f}' for i, d in D[::K]) + f'; najwieksza {max(d for _, d in D):.2f}/255 (limit 2)' if D else f'brak starych klatek w {OLD}'))
    n = min(R, key=R.get); B.memo(n=n); say(f'Najszybciej: {n} x Blender, {R[n]:.2f} s/klatke -> sam render {film.NF} klatek ok. {film.NF * R[n] / 60:.0f} min (te 4 ujecia sa ciezsze od sredniej)')
    if os.environ.get('SKALA') == '100':
        os.environ['SKALA'] = '75'; fr = film.frames_dir(B.OUT)[0]; r, w, F, _ = go(SH, 0, 1, fr); os.environ['SKALA'] = '100'; D = [diff(Image.open(f'{fr}/{i:05d}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS), Image.open(f'{FR}/{i:05d}.jpg').convert('RGB')) for i in F]
        say(f'Tylko do porownania, 75% + Lanczos, 1 x Blender: {r}, srednio {sum(r.values()) / len(r):.2f} s/klatke, roznica wobec 100% srednio {sum(D) / len(D):.2f}, najwieksza {max(D):.2f}/255'); Image.open(f'{fr}/{F[0]:05d}.jpg').resize((1080, 1920), Image.LANCZOS).save(os.path.join(B.OUT, 'POMIAR_75proc.png')); Image.open(f'{FR}/{F[0]:05d}.jpg').save(os.path.join(B.OUT, 'POMIAR_100proc.png'))
    say('Zapisane w', os.path.join(B.OUT, 'POMIAR.txt'))
if __name__ == '__main__': main()
