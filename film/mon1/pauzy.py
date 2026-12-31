"""Oś filmu: stare czasy ujęć (z kodu scen) ↔ czas filmu. Każda kwestia dostaje tyle czasu, ile naprawdę trwa nagranie; gagi idą w prawdziwym tempie."""
import json, os; TU_ = os.path.dirname(os.path.abspath(__file__)) + '/'
CIECIA = [(6.78, 8.55), (13.30, 14.80), (28.12, 44.32), (53.78, 55.25), (76.62, 85.25), (94.15, 94.65), (101.15, 103.30)]
P = {'19': .18, '20': .30, '18': .12, '35': .15}      # pauza po kwestii (przed puentą)
ZAKLAD = {'01': .25, '02': .15, '04': .10, '06': .12, '07': .10, '08': .05, '09': .10, '10': .1, '28': .15}   # następna osoba wchodzi w słowo
LUZ = 1.
KW = json.load(open(TU_ + 'kwestie.json')); SL = json.load(open(TU_ + 'sloty.json')); ST = json.load(open(TU_ + 'stare_os.json'))['kwestie']
def wyciete(t): return any(a <= t < b for a, b in CIECIA)
def _buduj():
    """punkty (stary, nowy)"""
    Z = sorted((SL[i], i) for i in KW if i in SL and not wyciete(SL[i]) and SL[i] < 150); A = [(0., 0.)]; n = 0.; t = 0.
    def idz(b, k=1.):
        nonlocal n, t
        while t < b - 1e-9:
            c = next(((x, y) for x, y in CIECIA if x <= t + 1e-9 < y), None)
            if c: t = c[1]; A.append((t, n)); continue
            e = min([b] + [x for x, y in CIECIA if t < x < b]); n += (e - t) * k; t = e; A.append((t, n))
    for j, (s, i) in enumerate(Z):
        idz(s); nast = Z[j + 1][0] if j + 1 < len(Z) else 1e9; e = min(ST[i][1], nast - .01); cz = sum(max(0, min(e, y) - max(s, x)) for x, y in CIECIA); L = KW[i]['dl'] - ZAKLAD.get(i, 0) + P.get(i, 0); idz(e, L / (e - s - cz))
    idz(103.3); return A
_A = _buduj(); KON = _A[-1][1]; RAZEM = KON - 103.3
def nowy(t):
    if t > 150: return 1e6
    for (a, x), (b, y) in zip(_A[:-1], _A[1:]):
        if a <= t < b: return x + (t - a) / (b - a) * (y - x) if y > x else y
    return KON + t - 103.3 if t >= 103.3 else 0.
def stary(n):
    for (a, x), (b, y) in zip(_A[:-1], _A[1:]):
        if x <= n < y: return a + (n - x) / (y - x) * (b - a)
    return 103.3 + n - KON
if __name__ == '__main__':
    for i in sorted((i for i in KW if i in SL and not wyciete(SL[i])), key=SL.get): print(i, KW[i]['kto'], 'film %.2f–%.2f' % (nowy(SL[i]), nowy(SL[i]) + KW[i]['dl']), 'rozciąg %.2f' % ((nowy(ST[i][1] - .02) - nowy(SL[i])) / (ST[i][1] - .02 - SL[i])))
    print('film', round(KON, 2), 's')
