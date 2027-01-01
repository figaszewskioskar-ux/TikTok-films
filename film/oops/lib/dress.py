"""Extra detail for the square: roof tiles, timber beams, flower boxes, bunting, puffy clouds."""
from .core import *; from .town import B, P
def facade(x, y, w, d, h, roof, beams=True, boxes=True):
    f = y - d / 2; C = [mat(c, .75, name='tile' + c) for c in roof]; z0, y0, dz, dy = h - .02, y - d * .59, h * .42, d * .53; L = math.hypot(dz, dy); a = math.atan2(dz, dy); n = int(L / .30)
    for r in range(n + 1):
        k = r / n; W = w * (1.16 - .38 * k); m = int(W / .40); [box(W / m - .03, .40, .07, C[int(rnd(r * 31 + i * 7 + x) * len(C))], None, T(x - W / 2 + (i + .5) * W / m, y0 + dy * k, z0 + dz * k + .05) @ R('X', a - .12), .025) for i in range(m)]
    if beams:
        q = '#7a4a2c'; [B(x + s * (w / 2 - .09), f - .03, .28, .18, .12, h - .4, q, None, .03, org='b') for s in (-1, 1)]; [B(x, f - .03, z, w, .12, .16, q, None, .03) for z in (2.75, h - .18) if z < h]
        if h > 4.6: [B(x + s * w * .40, f - .02, 3.9, .13, .10, 2.0, q, None, .03, R('Y', s * .42)) for s in (-1, 1)]
    if not boxes: return
    G = mat(P['leaf2'], .9)
    for s in (-1, 1): X = x + s * w * .31; B(X, f - .22, 3.20, .95, .26, .22, '#a8683a', None, .03); [B(X - .36 + i * .18, f - .24, 3.38 + .05 * (i % 2), .20, .22, .18, G if i % 2 else ('#ff5d7d', '#ffd93b', '#ffffff')[(i // 2 + int(x)) % 3], None, .05) for i in range(5)]
def bunting(a, b, sag=.5, n=14):
    a, b = Vector(a), Vector(b); C = ('#f04848', '#ffc928', '#3fae5c', '#3b8fe0', '#ffffff', '#ff8a2a'); p = lambda k: a.lerp(b, k) - Vector((0, 0, sag * 4 * k * (1 - k))); tube([p(i / 20) for i in range(21)], .018, mat('#f4ead8', .8)); th = math.atan2(b.y - a.y, b.x - a.x)
    for i in range(n): q = p((i + .5) / n); mesh([(-.17, 0, 0), (.17, 0, 0), (0, 0, -.40), (-.17, .02, 0), (.17, .02, 0), (0, .02, -.40)], [(0, 1, 2), (5, 4, 3)], mat(C[i % 6], .8), None, T(*q) @ R('Z', th) @ R('X', .15 * math.sin(i * 2)))
def puff(x, y, z, s, k=0):
    m = mat('#f4f8ff', 1., .62, name='puff')
    for i in range(16): u = rnd(k * 50 + i); v = rnd(k * 50 + i + 99); X = (u - .5) * 5.4; r = (1.25 - .30 * abs(X) / 2.7) * (.55 + .6 * v); ball(1, m, None, T(x + X * s, y + (v - .5) * s, z + (r * .55 + .9 * v * (1 - abs(X) / 2.9)) * s) @ Sc(r * s, r * s, r * .9 * s), 24)
def dress(t):
    CUR['col'] = t.c['square']; TE = ('#c8503c', '#d9634a', '#b84434'); BL = ('#3f6fb4', '#4f80c6', '#37639f'); GR = ('#3c8f78', '#4aa389', '#327c68')
    facade(-8.6, 9.2, 4, 4, 5.2, TE); facade(-4.4, 9.8, 3.7, 4, 6.3, BL); facade(8.9, 9.4, 4, 4, 5.4, GR); facade(4.4, 9., 4.4, 4, 4.9, TE, False)
    for a, b in (((-8, 7, 5.0), (.0, 9.3, 6.4)), ((.3, 9.3, 6.4), (8.2, 7, 4.8)), ((-7.6, 2, 4.6), (7.6, 4, 4.9))): bunting(a, b, .7, 20)
    for i, (x, y, z, s) in enumerate(((-9, 30, 11, 2.6), (8, 34, 13, 3.1), (-1.5, 44, 19, 3.2), (17, 36, 9, 2.4), (-19, 36, 13, 3.)))    : puff(x, y, z, s, i)
    CUR['col'] = None

def more(t):
    """home street and park"""
    CUR['col'] = t.c['home']; facade(40, 5.2, 5.2, 4, 3.6, ('#c8503c', '#d9634a', '#b84434'), False, False); facade(32.5, 9, 4, 4, 5.2, ('#3f6fb4', '#4f80c6', '#37639f')); facade(47.5, 9, 4, 4, 5.2, ('#3c8f78', '#4aa389', '#327c68')); bunting((35.2, 2.6, 3.5), (44.8, 2.6, 3.5), .55, 20)
    for i, (x, y, z, s) in enumerate(((31, 30, 11, 2.4), (47, 33, 13, 2.8), (39, 42, 18, 3.))): puff(x, y, z, s, i + 20)
    CUR['col'] = t.c['park']
    for i, (x, y, z, s) in enumerate(((-49, 30, 10, 2.5), (-33, 33, 12, 2.8), (-41, 42, 17, 3.))): puff(x, y, z, s, i + 30)
    bunting((-44.5, 2.4, 3.6), (-35.5, 2.4, 3.6), .6, 18); CUR['col'] = None
