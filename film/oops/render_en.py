"""Oops Town renderer (Blender EEVEE).   render_en.py step1 | film
   step1: avatar 1080x1080, three look frames, speed test.   film: whole episode -> EPISODE_01.mp4 (resumes)"""
import os, sys, time, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); OUT = os.environ.get('OOPS_OUT') or ('C:\\film_en' if os.name == 'nt' else os.path.join(H, 'out')); os.makedirs(OUT, exist_ok=True)
if os.name == 'nt': import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
bpy = None
if not os.environ.get('OOPS_MONTAZ') and sys.argv[1:2] != ['zloz']:      # joining the parts needs no Blender
    import bpy
class Quiet:
    """hides Blender's per-frame chatter"""
    def __enter__(s): sys.stdout.flush(); s.o = os.dup(1); n = os.open(os.devnull, os.O_WRONLY); os.dup2(n, 1); os.close(n)
    def __exit__(s, *a): sys.stdout.flush(); os.dup2(s.o, 1); os.close(s.o)
def shoot(path, fmt='JPEG'):
    s = bpy.context.scene; s.render.image_settings.file_format = fmt; tmp = path + '.part'; s.render.use_file_extension = False; s.render.filepath = tmp
    with Quiet(): bpy.ops.render.render(write_still=True)
    if not os.path.exists(tmp) or os.path.getsize(tmp) < 3000: raise RuntimeError('pusta klatka: ' + path)
    os.replace(tmp, path)
def anim(FR, A, FPS, D, tick, bad):
    """frames A (one unbroken run of one shot) as one animation render: Blender keeps the scene on the card between frames"""
    s = bpy.context.scene; s.render.image_settings.file_format = 'JPEG'; s.render.use_file_extension = True; s.render.filepath = FR + '/#####'; s.render.use_overwrite = True; s.render.use_placeholder = False
    s.frame_start, s.frame_end, s.frame_step = A[0], A[-1], 1; H_ = bpy.app.handlers; err = []; T = [time.time()]
    def pre(sc, *a):
        try: D.at(sc.frame_current / FPS)
        except Exception as e: err.append((sc.frame_current, e))
    def done(sc, *a): tick(sc.frame_current, time.time() - T[0]); T[0] = time.time()
    H_.frame_change_pre.append(pre); H_.render_write.append(done)
    try:
        with Quiet(): bpy.ops.render.render(animation=True)
    finally: H_.frame_change_pre.remove(pre); H_.render_write.remove(done)
    for i in [i for i, _ in err] + [i for i in A if bad(i)]:
        if os.path.exists(f'{FR}/{i:05d}.jpg'): os.remove(f'{FR}/{i:05d}.jpg')
    if err: raise err[0][1]
def gpu_name():
    try: import gpu; return f'{gpu.platform.renderer_get()} / {gpu.platform.backend_type_get()}'
    except Exception as e: return f'? ({e})'
def step1():
    from lib.stage import Stage, avatar; from episodes import preview
    log = []; t = time.time(); say = lambda *a: (print(*a, flush=True), log.append(' '.join(map(str, a)))); st = Stage(1080, 1080, 32); say(f'Budowa sceny: {time.time() - t:.1f} s'); sc = bpy.context.scene; t = time.time(); avatar(st); shoot(os.path.join(OUT, 'PROFILE.png'), 'PNG'); say(f'PROFILE.png: {time.time() - t:.1f} s (pierwsza klatka kompiluje materialy)'); say('Karta:', gpu_name()); sc.render.resolution_y = 1920
    for i, f in enumerate(preview.ALL, 1): t = time.time(); f(st); shoot(os.path.join(OUT, f'PREVIEW_{i}.png'), 'PNG'); say(f'PREVIEW_{i}.png: {time.time() - t:.1f} s')
    for n in (8, 12, 20):
        sc.eevee.taa_render_samples = n; T = []
        for k in range(7): t = time.time(); preview.p1(st); st.finish(.28 + k / 24); shoot(os.path.join(OUT, 'speedtest.jpg')); T.append(time.time() - t)
        say(f'Szybkosc przy {n} probkach: {sum(T[1:]) / 6:.2f} s na klatke 1080x1920')
    open(os.path.join(OUT, 'TIMES.txt'), 'w', encoding='utf-8').write('\n'.join(log)); say('Zapisano w', OUT)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'film'
    if m == 'step1': step1()
    elif m == 'zloz': import film; film.join(OUT)
    elif m == 'banner':
        from lib.stage import Stage; import brand; from PIL import Image; st = Stage(2560, 1440, 48); brand.scene(st); p = os.path.join(OUT, 'BANNER.png'); shoot(p, 'PNG'); brand.letter(Image.open(p).convert('RGB')).save(p); print('Gotowe:', p)
    else: import film; film.main(OUT, shoot, gpu_name, anim)
