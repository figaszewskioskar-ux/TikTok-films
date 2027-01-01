# BLOK 94 – zasady projektu

## Długość odcinków
- **Każdy film (odcinki i specjale) ma mieć minimum 1:40 — ani sekundy mniej.** Cel: ok. 1:55–2:00.
  `film/narr.py` domyślnie wydłuża oś czasu do 118 s (`TARGET`), rozciągając sceny i pauzy, bez nowych nagrań lektora.
  Jeśli narracji jest za mało, dopisz więcej scen lub kwestii w `SEG`, zamiast zostawiać krótszy film.
- **Gotowych filmów nie przerabiamy i nie renderujemy ponownie**, chyba że użytkownik wyraźnie o to poprosi.
  W ich `config.py` jest `TARGET = None`, żeby zostały w długości, w jakiej powstały.

## Styl serii
- Realistyczny, nocny strach, bez humoru w stylu skeczu. Lektor (głos Victor, ElevenLabs) opowiada całą historię.
- Każda część: hak z czerwoną tablicą „NIE …!”, 2 błędy (karty BŁĄD 1/2), 1 zasada bezpieczeństwa (karta ZASADA), niespodziewany cliffhanger i napis „ODC. N ↓”.
- **Zakończenie zawsze przerażające:** ostatnie 8–12 s to straszny zwrot akcji (coś/ktoś się pojawia, szept, światło gaśnie), który zostawia widza z pytaniem i chęcią obejrzenia kolejnego odcinka.
  Pod zakończeniem zawsze **przerażający dźwięk w tle**: narastający niski dron/szum, bicie serca, a na sam koniec mocne uderzenie (stinger) lub nagła cisza po nim.
- Porady bezpieczeństwa muszą być prawdziwe.

## Produkcja
- Nowa część: katalog `film/odcN/` z `scenes.js` i `config.py`, potem `./build.sh odcN`. Gotowy plik kopiujemy do `wideo/`.
- Głosy i efekty: ElevenLabs (klucz w środowisku „Default”). Sklep Shopify: środowisko „TikTok-films sklep”.

## Reżyseria i jakość (uwagi użytkownika)
- **Miejsce akcji pokazujemy wprost.** Jeśli coś dzieje się na klatce schodowej, pokazujemy widok z klatki (korytarz, schody, drzwi z zewnątrz).
  Nie skracamy tego ujęciem uchylonych drzwi, po którym postacie są nagle w mieszkaniu Oli. Każde przejście między miejscami musi być widoczne lub jasno opisane.
- **Szczegóły przed oddaniem.** Przed wysłaniem filmu sprawdzić klatki co 2–3 s (arkusz kadrów):
  ciągłość miejsca i pozycji postaci między scenami, napisy niezasłaniające twarzy i rekwizytów,
  rekwizyty w rękach i przy postaciach (klamki, łańcuch, wieszak nie nachodzą na głowy), zgodność tekstu lektora z obrazem,
  numer odcinka w napisie u góry, poprawne nazwy i godziny. Dopiero potem wysyłać.

## Wzorzec jakości animacji (na podstawie filmów @nierobcietego — wzorujemy się poziomem, niczego nie kopiujemy)
- **Tła pełne detali:** każda scena ma rozpoznawalne miejsce z wieloma przedmiotami (meblościanka, dywan we wzór, kafelki,
  lampa z kloszem, zegar, obrazki, rośliny, kaloryfer). Na zewnątrz: kamienice z cegły, oświetlone okna, latarnie, drzewa, śnieg, samochody.
- **Światło jako nastrój:** ciepłe plamy światła pod lampami, chłodna noc dookoła, latarnie i okna rzucają poświatę.
- **Postacie z charakterem:** różne fryzury, czapki, szaliki, wzory na swetrach, zamki i guziki kurtek; mocna mimika
  (szeroki, niepokojący uśmiech u „miłego” obcego, łzy, strach). Tłum to też różne postacie, nie identyczne kształty.
- **Drobne animacje życia:** para z ust na mrozie, padający śnieg, migające światło, fale dźwięku przy mówiącej postaci,
  kołysanie, mruganie.
- **Kadrowanie:** zbliżenia na twarze w kluczowych momentach, dzielony ekran (dwa miejsca naraz), ciemna winieta jak przez okno.
- **Każdy przedmiot z fabuły pokazany wyraźnie** (zegar z godziną, ślady butów, telefon, klucze).

## Oszczędzanie kredytów ElevenLabs
- **Kolejność pracy: najpierw film bez lektora (sam obraz + efekty) do akceptacji użytkownika. Lektor i głosy nagrywamy dopiero po jego akceptacji.**
- Nowe kwestie dopisuj **na końcu listy `SEG`** (kolejność w liście nie zmienia czasu sceny). Wstawienie w środek przesuwa numery plików i wymusza ponowne nagranie wszystkich dalszych kwestii.
- Nie zmieniaj tekstu nagranych kwestii, jeśli nie trzeba: każda zmiana to nowe nagranie. Przesunięcie czasu (`a`) jest darmowe.
- Rozpoznawanie mowy (sprawdzanie) tylko dla nowych nagrań i raz na gotowy film, nie wielokrotnie.
- Efekty dźwiękowe najpierw z biblioteki `film/cache/sfx` lub generowane lokalnie; ElevenLabs tylko gdy brak odpowiednika.
- Przed większym nagraniem sprawdź stan kredytów i podaj szacunek użytkownikowi.

## Dźwięk grozy (standard, wzorowany charakterem na @nierobcietego — własne dźwięki, nic nie kopiujemy)
- Przez cały film pętla `tension` (cache/sfx/tension.wav): wysoki dysonansowy pisk ok. 740–770 Hz z „biciem”, głęboki pomruk 40–80 Hz, szum wiatru.
  Poziom ok. −20…−15 dB, narasta w drugiej połowie, przed kulminacją −9…−6 dB, po uderzeniu cisza.
- Do tego `drone`, `heartbeat` w scenach napięcia, `roomtone` jako tło.
- Mocne niskie uderzenia `hit_low` przy każdej zmianie sceny i ważnym momencie (co ok. 5–10 s), głośniej przy kartach BŁĄD i zwrotach.
- Zakończenie: `riser` (4 s narastania) → `hit_low` + `sting` (dysonansowy akord) dokładnie na zwrocie → nagła cisza.
- Pliki generowane lokalnie (bez kredytów ElevenLabs), skrypt: patrz historia commitów „własny zestaw dźwięków grozy”.

## Wzór wirala (BLOK 94 odc. 2, 580+ tys.)
- **Bez przypomnień z poprzedniego odcinka** (żadnych scen „Poprzednio…”). Każda część zaczyna się od haka i od razu jest kontynuacją historii.
- **Historia, która mogła się przydarzyć każdemu.** Zwykła, codzienna sytuacja (pukanie w nocy, telefon od obcego, ktoś idzie za tobą),
  a nie wymyślona intryga typu „przynieś klucz, masz przyjść”. Widz ma pomyśleć: „to mogło być u mnie”.
- Każdy nowy film budujemy według `film/WZOR_WIRALA.md`: hak z jednym przedmiotem z bliska i zakazem sprzecznym z intuicją, bez „Poprzednio” na starcie,
  jedna bohaterka i jedno miejsce, ujęcia z oczu bohaterki, nowa informacja co 5–8 s, zakończenie patrzy prosto w widza.

## NOWY FORMAT „CO SIĘ STANIE, GDY…?” (od 21.11.2026 – obowiązuje w nowych filmach z Kubą)
- Pełny opis, postacie i wszystkie serie: `film/PROJEKT_KUBA_I_FORMAT.md`. Wzór: `film/csg2` (plik `wideo/CO_SIE_STANIE_GDY/Prad_gasnie_o_3_v2.mp4`).
- **W tym formacie nie stosujemy starego schematu:** bez tablicy „NIE …!”, bez kart BŁĄD/ZASADA, bez pytania A/B/C, bez napisów słowo po słowie.
- Otwarcie:
  1. twarz złoczyńcy z bliska + „Co zrobisz, gdy…?”,
  2. „Proste.”,
  3. czerwony licznik „1:00 – masz jedną minutę”,
  4. „Jest trzecia w nocy” i ciemny blok z jednym oknem.
- Środek: czysty thriller, ujęcia co ok. 2 s. U góry zegar i licznik „ZOSTAŁO” jak czerwony wyświetlacz, a na ważnych przedmiotach czerwone celowniki.
- Koniec: zwrot, szept złoczyńcy, ciemność, „OBSERWUJ, ŻEBY ZOBACZYĆ CZĘŚĆ 2”.
- Lektor: Ksawery (`bX8ZXtFbQtanSpI1KPZ1`), mroczny, krótkie zdania do widza. Postacie w stylu „toon” (`toon()` w `film/csg2/scenes.js`).
- Wzorujemy się formą i poziomem filmów „What happens when…”. Historia, postacie i teksty są zawsze własne – nie kopiujemy ani nie tłumaczymy cudzych filmów 1:1.

## Pytanie-zagadka na końcu (starsze serie; nie dotyczy formatu „CO SIĘ STANIE, GDY…?”)
- **Każdy film kończy się niepokojącą zagadką do komentarzy, nie prostym quizem.** Po strasznym zwrocie karta „KTO TO JEST?” (albo „CO DALEJ?”):
  jedno pytanie o tajemnicę, która zostaje otwarta (kto stoi za drzwiami, kto ma telefon, kto był w mieszkaniu), i trzy podejrzenia A/B/C,
  każde wiarygodne i wskazujące na kogoś z obsady (np. kolega z klasy, sąsiad, obcy z poprzednich części). Pod spodem „👇 Typuj w komentarzu: A, B czy C”
  i „Odpowiedź w odcinku N…”. Lektor szeptem czyta pytanie i podejrzenia, a na koniec „Typuj w komentarzu. Odpowiedź… w odcinku N.”
- Cel: zaniepokoić i zaciekawić tak, żeby widz czekał na kolejną część i kłócił się w komentarzach. Funkcja `dilemma(...)` w `film/klasa3/scenes.js`.

## Schemat haka (od 22.11.2026, wzorowany formą na @creepydillemas)
- Każdy nowy film budujemy według `film/WZOR_HOOK.md`: klatka 0 = zagrożenie w trakcie i twarz złoczyńcy, zdanie do „ty”, licznik pomocy („policja jest 25 minut stąd”), ograniczenie („drzwi wytrzymają ostatnie pięć”), godzina 3:01, rytm jednosłowowy, karty ZASADA N (prawdziwe porady), HUD z zegarem i licznikiem w dół, zwrot logiczny z czerwonym kółkiem, a na koniec złoczyńca uśmiecha się w kamerę.

## LEGENDY GROZY zawsze o postaciach (uwagi użytkownika, 23.12.2026)
- **Każdy odcinek LEGEND GROZY jest o konkretnej strasznej postaci** (jak El Silbón, Momo, La Llorona, Melon Heads, Banshee): rozpoznawalny wygląd, imię/nazwa, jeden znak rozpoznawczy (dźwięk, przedmiot, pytanie) i prosta zasada/zakaz.
- Nie robimy w tej serii samych sytuacji ani gier bez postaci (np. „gra w windę”, „głosówka od mamy”). Propozycje tematów (też od agenta `trendy`) zawsze jako lista postaci.
- Mogą być polskie i zagraniczne (folklor, miejskie legendy) – postać ma być własnego projektu, bez kopiowania cudzych postaci z gier/filmów.

## Polskie legendy grozy (uwagi użytkownika, 22.11.2026)
- Wzorem jest odcinek BEBOK: na start karta postaci („TO JEST… NAZWA”, portret w ramce, POZIOM ZAGROŻENIA, gdzie mieszka / czego nie znosi), potem historia.
- **Bez kart ZASADA** w legendach (w Beboku ich nie było).
- **Wybieramy straszydła, którymi rodzice i dziadkowie naprawdę straszyli dzieci** (żeby wracały przed zmrokiem, nie szły nad wodę, w zboże, nie gwizdały, spały w nocy): Bebok, Baba Jaga, Dziad z workiem, Czarna Wołga, Mamuna, Południca, Licho, Skarbnik.
- **Historia jak przestroga od rodziców/dziadków:** „Nie rób X, bo przyjdzie Y” (np. „wracaj przed zmrokiem, bo bebok cię weźmie”, „nie gwiżdż pod ziemią, bo Skarbnik cię zabierze”). W filmie pokazujemy, jak dziadek/mama to mówi, a bohater łamie zakaz.

## Schemat miniaturek LEGENDY GROZY (uwagi użytkownika, 29.11.2026)
- Każda miniaturka legendy w tym samym stylu (wzór: Momo, Klaun z Koszalina, Zielona noc, Pan Bez Twarzy):
  1. u góry żółta pigułka **„POLSKIE LEGENDY GROZY”** (czarny tekst),
  2. pod nią **czerwona, lekko przechylona tablica z nazwą legendy** (biały gruby tekst, cień),
  3. **Kuba z bliska** z przodu po lewej: duża głowa, przerażony, ze łzami (`toonHead` z `expr:'shock', tears:true`), w ubraniu z odcinka,
  4. **potwór/złoczyńca duży tuż obok lub nad Kubą**, z twarzą dobrze widoczną, w tle scenografia z odcinka, ciemno z poświatą,
  5. **biały dymek z czerwonym tekstem** – krótka kwestia potwora („NIE MRUGAJ…”, „ZAGRAMY W GRĘ?”).
- Rysujemy silnikiem filmu (te same postacie co w odcinku), nie wycinamy klatek z napisami.
- **Strefy TikToka:** wszystko ważne w kadrze siatki profilu 3:4 (y 240–1680 przy 1080×1920), nic pod przyciskami po prawej (x > 930, y 700–1650) i nad opisem na dole (y > 1560). Dymek nie zasłania twarzy.
- Pliki: `film/miniatury/render.js` (uruchomienie: `node film/miniatury/render.js legN wyjscie.jpg "$(cat wzor.js)"`), wzory `film/miniatury/wzor_*.js`. Gotowa miniaturka: `wideo/LEGENDY/MINIATURKA_<NAZWA>.jpg`.

## Schemat scenariusza LEGENDY GROZY – początek i koniec zawsze takie same (uwagi użytkownika, 29.11.2026)
- **Początek (scena `karta`, ok. 4 s):** karta postaci jak w Beboku / Panu Bez Twarzy – „TO JEST…”, nazwa legendy dużymi literami,
  podpis (np. „legenda z lasu”), portret potwora w złotej ramce, **POZIOM ZAGROŻENIA** (czerwone kreski), krótkie „POJAWIA SIĘ:” / „ZBLIŻA SIĘ:” (albo „GDZIE MIESZKA / CZEGO NIE ZNOSI”).
  Lektor: „To jest <nazwa>.”, potem 1–2 zdania „Mówi się, że…” i od razu przestroga dziadka/mamy („Nie rób X, bo…”), bohater ją lekceważy.
- **Koniec (ostatnie ok. 13 s), zawsze w tej kolejności:**
  1. `ciemnosc` – czarny ekran z błyskiem po strasznym zwrocie (cisza po uderzeniu),
  2. `epilog` – ramka ze złotą obwódką: „Mówi się, że…” + 3–4 linijki o tym, że potwór wciąż czeka (lektor czyta),
  3. `end` – potwór z bliska wyłania się z ciemności, lektor szepcze ostatnią krótką kwestię (np. „Nie mrugaj.”),
     potem napis „OBSERWUJ, / ŻEBY POZNAĆ / NASTĘPNĄ LEGENDĘ” (żółty + biały).
- Wzór w kodzie: `film/leg22/scenes.js` (sceny `karta` → `kartaBT`, `ciemnosc`, `epilog`, `end`).

## Głosy lektora na każdym koncie (uwagi użytkownika, 03.12.2026)
- Ten sam schemat głosów i ustawień na każdym koncie ElevenLabs: `film/GLOSY_LEKTORA.md` (voice_id, model, filtry, tempo).
- Po zmianie konta: klucz w ustawieniach środowiska „Default” → Network secrets → `api.elevenlabs.io`, potem `python3 film/glosy_konto.py` (sprawdza konto i dodaje brakujące głosy).
- Lektora nagrywamy tylko na koncie wskazanym przez użytkownika – przed nagraniem sprawdź `user_id`/plan i podaj je użytkownikowi.

## Jakość, opis i promocja w każdym filmie (uwagi użytkownika, 23.12.2026)
- **Jakość „tip-top”:** każdy nowy film dostaje pełne wykończenie kinowe – poświata (bloom) świateł i oczu, korekcja barw, ziarno, winieta, promienie światła, rozmyty pierwszy plan (bokeh, płatki śniegu), szron/para na szybach, drobne drgania kamery. Wzór: `kino()` w `film/leg45/scenes.js`.
- **Opis: maksymalnie 5 hasztagów**, tylko najważniejsze (np. `#nazwa #legendygrozy #horror #straszne #fyp`). **Tytuł zostaje w dotychczasowym formacie.**
- **Promocja Warsztatu Grozy w każdym filmie:** (1) pasek „Chcesz takie filmy? BIO” (`bioPlug`), (2) strona na ekranie w scenerii (`siteScreen` na telewizorze/telefonie/laptopie), (3) na końcu w scenie `end` pod „OBSERWUJ…” linijka „🎬 Ten film powstał w Warsztacie Grozy · link w bio”.
- Miniaturka zawsze bardzo dopracowana (schemat niżej) i sprawdzona w podglądzie przed wysłaniem.
- **Publikacja wg statystyk (23.12.2026, `wideo/ANALIZA_STATYSTYK_2026-12-23.md`):** godzina 18:00–18:30 (szczyt widzów 19–20), w święta ok. 14–16; 1 film dziennie o stałej porze.
  W opisie i przypiętym komentarzu proste pytanie TAK/NIE (komentarze to nasz najsłabszy wskaźnik) i zachęta do wysłania znajomemu. Widownia: 64% kobiety, 71% w wieku 18–34 – historie rodzinne/domowe działają najlepiej.
- **Zasady TikToka przy promocji:** filmy i story z promocją Warsztatu publikujemy z „Ujawnienie treści → Twoja marka”. Na trwałych elementach (okładki wyróżnień, bio, przypięte) nie dajemy cen ani zniżek z datą – tylko nazwę i motyw. Ceny tylko prawdziwe i zgodne ze sklepem.
- **Bez efektu „za szybą”:** potwora i ważne momenty pokazujemy wprost, ładnie i wyraźnie (na dworze, w pokoju, z bliska) – nie przez okno z ramą, szronem czy zaparowaną szybą. Dotyczy też miniaturek. Krótkie „oczy w ciemnym oknie” najwyżej jako zapowiedź, kulminacja zawsze bezpośrednio.

## Wtrącenie „Chcesz takie filmy? BIO” i strona w scenerii (uwagi użytkownika, 05.12.2026)
- Każdy nowy film ma w środku szybkie wtrącenie: mały żółty pasek u góry „🎬 Chcesz takie filmy? BIO ↑” (ok. 1,8 s, wjazd z whoosh). **Nie zatrzymuje akcji** – historia i lektor lecą dalej.
- Na razie **bez lektora** (sama ikonka/pasek). Kwestia lektora tylko, gdy użytkownik o nią poprosi.
- Robi to silnik (`bioPlug` w `film/engine.js`) automatycznie w ok. 45% filmu. `EP.bioAt` = czas w starej osi, `EP.bioY` = wysokość, `EP.bio = false` wyłącza (np. reklamy sklepu).
- **Przemycaj naszą stronę w scenerii:** gdy w scenie jest telefon, laptop albo telewizor, na ekranie pokaż `siteScreen(c, x, y, w, h)` z `film/lib.js` (protokolocaleni.online, Warsztat Grozy, przycisk KUP; bez ceny, bo film zostaje na profilu na stałe, a cena w sklepie się zmienia). Subtelnie, nie zamiast fabuły.
- Przy sprawdzaniu kadrów upewnij się, że pasek nie zasłania twarzy, napisów ani ważnego rekwizytu.

## Bez dymków nad postaciami (uwagi użytkownika, 09.12.2026)
- W filmach **nie dajemy dymków z tekstem nad postaciami** (`bubbles: [sayAt(...)]`). Kwestie postaci słychać w lektorze i widać w napisach na dole.
- Wyjątek: miniaturki (biały dymek z czerwonym tekstem zostaje wg schematu miniaturek).

## Agenci (uwagi użytkownika, 18.12.2026)
- W `.claude/agents/`: `trendy` (nowe pomysły → `film/POMYSLY.md`), `jakosc` (kontrola gotowego filmu), `miniatury`, `opisy` (→ `wideo/LEGENDY/0_OPISY.txt`), `publikacja` (paczka do wrzucenia; sam nie publikuje – brak dostępu do TikToka/YouTube).
- Kolejność po renderze: jakosc → miniatury → opisy → publikacja.
- `wyjazdy` – okazje last minute / all inclusive / tanie loty (skrypt `wyjazdy/loty_ryanair.py`, wynik → `wyjazdy/OFERTY_<data>.md`).

## Filmy 3D, proporcje i mniej tekstu (uwagi użytkownika, 23–24.12.2026)
- **Tekst tylko na dole** (napisy lektora). Żadnych pasków, tytułów ani tabliczek u góry; jedyny wyjątek to krótki żółty pasek `bioPlug` (ok. 1,8 s). Pokazujemy obrazem, nie piszemy.
- **Dużo miejsc i ujęć:** co najmniej 8–10 różnych miejsc akcji, zmiana ujęcia co ok. 2–3 s. Jedna sceneria na cały film = nuda.
- **Historia:** potwór poluje osobiście na Kubę i zbliża się etapami, co 5–8 s nowa informacja, na końcu zwrot, który widz może sam sprawdzić (np. ten sam wzór na zdjęciu).
- **Grafika 3D:** moduł `film/g3d` (three.js, `film/leg45b` jako wzór). Duże niebo, jedno mocne światło w scenie, wielka skala potwora, futro, wełna, śnieg. Poziomem wzorujemy się na @nullnuclearbr i @dreadarchives1, ale historia, postacie i wygląd są zawsze własne.
- **Prawdziwe proporcje (człowiek, auto i każdy przedmiot):** wszystko budujemy w metrach i sprawdzamy `film/g3d/miara.js` przed renderem.
  Kuba 1,50 m (w czapce 1,65) · dorosły 1,70–1,90 · drzwi 2,0 × 0,9 · auto osobowe 4,2–4,6 × 1,8 × 1,5 (terenowe wys. 2,0–2,1) · piętro domu 2,6–3,0 · latarnia 3,5–5 ·
  łóżko 2,0 × 0,9–1,3, wys. 0,5 · stół 0,75 · krzesło 0,45 · lada 1,0 · laptop 0,35–0,45 · telefon 0,15 · kubek 0,10–0,12 · budzik 0,15–0,20 · plecak 0,45 · skarpetka 0,30–0,45 · czapka 0,5 (duże głowy w naszym stylu) · okno 1,3–1,7.
  Nienaturalnie wielki może być tylko potwór.
- **Dźwięki zwierząt i potworów mają brzmieć prawdziwie:** bazą jest nagranie prawdziwego zwierzęcia (proste polecenie do ElevenLabs, np. „Cat purring”, „Tiger roar”), najwyżej lekko obniżone. Bez domieszki basu i innych głosów, bo wtedy kot brzmi jak silnik albo krowa.
  Gdy potwór wydaje dźwięk, tło (`tension`, `drone`, `wind`) schodzi do ok. −36…−42 dB, żeby było go słychać też na telefonie.
- **Nie obiecujemy zarobków:** w reklamach Warsztatu nie mówimy, że wyświetlenia albo zarobki są gwarantowane. Pokazujemy prawdziwe wyniki kanału.

## Marka (uwagi użytkownika, 24.12.2026)
- Kanał to **Protokół Ocaleni** (@protokolocaleni), seria **Polskie Legendy Grozy**. **BLOK 94 już nie istnieje** – nie pokazujemy go ani nie wspominamy w nowych filmach, reklamach i opisach.
- Profilowe: dwoje przekrwionych oczu z czerwonymi tęczówkami na czarnym tle (`film/reklama3d/img/avatar.png`). W nowych materiałach używamy tylko tego i aktualnych grafik 3D.
- Liczby kanału na 24.12.2026 (od użytkownika): 4,7 mln łącznych wyświetleń, 10,9 tys. obserwujących, 179,3 tys. polubień.
- „Film o Warsztacie Grozy” = animacja reklamowa zachęcająca do zakupu: pokazuje, że filmy powstają z pomocą AI (na laptopie albo z telefonu) i co kupujący dostaje. To nie jest fabuła.

## Stały wstęp i zakończenie filmów 3D (uwagi użytkownika, 24.12.2026)
- **Wstęp zawsze taki sam jak w Jólakötturinn (`karta` w `film/leg45b/scenes.js`):** ciemna galeria ze złotymi ramami, kamera skacze po portretach potworów z poprzednich filmów (co ok. 0,46 s, z uderzeniem), lektor „Te potwory już znasz. A to… jest <nazwa>.”, zatrzymanie na ostatniej ramie, nowy potwór budzi się i **wychodzi z ramy**. Portrety starych potworów można zmieniać.
- **Zakończenie zawsze podobne:** `ciemnosc` → `epilog` (ta sama galeria, rama nowego potwora jest pusta, światło miga i gaśnie, „Mówi się, że…”) → `end` (twarz nowego potwora wyłania się z ciemności, szept do widza, skok, potem „OBSERWUJ, ŻEBY POZNAĆ NASTĘPNĄ LEGENDĘ” i linijka o Warsztacie Grozy).

## Sposób pracy przy KAŻDYM zadaniu (prompt użytkownika, 25.12.2026 – stosować zawsze)
> Get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and fix whatever looks worst. If it's interactive, play with it like I would.
>
> When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.

- W praktyce: (1) szybko działająca całość, (2) kadry w dużym powiększeniu i poprawa najsłabszych miejsc, (3) „gotowe” = dopiero pierwszy szkic,
  (4) świeży subagent ocenia jak wybredny ekspert (użytkownik wyraźnie na to pozwala – jeden krytyk na zadanie), (5) kolejna pełna runda poprawek,
  (6) w odpowiedzi krótko: co nadal jest słabe i czego nie dało się sprawdzić.

## Promocja strony w KAŻDYM filmie (uwagi użytkownika, 25.12.2026 – obowiązkowe)
- **PRIORYTET: sprzedaż Warsztatu Grozy na protokolocaleni.online to główne źródło zarobku** (pierwsza sprzedaż już była – rozwijamy to). Przy każdym filmie zadaj pytanie: „co sprawi, że widz wejdzie na stronę?”.
  Film nie jest gotowy do wysłania, dopóki nie ma wszystkich punktów poniżej (sprawdzić jak listę kontrolną).
- Każdy film ma sprzedawać Warsztat Grozy. Skromnie, ale wyraźnie, w kilku miejscach:
  1. **Stop-klatka (scena `promo`, ok. 5 s, wzór: `film/leg47/scenes.js`)** ok. połowy filmu, w najbardziej napiętym momencie: obraz staje w pół ruchu, wjeżdża telefon z naszą stroną i listą, co jest w środku,
     lektor mówi krótko „Stop. Chcesz robić takie filmy? Kup Warsztat Grozy na naszej stronie. Link jest w bio.” i historia rusza dalej.
  2. **Szyld strony w scenerii** (`szyldWG` w `film/leg47/sety.js` albo `siteScreen` na ekranie) w co najmniej 2 scenach.
  3. Żółty pasek `bioPlug`.
  4. Zakończenie: „Ten film powstał w Warsztacie Grozy” + `protokolocaleni.online · link w bio`.
  5. Opis i przypięty komentarz: jedna linijka o Warsztacie z „link w bio”.
- Bez cen (film zostaje na stałe), bez obietnic zarobku, przy publikacji zawsze „Ujawnienie treści → Twoja marka”.

## Ruch, mowa i „Mówi się, że…” (uwagi użytkownika, 26.12.2026)
- **Postacie mają się ruszać płynnie i naturalnie**, bez „zatrzymanych klatek”: w filmach 2D zawsze ładujemy `film/ruch2d.js` (wzór: `film/leg49`).
  Daje płynne przejścia póz, min i uśmiechów (`plynnie`, `poza`), usta zgrane z wypowiadanymi słowami (`MOWA`, z `window.LINES`), oddech, spojrzenia i chód zgodny z przebytą drogą.
- **Epilog „Mówi się, że…” to mała historia pokazana obrazem**, a nie tabliczka z tekstem. Wzór: stary album rodzinny w `film/leg49/scenes.js` (zdjęcia z kolejnych pokoleń ożywają, a na końcu potwór sięga po ostatnie).
  W każdym filmie wymyślamy inną, pasującą do potwora.

## Styl graficzny: wzorem są „Dzieci o czarnych oczach” (uwagi użytkownika, 26.12.2026 – obowiązuje we wszystkich kolejnych filmach)
- **Nowe filmy 2D rysujemy jak `film/leg48` (`wideo/LEGENDY/DZIECI_O_CZARNYCH_OCZACH.mp4`), a nie jak Mamuna (`film/leg49`).** Pliki: `toon2d.js` + scenografia w stylu `leg48/sety.js`. Nie używamy postaci z `postac2d.js`.
- Co było tam lepsze: prosty, duży Kuba w stylu „toon” (`K1`, `toon`), znajome, zwykłe miejsca (blok, klatka schodowa, przedpokój, salon) pełne detali,
  **ciemny kadr z jednym mocnym źródłem światła** (`mrok`, `swKlat`, `swPrzed`), stonowane kolory, dużo ujęć z bliska i przez przedmioty (judasz, telefon, lustro), potwór z prostym, mocnym znakiem (czarne oczy).
- Czego unikać: jasnych, pastelowych, bajkowych plansz (różowe niebo, jasna kuchnia) i postaci odlanych jak z książeczki dla dzieci.
- Płynny ruch i usta zgrane z głosem (sekcja „Ruch, mowa…”) zostają: czas dla `MOWA` i parametr `mv` jak w `film/reklama49/scenes.js`.

## Story (uwagi użytkownika, 26.12.2026)
- **Story wrzucamy tylko jako story (relację) na Instagramie i TikToku.** To nie jest film: oddajemy sam plik 9:16 (ok. 15 s), **bez miniaturki, tytułu, opisu i hasztagów**.
- Ważne rzeczy trzymamy z dala od góry i dołu ekranu (pasek profilu i pole odpowiedzi), zostawiamy miejsce na naklejkę z linkiem.
- Miniaturkę, tytuł, opis i przypięty komentarz robimy tylko do filmów.

## Hook, ręce i zakończenie (uwagi użytkownika, 27.12.2026 – obowiązuje w kolejnych filmach)
- **Mocny hook 0–6 s:** już w pierwszej klatce dzieje się coś konkretnego (np. telefon z GPS „4 min do schroniska”, mgła połyka znak, z boku wchodzi dłoń potwora),
  do tego krótki, prowokujący napis przez pierwsze 2 s i lekko kontrowersyjne zdanie lektora. Zawsze zgodnie z regulaminem i bezpiecznie dla młodszej widowni (jak w Momo).
  Potem drugie zdanie: co spotkało kogoś, kto złamał zasadę (bez krwi i bez pokazywania krzywdy).
- **Hook nigdy nie powtarza tekstu karty postaci.** Karta „TO JEST… <NAZWA>” zostaje obowiązkowo zaraz po hooku i ma osobny tekst.
- **Ręce zawsze połączone z ciałem:** żadnych oderwanych, „latających” dłoni. Dłoń wchodząca z boku ma rękaw sięgający za krawędź kadru, a przy postaci widać ramię, rękaw i mankiet. Gest musi być czytelny (proszenie = otwarta dłoń wnętrzem do góry, nie „stop”; wskazujący palec nie może wyglądać jak broń).
  Ruch ciekawy i płynny (np. palce przywołują). Sprawdzać na arkuszu kadrów wszystkie ujęcia z rękami. Wzór: `dlonMis`, `rekaZBoku`, `starzec` w `film/leg54/sety.js`.
- **Klimat dreszczyku, bez gore** – dostępny też dla młodszych widzów.
- **Komplet w każdym odcinku:** epilog „Mówi się, że…” z mocną puentą obrazem tuż przed głosowaniem A/B, stop-klatka Warsztatu 8–10 s z własną ceną (nigdy z progiem ceny), trzy osobne opisy (TikTok, YouTube Shorts, Instagram) z hasztagami, które się nie powtarzają.
- Narracja trzyma jedną osobę (skoro hook mówi „kolega Kuby”, dalej też „Kuba”, a nie „ja”).

## Metoda potrójnego hooka (film wskazany przez użytkownika, 01.01.2027 – obowiązuje w każdym nowym filmie)
Pierwsze sekundy zawsze w tej kolejności:
1. **KONTEKST – od pierwszego zdania.** Od razu wiadomo, o czym jest film. Bez „cześć”, bez wstępu. Kontekst pada naraz w dźwięku, w obrazie i w tekście na ekranie. Im później, tym więcej widzów ucieka.
2. **WCIĄGNIĘCIE – ciekawość, przez którą widz sam chce więcej.** Jeden z czterech sposobów: dowód, problem albo korzyść widza, coś ciekawego (pytanie), coś szokującego lub niespodziewanego. Otwiera pętlę, którą zamyka dopiero koniec.
3. **ZWROT – „a jednak nie…”.** Gdy widz już płynie w jedną stronę, jedno zdanie szarpie go w inną.
- **Test przed produkcją:** przeczytaj osobno tylko pierwsze 1–2 zdania. Czy kontekst jest od razu jasny? Czy chce się więcej? Jeśli na któreś „nie”, piszemy hook od nowa.

## OOPS TOWN (angielska seria dla dzieci, `film/oops`) – uwagi użytkownika, 01.01.2027
- **Jeden główny bohater – Milo – opowiada wszystko sam, w pierwszej osobie.** Zawsze ten sam strój. Ciekawe historie dla dzieci: jedna dziwna zasada miasteczka, zwrot, ciepły finał o rodzinie lub przyjaźni.
- **Najpierw klatka albo szkic do akceptacji, dopiero potem render całego filmu.** Liczy się jakość modeli, tła i świateł.
- **Mimika jak w najlepszych filmach z tego trendu:** duże oczy z kolorową tęczówką, żywe brwi, mruganie i spojrzenia, szok, „> <” z zębami, pot. Inna mina w każdej scenie.
- **Usta nigdy nie wychodzą poza krawędzie twarzy** (pilnuje tego `keep()` w `film/oops/lib/bloc.py`).
- Napisy: jedno słowo, małe, białe, nisko. Postacie i stroje własne, bez logo i przedmiotów Roblox.
