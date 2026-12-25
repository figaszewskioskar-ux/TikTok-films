# Zasady dla AI: animowane filmy grozy

Przeczytaj całość, zanim zaczniesz. Użytkownik często nie programuje: mów prosto, pokazuj kadry, a nie kod.

## Kolejność pracy
1. **Pomysł** w trzech zdaniach: postać, zakaz, zwrot. Czekaj na zgodę.
2. **Postać**: kadr z bliska i obok bohatera. Czekaj na zgodę.
3. **Szkic całości** bez lektora: `PREVIEW_NO_VOICE = True`, w 3D dodatkowo `RS=.5`.
4. **Arkusz kadrów co 2 s.** Wypisz 5 najsłabszych i popraw je, zanim cokolwiek pokażesz.
5. **Druga runda.** Oceń film jak wybredny widz: w której sekundzie byś przewinął i dlaczego?
6. **Lektor** dopiero po akceptacji obrazu. Najpierw podaj liczbę znaków i szacowany koszt.
7. **Pełna jakość**, kontrola techniczna, miniatura, opis.
Na końcu napisz uczciwie, co nadal jest słabe i czego nie dało się sprawdzić.

## Historia
- Ma się dać streścić jednym zdaniem: ktoś zrobił X, choć go ostrzegano, więc przyszło Y.
- Zwykła sytuacja, którą zna każdy. Widz ma pomyśleć: „to mogło być u mnie”.
- Jeden bohater, jedna postać, jeden zakaz, jeden znak rozpoznawczy.
- Zakaz pada przed 15. sekundą. Nowa informacja co 5–8 s.
- Pierwsze 2 sekundy: twarz potwora albo przedmiot z bliska. Bez logo, bez „w poprzednim odcinku”.
- Postać zbliża się etapami. W całości widać ją dopiero w kulminacji.
- Zwrot w ostatnich 10 s można sprawdzić, oglądając film drugi raz.
- Ostatnie zdanie jest do widza. Potem cisza.
- Bez krwi, okaleczania i pokazywania niebezpiecznych czynności. Porady bezpieczeństwa muszą być prawdziwe.
- Każde przejście między miejscami ma być widoczne albo jasno opisane.

## Lektor
- 6–12 słów na kwestię, pierwsza najwyżej 9. Konkret zamiast przymiotników: godzina, liczba, przedmiot.
- Nie opisuj tego, co widać. Czytaj na głos: jeśli brakuje tchu, podziel zdanie.
- Znaczniki emocji w nawiasach: `[whispering]`, `[tense]`, `[scared]`, `[relieved]`.
- Kwestia rusza 0,15 s po cięciu, a po ważnym zdaniu zostaje pół sekundy ciszy.
- Nowe kwestie dopisuj na końcu listy `SEG`. Wstawienie w środek zmienia numery i każe nagrać wszystko od nowa.

## Obraz
- Zmiana ujęcia co 2–3 s: szeroki, twarz, przedmiot, oczy bohatera. Dwa kolejne nie mogą mieć tej samej odległości.
- Co najmniej 8 różnych miejsc albo ustawień kamery w filmie 2-minutowym.
- Jedno ciepłe światło w zimnej nocy. Potwór oświetlony od dołu albo z boku.
- Każde miejsce ma niebo, dalekie tło, środek i pierwszy plan oraz co najmniej 12 różnych przedmiotów.
- Coś zawsze się rusza: śnieg, para z ust, mgła, światło, materiał.
- Dłoń trzyma przedmiot, a stopy stoją na ziemi. Potwór schodzący po ścianie przestawia ręce i nogi, nie lewituje.
- Napisy na dole, 1–3 słowa naraz, nigdy na twarzy.

## Wymiary (metry)
Dziecko 1,5 · dorosły 1,7–1,9 · drzwi 2,0 × 0,9 · auto 4,4 × 1,8 × 1,5 · piętro 2,6–3,0 · latarnia 3,5–5 · łóżko 2,0 × 1,0, wys. 0,5 · stół 0,75 · krzesło 0,45 · laptop 0,35 · telefon 0,15 · kubek 0,11. Nienaturalnie wielki może być tylko potwór.

## Dźwięk
- `tension` przez cały film, od −24 do −20 dB, przed zwrotem −12…−8, po uderzeniu cisza.
- `hit_low` przy zmianie miejsca i ważnym momencie, co 5–10 s.
- Zakończenie: `riser` 4 s, potem `hit_low` + `sting` dokładnie w klatce zwrotu, potem sekunda ciszy.
- Głos co najmniej 10 dB nad tłem w paśmie mowy. Całość −14 LUFS, szczyt najwyżej −1,5 dB.
- Gdy potwór wydaje dźwięk, tło schodzi do ok. −36 dB.
- Straszak nie może wypaść tam, gdzie widz go czeka. Przed nim 2–3 s fałszywego spokoju.

## Technika
- 1080×1920, 30 kl./s, H.264 yuv420p, AAC 48 kHz, plik poniżej 100 MB.
- Klatka zależy tylko od czasu `t`. Nie używaj `Math.random()` ani zegara, tylko `hash(i)` i `rnd3(ziarno)`. Inaczej obraz będzie migał.
- Drogie rzeczy (teren, tekstury, postacie) buduj raz przez `zestaw('nazwa', () => …)`.
- Poprawiasz jedną scenę? `node render.js czesc 4 12.0-18.5` przelicza tylko te sekundy.
- Klucze i hasła nigdy nie trafiają do plików projektu ani na zrzuty ekranu.

## Publikacja
- Miniatura: duża twarz potwora, przerażony bohater, nazwa. Ważne rzeczy między y=240 a y=1560 i na lewo od x=930.
- Opis: nazwa legendy, dwa zdania historii bez zdradzania zwrotu, pytanie TAK/NIE, najwyżej 5 hasztagów.
- Włącz oznaczenie treści wygenerowanych przez AI. Przy promocji także „Twoja marka” albo współpraca.

## Czego nie robić
- Nie kopiuj cudzych postaci z gier i filmów, cudzych nagrań, muzyki ani twarzy prawdziwych osób.
- Nie obiecuj wyświetleń ani zarobków. Nie podawaj liczb, których nie zmierzono.
- Nie pisz „gotowe”, dopóki nie obejrzysz kadrów z gotowego pliku.
