"""Episode 5: the town where everyone can see your thoughts.  Every function sets up one shot and returns f(t) that poses it."""
import lib.bloc, bpy; from lib.core import *; from lib import core, props, hero, kit, cast, sea as se, reef as re_, motion as mo; from lib.sea import candy, inst, OR, CO, YL, AQ, LI, PP, GN; from lib.motion import *
from lib.sea import candy, inst, OR, CO, YL, AQ, LI, PP, GN
WHO = list(re_.FOLK); SHOTS = {}
from lib import fast as _f; _f.LODS = False
import json as _j, os as _o; _p = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'ep05_light.json'); LIGHT = _j.load(open(_p)) if _o.path.exists(_p) else {}
def shot(f): SHOTS[f.__name__[1:]] = f; return f
DAY = dict(sun=(-.46, .50, -.78), col='#fff3d6', en=3.3, wk=.50, sky=('#d6fff3', '#8fedf0', '#3cc4f6', '#1a86f0'), lamp=14)
GLAD = dict(lid=1., brow=.35, mo=.55, sm=.9); JOY = dict(arc=1., brow=.4, mo=.7, sm=.9); WOW = dict(lid=1.15, brow=.55, mo=.8, sm=0., mw=.8, pup=.75)
# ---------- places ----------
def back(s):
    """far things behind every place: sand plain, dunes with homes and corals, the bubble wall"""
    E = s.bk = empty(); nz = se.nz; se.grid(lambda x, y: -.25 - .9 * ss(math.hypot(x, y - 6), 20, 46) + 1.2 * nz(x * .07, y * .07, 4) * ss(math.hypot(x, y - 4), 17, 30), (-70, 70), (-30, 84), 150, 130, se.sand(), None, E)
    for i, (x, y, r, h, c) in enumerate(((-24, 46, 15, 11, ('#ffd9b8', '#ffb48f')), (20, 50, 17, 10, ('#c9f2e0', '#8fdcc9')), (-3, 64, 22, 15, ('#ffc9d6', '#ff9fb8')), (-46, 60, 20, 16, ('#c9f2e0', '#8fdcc9')), (43, 62, 20, 15, ('#ffd9b8', '#ffb48f')))):
        se.dune(x, y, r, h, i, c, E); hz = lambda q: h * (cos(q * pi) * .5 + .5) ** .8 - .3
        for j, (q, a) in enumerate(((.05, 0.), (.42, -2.2), (.45, -1.0), (.55, -1.6))): K = HOMES[(i * 2 + j) % 6]; inst(se.home(*K), T(x + r * q * cos(a), y + r * q * sin(a), hz(q)) @ R('Z', (a + pi / 2) * .4) @ Sc(1.25, 1.25, 1.25), E)
        for j in range(5): a = -2.9 + .55 * j; q = .72; inst(se.coraltree((CO, LI, YL, PP, OR)[(i + j) % 5], j % 3), T(x + r * q * cos(a), y + r * q * sin(a), hz(q)) @ Sc(1.7, 1.7, 1.7), E)
    se.skin(E); g = np.random.default_rng(4)
    for q, (x, y, z, c, c2, n) in enumerate(((-11, 30, 13.5, OR, '#ffffff', 9), (10.5, 36, 17, YL, '#3f8fe0', 9), (-4, 44, 23, PP, '#ffffff', 8))): [inst(se.fish(c, c2), T(x + g.normal(0, 2.0), y + g.normal(0, 1.5), z + g.normal(0, 1.0)) @ R('Z', .2 * g.normal() + (pi if q == 1 else 0)) @ Sc(1.9, 1.9, 1.9), E) for _ in range(n)]
HOMES = [('snail', 1, '#ffb59a', '#ffd0b8', '#ff6f6a', '#ffe0a8', AQ), ('tower', 2, '#ffe2a0', '#fff0c8', '#19b9c0', '#ffffff', CO), ('urchin', 3, '#c6a8ff', '#a98af0', '#ffd23f', '#fff3d0', YL), ('fan', 4, '#8fe0d6', '#b8f0e6', '#ff9a4a', '#fff0d6', PP), ('tower', 5, '#ffb3cf', '#ffd6e6', '#8a63e8', '#ffe0a8', YL), ('snail', 6, '#9fe3a8', '#c6f2c0', '#ffae2e', '#ffffff', CO)]
def house(i, x, y, yaw=0., q=1.): return inst(se.home(*HOMES[i % 6]), T(x, y, 0) @ R('Z', yaw) @ Sc(q, q, q))
def square():
    """R1: round square paved with shells"""
    se.grid(lambda x, y: -.07 + .55 * ss(math.hypot(x, y - 3.5), 10.2, 14) + .25 * se.nz(x * .35, y * .35, 1) * ss(math.hypot(x, y - 3.5), 9.5, 12), (-24, 24), (-14, 26), 150, 130, se.sand()); se.scales(8.6, 2.0, -7.)
    for i, x, y, r, q in ((0, -6.6, 8.6, .42, 1.12), (1, 6.4, 8.8, -.40, 1.10), (2, -2.9, 14.2, .12, 1.10), (3, 3.6, 14.6, -.12, 1.12), (4, -9.2, 3.0, .95, 1.05), (5, 9.2, 3.2, -.95, 1.05), (4, -8.6, 16.5, .3, 1.3), (1, 9.6, 17.5, -.3, 1.3), (0, .4, 21.5, 0, 1.35)): house(i, x, y, r, q)
    for i, (x, y, c, q) in enumerate(((-4.4, 11.0, CO, 1.0), (4.7, 11.6, LI, 1.05), (-8.9, 6.1, YL, .9), (8.9, 6.4, PP, .95), (-.3, 16.8, OR, 1.2), (-5.9, 18.5, PP, 1.3), (6.3, 19, CO, 1.3), (-10.8, 9.5, LI, 1.1), (10.9, 9.8, YL, 1.1))): inst(se.coraltree(c, i % 3), T(x, y, .05) @ Sc(q * 1.25, q * 1.25, q * 1.35))
    for i, (x, y, c, H) in enumerate(((-11.2, 12.5, '#3fbf7a', 6.5), (11.4, 13.2, '#3fbf7a', 6.5), (-5.3, 15.3, '#8fd84a', 5.5), (6.9, 15.0, '#8fd84a', 5.5), (1.4, 18.6, '#3fbf7a', 6.))): inst(se.kelp(c, i % 2, H), T(x, y, 0))
    for i, (x, y) in enumerate(((-5.2, 4.9), (5.2, 4.9), (-2.1, 9.6), (2.3, 9.6), (-6.3, .2), (6.3, .2))): inst(se.jelly((PP, '#8fe9ff', '#ffd98a')[i % 3]), T(x, y, 0) @ R('Z', .05 * x))
    for i, (x, y, c, c2) in enumerate(((-7.3, 5.4, OR, '#c94a1a'), (7.2, 5.5, LI, '#5f3fb0'), (-3.3, 9.9, AQ, '#0f7f86'), (3.6, 9.8, CO, '#b03a3a'))): inst(se.sponge(c, c2, i), T(x, y, 0))
    for i, (x, y, c, c2, q) in enumerate(((-7.9, 1.9, PP, '#e86aa6', .55), (7.8, 1.6, '#ffd76a', '#f0a83a', .55), (-6.9, 6.7, GN, '#2fa86a', .5), (6.5, 6.9, PP, '#e86aa6', .5), (0., 11.6, LI, '#8a63e0', .6))): inst(se.brain(c, c2, i % 2), T(x, y, .2) @ Sc(q, q, q * .75))
    for i, (x, y, c, c2) in enumerate(((-6.9, -1.9, AQ, '#fff3d8'), (6.9, -1.8, PP, '#fff3d8'), (-1.0, 10.6, CO, '#ffe08a'), (1.4, 10.9, GN, '#fff3d8'), (-7.7, 4.0, LI, '#ffe08a'), (7.8, 4.1, OR, '#fff3d8'))): inst(se.anemone(c, c2, i), T(x, y, 0) @ Sc(1.25, 1.25, 1.25))
    [inst(se.starfish(c), T(x, y, .05) @ R('Z', i) @ Sc(.8, .8, .8)) for i, (x, y, c) in enumerate(((-3.3, -2.2, CO), (2.9, -5.0, YL), (-4.6, 2.2, LI), (3.9, 1.3, OR), (-1.9, -5.4, AQ)))]
# ---------- stage ----------
class Stage:
    def __init__(s, w=1080, h=1920, samples=16, who=None):
        setup(w, h, samples); s.cam = camera(); s.cam.data.clip_end = 400; s.sky = Sky(); s.c = {'milo': hero.Hero('milo', 'a')}; s.c.update({n: re_.Folk(n) for n in who or WHO}); s.ride = empty(); s.p = {}; s.u = {}; s.col = {}; s.org = {}; s.on = []; s.undo = None; s.rain = type('N', (), dict(amt=0, sh=[], col=None))(); s.town = type('N', (), dict(c=s.col, tick=lambda q, t: None))()
    def place(s, n, f, org=(0, 0, 0)):
        c = group(n); f(); CUR['col'] = None
        if any(org): [setattr(o, 'matrix_basis', T(*org) @ o.matrix_basis) for o in c.objects if o.parent is None]
        s.col[n] = c; s.org[n] = Vector(org); c.hide_render = True
    def reset(s):
        [o.show(False) for o in (*s.c.values(), *s.p.values())]; [hidc(c, True) for c in s.col.values()]; s.on = []; s.lk = DAY; s.amt = 1.
        for c in s.c.values(): c.p = dict(cast.REST, f={})
    def use(s, place, *names): s.pl = place; [hidc(c, n not in (place, 'back')) for n, c in s.col.items()]; O = s.org[place]; s.bk.matrix_basis = T(O.x, O.y, 0); s.ride.matrix_basis = T(*O); s.on = [n for n in names if n in s.c]; [(s.c.get(n) or s.p[n]).show(True) for n in names]; hidc(s.fl.col, False)
    def shot(s, loc, tgt, lens=40, loc2=None, tgt2=None, t=0., T_=1., shake=0.):
        k = clamp(t / max(T_, .01)); L = lambda a, b: a if b is None else tuple(lerp(x, y, k) for x, y in zip(a, b)); l, g = L(loc, loc2), L(tgt, tgt2); q = .012 + shake; O = s.org[s.pl]; aim(s.cam, tuple(x + q * sin(t * f + i) for i, (x, f) in enumerate(zip(Vector(l) + O, (1.3, 1.1, 1.7)))), Vector(g) + O, lens); s.tgt = Vector(g) + O
    def finish(s, t, **k):
        [s.c[n].apply(t) for n in s.on]; c = s.cam.location; d = Vector(s.tgt) - c; s.fl.tick(t, c, math.atan2(-d.x, d.y), s.amt); L = s.lk; li = LIGHT.get(getattr(s, 'sid', ''), {}); m = s.c['milo']; on = 'milo' in s.on; hid(s.lo, not on)
        if on: B = s.ride.matrix_basis @ T(*m.p['pos']); D = c - B.translation; D.z = 0; D.normalize(); q = B @ (D * 2.3 + Vector((-D.y * .6, D.x * .6, 1.9))); s.lo.location = q; s.lo.rotation_euler = ((B @ Vector((0, 0, 1.2))) - q).to_track_quat('-Z', 'Y').to_euler()
        ky = repr((sorted(L.items()), sorted((a, b) for a, b in li.items() if a in ('fill', 'ex'))))
        if ky == s.ky: return
        s.ky = ky; s.lo.data.energy = L['lamp']; [setattr(e, 'color', hexk(x)) for e, x in zip(s.sky.e, L['sky'])]; s.sky.k.default_value = L['wk'] * li.get('fill', 1.); bpy.context.scene.view_settings.exposure = li.get('ex', 0.); l = s.sky.l; l.data.energy = L['en']; l.data.angle = .03; l.data.color = hexk(L['col'])[:3]; l.rotation_euler = Vector(L['sun']).to_track_quat('-Z', 'Y').to_euler()
def extra(s):
    P = s.p; p = lambda f: props.Prop(f); s.ky = None; s.fl = se.Bubbles(); s.place('back', lambda: back(s)); s.place('r1', square); P.update({'t_' + n: re_.Thought(n) for n in re_.TH}); P['bus'] = p(lambda r: inst(se.turtle_bus(), None, r.root)); P['crab'] = p(lambda r: inst(re_.crab(), None, r.root))
    [setattr(o.root, 'parent', s.ride) for o in (*s.c.values(), *P.values()) if hasattr(o, 'root')]
    E = s.sky.e; E[0].position = 0.; E[1].position = .48; E.new(.08); E.new(.24); ld = bpy.data.lights.new('milo', 'AREA'); ld.size = .9; ld.color = hexk('#ffe2b8')[:3]; s.lo = bpy.data.objects.new('milo', ld); bpy.context.scene.collection.objects.link(s.lo); HAZE(200., '#9ff0ee', .55, 22); s.reset()
def HAZE(far, col, mx, near):
    for m in bpy.data.materials:
        if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes: continue
        t = m.node_tree; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); N = lambda x: t.nodes.new('ShaderNode' + x); L = t.links.new; r, e, x = N('MapRange'), N('Emission'), N('MixShader'); r.inputs[1].default_value = near; r.inputs[2].default_value = far; r.inputs[4].default_value = mx; L(N('CameraData').outputs['View Distance'], r.inputs[0]); e.inputs[0].default_value = hexk(col); L(r.outputs[0], x.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
# ---------- acting ----------
def kid(s, n, pos, yaw=0., f=GLAD, arms=None, **k):
    h = s.c[n]; h.p.update(pos=pos if len(pos) == 3 else (*pos, 0.), yaw=yaw, f=dict(f)); h.p.update(**k)
    if arms == 'up': h.p['hr'] = (-.50, -.10, .84); h.p['hl'] = (.50, -.10, .84)
    elif arms == 'clap': h.p['hr'] = (-.16, -.42, .34); h.p['hl'] = (.16, -.42, .34)
    elif arms == 'chin': h.p['hl'] = (.13, -.34, .58)
    elif arms == 'point': h.p['hl'] = (.34, -.48, .74)
    return h
def think(s, what, who, r, up=.9, dx=0., dy=0., t=0., spin=0., tilt=.0):
    h = s.c[who]; p = Vector(h.p['pos']); z = {True: 1.585}.get(who == 'milo', h.leg + h.torso + h.head[2] * 1.05 if hasattr(h, 'head') else 1.6); a = p + Vector((0, 0, z + .04)); s.p['t_' + what].at(a, a + Vector((dx, dy, up + r)), r, t, spin, tilt)
# ---------- shots ----------
@shot
def s1(s, L, w):
    s.use('r1', 'milo', *WHO, *('t_' + n for n in re_.TH if n != 'icecream'), 'bus', 'crab')
    def f(t):
        q = sin(t * 2.2); m = s.c['milo']; m.p.update(pos=(-.08, -3.7, 0), yaw=.10 + .03 * q, head=(-.02, -.16, .03), f=dict(lid=1.12, brow=.62, bang=-.35, mo=.30, sm=-.25, mw=.85, pup=.85, look=(-.55, .05), sweat=1.)); m.p['hr'] = (-.50, -.16, .86 + .02 * q); m.p['hl'] = (.50, -.16, .86 - .02 * q); think(s, 'cake', 'milo', .74, .20, .0, .10, t, .3 * t + .4, .10)
        kid(s, 'coral', (1.20, -2.5), -.42, dict(lid=1.14, brow=.62, bang=-.16, mo=.35, sm=.5, pup=.95, look=(-.40, .18)), None, head=(-.26, -.10, -.10)); s.c['coral'].p['hr'] = (-.20, -.46, .52); s.c['coral'].p['hl'] = (.30, -.10, .10)
        kid(s, 'mayor', (-1.72, -.9), .30, dict(JOY), None, head=(0, -.1, .08)); s.c['mayor'].p['hr'] = (-.20, -.42, .34); s.c['mayor'].p['hl'] = (.20, -.42, .34); think(s, 'pizza', 'mayor', .48, .30, -.10, 0, t, .25)
        kid(s, 'finn', (1.62, 4.2), -.1, dict(JOY), 'up')
        kid(s, 'tilly', (2.25, .7), -.35, dict(GLAD, look=(-.4, .2)), 'clap'); think(s, 'sock', 'tilly', .46, .20, .05, 0, t, -.2)
        kid(s, 'pearl', (.95, .9), -.1, dict(JOY), 'up'); think(s, 'duck', 'pearl', .42, .34, .16, 0, t, .5)
        kid(s, 'rey', (-1.75, 4.6), .1, dict(GLAD, look=(.0, .3)), 'up'); kid(s, 'nori', (-2.9, 2.2), .3, dict(WOW, look=(.5, .4)), 'clap')
        s.p['crab'].root.matrix_basis = T(-1.12, -3.45, .06) @ R('Z', .30) @ Sc(.58, .58, .58); s.p['t_cookie'].at((-1.12, -3.45, .56), (-1.22, -3.45, .92), .25, t, .2)
        s.p['bus'].root.matrix_basis = T(2.5 - .25 * t, 9.5, 6.1 + .1 * q) @ R('Z', .38) @ R('X', .05) @ Sc(.95, .95, .95)
        s.shot((.05, -10.0, 2.55), (.05, 0, 2.05), 25.5, (.05, -9.7, 2.5), (.05, 0, 2.05), t, L)
    return f
