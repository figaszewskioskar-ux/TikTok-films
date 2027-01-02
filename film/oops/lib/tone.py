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
    a = np.asarray(a).astype('f'); L = a @ W; C = curve(c['k']); Y = np.interp(L, np.arange(256), C).astype('f'); g = (Y / np.maximum(L, 1.))[..., None]
    b = a * np.minimum(g, 2.2) ; b += (Y - b @ W)[..., None]; b = Y[..., None] + (b - Y[..., None]) * c['s']      # brighter without changing the hue, then the saturation of v6
    hi = b.max(2, keepdims=True); f = np.where(hi > 252, (252 - Y[..., None]) / np.maximum(hi - Y[..., None], 1e-3), 1.).clip(0, 1); b = Y[..., None] + (b - Y[..., None]) * f
    return np.clip(b, 0, 255).astype('u1')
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
