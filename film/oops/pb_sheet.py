"""python pb_sheet.py frames_dir out.png : the 8 places on one 1080x1920 board with Polish labels"""
import sys; from PIL import Image, ImageDraw, ImageFont
D, O = sys.argv[1:3]; N = (('M1', 'Widok z lotu ptaka'), ('M2', 'Pomost widokowy'), ('M3', 'Dom Milo na ramieniu'), ('M4', 'Ulica ze szkołą'), ('M5', 'Plac z kamieniczkami'), ('M6', 'Targ pod twarzą olbrzyma'), ('M7', 'Dłoń olbrzyma z gniazdem'), ('M8', 'Most z łańcuchów, noc')); F = lambda s: ImageFont.truetype(__file__.replace('pb_sheet.py', 'lib/fonts/Baloo2.ttf'), s)
w, h, g, lb = 540, 960, 20, 84; A = Image.new('RGB', (4 * w + 5 * g, 110 + 2 * (h + lb + g) + g), '#f3ead8'); d = ImageDraw.Draw(A); d.rectangle((0, 0, A.width, 96), fill='#16a394'); d.text((A.width // 2, 48), 'ODC. 3 · 8 MIEJSC (plan v2)', font=F(58), fill='#fff6e0', anchor='mm')
for i, (k, n) in enumerate(N): x, y = g + i % 4 * (w + g), 116 + i // 4 * (h + lb + g); A.paste(Image.open(f'{D}/{k}.png').resize((w, h), 3), (x, y)); d.text((x + 6, y + h + lb // 2), k, font=F(50), fill='#d8402f', anchor='lm'); d.text((x + 86, y + h + lb // 2), n, font=F(36), fill='#2a2030', anchor='lm')
A.save(O)
