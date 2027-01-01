"""Dźwięk odcinka: głosy z akustyką miejsca + tło osiedla + pipnięcia. python3 dzwiek.py [koniec] → dzwiek.wav (−14 LUFS)"""
import sys, json, subprocess, soundfile as sf; from akustyka import *; import numpy as np
O = json.load(open('os.json')); KW = O['kwestie']; KON = float(sys.argv[1]) if len(sys.argv) > 1 else None
GL = dict(H=.135, Z=.125, M=.105); MI = dict(H='okno', Z='okno', M='dwor'); PAN = dict(H=-.14, Z=.16, M=0.); CICHE = {'15': .85, '19': .66, '22': .85, '24': .66, '27': .8, '11': .82, '08': .88, '12': .9, '18': .95}
def zbuduj(SF, kon):
    n = int((kon + 1.5) * SR); G = np.zeros((n, 2)); T = np.zeros((n, 2)); rs = np.random.RandomState(3)
    def dod(B, y, t, g=1., pan=0.): k = int(t * SR); y = y[max(0, -k):]; k = max(0, k); y = y[:max(0, n - k)]; B[k:k + len(y), 0] += y * g * min(1, 1 - pan); B[k:k + len(y), 1] += y * g * min(1, 1 + pan)
    for i, (a, b, w) in KW.items():
        y, _ = sf.read(f'glosy/{i}.wav'); r = np.sqrt((y[np.abs(y) > .03 * np.abs(y).max()] ** 2).mean()); y = np.tanh(miejsce(y / r * GL[w] * CICHE.get(i, 1), MI[w]) * 1.15) / 1.15; dod(G, y, a, 1, PAN[w])
    for a, b, i in O['pik']: u, v = int(a * SR), min(n, int(b * SR)); z = np.sin(2 * np.pi * 1000 * np.arange(v - u) / SR) * .17; m = min(200, max(0, v - u) // 2 or 1); z = z if v > u + 400 else np.zeros(max(0, v - u)); m = min(m, max(1, len(z))); len(z) > 400 and (z.__setitem__(slice(0, m), z[:m] * np.linspace(0, 1, m)), z.__setitem__(slice(-m, None), z[-m:] * np.linspace(1, 0, m))); v > u + 400 and G.__setitem__(slice(u, v), z[:, None])
    p = sosfilt(butter(2, 420, 'low', fs=SR, output='sos'), rs.randn(n)) * .011 + sosfilt(butter(1, [300, 2200], 'band', fs=SR, output='sos'), rs.randn(n)) * .0035 * (1 + .5 * np.sin(np.arange(n) / SR * .6)); T += p[:, None]; SF(dod, T); return G, T, n
def sfx(z, ab=(None, None)): x = ff(['-i', z if '/' in z else f'../cache/sfx/{z}.wav', '-ac', '1', '-ar', str(SR)]); x = x[int((ab[0] or 0) * SR):int(ab[1] * SR) if ab[1] else None]; return x / max(1e-6, np.abs(x).max())
def zapis(X, f): sf.write(f + '.sur.wav', X, SR); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f + '.sur.wav', '-af', 'acompressor=threshold=-18dB:ratio=1.9:attack=12:release=170,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', f])
if __name__ == '__main__':
    try: from efekty import SF
    except ImportError: SF = lambda dod, T: [dod(T, sfx(z), a, g) for z, a, g in (('golebie', 1.5, .05), ('pies', 8., .03), ('golebie', 17., .05))]
    from plan import KON as KP; k = KON or KP; G, T, n = zbuduj(SF, k); X = (G + T)[:int(k * SR)]; X[-4000:] *= np.linspace(1, 0, 4000)[:, None]; zapis(X, 'dzwiek.wav'); print('dźwięk %.2f' % k)
