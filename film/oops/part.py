"""Parts of one episode, rendered in several places.   python part.py zip 3/6      packs the frames of that part (raw JPG, < 90 MB a file) into render/
                                                     python part.py zbierz branch1 branch2 ...      fetches packs from git branches into the frame folder
                                                     python render_en.py zloz      (then) one MP4 with sound"""
import os, sys, subprocess, zipfile, io, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); EP = os.environ.setdefault('EP', 'ep03'); import film
OUT = os.environ.get('OOPS_OUT') or ('C:\\film_en' if os.name == 'nt' else os.path.join(H, 'out')); FR, C = film.frames_dir(OUT); TAG = os.path.basename(FR); G = lambda *a: subprocess.check_output(['git', '-C', H, *a])
def pack(q):
    P = film.part(q); miss = [i for i in P if not os.path.exists(f'{FR}/{i:05d}.jpg')]; D = f'{H}/render/{TAG}'; os.makedirs(D, exist_ok=True); z = None; n = 0
    if miss: sys.exit(f'Brakuje {len(miss)} klatek tej czesci, np. {miss[:5]}')
    for i in P:
        d = open(f'{FR}/{i:05d}.jpg', 'rb').read()
        if z is None or n + len(d) > 90e6: z and z.close(); z = zipfile.ZipFile(f'{D}/{P[0]:05d}_{i:05d}.zip', 'w', zipfile.ZIP_STORED); n = 0
        z.writestr(f'{i:05d}.jpg', d); n += len(d)
    z.close(); print('Spakowane:', *sorted(glob.glob(f'{D}/{P[0]:05d}_*.zip')), sep='\n')
def collect(B):
    os.makedirs(FR, exist_ok=True); n = 0
    for b in B:
        G('fetch', '-q', 'origin', b); L = [x for x in G('ls-tree', '-r', '--name-only', '--full-tree', 'FETCH_HEAD').decode().split() if x.endswith('.zip') and f'/render/{TAG}/' in x]
        if not L: print('UWAGA: galaz', b, 'nie ma klatek o oznaczeniu', TAG)
        for x in L:
            z = zipfile.ZipFile(io.BytesIO(G('show', f'FETCH_HEAD:{x}')))
            for f in z.namelist():
                if len(f) == 9 and f[:5].isdigit() and f.endswith('.jpg') and not os.path.exists(f'{FR}/{f}'): open(f'{FR}/{f}', 'wb').write(z.read(f)); n += 1
    have = len(glob.glob(FR + '/?????.jpg')); print(f'Pobrane {n} klatek, razem {have} z {film.NF}')
if __name__ == '__main__': pack(sys.argv[2]) if sys.argv[1] == 'zip' else collect(sys.argv[2:])
