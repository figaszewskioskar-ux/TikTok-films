"""Buduje poradnik PDF „Warsztat Grozy” (HTML → PDF przez Chromium). Uruchom: python3 produkt/poradnik/zbuduj.py"""
import json, os, subprocess, html
D = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(D, 'rozbiorka.json')))

CH = [
 ("Format: groza, która mogła się zdarzyć", """
<p>Najlepiej działają historie, o których widz pomyśli: <b>„to mogło być u mnie”</b>. Pukanie w nocy, telefon od obcego, auto, które gaśnie w lesie. Na tym zbudowaliśmy wszystkie serie, a kanał przekroczył w ten sposób 4,7 mln wyświetleń w niecałe dwa miesiące.</p>
<h3>Trzy formaty, które sprawdzają się u nas</h3>
<ul>
<li><b>Legenda</b> (Polskie legendy grozy): „To jest Baba Jaga.”, potem wygląd, prawdziwe wierzenia i zasady, a na końcu jedna noc, w której ktoś łamie zasadę.</li>
<li><b>Seria z bohaterem</b>: jedna bohaterka, jedno miejsce, cliffhanger i kolejny odcinek następnego dnia.</li>
<li><b>Dylemat</b> (Co się stanie, gdy…?): mówisz do widza („ty”), dajesz mu jedną minutę i licznik na górze ekranu.</li>
</ul>
<h3>Zasady, których się trzymamy</h3>
<ul><li>Hak w pierwszych 2 sekundach: jeden przedmiot z bliska albo twarz stwora.</li><li>Nowa informacja co 5–8 sekund, a ujęcie co 2–3 sekundy.</li><li>Bez „Poprzednio…”: każdy odcinek zaczyna się od haka.</li><li>Ostatnie 8–12 sekund to zwrot, który patrzy prosto w widza.</li><li>Porady bezpieczeństwa muszą być prawdziwe (np. 112, paraliż senny, nieznana woda).</li></ul>"""),
 ("Scenariusz w 12 krokach", """
<p>Scenariusz piszemy od razu jako listę scen z czasem i jedną kwestią lektora na scenę. Jedna scena to 2,4–3,6 sekundy, czyli 6–12 słów. Cały film ma 110–150 sekund.</p>
<h3>Kręgosłup historii (legenda)</h3>
<ol><li>Karta „To jest…” z nazwą i poziomem zagrożenia.</li><li>2–4 fakty z wierzeń: gdzie mieszka, jak wygląda, czego chce.</li><li>Wejście bohatera: zwyczajna sytuacja (wakacje, grzyby, wynajęty pokój).</li><li>Ostrzeżenie od starszej osoby: zakaz sprzeczny z intuicją.</li><li>Bohater je ignoruje albo nie ma wyboru.</li><li>Pierwszy znak: dźwięk, światło, głos bliskiej osoby.</li><li>Eskalacja: coś widać coraz bliżej.</li><li>Kulminacja: twarz stwora z bliska.</li><li>Ratunek dzięki zasadzie z wierzeń.</li><li>Ulga: rano, dowód, że to się działo (ślady, przedmiot).</li><li>Zwrot: to jeszcze nie koniec.</li><li>Karta z prawdziwą informacją i „Obserwuj, żeby poznać następną legendę”.</li></ol>
<p class="tip">Szablon do wypełnienia znajdziesz w pliku <b>szablon-scenariusza.md</b> w paczce.</p>"""),
 ("Lektor i głosy postaci", """
<p>Lektor prowadzi całą historię. Używamy ElevenLabs (model v3), bo rozumie znaczniki emocji w nawiasach, np. <code>[storytelling, tense, slow]</code>, <code>[whispering]</code>, <code>[sweet, old woman, creepy]</code>.</p>
<ul><li><b>Narrator:</b> spokojny, męski głos opowiadacza, bez przesadnego „horrorowego” filtra.</li><li><b>Stwór:</b> ten sam głos co bliska osoba (babcia, tata), obniżony filtrem i z pogłosem. To bardziej przeraża niż „potwór”.</li><li><b>Dzieci:</b> głos dorosły z lekkim podwyższeniem.</li></ul>
<h3>Filtry, których używamy (ffmpeg)</h3>
<pre>lektor:  highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08
stwór:   asetrate=48000*0.84,aresample=48000,atempo=1.12,aecho=0.7:0.6:50|110:0.35|0.2</pre>
<h3>Jak oszczędzać kredyty</h3>
<ul><li>Najpierw film bez lektora (szacowane napisy), dopiero po akceptacji nagranie.</li><li>Nowe kwestie dopisuj na końcu listy, wtedy wcześniejsze nagrania zostają.</li><li>Nie zmieniaj tekstu nagranych kwestii, przesunięcie w czasie jest darmowe.</li></ul>"""),
 ("Czas: wszystko pod lektora", """
<p>Oś czasu powstaje z długości nagrań. Każda scena ma czas początku i końca, a skrypt <code>narr.py</code> po nagraniu dopasowuje sceny do mowy: wydłuża je, jeśli kwestia jest dłuższa, i skraca puste pauzy.</p>
<ul><li>Kwestia startuje 0,15 s po cięciu, żeby obraz zdążył „wejść”.</li><li>Po najważniejszym zdaniu zostaw 0,5 s ciszy.</li><li>Straszak (twarz, uderzenie) zawsze na końcu zdania, nie w środku.</li></ul>
<h3>Rozkład filmu na 2 minuty</h3>
<table><tr><th>Czas</th><th>Co widać</th><th>Po co</th></tr><tr><td>0:00–0:02</td><td>Twarz albo przedmiot z bliska, już w ruchu</td><td>Zatrzymuje kciuk</td></tr><tr><td>0:02–0:15</td><td>Kto to jest i czego nie wolno</td><td>Widz zna stawkę</td></tr><tr><td>0:15–0:40</td><td>Zwykłe życie, ostrzeżenie, lekceważenie</td><td>Lubimy bohatera</td></tr><tr><td>0:40–1:20</td><td>Cztery znaki, każdy bliżej</td><td>Napięcie rośnie</td></tr><tr><td>1:20–1:40</td><td>Kulminacja i ucieczka</td><td>Nagroda za czekanie</td></tr><tr><td>1:40–2:00</td><td>Ulga, zwrot, szept do widza</td><td>Komentarz i ponowne obejrzenie</td></tr></table>
<h3>Test ośmiu sekund</h3><p>Zatrzymuj film co 8 sekund i pytaj: „czego dowiedziałem się od poprzedniego zatrzymania?”. Jeśli odpowiedź brzmi „niczego”, wytnij ten fragment albo dodaj informację. Kolejne ładne ujęcie to nie informacja.</p>
<p class="tip">Czas lektora policzysz w Kreatorze, w zakładce Lektor, zanim wydasz pierwszy kredyt.</p>"""),
 ("Postacie i stwory", """
<p>W filmach 2D stawiamy na czystą animację z miękkim cieniowaniem (3D omawia rozdział 13). Postać ma być rozpoznawalna po sylwetce w ułamku sekundy.</p>
<ul><li><b>Bohater:</b> jeden charakterystyczny element (czerwona czapka z pomponem, żółta kurtka), duże oczy, wyraźne brwi, które grają emocję, łzy i rumieńce.</li><li><b>Stwór:</b> jedna przerysowana cecha (haczykowaty nos, żelazne zęby, oko z bielmem), wydłużone proporcje i światło od dołu albo z boku.</li><li><b>Cień na połowie twarzy</b> daje „filmową” głębię za darmo.</li></ul>
<h3>Karta postaci, zanim powstanie obraz</h3><table><tr><th>Pytanie</th><th>Przykład (Strach z pola)</th></tr><tr><td>Jaka to sylwetka?</td><td>Krzyż z żerdzi i szpiczasty kapelusz</td></tr><tr><td>Jeden znak rozpoznawczy?</td><td>Oczy jak żar, zapalają się na końcu</td></tr><tr><td>Czego chce?</td><td>Żebyś policzył go jeszcze raz</td></tr><tr><td>Jaka jest zasada?</td><td>Nie licz strachów po zmroku</td></tr><tr><td>Jak się zbliża?</td><td>Tylko wtedy, gdy nie patrzysz</td></tr></table>
<h3>Mimika bohatera w pięciu krokach</h3><p>Spokój → zdziwienie (brwi w górę) → niepokój (oczy uciekają w bok) → strach (usta otwarte, drżenie) → łzy. Nie zaczynaj od krzyku, bo nie zostanie Ci nic na finał.</p>
<h3>Najczęstsze błędy</h3><ul><li>Potwór w całości już w dziesiątej sekundzie.</li><li>Dwie cechy naraz: rogi, skrzydła i macki. Zostaw jedną.</li><li>Dłoń obok przedmiotu zamiast na nim.</li><li>Postać kopiowana z gry albo filmu. Grozi blokadą, a widz i tak widział oryginał.</li></ul>
<p class="tip">Zbliżenia twarzy w kluczowych momentach robią więcej niż szczegółowe tła. W Kreatorze czeka 30 postaci z legend do narysowania po swojemu.</p>"""),
 ("Dekoracje i światło", """
<p>Każda scena ma rozpoznawalne miejsce i jedno źródło ciepłego światła w zimnej nocy.</p>
<ul><li>Tło budujemy warstwami: niebo, daleki las, mgła, bliski las, ziemia, a na pierwszym planie trawa albo kołdra.</li><li>Statyczne warstwy liczymy raz i trzymamy w pamięci, a ruszają się tylko mgła, ogień, śnieg i oczy.</li><li>Ciemna winieta i czerwona poświata na brzegach przy napięciu.</li></ul>
<h3>Lista przedmiotów, które robią miejsce</h3><table><tr><th>Miejsce</th><th>Co musi tam być</th></tr><tr><td>Dom babci</td><td>meblościanka, zegar, serwetka, obrazek, piec, dywan we wzór, firanka, kwiaty</td></tr><tr><td>Klatka schodowa</td><td>skrzynki, licznik, poręcz, wycieraczki, tablica ogłoszeń, migająca lampa</td></tr><tr><td>Las</td><td>trzy warstwy drzew, mgła, korzenie, paprocie, księżyc, ścieżka</td></tr><tr><td>Ulica zimą</td><td>latarnie z plamą światła, zaspy, ślady, auta pod śniegiem, okna, przewody</td></tr></table>
<h3>Trzy ustawienia światła, które zawsze działają</h3><ol><li><b>Latarka:</b> ciepły punkt blisko bohatera, reszta niebieska. Widz szuka czegoś w ciemności.</li><li><b>Okno za plecami:</b> potwór jest czarną sylwetką, twarz pokazujesz później.</li><li><b>Światło od dołu:</b> tylko w kulminacji. Użyte wcześniej traci siłę.</li></ol>"""),
 ("Zegar, napisy na ekranie i celowniki", """
<ul><li><b>Zegar z flagą</b> w lewym górnym rogu pokazuje godzinę akcji (14:20 → 19:41 → 03:12), więc widz czuje upływ nocy.</li><li><b>Celownik</b> z podpisem („ŻELAZNE ZĘBY”, „ŚLADY”) pokazuje ważny przedmiot.</li><li><b>Podpis mówiącego</b> nad napisami („— BABA JAGA —”), gdy mówi postać.</li></ul>
<h3>Czego nauczyliśmy się po drodze</h3><p>Na początku dawaliśmy na ekran dużo tekstu: paski, tytuły, tabliczki. W nowych filmach zostają napisy na dole, a resztę pokazuje obraz. Zanim dodasz napis, sprawdź:</p><ul><li>Czy da się to <b>pokazać</b>? Godzina może być na budziku w pokoju, a nie w rogu ekranu.</li><li>Czy widz potrzebuje tego teraz? Jeśli nie, usuń.</li><li>Czy napis nie leży pod przyciskami aplikacji? Bezpieczny obszar to y 240–1560 i x do 930 (przy 1080×1920).</li></ul>"""),
 ("Kamera i efekty", """
<ul><li><b>Najazd</b> 1,06–1,15× przez całą scenę, bo statyczny kadr wygląda martwo.</li><li><b>Szarpnięcie i błysk</b> przy każdym straszaku, razem z niskim uderzeniem w dźwięku.</li><li><b>Biegnące ujęcie z oczu bohatera:</b> pnie drzew przelatują na pierwszym planie, kamera podskakuje, widać parę z ust.</li><li><b>Korekcja kolorów na końcu:</b> poświata świateł, kontrast, ziarno, winieta. Licz ją w RGB, inaczej obraz zrobi się fioletowy (sprawdziliśmy).</li></ul>
<h3>Rytm ujęć do skopiowania</h3><pre>szeroki 3 s → twarz 2 s → przedmiot 1,5 s → oczy bohatera 2,5 s → twarz 1,5 s → szeroki 3 s</pre>
<p>Dwa kolejne ujęcia nie mogą mieć tej samej odległości od postaci. Wtedy cięcie wygląda jak błąd.</p>
<h3>Osiem straszaków, których widz nie przewidzi</h3><table><tr><th>Nazwa</th><th>Jak działa</th></tr>{STR}</table>
<p class="tip">Najgorsze miejsce na straszak to koniec narastania muzyki. Wszyscy go tam czekają. Uderz sekundę wcześniej albo dwie później.</p>"""),
 ("Napisy, które trzymają uwagę", """
<ul><li>Fragmenty po 1–3 słowa, kończone na interpunkcji.</li><li>Jedno słowo wyróżnione kolorem: najpierw z listy kluczowych słów (stwór, przedmiot), w innym wypadku najdłuższe.</li><li>Krótkie „wskoczenie” napisu (skala 0,85 → 1), gruby czarny obrys.</li><li>Napisy nad dolnym marginesem, nigdy na twarzy.</li></ul>
<h3>Przed i po</h3><table><tr><th>Słabo</th><th>Dobrze</th></tr><tr><td>W pewnym momencie zacząłem słyszeć jakieś dziwne dźwięki dochodzące z góry.</td><td>O 3:12 coś przesunęło krzesło. Nad nami nikt nie mieszka.</td></tr><tr><td>Bardzo się przestraszyłem i uciekłem do domu najszybciej, jak umiałem.</td><td>Biegłem. Kroki za mną nie biegły.</td></tr><tr><td>To był najstraszniejszy potwór, jakiego widziałem.</td><td>Miał płaszcz taty. Tata spał obok.</td></tr></table>
<p>Godzina, liczba i przedmiot straszą bardziej niż przymiotniki. Po napisaniu tekstu skreśl słowa: bardzo, nagle, dziwny, straszny, jakiś.</p>"""),
 ("Dźwięk grozy i miks", """
<p>Dźwięk robi połowę strachu. Nasz standard warstw:</p>
<ul><li><b>tension</b> przez cały film: wysoki, dysonansowy pisk z „biciem” i niski pomruk, od −20 dB, a przed kulminacją do −6 dB.</li><li><b>drone</b> i <b>heartbeat</b> w scenach napięcia.</li><li><b>hit_low</b> przy każdej zmianie miejsca i ważnym momencie, co 5–10 s.</li><li><b>Zakończenie:</b> riser przez 4 s, potem hit_low i sting dokładnie na zwrocie, a po nich nagła cisza.</li><li>Głośność końcowa −14 LUFS (standard dla telefonów).</li></ul>
<p class="tip">W paczce dostajesz pięć naszych dźwięków wygenerowanych od zera: tension, hit_low, riser, sting i jolt. Możesz ich używać w swoich filmach.</p>"""),
 ("Render i eksport", """
<pre>Format:    1080×1920, 30 fps, H.264 (yuv420p)
Jakość:    CRF 17 albo ok. 5 Mb/s (plik poniżej 100 MB)
Dźwięk:    AAC 256 kb/s, 48 kHz, loudnorm I=-14 TP=-1.5
Długość:   110–150 s (dłuższe filmy trzymają widza dłużej)</pre>
<p>Renderujemy klatka po klatce w przeglądarce bez okna (canvas + Playwright) na 4 równoległych stronach, a potem składamy obraz z dźwiękiem w ffmpeg.</p>
<h3>Trzy prędkości pracy</h3><table><tr><th>Etap</th><th>Polecenie</th><th>Kiedy</th></tr><tr><td>Kadry</td><td><code>node render.js stills 1 5 12</code></td><td>po każdej zmianie w scenie</td></tr><tr><td>Szkic</td><td><code>RS=.5 ./build.sh nazwa</code></td><td>gdy sprawdzasz rytm i dźwięk</td></tr><tr><td>Całość</td><td><code>./build.sh nazwa</code></td><td>raz, po akceptacji</td></tr><tr><td>Poprawka</td><td><code>node render.js czesc 4 12-18.5</code></td><td>gdy zmieniła się jedna scena</td></tr></table>
<h3>Gdy coś nie działa</h3><table><tr><th>Objaw</th><th>Przyczyna i rozwiązanie</th></tr><tr><td>Czarny film 3D</td><td>Przeglądarka bez WebGL. Uruchamiaj przez <code>render.js</code>, on włącza tryb programowy.</td></tr><tr><td>Obraz miga między klatkami</td><td>W scenie jest <code>Math.random()</code>. Zamień na <code>hash(i)</code>.</td></tr><tr><td>Brak dźwięku tła</td><td>Skopiuj pliki z <code>dzwieki</code> do <code>cache/sfx</code>.</td></tr><tr><td>Napisy nie pasują do głosu</td><td>Usuń <code>timeline.js</code> odcinka i zbuduj ponownie.</td></tr><tr><td>Render trwa wieki</td><td>Zacznij od <code>RS=.5</code>, zmniejsz liczbę drzew i płatków śniegu.</td></tr><tr><td>Kolory wyblakłe na telefonie</td><td>Eksportuj w yuv420p, tak jak robi to <code>build.sh</code>.</td></tr></table>"""),
 ("Publikacja: miniaturka, opis, rytm", """
<ul><li><b>Miniaturka:</b> twarz stwora z bliska, nazwa wielkimi literami i jedna zasada („NIE JEDZ NICZEGO W JEJ CHATCE”).</li><li><b>Opis:</b> pierwsze zdanie jako mini-historia z emoji, cytat stwora i wezwanie do obserwowania.</li><li><b>Rytm:</b> nowy film o stałej porze. U nas widzowie są najaktywniejsi ok. 19–20, więc publikujemy około 18:00.</li><li>Na końcu filmu „Obserwuj, żeby poznać następną legendę”.</li></ul>
<h3>Nasze liczby, do porównania</h3><div class="num"><div><b>4,2</b>polubienia na 100 wyświetleń</div><div><b>1,0</b>udostępnienie na 100 wyświetleń</div><div><b>0,09</b>komentarza na 100 wyświetleń</div></div>
<p>Dane z 60 dni jesienią 2026. Wpisz swoje do Kreatora (zakładka Statystyki), a podpowie, co poprawić najpierw.</p>
<h3>Jak czytać statystyki</h3><ul><li><b>Odpadają w 3 sekundy:</b> zmień tylko hak. Reszty filmu jeszcze nikt nie widział.</li><li><b>Odpadają w połowie:</b> zrób test ośmiu sekund z rozdziału 4.</li><li><b>Oglądają, ale nie komentują:</b> zadaj na końcu pytanie, na które da się odpowiedzieć jednym słowem.</li><li><b>Wysyłają znajomym:</b> to Twój temat. Zrób film o podobnym lęku z inną postacią.</li></ul>
<h3>Opis, który możesz skopiować</h3><pre>[POSTAĆ]: legenda, której lepiej nie sprawdzać.
[BOHATER] usłyszał jedno ostrzeżenie: „[ZAKAZ]”. Nie posłuchał.
A Ty byś posłuchał? TAK czy NIE?
#[postac] #legendy #horror #straszne #fyp</pre>"""),
 ("Grafika 3D: postacie, potwór, plan, kamera", """
<p>W katalogu <b>zestaw-3d</b> dostajesz silnik, na którym robimy nowe filmy 3D. Pisze się w nim tak samo jak w 2D: scena to funkcja, która rysuje klatkę dla podanej sekundy. Różnica jest taka, że ustawiasz postacie, światło i kamerę w przestrzeni, w metrach.</p>
<div class="kad">{K3D}</div>
<p style="font-size:9pt;color:#5b6270;margin-top:4px">Kadry z przykładu „Strach z pola”, który jest w paczce.</p>
<h3>Szybki start</h3>
<ol><li>Zainstaluj Node.js 18+, Python 3.10+ z numpy i ffmpeg. W katalogu <code>zestaw-3d</code> uruchom <code>npm i</code> i <code>npx playwright install chromium</code>.</li><li>Kadry testowe: <code>EP=przyklad-3d RS=.5 node render.js stills 1.5 8 20</code> (trafią do <code>przyklad-3d/out/stills</code>; wcześniej raz <code>python3 preview_lines.py przyklad-3d</code>, żeby pojawiły się napisy).</li><li>Cały film: <code>RS=.5 ./build.sh przyklad-3d</code> to szybki szkic, bez <code>RS</code> powstaje pełna jakość.</li><li>Własny odcinek: skopiuj <code>przyklad-3d</code> pod nową nazwą i zmieniaj po kolei bohatera, potwora, plan i ujęcia. Plik <code>scenes.js</code> ma je opisane.</li></ol>
<h3>Klocki, z których budujesz film</h3>
<table><tr><th>Funkcja</th><th>Co robi</th></tr>
<tr><td><code>person3({...})</code></td><td>Postać z mimiką, rękami i chodem. Zmieniasz skórę, włosy, sweter, kurtkę, szalik i skalę (0,15 = dziecko, 0,185 = dorosły).</td></tr>
<tr><td><code>postac.set({...})</code></td><td>Gra aktorska: <code>expr</code> (neutral, shock), <code>tears</code>, <code>walk</code>, <code>arms</code> (down, hold, up, give, run…), <code>turn</code>, <code>look</code>, <code>talk</code>, <code>trem</code>.</td></tr>
<tr><td><code>teren3, dom3, swierk3, latarnia3, auto3</code></td><td>Gotowe dekoracje: śnieżny teren, domy, świerki, latarnia, auto terenowe.</td></tr>
<tr><td><code>sun3, glow3, snow3, ksiezyc3</code></td><td>Światło z cieniami, poświata, padający śnieg, wielki księżyc.</td></tr>
<tr><td><code>jazda(kamera, klucze, t)</code></td><td>Ruch kamery między punktami, z lekkim drżeniem ręki i wstrząsem przy uderzeniu.</td></tr>
<tr><td><code>chwyc3(...)</code></td><td>Dłoń naprawdę zaciska się na przedmiocie, zamiast wisieć obok.</td></tr>
<tr><td><code>G3.render(...)</code></td><td>Gotowa klatka z poświatą, korekcją barw, winietą i ziarnem.</td></tr></table>
<h3>Prawdziwe proporcje (w metrach)</h3>
<p>Nienaturalnie wielki może być tylko potwór. Reszta ma prawdziwe wymiary: dziecko 1,5 · dorosły 1,7–1,9 · drzwi 2,0 × 0,9 · auto 4,4 × 1,8 × 1,5 · łóżko 2,0 × 1,0 i 0,5 wysokości · stół 0,75 · kubek 0,11 · telefon 0,15 · latarnia 3,5–5. Sprawdzisz je poleceniem <code>node g3d/miara.js przyklad-3d 1 5</code>.</p>
<h3>Zasady, które robią różnicę</h3>
<ul><li>Jedno mocne, ciepłe światło w zimnej nocy. Zbyt jasna lampa wypala twarz.</li><li>Potwór dostaje jeden znak rozpoznawczy i pojawia się coraz bliżej, a nie od razu w całości.</li><li>Zmiana ujęcia co 2–3 sekundy, szeroki plan na przemian z twarzą.</li><li>Najpierw szkic z <code>RS=.5</code>, dopiero po poprawkach pełna jakość.</li></ul>
<p class="tip">Silnik 3D korzysta z biblioteki three.js (licencja MIT, plik THREE_LICENSE.txt). Zostaw ten plik w katalogu.</p>"""),
]
CH += [
 ("Od wyświetleń do pieniędzy: jak zarabiamy my", """
<p>Nasz kanał zarobił ponad 10 000 zł. Pieniądze przyszły z dwóch stron: ze współprac i z wyświetleń. Twój wynik może być zupełnie inny, także zerowy. Pokazujemy drogę, a nie obietnicę.</p>
<h3>Co musi być, zanim ktoś zapłaci</h3><ol><li><b>Rozpoznawalna seria.</b> Ten sam początek, ten sam bohater, ta sama kolorystyka. Marka kupuje format, nie pojedynczy film.</li><li><b>Kontakt w opisie profilu.</b> Osobny e-mail do współprac.</li><li><b>Trzy przypięte filmy:</b> najlepszy wynik, najlepsza jakość i jeden, który pokazuje, o czym jest kanał.</li><li><b>Zrzuty statystyk pod ręką:</b> ostatnie 28 i 60 dni, wiek i kraj widzów.</li></ol>
<h3>Źródła, które możesz sprawdzić</h3><ul><li><b>Programy dla twórców</b> na TikToku, YouTube i Facebooku. Warunki i dostępność zmieniają się w zależności od kraju, więc sprawdź je w aplikacji. Zwykle liczą się oryginalne filmy powyżej minuty.</li><li><b>Współprace:</b> gry, książki, escape roomy, filmy, muzyka, wydarzenia.</li><li><b>Własny produkt:</b> to, o co ludzie pytają Cię w komentarzach.</li><li><b>Filmy na zamówienie:</b> legenda o mieście, zamku albo szkole.</li></ul>
<h3>Wiadomość do marki</h3><pre>Dzień dobry, prowadzę kanał [NAZWA] z animowanymi legendami grozy.
W ostatnich 28 dniach: [X] wyświetleń, [Y]% widzów w wieku 18–34.
Mam pomysł na historię, w której [PRODUKT] ratuje bohatera w kluczowej scenie.
Mogę przesłać szkic pierwszych 10 sekund. Czy to ciekawe?
[IMIĘ], [LINK DO NAJLEPSZEGO FILMU]</pre>
<h3>Jak wycenić pierwszą współpracę</h3><p>Policz swój czas, koszt narzędzi, liczbę poprawek i to, jak długo marka może używać filmu. Ustal wszystko na piśmie, zanim zaczniesz. Płatną współpracę zawsze oznacz w filmie i w ustawieniach aplikacji. Od dochodów trzeba się rozliczyć, więc przy pierwszych pieniądzach zapytaj księgową.</p>"""),
 ("Koszty, prawo i spokój", """
<h3>Za co płacisz, a za co nie</h3><table><tr><th>Rzecz</th><th>Koszt</th></tr><tr><td>Ta paczka, silnik 2D i 3D, dźwięki, Kreator</td><td>już masz</td></tr><tr><td>Node.js, Python, ffmpeg, Chromium</td><td>za darmo</td></tr><tr><td>Narzędzie AI do pisania scen</td><td>płatny plan u dostawcy</td></tr><tr><td>Głos lektora</td><td>plan u dostawcy albo za darmo, jeśli nagrasz się telefonem</td></tr></table>
<h3>Pięć sposobów, żeby nie przepalać kredytów</h3><ol><li>Obraz akceptujesz bez lektora.</li><li>Liczysz znaki w Kreatorze przed nagraniem.</li><li>Nowe kwestie dopisujesz na końcu listy.</li><li>Zmieniasz czas, nie tekst. Przesunięcie nic nie kosztuje.</li><li>Dźwięki robisz w Kreatorze, zamiast je generować.</li></ol>
<h3>Zasady, które chronią kanał</h3><ul><li><b>Legendy ludowe</b> są wspólne, ale czyjś rysunek, model albo film już nie. Rysuj własną wersję.</li><li><b>Muzyka:</b> nasze dźwięki, dźwięki z Kreatora albo biblioteka komercyjna aplikacji.</li><li><b>Oznacz treści wygenerowane przez AI.</b> Aplikacje tego wymagają.</li><li><b>Prawdziwe osoby:</b> nie używaj ich twarzy ani głosu bez zgody.</li><li><b>Bez krwi i niebezpiecznych wyzwań.</b> Groza z niedopowiedzenia ma większy zasięg niż brutalność.</li><li><b>Hasła i klucze</b> trzymaj poza projektem. Przed wysłaniem komuś folderu sprawdź, czy ich tam nie ma.</li></ul>
<h3>Plan na 30 dni</h3><table><tr><th>Kiedy</th><th>Co robisz</th></tr>{PLAN}</table>
<h3>Lista kontrolna przed publikacją</h3><ul>{KON}</ul>"""),
]
_d = json.loads(subprocess.run(['node', '-e', "const fs=require('fs');console.log(JSON.stringify(new Function(fs.readFileSync(process.argv[1],'utf8')+';return {S:STRASZAKI,P:PLAN30,K:KONTROLA,POM:POSTACIE.length,PR:PROMPTY}')()))", os.path.join(D, '..', 'kreator', 'dane.js')], capture_output=True, text=True, check=True).stdout)
_w = lambda L: ''.join(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td></tr>' for a, b in L)
CH = [(t, b.replace('{STR}', _w(_d['S'])).replace('{PLAN}', _w(_d['P'])).replace('{KON}', ''.join(f'<li><b>{html.escape(g)}:</b> {html.escape("; ".join(x))}.</li>' for g, x in _d['K']))) for t, b in CH]
CH[12] = (CH[12][0], CH[12][1].replace('{K3D}', ''.join(f'<img src="k3d_{i}.jpg">' for i in range(1, 6))))

def esc(s): return html.escape(s)
toc = ''.join(f'<li><span>{i+1:02d}</span>{t}</li>' for i, (t, _) in enumerate(CH))
chap = ''.join(f'<section class="ch"><div class="no">Rozdział {i+1:02d}</div><h2>{t}</h2>{b}</section>' for i, (t, b) in enumerate(CH))
brk = ''.join(f'<tr><td>{i+1}</td><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>' for i, (a, b, c, d) in enumerate(rows))
imgs = ''.join(f'<img src="o_{t}.jpg">' for t in range(1, 7))
H = f"""<!doctype html><html lang="pl"><head><meta charset="utf-8"><title>Warsztat Grozy</title>
<style>
@page{{size:A4;margin:18mm 16mm}}@page :first{{margin:0}}
body{{margin:0;font-family:Inter,'DejaVu Sans',sans-serif;color:#15171c;font-size:11pt;line-height:1.55}}
h1{{font-size:40pt;line-height:1.02;margin:0;letter-spacing:-.02em}}h2{{font-size:22pt;margin:4px 0 12px;letter-spacing:-.01em}}h3{{font-size:13pt;margin:18px 0 6px}}
.cover{{height:296mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;background:#0d0d10;color:#f2f2f2;margin:0;padding:24mm 18mm;page-break-after:always;overflow:hidden}}
.cover .k{{color:#e5484d;font-weight:700;letter-spacing:.14em;font-size:10pt;text-transform:uppercase}}.cover p{{color:#b9bcc4;font-size:13pt;max-width:140mm}}
.strip{{display:grid;grid-template-columns:repeat(6,1fr);gap:4px}}.strip img{{width:100%;border-radius:6px}}
.toc{{page-break-after:always}}.toc ol{{list-style:none;padding:0}}.toc li{{display:flex;gap:14px;padding:3px 0;border-bottom:1px solid #e6e8ec;font-size:10.5pt}}.toc li span{{color:#e5484d;font-weight:700;width:28px}}
.ch{{page-break-before:always}}.no{{color:#e5484d;font-weight:700;letter-spacing:.12em;font-size:9pt;text-transform:uppercase}}
pre,code{{font-family:'DejaVu Sans Mono',monospace;font-size:9pt}}pre{{background:#f4f5f7;border-radius:8px;padding:10px 12px;white-space:pre-wrap}}
.kad{{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin:12px 0 0}}.kad img{{width:100%;border-radius:8px;display:block}}
.tip{{background:#fff4e5;border-left:4px solid #f39c12;padding:8px 12px;border-radius:6px}}
table{{width:100%;border-collapse:collapse;font-size:8.5pt}}td,th{{border-bottom:1px solid #e6e8ec;padding:5px 6px;text-align:left;vertical-align:top}}th{{background:#f4f5f7}}
.num{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}}.num div{{background:#f4f5f7;border-radius:8px;padding:10px}}.num b{{display:block;font-size:18pt}}
</style></head><body>
<div class="cover"><div><div class="k">Protokół Ocaleni · poradnik</div><h1 style="margin-top:14px">Warsztat Grozy</h1><p style="margin-top:14px">Jak robimy animowane historie grozy na TikToka: od haka w pierwszej sekundzie do gotowego filmu 1080×1920 z lektorem i dźwiękiem grozy.</p></div><div class="strip">{imgs}</div><p style="font-size:10pt">Wersja 2.0 z grafiką 3D · 2026 · Wszystkie kadry pochodzą z naszych filmów.</p></div>
<div class="toc"><h2>Spis treści</h2><ol>{toc}<li><span>+</span>Rozbiórka odcinka „Baba Jaga” ujęcie po ujęciu</li><li><span>+</span>Prompty do Claude Code</li></ol>
<h3>Co jest w paczce</h3><ul><li>Ten poradnik (PDF)</li><li>Szablony scenariusza: legenda i dylemat (Markdown)</li><li>5 dźwięków grozy wygenerowanych od zera (WAV)</li><li>Zestaw startowy: nasz silnik animacji, skrypty renderu i dźwięku, przykładowy odcinek „Baba Jaga”</li><li>Zestaw 3D: silnik 3D, postacie, dekoracje, światło i przykład „Strach z pola”</li><li>Kreator Grozy: plan filmu, lektor, dźwięki, miniatura i statystyki (otwierasz w przeglądarce)</li><li>ZACZNIJ_TUTAJ, ZASADY_DLA_AI i biblioteka 20 poleceń</li></ul>
<p class="tip">Potrzebujesz własnego konta ElevenLabs (lektor) i Claude z Claude Code. Nie są w cenie.</p></div>
{chap}
<section class="ch"><div class="no">Dodatek A</div><h2>Rozbiórka odcinka „Baba Jaga”</h2>
<div class="num"><div><b>148,5 s</b>długość</div><div><b>4 455</b>klatek</div><div><b>36</b>ujęć</div><div><b>35</b>kwestii lektora i postaci</div><div><b>109</b>fragmentów napisów</div><div><b>41</b>zdarzeń dźwiękowych + 6 pętli</div></div>
<table><tr><th>#</th><th>Scena</th><th>Czas</th><th>Kto mówi</th><th>Tekst</th></tr>{brk}</table></section>
<section class="ch"><div class="no">Dodatek B</div><h2>Prompty do Claude Code</h2>
<p>Tak prosimy Claude Code o kolejne etapy. Wklej, zmieniając nazwy na swoje.</p>
<pre>1. Napisz scenariusz legendy o [STWÓR] według kręgosłupa z rozdziału 2: 34–38 scen po 2,4–3,6 s, jedna kwestia lektora na scenę, znaczniki emocji ElevenLabs v3, zakończenie ze zwrotem w ostatnich 10 s.</pre>
<pre>2. W katalogu [NAZWA] przygotuj scenes.js i config.py na wzór katalogu odcinek-przyklad. Najpierw postać [STWÓR] w zbliżeniu (funkcja jak jagaFace) i pokaż mi kadr testowy.</pre>
<pre>3. Zrób podgląd bez lektora (PREVIEW_NO_VOICE = True), wyrenderuj i pokaż arkusz kadrów co 3 s. Sprawdź ciągłość miejsca, czy napisy nie zasłaniają twarzy i zgodność tekstu z obrazem.</pre>
<pre>4. Nagraj lektora (PREVIEW_NO_VOICE = False), zbuduj film, nałóż korekcję kolorów w RGB i zrób miniaturkę z twarzą stwora oraz opis z hasztagami.</pre>
<pre>5. (3D) W katalogu zestaw-3d skopiuj przyklad-3d jako [NAZWA]. Zaprojektuj w scenes.js potwora [STWÓR] z jednym znakiem rozpoznawczym, wzoruj budowę na strach3(). Wymiary w metrach. Pokaż mi potwora z bliska i obok bohatera (RS=.5).</pre>
<pre>6. (3D) Zbuduj plan [MIEJSCE] i ujęcia według scenariusza: kamera przez jazda(), zmiana co 2–3 s, jedno ciepłe światło. Zrób kadry testowe co 2 s i sam popraw to, co wygląda najgorzej, zanim mi je pokażesz.</pre>
<p style="margin-top:24px;color:#5b6270;font-size:9pt">Zastrzeżenie: poradnik uczy tworzenia filmów. Nie gwarantuje wyświetleń, obserwujących ani zarobków. Wyniki zależą od Twojej pracy, treści i zasad platform. Nie jesteśmy powiązani z TikTokiem, ElevenLabs ani Anthropic.</p></section>
</body></html>"""
open(os.path.join(D, 'poradnik.html'), 'w').write(H)
js = f"""const {{ chromium }} = require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{D}/poradnik.html');await p.waitForTimeout(800);await p.pdf({{path:'{D}/Warsztat_Grozy_poradnik.pdf',format:'A4',printBackground:true}});await b.close();}})();"""
open(os.path.join(D, '_pdf.js'), 'w').write(js)
subprocess.run(['node', os.path.join(D, '_pdf.js')], check=True); os.remove(os.path.join(D, '_pdf.js'))
print('PDF gotowy')
