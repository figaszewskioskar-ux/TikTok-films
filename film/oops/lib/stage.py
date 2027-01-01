"""Stage = one persistent scene with the whole library; episodes only direct it."""
from .core import *; from . import cast, town, props; import json
RAINBOW = ['#ff5d5d', '#ff9d3c', '#ffd93b', '#5fd068', '#3fc1e8', '#5b7cf0', '#a66bf0', '#ff7fc0']
class Stage:
    def __init__(s, w=1080, h=1920, samples=12, who=None):
        setup(w, h, samples); s.cam = camera(); s.sky = Sky(); s.town = town.Town(); s.c = {n: cast.make(n) for n in (who or cast.CAST)}; s.c['biscotti'] = cast.Pigeon(); s.rain = props.Rain(); s.burst = [props.Burst() for _ in range(3)]; s.splash = props.Splash(); s.u = {}; s.p = {}; U = props.Umbrella
        s.u.update(otto=U(['#3b5fc0', '#5f86e8'], shaft=1.12, rad=.92), nia=U(['#ff5fa2', '#fff0f6'], shaft=.86, rad=.62, handle='#12c4ba'), crank=U(['#8a8794', '#7a7785'], RAINBOW, 1.62, 1.20), tiny=U(['#ff9d3c', '#fff3df'], shaft=.50, rad=.30, handle='#a8683a'))
        for i, c in enumerate((['#ff6f59', '#fff3df'], ['#54c46a', '#d9f7c8'], ['#ffc93b', '#fff3df'], ['#b06cf0', '#e9d5ff'], ['#3fc1e8', '#e2f8ff'])): s.u[f'x{i}'] = U(c, shaft=1.28, rad=.92)
        s.p.update(mop=props.Prop(props.mop), worm=props.Prop(props.worm), puddle=props.Prop(props.puddle), rays=props.Prop(props.rays), fish=props.Prop(props.fish), ring=props.Prop(props.ring)); s.reset()
    def reset(s):
        for o in (*s.c.values(), *s.u.values(), *s.p.values(), *s.burst, s.splash): o.show(False)
        for n, c in s.c.items(): c.p = dict(cast.REST, f={}) if n != 'biscotti' else None or c.p
        s.c['biscotti'].rest(); s.sky.side(False); s.on = []; s.rain.sh = []; s.rain.amt = 0; s.weather = ('sun',); s.rainbox = (7., 8., 6.5)
    def use(s, place, *names, rain=0., weather=None):
        s.place = place; s.town.use(place); s.rain.amt = rain; s.weather = (weather or ('storm' if rain else 'sun'),); s.on = [x for x in names if x in s.c]
        for n in names: (s.c.get(n) or s.u.get(n[2:] if n[:2] == 'u_' else n) or s.p.get(n)).show(True)
    def shot(s, loc, tgt, lens=40, loc2=None, tgt2=None, t=0., T_=1., shake=0., ease=True):
        k = t / max(T_, .01); k = ss(k) * .6 + k * .4 if ease else k; L = lambda a, b: a if b is None else tuple(lerp(x, y, k) for x, y in zip(a, b)); l, g = L(loc, loc2), L(tgt, tgt2); q = .012 + shake; l = tuple(x + q * math.sin(t * f + i) for i, (x, f) in enumerate(zip(l, (1.3, 1.1, 1.7)))) if not shake else tuple(x + shake * math.sin(t * f * 9 + i) for i, (x, f) in enumerate(zip(l, (3.3, 2.1, 4.7)))); aim(s.cam, l, g, lens); s.tgt = g
    def finish(s, t, **sky):
        for n in s.on: s.c[n].apply(t)
        s.sky.set(*s.weather, **sky); s.town.tick(t)
        if s.rain.amt > 0: s.rain.tick(t, s.tgt, s.rain.amt, s.rainbox, cam=s.cam.location)
        else: s.rain.col.hide_render = True
    def shelter(s, u): m = s.u[u].M @ Vector((0, 0, s.u[u].L)); s.rain.sh.append((m.x, m.y, m.z, s.u[u].rad * 1.05 * s.u[u].k))
def avatar(s):
    """channel picture: Nia's big OOPS grimace, one hand on her head, a sweat drop"""
    s.reset(); s.use('home', 'nia', 'rays'); s.town.use('-'); n = s.c['nia']; s.p['rays'].at((0, 2.6, 1.10)); CUR['col'] = n.col
    for m, c in (('ray', '#5a2bff'), ('ray', '#8a4dff')): pass
    for o, c in zip(s.p['rays'].root.children[:2], ('#6a35f2', '#8f5bff')): x = o.data.materials[0].node_tree.nodes['Principled BSDF']; x.inputs['Base Color'].default_value = hexk(c); x.inputs['Emission Color'].default_value = hexk(c)
    f = n.face; f.eh *= 1.16; f.ew *= 1.10; f.zc -= .012; f.mz += .012; f.browh *= 1.3
    n.p.update(pos=(0, 0, 0), yaw=.12, lean=.08, head=(-.02, -.06, .17), f=dict(lid=1.15, look=(.12, .0), brow=.02, bang=-.34, mw=1.45, mo=.48, sm=-.55, pup=.62))
    W = mat('#ffffff', .3, .25, name='tooth'); w = f.mw * 1.45 * (1 - .25 * .48 * .45); Hm = f.mw * .95 * .48 + .016
    for i in range(6):
        u = (i - 2.5) / 3.25; e = math.sqrt(1 - abs(u) ** 2.6); m = -.55 * f.mw * .42 * (u * u - .5) + f.mz; h = e * Hm * .5 - .007
        for sg in (0, 1): box(w * .139, .012, h * .95, W, n.hd, T(u * w / 2, f.y - .010, m - .006 - h / 2 - sg * h) @ R('Y', .22 * u), .007)
    d = mat('#6fdcff', .12, .25, name='sweat'); ball(.036, d, n.hd, T(.235, f.y - .02, .42), 16, (1, .7, 1.1)); lathe([(.034, 0), (.018, .035), (.0, .075)], d, n.hd, T(.235, f.y - .02, .435) @ Sc(1, .7, 1), 16); CUR['col'] = None
    u = s.u['crank']; u.show(True); u.shape(1.); A = Vector((-.02, 1.00, 1.24)); Q = Vector((.40, -.34, .78)); dr = (A - Q).normalized(); q = dr.to_track_quat('Z', 'Y').to_matrix().to_4x4(); k = (A - Q).length / u.L; u.M = T(*Q) @ q @ R('Z', .39) @ Sc(k * .86, k * .86, k); u.root.matrix_basis = u.M
    n.p['hr'] = ('w', (-.27, -.16, 1.45)); n.p['hl'] = u.grip(.12); s.shot((-.05, -3.0, 1.14), (.0, 0, 1.22), 50); s.finish(1.3); s.sky.set('sun')
