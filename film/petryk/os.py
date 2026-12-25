# Oś czasu szkicu bez lektora: python3 petryk/os.py  → timeline.js (napisy = planowany tekst lektora)
import re, os, json
D = os.path.dirname(os.path.abspath(__file__)); src = open(D + '/scenes.js', encoding='utf-8').read()
ST = {}; t = 0; tl = []
for n, d in re.findall(r"\['(\w+)', ([\d.]+)\]", re.search(r'const SCN = \[(.*?)\];', src, re.S).group(1)):
    d = float(d); ST[n] = round(t, 2); tl.append({'name': n, 'oStart': round(t, 2), 'oEnd': round(t + d, 2), 'start': round(t, 2), 'end': round(t + d, 2), 'knots': [[0, 0], [d, d]]}); t += d
END = round(t, 2)
SEG = [['karta', .05, 1.25, 'Te potwory już znasz.'], ['karta', 1.4, 1.8, 'A to… jest Petryk.'],
 ['mem', .05, 1.45, 'Tego zająca znają wszyscy.'], ['mem', 1.55, 1.6, 'Wołasz go… a on cię olewa.'],
 ['klatka', .1, 1.9, 'Babcia wysłała mnie do piwnicy.'], ['klatka', 2.2, 1.0, 'Po kapustę.'],
 ['wejscie', .3, 1.4, 'Kapusta już tam leżała.'], ['wejscie', 2.5, 1.6, 'A dalej… ktoś siedział.'],
 ['zart', .2, 1.6, 'Dla żartu zawołałem.'], ['zart', 2.3, 1.7, 'Petryk… kapusteczka.', 'kuba'],
 ['ignor', .2, 1.0, 'Zero reakcji.'], ['ignor', 1.7, 1.2, 'Jak w filmiku.'],
 ['drugi', .1, 1.5, 'Petryk… kapusteczka?', 'kuba'], ['drugi', 2.4, 1.5, 'I wtedy mnie usłyszał.'],
 ['ciemno', .2, 1.0, 'Zgasło światło.'], ['ciemno', 1.7, 1.7, 'Już go tam nie było.'],
 ['sufit', .5, 1.5, 'Był nade mną.'],
 ['promo', .35, 1.8, 'Stop. Chcesz robić takie filmy?'], ['promo', 2.4, 2.6, 'Kup Warsztat Grozy. Link jest w bio.'],
 ['ucieczka', .1, .9, 'Uciekałem.'], ['ucieczka', 1.4, 1.8, 'A on biegł na czworakach.'],
 ['podworko', .3, 1.2, 'Na dworze nikogo.'], ['podworko', 2.0, 1.5, 'Tylko moje ślady.'], ['slady', 1.9, 1.2, '…i jego.'],
 ['budka', .2, 1.9, 'Paliło się w jednym miejscu.'], ['budka', 2.5, 1.5, 'Nocny warzywniak.'],
 ['lada', .3, 1.9, 'Kapusta… czy frytki?', 'papa'], ['lada', 2.7, 1.8, 'Nawet się nie odwrócił.'],
 ['frytka', .5, 2.2, 'Jedna frytka… mi pomachała.'], ['papa', .3, 1.6, 'To nie był człowiek.'], ['papa', 2.5, 1.8, 'To był Papa Frita.'],
 ['zatoba', .2, 1.0, 'A za mną…'], ['zatoba', 2.0, 1.4, '…stał Petryk.'],
 ['umowa', .3, 2.2, 'Minął mnie. Nawet nie spojrzał.'], ['umowa', 3.6, 2.4, 'I dostał swoją kapusteczkę.'],
 ['chrup', .4, 2.0, 'Za przyprowadzenie klienta.'], ['roleta', 1.35, .9, 'A ja…'], ['roleta', 2.6, 1.7, '…byłem zamówieniem.'],
 ['epilog', .2, 2.6, 'Mówi się, że gdy Petryk cię olewa…'], ['epilog', 3.1, 1.6, '…to masz szczęście.'],
 ['end', .3, 1.2, 'Bo dziś…'], ['end', 2.6, 1.6, '…spojrzał na ciebie.']]
L = [{'t': round(ST[s[0]] + s[1], 3), 'dur': s[2], 'text': s[3], 'who': s[4] if len(s) > 4 else 'lektor'} for s in SEG]
if __name__ == '__main__':
    open(D + '/timeline.js', 'w').write('window.TIMELINE = ' + json.dumps(tl) + ';\nwindow.LINES = ' + json.dumps(L, ensure_ascii=False) + ';\n'); print(END, 's')
