# Oops Town: odcinek w 60 minut (gałąź claude/oops-szybko)

Jakość bez zmian: 1080×1920, każda klatka liczona. Próbki: od odcinka 4 domyślnie 16 (decyzja właściciela z 2.01.2027; różnica wobec 20 próbek na ujęciach 1, 15, 38, 65 odcinka 3: 0,41 / 0,22 / 0,37 / 0,26 na 255), odcinek 3 zostaje na 20. Pomiary „chmura” = ten sam komputer bez karty graficznej, więc mówią o pracy procesora i zgodności obrazu. **Czasów na GTX 1660 Ti i na Kaggle T4 stąd nie da się zmierzyć** – robią to dwa polecenia niżej.

## Jak używać (Windows, folder `film\oops`)
1. `ODCINEK_60MIN.bat ep03 pomiar` – prawdziwe klatki z ujęć 1, 15, 38, 65: 1 i 2 Blendery naraz, różnica wobec starego renderu, osobno 75% + Lanczos (tylko do porównania). Wynik: `C:\film_en\POMIAR.txt`. Nie uruchamiać, gdy trwa inny render.
2. Kaggle, tylko raz: konto na kaggle.com → potwierdzony numer telefonu (bez tego nie ma karty ani internetu) → Settings → API → utworzyć token → plik do `C:\Users\<nazwa>\.kaggle\`. Nigdy nie wklejać go w czacie. Darmowy limit: ok. 30 godzin karty tygodniowo.
3. `ODCINEK_60MIN.bat ep03 test-kaggle` – 10 klatek na dwóch kartach T4, porównanie z PC (limit 1/255), zapamiętuje tempo Kaggle.
4. `ODCINEK_60MIN.bat ep03` – cały odcinek. Mierzy, liczy prognozę, dzieli klatki między PC i Kaggle. Prognoza ponad 45 min = zatrzymanie PRZED renderem i lista braków. Na końcu jedna liczba: czas od startu do MP4 (też w `C:\film_en\BUDZET_ep03.txt`).

Przerwany przebieg można uruchomić ponownie, gotowe klatki zostają. Blender, który padnie, jest wznawiany, a jego klatki wracają do wspólnej kolejki. Gdy Kaggle się spóźnia, jego klatki przejmuje PC.

## Co zmierzono (chmura)
| | bad0c89 | teraz | cel |
|---|---|---|---|
| `finish()`, ujęcie 15, 9 postaci | 164 ms | 15 ms | < 40 ms – jest |
| przeliczenie sceny na klatkę, ujęcie 58 | 618 ms | ok. 100 ms | – |
| budowa sceny | 79 s | 24 s, z pamięci na dysku 14–16 s | ≤ 15 s – na granicy |
| przygotowanie 73 ujęć | ok. 6 min | 118 s | < 90 s – NIE, zostaje ok. 0,7 s na zmianę obsady ujęcia |
| montaż, kolory jednej klatki | 250 ms | 57 ms | – |

Obraz po zmianach w kodzie Pythona wobec Rundy 1, wyrenderowane ujęcia 3, 7, 8, 11, 15, 31, 42, 53, 57, 62, 63, 64, 69: 0,00/255, ujęcie 70: 0,01/255. Stan sceny we wszystkich 73 ujęciach jest taki sam niezależnie od kolejności liczenia (ważne, bo PC i Kaggle biorą ujęcia w różnej kolejności).

| ujęcie | trójkąty przed → po (mln) | czas procesora przed → po | różnica /255 |
|---|---|---|---|
| 1 | 13,18 → 3,46 | 368 → 173 s | 1,98 |
| 3 | | 99 → 53 s | 0,40 |
| 8 | | 78 → 45 s | 0,21 |
| 15 | 0,17 → 0,17 | 92 → 92 s | 0,01 |
| 20 | | 42 → 33 s | 0,84 |
| 31 | | 50 → 44 s | 0,58 |
| 42 | | 59 → 38 s | 0,05 |
| 57 | | 38 → 37 s | 0,61 |
| 62 | | 181 → 97 s | 0,66 |
| 65 | 11,96 → 3,82 | 340 → 193 s | 0,63 |
| 67 | | 43 → 32 s | 0,11 |
| 70 | | 107 → 47 s | 0,10 |

(ujęcia 1, 15, 65: 20 próbek; pozostałe: 4 próbki)

## Sprawdzone i odrzucone (zadanie 3)
- **Dalekie domy zmniejszone do ok. 1000 / 550 trójkątów:** ujęcie 1 ma 2,33 mln zamiast 3,46 (−33%), ale różnica rośnie do 3,11/255. Znikają belki, dachy i podesty dostają dziury.
- **Tło dalej niż 130 m wypalone jako obrazek raz na ujęcie:** kamera jedzie tylko 0,5–0,8 m, a mimo to najlepiej ustawiona karta myli się o 3,0/255 w ujęciu 1 (na samym tle o 8) i 1,0/255 w ujęciu 65 (na samym tle o 13). Tło się rusza, więc obraz widocznie by pływał.
- Łańcuchy mają już tylko 0,15–0,2 mln trójkątów. Warunku „kolejne −50% trójkątów wobec Rundy 1” **nie udało się spełnić** przy limicie 2/255. Wobec bad0c89 jest −74% (ujęcie 1) i −68% (ujęcie 65).

## Wstawka
`wstawka/WSTAWKA_SAMOLOT_EN.mov` (z 44e8ccd) wchodzi na ostatnie 4 s **każdego** odcinka: 100% rozmiaru, x = 0, y = 126. Robi to `montage()` w `film.py`, brak pliku zatrzymuje montaż.

## Sprawdzone na sucho, bez karty i bez prawdziwego Kaggle
Pełny przebieg od startu do MP4 (małe klatki, 1 próbka, większość klatek podstawiona, udawany Kaggle): zatrzymanie przed renderem przy za długiej prognozie, podział klatek, odbiór z Kaggle, awaria Kaggle przejęta przez PC, ubity Blender wznowiony, film 148,7 s z dźwiękiem. Montaż 4461 klatek: ok. 4 min na 4 zajętych rdzeniach bez NVENC.

## Niesprawdzone
Czas klatki na GTX 1660 Ti i T4, NVENC, rysowanie na kartach Kaggle (EGL), blokady plików w Windows, zgodność klatek Kaggle z PC (≤ 1/255), próbny odcinek ≤ 60 min. Szacunek bez pomiaru: 1,6–2,2 s/klatkę na GTX 1660 Ti, czyli sam PC 2–2,7 h. Limit 60 minut wymaga Kaggle.
