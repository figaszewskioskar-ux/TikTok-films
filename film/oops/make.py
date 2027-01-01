"""One command per episode:  python make.py ep01 [kokoro|eleven]   voice -> sound -> automatic check + sketch sheet -> Windows zip"""
import sys, subprocess, time, os, json
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); EP = sys.argv[1]; ENG = sys.argv[2] if len(sys.argv) > 2 else 'kokoro'; OUT = os.path.abspath('../../wideo/OOPS_TOWN'); os.makedirs(OUT, exist_ok=True); T = []
def run(n, *a): t = time.time(); subprocess.check_call([sys.executable, *a]); T.append((n, time.time() - t))
if ENG != 'skip': run('voice', 'voice.py', EP, ENG, *sys.argv[3:])
subprocess.check_call([sys.executable, '-c', f"import json;import episodes.{EP} as e;json.dump([[s,k,n,g] for s,L in e.SFX.items() for k,n,g in L],open('episodes/{EP}_sfx.json','w'))"])
run('sound', 'sound.py', EP); run('check', 'check.py', EP, f'{OUT}/{EP}_sheet.jpg', '2'); run('pack', 'pack.py', 'film', f'{OUT}/render_en.zip')
print('\n'.join(f'{n}: {t:.0f} s' for n, t in T), '\nTOTAL', round(sum(t for _, t in T)), 's')
