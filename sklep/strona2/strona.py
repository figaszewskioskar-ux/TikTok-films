"""Nowa strona główna (sekcja Shopify warsztat-v2). python3 sklep/strona2/strona.py -> warsztat-v2.liquid + podglad.html"""
import os, re, json, html
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
IMG = lambda n: "{{ 'w2-" + n + "' | file_url }}"
def im(n, alt, w, h, extra='loading="lazy"'): return f'<img src="{IMG(n)}" alt="{html.escape(alt)}" width="{w}" height="{h}" {extra}>'
ORB = [('r-jola.webp', 'Jólakötturinn', ''), ('r-momo.webp', 'Momo', '293,8 tys.'), ('f-ktotam2.webp', 'Nie pytaj „kto tam?”', '1,2 mln'), ('r-klaun.webp', 'Klaun z Koszalina', '142,4 tys.'), ('r-trebacz.webp', 'Trębacz', ''), ('f-policja.webp', 'Nie otwieraj „policji”', '249,1 tys.'), ('r-kuchisake.webp', 'Kuchisake-onna', ''), ('r-bebok.webp', 'Bebok', '133,1 tys.')]
# nazwa, skąd, znak, zakaz, poziom 1-5, wynik, obraz
RAMY = [('Jólakötturinn', 'Islandia', 'pomruk, od którego drżą szyby', 'Nie zostań w Wigilię bez nowej rzeczy', 5, 'nowość 3D', 'jola'),
 ('Momo', 'legenda z internetu', 'wiadomość o 3:03', 'Nie odpisuj na nieznany numer', 5, '293,8 tys. wyświetleń', 'momo'),
 ('Kuchisake-onna', 'Japonia', 'pytanie „Czy jestem ładna?”', 'Nie mów „tak” ani „nie”', 5, 'nowość 3D', 'kuchisake'),
 ('Klaun z Koszalina', 'Polska', 'czerwony balonik z Twoim imieniem', 'Nie bierz od niego balonika', 4, '142,4 tys. wyświetleń', 'klaun'),
 ('Trębacz', 'Kraków', 'hejnał urwany w pół nuty', 'Nie dogrywaj ostatniej nuty', 5, 'nowość 3D', 'trebacz'),
 ('Bebok', 'Śląsk', 'szuranie w piwnicy', 'Wracaj przed zmrokiem', 3, '133,1 tys. wyświetleń', 'bebok'),
 ('Baba Jaga', 'Słowianie', 'żelazne zęby', 'Nie jedz niczego w jej chatce', 4, '45,2 tys. wyświetleń', 'babajaga'),
 ('El Silbón', 'Wenezuela', 'gwizd: im cichszy, tym bliżej', 'Nie odgwizduj', 5, '43,9 tys. wyświetleń', 'elsilbon'),
 ('Południca', 'Polska', 'świerszcze milkną w południe', 'Nie wchodź w zboże w południe', 3, '31 tys. wyświetleń', 'poludnica'),
 ('La Llorona', 'Meksyk', 'płacz cichnie, gdy jest blisko', 'Nie odpowiadaj na płacz znad rzeki', 4, 'postać w Kreatorze', 'llorona')]
DRUK = [('d-poradnik.webp', 'Poradnik', '22 strony', '15 rozdziałów: hak, scenariusz, postacie, światło, dźwięk, publikacja i zarabianie. Do tego rozbiórka całego odcinka „Baba Jaga”, ujęcie po ujęciu.'),
 ('t-plan.webp', 'Kreator Grozy', 'nowość', 'Wybierasz postać, a on układa film: 14 scen z czasem, szkic lektora, polecenie dla AI i opis na TikToka. Otwiera się w przeglądarce i działa bez internetu.'),
 ('d-3d.webp', 'Zestaw 3D', 'nowość', 'Silnik, na którym robimy nowe filmy: postacie z mimiką, potwór, śnieg, światło, kamera i gotowy przykład „Strach z pola”.'),
 ('k-treb.webp', 'Zestaw 2D', 'cały odcinek', 'Silnik animacji 2D z odcinkiem „Baba Jaga”. Podmieniasz postać i tekst, reszta już działa.'),
 ('t-dzw.webp', 'Dźwięki', '5 + generator', 'Pięć naszych dźwięków oraz generator dziesięciu kolejnych: serce, wiatr, pukanie, kroki, pozytywka. Możesz ich używać w filmach, które zarabiają.'),
 ('d-polecenia.webp', 'Polecenia', '20 gotowych', 'Dwadzieścia poleceń na każdy etap i plik z naszymi zasadami dla AI. Dzięki niemu nie tłumaczysz wszystkiego od zera.')]
KROKI = [('Wybierz postać', 'Otwórz Kreator i weź jedną z 30 postaci albo wymyśl własną. Dostajesz zakaz, miejsce i znak rozpoznawczy.', 't-post.webp'),
 ('Wklej polecenie', 'Kreator układa plan film po scenach. Kopiujesz polecenie do narzędzia AI razem z paczką.', 't-plan.webp'),
 ('Popraw kadry', 'AI rysuje postacie i sceny, a Ty oglądasz arkusz kadrów i mówisz, co zmienić. Zwykłym językiem.', 'd-kadry.webp'),
 ('Opublikuj i sprawdź', 'Robisz miniaturę, kopiujesz opis i wrzucasz film. Po dobie Kreator podpowie z liczb, co poprawić.', 't-stat.webp')]
FAQ = [('Czy to aplikacja?', 'To paczka do pobrania (ZIP): poradnik, Kreator otwierany w przeglądarce, silniki 2D i 3D, dźwięki i polecenia. Filmy robisz z pomocą narzędzia AI, które opłacasz osobno u jego dostawcy.'),
 ('Czy zrobię to na telefonie?', 'Tak. Narzędzie AI pracuje w chmurze: wgrywasz paczkę i piszesz, co ma zrobić. Na komputerze też działa.'),
 ('Czy muszę umieć rysować albo programować?', 'Nie. Postacie i sceny powstają w kodzie, który pisze AI. Ty oglądasz kadry i mówisz, co poprawić.'),
 ('Za co jeszcze zapłacę?', 'Za plan w narzędziu AI, które pisze sceny, i ewentualnie za program do głosu lektora. Możesz też nagrać głos telefonem. Pełną listę wyślemy Ci przed zakupem, wystarczy napisać.'),
 ('Czy na tym zarobię?', 'Nasz kanał zarobił ponad 10 000 zł ze współprac i wyświetleń. To nasz wynik, a nie obietnica. Twój zależy od pracy, treści i zasad platform. W paczce pokazujemy, jak robimy to my.'),
 ('Czy mogę używać dźwięków i kodu z paczki?', 'Tak, we własnych filmach, także zarabiających. Nie wolno paczki odsprzedawać ani udostępniać dalej.'),
 ('Jak dostanę paczkę?', 'Link do pobrania pojawia się zaraz po zapłacie i przychodzi e-mailem. Płacisz raz i paczka zostaje u Ciebie.'),
 ('Czy mogę zwrócić zakup?', 'To treść cyfrowa udostępniana od razu, więc po jej udostępnieniu tracisz prawo odstąpienia od umowy. Zgodę zaznaczasz przed zakupem. Jeśli plik się nie pobiera, napisz, a pomożemy.')]
def ram(i, r):
    n, sk, zn, za, p, wy, f = r
    kr = ''.join(f'<i class="{"on" if j < p else ""}"></i>' for j in range(5))
    return f'''<li class="ram" data-n="{n}" data-o="{sk} · {wy}"><div class="wis"><span class="drut"></span><button class="obr" type="button" aria-expanded="false" aria-label="{n}, {sk}. Odwróć obraz"><span class="lam"></span><span class="prz">{im(f"r-{f}.webp", f"{n}: postać z naszych animowanych legend grozy", 640, 800)}</span><span class="tyl"><b>{n}</b><small>Skąd</small><span>{sk}</span><small>Znak</small><span>{zn}</span><small>Zakaz</small><span class="za">{za}</span><small>Poziom zagrożenia</small><span class="poz">{kr}</span></span></button><span class="met">{wy}</span></div></li>'''
nic = lambda l, o: f'<div class="nic" aria-hidden="false"><span class="lin"></span><p><b data-licz>{l}</b><span>{o}</span></p><span class="lin"></span></div>'
V = {
 'ORB': ''.join(f'<div class="kar" aria-hidden="true">{im(f, "", 420, 560, "" if i < 6 else chr(108)+"oading=lazy")}<span>{"<b>▶ " + w + "</b>" if w else ""}{a}</span></div>' for i, (f, a, w) in enumerate(ORB)),
 'RAMY': ''.join(ram(i, r) for i, r in enumerate(RAMY)), 'KROPKI': ''.join('<i></i>' for _ in RAMY),
 'DRUK': ''.join(f'<button class="dr" type="button" data-i="{i}" aria-pressed="false">{im(f, t, 420, 560)}<b>{t}</b><small>{m}</small></button>' for i, (f, t, m, _) in enumerate(DRUK)),
 'OPISY': json.dumps([[t, o] for _, t, _, o in DRUK], ensure_ascii=False),
 'KROKI': ''.join(f'<li><button type="button" data-k="{i}" aria-expanded="{"true" if i == 0 else "false"}"><i>{i+1}</i><span><b>{t}</b><em><span>{o}</span></em></span><u></u></button></li>' for i, (t, o, _) in enumerate(KROKI)),
 'KOBR': ''.join(f'<div class="ek{" on" if i == 0 else ""}">{im(f, t, 624, 832)}</div>' for i, (t, _, f) in enumerate(KROKI)),
 'FAQ': ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ),
 'FAQLD': json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}, ensure_ascii=False),
 'PORT': ''.join(f'<span style="--i:{i}">{im(f"r-{f}.webp", "", 640, 800)}</span>' for i, f in enumerate(['jola', 'klaun', 'babajaga', 'trebacz', 'momo', 'poludnica'])),
 'N2': nic('4,7 mln', 'razy ktoś włączył te historie'), 'N3': nic('48,8 tys.', 'razy ktoś wysłał nasz film znajomemu'), 'N5': nic('11 tys.', 'osób nas obserwuje'),
 'CSS': rd('styl.css'), 'JS': rd('skrypt.js')}
s = rd('szablon.html')
for k in ['CSS', 'JS'] + [k for k in V if k not in ('CSS', 'JS')]: s = s.replace('@@' + k + '@@', V[k])
s = re.sub(r"@img\(([^)]+)\)", lambda m: IMG(m.group(1)), s); assert '@@' not in s, re.findall('@@\\w+', s)
z = s.replace('<style>' + V['CSS'] + '</style>', "<link rel=\"stylesheet\" href=\"{{ 'w2-styl.css' | asset_url }}\">").replace('<script>' + V['JS'].replace('@@OPISY@@', V['OPISY']) + '</script>', "<script src=\"{{ 'w2-skrypt.js' | asset_url }}\" defer></script>")
z = re.sub(r"\{\{ '(w2-[^']+)' \| file_url \}\}", r"{{'\1'|file_url}}", z); assert '#w2 .w{' not in z
open(os.path.join(D, 'warsztat-v2.liquid'), 'w', encoding='utf-8').write(z)
open(os.path.join(D, 'w2-styl.css'), 'w').write(re.sub(r'\s*\n\s*', '', re.sub(r'/\*.*?\*/', '', V['CSS'], flags=re.S))); open(os.path.join(D, 'w2-skrypt.js'), 'w', encoding='utf-8').write(V['JS'].replace('@@OPISY@@', V['OPISY']))
# podgląd lokalny
p = re.sub(r'\{%- comment -%\}.*?\{%- endcomment -%\}', '', s[:s.index('{% schema %}')], flags=re.S); p = re.sub(r"\{\{ '(?:w2-)([^']+)' \| file_url \}\}", r'img/\1', p); p = re.sub(r"\{\{ '([^']+)' \| file_url \}\}", r'../grafiki/warsztat3d/\1', p); p = re.sub(r"\{\{ 'po-awatar-oczy.png' \| asset_url \}\}", '../../film/reklama3d/img/avatar.png', p)
p = re.sub(r'\{%-? for b in section.blocks.*?endfor -?%\}', '', p, flags=re.S); p = re.sub(r'\{%-? form .*?-?%\}', '<form id="w2Oferta" method="post">', p); p = re.sub(r'\{%-? endform -?%\}', '</form>', p)
p = re.sub(r'\{%-? if form.posted_successfully\? -?%\}.*?\{%-? endif -?%\}', '', p, flags=re.S); p = re.sub(r'\{%-? if form.errors -?%\}.*?\{%-? endif -?%\}', '', p, flags=re.S)
p = re.sub(r'\{%-? if section.blocks.size > 0 -?%\}.*?\{%-? endif -?%\}', '', p, flags=re.S)
for a, b in {'price': '49,50 zł', 'was': '99,00 zł', 'vid': '1', 'price_num': '49.50'}.items(): p = p.replace('{{ ' + a + ' }}', b)
p = p.replace('{{ v.price }}', '4950')
p = re.sub(r"\{\{ 'now' \| date: '%Y' \}\}", '2026', p); p = re.sub(r'\{%.*?%\}', '', p, flags=re.S); r = re.findall(r'\{\{.*?\}\}', p); assert not r, r[:5]
open(os.path.join(D, 'podglad.html'), 'w', encoding='utf-8').write('<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}</style></head><body>' + p + '</body></html>')
print(len(s.encode()) // 1024, 'KB')
