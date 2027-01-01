"""Story odc. 2 (ok. 15 s): początek filmu + plansza „cały odcinek na profilu” z miejscem na naklejkę z linkiem.  python3 story.py film.mp4 wyjście.mp4 [klatka.png]"""
import sys, subprocess, math, numpy as np; from PIL import Image, ImageDraw, ImageFont; from plan import PLAN, KON, KARTA
F1, WY = sys.argv[1:3]; CZ = {n: a for n, a, b in PLAN}; W, H = 1080, 1920; T0 = CZ['H10']; T1 = 15.2 - T0 if T0 < 11 else 4.6; T0 = min(T0, 15.6 - T1); FO = 'fonty/'; F = lambda s: ImageFont.truetype(FO + 'Bungee-Regular.ttf', s); AP = KON - KARTA - T1 - .05
def B(s, w=800): f = ImageFont.truetype(FO + 'Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
tlo = Image.open('klatki/Y32/tlo.png').convert('RGB') if len(sys.argv) < 5 else Image.open(sys.argv[4]).convert('RGB'); tlo = tlo.resize((W, H)); g = lambda x: 1 - (1 - min(1, max(0, x))) ** 3; yy = np.mgrid[0:H, 0:W][0]
def kl(t):
    k = 1.06 + .10 * t / T1; w, h = W / k, H / k; x0 = (W - w) / 2 + 8 * math.sin(t * 2); im = tlo.resize((W, H), Image.BICUBIC, (x0, (H - h) * .45, x0 + w, (H - h) * .45 + h)); x = np.asarray(im).astype('f4'); x *= (1 - .78 * np.clip((yy - 1180) / 130, 0, 1))[..., None]; x *= (1 - .55 * np.clip((620 - yy) / 260, 0, 1))[..., None]; im = Image.fromarray(x.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im)
    def nap(s, y, f, kol, a, o=18):
        u = t - a
        if u > 0: q = g(u / .2); d.text((W / 2, y + 60 * (1 - q)), s, font=f, fill=kol, anchor='mm', stroke_width=o, stroke_fill='#17110f')
    nap('KTO TO', 290, F(150), '#ffffff', .05); nap('JEDZIE?!', 440, F(165), '#ff4b3e', .2); nap('Cały odcinek na profilu', 1270, B(90), '#ffd95a', .6); nap('Warsztat Grozy', 1385, B(72), '#ffffff', 1.1, 12); nap('protokolocaleni.online', 1470, B(70), '#ffffff', 1.1, 12); return im
if len(sys.argv) > 3: kl(3.).save(sys.argv[3]); sys.exit()
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-i', F1, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-filter_complex', f"[0:v]trim=0:{T0},setpts=PTS-STARTPTS,fps=24,format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{T0},asetpts=PTS-STARTPTS[c];[0:a]atrim={CZ['H31']}:{CZ['H31'] + T1},asetpts=PTS-STARTPTS,afade=t=out:st={T1 - .5}:d=0.5[e];[c][e]concat=n=2:v=0:a=1[s]", '-map', '[v]', '-map', '[s]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(T0 + T1), '-movflags', '+faststart', WY], stdin=subprocess.PIPE)
for i in range(int(T1 * 24) + 1): p.stdin.write(kl(i / 24).tobytes())
p.stdin.close(); p.wait(); print('story', WY, T0, T1)
