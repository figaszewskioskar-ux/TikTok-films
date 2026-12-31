"""Chwyty: palce zamykają się na przedmiocie aż do styku z jego powierzchnią (funkcja odległości), nadgarstek ustawiany od przedmiotu."""
from czlowiek import *
W_OP = (.0100, .0088, .0080); K_OP = (.0115, .0105, .0095)   # promienie paliczków: palce, kciuk
MAXP, MAXK = (1.45, 1.70, 1.05), (.75, .75, .95)
def walec(a, b, r):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; L = ab @ ab
    return lambda p: np.linalg.norm(p - a - np.clip(((p - a) @ ab) / L, 0, 1)[..., None] * ab, axis=-1) - r
def plyta(c, u, w, n, hu, hw, hn):
    """prostopadłościan: środek, osie i połowy wymiarów"""
    c = np.array(c, float); B = np.stack([nrm(np.array(x, float)) for x in (u, w, n)]); H = np.array([hu, hw, hn])
    def f(p): q = np.abs((p - c) @ B.T) - H; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0)
    return f
def suma(*F): return lambda p: np.min([f(p) for f in F], 0)
def dlon_wym(s, q):
    """wymiary dłoni w jej układzie (palce +Y, grzbiet +Z, kciuk +X·strona): położenia stawów"""
    C = s.C; z = 'R' if q == 'p' else 'L'; w0 = C.jo[f'wrist.{z}']; yr = nrm((C.jo[f'finger3-1.{z}'] + C.jo[f'finger4-1.{z}']) / 2 - w0); zr = np.cross(C.jo[f'finger2-1.{z}'] - w0, C.jo[f'finger5-1.{z}'] - w0); zr = zr if zr[2] > 0 else -zr; zr = nrm(zr - (zr @ yr) * yr); return C, z, w0, yr, zr
def zamknij(s, q, n, palce, grzb, f, roz=.05, kc=.35, maxp=MAXP, maxk=MAXK, luz=.0, start=(.0, .05, .05), startk=(-.15, -.1, -.1), pomin=(), obrk=0.):
    """kąty stawów, przy których opuszki dotykają powierzchni f(p) (układ postaci)"""
    C, z, w0, yr, zr = dlon_wym(s, q); sg = 1 if z == 'L' else -1; n = np.array(n, float); y = nrm(np.array(palce, float)); g = np.array(grzb, float); g = nrm(g - (g @ y) * y); fr_ = lambda a, c: np.stack([a, c, np.cross(a, c)], 1); Rd = fr_(y, g) @ fr_(yr, zr).T; OUT = [None] * 5; KON = [None] * 5
    for i in range(1, 6):
        bn = [f'finger{i}-{j}.{z}' for j in (1, 2, 3)]; J = [C.jo[b] for b in bn] + [C.ko[bn[2]]]; OP = K_OP if i == 1 else W_OP; mx = maxk if i == 1 else maxp; a = list(startk if i == 1 else start)
        if i == 1: Q0 = Rd @ obrot(zr, sg * (.62 - kc) * .8); D_ = nrm(C.ko[bn[2]] - J[0]); os0 = nrm(np.cross(s.grz(z, 1), nrm(C.ko[bn[0]] - J[0])))
        else: Q0 = Rd @ obrot(zr, sg * -1 * (3.5 - i) * roz * .55)
        os_ = [nrm(np.cross(s.grz(z, i), nrm(C.ko[b] - C.jo[b]))) for b in bn]; p0 = n + Rd @ (J[0] - w0)
        def ksz(a):
            Q = Q0; p = p0; L = []; r = []
            for j in range(3):
                Q = Q @ obrot(os_[j], a[j]); e = p + Q @ (J[j + 1] - J[j]); t = np.linspace(.25 if j == 0 else 0, 1 if j < 2 else .92, 6)[:, None]; L.append(p + (e - p) * t); r.append(np.full(6, OP[j])); p = e
            return np.concatenate(L), np.concatenate(r), p
        if i in pomin: OUT[i - 1] = tuple(a); KON[i - 1] = ksz(a)[2]; continue
        # zamykanie razem: staw po stawie, aż dalsze człony dotkną
        akt = [True] * 3
        for krok in range(90):
            if not any(akt): break
            for j in range(3):
                if not akt[j]: continue
                b = list(a); b[j] += mx[j] / 45
                if b[j] > mx[j]: akt[j] = False; continue
                P, r, _ = ksz(b); d = f(P) - r + .0012 - luz; P0, r0, _ = ksz(a); d0 = f(P0) - r0 + .0012 - luz
                k = slice(6 * j, 18)
                if (d[k] < 0).any() and d[k].min() < d0[k].min() + 1e-6: akt[j] = False
                else: a = b
        OUT[i - 1] = tuple(a); KON[i - 1] = ksz(a)[2]
    return OUT, KON
def chwyc(s, q, os_c, os_k, r, palce, grzb, lok=None, dl=.055, luz=0., sdf=None, klucz=None, wzd=0., **k):
    """chwyt walca: os_c = środek trzymanego miejsca, os_k = kierunek osi, r = promień (układ postaci). Przedmiot leży w poprzek dłoni."""
    c, u = np.array(os_c, float), nrm(np.array(os_k, float)); y = nrm(np.array(palce, float)); g = np.array(grzb, float); g = nrm(g - (g @ y) * y); C, z, w0, yr, zr = dlon_wym(s, q); L = (C.jo[f'finger3-1.{z}'] - w0) @ yr
    n = c + g * (r + .016) - y * (L * .94 + wzd); f = sdf or walec(c - u * .2, c + u * .2, r); kk = klucz
    if not hasattr(s, 'pam'): s.pam = {}
    if kk is None or kk not in s.pam:
        p, _ = zamknij(s, q, n, y, g, f, luz=luz, **k)
        if kk is not None: s.pam[kk] = p
    else: p = s.pam[kk]
    s.reka(q, n, 'chwyt', y, g, lok, palcowo=p); return n
PIOR = dict(f=[(.62, .72, .28), (.78, .95, .40), (1.05, 1.20, .55), (1.18, 1.30, .60)], k=(.30, .4, .4), roz=.03)
def pioro_geo(s, q):
    """trójpunktowy chwyt ołówka: (kąty, punkt opuszek, kierunek ołówka od czubka do końca) w układzie dłoni"""
    if hasattr(s, 'pg'): return s.pg
    C, z, w0, yr, zr = dlon_wym(s, q); st = s.D[q].st; xr = np.cross(yr, zr) * st; R = np.stack([xr, yr, zr]); y, g = V(0, 1, 0), V(0, 0, 1); F = PIOR['f']
    # najpierw palec wskazujący i środkowy na stałe, kciuk domyka się do wskazującego
    sg = 1 if z == 'L' else -1; os_ = lambda i: [nrm(np.cross(s.grz(z, i), nrm(C.ko[f'finger{i}-{j}.{z}'] - C.jo[f'finger{i}-{j}.{z}']))) for j in (1, 2, 3)]
    def konc(i, a, Q):
        p = C.jo[f'finger{i}-1.{z}'] - w0; o = os_(i)
        for j in range(3): b = f'finger{i}-{j + 1}.{z}'; e = C.jo[f'finger{i}-{j + 2}.{z}'] if j < 2 else C.ko[b]; Q = Q @ obrot(o[j], a[j]); p0 = p; p = p + Q @ (e - C.jo[b])
        return p0 + (p - p0) * .72, Q
    T = {}; A = {}
    for i in (2, 3): A[i] = F[i - 2]; T[i], _ = konc(i, A[i], obrot(zr, sg * -1 * (3.5 - i) * PIOR['roz'] * .55))
    cel_ = T[2] * .62 + T[3] * .38; best = None; pd = -s.grz(z, 2)
    for kc in np.linspace(-.5, .9, 15):
        for a0 in np.linspace(-.3, .7, 9):
            for a1 in np.linspace(-.1, .7, 6): p, _ = konc(1, (a0, a1, a1 * .8), obrot(zr, sg * (.62 - kc) * .8)); d = abs(np.linalg.norm(p - T[2]) - .021) + .6 * abs(np.linalg.norm(p - T[3]) - .023); best = min(best, (d, kc, a0, a1, tuple(p))) if best else (d, kc, a0, a1, tuple(p))
    _, kc, a0, a1, tk = best; tk = np.array(tk); G = (tk + T[2] + T[3]) / 3; web = (C.jo[f'finger2-1.{z}'] - w0) * .92 + zr * .021 + xr * .004; kd = nrm(web - G)
    s.pg = ([(a0, a1, a1 * .8)] + [tuple(x) for x in F], R @ G, R @ kd, kc, best[0]); return s.pg
def pisz(s, q, k, palce, grzb, lok=None, wys=.036):
    """k = czubek ołówka na papierze (układ postaci); zwraca kierunek ołówka"""
    P, G, kd, kc, _ = pioro_geo(s, q); y = nrm(np.array(palce, float)); g = np.array(grzb, float); g = nrm(g - (g @ y) * y); x = np.cross(y, g) * s.D[q].st; M_ = np.stack([x, y, g], 1); d = M_ @ kd; n = np.array(k, float) + d * wys - M_ @ G; s.reka(q, n, dict(f=PIOR['f'], k=(kc, .4, .4), roz=PIOR['roz']), y, g, lok, palcowo=P); return d
