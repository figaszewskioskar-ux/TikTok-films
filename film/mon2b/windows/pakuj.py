"""paczka dla Windows: tylko pliki potrzebne do renderu i montażu → wideo/render_windows.zip"""
import zipfile, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')) + '/'; L = set()
for d in ('blend3d', 'ludzie', 'mon1', 'mon1b', 'mon2b'): L |= set(glob.glob(f'{R}film/{d}/*.py'))
T = ('halinak', 'zdzisiekk', 'ksiadzk', 'mama', 'dzian_h', 'krata', 'romby')
L |= set(glob.glob(R + 'film/blend3d/tex/*.png')) | {f for f in glob.glob(R + 'film/ludzie/tex/*.png') if os.path.basename(f).startswith(T)} | set(glob.glob(R + 'film/mon2b/tex_n/*.png'))
L |= {R + 'film/' + f for f in ('ludzie/ludzie.npz', 'mon1/mowa.json', 'mon2b/mowa.json', 'mon2b/os.json', 'mon2b/nowy.png', 'mon2b/dzwiek.wav')}
L = {f for f in L if 'nagraj' not in f and 'zesz_' not in f and os.path.basename(f) not in ('dane.py',) and not os.path.basename(f).startswith(('test', 't1', 't2', 't3', 't4', 't5', 'prof'))}
with zipfile.ZipFile(R + 'wideo/render_windows.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for f in sorted(L): z.write(f, f.replace(R, ''))
    for f in glob.glob(R + 'film/mon1b/fonty/*'): z.write(f, 'film/mon2b/fonty/' + os.path.basename(f))
    for f in ('render_windows.bat', 'render_windows.py', 'INSTRUKCJA.txt'): z.write(R + 'film/mon2b/windows/' + f, f)
print(len(L), round(os.path.getsize(R + 'wideo/render_windows.zip') / 1e6, 1), 'MB')
