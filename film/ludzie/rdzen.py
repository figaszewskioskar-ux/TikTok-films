"""Rdzeń postaci: siatka człowieka z zasobów MakeHuman (CC0), cele kształtu, szkielet, skóra. Jednostki: metry, przód = -Y, góra = +Z."""
import sys, os, json, numpy as np
TU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(TU, '..', 'blend3d'))
from postac import *
from mathutils.bvhtree import BVHTree
_D = None
def dane():
    global _D
    if _D is None: d = np.load(TU + '/ludzie.npz'); _D = {k: d[k] for k in d.files}; _D['nr'] = {n: i for i, n in enumerate(_D['tn'])}; _D['sz'] = json.loads(str(_D['szk'])); _D['gr'] = {n: i for i, n in enumerate(_D['Gn'])}
    return _D
def obr(v): return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1) * .1   # dm, Y w górę → m, Z w górę
def cel(n):
    d = dane(); i = d['nr'][n]; a, b = d['ts'][i], d['ts'][i + 1]; return d['ti'][a:b], obr(d['td'][a:b])
def oba(n, w): return {('l-' if '/' not in n else n.split('/')[0] + '/l-') + n.split('/')[-1]: w, ('r-' if '/' not in n else n.split('/')[0] + '/r-') + n.split('/')[-1]: w}
def obrot(os_, k): a = nrm(np.array(os_, float)); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(k) * K + (1 - math.cos(k)) * K @ K
def zz(a, b):
    """najkrótszy obrót a → b"""
    a, b = nrm(np.array(a, float)), nrm(np.array(b, float)); c = np.cross(a, b); s = np.linalg.norm(c); return np.eye(3) if s < 1e-8 else obrot(c, math.atan2(s, a @ b))
def euler(yaw, pitch, roll): return np.array(Euler((pitch, roll, yaw)).to_matrix())
def pol(R, k): q = Matrix(R.tolist()).to_quaternion(); return np.array(Quaternion().slerp(q, k).to_matrix())

class Cialo:
    def __init__(s, ksz, skala=1., glowa=1.3, barki=1., oczy=1.0):
        d = dane(); s.d = d; v = obr(d['V']).astype(float)
        for n, w in ksz.items(): i, dv = cel(n); v[i] += dv * w
        # wagi: gęsta macierz tylko dla potrzebnych kości
        W = np.zeros((len(v), len(d['sz']['wagi'])), 'f4')
        for k in range(W.shape[1]): a, b = d['ws'][k], d['ws'][k + 1]; W[d['wi'][a:b], k] = d['ww'][a:b]
        s.kn = d['sz']['wagi']; s.B = d['sz']['bones']; W /= np.maximum(1e-6, W.sum(1, keepdims=True)); s.W = W; s.g = lambda n: np.unique(d['F'][d['G'] == d['gr'][n]])
        # powiększona głowa (karykatura): płynne przejście przez szyję
        J = lambda b, k='h': v[s.B[b][k]].mean(0)
        c = J('neck02'); gl_ = s.czesc(['head'] + s.dzieci('head')); h0 = np.clip(gl_ + .72 * s.czesc(['neck03']) + .36 * s.czesc(['neck02']) + .08 * s.czesc(['neck01']), 0, 1)
        jz = np.zeros(len(v), bool)
        for n, i in d['gr'].items():
            if n != 'body': jz[np.unique(d['F'][d['G'] == i])] = True
        nd = np.zeros(len(v), bool)
        for n in ('helper-l-eye', 'helper-r-eye', 'helper-upper-teeth', 'helper-lower-teeth', 'helper-tongue', 'helper-l-eyelashes-1', 'helper-l-eyelashes-2', 'helper-r-eyelashes-1', 'helper-r-eyelashes-2', 'helper-hair'): nd[s.g(n)] = True
        h = np.where(nd | (jz & (v[:, 2] > J('head')[2] - .09) & (np.abs(v[:, 0]) < .14) & (v[:, 2] > J('neck03')[2] - .08)), np.where(nd, 1., np.clip((v[:, 2] - J('neck01')[2]) / (J('head')[2] - J('neck01')[2]), 0, 1)), h0); s.gm = h; v = c + (v - c) * (1 + (glowa - 1) * h)[:, None]
        v *= skala; o = np.mean([v[s.B['neck01']['h']].mean(0), v[s.B['neck02']['h']].mean(0)], 0); v -= o; s.v = v; s.jo = {b: v[q['h']].mean(0) for b, q in s.B.items()}; s.ko = {b: v[q['t']].mean(0) for b, q in s.B.items()}
        s.kol = []; [s.kol.append(b) for b in s._porz()]
    def _porz(s):
        O = []; 
        def f(b):
            if b in O: return
            if s.B[b]['p']: f(s.B[b]['p'])
            O.append(b)
        for b in s.B: f(b)
        return O
    def dzieci(s, b): r = [k for k, q in s.B.items() if q['p'] == b]; return r + [x for k in r for x in s.dzieci(k)]
    def czesc(s, K): return s.W[:, [i for i, n in enumerate(s.kn) if n in K]].sum(1)
    def poza(s, R, T=None):
        """R: {kość: obrót świata względem spoczynku}; dzieci dziedziczą obrót rodzica, jeśli nie podano własnego. Zwraca macierze (R, p) każdej kości."""
        G = {}
        for b in s.kol:
            p = s.B[b]['p']; Rp, tp = G[p] if p else (np.eye(3), np.zeros(3)); j = s.jo[b]; j2 = Rp @ j + tp
            r = R[b] if b in R else Rp
            if callable(r): r = r(Rp)
            if T and b in T: j2 = j2 + T[b]
            G[b] = (r, j2 - r @ j)
        s.G = G; return G
    def skin(s, v, W, G):
        out = np.zeros_like(v)
        for k, b in enumerate(s.kn):
            w = W[:, k]; i = np.nonzero(w > 1e-4)[0]
            if len(i): R, t = G[b]; out[i] += w[i, None] * (v[i] @ R.T + t)
        return out
    def sciany(s, gr='body', maska=None):
        d = s.d; f = d['G'] == d['gr'][gr]; F, FT = d['F'][f], d['FT'][f]
        if maska is not None: q = maska[F].all(1); F, FT = F[q], FT[q]
        return F, FT
def obiekt(n, v, F, FT, T, mat, rodzic, sub=1):
    """siatka z UV przypisanym do narożników; zwraca (obiekt, indeksy użytych wierzchołków)"""
    u = np.unique(F); mp = -np.ones(len(v), int); mp[u] = np.arange(len(u)); m = bpy.data.meshes.new(n); m.from_pydata(v[u].tolist(), [], [tuple(dict.fromkeys(q)) for q in mp[F].tolist()])
    if FT is not None:
        uv = m.uv_layers.new(name='UV'); L = []
        for q, t in zip(F.tolist(), FT.tolist()):
            sn = {}; [sn.setdefault(a, b) for a, b in zip(q, t)]; L += list(sn.values())
        uv.data.foreach_set('uv', T[np.array(L)].ravel())
    m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); m.update(); o = bpy.data.objects.new(n, m); bpy.context.collection.objects.link(o); m.materials.append(mat)
    if sub: q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub
    if rodzic: o.parent = rodzic
    return o, u
