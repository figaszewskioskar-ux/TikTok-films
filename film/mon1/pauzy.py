"""pauzy komiczne, wstawki i wycięcia. nowy(t): stara oś -> film; stary(t): film -> stara oś (w pauzie ruch zwalnia do WOL)"""
P = [(47.88, .25), (52.77, .40)]; WOL = .22
W = []  # (miejsce, początek osi wstawki, długość)
CIECIA = [(36.10, 44.32), (53.78, 55.25), (61.50, 61.75), (76.62, 78.45), (80.45, 85.25), (94.15, 94.45), (101.15, 103.30)]
def _buduj():
    global RAZEM; S = []; t = n = 0.
    for a, r, d, b in sorted([(a, 'p', d, 0) for a, d in P] + [(a, 'w', d, b) for a, b, d in W] + [(a, 'c', b, 0) for a, b in CIECIA]):
        if a < t: continue  # pauza wewnątrz wycięcia
        S.append((n, n + a - t, t, 1.)); n += a - t; t = a
        if r == 'p': k = WOL * d; S.append((n, n + d + k, a, k / (d + k))); n += d + k; t = a + k
        elif r == 'w': S.append((n, n + d, b, 1.)); n += d
        else: t = d
    S.append((n, 1e9, t, 1.)); RAZEM = n - t; return S
_S = _buduj()
def wyciete(t): return any(a <= t < b for a, b in CIECIA)
def stary(t):
    for a, b, o, k in _S:
        if t < b - 1e-9: return o + (t - a) * k
def nowy(t):
    for a, b in CIECIA:
        if a < t < b: t = b
    for a, b, o, k in _S:
        if o - 1e-9 <= t <= o + (b - a) * k + 1e-9 and (t < 150) == (o < 150):
            if t < o + (b - a) * k - 1e-9 or b > 1e8: return a + (t - o) / k
    return next((a for a, b, o, k in _S if t < o), 0.)
