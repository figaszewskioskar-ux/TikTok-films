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
wytnij("async function zapisz(", "const NIED =", R('odpowiedzi.js') + '\n' + R('poczta.js') + '\n')
wytnij("const NIED =", "for (const i of ['ma', 'mo'])")
wytnij("// ---- połączenie ----", "// ---- widoki, zakres, motyw", R('laczenie.js') + '\n')
wytnij("const ruszaj = async", "$('lok').onclick = loguj")
z("$('odsw').onclick = () => mcp ? wczytaj() : ruszaj();", "$('odsw').onclick = wczytaj;")
wytnij("$('wyl').onclick", "\n}", "$('wyl').onclick = wyloguj;\nif (ses) wejdz(); else { $('log').hidden = false; if (matchMedia('(hover:hover)').matches) $('loh').focus(); }")
z("$('lok').onclick = loguj; $('loh').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); loguj(); } });", "$('lof').addEventListener('submit', e => { e.preventDefault(); loguj(); });")
# wykresy: źródła są już nazwane, a sprzedaż zostaje w Shopify
j = j.replace("TikTok nie zdradza, skąd ktoś przyszedł. Wklej w bio ten link, a panel go rozpozna:", "„Bez źródła” to na przykład adres wpisany ręcznie. W bio TikToka najlepiej wklej ten link:")
wytnij("  const ZN = [[", "  $('wsk').hidden", "  const z = Object.fromEntries(D.zr.map(r => [r.zr, +r.n]));\n")
z("[['Kup', kup], ['Płatność', kasa], ['Zakup', kupno]]", "[['Widzieli cenę', D.kl['widzi-cene'] || 0], ['Kup', kup], ['Zakup', kupno]]")
# kliknięcia liczymy od startu panelu, więc procenty też (historia wejść z Shopify nie ma kliknięć)
z("proc = n => o ? Math.min(100, n / o * 100) : 0", "baza = D.licz, proc = n => baza ? Math.min(100, n / baza * 100) : 0")
z("D.godz) { const a = PO.findIndex(([x, y]) => +r.hour_of_day >= x && +r.hour_of_day < y), b = +r.day_of_week; if (h[a] && b >= 0 && b < 7) h[a][b] += +r.sessions; }", "D.godz) { const a = PO.findIndex(([x, y]) => r.h >= x && r.h < y); if (h[a]) h[a][r.d] += +r.n; }")
j = re.sub(r"  \$\('auto'\)\.innerHTML = .*?;\n", "  $('auto').innerHTML = 'Część propozycji czat przyjmuje sam, resztę sprawdzasz tutaj. Zamówienia zobaczysz w <a href=\"https://admin.shopify.com/store/10bmih-m0/orders\" target=\"_blank\" rel=\"noopener\">Shopify</a>.';\n", j, count=1, flags=re.S)
# przyjęta albo odrzucona bez wysłanego e-maila nadal czeka na Ciebie
z("ile = s => all.filter(x => x.st === s).length, nowe = ile('nowa')", "czeka = x => x.st === 'nowa' || (x.mail && !x.wyslane), swieza = x => !x.mail && Date.now() - new Date(x.data) < 864e5, nowe = all.filter(czeka).length")
z("all.filter(x => !st || x.st === st)", "all.filter(x => !st || (st === 'nowa' ? czeka(x) || (S.widok === 'start' && swieza(x)) : x.st === st || (st === 'ok' && (x.st === 'auto' || x.st === 'kontra'))))")
z("$('kof').hidden = S.widok === 'start' ? !nowe :", "$('kof').hidden = S.widok === 'start' ? !nowe && !all.some(swieza) :")
z("${esc(x.mail[0] || '?').toUpperCase()}", "${x.mail ? esc(x.mail[0]).toUpperCase() : ik('czat')}"); z("${esc(x.mail || 'brak adresu')}", "${esc(x.mail || 'Klient z czatu')}")
i = j.index("${S.sle.has(klucz(x))"); k = j.index("</article>`)", i); j = j[:i] + "${stopka(x)}" + j[k:]
# zakładka Partnerzy
# jeden pulpit zamiast dwóch podobnych stron, zakres: 30 dni albo wszystko od pierwszego dnia sklepu
OD = "2026-10-29"
z("const S = { dni: +(pam('dni') || 30)", "const ALL = () => Math.round((new Date(new Date().toLocaleDateString('sv')) - new Date('" + OD + "')) / 864e5) + 1;\nconst S = { dni: pam('dni') === 'all' ? 'all' : 30")
z("const n = S.dni, ja", "const n = S.dni === 'all' ? ALL() : 30, ja")
z("b.setAttribute('aria-pressed', +b.dataset.d === S.dni)", "b.setAttribute('aria-pressed', b.dataset.d === String(S.dni))")
z("S.dni = +b.dataset.d;", "S.dni = b.dataset.d === 'all' ? 'all' : 30;")
z("S.dni); zakres()", "String(S.dni)); zakres()")
z("'ruch', 'Zobacz ruch']", "'#sl', 'Dzień po dniu']"); z("'ruch', 'Co klikają']", "'#kli', 'Co klikają']")
z("${w ? `<button type=\"button\" data-w=\"${w}\">", "${w ? `<button type=\"button\" ${w[0] === '#' ? 'data-do' : 'data-w'}=\"${w}\">")
z("ruch: 'Ruch na stronie', ", ""); z("'oferty', 'ruch', 'maile']", "'oferty', 'maile']"); z("|| S.widok === 'ruch'", "")
# długi zakres: słupek = tydzień, żeby dało się w niego trafić palcem
z("  const m = Math.max(1, ...t.map(x => x.w)), im", "  const kr7 = t.length > 45 ? 7 : 1, tt = []; for (let k = t.length; k > 0; k -= kr7) { const g = t.slice(Math.max(0, k - kr7), k); tt.unshift({ dz: g[0].dz, op: g.length > 1 ? dzien(g[0].dz) + ' – ' + dzien(g[g.length - 1].dz) : dzien(g[0].dz), w: suma(g, 'w'), z: suma(g, 'z') }); } S.sl = tt;\n  const m = Math.max(1, ...tt.map(x => x.w)), im")
z("im = t.findIndex(x => x.w === m)", "im = tt.findIndex(x => x.w === m)"); z("${dzien(t[im].dz)}", "${tt[im].op}")
z("$('sl').innerHTML = t.map(", "$('sl').innerHTML = tt.map("); z("aria-label=\"${esc(dzien(x.dz))}: ${x.w} wejść", "aria-label=\"${esc(x.op)}: ${x.w} wejść")
z("const x = S.dane.teraz[b.dataset.i]", "const x = S.sl[b.dataset.i]"); z("`${dzien(x.dz)}, zamówienia: ${x.z}`", "`${x.op}, zamówienia: ${x.z}`")
z("maile: 'E-maile' }", "maile: 'E-maile', partnerzy: 'Partnerzy' }"); z("'oferty', 'maile'].includes(h)", "'oferty', 'partnerzy'].includes(h)")
z("v === 'oferty'; lista(); }", "v === 'oferty' || v === 'partnerzy'; lista(); if (v === 'partnerzy' && ses) partnerzy(); }")
z("// ---- widoki, zakres, motyw", R('partnerzy.js') + '\n// ---- widoki, zakres, motyw')
for zle in ['mcp', 'claude', 'Claude', 'graphql']: assert zle not in j, (zle, j[j.index(zle) - 80:j.index(zle) + 80])
j = j.replace('const KONF = 0;', f"const SB = '{SB}', KEYA = '{KEY}';")
# strona
h = h[h.index('<style>'):h.index('<script src="panel.js">')]
h = h.replace('raz na wizytę', 'od 25 grudnia').replace('Te e-maile wychodzą z Twojej skrzynki Gmail. Cena i link do zapłaty wstawiają się same.', 'Tak wyglądają e-maile, które wychodzą z Twojego Gmaila. Cena i link do zapłaty wstawiają się same.').replace('Wczytuję dane ze sklepu…', 'Wczytuję dane…')
h = h.replace('</main></div>', '<section class="k" data-v="start" id="pul" hidden><div class="kh"><i class="wel"><svg data-i="pulpit"></svg></i><h2>Dodaj panel do pulpitu</h2></div><p class="wsk" id="pulo" style="margin:0 0 14px"></p><button class="p" type="button" id="pulb" hidden>Dodaj ikonę</button><button class="p nie" type="button" id="puln">Nie teraz</button></section></main></div>', 1)
h = h.replace('id="ol"></div></section>', 'id="ol"></div><div class="kro pro2"><button class="pbt" type="button" id="prb">Wypróbuj czat jako klient</button><p>Każdy klient może podać cenę tylko raz. Ten przycisk zdejmuje blokadę z Twojego telefonu. W czacie wpisz protokolocaleni@gmail.com.</p></div></section>')
h = h.replace('<section class="k" data-v="start oferty" id="kof">', """<section class="k" data-v="start oferty maile" id="gma" hidden><div class="kh"><i class="wel"><svg data-i="mail"></svg></i><h2>Połącz Gmaila</h2></div>
<p class="gmp">Zrób to raz, a potem e-maile do klientów będą wychodzić same po „Akceptuję”.</p>
<ol class="gml"><li><b>Włącz weryfikację dwuetapową</b><span>Bez niej Google nie pozwoli utworzyć hasła. Stuknij „Włącz” i podaj swój numer telefonu.</span><a class="pbt2" id="gm1" target="_blank" rel="noopener">Otwórz Google</a></li>
<li><b>Utwórz hasło dla panelu</b><span>W polu nazwy wpisz „Panel” i stuknij „Utwórz”. Google pokaże 16 liter. Skopiuj je. Jeśli widzisz zepsutego robota, wróć do kroku 1.</span><a class="pbt2" id="gm2" target="_blank" rel="noopener">Utwórz hasło</a></li>
<li><b>Wklej je tutaj</b><form id="gmf"><input id="gmh" type="text" aria-label="Hasło z Google" placeholder="abcd efgh ijkl mnop" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false"><p id="gme" role="alert" hidden></p><button class="pbt" id="gmb">Połącz</button></form></li></ol></section>
<section class="k" data-v="start oferty" id="kof">""", 1)
h = h.replace('<div class="mai">', '<p class="gmo" id="gmo" hidden>Gmail połączony</p><div class="mai">', 1)
# prawdziwy formularz z nazwą konta: telefon proponuje zapisanie hasła i sam je potem wpisuje
def zh(a, b):
    global h
    assert h.count(a) == 1, a; h = h.replace(a, b)
zh('<div class="lof" role="form" aria-label="Logowanie">', '<form class="lof" id="lof" method="post" action="#" aria-label="Logowanie"><input class="lon" type="email" name="username" autocomplete="username" value="protokolocaleni@gmail.com" readonly tabindex="-1" aria-hidden="true">')
zh('<button type="button" class="lok" id="lok">Zaloguj się</button></div>', '<button class="lok" id="lok">Zaloguj się</button></form>')
zh('<input id="loh" type="password"', '<input id="loh" name="password" type="password"')
h = h.replace('</style>', '.kob{width:100%;background:none;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--lin2)}.kof{display:grid;gap:12px;border-radius:18px;background:var(--well);padding:14px}.kof label{display:grid;gap:6px;font-weight:700;font-size:14.5px}.kof input,.kof textarea{width:100%;border:1.5px solid var(--lin2);border-radius:14px;background:var(--fl);color:var(--ink);padding:10px 14px;font:inherit;font-size:17px;font-weight:500;resize:vertical}.kwo{position:relative;display:block}.kof .kwo input{font-size:28px;font-weight:800;min-height:56px;padding-right:48px}.kwo i{position:absolute;right:16px;top:50%;transform:translateY(-50%);font-style:normal;font-size:20px;color:var(--mut)}.kob2{margin:0;color:var(--dn);font-weight:700;font-size:14.5px}.kof .p.nie{background:var(--fl)}.moj{border-radius:16px;background:var(--well);padding:12px 14px}.moj small{display:block;font-weight:700}.moj b{font-size:27px;letter-spacing:-.03em}.moj p{margin:4px 0 0;font-size:15px;overflow-wrap:anywhere}</style>', 1)
h = h.replace('</style>', '.lof{position:relative}.lon{position:absolute;left:0;top:0;width:1px;height:1px;opacity:0;pointer-events:none;border:0;padding:0}.gmp{margin:0 0 18px}.gml{list-style:none;margin:0;padding:0;display:grid;gap:22px;counter-reset:g}.gml li{counter-increment:g;display:grid;gap:8px;padding-left:44px;position:relative}.gml li:before{content:counter(g);position:absolute;left:0;top:-3px;width:30px;height:30px;border-radius:50%;background:var(--well);display:grid;place-items:center;font-weight:700}.gml span{font-size:15px;line-height:1.45}.pbt2{display:grid;place-items:center;min-height:48px;border-radius:99px;font-weight:700;text-decoration:none;border:1.5px solid var(--lin2)}#gmf{display:grid;gap:10px}#gmh{min-height:52px;width:100%;border-radius:16px;border:1.5px solid var(--lin2);background:var(--fl);padding:0 16px;font-size:18px}#gme{margin:0;color:var(--zle,#b3341f);font-weight:600;font-size:15px}.gmo{margin:0 0 16px;font-weight:700}#cof[hidden]{display:none}.sta a.p,.pr a.p{text-decoration:none}.pbt{min-height:48px;border-radius:99px;font-weight:700;border:0;padding:0 18px;background:var(--tx,#111);color:var(--ka,#fff)}.kro{display:grid;gap:8px;margin-top:14px}.kro p{margin:0;font-size:14px}body{padding-top:env(safe-area-inset-top)}#auto a{color:inherit}\n</style>', 1)
h = h.replace('</svg><span>E-maile</span></button>', '</svg><span>E-maile</span></button><button data-w="partnerzy" aria-label="Partnerzy"><svg data-i="ludzie"></svg><u id="lwn" hidden></u><span>Partnerzy</span></button>', 1)
h = re.sub(r'<button data-w="(ruch|maile)".*?</button>', '', h);  # podgląd e-maili nie jest potrzebny, wysyłka działa bez niego
h = h.replace('data-v="maile"', 'data-v="-"').replace(' maile"', '"').replace('"maile ', '"'); h = re.sub(r'data-v="([^"]*)"', lambda m: 'data-v="' + ' '.join(dict.fromkeys('start' if x == 'ruch' else x for x in m[1].split())) + '"', h)
m0 = h.rindex('<section', 0, h.index('id="sl"')); h = h[:m0] + '''<section class="k" data-v="start"><div class="kh"><i class="wel"><svg data-i="portfel"></svg></i><h2>Opłacone zakupy</h2><span id="zkr"></span></div><ul class="pza" id="zkl"></ul></section>
''' + h[m0:]
h, nz = re.subn(r'<button data-d="7">.*?90 dni</button>', '<button data-d="30">30 dni</button><button data-d="all">Od początku</button>', h); assert nz == 1
h = h.replace('</main></div>', '''<section class="k" data-v="partnerzy"><div class="kh"><i class="wel"><svg data-i="moneta"></svg></i><h2>Wnioski o wypłatę</h2><span id="wns"></span></div><div class="pro" id="wnl"></div></section>
<section class="k" data-v="partnerzy"><div class="kh"><i class="wel"><svg data-i="portfel"></svg></i><h2>Razem</h2></div><div class="cele pas" id="pas"></div></section>
<section class="k" data-v="partnerzy"><div class="kh"><i class="wel"><svg data-i="ludzie"></svg></i><h2>Zaproś partnera</h2></div><p class="gmp">Każde zaproszenie ma inny kod. Działa dla jednej osoby i wygasa po 10 minutach. Partner sam ustawia login, hasło i e-mail. Bez kodu nikt nie założy konta.</p><button class="p" id="pnb" type="button">Utwórz zaproszenie</button><div id="pan"></div></section>
<section class="k" data-v="partnerzy"><div class="kh"><i class="wel"><svg data-i="teczka"></svg></i><h2>Lista partnerów</h2></div><div class="pro" id="pal"></div></section></main></div>''', 1)
h = h.replace('</style>', '''#paf{display:grid;gap:12px;max-width:560px}#paf label{display:grid;gap:6px;font-weight:700}#paf input{min-height:52px;width:100%;border-radius:16px;border:1.5px solid var(--lin2);background:var(--fl);padding:0 16px;font-size:17px;font-weight:500}#pne{color:var(--dn);font-weight:700}.pan{margin-top:18px;border-radius:20px;background:var(--fl);box-shadow:inset 0 0 0 1.5px var(--lin2);padding:16px;display:grid;gap:12px}.pan pre{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:var(--well);border-radius:14px;padding:12px 14px;user-select:all;-webkit-user-select:all}.pcz{display:flex;align-items:center;gap:10px;min-height:48px;padding:0 16px;border-radius:14px;box-shadow:inset 0 0 0 1.5px var(--lin2);text-align:left}.pcz span{flex:1;color:var(--mut);font-size:14px}.pcz b{font-size:19px}.pcz u{font-weight:700}.zkd{font-size:clamp(30px,9vw,44px);letter-spacing:.04em;white-space:nowrap;font-variant-numeric:tabular-nums;user-select:all;-webkit-user-select:all}#zkl{list-style:none;margin:0;padding:0}#zkl li{font-size:15px;min-height:48px}.pan [hidden]{display:none}.pma{flex-wrap:wrap;gap:0 20px!important}.pma a{display:inline-flex;align-items:center;min-height:44px;font-weight:700;font-size:13.5px;color:inherit;text-underline-offset:4px}.tlf{display:grid;grid-template-columns:1fr auto;align-items:center;gap:0 12px;text-align:left;background:var(--well);border-radius:16px;padding:12px 16px}.tlf span{font-size:13px;color:var(--mut)}.tlf b{grid-row:2;font-size:24px;letter-spacing:.01em;white-space:nowrap}.tlf u{grid-row:1/3;grid-column:2;font-weight:700}.pas{grid-template-columns:repeat(6,1fr);padding:0;margin:0}.pas small{font-size:13px}.pas b,.pcl b{color:var(--ink)!important;white-space:nowrap}.pcl{padding:0;margin:0}.pcl b{font-size:17px}.pr.wyl{opacity:.62}.pza{display:grid}.pza li{display:flex;align-items:center;gap:10px;font-size:13.5px;border-top:1px solid var(--lin)}.pza span{flex:1}.pza button,.pma button{min-height:44px;font-weight:700;font-size:13.5px;color:var(--mut);text-decoration:underline;text-underline-offset:3px}.pza .zwr span,.pza .zwr b{text-decoration:line-through;color:var(--fai)}.pma{display:flex;gap:20px;margin-top:-8px}.pr .p:disabled{opacity:.45}@media(max-width:820px){.pas{grid-template-columns:1fr 1fr}.dok{gap:0}.dok button{width:clamp(38px,11.6vw,46px)}}\n</style>''', 1)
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
# panel partnera: na stronie mała ramka, wygląd i skrypt w magazynie bazy (zmiany bez publikowania motywu)
PH = R('partner.html'); pc = re.search(r'<style>(.*?)</style>', PH, re.S)[1].strip(); pb = PH[PH.index('</noscript>') + 11:PH.rindex('<script>')].strip(); pj = PH[PH.rindex('<script>') + 8:PH.rindex('</script>')].strip()
pj = '{const c = document.createElement("div"); c.innerHTML = ' + json.dumps(pb, ensure_ascii=False) + '.replaceAll("@M@", window.PP_M || "' + M + '"); document.body.prepend(...c.childNodes);}\n' + pj
W('po-partner.json', R('wynik/po-panel.json').replace('po-panel-', 'po-partner-').replace('/pages/panel', '/pages/partner').replace('Panel Protokół Ocaleni', 'Panel partnera, Protokół Ocaleni').replace('Panel PO', 'Partner PO')); W('po-partner.css', pc); W('po-partner.js', pj)
gl = PH[:PH.index('<style>')] + '<link rel="stylesheet" href="@M@po-partner.css">' + PH[PH.index('</style>') + 8:PH.index('</noscript>') + 11] + '<script src="@M@po-partner.js"></script></body></html>'
W('page.partner.liquid', gl.replace('@M@', M)); W('podglad-partner.html', gl.replace('{% layout none %}', '').replace('@M@', '').replace('<script src', '<script>window.PP_M="./"</script><script src'))
print('ok', len(j), len(css), v)
