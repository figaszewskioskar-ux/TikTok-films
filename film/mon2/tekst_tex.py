"""strona zeszytu z odc. 2 (litera R)"""
import re
s = open('../mon1/tekst_tex.py').read(); i = s.index('def strona('); j = s.index("strona('zesz_l.png'")
exec(s[:s.index("kr('koc.png'")] if False else re.sub(r"^kr\(.*$", '', s[:j], flags=re.M))
im = Image.new('RGB', (900, 1200), '#f4eeda'); d = ImageDraw.Draw(im); [d.line((0, y, 900, y), fill='#a9c4dc', width=3) for y in range(150, 1180, 74)]; d.line((110, 0, 110, 1200), fill='#d98a8a', width=3)
for i, (q, c) in enumerate((('R', R), ('Rowery', A), ('Rozwody', A), ('Rury', A), ('Renata (!)', R))): d.text((140, 30 + i * 222), q, font=F(230, 700), fill=c)
im.save(T + 'zesz_r.png')
