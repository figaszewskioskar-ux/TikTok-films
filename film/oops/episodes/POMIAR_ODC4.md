# Odcinek 4: lista, pomiar i prognoza (2027-01-02)

## Co jest w świecie (wszystko zbudowane od nowa: `lib/globe.py`, `lib/pups.py`, `episodes/ep04.py`)
Miejsca: okrągły plac z lodowym szczeniakiem, lodowa uliczka, park, podwórko, targ z budką z kakao, chatka Flake, most, stok, szczyt z doliną, dom Pip.
Postacie: Milo (strój A, bohater serii) oraz nowe: Pip, Tomo, Flake, Cocoa, Tot, Lina, Oli, Greg. Szczeniaki: 7 kolorów i tłumy (kilkaset sztuk).
Z odcinków 1-3 użyty jest tylko Milo. Wspólne z silnikiem są jedynie narzędzia (siatki, materiały, kamera, mimika), bez żadnego domu, rekwizytu ani postaci.

## Zmierzone tutaj (4 rdzenie, bez karty graficznej)
| Etap | Czas |
|---|---|
| budowa świata | 12-16 s |
| przygotowanie 67 ujęć razem | 33 s (najdłuższe 1,0 s) |
| ustawienie postaci na klatkę | średnio 0,11 s, najwolniej 0,26 s |
| montaż 4368 klatek + napisy + wstawka + dźwięk | 186 s (3 procesy) |
| jedna klatka 1080x1920, 16 próbek, bez karty | 29-39 s (cały film w chmurze = ok. 40 h, odpada) |
| różnica 16 i 20 próbek, ujęcia 1/15/38/65 (ep03) | 0,41 / 0,22 / 0,37 / 0,26 na 255 (limit 1) |
| dźwięk bez lektora | -13,0 LUFS, szczyt -1,5 dBTP |
| lektor (po zgodzie właściciela 2.01) | jedno nagranie całości, 941 kredytów; 34/34 kwestie zgodne z tekstem, głos 13,0 dB nad muzyką, całość -13,0 LUFS, szczyt -1,5 dBTP |

## Prognoza na GTX 1660 Ti: SZACUNEK, ta scena nie była jeszcze liczona na tej karcie
Dane z tej karty: prosta scena 0,98 s/klatkę przy 12 próbkach i 1,27 s przy 20, więc ok. 1,1 s przy 16. Ciężki ep03: 3,2 s przy 20 próbkach.
Odcinek 4 jest między nimi: 1,1-2,0 s x 4368 klatek = 1 h 20 min - 2 h 25 min, plus ok. 5 min na budowę i montaż.
Limit 45 min wymaga 0,55 s/klatkę. Na samej tej karcie raczej nieosiągalne bez zmniejszenia liczby klatek, próbek lub rozdzielczości.
Dokładna liczba: `ODCINEK_60MIN.bat ep04 pomiar` (ok. 5 min na PC).

## Czas całości przy 16 próbkach na PC
DO UZUPEŁNIENIA po pomiarze na PC.
