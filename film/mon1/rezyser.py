"""MONITORING 24/7, odc. 1: ustawienia aktorów w oknie i na dole (wspólne dla wszystkich ujęć)."""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blend3d'))
from sety import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ludzie')); from obsada2 import Halina, Zdzisiek, Mariusz, Mama; import sety as _S; from kot2 import kot; from przechodnie import przechodzien; _S.kot = kot; _S.przechodzien = przechodzien; from chwyty import chwyc, walec, plyta, suma, pisz as pisz_, zamknij
OX, OZ = OKH['x'], OKH['z']; TU = os.path.dirname(os.path.abspath(__file__))
def wsp(P):
    bpy.context.view_layer.update(); return np.array(P.g.matrix_world)
def swiat(P, p): m = wsp(P); return m[:3, :3] @ np.array(p, float) + m[:3, 3]
def lok(P, p): m = np.linalg.inv(wsp(P)); return m[:3, :3] @ np.array(p, float) + m[:3, 3]
def lokd(P, d): return wsp(P)[:3, :3].T @ np.array(d, float)
def rekaS(P, q, n, poza, palce, grzb, lk): P.reka(q, lok(P, n), poza, lokd(P, palce), lokd(P, grzb), lokd(P, lk))
def chwycS(P, q, c, os_, r, palce, grzb, lk, sdf=None, **k): return chwyc(P, q, lok(P, c), lokd(P, os_), r, lokd(P, palce), lokd(P, grzb), lokd(P, lk), sdf=(lambda p, m=wsp(P): sdf(p @ m[:3, :3].T + m[:3, 3])) if sdf else None, **k)
MOWA = {}
if os.path.exists(TU + '/mowa.json'): MOWA = json.load(open(TU + '/mowa.json'))
def usta(kto, t):
    """układ ust z czasów głosek nagrania; z = głośność 0..1"""
    A = MOWA.get(kto, []); W = np.zeros(len(USTA) + 1); K = list(USTA) + ['press']; out = np.zeros(len(K)); sw = 0
    for a, b, z, g in A:
        c = (a + b) / 2; s = max(.045, (b - a) * .62); 
        if abs(t - c) > .3: continue
        w = math.exp(-((t - c) / s) ** 2); v = WIZ[wiz(z)] if z.strip() else {}; out += w * np.array([v.get(k, 0) * (g if k in ('open',) else 1) for k in K]); sw += w
    if sw < 1e-3: return {}
    d = dict(zip(K, out / max(sw, .55))); d['open'] = min(1.2, 1.28 * d['open'] ** .84 * dict(M=1.45, A=1.3, Z=1.4, D=1.15, H=1.42).get(kto, 1.12)); return d
def energia(kto, t, s=.20):
    """gładka obwiednia głośności 0..1: s=.20 całe zdanie, s=.08 akcent na sylabie"""
    w = 0; e = 0
    for a, b, z, g in MOWA.get(kto, []):
        c = (a + b) / 2
        if abs(t - c) < 3 * s: k = (b - a) * math.exp(-((t - c) / s) ** 2); e += k * (g if z.strip() else 0)
    return min(1., e / (s * 1.77) * 1.5)
def szum1(t, f=1., z=0):
    """gładki szum -1..1 (ruch mniej mechaniczny niż sinus)"""
    t = t * f; k = math.floor(t); return (hsh(k * 7.13 + z * 31.7) + (hsh((k + 1) * 7.13 + z * 31.7) - hsh(k * 7.13 + z * 31.7)) * gladko(t - k)) * 2 - 1
def mowi(kto, t): return any(a - .05 <= t <= b + .05 for a, b, z, g in MOWA.get(kto, []) if z.strip())
def mrug(t, s=0):
    """mruganie co 2–4 s"""
    k = int((t + s * 1.37) / 2.9); c = k * 2.9 + .4 + 2.0 * hsh(k + s * 17) - s * 1.37; return max(0, 1 - abs(t - c) / .09) if abs(t - c) < .09 else 0
fala = lambda t, f, p=0.: math.sin(t * f + p)
def klucz(t, *K):
    """płynne przejście między kluczami (czas, wartość…)"""
    for (a, *x), (b, *y) in zip(K[:-1], K[1:]):
        if t < a: break
        if t <= b: k = gladko((t - a) / max(1e-6, b - a)); r = [p + (q - p) * k for p, q in zip(x, y)]; return r if len(r) > 1 else r[0]
    r = K[0][1:] if t < K[0][0] else K[-1][1:]; return list(r) if len(r) > 1 else r[0]

import obsada as _O; TAB_H0, TAB_Z0 = _O.TAB_H, _O.TAB_Z
def za_sciana(P, zp, y0=.045):
    """wszystko poniżej parapetu zostaje za ścianą (żadnych prześwitów pod oknem)"""
    def f(v):
        m = np.array(P.g.matrix_basis if P.g.parent is None else P.g.matrix_world); P_ = np.array(P.g.location); R = np.array(P.g.rotation_euler.to_matrix()); w = v @ R.T + P_; k = np.clip((zp + .035 - w[:, 2]) / .03, 0, 1); w[:, 1] = np.where(w[:, 1] < y0, w[:, 1] + (y0 - w[:, 1]) * k, w[:, 1]); w[:, 2] = np.maximum(w[:, 2], zp - .015); return (w - P_) @ R
    P.klamp = f
def okt(T): return [(z, a, b if z > -.30 else min(b, .07), c, y) for z, a, b, c, y in T]
class Para:
    """Halina i Zdzisiek oparci w oknie"""
    def __init__(s, kto='hz', hx=-.31, zx=.32):
        s.H = s.Z = None; import obsada as O; O.TAB_H = okt(TAB_H0); O.TAB_Z = okt(TAB_Z0); z0 = OZ + .345; s.wg = []
        if 'h' in kto: s.H = Halina(); s.H.g.location = (OX + hx, .10, z0); s.H.g.rotation_euler = (.20, 0, .05)
        if 'z' in kto: s.Z = Zdzisiek(spodnie=False); s.Z.g.location = (OX + zx, .12, z0 + .01); s.Z.g.rotation_euler = (.17, 0, -.05)
        [setattr(o_, 'hide_render', True) for o_ in (s.H.g.children_recursive if s.H else []) if o_.name.split('.')[0] in ('spodnica', 'pasek')]; [za_sciana(q, OZ) for q in (s.H, s.Z) if q]; s.hx, s.zx = hx, zx; s.pd = poduszka(OX, -.015, OZ + .058, 1.5, .32, .125, wg=((hx - .14, -.05, .10, .022), (hx + .16, -.05, .10, .022), (zx - .14, -.05, .10, .022), (zx + .16, -.05, .10, .022)))
    def halina(s, t, rece='zlozone', yaw=0, pitch=.05, roll=0, spoj=(0, 0), brew=0, brewk=0, usm=0, squint=0, szer=0, wych=0., us=None, wsk=(-.2, -.75, -.35), **k):
        P = s.H; m = usta('H', t) if us is None else us; e = m.get('open', 0); br = fala(t, 1.7); E = energia('H', t) if us is None else e; A = energia('H', t, .08) if us is None else 0; N = lambda f, z: szum1(t, f, z); P.g.location = (OX + s.hx + .010 * E * N(1.6, 1), .10 - wych - .014 * E, OZ + .345 + .004 * br + .014 * A); P.g.rotation_euler = (.20 + wych * .7 + .012 * fala(t, 1.1) + .035 * E + .02 * A, .012 * fala(t, .9, 1) + .035 * E * N(1.5, 2), .05 + .06 * E * N(1.3, 3)); m = {**m, 'smile': m.get('smile', 0) + usm}
        P.glowa(yaw=yaw + .03 * N(.7, 4) + .17 * E * N(2.4, 5), pitch=pitch + .02 * fala(t, 1.9) + .13 * A - .12 * E, roll=roll + .03 * N(.6, 6) + .12 * E * N(1.9, 7), usta=m, brew=brew + .45 * E + .25 * A, brewk=brewk, spoj=spoj, squint=squint, szer=szer, mrug=k.get('mrugn', mrug(t, 1))); X = OX + s.hx; zb = OZ + .152
        if rece in ('zlozone', 'wskaz', 'broda', 'macha', 'walki'):
            rekaS(P, 'l', (X - .02, -.175, zb + .004), 'plask' if rece == 'zlozone' else 'luz', (-1, .10, -.05), (.05, -.35, 1), (1, .1, -.5))
            if rece == 'zlozone': rekaS(P, 'p', (X - .03 + .0, -.110, zb + .046 + .004 * e), 'luz', (1, -.28, -.12), (0, -.35, 1), (-1, .2, -.5))
            elif rece == 'wskaz': d = nrm(V(.10, -.62, -.62 + .10 * fala(t, 8))); rekaS(P, 'p', V(X - .085, -.235 + .012 * fala(t, 8, 1), OZ + .285), 'wskaz', d, (-.15, -.7, .7), (-1, .25, -.45))
            elif rece == 'broda': rekaS(P, 'p', (X - .10, -.14, OZ + .30), 'luz', (.5, .2, .9), (-.4, -.8, .2), (-.5, 0, -1))
            elif rece == 'walki': rekaS(P, 'p', (X - .205, .0 + .01 * fala(t, 6), OZ + .44 + .012 * fala(t, 6, 1)), 'szczypta', (.42, .0, .9), (-.85, -.4, .2), (-1, .1, -.6))
            else: rekaS(P, 'p', (X - .195 + .035 * fala(t, 9), -.20, OZ + .41 + .02 * fala(t, 9, 1)), 'otwarta', (-.15 + .28 * fala(t, 9), -.3, 1), (.1, 1, .3), (-.7, .3, -1))
        elif rece == 'wskazL': rekaS(P, 'p', (X - .02, -.150, zb + .012), 'luz', (1, .05, -.05), (.0, -.35, 1), (-1, .1, -.5)); d = nrm(V(*wsk)); rekaS(P, 'l', V(X + .325, -.165, OZ + .355) + d * (.02 * fala(t, 17)), 'wskaz', nrm(V(.82, -.12, .42 + .10 * fala(t, 17))), (-.35, -.62, .70), (.35, -.1, -1))
        elif rece == 'lornetka': s.lornety(P, X, t)
    def lornety(s, P, X, t, dz=0.):
        """lornetka przy oczach, obie dłonie na tubusach"""
        e = P.C.oko; sc = e[0] / .034 * .97
        if not hasattr(P, 'lor'): P.lor = lornetka(P.gl.g); P.lor.scale = (sc / P.R,) * 3; P.lor.location = (0, (e[1] - P.hc[1] - P.odlor) / P.R, (e[2] - P.hc[2]) / P.R); P.lor.rotation_euler = (.03, 0, 0)
        bpy.context.view_layer.update(); L = np.array(P.lor.matrix_world); r = nrm(L[:3, 0]); f = -nrm(L[:3, 1]); u = nrm(L[:3, 2]); c = L[:3, 3]
        for q, z in (('p', -1), ('l', 1)): T = c + r * z * .034 * sc + f * .064 * sc; chwycS(P, q, T - u * .004, f, .029 * sc, nrm(u * .93 - r * z * .10 + f * .34), nrm(r * z + f * .15), (z * .75, .05, -1), klucz='lor' + q, kc=.55, wzd=-.012)
    def zdzisiek(s, t, rece='zlozone', yaw=0, pitch=.05, roll=0, spoj=(0, 0), brew=0, brewk=0, usm=0, squint=0, szer=0, wych=0., us=None, **k):
        P = s.Z; m = usta('Z', t) if us is None else us; e = m.get('open', 0); E = energia('Z', t) if us is None else e; A = energia('Z', t, .09) if us is None else 0; N = lambda f, z: szum1(t, f, z + 20); P.g.location = (OX + s.zx + .008 * E * N(1.4, 1), .12 - wych - .012 * E, OZ + .355 + .005 * fala(t, 1.3, 2) + .010 * A); P.g.rotation_euler = (.17 + wych * .7 + .01 * fala(t, .8) + .03 * E + .015 * A, .01 * fala(t, .7, 3) + .03 * E * N(1.3, 2), -.05 + .05 * E * N(1.2, 3)); m = {**m, 'smile': m.get('smile', 0) + usm}
        P.glowa(yaw=yaw + .035 * N(.6, 4) + .14 * E * N(2.0, 5), pitch=pitch + .018 * fala(t, 1.3, 1) + .11 * A - .09 * E, roll=roll + .03 * N(.5, 6) + .10 * E * N(1.7, 7), usta=m, brew=brew + .38 * E + .2 * A, brewk=brewk, spoj=spoj, squint=squint, szer=szer, mrug=k.get('mrugn', mrug(t, 2))); X = OX + s.zx; zb = OZ + .155
        if rece == 'lornetka': s.lornety(P, X, t); return
        if rece == 'jedna': s.lornety(P, X, t)
        rekaS(P, 'p', (X + .02, -.180, zb + .004), 'luz', (1, .10, -.05), (0, -.35, 1), (-1, .1, -.5))
        if rece == 'zlozone': rekaS(P, 'l', (X + .03, -.110, zb + .050 + .004 * e), 'luz', (-1, -.28, -.12), (0, -.35, 1), (1, .2, -.5))
        elif rece == 'wskaz': rekaS(P, 'l', (X + getattr(P, 'WSK', .13), -.24, OZ + .36 + .01 * fala(t, 5)), 'wskaz', (-.05, -.3, .95), (0, 1, .3), (1, .2, -.8))
        elif rece == 'drapie': rekaS(P, 'l', (X + .205, .03, OZ + .475 + .010 * fala(t, 14)), 'szczypta', (-.55, .02, .80), (.80, -.25, .5), (1, .1, -.6))
def siatka_reklamowka(rodzic=None):
    """biała reklamówka bez nadruku z porem"""
    g = pusty('rekl', rodzic); nu, nv = 40, 60; w = np.arange(nv) * 2 * pi / nv; h = np.linspace(0, 1, nu)[:, None]; r = np.interp(h, [0, .05, .3, .7, .92, 1], [.092, .108, .122, .116, .098, .080]) ; x = r * np.sign(np.cos(w)) * np.abs(np.cos(w)) ** .55 * 1.10; y = r * np.interp(h, [0, .10, .35, 1], [.12, .62, 1.05, 1.]) * np.sin(w) * .50; f = .010 * (np.abs(np.sin(w * 4 + h * 5 + 1.3 * np.sin(h * 9))) - .6) * np.interp(h, [0, .2, 1], [.3, 1, 1.3]) + .006 * np.sin(w * 3 + h * 7) * np.sin(h * 9 + 1) + .0035 * np.sin(w * 8 - h * 13 + 2 * np.sin(h * 11)); m = M('folia'); n = m.szum(14, 4, dist=1.6); tl = m.w('BsdfTranslucent'); tl.inputs[0].default_value = hexk('#f2f4f6'); q = m.pb(kol=hexk('#f2f4f6'), szor=.28, norm=m.bump(n, .8, .010), lak=.3); z = m.w('MixShader'); z.inputs[0].default_value = .35; m.t.links.new(q.outputs[0], z.inputs[1]); m.t.links.new(tl.outputs[0], z.inputs[2]); m.t.links.new(z.outputs[0], m.o.inputs[0])
    siatka('torba', np.stack([x + f * np.cos(w), y + f * np.sin(w), np.repeat(-.52 + h * .34, nv, 1) + .008 * np.sin(w * 3) * (h > .9)], -1).reshape(-1, 3), siec(nu, nv, zv=True), m.m, rodzic=g)
    for a in (-1, 1): P = krzywa([(-.050, a * .026, -.195), (-.036, a * .020, -.09), (0, a * .007, -.004), (.036, a * .020, -.09), (.050, a * .026, -.195)], 24); siatka('ucho', np.stack([P + V(0, 0, .0), P + np.outer(np.interp(np.linspace(0, 1, 24), [0, .5, 1], [.030, .024, .030]), V(0, 1, 0)) * a * -1 + V(0, 0, .003)], 1).reshape(-1, 3), siec(24, 2), m.m, rodzic=g)
    pr = por(g); pr.location = (.02, 0, -.40); pr.rotation_euler = (.10, .16, 0); return g
def por(rodzic=None):
    g = pusty('por', rodzic); m = M('por'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['Object'], s.inputs[0]); n = m.szum(60, 2); k = m.rampa(m.math('ADD', m.math('MULTIPLY', s.outputs[2], 1.6), m.math('MULTIPLY', n.outputs[0], .10)), (.12, '#f6f3e4'), (.36, '#e4edc4'), (.55, '#7fae4e'), (.85, '#2f6a38')); m.pb(kol=k, szor=.35, lak=.3); toczone('lod', [(0, 0), (.022, .002), (.030, .02), (.025, .05), (.024, .20), (.026, .30), (.022, .36)], m.m, 24, rodzic=g, sub=1)
    [rura('kor', krzywa([(math.cos(a) * .012, math.sin(a) * .012, .005), (math.cos(a) * .024, math.sin(a) * .024, -.02), (math.cos(a) * .02, math.sin(a) * .03, -.045)], 6), .0016, m_zwykly('#e6dcc0', .8), 5, rodzic=g) for a in np.arange(14) * .45]
    for i in range(7):
        a = i * 2.4; l = .26 + .10 * hsh(i); o = V(math.cos(a), math.sin(a), 0); P = krzywa([(0, 0, .27), o * .03 + V(0, 0, .36), o * (.07 + .03 * hsh(i + 3)) + V(0, 0, .27 + l * .75), o * (.16 + .05 * hsh(i + 8)) + V(0, 0, .27 + l * .92)], 16); si = np.cross(o, V(0, 0, 1)); w = np.interp(np.linspace(0, 1, 16), [0, .3, .8, 1], [.024, .026, .018, .003]); siatka('li', np.stack([P + si * w[:, None] * q + o * (abs(q) * .012) for q in (-1, -.5, 0, .5, 1)], 1).reshape(-1, 3), siec(16, 5), m.m, rodzic=g).modifiers.new('g', 'SOLIDIFY').thickness = .002
    return g
def skarpeta(rodzic=None):
    """zawiązana skarpeta z kluczami w środku; środek układu = środek ciężkości"""
    g = pusty('skarp', rodzic); m = M('skarpeta'); c = m.w('TexCoord'); s = m.w('SeparateXYZ'); m.t.links.new(c.outputs['UV'], s.inputs[0]); w = m.w('TexWave'); w.inputs['Scale'].default_value = 3.2; w.bands_direction = 'Y'; m.t.links.new(c.outputs['UV'], w.inputs[0]); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (18, 60, 1); m.t.links.new(c.outputs['UV'], mp.inputs[0]); w2 = m.w('TexWave'); w2.inputs['Scale'].default_value = 1.; m.t.links.new(mp.outputs[0], w2.inputs[0]); k = m.rampa(w.outputs[1], (.48, '#efe6d2'), (.52, '#c23a3a')); m.pb(kol=k, szor=.95, mech=.8, norm=m.bump(w2.outputs[1], .6, .002))
    P = krzywa([(0, 0, .16), (0, 0, .11), (0, 0, .06), (0, -.004, 0), (0, -.02, -.055), (0, -.065, -.075), (0, -.125, -.075), (0, -.150, -.072)], 60); f = np.linspace(0, 1, 60); r = np.interp(f, [0, .10, .19, .24, .32, .5, .62, .8, .93, 1], [.040, .034, .014, .015, .036, .043, .046, .040, .033, .010]) * (1 + .03 * np.sin(np.arange(60) * 1.3)); siatka('sk', rura_v(P, r, 28, gora=(0, 1, 0)), siec(60, 28, zv=True) + [tuple(range(59 * 28, 60 * 28))], m.m, uv=np.stack(np.meshgrid(np.linspace(0, 1, 60), np.arange(28) / 28, indexing='ij'), -1)[..., ::-1].reshape(-1, 2), rodzic=g, sub=1); rura('sznur', [(math.cos(a) * .018, math.sin(a) * .018, .085 + .001 * a) for a in np.linspace(0, 19, 60)], .0035, m_zwykly('#d8c9a0', .8), 8, rodzic=g)
    klucze(g); return g
    zl = m_zwykly('#d8b45a', .22, met=1.); [(lambda k: (toczone('k', [(.010, -.002), (.018, -.002), (.018, .002), (.010, .002), (.010, -.002)], zl, 20, (0, 0, 0), k, (pi / 2, 0, 0)), pudlo('kt', .006, .003, .05, zl, (0, 0, -.040), faz=.001, rodzic=k), [pudlo('kz', .008, .003, .005, zl, (.006, 0, -.05 - q * .008), faz=.0005, rodzic=k) for q in range(2)]))(pusty('kl', g, (.012 * i - .006, .006 * i, .172 + .006 * i))).__class__ for i in range(0)]; return g
def skarpS(P, q, sk, c, palce, grzb, lk, wah=0., kl='skarp'):
    """skarpeta trzymana za zawiązaną szyjkę: opuszki na materiale, reszta zwisa od strony małego palca"""
    y = nrm(np.array(palce, float)); g = np.array(grzb, float); g = nrm(g - (g @ y) * y); x = np.cross(y, g) * P.D[q].st; S = sk.scale[0]; z = nrm((x if x[2] >= 0 else -x) + y * wah); chwycS(P, q, c, x, .0165 * S, y, g, lk, klucz=kl, kc=.45); b = nrm(np.cross(z, y)); a = np.cross(b, z); sk.rotation_mode = 'QUATERNION'; sk.rotation_quaternion = Matrix(np.stack([b, -a, z], 1).tolist()).to_quaternion(); sk.location = V(*c) - z * .078 * S
class Dol:
    """Mariusz pod klatką"""
    def __init__(s, x=.1, y=-5.6, rot=pi, torba=True):
        s.M = Mariusz(); s.x, s.y, s.rot = x, y, rot; s.M.g.location = (x, y, 1.5); s.M.g.rotation_euler = (0, 0, rot); s.top = s.M.C.v[s.M.C.g('body'), 2].max(); s.t = siatka_reklamowka() if torba else None; s.wolna = False
    def mariusz(s, t, rece='woła', yaw=0, pitch=-.45, roll=0, spoj=(0, 0), brew=.3, brewk=0, usm=0, squint=0, szer=0, siku=0., us=None, skok=0., **k):
        P = s.M; m = usta('M', t) if us is None else us; e = m.get('open', 0); q = fala(t, 9.5) * siku; E = energia('M', t) if us is None else e; A = energia('M', t, .08) if us is None else e; N = lambda f, z: szum1(t, f, z + 40); P.g.location = (s.x + .025 * q + .012 * N(.8, 1), s.y, 1.5 - .035 * siku + .01 * abs(fala(t, 9.5)) * siku + .006 * fala(t, 1.6) + skok); P.g.rotation_euler = (.0 + .10 * siku - .05 * E - .05 * A, .03 * q + .04 * E * N(1.4, 2), s.rot + .06 * q + .10 * E * N(1.3, 3)); W = P.g.location.z
        if siku: P.nogi((-.07, -.03, .03 * max(0, q)), (.07, .0, .03 * max(0, -q)), W, ap=.1 * max(0, q))
        else: P.nogi((-.125, 0, 0), (.125, -.02, 0), W)
        P.glowa(yaw=yaw + .04 * N(.7, 4) + .15 * E * N(2.2, 5), pitch=pitch - .12 * E - .05 * A + .015 * fala(t, 1.7), roll=roll + .03 * N(.6, 6) + .13 * E * N(1.8, 7), usta={**m, 'smile': m.get('smile', 0) + usm}, brew=brew + .35 * E + .2 * A, brewk=brewk, spoj=spoj, squint=squint, szer=szer, mrug=k.get('mrugn', mrug(t, 3))); b = (.40, .03, -.50 + .01 * fala(t, 2)) if not siku else (.36, -.05, -.46)
        s.tt = t
        if rece != 'grzebie' and rece != 'trzyma_l': s.zawies(b, (0, -.12, -1), (1, 0, 0), (.5, .8, 0)) if s.t and not s.wolna else P.reka('l', b, 'luz', (0, -.12, -1), (1, 0, 0), (.5, .8, 0))
        if rece == 'woła': P.reka('p', (-.235 - .035 * E, -.235 - .05 * E, .030 + .05 * A), 'plask', (.32 - .3 * E, -.30 - .2 * A, 1), (-.80, .35, .1), (-1, .1, -.7))
        elif rece == 'woła2': P.reka('p', (-.20 - .03 * E, -.27 - .05 * E, .055 + .05 * A), 'plask', (.30, -.25, 1), (-.75, .45, .1), (-1, .1, -.7)); 
        elif rece == 'krocze': P.reka('p', (-.02, -.24, -.60), 'plask', (.25, .15, -1), (0, -1, -.1), (-1, .3, .2))
        elif rece == 'glowa': P.reka('p', (-.128, -.03 + .012 * fala(t, 8), s.top + .034), 'luz', (.96, .05, -.18), (.05, -.05, 1), (-1, -.1, -.1))
        elif rece == 'skarpeta': s.skarp_(t)
        elif rece == 'dol': P.reka('p', (-.40, .02, -.52), 'luz', (.05, -.15, -1), (-1, 0, 0), (-.5, .8, 0))
        elif rece == 'grzebie': P.reka('l', (.20, -.30, -.16), 'piesc', (-.2, -.6, -.6), (.6, -.3, .8), (1, .4, -.3)); P.reka('p', (-.02 + .02 * fala(t, 7), -.33, -.20 + .035 * fala(t, 6)), 'luz', (.35, -.05, -1), (-.6, -.7, 0), (-1, .3, .2))
        elif rece == 'wskaz': P.reka('p', (-.22, -.42, .10), 'wskaz', (-.10, -.75, .55), (0, .5, .8), (-1, .2, -.8))
        if s.t and not s.wolna: s.torba(rece, q)
    def skarp_(s, t):
        P = s.M; skarpS(P, 'p', s.sk, swiat(P, (-.20, -.33, -.02 + .006 * fala(t, 9))), wsp(P)[:3, :3] @ V(.55, -.75, .30), wsp(P)[:3, :3] @ V(-.55, -.45, .35), wsp(P)[:3, :3] @ V(-1, .2, -.8))
    def torba(s, rece, bu=0):
        """uszy reklamówki zawieszone w zgiętych palcach lewej dłoni"""
        P = s.M; D = P.D['l']; kx = nrm(D.Rm.T @ V(1, 0, 0)); C = P.C; L = np.linalg.norm(C.jo['finger3-1.L'] - C.jo['wrist.L']); c = D.punkt((0, L * 1.10, -.030)); s.t.parent = P.g; s.t.location = c + V(0, 0, .003); s.t.rotation_mode = 'XYZ'; a = math.atan2(kx[1], kx[0]); s.t.rotation_euler = (.05 * math.sin(s.tt * 2.1) + .08 * bu, .04 * math.sin(s.tt * 1.7) + .05 * bu, a)
    def zawies(s, n, palce, grzb, lk):
        P = s.M; y = nrm(np.array(palce, float)); C = P.C; L = np.linalg.norm(C.jo['finger3-1.L'] - C.jo['wrist.L']); g = np.array(grzb, float); g = nrm(g - (g @ y) * y); c = np.array(n, float) + y * L * 1.10 - g * .030; x = np.cross(y, g)
        if not hasattr(P, 'pam'): P.pam = {}
        if 'tor' not in P.pam: P.pam['tor'] = zamknij(P, 'l', n, y, g, walec(c - x * .1, c + x * .1, .0085), kc=.25, maxk=(.75, .8, .9))[0]
        P.reka('l', n, 'chwyt', y, g, lk, palcowo=P.pam['tor'])

def klucze(rodzic, z=.155):
    zl = m_zwykly('#e0bb5a', .22, met=1.); sr = m_zwykly('#c9ced6', .22, met=1.); rura('kolko', [(math.cos(a) * .020, 0, z + math.sin(a) * .020) for a in np.linspace(0, 2 * pi, 30)], .0022, sr, 8, rodzic=rodzic)
    for i, (r, k) in enumerate(((.5, zl), (-.35, sr), (1.3, zl))):
        g = pusty('klucz', rodzic, (.018 * math.sin(r), .004 * i - .004, z + .018 * math.cos(r))); g.rotation_euler = (.1 * i, r, 0); toczone('gl', [(.007, -.0016), (.017, -.0016), (.017, .0016), (.007, .0016), (.007, -.0016)], k, 24, (0, 0, .014), g, (pi / 2, 0, 0)); pudlo('tr', .0065, .003, .042, k, (0, 0, .050), faz=.0008, rodzic=g); [pudlo('zb', .006, .0028, .0045, k, (.005, 0, .050 + q * .008), faz=.0005, rodzic=g) for q in range(3)]
class Zeszyt:
    """otwarty zeszyt RAPORTY: grzbiet w osi y, strony w górę (+z), czyta się od strony -y"""
    def __init__(s, rodzic=None, prawa='zesz_p.png', sk=1.):
        s.g = pusty('zeszyt', rodzic); s.g.scale = (sk,) * 3; w, h = .150, .200; s.w, s.h = w, h; ok = m_zwykly('#2f5d50', .5, szumk=.08)
        for z in (-1, 1): pudlo('okl', w + .006, h + .010, .003, ok, (z * (w + .006) / 2, 0, -.004), (0, z * -.05, 0), .001, s.g)
        siatka('nakl', np.array([[-q * (w + .004), (p - .5) * (h + .006), -.0103 + .0078 * q] for q in (0, 1) for p in (0, 1)]), [(0, 1, 3, 2)], m_obraz('zesz_ok.png', .5), uv=np.array([[q, p] for q in (0, 1) for p in (0, 1)], float), rodzic=s.g)
        x = np.linspace(0, 1, 16); Z = .010 * np.sin(np.minimum(1, x * 2.2) * pi / 2) * (1 - .55 * x); s.st = {}
        for z, p in ((-1, 'zesz_l.png'), (1, prawa)):
            v = np.array([[z * w * a, (b - .5) * h, c + .001] for a, c in zip(x, Z) for b in (0, 1)]); uv = np.array([[(a if z > 0 else 1 - a), b] for a in x for b in (0, 1)]); s.st[z] = siatka('str', v, [q if z > 0 else q[::-1] for q in siec(16, 2)], m_obraz(p, .85), uv=uv, rodzic=s.g); siatka('blok', v - V(0, 0, .0035), [q if z > 0 else q[::-1] for q in siec(16, 2)], m_zwykly('#e6dfc8', .9), rodzic=s.g)
        mk = m_obraz('zesz_l.png', .85).copy(); nt = mk.node_tree; im = next(q for q in nt.nodes if q.type == 'TEX_IMAGE'); stare = im.inputs[0].links[0].from_socket if im.inputs[0].links else None
        if stare is None: stare = nt.nodes.new('ShaderNodeUVMap').outputs[0]
        geo = nt.nodes.new('ShaderNodeNewGeometry'); od = nt.nodes.new('ShaderNodeMapping'); od.inputs['Location'].default_value = (1, 0, 0); od.inputs['Scale'].default_value = (-1, 1, 1); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; nt.links.new(stare, od.inputs[0]); nt.links.new(geo.outputs['Backfacing'], mx.inputs[0]); nt.links.new(stare, mx.inputs[4]); nt.links.new(od.outputs[0], mx.inputs[5]); nt.links.new(mx.outputs[1], im.inputs[0])  # lewa strona kartki ma własny tekst, nie lustrzane odbicie
        s.k = siatka('kartka', np.zeros((32, 3)), siec(16, 2), mk, uv=uv, rodzic=s.g); s.k.hide_render = True
    def kartka(s, f):
        """przewracana strona f 0..1 (z prawej na lewą)"""
        s.k.hide_render = not 0 < f < 1
        if s.k.hide_render: return
        x = np.linspace(0, 1, 16); a = f * pi; b = a + .8 * math.sin(a) * (x - .5) * -1; dx = np.cumsum(np.cos(b)) / 16 * s.w; dz = np.cumsum(np.sin(b)) / 16 * s.w; ustaw(s.k, np.array([[p, (q - .5) * s.h, r + .010] for p, r in zip(dx, dz) for q in (0, 1)]))
def olowek(rodzic=None):
    g = pusty('olowek', rodzic); toczone('o', [(0, 0), (.0008, .002), (.0036, .014)], m_zwykly('#e6c9a0', .8), 8, rodzic=g); toczone('o', [(.0036, .014), (.0036, .15)], m_zwykly('#d8a52a', .35, lak=.5), 6, rodzic=g); toczone('o', [(.0038, .15), (.0038, .160), (.0036, .170), (0, .172)], m_zwykly('#d87a7a', .7), 10, rodzic=g); kula('gr', .0012, m_zwykly('#2a2a2e', .4), g, (0, 0, .001), seg=8); return g
def kapec(rodzic=None):
    g = pusty('kapec', rodzic); m = m_tkanina('#ffffff', 600., .4, 1., plik='kapec.png', sk=(1.2, 1.)); t = np.linspace(0, 1, 40); wx = np.interp(t, [0, .06, .2, .45, .75, .93, 1], [.006, .032, .038, .036, .046, .032, .004]); y = .14 - t * .28; w = np.linspace(0, 2 * pi, 29)[:-1]
    siatka('podeszwa', np.stack([(wx[:, None] + .004) * np.sign(np.cos(w)) * np.abs(np.cos(w)) ** .5, np.repeat(y[:, None], 28, 1), np.tile(.008 + .008 * np.sin(w), (40, 1))], -1).reshape(-1, 3), siec(40, 28, zv=True), m_zwykly('#3a2f2a', .8), rodzic=g)
    t2 = np.linspace(.42, 1, 26); wx2 = np.interp(t2, t, wx) + .003; h = np.interp(t2, [.42, .55, .8, .95, 1], [.066, .062, .045, .024, .008]); a = np.linspace(0, pi, 22); P = np.stack([wx2[:, None] * np.cos(a), np.repeat((.14 - t2 * .28)[:, None], 22, 1), .014 + h[:, None] * np.sin(a) ** .8], -1); o = siatka('wierzch', P.reshape(-1, 3), siec(26, 22), m, uv=np.stack(np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 22), indexing='ij'), -1).reshape(-1, 2), rodzic=g); o.modifiers.new('g', 'SOLIDIFY').thickness = .005; rura('lamowka', P[0], .0055, m_zwykly('#e6dcc0', .95, mech=1.), 10, rodzic=g); kula('pompon', .016, m_zwykly('#d84a3a', 1., mech=1., bump=.8, sk=300), g, (0, -.045, .078)); return g
def koc(rodzic): 
    P = krzywa([(0, .02, -.50), (0, -.12, -.50), (0, -.34, -.50), (0, -.52, -.52), (0, -.60, -.62), (0, -.62, -.95)], 50); f = np.linspace(0, 1, 50); r = np.interp(f, [0, .2, .6, 1], [.13, .125, .115, .13]) * (1 + .04 * np.sin(f * 40)); v = rura_v(P, r, 60, sy=2.05, gora=(1, 0, 0)); v = v + .006 * np.sin(v[:, :1] * 60 + v[:, 1:2] * 35) * V(0, 0, 1); siatka('koc', v, siec(50, 60, zv=True), m_tkanina('#ffffff', 300., .6, .12, plik='koc.png', sk=(1.6, 2.2)), uv=np.stack(np.meshgrid(f, np.arange(60) / 60, indexing='ij'), -1).reshape(-1, 2), rodzic=rodzic, sub=1)
def unifon(loc, rotz, sluchawka=True):
    """biały unifon na ścianie; przód w stronę -Y po obrocie"""
    g = pusty('unifon', None, loc); g.rotation_euler = (0, 0, rotz); b = m_zwykly('#ece6d6', .35, lak=.4); pudlo('baza', .095, .030, .215, b, (0, -.015, 0), faz=.012, rodzic=g, seg=4); pudlo('glosnik', .05, .004, .05, m_zwykly('#3a3732', .6), (.0, -.031, .055), faz=.004, rodzic=g); kula('guz', .011, m_zwykly('#8a8578', .4), g, (0, -.032, -.07), (1, .5, 1), 16); s = sluch(g) if sluchawka else None
    if s: s.location = (0, -.045, 0)
    return g, s
def sluch(rodzic):
    g = pusty('sluchawka', rodzic); b = m_zwykly('#f2ecdc', .3, lak=.5); P = krzywa([(0, 0, .095), (0, -.012, .06), (0, -.014, 0), (0, -.012, -.06), (0, 0, -.095)], 24); rura('uch', P, np.interp(np.linspace(0, 1, 24), [0, .2, .5, .8, 1], [.022, .015, .013, .015, .022]), b, 20, 1.25, rodzic=g, sub=1); [toczone('m', [(0, 0), (.022, 0), (.026, .006), (.024, .018), (0, .022)], b, 24, (0, .004, z), g, (-pi / 2, 0, 0)) for z in (-.088, .088)]; return g
def kabel(P, r=.0035, kol='#e8e2d2', rodzic=None): return rura('kabel', krzywa(P, 40), r, m_zwykly(kol, .45), 8, rodzic=rodzic)
def czajnik(loc):
    g = pusty('czajnik', None, loc); r = m_zwykly('#d3231f', .14, lak=1., szumk=.03); cz = m_zwykly('#1f1c1c', .35, lak=.4); zl = m_zwykly('#d9d9dc', .15, met=1.); toczone('brz', [(0, 0), (.095, 0), (.112, .015), (.116, .05), (.104, .095), (.072, .128), (.052, .136), (.050, .139)], r, 56, rodzic=g, sub=1); toczone('pok', [(.054, .138), (.050, .146), (.025, .156), (0, .158)], r, 40, rodzic=g, sub=1); kula('gal', .013, cz, g, (0, 0, .170)); toczone('pas', [(.1165, .040), (.1175, .044), (.1165, .048)], zl, 56, rodzic=g); rura('dziob', krzywa([(.09, 0, .045), (.135, 0, .07), (.150, 0, .115), (.170, 0, .135)], 20), np.interp(np.linspace(0, 1, 20), [0, 1], [.026, .012]), r, 18, rodzic=g, sub=1); rura('rac', krzywa([(-.075, 0, .115), (-.085, 0, .19), (0, 0, .235), (.085, 0, .19), (.075, 0, .115)], 40), .008, zl, 12, rodzic=g); rura('rac2', krzywa([(-.055, 0, .222), (0, 0, .237), (.055, 0, .222)], 20), .014, cz, 14, rodzic=g); return g

class GolabG:
    """gołąb, który umie usiąść komuś na głowie i odlecieć"""
    def __init__(s): s.g = golab(0, 0, 0, 0, False, 1.15); s.sk = [o for o in s.g.children if o.name.startswith('skrz')]; s.b = [(tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in s.sk]; s.pior = []
    def siad(s, P, t, dz=0.):
        bpy.context.view_layer.update(); m = np.array(P.gl.g.matrix_world); c = m[:3, 3] + m[:3, :3] @ V(0, .10, 1.03); s.g.location = c + V(0, 0, dz); r = P.gl.g.matrix_world.to_euler(); s.g.rotation_euler = (.10 * max(0, fala(t, 5.3)), 0, r.z + .5 * math.floor(1.5 + 1.5 * fala(t, 1.7)) - .5); s.skrzydla(None); return c
    def skrzydla(s, f):
        for o, (l, r, k), q in zip(s.sk, s.b, (-1, 1)):
            if f is None: o.location, o.rotation_euler, o.scale = l, r, k
            else: o.location = (q * (.040 + .10 * math.cos(f)), .01, .125 + .10 * math.sin(f)); o.rotation_euler = (0, -q * f, 0); o.scale = (.14, .080, .010)
    def lot(s, p, t, rot): s.g.location = p; s.g.rotation_euler = (.25, 0, rot); s.skrzydla(.25 + 1.05 * math.sin(t * 47))
class Kot:
    """rudy kot w marszu, z porem w pysku"""
    def __init__(s, lup=True):
        g = s.g = pusty('kotm', None); g.scale = (1.15,) * 3; m = m_zwykly('#d08038', .9, szumk=.35, mech=.6, sk=14); w = m_zwykly('#f4ead8', .9, mech=.6); rura('tul', krzywa([(0, .20, .235), (0, .10, .24), (0, -.06, .235), (0, -.17, .25)], 22), np.interp(np.linspace(0, 1, 22), [0, .06, .2, .5, .8, .94, 1], [.022, .058, .080, .072, .078, .060, .028]), m, 24, rodzic=g, sub=1); rura('szyja', krzywa([(0, -.09, .245), (0, -.16, .275), (0, -.235, .312)], 14), np.linspace(.064, .046, 14), m, 20, rodzic=g, sub=1); [rura('pas', krzywa([(.080 * math.sin(a), y_, .238 + .080 * math.cos(a)) for a in np.linspace(-1.5, 1.5, 9)], 24), .007, m_zwykly('#a85a22', .95, mech=.5), 8, .5, rodzic=g) for y_ in (.12, .055, -.01, -.07)]; gl = s.gl = pusty('kg', g, (0, -.235, .315)); kula('gl', 1, m, gl, (0, 0, 0), (.072, .062, .060), 24); kula('pys', 1, w, gl, (0, -.050, -.018), (.030, .020, .020), 14); kula('nos', .008, m_zwykly('#d87a7a', .5), gl, (0, -.070, -.008), seg=8); [toczone('ucho', [(.028, 0), (.017, .030), (0, .056)], m, 10, (q * .042, .008, .042), gl, (0, q * .25, 0)) for q in (-1, 1)]; [kula('ok', .013, m_zwykly('#c4e85a', .1, lak=1., ems=.8), gl, (q * .029, -.048, .012), seg=12) for q in (-1, 1)]; [kula('zr', 1, m_zwykly('#101010', .2), gl, (q * .030, -.060, .012), (.0035, .003, .010), 8) for q in (-1, 1)]
        s.n = []
        for q in (-1, 1):
            for y in (-.13, .16): l = pusty('ln', g, (q * .045, y, .22)); rura('l', [(0, 0, 0), (0, .006, -.10), (0, 0, -.205)], np.interp(np.linspace(0, 1, 3), [0, .5, 1], [.044, .025, .021]), m, 14, rodzic=l, sub=1); kula('st', 1, w, l, (0, -.012, -.205), (.024, .034, .018), 12); s.n.append((l, q, y))
        s.og = pusty('og', g, (0, .235, .25)); rura('ogon', krzywa([(0, 0, 0), (0, .09, .05), (0, .12, .16), (0, .08, .27)], 24), np.linspace(.026, .016, 24), m, 12, rodzic=s.og)
        if lup: p = por(gl); p.rotation_euler = (0, pi / 2, .15); p.location = (-.27, -.072, -.034)
    def idz(s, x, y, rot, f):
        s.g.location = (x, y, .045 + .008 * abs(math.sin(f))); s.g.rotation_euler = (0, 0, rot); s.gl.rotation_euler = (.05 * math.sin(f * 2), 0, .10 * math.sin(f)); s.og.rotation_euler = (0, .25 * math.sin(f * .7), 0)
        for l, q, y_ in s.n: l.rotation_euler = (.55 * math.sin(f + (0 if q * y_ > 0 else pi)), 0, 0)
def bez_pora(d):
    for o in d.t.children:
        if o.name.startswith('por'): o.scale = (1e-4,) * 3
def piorka(n=7):
    """miękkie pióra: stosina i wygięta chorągiewka z postrzępionym brzegiem, trzy odcienie"""
    rs = np.random.RandomState(5); L = []
    for q in range(n):
        m = m_zwykly(('#c9d0dc', '#8f99ab', '#eceff4')[q % 3], .85, mech=.5); g = pusty('pioro', None); K = 26; f = np.linspace(0, 1, K); sz = .0175 * np.sin(pi * np.clip(f * .93 + .07, 0, 1)) ** .62 * (1 - .25 * f); z = -.048 + .100 * f; wyg = .016 * (f - .4) ** 2 * 4; V_ = []
        for u in (-1., -.55, 0., .55, 1.): V_.append(np.stack([u * sz * (1 - (.16 * rs.rand(K) if abs(u) == 1 else 0)) + .010 * (f - .2) ** 2, wyg + .30 * sz * u * u, z - abs(u) * .010 * f + .012 * abs(u)], 1))
        siatka('chor', np.stack(V_, 1).reshape(-1, 3), siec(K, 5), m, rodzic=g, sub=1); P = np.stack([.010 * (f - .2) ** 2, wyg - .0006, z], 1); rura('stos', np.vstack([[(-.001, .006, -.072)], P[:-3]]), np.linspace(.0013, .0004, K - 2), m_zwykly('#f3eee2', .5), 6, rodzic=g)
        for i in range(9): x = rs.uniform(-1, 1); p = V(x * .008, .004, -.046 + .010 * rs.rand()); rura('puch', krzywa([p, p + V(x * .010, .004, -.006), p + V(x * .016, .002, -.016 + .006 * rs.rand())], 5), .0004, m, 4, rodzic=g)
        L.append(g)
    return L
def lec_piorka(L, c, e):
    for i, o in enumerate(L): a = i * 2.4; r = .10 + .30 * (1 - math.exp(-e * 5)) * (.5 + hsh(i)); o.location = V(*c) + V(math.cos(a) * r + .04 * fala(e, 6, i), math.sin(a) * r, .22 * (1 - math.exp(-e * 6)) * (1 + hsh(i + 4)) - .32 * e * (.6 + hsh(i + 7))) if e > 0 else V(0, 30, -5); o.rotation_euler = (e * 3 + i, .8 * fala(e, 6, i), i)
