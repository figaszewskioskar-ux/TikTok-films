"""Real narrator over the finished picture: voice_here.py ep03 liam [pitch].  Keeps every shot time."""
import os, sys; EP, V = sys.argv[1], sys.argv[2]; P = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; os.environ['EP'] = EP; os.environ.setdefault('ELEVENLABS_API_KEY', 'proxy-injected')
import voice_pc as v, subprocess, numpy as np, types; sp = v.speak
def speak(a, t):
    x, W = sp(a, t)
    if P == 1: return x, W
    y = np.frombuffer(subprocess.run([v.FF, '-v', 'error', '-f', 'f32le', '-ar', str(v.SR), '-ac', '1', '-i', '-', '-af', f'asetrate={int(v.SR * P)},aresample={v.SR}', '-f', 'f32le', '-'], input=x.astype('<f4').tobytes(), stdout=subprocess.PIPE, check=True).stdout, '<f4'); return y, [[w, s / P] for w, s in W]
sys.modules['film'] = types.ModuleType('film'); sys.modules['film'].montage = lambda *a, **k: (print('OK voice + sound'), os._exit(0))
v.speak = speak; v.frames = lambda: ('x', 1); os.makedirs(v.VD, exist_ok=True); v.episode(V)
