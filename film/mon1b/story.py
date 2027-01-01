"""Story odc. 1 (ok. 15 s): hak z filmu + plansza „cały odcinek na profilu”, miejsce na naklejkę z linkiem.  python3 story.py film.mp4 wyjście.mp4"""
import sys, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
F1, WY = sys.argv[1:3]; W, H = 1080, 1920; T0 = 9.42; T1 = 5.2; FO = '../mon1/fonty/'; F = lambda s: ImageFont.truetype(FO + 'Bungee-Regular.ttf', s)
def B(s, w=800): f = ImageFont.truetype(FO + 'Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
tlo = Image.open('proby/P05a.png').convert('RGB').resize((W, H)); _q = np.asarray(tlo); tlo = Image.fromarray(np.concatenate([_q[215:], _q[-215:][::-1]], 0)); g = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
def kl(t):
    k = 1.0 + .05 * t / T1; w, h = W / k, H / k; im = tlo.resize((W, H), Image.BICUBIC, ((W - w) / 2, (H - h) * .3, (W + w) / 2, (H - h) * .3 + h)); x = np.asarray(im).astype('f4'); yy = np.mgrid[0:H, 0:W][0]; x *= (1 - .72 * np.clip((yy - 1190) / 120, 0, 1) - .24 * np.clip((yy - 1480) / 120, 0, 1))[..., None]; x *= (1 - .45 * np.clip((620 - yy) / 260, 0, 1))[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im)
    def nap(s, y, f, kol, a, o=18):
        u = t - a
        if u > 0: q = g(u / .22); d.text((W / 2, y + 60 * (1 - q)), s, font=f, fill=kol, anchor='mm', stroke_width=o, stroke_fill='#17110f')
    nap('NA JEDNEJ', 285, F(112), '#ffffff', .05); nap('ZAPAŁCE!', 412, F(140), '#ff4b3e', .2); nap('Cały odcinek na profilu', 1290, B(88), '#ffd95a', .7); nap('Warsztat Grozy', 1405, B(70), '#ffffff', 1.3, 12); nap('protokolocaleni.online', 1485, B(66), '#ffffff', 1.3, 12)
    return im
if len(sys.argv) > 3: kl(4.).save(sys.argv[3]); sys.exit()
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-i', F1, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-filter_complex', f'[0:v]trim=0:{T0},setpts=PTS-STARTPTS,fps=24,format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{T0},asetpts=PTS-STARTPTS[c];[0:a]atrim={float(sys.argv[4]) if len(sys.argv) > 4 else 86.9}:92.1,asetpts=PTS-STARTPTS,afade=t=out:st={T1 - .5}:d=0.5[e];[c][e]concat=n=2:v=0:a=1[s]', '-map', '[v]', '-map', '[s]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', WY], stdin=subprocess.PIPE)
for i in range(int(T1 * 24)): p.stdin.write(kl(i / 24).tobytes())
p.stdin.close(); p.wait(); print('story', WY)
