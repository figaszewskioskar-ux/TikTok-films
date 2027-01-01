import sys, os; from ujecia_n import *
if any(x[0] != 'N' for x in sys.argv[2:]): from ujecia_u import *
src = open(TB + '/../mon1/kadry.py').read().replace("from ujecia import *; from pauzy import nowy, stary;", "").replace("n not in ('S03', 'S04', 'S06', 'S08', 'S14', 'S16', 'S34', 'S35', 'S45')", "True").replace("(432, 768, 10) if", "(int(os.environ.get('PW', 432)), int(os.environ.get('PW', 432)) * 16 // 9, int(os.environ.get('SP', 10))) if").replace("/../proby/", '/../proby/').replace("r = f()\n", "r = f(); gpu()\n"); nowy = stary = lambda t: t; TU = TB
def gpu():
    """GPU=1: karta NVIDIA (OptiX, potem CUDA); gdy jej nie ma, liczy procesor"""
    if not os.environ.get('GPU'): return
    import bpy
    try: p = bpy.context.preferences.addons['cycles'].preferences
    except KeyError: print('GPU brak dodatku cycles', flush=True); return
    for T in ('OPTIX', 'CUDA'):
        try: p.compute_device_type = T; p.get_devices_for_type(T)
        except Exception: continue
        L = [d for d in p.devices if d.type == T]
        if L: [setattr(d, 'use', d.type == T) for d in p.devices]; c = bpy.context.scene.cycles; c.device = 'GPU'; c.denoising_use_gpu = True; print('GPU', T, L[0].name, flush=True); return
    print('GPU nie znaleziono karty, liczy procesor', flush=True)
exec(src)
