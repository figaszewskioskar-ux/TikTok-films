"""Oops Town: square (0,0), Otto's house (40,0), park (-40,0). All sets live in one scene, so a new episode needs no modelling."""
from .core import *
P = dict(pink='#ffb3c1', mint='#a8e6cf', butter='#ffe08a', sky='#a9d8ff', lilac='#d3bdf5', peach='#ffc9a3', cream='#fff3df', roof1='#e8705f', roof2='#5f8fd0', roof3='#a66bbf', roof4='#4fae9a', wood='#a8683a', dark='#5a3b3a', stone='#c9bfd0', leaf='#63c267', leaf2='#4aa95c', grass='#8fd672')
def B(x, y, z, sx, sy, sz, c, par=None, r=.05, M=None, **q): return box(sx, sy, sz, c if not isinstance(c, str) else mat(c, .75), par, T(x, y, z) @ (M or Matrix()), r, **q)
def window(h, x, y, z, w=.75, hh=.95, lit=False):
    B(x, y, z, w + .18, .10, hh + .18, P['cream'], h, .03); B(x, y - .03, z, w, .08, hh, mat('#ffe9a0', .3, .9, name='lit') if lit else mat('#7cc4ee', .12), h, .01); B(x, y - .075, z, .05, .03, hh, P['cream'], h, .01); B(x, y - .075, z, w, .03, .05, P['cream'], h, .01); B(x, y - .10, z - hh / 2 - .13, w + .30, .22, .09, P['cream'], h, .03)
def house(x, y, rot, w, d, h, col, roof, door=.0, sign=None, lit=(1,)):
    e = empty(None, T(x, y, 0) @ R('Z', rot)); f = -d / 2; B(0, 0, 0, w, d, h, mat(col, .85), e, .14, org='b', top=1.03, topy=1.02); B(0, 0, 0, w + .10, d + .10, .28, P['stone'], e, .05, org='b'); rf = mat(roof, .8)
    box(w * 1.16, d * 1.18, h * .42, rf, e, T(0, 0, h - .04), .08, .78, .10, 'b'); B(0, 0, h - .02, w * 1.18, d * 1.2, .14, roof, e, .06); B(w * .27, d * .12, h * 1.12, .42, .42, h * .36, P['stone'], e, .05, org='b')
    B(door, f - .02, 0, 1.12, .12, 2.15, P['cream'], e, .05, org='b'); B(door, f - .07, .0, .90, .10, 2.0, mat(P['wood'], .7), e, .05, org='b'); ball(.05, mat('#ffd15a', .3), e, T(door + .32, f - .14, 1.0)); B(door, f - .30, 0, 1.3, .55, .14, P['stone'], e, .04, org='b')
    n = max(1, int(h // 2.5)); k = 0
    for fl in range(n):
        for sx in (-1, 0, 1):
            xx = sx * w * .31
            if fl == 0 and abs(xx - door) < 1.0: continue
            if fl == 0 and sign: continue
            k += 1; window(e, xx, f - .03, 1.45 + fl * 2.45, lit=k in lit)
    return e, f
def tree(x, y, s=1., c='leaf', par=None):
    e = empty(par, T(x, y, 0) @ R('Z', rnd(x + y) * 1.2) @ Sc(s, s, s)); B(0, 0, 0, .26, .26, 1.3, P['wood'], e, .06, org='b'); m = mat(P[c], .9); B(0, 0, 1.0, 1.5, 1.5, .95, m, e, .22, org='b'); B(.08, .05, 1.8, 1.1, 1.1, .8, m, e, .2, org='b'); B(-.03, 0, 2.45, .62, .62, .5, m, e, .15, org='b')
def lamp(x, y):
    e = empty(None, T(x, y, 0)); k = mat('#4a5068', .5); B(0, 0, 0, .26, .26, .22, k, e, .05, org='b'); B(0, 0, 0, .09, .09, 2.7, k, e, .03, org='b'); B(0, 0, 2.7, .34, .34, .42, mat('#ffe7a6', .3, 1.6, name='lamp'), e, .06, org='b'); B(0, 0, 3.1, .44, .44, .10, k, e, .04, org='b')
def bush(x, y, s=1., fl=None):
    e = empty(None, T(x, y, 0) @ Sc(s, s, s)); m = mat(P['leaf2'], .9); B(0, 0, -.05, .95, .7, .62, m, e, .18, org='b'); B(.42, .05, -.05, .6, .6, .45, m, e, .15, org='b')
    if fl: [B((i - 2) * .2, -.36, .25 + .16 * (i % 2), .11, .07, .11, fl, e, .03) for i in range(5)]
def planter(x, y, c):
    B(x, y, 0, .8, .45, .4, P['wood'], None, .05, org='b'); B(x, y, .32, .72, .38, .25, mat(P['leaf2'], .9), None, .09, org='b'); [B(x + (i - 1.5) * .18, y - .12 * (i % 2), .58, .13, .13, .13, c, None, .04) for i in range(4)]
def bench(x, y, rot=0.):
    e = empty(None, T(x, y, 0) @ R('Z', rot)); w = mat(P['wood'], .7); k = mat('#4a5068', .5); [B(0, yy, .46, 2.1, .15, .06, w, e, .02) for yy in (-.19, 0, .19)]; [B(0, .30, z, 2.1, .06, .14, w, e, .02) for z in (.70, .90)]; [B(sx, 0, 0, .09, .5, .45, k, e, .03, org='b') for sx in (-.85, .85)]; [B(sx, .30, .4, .08, .06, .6, k, e, .02, org='b') for sx in (-.85, .85)]; return e
def cloud(x, y, z, s): e = empty(None, T(x, y, z) @ Sc(s, s, s)); m = mat('#ffffff', .95, .25, name='cloud'); [B(a, 0, b, c, 1.1, d, m, e, .28) for a, b, c, d in ((0, 0, 3, .9), (-.5, .5, 1.5, .9), (.6, .38, 1.1, .7))]
def ground(x, w, d, y=0., cob=True):
    k = 'cobble' if cob else 'grass'
    if k not in MATS:
        m = mat('#f2dcc0', .7, name='cob') if cob else mat(P['grass'], .95, vary=.10, scale=.6)
        if cob:
            t = m.node_tree; b = t.nodes['Principled BSDF']; c = t.nodes.new('ShaderNodeTexCoord'); q = t.nodes.new('ShaderNodeTexBrick'); q.inputs['Color1'].default_value = hexk('#f3dcc2'); q.inputs['Color2'].default_value = hexk('#dcc0b4'); q.inputs['Mortar'].default_value = hexk('#b0948f'); q.inputs['Scale'].default_value = 1.; q.inputs['Mortar Size'].default_value = .035; q.inputs['Mortar Smooth'].default_value = .5; q.inputs['Brick Width'].default_value = .62; q.inputs['Row Height'].default_value = .40; bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .03; bu.invert = True
            t.links.new(c.outputs['Object'], q.inputs[0]); t.links.new(q.outputs[0], b.inputs['Base Color']); t.links.new(q.outputs[1], bu.inputs['Height']); t.links.new(bu.outputs[0], b.inputs['Normal'])
        MATS[k] = m
    n = 24; g = np.linspace(-.5, .5, n + 1); return mesh([(x * w, y * d, 0) for y in g for x in g], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], MATS[k], None, T(x, y, .0 if cob else -.015))
def hills(x):
    for i in range(7): a = (i - 3) * .42; ball(1, mat('#8ed38a' if i % 2 else '#7cc7a0', .95), None, T(x + math.sin(a) * 42, math.cos(a) * 42, -3) @ Sc(13, 9, 8 + 4 * rnd(i)), 32)
class Town:
    def __init__(s):
        s.c = {}; s.water = []
        s.c['square'] = group('square'); ground(0, 30, 30); ground(0, 110, 110, cob=False); hills(0)
        house(-8.6, 9.2, 0, 4.0, 4, 5.2, P['mint'], P['roof1'], -.0, lit=(2,)); house(-4.4, 9.8, 0, 3.7, 4, 6.3, P['pink'], P['roof2'], .6, lit=(1, 4)); house(8.9, 9.4, 0, 4.0, 4, 5.4, P['lilac'], P['roof4'], .0, lit=(3,))
        e, f = house(4.4, 9.0, 0, 4.4, 4, 4.9, P['butter'], P['roof1'], 1.2, sign=1, lit=(1, 2)); B(-.75, f - .03, 1.35, 2.1, .12, 1.3, P['cream'], e, .04); B(-.75, f - .08, 1.35, 1.9, .08, 1.1, mat('#ffe9a0', .3, .9, name='lit'), e, .01); [B(-1.4 + i * .43, f - .16, .92, .3, .16, .17, '#c9813f', e, .06) for i in range(4)]; [B(-1.8 + i * .48, f - .48, 2.28, .48, .9, .08, '#ff6f7d' if i % 2 else '#ffffff', e, .02, R('X', .38)) for i in range(8)]; B(0, f - .1, 2.86, 3.0, .14, .56, P['dark'], e, .08); text('OOPS! BAKERY', .40, mat('#fff3df', .6), e, T(0, f - .19, 2.84) @ R('X', pi / 2))
        t = empty(None, T(.15, 10.6, 0)); B(0, 0, 0, 2.3, 2.3, 7.6, P['cream'], t, .12, org='b', top=.94); B(0, 0, 7.5, 2.7, 2.7, .3, P['roof2'], t, .08); B(0, 0, 7.7, 2.3, 2.3, 1.9, P['peach'], t, .1, org='b'); box(2.9, 2.9, 2.3, mat(P['roof1'], .8), t, T(0, 0, 9.5), .05, .06, .06, 'b'); lathe([(0, 0), (.86, 0), (.86, .12), (0, .12)], mat('#ffffff', .5), t, T(0, -1.13, 8.62) @ R('X', pi / 2), 32, False); k = mat('#3a2a3a', .5); B(0, -1.28, 8.84, .09, .04, .5, k, t, .02); B(.17, -1.28, 8.62, .38, .04, .09, k, t, .02); [B(math.sin(a) * .7, -1.26, 8.62 + math.cos(a) * .7, .07, .03, .07, k, t, .01) for a in np.arange(12) * pi / 6]; window(t, 0, -1.12, 4.6); window(t, 0, -1.1, 2.4); B(0, -1.16, 0, 1.0, .1, 1.5, P['wood'], t, .05, org='b')
        for i, (y, c, r) in enumerate(((4.6, 'peach', 'roof3'), (-.2, 'sky', 'roof1'), (-5, 'pink', 'roof4'))): house(-11.6, y, pi / 2, 4.2, 4, 5 + i % 2, P[c], P[r], .2); house(11.6, y, -pi / 2, 4.2, 4, 5.8 - i % 2, P[('mint', 'butter', 'lilac')[i]], P[('roof2', 'roof3', 'roof1')[i]], -.2)
        for i, c in enumerate(('sky', 'butter', 'mint', 'pink')): house(-7.5 + 5 * i, -12.5, pi, 4.3, 4, 5.3, P[c], P['roof' + str(i % 4 + 1)], .3)
        st = mat('#d8cbe0', .7); w = mat('#4fc4ea', .08, spec=.6); fo = empty(None, T(0, 4.0, 0)); lathe([(1.75, 0), (1.85, .12), (1.72, .5), (1.85, .56), (1.85, .66), (1.55, .66), (1.5, .3), (0, .3)], st, fo, None, 12, False); lathe([(0, .55), (1.56, .55)], w, fo, None, 24); lathe([(.3, .3), (.2, 1.3), (.75, 1.5), (.82, 1.66), (.68, 1.66), (.6, 1.55), (0, 1.55)], st, fo, None, 12, False); lathe([(0, 1.63), (.69, 1.63)], w, fo, None, 24); B(0, 0, 1.55, .2, .2, .55, st, fo, .05, org='b'); ball(.17, mat('#ffd15a', .35), fo, T(0, 0, 2.2)); s.jet = [box(.07, .07, .16, mat('#c4efff', .2, .15), fo, r=.03) for _ in range(40)]
        [lamp(x, y) for x, y in ((-3.4, 5.4), (2.35, 5.4), (-7.6, -1.5), (7.6, -1.5))]; planter(-1.9, 7.9, '#ff6f7d'); planter(2.0, 7.9, '#ffd15a'); planter(7.2, 6.9, '#b06cf0'); tree(-6.6, 6.4, .95); tree(6.9, 6.0, .8, 'leaf2'); tree(-8.4, 1.8, .9, 'leaf2'); tree(8.4, 2.3, .9); [cloud(x, y, z, k) for x, y, z, k in ((-12, 30, 17, 2.2), (9, 34, 21, 2.6), (1, 38, 14, 1.8))]
        s.c['home'] = group('home'); ground(40, 7, 60, cob=True); ground(40, 110, 110, cob=False); hills(40); house(40, 5.2, 0, 5.2, 4, 3.6, P['mint'], P['roof1'], .0, lit=(2,)); house(32.5, 9, .25, 4, 4, 5.2, P['lilac'], P['roof2'], .2); house(47.5, 9, -.25, 4, 4, 5.2, P['peach'], P['roof4'], .2)
        for sd in (-1, 1): [B(40 + sd * (1.3 + i * .34), 1.9, 0, .2, .09, .85 + .08 * (i % 2), '#ffffff', None, .035, org='b') for i in range(9)]; [B(40 + sd * 2.7, 1.96, z, 3.0, .05, .09, '#ffffff', None, .02) for z in (.3, .62)]; bush(40 + sd * 1.9, 2.7, .9, '#ff6f7d' if sd < 0 else '#ffd15a'); tree(40 + sd * 4.9, 3.6, 1.1, 'leaf' if sd < 0 else 'leaf2')
        B(41.6, 2.25, 0, .09, .09, 1.1, P['wood'], None, .02, org='b'); B(41.6, 2.2, 1.1, .5, .3, .32, '#e8705f', None, .08, org='b'); cloud(33, 32, 15, 2.2); cloud(48, 34, 19, 2.4)
        s.c['park'] = group('park'); ground(-40, 110, 110, cob=False); hills(-40); q = ground(-40, 60, 3.0, -1.0); bench(-40, 1.0); lamp(-42.0, 1.3); tree(-43.6, 3.4, 1.25); tree(-36.6, 3.0, 1.1, 'leaf2'); tree(-40.5, 6.5, 1.5, 'leaf2'); tree(-46.5, 6, 1.5); tree(-34, 7, 1.5); [bush(x, y, k, c) for x, y, k, c in ((-42.3, 2.6, 1, '#ff6f7d'), (-37.9, 2.2, .9, '#ffd15a'), (-45, 1.6, .9, None))]; tree(-43.2, -8.5, 1.3); tree(-36.5, -9.5, 1.4, 'leaf2'); tree(-46, -12, 1.6, 'leaf2'); house(-40.3, -15, pi, 4.4, 4, 5.2, P['sky'], P['roof1'], .3); house(-34, -15, pi, 4, 4, 5, P['lilac'], P['roof4'], .2); bush(-41.9, -5.5, 1, '#ffd15a'); house(-44, 15, .1, 4, 4, 5.2, P['pink'], P['roof2']); house(-36, 16, -.1, 4, 4, 6, P['butter'], P['roof3']); cloud(-46, 32, 16, 2.2); cloud(-33, 34, 20, 2.4); CUR['col'] = None
    def use(s, n):
        for k, c in s.c.items(): c.hide_render = k != n
    def tick(s, t):
        for i, o in enumerate(s.jet): a = (i % 8) * pi / 4; k = (t * .9 + (i // 8) / 5 + rnd(i) * .05) % 1; r = k * .95; o.matrix_basis = T(math.cos(a) * r, math.sin(a) * r, 2.15 + .55 * k - 2.2 * k * k) @ Sc(1, 1, 1 - .3 * k)
