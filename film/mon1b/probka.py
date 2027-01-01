import sys, soundfile as sf; from glosy import *
GL = dict(H=.135, Z=.12, M=.10); MI = dict(H='okno', Z='okno', M='dwor'); PAN = dict(H=-.14, Z=.16, M=0); CICHE = {'15': .8, '19': .62, '22': .85, '24': .62, '27': .75, '11': .8, '08': .88, '12': .9, '18': .9}
def miks(O, przerwa=.10, L=None, mr=.0):
    t = .35; P = {}; n = int((sum(o['dl'] + .5 for o in O.values()) + 4) * SR); B = np.zeros((n, 2)); rs = np.random.RandomState(3)
    for i, o in O.items():
        y = o['y']; r = np.sqrt((y[np.abs(y) > .03 * np.abs(y).max()] ** 2).mean()); y = miejsce(y / r * GL[o['kto']] * CICHE.get(i, 1), MI[o['kto']]); k = int(t * SR); B[k:k + len(y), 0] += y * min(1, 1 - PAN[o['kto']]); B[k:k + len(y), 1] += y * min(1, 1 + PAN[o['kto']]); P[i] = t
        for a, b in o['pik']: u, v = int((t + a) * SR), int((t + b) * SR); B[u:v] = np.sin(2 * np.pi * 1000 * np.arange(v - u) / SR)[:, None] * .16
        t += o['dl'] + (L or {}).get(i, przerwa)
    B = B[:int((t + .9) * SR)]; n = len(B); s = sosfilt(butter(2, 500, 'low', fs=SR, output='sos'), rs.randn(n)) * .012 + sosfilt(butter(1, [300, 2500], 'band', fs=SR, output='sos'), rs.randn(n)) * .004 * (1 + .5 * np.sin(np.arange(n) / SR * .6)); B += s[:, None]
    for z, a, g in (('golebie', 1.5, .05), ('pies', 8., .03), ('golebie', 17., .05)):
        x = ff(['-i', f'../cache/sfx/{z}.wav', '-ac', '1', '-ar', str(SR)]); k = int(a * SR); x = x[:max(0, n - k)]; len(x) and B.__setitem__(slice(k, k + len(x)), B[k:k + len(x)] + (x / np.abs(x).max() * g)[:, None])
    return B, P
if __name__ == '__main__':
    O = {}
    for a in sys.argv[2:]: O.update(scena(a[0], a[1:]))
    B, P = miks(O); sf.write('/tmp/x_surowa.wav' if 0 else sys.argv[1], B, SR); print('razem %.1f' % (len(B) / SR), {i: round(o['dl'], 1) for i, o in O.items()})
