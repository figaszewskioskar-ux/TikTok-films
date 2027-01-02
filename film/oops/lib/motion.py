"""Movement that reads as alive at a true 30 fps: real walk cycles, damped follow-through, idle life, lip movement from the recording.
play(s, f, t): runs the shot function f at t and at the 11 frames before, then every body part follows with its own spring -
body first, head 1-2 frames later, arms 2-3 frames later with a small overshoot.  Nothing is interpolated between pictures: each frame is posed by itself."""
import json, os; from .core import *; from . import cast
sin, cos = math.sin, math.cos; F_ = 1 / 30
def kern(w, z, n=12):
    """impulse response of a damped spring, sampled per frame; sums to 1"""
    t = np.arange(n) * F_; d = w * math.sqrt(max(1e-4, 1 - z * z)); h = np.exp(-z * w * (t + F_ / 2)) * np.sin(d * (t + F_ / 2)); return h / h.sum()
N = 12; BODY, HEAD, ARM, FACE = kern(26, .72), kern(21, .64), kern(17, .56), kern(62, .95); HAIR = kern(13, .34)
DEF = dict(lid=1., tilt=0., brow=0., bang=0., mw=1., mo=0., sm=.4, mx=0., pup=1., wob=0., arc=0., sqz=0., grit=0., sweat=0., blush=0., puff=0.)
def unwrap(A):
    for i in range(1, len(A)): A[i] += 2 * pi * round((A[i - 1] - A[i]) / (2 * pi))
    return A
def rest_hand(h, sd): return Vector((sd * (h.tw * .5 + h.armw * .48 + .05), -.03, h.torso - h.armw * .35 - h.AL))
def local_hand(h, p, key, sd):
    q = p[key]
    if q is None: return rest_hand(h, sd)
    if q[0] == 'w': o = h.p; h.p = p; m = (h.M_root() @ h.M_body()).inverted(); h.p = o; return m @ Vector(q[1])
    return Vector(q)
def life(h, t):
    """never a frozen doll: breathing every ~2 s, small weight shifts, glances"""
    p = h.p; a = h.seed * 1.37; b = sin(t * 3.1 + a); p['sq'] = p['sq'] + .007 * b; hd = p['head']; p['head'] = (hd[0] + .018 * sin(t * 1.9 + a), hd[1] + .050 * sin(t * .83 + a) + .03 * sin(t * 1.7 + 2 * a), hd[2] + .022 * sin(t * 1.3 + a)); p['roll'] += .010 * sin(t * 1.15 + a)
    for k, sd in (('hr', -1), ('hl', 1)):
        if p[k] is None: q = rest_hand(h, sd); p[k] = (q.x + sd * .012 * b, q.y - .012 * sin(t * 1.5 + a), q.z + .012 * b)
def play(s, f, t):
    from .hero import Hero
    R0 = lambda: [setattr(h, 'p', dict(cast.REST, f={})) for n, h in s.c.items() if n in s.on and n != 'biscotti']; Q = {n: [] for n in s.on if n != 'biscotti'}
    for k in range(N - 1, -1, -1):      # oldest first; the last call leaves props, camera and giant exactly at t
        R0(); u = max(0., t - k * F_); f(u)
        for n in Q:
            if n in s.on: life(s.c[n], u); Q[n].append(s.c[n].p)
    for n, P in Q.items():
        if n not in s.on or not P: continue
        h = s.c[n]; P = P[::-1]; p = dict(P[0]); m = len(P); g = lambda K, v: float(np.dot(K[:m], v) / K[:m].sum())
        if p.get('raw'): h.p = p; continue
        y = unwrap([q['yaw'] for q in P]); p['yaw'] = g(BODY, y)
        for k in ('lean', 'roll', 'twist', 'sq'): p[k] = g(BODY, [q[k] for q in P])
        p['head'] = tuple(g(HEAD, [q['head'][i] for q in P]) - (.20 * (p['yaw'] - y[0]) if i == 1 else 0) for i in range(3))
        for key, sd in (('hr', -1), ('hl', 1)):
            if p[key] is not None and p[key][0] == 'w': continue
            V = [local_hand(h, q, key, sd) for q in P]; p[key] = tuple(g(ARM, [v[i] for v in V]) for i in range(3))
        ks = set().union(*[q['f'] for q in P]); fc = {k: g(FACE, [q['f'].get(k, DEF.get(k, 0.)) for q in P]) for k in ks if k not in ('look', 't')}; fc['look'] = tuple(g(FACE, [q['f'].get('look', (0, 0))[i] for q in P]) for i in (0, 1)); p['f'] = {k: (v if k not in ('mo', 'lid', 'puff') else max(0., v)) for k, v in fc.items()}
        if getattr(h, 'hairp', None):      # curls and scarf ends arrive last
            d = [g(HAIR, [q[k] for q in P]) - p[k] for k in ('lean', 'roll')]; z = [q['pos'][2] for q in P]; vz = g(HAIR, z) - z[0]; e = [g(HAIR, [q['head'][i] for q in P]) - p['head'][i] for i in range(3)]; c = lambda v, m=.16: clamp(v, -m, m); h.hairp.matrix_basis = T(0, 0, h.head[2] * .55) @ R('Z', c(.35 * e[1])) @ R('X', c(.8 * (d[0] + e[0]))) @ R('Y', c(.8 * (d[1] + e[2]))) @ Sc(1, 1, 1 + c(.5 * vz, .10)) @ T(0, 0, -h.head[2] * .55); h.tail.matrix_basis = h.tail_ @ R('X', c(-1.6 * d[0] - 1.2 * vz - .03 * sin(t * 2.2), .5)) @ R('Y', c(2.0 * d[1] + .8 * (y[0] - p['yaw']), .4)) @ h.tail_.inverted()
        h.p = p
# ---------- walking ----------
GAIT = dict(walk=(.41, .075, .035, 0.), tip=(.235, .10, .125, .045), run=(.62, .13, .16, .05))      # swing, foot lift, lean, heels up
def speed(h, style='walk', k=1.): A = GAIT[style][0]; c = .8 if style != 'run' else .52; return 4 * h.leg * k * sin(A) / c      # m/s so that a double step takes 24 frames
def gait(h, d, style='walk', on=1., ph=0., arms=True):
    """legs, hips and arms for the distance d already covered.  Feet on the ground stay where they are (no sliding); contact-down-passing-up, hips rise and fall by themselves"""
    A, LF, LN, UP = GAIT[style]; A *= on; p = h.p; k = p.get('k', 1.); st = 2 * h.leg * k * sin(A) + 1e-6; u = d / (2 * st) + ph + rnd(h.seed) if on > .02 else 0.; L, U = [], []; zz = 1.
    for j in (0, .5):
        q = (u + j) % 1
        if q < .5: x = 1 - 4 * q; lift = 0.; zz = min(zz, cos(math.asin(sin(A) * abs(x)))) if 1 else 0
        else: w = (q - .5) * 2; x = -1 + 2 * ss(w); lift = LF * sin(pi * w) ** 1.2 * (1 - .25 * w)
        L.append(-math.asin(clamp(sin(A) * x, -1, 1)) + (.15 * on if style == 'tip' else 0.)); U.append(lift * on * h.leg / .55)
    p['legs'] = tuple(L); p['lift'] = tuple(U); x, y, z = p['pos']; p['pos'] = (x, y, z + h.leg * k * (zz - 1) + UP * on + (.06 * on * abs(sin(2 * pi * u)) if style == 'run' else 0)); p['lean'] += LN * on; s = sin(2 * pi * u); p['roll'] += .035 * on * s; p['twist'] += .10 * on * cos(2 * pi * u); p['head'] = (p['head'][0] - .6 * LN * on, p['head'][1] - .08 * on * cos(2 * pi * u), p['head'][2])
    if arms and style != 'tip':
        c = cos(2 * pi * u) * on * (.30 if style == 'walk' else .42)
        for key, sd in (('hr', -1), ('hl', 1)): q = rest_hand(h, sd); p[key] = (q.x, q.y + sd * c * 1.0 - .02, q.z + .35 * abs(c) * .5 + (.22 if style == 'run' else 0))
    elif arms:      # tiptoe: bent arms balance in front
        for key, sd in (('hr', -1), ('hl', 1)): p[key] = (sd * (h.tw * .5 + .13), -.30 + .03 * s * sd, h.torso * .62 + .05 * s * sd)
    return u
def path(h, t, a, b, style='tip', t0=0., v=None, stop=None, **k):
    """walk from a towards b (x, y, z) at the natural speed, already moving at t0 (may be negative); brakes in ~6 frames at b or at time `stop`"""
    a, b = Vector(a), Vector(b); D = (b - a).length; v = v or speed(h, style, h.p.get('k', 1.)); q = max(0., t - t0); T_ = D / v; 
    if stop is not None: T_ = min(T_, max(.01, stop - t0))
    r = .22; d = v * q if q < T_ - r else v * (T_ - r) + v * r * .5 * (1 - (1 - min(1., (q - T_ + r) / r)) ** 2) if T_ > r else 0.; on = 1. - ss(q, T_ - r, T_ + .06) if T_ > r else 0.; u = (b - a).normalized(); h.p['pos'] = tuple(a + u * min(d, D)); h.p['yaw'] = math.atan2(u.x, -u.y); gait(h, d, style, on, **k); return on
# ---------- talking ----------
ENV = {}
def voice(ep, g):
    """how far the mouth is open at film time g (0..1), from the loudness of the recording itself"""
    if ep not in ENV: ENV[ep] = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'episodes', f'{ep}_mouth.json')))
    E = ENV[ep]; x = g * 60; i = int(x); return 0. if i < 0 or i + 1 >= len(E) else lerp(E[i], E[i + 1], x - i) / 100
def jump(q, h, d): return 4 * h * (q / d) * (1 - q / d) if 0 < q < d else 0.
def squash(q, d, k=.10):
    """squash before take-off and on landing, stretch in the air; q = time since the jump started, d = its length"""
    return 1 - k * math.exp(-((q + .05) / .05) ** 2) + .6 * k * (0 < q < d) * abs(cos(pi * q / d)) - k * 1.1 * math.exp(-((q - d - .04) / .05) ** 2) + .35 * k * math.exp(-((q - d - .17) / .05) ** 2)
