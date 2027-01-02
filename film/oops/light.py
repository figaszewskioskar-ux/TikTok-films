"""Brightness calibration:  light.py fit RAWDIR  /  light.py table RAWDIR   (RAWDIR: middle frame of every shot, named <shot>.jpg, straight from the renderer)"""
import sys, os, json, math; from PIL import Image; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from lib import tone; import importlib; EP = os.environ.get('EP', 'ep03'); CUTS = importlib.import_module(f'episodes.{EP}_story').CUTS
P = f'{H}/episodes/{EP}_light.json'; J = json.load(open(P)) if os.path.exists(P) else {}; NI = {} if EP != 'ep03' else {'62', '63', '64', '65', '66', '67', '68', '69', '70'}; T = lambda n: tone.NIGHT if n in NI else tone.DAY
def light(D):
    """step 1: more fill light and exposure where the raw picture is too dark (raw median should already be close)"""
    for n, _ in CUTS:
        f = f'{D}/{n}.jpg'
        if not os.path.exists(f): print('brak', n); continue
        m = tone.measure(Image.open(f).convert('RGB')); w = (118, 48) if n in NI else (152, 60); j = J.setdefault(n, {}); e = max(0, math.log2((w[0] / max(m[1], 8)) ** 2.2)); d = max(0, math.log2((w[1] / max(m[0], 6)) ** 2.2))
        j['fill'] = round(min(4.5, j.get('fill', 1.) * 2 ** min(1.7, .75 * e + .35 * d)), 2); j['ex'] = round(min(.7, j.get('ex', 0.) + .22 * e), 2)
def _one(q): D, n = q; return n, tone.fit(Image.open(f'{D}/{n}.jpg').convert('RGB').resize((120, 213), Image.BOX), T(n))
def fit(D):
    from multiprocessing import Pool
    with Pool(4) as p:
        for n, t in p.map(_one, [(D, n) for n, _ in CUTS if os.path.exists(f'{D}/{n}.jpg')]): J.setdefault(n, {})['tone'] = t
def table(D):
    bad = 0; print('ujęcie  p5  mediana  p95  nasycenie  wynik'); 
    for n, _ in CUTS:
        f = f'{D}/{n}.jpg'
        if os.path.exists(f): m = tone.measure(tone.apply(Image.open(f).convert('RGB'), J[n]['tone'])); k = tone.ok(m, T(n)); bad += not k; print(f"{n:>4} {m[0]:5.0f} {m[1]:5.0f} {m[2]:5.0f}  {m[3]:.2f}  {'OK' if k else 'POZA'}{'  noc' if n in NI else ''}")
    print('poza zakresem:', bad)
if __name__ == '__main__': globals()[sys.argv[1]](sys.argv[2]); json.dump(J, open(P, 'w'), indent=0)
