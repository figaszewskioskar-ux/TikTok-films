DECYZJA WŁAŚCICIELA (2027-01-02 6:43): od następnego odcinka render na 16 próbkach zamiast 20 (zmierzone: 1,22–1,25× szybciej, diff 0,22–0,46/255). Obecny render ep03 (20 próbek) zostaje bez zmian.
- Ustaw domyślnie PROBKI=16 w nowym trybie „budżet 60 min” i w .bat; reszta ustawień jakości bez zmian (1080×1920, cienie, raytracing, fast GI jak teraz).
- Gotowe, gdy: próbny przebieg na 16 próbkach ma średni diff ≤ 1/255 względem 20 próbek na ujęciach 1, 15, 38, 65, a czas end-to-end jest zapisany w logu.
Oops Town – odcinek 4: START. „In This Snow Globe, Every Snowball Turns Into a Snow Puppy... Except Mine”

Repo figaszewskioskar-ux/TikTok-films, folder film/oops, gałąź claude/oops-szybko. Właściciel wybrał ten pomysł. Plan: PLAN_ODC4_v1 (treść poniżej, nie masz dostępu do mojego dysku). Zapisz plan w film/oops/episodes/PLAN_ODC4_v1.md.

ZASADY
- Zupełnie NOWY świat: wnętrze ogromnej kuli śnieżnej. Łuk szklanej kopuły, fioletowe niebo, turkusowe lodowe domki, różowe pagórki, park szczeniąt, brokatowy śnieg. NIE używaj żadnych miejsc, rekwizytów, modeli ani postaci tła z miasta śpiącego olbrzyma ani z odc. 1–3. Zostaje tylko Milo.
- Milo (10), narracja w pierwszej osobie, strój A jak w odc. 3 (zielona kurtka, czerwony szalik, brązowy plecak), duże oczy z kolorową tęczówką, usta zawsze w obrębie twarzy.
- Styl @neyroblox23: klasyczne klockowe postacie, mocno nasycone kolory, przy kluczowych kwestiach jedno duże słowo napisu, żółte (#FFE600) albo zielone (#7CFF4A), z czarną obwódką. Bez logo, awatarów i przedmiotów Roblox.
- Dla bardzo małych dzieci: nic strasznego, żadnej przemocy ani zagrożenia, nic ryzykownego do naśladowania. Szczeniaki są słodkie i nigdy nic im nie grozi.
- Głos: ElevenLabs „Oops Milo Narrator v1”, voice_id a8K9Yx0yhW90misud2bH. Zakaz klonowania głosu konkretnej osoby. Muzyka: „Chek” – Mr. Martin IX.
- Jasność jak klatka v6: mediana 163, p5 65, p95 234, nasycenie 0,42. Wieczór i fioletowe niebo nie mogą przyciemnić kadru.
- 16 próbek, 1080×1920, 30 kl./s prawdziwych bez interpolacji. Żadnych innych zmian jakości.
- Twardy limit: od scenariusza do gotowego MP4 najwyżej 60 min. Najpierw pomiar. Jeśli prognoza przekracza 45 min, zatrzymaj się przed pełnym renderem i zgłoś to.
- Kolejność: najpierw jedna klatka, potem szkic (animatik), pełny render dopiero po akceptacji. Podglądy wysyłaj jako MP4, nigdy ZIP. Nic nie publikuj i nic nie kupuj.
- Długość ok. 145 s, jak wzór (145,6 s).

WSTAWKA – NOWA ZASADA (zastępuje starą zasadę „ostatnie 4 s” z poleceń 29/30)
Wstawka wideo/WSTAWKA_SAMOLOT_EN.mov (commit 44e8ccd) idzie w ŚRODEK filmu, w spokojnym momencie, NIE w ostatnie 4 s.
- Czas: 70,0–74,0 s (koniec targu z kakao, początek u babci Flake).
- Miejsce: góra kadru, na fioletowym niebie i brokatowym śniegu, nad postaciami. Nie może zasłaniać twarzy Milo ani napisów.
- crop=1080:580:0:126, skala 0,85 → 918×493, x=81, y=110.
- Płynny wjazd z górnej krawędzi (0,4 s) i płynny wyjazd w górę (0,4 s).
- ffmpeg:
ffmpeg -i EPISODE_04.mp4 -i WSTAWKA_SAMOLOT_EN.mov -filter_complex "[1:v]crop=1080:580:0:126:exact=1,format=rgba,scale=918:493,setpts=PTS-STARTPTS+70.0/TB[ins];[0:v][ins]overlay=x=81:y='if(lt(t,70.4),-493+(t-70.0)/0.4*603,if(gt(t,73.6),110-(t-73.6)/0.4*603,110))':eof_action=pass:repeatlast=0:enable='between(t,70.0,74.0)'[v]" -map "[v]" -map 0:a -c:v libx264 -crf 16 -c:a copy EPISODE_04_wstawka.mp4

HISTORIA
W kuli każda śnieżka po dwóch klepnięciach zamienia się w śnieżnego szczeniaka, oprócz śnieżki Milo. Szczeniaki innych dzieci przynoszą Milo kocyki. Dziś wieczorem Milo urządza nocowankę szczeniąt, a nie ma ani jednego własnego. Próbuje wszystkiego, a śnieżka zostaje śnieżką. Szczeniaki wciąż znoszą kocyki. Milo robi najprzytulniejszą nocowankę: kakao, kocyki od babci Flake, lampiony i poduszki na różowym wzgórzu. Wieczorem park szczeniąt jest pusty. Wszystkie szczeniaki przychodzą na wzgórze i noskami popychają śnieżkę Milo. Śnieżka rozpłaszcza się w miękkie, okrągłe legowisko. Śnieżka Milo nie staje się szczeniakiem, tylko łóżkiem dla wszystkich szczeniąt. Koniec wraca do pierwszego zdania.

MIEJSCA (9, wszystkie nowe): K1 plac w kuli z łukiem kopuły; K2 lodowa uliczka z turkusowymi domkami; K3 park szczeniąt; K4 podwórko Milo; K5 targ z kakao; K6 domek babci Flake z kocykami; K7 lodowy mostek; K8 różowe wzgórze; K9 szczyt wzgórza, nocowanka (dzień i wieczór).
OBSADA (nowa poza Milo): Pip (żółty szalik), Tomo (niebieska czapka), babcia Flake, pani od kakao, maluch, dwoje dzieci, sąsiad w zielonej czapce. Ok. 7 śnieżnych szczeniąt (biały, błękitny, kremowy, jasnoróżowy, jasnożółty, dwa białe). Śnieżka Milo zwykła, z dwoma małymi wgłębieniami jak oczy. W szerokich ujęciach 8–14 postaci i szczeniąt, w średnich 4–6, wszyscy w ruchu.

NARRACJA (czas | ton | tekst | słowo napisu)
0,2–5,7 | calm | In this snow globe town, every snowball turns into a snow puppy... except mine. | SNOWBALL
6,0–10,8 | curious | So why are all the snow puppies carrying their little blankets to me? | WHY?
11,1–17,3 | playful | Tonight I'm hosting the puppy sleepover... and I don't have a single puppy of my own. | SLEEPOVER
17,6–23,1 | cheerful | I'm Milo. Every morning, kids here roll a snowball, pat it twice, and... pop! | MILO / PAT!
23,4–27,9 | delighted | Pip's snowball became a fluffy white puppy. Tomo's became a blue one. | PUPPY
28,2–32,2 | puzzled | Mine? I rolled it. I patted it. I even said please. | PLEASE
32,5–36,6 | to viewer, amused | Still a snowball. Have you ever seen a snowball this stubborn? | STUBBORN
36,9–42,5 | cheerful | But the puppies like me. Look! Here comes Pip's puppy, with a tiny yellow blanket. | BLANKET
42,8–46,1 | curious | Then Tomo's puppy. Then three more. All carrying blankets. | MORE
46,4–50,8 | amused | They drop them at my feet and wag their tails. Like this. | WAG
51,1–54,1 | to viewer, puzzled | Blankets? For me? But I'm not even sleepy. | SLEEPY?
54,4–59,6 | amused | I gave the blankets back. The puppies brought them right back. Again. And again. | AGAIN
59,9–67,3 | determined | So I made a plan. If my snowball won't be a puppy, I'll make the coziest sleepover in the globe. | PLAN
67,6–72,0 | cheerful | At the market, the cocoa lady gave me little cups for everyone. | COCOA
72,3–76,0 | cheerful | Grandma Flake gave me the softest blankets, pink and turquoise. | SOFT
76,3–80,4 | playful | On the ice bridge, my backpack wobbled. The snowball peeked out. | PEEK
80,7–85,5 | playful | I carried them up the pink hill. My snowball rode in my backpack. | HILL
85,8–90,3 | cheerful | On top, I hung little lanterns and made a circle of pillows. | LANTERNS
90,6–95,0 | softly tense | Then the glitter snow fell faster, and the sky turned sleepy purple. | GLITTER
95,3–98,7 | worried, gentle | Where were the puppies? The puppy park was empty. | EMPTY
99,0–103,8 | surprised | They weren't at the puppy park. They were coming to my pink hill! | PUPPIES
104,1–105,8 | to viewer, surprised | Wait... all of them? | ALL?
106,1–110,2 | curious | They circled my snowball and pushed it, gently, with their noses. | PUSH
110,5–115,3 | laughs | And my snowball... squished! Soft and flat, like a big round pillow! | SQUISH!
115,6–120,7 | warm | That's when I understood. Every snowball turns into a snow puppy... except mine. | EXCEPT
121,0–126,2 | warm | Mine turns into the coziest bed, so every puppy has a place to sleep. | BED
126,5–131,7 | joyful | We spread the blankets. Pip, Tomo, Grandma Flake, and all the puppies curled up. | COZY
132,0–136,4 | soft | Tonight, I'm hosting the puppy sleepover. And my snowball is the bed. | SLEEPOVER
136,7–141,8 | warm, to viewer | So if your snowball is different... maybe it's saving a spot for everyone. | DIFFERENT
141,8–145,0 | bez narracji | ciepłe wybrzmienie: odjazd na nocowankę, Milo macha do kamery.

UJĘCIA (nr | czas | miejsce | akcja)
1 | 0,0–2,1 | K1 | Milo duży na pierwszym planie trzyma zwykłą śnieżkę; za nim dzieci klepią śnieżki, z których wyskakują szczeniaki
2 | 2,1–4,0 | K1 | „pop!”: śnieżka Pip staje się białym szczeniakiem
3 | 4,0–6,0 | K1 | Milo klepie swoją śnieżkę, nic; unosi brew do kamery
4 | 6,0–8,4 | K2 | szczeniaki biegną z kocykami do Milo
5 | 8,4–10,8 | K2 | szczeniak kładzie kocyk u stóp Milo
6 | 10,8–13,0 | K3 | park szczeniąt, szczeniaki na lodowych zjeżdżalniach
7 | 13,0–15,2 | K3 | Pip i Tomo przytulają szczeniaki, wieszają lampki
8 | 15,2–17,6 | K3 | Milo z boku przytula śnieżkę, uśmiecha się dzielnie
9 | 17,6–19,8 | K4 | Milo macha do kamery przed domkiem
10 | 19,8–22,0 | K2 | dzieci toczą śnieżki
11 | 22,0–24,4 | K2 | dłonie klepią śnieżkę dwa razy
12 | 24,4–26,2 | K1 | śnieżka Pip → biały szczeniak
13 | 26,2–28,2 | K1 | śnieżka Tomo → błękitny szczeniak
14 | 28,2–30,2 | K4 | Milo toczy śnieżkę
15 | 30,2–32,2 | K4 | Milo klepie śnieżkę i szepcze „please”
16 | 32,2–34,4 | K4 | śnieżka ani drgnie, Milo do kamery
17 | 34,4–36,9 | K4 | Milo szturcha śnieżkę, wzrusza ramionami; cisza w muzyce ~0,6 s po żarcie
18 | 36,9–39,6 | K4 | biały szczeniak z żółtym kocykiem
19 | 39,6–42,5 | K4 | kładzie kocyk, Milo się uśmiecha
20 | 42,5–44,4 | K4 | błękitny szczeniak z różowym kocykiem
21 | 44,4–46,4 | K4 | trzy szczeniaki gęsiego z kocykami
22 | 46,4–48,6 | K4 | kocyki spadają na stos
23 | 48,6–50,8 | K4 | szczeniaki merdają, Milo merda dłonią do kamery
24 | 50,8–54,1 | K4 | Milo do kamery, rozkłada ręce
25 | 54,1–56,8 | K4 | Milo oddaje kocyki, szczeniaki przynoszą je z powrotem
26 | 56,8–59,6 | K4 | znowu przynoszą, Milo się śmieje
27 | 59,6–62,0 | K4 | Milo kładzie śnieżkę na kocykach
28 | 62,0–64,6 | K4 | Milo: mam plan!
29 | 64,6–67,6 | K1 | Milo rusza przez plac z plecakiem
30 | 67,6–70,0 | K5 | targ z kakao
31 | 70,0–72,3 | K5 | pani od kakao daje koszyk kubeczków [WSTAWKA 70,0–74,0]
32 | 72,3–74,3 | K6 | babcia Flake daje kocyki [WSTAWKA]
33 | 74,3–76,3 | K6 | Milo pakuje plecak, śnieżka wystaje
34 | 76,3–78,4 | K7 | Milo na lodowym mostku, plecak się chybocze
35 | 78,4–80,4 | K7 | śnieżka wygląda z plecaka
36 | 80,4–83,0 | K8 | Milo wchodzi na różowe wzgórze
37 | 83,0–85,5 | K8 | Milo podskakuje, plecak podskakuje
38 | 85,5–88,0 | K9 dzień | Milo wiesza lampiony
39 | 88,0–90,3 | K9 dzień | poduszki w kółko, Milo zadowolony
40 | 90,3–92,6 | K9 | brokatowy śnieg sypie gęściej
41 | 92,6–95,0 | K1 | niebo głębiej fioletowe, ale kadr jasny; lampki się zapalają
42 | 95,0–97,0 | K3 | pusty park szczeniąt
43 | 97,0–98,7 | K9 | Milo się rozgląda
44 | 98,7–101,2 | K8 | szczeniaki wchodzą na wzgórze z kocykami
45 | 101,2–103,8 | K9 | szczeniaki wbiegają na szczyt
46 | 103,8–105,8 | K9 | Milo do kamery: „Wait... all of them?”
47 | 105,8–108,0 | K9 | szczeniaki otaczają śnieżkę
48 | 108,0–110,2 | K9 | noski delikatnie popychają śnieżkę
49 | 110,2–112,6 | K9 | śnieżka miękko się rozpłaszcza
50 | 112,6–115,3 | K9 | śnieżka staje się legowiskiem, Milo się śmieje
51 | 115,3–118,0 | K9 | Milo rozumie
52 | 118,0–120,7 | K1 | wspomnienie: śnieżki stają się szczeniakami
53 | 120,7–123,4 | K9 | szczeniaki wskakują na legowisko
54 | 123,4–126,2 | K9 | szczeniaki zwijają się w kłębuszki
55 | 126,2–128,4 | K9 | Pip i Tomo rozkładają kocyki
56 | 128,4–130,2 | K9 | babcia Flake otula malucha
57 | 130,2–131,7 | K9 | kubeczki kakao
58 | 131,7–134,0 | K9 | Milo siada, szczeniak kładzie mu głowę na kolanach
59 | 134,0–136,4 | K9 | lampiony, wszyscy przykryci
60 | 136,4–139,0 | K9 | Milo mówi do kamery
61 | 139,0–141,8 | K9 | Milo przykrywa ostatniego szczeniaka
62 | 141,8–143,4 | K9 | odjazd w górę na nocowankę i kopułę
63 | 143,4–145,0 | K9 | Milo macha do kamery
64–70 | przebitki w dłuższych kwestiach | K4/K8/K9/K3/K1 | śnieżka do plecaka; ślady na śniegu; lampion się zapala; łapki szczeniąt; szczeniak ziewa; maluch z kremowym szczeniakiem; sąsiad i jasnoróżowy szczeniak

ZADANIA
1. Nowy świat i szczeniaki. Zbuduj 9 miejsc K1–K9, nową obsadę i śnieżne szczeniaki na szybkim pipeline, bez żadnych zasobów z miasta olbrzyma. Gotowe, gdy: jest lista zbudowanych miejsc i postaci oraz potwierdzenie, że nie użyto zasobów odc. 1–3 poza modelem Milo w stroju A.
2. Pierwsza klatka. Wyrenderuj ujęcie 1 w 1080×1920, 16 próbek. Gotowe, gdy: MP4/PNG klatki jest w czacie, jasność mieści się przy medianie 163, p5 65, p95 234, nasyceniu 0,42, Milo ma strój A, duże oczy z kolorową tęczówką i usta w obrębie twarzy, a reguła (śnieżki → szczeniaki, śnieżka Milo zwykła) jest czytelna bez dźwięku. Potem czekaj na akceptację.
3. Pomiar czasu. Zmierz budowę, przygotowanie, render próbnych klatek, montaż i wstawkę, i policz czas od scenariusza do gotowego MP4 dla całego filmu. Gotowe, gdy: w logu jest jedna liczba minut. Jeśli przekracza 45 min, zatrzymaj się przed pełnym renderem i napisz, co ją przekracza, bez obniżania jakości.
4. Szkic. Po akceptacji klatki zrób animatik całego filmu (ok. 145 s) z narracją, napisami i muzyką, jako MP4. Gotowe, gdy: MP4 jest w czacie, ma ok. 145 s, 3 kwestie hooka są na początku, zmiany miejsca i akcji są jak w liście ujęć, a historia trzyma sens od początku do końca. Potem czekaj na akceptację.
5. Pełny render i wstawka. Dopiero po akceptacji szkicu i tylko jeśli prognoza nie przekracza 45 min: pełny render, montaż i wstawka w środku (70,0–74,0 s, x=81, y=110, skala 0,85). Gotowe, gdy: jest gotowy MP4 ok. 145 s, czas od startu do MP4 jest zapisany i nie przekracza 60 min, a klatki z 69,8, 72,0 i 74,2 s pokazują, że wstawka nie zasłania Milo ani napisów. Wyślij podgląd MP4, nie ZIP.
DOPISEK DO ODCINKA 4 (i kolejnych), zasada właściciela: lektora (ElevenLabs) nagrywamy JEDEN raz, na samym końcu, dopiero gdy obraz (klatka, szkic, pełny render) jest gotowy i zaakceptowany. Wtedy cały lektor jest dopasowany do całej scenografii i tempa ujęć. Do tego czasu nie generuj żadnego głosu, nawet testowego. Czasy ujęć licz z planu. Każde zbędne generowanie głosu to zmarnowane kredyty. Gotowe, gdy: w logu odcinka 4 nie ma żadnego wywołania ElevenLabs przed akceptacją renderu, a finalny głos jest nagrany jednym przebiegiem pod gotowy obraz.
PRIORYTET WŁAŚCICIELA: po zakończeniu bieżącej weryfikacji NAJPIERW zacznij odcinek 4 (polecenie „Oops Town – odcinek 4: START”). POLECENIE 30 (składanie w trakcie renderu itp.) wdrażaj tylko tam, gdzie przyspiesza odcinek 4, nie jako osobny projekt. Zanim zaczniesz, podaj w czacie godzinę startu i prognozę godziny gotowego MP4 (twardy limit 60 min).