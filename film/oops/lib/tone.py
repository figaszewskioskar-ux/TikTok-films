"""Brightness standard of the accepted frame v6, measured the same way everywhere (cloud preview and the owner's PC).
fit(): raw frame -> constants of one shot;  apply(): the same constants on every frame of that shot;  measure(): p5, median, p95, saturation."""
import numpy as np
W = np.array([.2126, .7152, .0722], 'f')
DAY = dict(r=((60, 82), (155, 167), (229, 234)), rs=(.392, .448), p=(64, 160, 232), s=.425, lo=(55, 150, 225, .38), hi=(999, 170, 240, .46)); NIGHT = dict(r=((42, 62), (120, 135), (185, 228)), rs=(.36, .47), p=(44, 123, 214), s=.46, lo=(35, 115, 0, 0), hi=(999, 999, 999, .50))
def measure(a): a = np.asarray(a).astype('f'); L = a @ W; x = a.max(2); return (*np.percentile(L, [5, 50, 95]), float(((x - a.min(2)) / np.maximum(x, 1)).mean()))
def ok(m, T): return all(l <= v <= h for v, l, h in zip(m, T['lo'], T['hi']))
def curve(k):
    """smooth monotone tone curve through the three knots (raw level -> wanted level)"""
    from scipy.interpolate import PchipInterpolator as P; x, y = k; x = [0, *x, 255]; y = [min(y[0] * .55, x[1] and y[0] * .55), *y, 250]
    for i in range(1, 5): x[i] = max(x[i], x[i - 1] + 4)
    return P(x, y)(np.minimum(np.arange(256.), x[-1])).astype('f')
def apply(a, c):
    """brighter without changing the hue, then the saturation of v6: out = Y + k (a - L), k and Y read from one table by the brightness L; done in strips that fit the processor cache"""
    a = np.asarray(a); N = 16; x = np.arange(255 * N + 2) / N; Y = np.interp(x, np.arange(256), curve(c['k'])).astype('f'); K = (np.minimum(Y / np.maximum(x, 1.), 2.2) * c['s']).astype('f'); M = (Y - K * x).astype('f'); out = np.empty(a.shape, 'u1')
    for r in range(0, a.shape[0], 32):
        q = a[r:r + 32].astype('f'); i = (q @ W * N + .5).astype('i4'); k = K[i]; m = M[i]; y = Y[i]; h = np.maximum(np.maximum(q[..., 0], q[..., 1]), q[..., 2]) * k + m
        if (h > 252).any(): f = np.where(h > 252, (252 - y) / np.maximum(h - y, 1e-3), 1.).clip(0, 1).astype('f'); k = k * f; m = y + (m - y) * f
        q *= k[..., None]; q += m[..., None]; np.clip(q, 0, 255, out=q); out[r:r + 32] = q
    return out
def fit(a, T):
    a = np.asarray(a); m = measure(a); T = dict(T, p=[float(np.clip(v, l, h)) for v, (l, h) in zip(m, T['r'])], s=float(np.clip(m[3], *T['rs'])));      # touch the picture as little as possible
    x = [float(v) for v in m[:3]]; y = [float(v) for v in T['p']]; s = 1.
    for _ in range(6):
        lo, hi = .2, 2.2
        for _ in range(11):
            s = (lo + hi) / 2
            if measure(apply(a, dict(k=(x, y), s=s)))[3] > T['s']: hi = s
            else: lo = s
        q = measure(apply(a, dict(k=(x, y), s=s)))
        y = [float(np.clip(v + .7 * (t - r), 4, 248)) for v, t, r in zip(y, T['p'], q)]
    return dict(k=[[round(v, 1) for v in x], [round(v, 1) for v in y]], s=round(s, 3))
