"""Shot plan of an episode from its cues: table (md) + phone-sized pictures.   plan.py ep03 out_dir"""
import json, sys, re
from PIL import Image, ImageDraw, ImageFont
EP, OUT = sys.argv[1], sys.argv[2]; C = {c['id']: c for c in json.load(open(f'episodes/{EP}_cues.json'))}
# line, word index where the shot starts, place, size, what we see, camera, new thing / gag
P = [('01', 0, 'pomost, widok v6', 'średni 31%', 'Milo macha, za nim miasteczka na łańcuchach i śpiący olbrzym', 'powolny najazd', 'HOOK: miasto na olbrzymie'),
 ('02', 0, 'rynek', 'średni 25→28%', 'Milo przy tabliczce SHHH!', 'łuk w prawo + najazd', ''), ('02', 6, 'rynek', 'bliższy 40→46%', 'Milo szeptem, palec przy ustach, kręci głową', 'najazd', 'jedyna zasada'),
 ('03', 0, 'rynek, zza pleców', 'średni 24→29%', 'Milo tyłem, olbrzym otwiera jedno oko', 'najazd + lekkie drgnięcie', 'ZWROT: otwarte oko'),
 ('04', 0, 'pomost', 'średni 31→33%', 'Milo się przedstawia i pokazuje ramię olbrzyma', 'najazd', ''), ('04', 8, 'ramię olbrzyma', 'szeroki 12→9%', 'Milo skacze przed swoim domem', 'odjazd w górę', 'dom na ramieniu'),
 ('05', 0, 'pomost, widok v6', 'średni 31%', 'całe miasto unosi się i opada z oddechem', 'najazd, obraz faluje', 'GAG: miasto oddycha'), ('05', 15, 'pomost', 'bliższy 40→45%', 'zupa wyskakuje z miski, mina Milo', 'najazd', 'GAG: zupa'),
 ('06', 0, 'rynek', 'średni 33→42%', 'skradanie w pasiastych skarpetach na butach', 'jazda obok i w dół do stóp', 'GAG: skarpety na butach'),
 ('07', 0, 'rynek', 'średni 31→43%', 'burmistrz kicha w poduszkę, pióra, druga poduszka', 'łuk + najazd, wstrząs', 'GAG: poduszka w poduszce'),
 ('08', 0, 'rynek', 'bliższy 38→46%', 'Milo łapie pierwszą czkawkę', 'łuk + najazd', 'problem: czkawka'), ('08', 6, 'rynek', 'średni 26→33%', 'czkawka podrzuca go coraz wyżej', 'najazd, wstrząsy', 'GAG: hic!'),
 ('09', 0, 'twarz olbrzyma', 'szeroki, bez Milo', 'powieka idzie w górę', 'długi najazd', 'oko, tym razem naprawdę'),
 ('10', 0, 'oko z bliska', 'detal oka', 'źrenica w lewo, w prawo', 'najazd', 'szuka winnego'), ('10', 7, 'rynek', 'bliższy 36→46%', 'Milo zastyga, olbrzym patrzy na niego', 'najazd', 'znalazł Milo'),
 ('11', 0, 'rynek', 'średni 24→33%', 'tłum krzyczy, a potem krzyczy szeptem', 'zjazd z góry + łuk', 'GAG: cichy krzyk'),
 ('12', 0, 'rynek z góry', 'szeroki 11→16%', 'ogromny palec wsuwa się w kadr', 'zjazd + najazd', 'skala palca'), ('12', 6, 'rynek', 'średni 30→42%', 'palec tuż przy Milo, zaciśnięte oczy', 'najazd', 'napięcie'),
 ('13', 0, 'rynek', 'bliższy 42→31%', 'łaskotki, czkawka znika, radość', 'odjazd łukiem', 'ZWROT: łaskotki'),
 ('14', 0, 'rynek, zza pleców', 'średni 22→27%', 'Milo zadziera głowę, olbrzym otwiera drugie oko', 'łuk + najazd', 'przeprosiny'), ('15', 0, 'twarz olbrzyma', 'zbliżenie twarzy', 'olbrzym mówi', 'najazd', 'ZWROT: nigdy nie spał'),
 ('16', 0, 'dłoń, dawno temu', 'detal gniazda', 'ptaszek ląduje w gnieździe', 'najazd', 'pierwsza tajemnica'), ('16', 11, 'dłoń, dawno temu', 'szeroki', 'olbrzym siedzi nieruchomo nad gniazdem', 'odjazd w górę', 'dlaczego się nie rusza'),
 ('17', 0, 'dłoń', 'szeroki 13→27%', 'wyrasta dom, szkoła, na końcu Milo', 'zjazd + najazd', 'miasto rośnie na dłoni'),
 ('18', 0, 'rynek, zachód słońca', 'bliższy 40→46%', 'wzruszony Milo, bez łez', 'najazd', ''), ('18', 3, 'rynek, zza pleców', 'średni 26→17%', 'Milo patrzy na olbrzyma', 'odjazd w górę', 'przez nas'),
 ('19', 0, 'rynek, zachód', 'średni 26→33%', 'mieszkańcy pytają olbrzyma', 'łuk + najazd', 'pytanie'), ('20', 0, 'twarz olbrzyma', 'zbliżenie twarzy', 'spuszcza wzrok, odpowiada', 'najazd', 'odpowiedź: machanie'),
 ('21', 0, 'rynek, noc', 'średni 27→34%', 'wszyscy trzymają się barierki', 'łuk + najazd', 'GAG: trzymajcie się'),
 ('22', 0, 'pomost, noc', 'średni 28→31%', 'Milo tyłem, olbrzym podnosi dłoń z miasteczkiem', 'najazd', 'pierwszy ruch od 100 lat'), ('22', 9, 'dolina, noc', 'szeroki', 'macha całym miasteczkiem', 'najazd, drgania', 'KULMINACJA'),
 ('23', 0, 'pomost, noc', 'średni 30→33%', 'zza gór wyłania się drugi olbrzym i odmachuje', 'najazd', 'ZWROT: nie jest sam'), ('23', 7, 'pomost, noc', 'bliższy 42→47%', 'Milo odwraca się i macha jak w ujęciu 1', 'najazd', 'PĘTLA do początku')]
OFF = {('23', 7): .55, ('10', 7): -.35, ('08', 6): -.1}; R = []
for i, (l, w, *_) in enumerate(P): R.append(C[l]['a'] if w == 0 else C[l]['words'][w][1] + OFF.get((l, w), -.05))
E = R[1:] + [max(c['b'] for c in C.values())]; n = len(P); T = E[-1]; W = sum(len(c['words']) for c in C.values()); D = [b - a for a, b in zip(R, E)]
head = f'{n} ujęć w {T:.1f} s = {n / T * 60:.1f} cięć/min · średnio {T / n:.2f} s (od {min(D):.1f} do {max(D):.1f}) · lektor {W / T:.1f} słowa/s'
say = lambda i: ' '.join(x[0] for x in C[P[i][0]]['words'] if R[i] - .5 < x[1] + 1e-6 and x[1] < E[i] - (0 if i + 1 < n and P[i + 1][0] != P[i][0] else -.0) + 1e-6 and x[1] >= R[i] - 1e-6)
open(f'PLAN_{EP.upper()}.md', 'w').write(f'# Oops Town {EP}: plan ujęć\n\n{head}\n\nProcent to wysokość Milo w kadrze. Czasy są z tymczasowego nagrania i przesuną się z końcowym lektorem.\n\n| nr | start | długość | miejsce | skala | obraz | kamera | nowość lub gag | tekst |\n|---|---|---|---|---|---|---|---|---|\n' + ''.join(f'| {i + 1} | {R[i]:.1f} | {D[i]:.1f} | {p[2]} | {p[3]} | {p[4]} | {p[5]} | {p[6]} | {say(i)} |\n' for i, p in enumerate(P))); print(head); json.dump([[round(a, 3), round(b, 3)] for a, b in zip(R, E)], open(f'{OUT}/shots.json', 'w'))
def F(s, w=800): f = ImageFont.truetype('lib/fonts/Baloo2.ttf', s); f.set_variation_by_axes([w]); return f
import glob, os
def wrap(d, t, f, w):
    o = ['']
    for x in t.split(): o[-1:] = [o[-1] + ' ' + x] if d.textlength(o[-1] + ' ' + x, font=f) < w else [o[-1], x]
    return [x.strip() for x in o]
for pg in range(3):
    I = range(pg * 11, min(n, pg * 11 + 11)); Z = Image.new('RGB', (1080, 1920), '#f4ecda'); d = ImageDraw.Draw(Z); d.rectangle((0, 0, 1080, 92), fill='#14a594'); d.text((540, 48), f'ODC. 3 · PLAN UJĘĆ {pg + 1}/3', font=F(44), fill='#fff6e4', anchor='mm'); d.text((540, 116), head, font=F(23, 600), fill='#5a4630', anchor='mm')
    for k, i in enumerate(I):
        y = 140 + k * 161; p = P[i]; d.rounded_rectangle((14, y, 1066, y + 153), 16, fill='#fffaf0'); m = f'{OUT}/plan_{i + 1:02d}.jpg'
        if os.path.exists(m): im = Image.open(m); h = im.width * 149 // 130; q = im.crop((0, int(im.height * .30), im.width, int(im.height * .30) + h)).resize((130, 149), 1); Z.paste(q, (18, y + 2))
        d.text((164, y + 24), f'{i + 1}', font=F(36), fill='#14a594', anchor='lm'); d.text((214, y + 25), f'{R[i]:.1f} s · trwa {D[i]:.1f} s · {p[3]}', font=F(25), fill='#d8402f', anchor='lm'); d.text((164, y + 56), f'{p[2]} · {p[5]}', font=F(23, 600), fill='#7a5a3a', anchor='lm'); L = wrap(d, p[4], F(24, 600), 880); d.text((164, y + 88), L[0] + ('…' if len(L) > 1 else ''), font=F(24, 600), fill='#2a1b2c', anchor='lm')
        if p[6]: d.text((164, y + 122), '★ ' .replace('★ ', '') + p[6], font=F(24), fill='#2f7cf4', anchor='lm')
    Z.save(f'{OUT}/PLAN_ODC3_{pg + 1}.png')
