# Runs on Kaggle (2x T4, internet on).  budzet.py on the PC writes the line Z = {...} and sends it; nothing to edit by hand.
Z = {}
import os, sys, json, time, subprocess, zipfile, glob, shutil
t0 = time.time(); W = '/kaggle/working'; B = '/kaggle/tmp' if os.path.isdir('/kaggle/tmp') else '/tmp'; R = B + '/repo'; H = R + '/film/oops'; O = B + '/out'; V = B + '/venv'; E = B + '/egl'; say = lambda *a: print(f'[{time.time() - t0:5.0f} s]', *a, flush=True)
def sh(c, **k): say('$', c[:150]); subprocess.run(c, shell=True, check=True, **k)
def out(c): return subprocess.run(c, shell=True, capture_output=True, text=True).stdout.strip()
os.makedirs(E, exist_ok=True); os.makedirs(O, exist_ok=True)
say(out('nvidia-smi --query-gpu=index,name,driver_version --format=csv,noheader') or 'BRAK KARTY'); NG = len(out('nvidia-smi -L').splitlines())
if not NG: sys.exit('Ta sesja nie ma karty: w ustawieniach wybierz GPU T4 x2.')
# 1. code of exactly the same version as on the PC, system libraries and Blender, all at the same time
g = subprocess.Popen(f"git init -q {R} && cd {R} && git remote add origin {Z['repo']} && git sparse-checkout set film/oops && git fetch -q --depth 1 --filter=blob:none origin {Z['sha']} && git checkout -q FETCH_HEAD", shell=True)
p = subprocess.Popen(f"pip install -q uv && uv venv -q --python 3.11 {V} && uv pip install -q --python {V}/bin/python numpy==1.26.4 scipy==1.13.1 pillow==11.3.0 scikit-image==0.24.0 soundfile==0.12.1 imageio-ffmpeg==0.6.0 bpy=={Z['bpy']}", shell=True)
sh('apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq gcc libegl1 libgl1 libglx0 libopengl0 libx11-6 libxi6 libxrender1 libxxf86vm1 libxfixes3 libxkbcommon0 libsm6 libice6 > /dev/null')
if g.wait() or p.wait(): sys.exit('Nie udalo sie pobrac kodu albo Blendera (czy internet jest wlaczony w ustawieniach?)')
# 2. drawing (not only computing) on the NVIDIA card without a screen
if 'libEGL_nvidia.so.0' not in out('ldconfig -p; ls /usr/lib64-nvidia /usr/local/nvidia/lib64 2>/dev/null'):
    d = out('nvidia-smi --query-gpu=driver_version --format=csv,noheader').split()[0]; say('brak libEGL_nvidia, dokladam biblioteki sterownika', d); sh(f'cd {B} && curl -sSfLo d.run https://us.download.nvidia.com/tesla/{d}/NVIDIA-Linux-x86_64-{d}.run && sh d.run -x --target drv > /dev/null && cp -P drv/libEGL_nvidia.so* drv/libGLX_nvidia.so* drv/libnvidia-egl* drv/libnvidia-gl* drv/libnvidia-tls* drv/libnvidia-gpucomp* drv/libnvidia-rtcore* {E}/ 2>/dev/null; ldconfig -n {E}')
open(E + '/10_nvidia.json', 'w').write('{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}')
real = next(x for x in ('/usr/lib/x86_64-linux-gnu/libEGL.so.1', '/lib/x86_64-linux-gnu/libEGL.so.1') if os.path.exists(x)); open(E + '/libEGR.so.1', 'wb').write(open(real, 'rb').read().replace(b'libEGL.so.1\0', b'libEGR.so.1\0')); sh(f'gcc -shared -fPIC -Wl,-soname,libEGL.so.1 -o {E}/libEGL.so.1 {H}/kaggle/karta.c -Wl,--no-as-needed {E}/libEGR.so.1 -ldl')
env = dict(os.environ, EP=Z['ep'], OOPS_OUT=O, BEZ_PYTANIA='1', PYTHONUTF8='1', LD_LIBRARY_PATH=f"{E}:{os.environ.get('LD_LIBRARY_PATH', '')}:/usr/lib64-nvidia", __EGL_VENDOR_LIBRARY_FILENAMES=E + '/10_nvidia.json', __GLX_VENDOR_LIBRARY_NAME='nvidia', __GL_SHADER_DISK_CACHE='1', __GL_SHADER_DISK_CACHE_PATH=B + '/shadery', __GL_SHADER_DISK_CACHE_SKIP_CLEANUP='1', **Z.get('env', {})); env.pop('DISPLAY', None); env.pop('PYTHONPATH', None); os.makedirs(B + '/shadery', exist_ok=True); py = V + '/bin/python'
for k in range(NG): subprocess.run([py, 'egl_check.py'], cwd=H, env=dict(env, KARTA=str(k)), check=True)
# 3. the same frames as the PC would make?  the folder name is a fingerprint of the scene code
tag = subprocess.run([py, '-c', 'import film; print(film.frames_dir("x")[0])'], cwd=H, env=env, capture_output=True, text=True); tag = os.path.basename(tag.stdout.strip().split('\n')[-1]); say('wersja scen', tag)
if Z.get('tag') and tag != Z['tag']: sys.exit(f"Inna wersja scen niz na PC ({Z['tag']}): wypchnij zmiany na GitHuba.")
Q = O + '/kolejka'; FR = f'{O}/{tag}'; os.makedirs(Q, exist_ok=True); os.makedirs(FR, exist_ok=True); open(FR + '/zaakceptowane.txt', 'w').write('ok'); json.dump(dict(bloki=Z['bloki'], koniec=True), open(Q + '/plan.json', 'w')); todo = sum(b - a + 1 for a, b in Z['bloki'])
# 4. one Blender per card
go = lambda k: subprocess.Popen([py, 'render_en.py', 'film'], cwd=H, env=dict(env, KARTA=str(k), KOLEJKA=Q), stdout=open(f'{W}/karta_{k}.log', 'ab'), stderr=subprocess.STDOUT)
P = {k: go(k) for k in range(NG)}; tries = dict.fromkeys(P, 1); start = time.time() - t0; end = t0 + Z['minut'] * 60; n = lambda: len(glob.glob(FR + '/?????.jpg')); last = 0
while P:
    time.sleep(3)
    if time.time() > end and not os.path.exists(Q + '/STOP'): say('koniec czasu, oddaje to, co gotowe'); open(Q + '/STOP', 'w').close()
    if time.time() > end + 240: [p.kill() for p in P.values()]; break
    if time.time() - last > 30: last = time.time(); say(f'{n()}/{todo} klatek')
    for k, p in list(P.items()):
        if p.poll() is None: continue
        del P[k]
        if p.returncode and tries[k] < 3:
            tries[k] += 1; say(f'karta {k}: wznowienie'); [os.remove(f) for f in glob.glob(Q + '/?????_?????') if open(f).read() == str(p.pid)]; P[k] = go(k)
# 5. result for the PC
T = {}
for f in glob.glob(Q + '/tempo_*.txt'): T[os.path.basename(f)] = [l.split() for l in open(f)]
F = [f for f in sorted(glob.glob(FR + '/?????.jpg')) if open(f, 'rb').read()[-2:] == b'\xff\xd9']
with zipfile.ZipFile(f'{W}/klatki.zip', 'w', zipfile.ZIP_STORED) as z: [z.write(f, os.path.basename(f)) for f in F]
json.dump(dict(tag=tag, id=Z.get('id'), klatek=len(F), z=todo, start=round(start), razem=round(time.time() - t0), karty=NG, tempo=T), open(f'{W}/wynik.json', 'w')); say(f'ODDANE {len(F)} z {todo} klatek')
if not F: sys.exit('Zadna klatka sie nie policzyla, zobacz karta_0.log')
