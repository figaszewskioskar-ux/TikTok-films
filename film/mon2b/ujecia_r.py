"""„Rower”: wszystkie ujęcia odc. 2. W oknie tylko Halina, mówi prosto do obiektywu; podwórko jako szybkie przebitki."""
from rowerzysci import *; from rowerzysci import _rv; from plan import PLAN, S_, E_, SL, EL
CZ = {n: (a, b) for n, a, b in PLAN}
def sc(n, **o):
    def d(f):
        if n in CZ: U[n] = (*CZ[n], f)   # ujęcia wycięte ze scenariusza są pomijane
        return f
    return d
# ---------- Halina
def okH(**k): p = okno('h', hx=0, zx=0, **k); lampa('AREA', (OX - .5, -2.3, OZ + 1.2), 11, '#fff1e2', .8, (OX, 0, OZ + .5)); return p
def kH_(x=.06, y=-1.30, z=.55, cz=.47, mm=46, ost=-.10): kamera((OX + x, y, OZ + z), (OX + .005, -.03, OZ + cz), mm, (OX, ost, OZ + .5), 3.0)
def wzrok(P, k=1.):
    """oczy stale na obiektywie, także gdy głowa się kręci"""
    bpy.context.view_layer.update(); m = np.array(P.gl.g.matrix_world)[:3, :3]; m = m / np.linalg.norm(m, axis=0); e = np.array(P.gl.g.matrix_world)[:3, 3]; d = m.T @ (np.array(bpy.context.scene.camera.location) - e); return clamp(math.atan2(d[0], -d[1]) / .9, -.5, .5) * k, clamp(math.atan2(d[2], math.hypot(d[0], d[1])) / .9, -.4, .4) * k
def krz(t, s=1.):
    m = dict(usta('H', t)); A = energia('H', t, .05); m['open'] = min(1.2, 1.55 * m.get('open', 0) + .32 * s * A); m['wide'] = max(m.get('wide', 0), .5 * A); m['round'] = .5 * m.get('round', 0); m['up'] = .4 * A; return m
def hal(p, t, rece='zlozone', wych=.0, patrz=1., **k):
    """gra do kamery: wybuchy, podskakujące wałki, wzrok w obiektyw"""
    E = energia('H', t, .30); B = max(0, energia('H', t, .10) - .45); k['brew'] = k.get('brew', 0) + .30 * B; k['szer'] = min(1.1, k.get('szer', 0) + .5 * B); k['pitch'] = k.get('pitch', .05) - .10 * B; w = wych + .07 * E + .07 * B
    if patrz: p.halina(t, rece, wych=w, **{**k, 'spoj': (0, 0)}); a = wzrok(p.H, patrz); s0 = k.get('spoj', (0, 0)); k['spoj'] = (a[0] + s0[0] * (1 - patrz), a[1] + s0[1] * (1 - patrz))
    p.halina(t, rece, wych=w, **k)
    p.H.podskocz(lambda i: ((lambda e: (e * (.35 + .65 * abs(math.sin(t * 15 + i * 2.3))), .30 * e * math.sin(t * 13 + i * 1.9)))(1.25 * energia('H', t - .02 * (i % 5), .09))))
def palec(p, t, n=(-.16, -.42, .27), cel=None, q='p', f=15, a=.02, lk=(.5, .8, -.8), gora=.35, gz=(-1., 0, .2)):
    """wskazujący palec prosto w widza (cel: punkt w świecie); przedramię w jednej linii z palcem, rękaw widoczny"""
    N = V(OX + n[0], n[1], OZ + n[2]); c = V(*(cel or np.array(bpy.context.scene.camera.location) + V(0, 0, gora))); d = nrm(c - N); z = -1 if q == 'p' else 1; u = V(-z * gz[0], gz[1], gz[2]); rekaS(p.H, q, N + d * a * fala(t, f), 'wskaz', d, nrm(u - d * (u @ d)), (z * lk[0], lk[1], lk[2]))
# ---------- podwórko
LY = -6.05   # alejka z płyt: tędy jeżdżą
import sety as _SE; _SE.przechodzien = lambda *a, **k: None   # odc. 2: nikogo obcego na podwórku
def dwor(okno_=True, **k): oswietlenie(); podworko(); blok(pomin=((-1, 1),)) if okno_ else None; wejscie() if okno_ else None; (pokoj(), firanki()) if okno_ else None; okno_ and lampa('AREA', (OX, -1.2, OZ + 1.0), 9, '#ffd9a8', .7, (OX, .2, OZ + .4))
def sw_al(x=0., m=1., y=LY, z=.9): lampa('AREA', (x - 1.6, y - 2.9, 2.9), 120 * m, '#ffd09a', .9, (x, y, z)); lampa('AREA', (x + 2.0, y - 1.5, 1.8), 28 * m, '#86a4ff', 1.2, (x, y, z)); lampa('SPOT', (x - 2.4, y + 3.2, 4.2), 850 * m, '#ffb860', .15, (x, y, z), kat=.7)
def jazda(R, t, a, x0, v, y=LY, rot=pi / 2, **k): s = math.copysign(1, math.sin(rot)); R.jedz(x0 + s * v * (t - a), y, rot + .05 * fala(t, 5), v * (t - a) + .4, .05 * fala(t, 6.5), skret=.12 * fala(t, 7, 1), **k)
def rower():
    R = Rower('#8a6a34')
    for o in R.g.children_recursive:
        if o.name.startswith('odb'): o.location.y -= .047   # lampka siedzi na błotniku, nie obok
    from rekw_n import puszka; R.pu = puszka(R.g); R.pu.location = (0, .565, .578); R.pu.rotation_euler = (0, 0, -1.0)
    return R
def kij(g=None):
    """szczotka na kiju: kij w +x od 0, włosie na końcu opiera się o bagażnik"""
    g = pusty('szcz', g); rura('kij', [(-1.5, 0, 0), (0, 0, 0)], .016, m_zwykly('#d9b06a', .5, szumk=.2), 14, rodzic=g); pudlo('gl', .07, .34, .06, m_zwykly('#b0392c', .5), (.03, 0, 0), faz=.012, rodzic=g); rs = np.random.RandomState(2); wlosy('wl', np.array([[V(.06, y, z), V(.10, y * 1.05, z * 1.1), V(.15, y * 1.12 + rs.randn() * .01, z * 1.3)] for y, z in zip(rs.uniform(-.16, .16, 900), rs.uniform(-.025, .025, 900))]), .0022, m_wlos('#4a8ac0', .5), g); return g
