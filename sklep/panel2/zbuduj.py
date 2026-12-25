"""Składa panel na własną domenę z ../panel (wygląd, wykresy) i tutejszych różnic. Wynik: wynik/page.panel.liquid, wynik/po-panel.js, wynik/po-panel.json"""
import re, os, json
T = os.path.dirname(os.path.abspath(__file__)); R = lambda p: open(os.path.join(T, p), encoding='utf-8').read()
j, h = R('../panel/panel.js'), R('../panel/index.html')
SB, KEY = 'https://lddcvprrytswwsboxtam.supabase.co', 'sb_publishable_UyRZ8OwXFnrzsZXU4MLQrQ_44sRtDhb'  # klucz publiczny; dane otwiera dopiero logowanie
def z(a, b, n=1):
    global j
    assert j.count(a) == n, (j.count(a), a[:90]); j = j.replace(a, b)
def wytnij(a, b, na=''):
    global j
    i = j.index(a); k = j.index(b, i); j = j[:i] + na + j[k:]
wytnij('const WARIANT =', '// ---- rysowanie', R('dane.js') + '\n')
wytnij("const SKLEPU =", "async function zapisz(", R('list.js') + '\n')
wytnij("async function zapisz(", "const NIED =", R('odpowiedzi.js') + '\n')
wytnij("const NIED =", "for (const i of ['ma', 'mo'])")
wytnij("// ---- połączenie ----", "// ---- widoki, zakres, motyw", R('laczenie.js') + '\n')
wytnij("const ruszaj = async", "$('lok').onclick = loguj")
z("$('odsw').onclick = () => mcp ? wczytaj() : ruszaj();", "$('odsw').onclick = wczytaj;")
wytnij("$('wyl').onclick", "\n}", "$('wyl').onclick = wyloguj;\nif (ses) wejdz(); else { $('log').hidden = false; if (matchMedia('(hover:hover)').matches) $('loh').focus(); }")
# wykresy: źródła są już nazwane, a sprzedaż zostaje w Shopify
j = j.replace("TikTok nie zdradza, skąd ktoś przyszedł. Wklej w bio ten link, a panel go rozpozna:", "„Bez źródła” to na przykład adres wpisany ręcznie. W bio TikToka najlepiej wklej ten link:")
wytnij("  const ZN = [[", "  $('wsk').hidden", "  const z = Object.fromEntries(D.zr.map(r => [r.zr, +r.n]));\n")
z("[['Kup', kup], ['Płatność', kasa], ['Zakup', kupno]]", "[['Widzieli cenę', D.kl['widzi-cene'] || 0], ['Kup', kup], ['Zakup', kupno]]")
# kliknięcia liczymy od startu panelu, więc procenty też (historia wejść z Shopify nie ma kliknięć)
z("proc = n => o ? Math.min(100, n / o * 100) : 0", "baza = D.licz, proc = n => baza ? Math.min(100, n / baza * 100) : 0")
z("D.godz) { const a = PO.findIndex(([x, y]) => +r.hour_of_day >= x && +r.hour_of_day < y), b = +r.day_of_week; if (h[a] && b >= 0 && b < 7) h[a][b] += +r.sessions; }", "D.godz) { const a = PO.findIndex(([x, y]) => r.h >= x && r.h < y); if (h[a]) h[a][r.d] += +r.n; }")
j = re.sub(r"  \$\('auto'\)\.innerHTML = .*?;\n", "  $('auto').innerHTML = 'Od 20 zł czat zgadza się sam. Zamówienia zobaczysz w <a href=\"https://admin.shopify.com/store/10bmih-m0/orders\" target=\"_blank\" rel=\"noopener\">Shopify</a>.';\n", j, count=1, flags=re.S)
# przyjęta albo odrzucona bez wysłanego e-maila nadal czeka na Ciebie
z("ile = s => all.filter(x => x.st === s).length, nowe = ile('nowa')", "czeka = x => x.st === 'nowa' || !x.wyslane, nowe = all.filter(czeka).length")
z("all.filter(x => !st || x.st === st)", "all.filter(x => !st || (st === 'nowa' ? czeka(x) : x.st === st))")
i = j.index("${S.sle.has(klucz(x))"); k = j.index("</article>`)", i); j = j[:i] + "${stopka(x)}" + j[k:]
for zle in ['mcp', 'claude', 'Claude', 'graphql']: assert zle not in j, (zle, j[j.index(zle) - 80:j.index(zle) + 80])
j = j.replace('const KONF = 0;', f"const SB = '{SB}', KEYA = '{KEY}';")
# strona
h = h[h.index('<style>'):h.index('<script src="panel.js">')]
h = h.replace('raz na wizytę', 'od 25 grudnia').replace('Te e-maile wychodzą z Twojej skrzynki Gmail. Cena i link do zapłaty wstawiają się same.', 'Tak wyglądają e-maile, które wychodzą z Twojego Gmaila. Cena i link do zapłaty wstawiają się same.').replace('Wczytuję dane ze sklepu…', 'Wczytuję dane…')
h = h.replace('</main></div>', '<section class="k" data-v="start" id="pul" hidden><div class="kh"><i class="wel"><svg data-i="pulpit"></svg></i><h2>Dodaj panel do pulpitu</h2></div><p class="wsk" id="pulo" style="margin:0 0 14px"></p><button class="p" type="button" id="pulb" hidden>Dodaj ikonę</button><button class="p nie" type="button" id="puln">Nie teraz</button></section></main></div>', 1)
h = h.replace('id="ol"></div></section>', 'id="ol"></div><div class="kro pro2"><button class="pbt" type="button" id="prb">Wypróbuj czat jako klient</button><p>Każdy klient może podać cenę tylko raz. Ten przycisk zdejmuje blokadę z Twojego telefonu. W czacie wpisz protokolocaleni@gmail.com.</p></div></section>')
h = h.replace('</style>', '#cof[hidden]{display:none}.sta a.p,.pr a.p{text-decoration:none}.pbt{min-height:48px;border-radius:99px;font-weight:700;border:0;padding:0 18px;background:var(--tx,#111);color:var(--ka,#fff)}.kro{display:grid;gap:8px;margin-top:14px}.kro p{margin:0;font-size:14px}body{padding-top:env(safe-area-inset-top)}#auto a{color:inherit}\n</style>', 1)
# Wygląd i skrypt leżą w magazynie bazy (publiczny katalog „panel”), a na stronie jest tylko mała ramka: strona.liquid
import hashlib
css = re.search(r'<style>(.*?)</style>', h, re.S)[1].strip(); cialo = h[h.index('<body>') + 6:].strip()
j = '{const c = document.createElement("div"); c.innerHTML = ' + json.dumps(cialo, ensure_ascii=False) + '; document.body.prepend(...c.childNodes);}\n' + j
W = lambda p, s: open(os.path.join(T, 'wynik', p), 'w', encoding='utf-8').write(s)
os.makedirs(os.path.join(T, 'wynik'), exist_ok=True)
v = hashlib.md5((css + j).encode()).hexdigest()[:8]; M = SB + '/storage/v1/object/public/panel/'; U = 'https://protokolocaleni.online/'
W('po-panel.css', css); W('po-panel.js', j)
W('po-panel.json', json.dumps({'name': 'Panel Protokół Ocaleni', 'short_name': 'Panel PO', 'id': U + 'pages/panel', 'start_url': U + 'pages/panel', 'scope': U, 'display': 'standalone', 'background_color': '#efeeea', 'theme_color': '#efeeea', 'icons': [{'src': f'{M}po-panel-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png', 'purpose': 'any'} for n in (192, 512)]}, ensure_ascii=False))
ramka = R('ramka.html'); W('page.panel.liquid', ramka.replace('@M@', M).replace('@CENA@', "{{ all_products['warsztat-grozy-poradnik-paczka'].price | default: 4950 }}"))
W('podglad.html', ramka.replace('{% layout none %}', '').replace('@M@', '').replace('@CENA@', '4950'))
print('ok', len(j), len(css), v)
