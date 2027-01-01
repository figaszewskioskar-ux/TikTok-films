"""Story odc. 2 (ok. 16 s): otwarcie filmu + plansza z autobusem „cały odcinek na profilu” i miejscem na naklejkę z linkiem.
python3 story.py otwarcie.mp4 wyjście.mp4 autobus.png [klatka_kontrolna.png]"""
import sys, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont; from plan import PLAN, KON, KARTA
from plan import POCZ, S_, E_, I7; F1, WY = sys.argv[1:3]; CZ = {n: a - POCZ for n, a, b in PLAN}; W, H = 1080, 1920; T0 = CZ['H10']; AP = CZ['Y41'] + .55; T1 = E_(I7) - POCZ + .35 - AP; FO = 'fonty/'; F = lambda s: ImageFont.truetype(FO + 'Bungee-Regular.ttf', s);
def B(s, w=800): f = ImageFont.truetype(FO + 'Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
tlo = Image.open(sys.argv[3]).convert('RGB'); tlo = tlo.resize((W, H)); g = lambda x: 1 - (1 - min(1, max(0, x))) ** 3; yy = np.mgrid[0:H, 0:W][0]
def kl(t):
    k = 1.06 + .10 * t / T1; w, h = W / k, H / k; x0 = (W - w) / 2 + 8 * math.sin(t * 2); im = tlo.resize((W, H), Image.BICUBIC, (x0, (H - h) * .45, x0 + w, (H - h) * .45 + h)); x = np.asarray(im).astype('f4'); x *= (1 - .78 * np.clip((yy - 1180) / 130, 0, 1))[..., None]; x *= (1 - .55 * np.clip((620 - yy) / 260, 0, 1))[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im)
    def nap(s, y, f, kol, a, o=18):
        u = t - a
        if u > 0: q = g(u / .2); d.text((W / 2, y + 60 * (1 - q)), s, font=f, fill=kol, anchor='mm', stroke_width=o, stroke_fill='#17110f')
    nap('WSIADŁ', 290, F(150), '#ffffff', .05); nap('CZY NIE?!', 440, F(140), '#ff4b3e', .2); nap('Cały odcinek na profilu', 1270, B(90), '#ffd95a', .6); nap('Warsztat Grozy', 1385, B(72), '#ffffff', 1.1, 12); nap('protokolocaleni.online', 1470, B(70), '#ffffff', 1.1, 12); return im
if len(sys.argv) > 4: kl(3.).save(sys.argv[4]); sys.exit()
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-i', F1, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-i', 'dzwiek.wav', '-filter_complex', f"[0:v]trim=0:{T0},setpts=PTS-STARTPTS,fps=24,format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{T0},asetpts=PTS-STARTPTS[c];[2:a]atrim={AP}:{AP + T1},asetpts=PTS-STARTPTS,afade=t=out:st={T1 - .5}:d=0.5[e];[c][e]concat=n=2:v=0:a=1[s]", '-map', '[v]', '-map', '[s]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(T0 + T1), '-movflags', '+faststart', WY], stdin=subprocess.PIPE)
for i in range(int(T1 * 24) + 1): p.stdin.write(kl(i / 24).tobytes())
p.stdin.close(); p.wait(); print('story', WY, T0, T1)
