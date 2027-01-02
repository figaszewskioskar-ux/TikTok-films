"""python paint_it.py render.jpg : turns the first frame of the M7 memory into the old painting (lib/tex/painting.jpg): brush strokes, warm varnish, canvas"""
import sys, numpy as np, cv2
a = cv2.imread(sys.argv[1]); a = cv2.resize(a, (900, 1200), interpolation=cv2.INTER_AREA).astype('f4'); best = None
for r in (11, 5):      # generalised Kuwahara: flat strokes that keep the edges; finer pass last
    M, S = [], []; k = r + 1
    for dx, dy in ((0, 0), (r, 0), (0, r), (r, r), (r // 2, 0), (0, r // 2), (r // 2, r), (r, r // 2)): m = cv2.blur(a, (k, k), anchor=(dx, dy)); v = (cv2.blur(a * a, (k, k), anchor=(dx, dy)) - m * m).sum(2); M.append(m); S.append(v)
    i = np.argmin(S, 0); a = np.take_along_axis(np.array(M), i[None, ..., None], 0)[0]
g = np.random.default_rng(4); h, w = a.shape[:2]; n = cv2.GaussianBlur(g.normal(size=(h, w)).astype('f4'), (0, 0), 7, sigmaY=1.6) * 24; x, y = np.meshgrid(np.arange(w), np.arange(h)); cv = (np.sin(x * 1.9) + np.sin(y * 1.9)) * 1.6
L = a.mean(2, keepdims=True); a = L + (a - L) * .86; a = a * np.array([.74, .93, 1.03]) + np.array([6, 9, 12]); v = 1 - .30 * (((x / w - .5) * 2) ** 2 * ((y / h - .5) * 2) ** 2 * .5 + .5 * np.maximum(abs(x / w - .5), abs(y / h - .5)) ** 4 * 16)
cv2.imwrite(__file__.replace('paint_it.py', 'lib/tex/painting.jpg'), np.clip((a + (n + cv)[..., None]) * v[..., None], 0, 255).astype('u1'), [1, 93])
