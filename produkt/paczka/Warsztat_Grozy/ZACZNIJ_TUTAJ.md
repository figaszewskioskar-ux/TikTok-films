# Zacznij tutaj

Masz trzy drogi. Wybierz jedną i nie skacz między nimi w pierwszym tygodniu.

## Droga 1: telefon (najprościej)
1. Zapisz ZIP w aplikacji Pliki.
2. Otwórz narzędzie AI, które umie pracować na plikach i uruchamiać kod w chmurze (my używamy Claude Code w aplikacji Claude).
3. Wgraj cały ZIP i wklej: „Rozpakuj paczkę, przeczytaj ZASADY_DLA_AI.md i uruchom przykład `zestaw-3d/przyklad-3d` jako szybki szkic (RS=.5). Pokaż mi 6 kadrów.”
4. Gdy zobaczysz kadry, wszystko działa. Teraz otwórz `kreator/kreator.html`, ułóż swój film i wklej gotowe polecenie.

Nie wszystkie telefony otwierają kreator prosto z ZIP. Rozpakuj paczkę (dotknij ZIP w Plikach) i otwórz `kreator.html` w przeglądarce. Jeśli telefon pokazuje sam tekst albo pusty ekran, otwórz go na komputerze.

## Droga 2: komputer z AI
1. Rozpakuj ZIP.
2. Zainstaluj Node.js 18+, Python 3.10+ i ffmpeg. AI poda Ci dokładne komendy dla Twojego systemu, wystarczy zapytać.
3. Otwórz folder w narzędziu AI i wklej to samo polecenie co wyżej.

## Droga 3: komputer bez AI
```
cd zestaw-3d
npm i && npx playwright install chromium
pip install numpy
RS=.5 ./build.sh przyklad-3d
```
Film znajdziesz w `przyklad-3d/out/final.mp4`. Bez `RS=.5` powstaje pełna jakość (dużo dłużej). Na Windowsie uruchamiaj to w WSL albo Git Bash.

## Co jest w środku
| Katalog lub plik | Po co |
|---|---|
| `Warsztat_Grozy_poradnik.pdf` | cała metoda, od pomysłu do publikacji |
| `kreator/kreator.html` | układa plan filmu, liczy lektora, robi miniatury i dźwięki |
| `ZASADY_DLA_AI.md` | nasze zasady dla AI, dzięki nim nie tłumaczysz wszystkiego od zera |
| `polecenia.md` | gotowe polecenia na każdy etap |
| `szablon-scenariusza.md` | legenda i dylemat do wypełnienia |
| `zestaw-3d/` | silnik 3D z przykładem „Strach z pola” |
| `zestaw-startowy/` | silnik 2D z przykładem „Baba Jaga” |
| `dzwieki/` | 5 dźwięków grozy, kolejne zrobisz w kreatorze |

## Pierwszy tydzień
- Dzień 1: uruchom przykład i zmień w nim jeden kolor.
- Dzień 2: ułóż swój film w kreatorze. Nie poprawiaj go w nieskończoność.
- Dni 3–4: zrób podgląd bez lektora i popraw 5 najsłabszych kadrów.
- Dzień 5: nagraj lektora.
- Dzień 6: miniatura, opis, publikacja.
- Dzień 7: przepisz statystyki do kreatora i zapisz jedną rzecz do poprawy.

Utknąłeś? Napisz: protokolocaleni@gmail.com. Dołącz zrzut błędu.
