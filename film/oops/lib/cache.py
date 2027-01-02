"""Slow meshes (clouds, lighter copies) kept on disk between runs: <output>/cache/<hash>.blend.  Same code -> same meshes; any change in lib or the episode makes a new file."""
import os, glob, hashlib, bpy
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GOT = {}; NEW = {}; ST = {}
def path():
    if 'p' not in ST:
        f = sorted(glob.glob(H + '/lib/*.py'), key=os.path.basename) + [f"{H}/episodes/{os.environ.get('EP', 'ep01')}.py"]; h = hashlib.md5(b''.join(open(x, 'rb').read().replace(b'\r\n', b'\n') for x in f) + bpy.app.version_string.encode()).hexdigest()[:10]
        ST['p'] = os.path.join(os.environ.get('OOPS_OUT') or ('C:\\film_en' if os.name == 'nt' else os.path.join(H, 'out')), 'cache', f"{os.environ.get('EP', 'ep01')}_{h}.blend")
    return ST['p']
def load():
    ST['on'] = True; p = path()
    if os.environ.get('BEZ_CACHE') or not os.path.exists(p): return
    try:
        with bpy.data.libraries.load(p, link=False) as (a, b): N = list(a.meshes); b.meshes = list(N)
        GOT.update({m['ck']: m for m in b.meshes if m})
    except Exception as e: print('cache pominiety:', e); GOT.clear()
def get(k, name, mats):
    """a mesh from the disk, under its usual name and with the materials of this run"""
    if 'on' not in ST: load()
    m = GOT.pop(k, None)
    if m is None: return None
    m.name = name; [m.materials.append(x) for x in mats]; NEW[k] = m; return m
def put(k, m): NEW[k] = m; ST['dirty'] = True
def save():
    try: _save()
    except Exception as e: print('cache nie zapisany (nic sie nie stalo):', e)      # e.g. another Blender is reading it right now
def _save():
    if not ST.get('dirty') or os.environ.get('BEZ_CACHE'): return
    p = path(); os.makedirs(os.path.dirname(p), exist_ok=True); C = []
    if os.path.exists(p):      # another worker may have written meanwhile: keep its meshes too
        try:
            with bpy.data.libraries.load(p, link=False) as (x, y): y.meshes = list(x.meshes)
            for m in y.meshes:
                if m and m['ck'] in NEW or m and m['ck'] in GOT: bpy.data.meshes.remove(m)
                elif m: GOT[m['ck']] = m
        except Exception as e: print('stary cache pominiety:', e)
    for k, m in {**GOT, **NEW}.items(): c = m.copy(); c.materials.clear(); c['ck'] = k; C.append(c)
    t = f'{p}.{os.getpid()}'; bpy.data.libraries.write(t, set(C), fake_user=True); os.replace(t, p); [bpy.data.meshes.remove(c) for c in C]; ST['dirty'] = False
