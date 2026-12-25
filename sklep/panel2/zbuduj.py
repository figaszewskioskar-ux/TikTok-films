"""Składa panel na własną domenę z ../panel (wygląd, wykresy) i tutejszych różnic. Wynik: wynik/page.panel.liquid, wynik/po-panel.js, wynik/po-panel.json
Klucz bazy (publiczny, „anon”) i adres są brane z sekcji panelu torebek, która jest już na stronie."""
import re, os, json
T = os.path.dirname(os.path.abspath(__file__)); R = lambda p: open(os.path.join(T, p), encoding='utf-8').read()
j, h, tor = R('../panel/panel.js'), R('../panel/index.html'), R('../motyw/sections/torebki-panel.liquid')
SB = re.search(r'https://[a-z]+\.supabase\.co', tor)[0]; KEY = re.search(r'(eyJ[\w-]+\.[\w-]+\.[\w-]+|sb_publishable_[\w-]+)', tor)[0]
def z(a, b, n=1):
    global j
    assert j.count(a) == n, (j.count(a), a[:90]); j = j.replace(a, b)
def wytnij(a, b, na=''):
    global j
    i = j.index(a); k = j.index(b, i); j = j[:i] + na + j[k:]
wytnij('const WARIANT =', '// ---- rysowanie', R('dane.js') + '\n')
wytnij("const SKLEPU =", "const tresc =", "const SKLEPU = 'https://protokolocaleni.online/#kup';\n")
wytnij("async function zapisz(", "const NIED =", R('odpowiedzi.js') + '\n')
wytnij("const NIED =", "for (const i of ['ma', 'mo'])")
wytnij("// ---- połączenie ----", "// ---- widoki, zakres, motyw", R('laczenie.js') + '\n')
wytnij("const ruszaj = async", "$('lok').onclick = loguj")
z("$('odsw').onclick = () => mcp ? wczytaj() : ruszaj();", "$('odsw').onclick = wczytaj;")
wytnij("$('wyl').onclick", "\n}", "$('wyl').onclick = wyloguj;\nif (ses) wejdz(); else { $('log').hidden = false; if (matchMedia('(hover:hover)').matches) $('loh').focus(); }")
# wykresy: źródła są już nazwane, a sprzedaż zostaje w Shopify
j = j.replace("TikTok nie zdradza, skąd ktoś przyszedł. Wklej w bio ten link, a panel go rozpozna:", "„Bez źródła” to na przykład adres wpisany ręcznie. W bio TikToka najlepiej wklej ten link:")
wytnij("  const ZN = [[", "  $('wsk').hidden", "  const z = Object.fromEntries(D.zr.map(r => [r.zr, +r.n]));\n")
z("['portfel', 'Sprzedaż', zl(suma(t, 'p')), `zamówienia: ${lz(kupno)}`, linia(t.map(x => x.p)), '', 'Zamówienia']", "['moneta', 'Podali cenę', lz(podane), 'osób', kolko(proc(podane)), 'oferty', 'Zobacz ceny']")
z("[['Kup', kup], ['Płatność', kasa], ['Zakup', kupno]]", "[['Wejścia', o], ['Widzieli cenę', D.kl['widzi-cene'] || 0], ['Kup', kup]]")
z(", ${x.z} zamówień", ""); z("`${dzien(x.dz)}, zamówienia: ${x.z}`", "dzien(x.dz)")
z("D.godz) { const a = PO.findIndex(([x, y]) => +r.hour_of_day >= x && +r.hour_of_day < y), b = +r.day_of_week; if (h[a] && b >= 0 && b < 7) h[a][b] += +r.sessions; }", "D.godz) { const a = PO.findIndex(([x, y]) => r.h >= x && r.h < y); if (h[a]) h[a][r.d] += +r.n; }")
j = re.sub(r"  \$\('auto'\)\.innerHTML = .*?;\n", "  $('auto').innerHTML = 'Od 20 zł czat zgadza się sam. Zamówienia i wpłaty zobaczysz w <a href=\"https://admin.shopify.com/store/10bmih-m0/orders\" target=\"_blank\" rel=\"noopener\">Shopify</a>.';\n", j, count=1, flags=re.S)
# przyjęta albo odrzucona bez wysłanego e-maila nadal czeka na Ciebie
z("ile = s => all.filter(x => x.st === s).length, nowe = ile('nowa')", "czeka = x => x.st === 'nowa' || !x.wyslane, nowe = all.filter(czeka).length")
z("all.filter(x => !st || x.st === st)", "all.filter(x => !st || (st === 'nowa' ? czeka(x) : x.st === st))")
i = j.index("${S.sle.has(klucz(x))"); k = j.index("</article>`)", i); j = j[:i] + "${stopka(x)}" + j[k:]
for zle in ['mcp', 'claude', 'Claude', 'graphql']: assert zle not in j, (zle, j[j.index(zle) - 80:j.index(zle) + 80])
j = j.replace('const KONF = 0;', f"const SB = '{SB}', KEYA = '{KEY}';")
# strona
h = h[h.index('<style>'):h.index('<script src="panel.js">')]
h = h.replace('raz na wizytę', 'raz na wizytę').replace('Te e-maile wychodzą z Twojej skrzynki Gmail. Cena i link do zapłaty wstawiają się same.', 'Tak brzmią odpowiedzi. Cena i link do zapłaty wstawiają się same.').replace('Wczytuję dane ze sklepu…', 'Wczytuję dane…')
h = h.replace('</main></div>', '<section class="k" data-v="start" id="pul" hidden><div class="kh"><i class="wel"><svg data-i="pulpit"></svg></i><h2>Dodaj panel do pulpitu</h2></div><p class="wsk" id="pulo" style="margin:0 0 14px"></p><button class="p" type="button" id="pulb" hidden>Dodaj ikonę</button><button class="p nie" type="button" id="puln">Nie teraz</button></section></main></div>', 1)
h = h.replace('</style>', '.sta a.p,.pr a.p{text-decoration:none}.kro{display:grid;gap:8px;margin-top:14px}.kro p{margin:0;font-size:14px}body{padding-top:env(safe-area-inset-top)}#auto a{color:inherit}\n</style>', 1)
glowa = '''{% layout none %}<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><title>Panel Protokół Ocaleni</title>
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Panel PO"><meta name="apple-mobile-web-app-status-bar-style" content="default"><meta name="theme-color" content="#efeeea">
<link rel="manifest" href="{{ 'po-panel.json' | asset_url }}"><link rel="icon" href="{{ 'po-panel-192.png' | asset_url }}"><link rel="apple-touch-icon" href="{{ 'po-panel-180.png' | asset_url }}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Urbanist:wght@500;600;700;800;900&display=swap">
'''
h = h.replace('</head><body>', '</head><body>')
os.makedirs(os.path.join(T, 'wynik'), exist_ok=True); W = lambda p, s: open(os.path.join(T, 'wynik', p), 'w', encoding='utf-8').write(s)
W('page.panel.liquid', glowa + '{% raw %}' + h + '{% endraw %}' + "<script>window.PO_CENA={{ all_products['warsztat-grozy-poradnik-paczka'].price | default: 4950 }}/100</script><script src=\"{{ 'po-panel.js' | asset_url }}\"></script></body></html>\n"); W('po-panel.js', j)
U = 'https://protokolocaleni.online/'
W('po-panel.json', json.dumps({'name': 'Panel Protokół Ocaleni', 'short_name': 'Panel PO', 'id': U + 'pages/panel', 'start_url': U + 'pages/panel', 'scope': U, 'display': 'standalone', 'background_color': '#efeeea', 'theme_color': '#efeeea', 'icons': [{'src': f'po-panel-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png', 'purpose': 'any'} for n in (192, 512)]}, ensure_ascii=False))
W('podglad.html', re.sub(r"\{\{ '([^']+)' \| asset_url \}\}", r'\1', glowa.replace('{% layout none %}', '')) + h + '<script src="po-panel.js"></script></body></html>')
print('ok', len(j), len(h))
