import sys, importlib
bad = []
for m in ('numpy', 'scipy', 'PIL', 'skimage', 'soundfile', 'imageio_ffmpeg', 'bpy', 'bmesh', 'mathutils'):
    try: importlib.import_module(m)
    except Exception as e: bad.append(f'{m}: {e}')
print('Biblioteki OK' if not bad else 'Brakuje: ' + '; '.join(bad)); sys.exit(bool(bad))
