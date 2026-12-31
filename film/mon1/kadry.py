"""python kadry.py probne S01 S02…   (1 klatka na ujęcie)   |   python kadry.py film S01 S02… (wszystkie klatki)"""
import time, sys, json; from ujecia import *; from pauzy import nowy, stary; from bpy_extras.object_utils import world_to_camera_view as W2C
FPS = 24; import random; tryb, L = sys.argv[1], sys.argv[2:]; KL = os.environ.get('KL', TU + '/klatki'); s = bpy.context.scene
def potomne(o): 
    yield o
    for c in o.children: yield from potomne(c)
def obrys(R):
    bpy.context.view_layer.update(); X = []
    for r in R:
        for o in potomne(r):
            if o.type in ('MESH', 'CURVES') and not o.hide_render and abs(o.matrix_world.to_scale()[0]) > .01:
                bb = [Vector(b) for b in o.bound_box]
                if o.type == 'MESH' and len(o.data.vertices): v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); lo, hi = v.min(0), v.max(0); bb = [Vector((a, b, c)) for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for c in (lo[2], hi[2])]
                for b in bb: q = W2C(s, s.camera, o.matrix_world @ b); X.append((q.x, q.y)) if q.z > .02 else None
    X = np.array(X) if X else np.zeros((1, 2)); return X.min(0), X.max(0)
for n in L:
    a, b, f = U[n]; z = time.time(); czysto(); w, h, pr = (432, 768, 10) if tryb == 'probne' else (int(os.environ.get('SZ', 648)), int(os.environ.get('SZ', 648)) * 16 // 9, int(os.environ.get('PR', 8))); ustawienia(w, h, pr); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('TR', 4)); r = f()
    if os.environ.get('SZYBKO'): c_ = bpy.context.scene.cycles; c_.diffuse_bounces = c_.glossy_bounces = 1; c_.max_bounces = 3; c_.use_adaptive_sampling = False
    if r is None: continue
    an, R, op = r; s = bpy.context.scene; tb = time.time() - z
    if tryb == 'probne':
        for i, u in enumerate([float(x) for x in os.environ.get('U', '.55').split(',')]): an(a + (b - a) * u); zrob(f'{KL}/../proby/{n}{"abc"[i]}.png')
        print(n, 'budowa', round(tb), 'razem', round(time.time() - z), flush=True); continue
    D = f'{KL}/{n}'; os.makedirs(D, exist_ok=True); i0, i1 = math.ceil(nowy(a) * FPS - 1e-6), math.ceil(nowy(b - 1e-6) * FPS - 1e-4); js = D + '/opis.json'; dm = None
    def niebo():
        if n not in ('S03', 'S04', 'S06', 'S08', 'S14', 'S16', 'S34', 'S35', 'S45') or os.path.exists(D + '/niebo.png'): return
        c = s.cycles; k = (c.samples, c.use_denoising, s.render.image_settings.color_mode); c.samples = 3; c.use_denoising = False; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; zrob(D + '/niebo.png'); s.render.film_transparent = False; c.samples, c.use_denoising, s.render.image_settings.color_mode = k
    if op.get('stop'): an(a); s.render.resolution_x, s.render.resolution_y = (1080, 1920) if w > 500 else (w, h); os.path.exists(D + '/tlo.png') or zrob(D + '/tlo.png'); niebo(); json.dump(dict(i0=i0, i1=i1, op=op, box=None), open(js, 'w')); print(n, 'gotowe', round(time.time() - z), flush=True); continue
    lo, hi = np.ones(2) * 9, -np.ones(2) * 9
    for u in np.linspace(0, .999, 14): an(a + (b - a) * u); p, q = obrys(R) if R else (np.zeros(2), np.ones(2)); lo, hi = np.minimum(lo, p), np.maximum(hi, q)
    lo, hi = np.clip(lo - (.022, .014), 0, 1), np.clip(hi + (.022, .014), 0, 1)
    if op.get('pelne'): lo, hi = np.zeros(2), np.ones(2)
    x0, x1, y0, y1 = int(lo[0] * w), math.ceil(hi[0] * w), int(lo[1] * h), math.ceil(hi[1] * h); json.dump(dict(i0=i0, i1=i1, op=op, box=[x0, h - y1, x1, h - y0]), open(js, 'w'))
    if not os.path.exists(D + '/tlo.png'): an(max(a, stary(i0 / FPS))); zrob(D + '/tlo.png')
    niebo()
    s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = x0 / w, x1 / w, y0 / h, y1 / h; z1 = time.time(); m = 0
    for i in range(i0, i1, int(os.environ.get('KROK', 2))):
        p = f'{D}/{i:05d}.png'
        if os.path.exists(p): continue
        an(max(a, stary(i / FPS))); zrob(D + '/tmp_.png'); os.replace(D + '/tmp_.png', p); m += 1
        if m == 5: print(n, 'okno', round((x1 - x0) * (y1 - y0) / w / h, 2), 's/klatkę', round((time.time() - z1) / 5, 1), flush=True)
    print(n, 'gotowe', i1 - i0, 'klatek', round(time.time() - z), 's', flush=True)
