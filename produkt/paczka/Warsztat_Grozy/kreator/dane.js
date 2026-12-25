// Baza wiedzy Kreatora Grozy. Możesz dopisywać własne wpisy.
const POSTACIE = [
// [nazwa, skąd, wygląd (propozycja), znak rozpoznawczy, zakaz, miejsce, kto ostrzega]
['Bebok','Polska, Śląsk','niski, kudłaty, z workiem i laską','skrobanie pazurem o deskę','Nie siedź na dworze po zmroku','podwórko i ciemna piwnica','babcia'],
['Strzyga','Polska','blada kobieta z drugim rzędem zębów','cichy trzepot skrzydeł nad dachem','Nie otwieraj okna, gdy coś woła twoim imieniem','stary dom na skraju wsi','dziadek'],
['Utopiec','Polska','oślizgły, zielonkawy, z długimi palcami','mokre ślady, które zaczynają się w suchym miejscu','Nie podchodź do wody po zachodzie słońca','staw za domem','wujek'],
['Południca','Polska','wysoka, w bieli, z twarzą ukrytą w słońcu','świerszcze milkną dokładnie w południe','Nie wchodź w zboże w południe','pole w upalny dzień','prababcia'],
['Licho','Polska','chude, z jednym wielkim okiem','jedno światło, które mruga w oddali','Nie licz kroków w lesie na głos','leśna droga','dziadek'],
['Skarbnik','Polska, kopalnie','górnik z twarzą czarną od pyłu i starą lampą','lampa, która świeci bez ognia','Nie gwiżdż pod ziemią','stary chodnik kopalni','dziadek górnik'],
['Mamuna','Polska','stara, z długimi włosami i za długimi rękami','kołysanka z pustego pokoju','Nie zostawiaj uchylonych drzwi, gdy ktoś śpi','dom w górach','babcia'],
['Zmora','Polska','cień, który siada na piersi','skrzypnięcie łóżka obok ciebie','Nie śpij na plecach, gdy budzisz się o 3:00','sypialnia','mama'],
['Topielica','Polska','dziewczyna z mokrymi włosami zasłaniającymi twarz','kapanie wody w suchym pokoju','Nie podnoś grzebienia znalezionego nad rzeką','most nad rzeką','ciocia'],
['Leszy','Polska, Słowianie','olbrzym z kory i mchu, bez cienia','drzewa skrzypią, choć nie ma wiatru','Nie odpowiadaj, gdy las cię woła','gęsty bór','leśniczy'],
['Wodnik','Polska, Czechy','mały człowiek w mokrym fraku','bąble na wodzie w kształcie kroków','Nie bierz wstążek wiszących nad wodą','młyn','młynarz'],
['Bazyliszek','Warszawa','koguci łeb, wężowy ogon','syk zza zamurowanych drzwi','Nie patrz mu w oczy, weź lustro','stare piwnice','przewodnik'],
['Kikimora','Rosja, Ukraina','maleńka, z kurzymi nogami','przędzenie za piecem w nocy','Nie zostawiaj robótki na noc','chata babci','babcia'],
['Wilkołak','Polska, Europa','człowiek z futrem pod koszulą','ludzki śmiech między wyciem','Nie wracaj sam w pełnię','droga przez las','sąsiad'],
['Błędny ognik','Polska','małe światło z twarzą dziecka','światło zatrzymuje się, gdy ty stajesz','Nie idź za światłem na bagnach','torfowisko','dziadek'],
['Baba Jaga','Słowianie','stara kobieta z żelaznymi zębami','chata, która się odwraca','Nie jedz niczego w jej chatce','leśna polana','dziadek'],
['Dziad z workiem','Polska','wysoki, w płaszczu, z workiem, który się rusza','sznurek ciągnięty po bruku','Nie otwieraj, gdy puka trzy razy','klatka schodowa','mama'],
['Kostucha','Polska','wysoka, w bieli, z ostrzem za plecami','zegar staje, gdy przechodzi','Nie pytaj, po kogo przyszła','szpitalny korytarz','pielęgniarka'],
['Krampus','Alpy','rogaty, w łańcuchach, z koszem na plecach','dzwonki sań w środku nocy','Nie kłam w wieczór 5 grudnia','górska wioska','właściciel pensjonatu'],
['Perchta','Alpy','kobieta z dwiema twarzami','skrzypienie nożyc','Nie zostawiaj bałaganu w noc Trzech Króli','drewniany dom','gospodyni'],
['La Llorona','Meksyk','płacząca kobieta w bieli','płacz cichnie, gdy jest blisko','Nie odpowiadaj na płacz znad rzeki','kanał nocą','przewoźnik'],
['El Silbón','Wenezuela','nienaturalnie wysoki, z workiem kości','gwizd: im cichszy, tym bliżej','Nie odgwizduj','równina i samotny dom','wujek'],
['Banshee','Irlandia','kobieta o siwych włosach, w szarej szacie','krzyk przed świtem','Nie podnoś srebrnego grzebienia','klif i kamienny dom','starsza pani z pubu'],
['Dullahan','Irlandia','jeździec z głową pod pachą','tętent i zatrzymany koń','Nie wyglądaj przez okno, gdy słyszysz kopyta','wiejska droga','barman'],
['Black Shuck','Anglia','ogromny czarny pies z jednym okiem','oddech za plecami','Nie oglądaj się na wrzosowisku','wrzosowisko we mgle','rybak'],
['Jólakötturinn','Islandia','kot większy od domu','pomruk, od którego drżą szyby','Nie zostań w Wigilię bez nowej rzeczy','zaśnieżona wioska','ciocia'],
['Draugr','Skandynawia','siny wojownik w zardzewiałej zbroi','stukanie od środka kurhanu','Nie bierz niczego z kurhanu','kamienny krąg','archeolog'],
['Yuki-onna','Japonia','biała kobieta, której oddech zamraża','nie zostawia śladów na śniegu','Nie wpuszczaj nikogo w śnieżycę','górskie schronisko','gospodarz'],
['Kuchisake-onna','Japonia','kobieta w masce, z nożyczkami','jedno pytanie: „Czy jestem ładna?”','Nie odpowiadaj „tak” ani „nie”','puste ulice Tokio','kolega z klasy'],
['Kappa','Japonia','żółwia skorupa i miska wody na głowie','plusk bez fali','Nie pochylaj się nad wodą, nie ukłoniwszy się','rzeka przy polach ryżowych','rolnik'],
];
const HAKI = [
['Zakaz','Nigdy nie {czynność} po zmroku.'],['Zakaz','Jeśli to usłyszysz, nie odwracaj się.'],['Zakaz','Nie otwieraj. Nawet jeśli ma głos twojej mamy.'],['Zakaz','Nie licz ich drugi raz.'],['Zakaz','Nie gaś światła jako ostatni.'],
['Pytanie','Co zrobisz, gdy ktoś zapuka od środka szafy?'],['Pytanie','Ile osób jest z tobą w domu? Policz jeszcze raz.'],['Pytanie','Widzisz to okno na górze? Tam nikt nie mieszka.'],['Pytanie','Dlaczego pies patrzy ci za plecy?'],['Pytanie','Kto napisał do ciebie z twojego numeru?'],
['Licznik','Masz minutę. Potem zgaśnie ostatnia lampa.'],['Licznik','Pomoc jest 25 minut stąd. Drzwi wytrzymają pięć.'],['Licznik','To zdjęcie zrobiono wczoraj. Ona zniknęła rok temu.'],['Licznik','Trzy ślady prowadzą do domu. Żaden nie wychodzi.'],['Licznik','O 3:01 zadzwoni jeszcze raz.'],
['Dowód','Na zdjęciu z urodzin jest ktoś, kogo nie zapraszaliśmy.'],['Dowód','Nagranie ma 12 sekund. Patrz na lustro.'],['Dowód','Śnieg jest gładki. A ktoś stoi pod oknem.'],['Dowód','Sąsiadka spod siódemki nie żyje od maja. Wczoraj pożyczyła sól.'],['Dowód','Klucz był w środku. Drzwi zamknięto od zewnątrz.'],
['Postać','To jest {postać}. I wie, że patrzysz.'],['Postać','{postać} nie goni. {postać} czeka, aż sam przyjdziesz.'],['Postać','Znasz już te potwory. Tego jeszcze nie.'],['Postać','Każda wieś miała swojego. Nasz nadal chodzi.'],['Postać','Babcia bała się jednego imienia: {postać}.'],
['Zwykły dzień','Wracałem ze sklepu, kiedy zgasła latarnia za mną.'],['Zwykły dzień','Winda zatrzymała się na piętrze, którego nie ma.'],['Zwykły dzień','Kurier zostawił paczkę. Coś w niej drapie.'],['Zwykły dzień','Mama zawołała mnie na obiad. Mama jest w pracy.'],['Zwykły dzień','Nowy sąsiad nie ma cienia.'],
];
const ZWROTY = [
['Kopia','Ten sam przedmiot (wzór, ślad, blizna) pojawia się w miejscu, które widz zna od pierwszej sceny.'],['Od środka','Zagrożenie było w domu przez cały czas. Zamykałeś się razem z nim.'],['Liczba','Na zdjęciu, w lustrze albo na śniegu jest o jedną osobę za dużo.'],['Głos','Bliska osoba mówi coś, czego nie mogła wiedzieć, bo jest gdzie indziej.'],['Cisza','Dźwięk, który straszył, cichnie. To znaczy, że jest najbliżej.'],['Zamiana','Bohater wraca do domu. Rano okazuje się, że wróciło coś innego.'],['Złamana zasada','Zasada działała. Tylko że w połowie filmu bohater złamał ją niechcący, a widz to widział.'],['Widz','Potwór przestaje patrzeć na bohatera i patrzy w kamerę.'],['Czas','Data na nagraniu, gazecie albo zegarze się nie zgadza.'],['Ostrzegający','Osoba, która ostrzegała na początku, nigdy nie istniała.'],
];
const STRASZAKI = [
['Fałszywy spokój','Uspokój widza na 2–3 s (śmiech, „to tylko kot”), dopiero potem uderz.'],['Zła strona','Bohater patrzy w lewo, dźwięk idzie z lewej, a potwór wyskakuje z prawej.'],['Odbicie','Widać go najpierw w lustrze, szybie albo na ekranie telefonu.'],['Tło','Stoi nieruchomo w tle przez 3 ujęcia. W czwartym go nie ma.'],['Za blisko','Zmiana ujęcia i nagle jest metr od twarzy, bez biegu i zapowiedzi.'],['Powtórka','Ten sam ruch dwa razy bez skutku, za trzecim razem coś go przerywa.'],['Urwane zdanie','Lektor milknie w pół słowa, pół sekundy ciszy i uderzenie.'],['Od góry','Kamera jedzie w dół na podłogę, a potwór jest na suficie.'],
];
const PROMPTY = [
['Pomysł','Podaj mi 10 pomysłów na historie grozy o postaci [POSTAĆ]. Każdy: zwykła sytuacja, którą zna każdy, zakaz sprzeczny z intuicją, zwrot w ostatnich 10 sekundach. Jedno zdanie na pomysł, bez krwi.'],
['Pomysł','Oceń ten pomysł jak wybredny widz TikToka: [POMYSŁ]. Co jest nudne, co już było, co zatrzyma kciuk w pierwszej sekundzie? Potem podaj lepszą wersję.'],
['Scenariusz','Napisz scenariusz legendy o [POSTAĆ] według kręgosłupa z rozdziału 2: 34–38 scen po 2,4–3,6 s, jedna kwestia lektora na scenę (6–12 słów), znaczniki emocji w nawiasach kwadratowych, zwrot w ostatnich 10 s.'],
['Scenariusz','Skróć każdą kwestię lektora do najwyżej 10 słów. Usuń wszystko, co widać na obrazie. Zostaw konkrety: godzinę, liczbę, przedmiot.'],
['Scenariusz','Przeczytaj scenariusz i wskaż miejsca, w których przez ponad 8 sekund nie dzieje się nic nowego. Zaproponuj tam nową informację, nie kolejne ujęcie.'],
['Scenariusz','Napisz 5 wersji pierwszego zdania. Każda do 9 słów, w drugiej osobie, z jednym konkretem. Wybierz najlepszą i uzasadnij jednym zdaniem.'],
['Postać 2D','W katalogu [NAZWA] przygotuj scenes.js i config.py na wzór odcinek-przyklad. Zacznij od twarzy [POSTAĆ] z bliska i pokaż mi kadr testowy.'],
['Postać 3D','W zestaw-3d skopiuj przyklad-3d jako [NAZWA]. Zaprojektuj w scenes.js potwora [POSTAĆ] z jednym znakiem rozpoznawczym, budowę wzoruj na strach3(). Wymiary w metrach. Pokaż go z bliska i obok bohatera (RS=.5).'],
['Postać 3D','Postać wygląda płasko. Dodaj: fakturę ubrania, drugi materiał, światło krawędziowe, szczegóły dłoni i twarzy oraz asymetrię. Pokaż przed i po w tym samym ujęciu.'],
['Plan','Zbuduj plan [MIEJSCE]: niebo, dalekie tło, środek i pierwszy plan. Co najmniej 12 różnych przedmiotów, jedno ciepłe światło w zimnej nocy. Sprawdź wymiary względem człowieka 1,8 m.'],
['Kamera','Przejrzyj ujęcia. Zmieniaj plan co 2–3 s: szeroki, twarz, przedmiot, oczy bohatera. Żadne dwa kolejne ujęcia nie mogą mieć tej samej odległości.'],
['Podgląd','Zrób podgląd bez lektora (PREVIEW_NO_VOICE = True) i arkusz kadrów co 2 s. Sprawdź ciągłość miejsca, proporcje, napisy na twarzach i zgodność tekstu z obrazem. Wypisz 5 najsłabszych kadrów i popraw je, zanim mi pokażesz.'],
['Krytyk','Zachowaj się jak wybredny reżyser. Obejrzyj arkusz kadrów i napisz, w której sekundzie przewinąłbyś film i dlaczego. Bez pochwał.'],
['Lektor','Nagraj lektora (PREVIEW_NO_VOICE = False). Najpierw policz znaki i podaj, ile kredytów to zużyje. Czekaj na moje „tak”.'],
['Dźwięk','Ułóż dźwięk: tension przez cały film (−24 dB, narasta do −8 przed zwrotem), hit_low przy zmianach miejsca, 4 s riser przed zwrotem, hit_low + sting na zwrocie, potem sekunda ciszy.'],
['Dźwięk','Sprawdź, czy lektora słychać na telefonie: głos co najmniej 10 dB nad tłem w paśmie mowy, całość −14 LUFS, szczyt poniżej −1,5 dB. Podaj zmierzone liczby.'],
['Straszak','Dodaj 3 nieprzewidywalne straszaki. Żaden nie może wypaść na końcu narastania muzyki. Przed każdym daj 2 s fałszywego spokoju.'],
['Miniatura','Zrób miniaturę 1080×1920: duża twarz potwora, przerażony bohater z przodu, nazwa wielkimi literami. Wszystko ważne między y=240 a y=1560 i na lewo od x=930.'],
['Opis','Napisz tytuł i opis: pierwsza linia z nazwą legendy, 2 zdania historii bez zdradzania zwrotu, pytanie TAK/NIE do komentarzy, najwyżej 5 hasztagów.'],
['Kontrola','Zanim oddasz film, sprawdź: długość, 1080×1920, 30 kl./s, głośność, brak czarnych klatek, napisy bez literówek, pierwszy kadr bez logo. Podaj wynik każdego punktu.'],
];
const KONTROLA = [
['Pierwsze 2 sekundy',['Widać twarz potwora albo jeden przedmiot z bliska','Brak logo, powitania i „w poprzednim odcinku”','Pierwsze zdanie ma najwyżej 9 słów']],
['Historia',['Wiadomo, czego nie wolno, przed 15. sekundą','Co 5–8 s pojawia się nowa informacja','Co najmniej 8 różnych miejsc albo ustawień','Zwrot można sprawdzić, oglądając drugi raz']],
['Obraz',['Ujęcie zmienia się co 2–3 s','Napisy nie zasłaniają twarzy ani rekwizytu','Ludzie, drzwi i auta mają prawdziwe proporcje','Dłonie trzymają przedmioty, a nie wiszą obok']],
['Dźwięk',['Lektor wyraźny na głośniku telefonu','Uderzenie dokładnie w klatce straszaka','Po zwrocie sekunda ciszy']],
['Publikacja',['Miniatura czytelna w małym rozmiarze','Pytanie TAK/NIE w opisie i przypiętym komentarzu','Najwyżej 5 hasztagów','Oznaczenie treści AI włączone, a przy promocji także „Twoja marka”']],
];
const PLAN30 = [['Dni 1–3','Rozpakuj paczkę, uruchom przykład, zmień w nim jeden kolor i jedno zdanie. Cel: pierwszy własny plik MP4.'],['Dni 4–7','Pierwsza legenda w 2D: 60–90 s, jedno miejsce, jedna postać. Nie poprawiaj w nieskończoność, opublikuj.'],['Dni 8–14','Trzy filmy o stałej porze. Za każdym razem popraw tylko hak i porównaj statystyki.'],['Dni 15–21','Wybierz najlepszy film i zrób jego „kuzyna”: podobny lęk, inna postać. Pierwszy film 3D.'],['Dni 22–30','Stały rytm, 3 przypięte filmy, playlista serii, odpowiedź filmem na komentarz.']];
