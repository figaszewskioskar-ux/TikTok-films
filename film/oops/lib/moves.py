"""Reusable acting: every function sets a pose for time t (seconds inside the shot)."""
from .core import *
sin = math.sin; cos = math.cos
def local(h, pos, rx=0., ry=0., rz=0.): return h.M_root() @ T(*pos) @ R('Z', rz) @ R('X', rx) @ R('Y', ry)
def put_umb(u, M): u.M = M; u.root.matrix_basis = M
def on_head(h, z=.0):
    """matrix of the spot on top of the head (for things that land there)"""
    a = h.p['head']; return h.M_root() @ h.M_body() @ T(0, 0, h.torso) @ R('Z', a[1]) @ R('X', a[0]) @ R('Y', a[2]) @ T(0, 0, h.head[2] + z)
def sit_fish(s, t, h, t0=-9., z=.06):
    """running gag: a fish that lives on Grandpa's cap"""
    f = s.p['fish']; q = t - t0; b = abs(sin(q * 9)) * .05 * math.exp(-1.2 * max(0, q % 1.6)); f.root.matrix_basis = on_head(h, z) @ T(0, 0, b) @ R('Y', .12 * sin(q * 13)) @ Sc(1.15, 1.15, 1.15); f.tail.matrix_basis = T(.13, 0, .08) @ R('Z', .7 * sin(q * 15)) @ T(.03, 0, 0)
def idle(h, t, k=1.):
    a = t * 2.2 + h.seed; h.p['sq'] = 1 + .010 * k * sin(a); hd = h.p['head']; h.p['head'] = (hd[0] + .02 * k * sin(a * .7), hd[1] + .03 * k * sin(a * .43), hd[2] + .015 * k * sin(a * .6))
def walk(h, t, a, b, T_, rate=1.9, arms=True, run=False):
    """walk from a to b in T_ s, facing the way it goes"""
    k = clamp(t / T_); d = (b[0] - a[0], b[1] - a[1]); L = math.hypot(*d); on = 1. if 0 <= t < T_ and L > .01 else 0.; ph = t * rate * (1.5 if run else 1) * 2 * pi; A = (.75 if run else .5) * on
    h.p['pos'] = (lerp(a[0], b[0], k), lerp(a[1], b[1], k), abs(sin(ph / 1)) * (.07 if run else .035) * on)
    if L > .01: h.p['yaw'] = math.atan2(d[0], -d[1])
    h.p['legs'] = (A * sin(ph), -A * sin(ph)); h.p['lean'] = (.18 if run else .05) * on; h.p['roll'] = .04 * sin(ph) * on
    if arms:
        for key, sd, s in (('hr', -1, -1), ('hl', 1, 1)): h.p[key] = (sd * (h.tw * .5 + .12), -.34 * s * sin(ph) * on - .04, h.torso - 1.0 * h.L * (1.62 if not run else 1.1))
    return ph
def carry(h, u, side=1, up=.55, fwd=-.34, tx=0., ty=0., z1=.14, out=.16):
    """one hand holds the umbrella upright beside the body; side 1 = her left (viewer right)"""
    put_umb(u, local(h, (side * (h.tw * .5 + out), fwd, h.leg + h.torso * up - z1), tx, ty)); h.p['hl' if side > 0 else 'hr'] = u.grip(z1)
def wrestle(h, u, t, force=1., z0=None, a=.16, b=.52):
    """both hands fight a stuck umbrella: handle hand pulls down, runner hand shoves up"""
    j = sin(t * 23) * .016 * force; g = max(0, sin(t * 5.2)) ** 2 * force; z = (h.leg + h.torso * .22 if z0 is None else z0); put_umb(u, local(h, (-.20 + j, -h.head[1] * .5 - .20, z - .06 + .05 * g), .10 - .16 * g, .80 + .07 * sin(t * 2.6) + j * 2)); h.p['hr'] = u.grip(a); h.p['hl'] = u.grip(b + .20 * g); h.p['lean'] = -.04 - .16 * g; h.p['roll'] = .07 * sin(t * 2.6); h.p['sq'] = 1 - .04 * g + .01 * sin(t * 23); hd = (.06 - .12 * g, .05 * sin(t * 2.6), .10 * sin(t * 2.6)); h.p['head'] = hd; h.p['legs'] = (-.10 * g, .14 * g); return g
def strain(g, t): return dict(lid=.62 - .30 * g, tilt=.22, brow=-.45, bang=.34, mw=1.15, mo=.26 + .14 * g, sm=-.30, look=(0, -.5))
def shared(a, b, u, pos, t, za=.30, zb=.18, ka='hl', kb='hr', tilt=0.):
    """umbrella upright between two people"""
    u.at(pos, .02 * sin(t * 2), tilt + .02 * sin(t * 1.7)); a.p[ka] = u.grip(za); b.p[kb] = u.grip(zb)
def popk(t, t0): return 0. if t < t0 else back((t - t0) / .34, 2.6)
def jaw(t, a, b, f=7.): return 0. if not a <= t <= b else .12 + .5 * abs(sin((t - a) * f * 1.7)) * abs(cos((t - a) * f * .6 + .4))
HAPPY = dict(lid=1., brow=.35, bang=-.10, mw=1.1, mo=.45, sm=.9); SAD = dict(lid=.78, tilt=-.22, brow=.1, bang=-.40, mw=.7, mo=0., sm=-.8); GRUMP = dict(lid=.52, tilt=.16, brow=-.55, bang=.36, mw=.8, mo=0., sm=-.75); SMUG = dict(lid=.62, brow=.35, bang=.05, mw=.8, mo=0., sm=1.); SHOCK = dict(lid=1.15, brow=.5, bang=-.18, mw=.6, mo=.9, sm=0., pup=.75)
def mixf(a, b, k): D = dict(lid=1., tilt=0., brow=0., bang=0., mw=1., mo=0., sm=.4, pup=1., arc=0., sqz=0., grit=0., sweat=0., blush=0.) if any(q in f for f in (a, b) for q in ('arc', 'sqz', 'grit', 'sweat', 'blush')) else dict(lid=1., tilt=0., brow=0., bang=0., mw=1., mo=0., sm=.4, pup=1.); return {q: lerp(a.get(q, v), b.get(q, v), k) for q, v in D.items()} | dict(look=tuple(lerp(x, y, k) for x, y in zip(a.get('look', (0, 0)), b.get('look', (0, 0)))))
