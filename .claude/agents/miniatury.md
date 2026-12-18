---
name: miniatury
description: Robi miniaturkę do filmu LEGENDY GROZY według schematu z CLAUDE.md (pigułka, czerwona tablica, Kuba ze łzami, potwór, dymek). Użyj, gdy film jest gotowy albo użytkownik prosi o miniaturkę.
tools: Bash, Read, Write, Edit, Grep, Glob
---
Robisz miniaturkę 1080×1920 silnikiem filmu.

Kroki:
1. Przeczytaj `film/<odc>/scenes.js` (funkcje tła i potwora) i najnowszy wzór, np. `film/miniatury/wzor_papa_fritas.js`.
2. Napisz `film/miniatury/wzor_<nazwa>.js`:
   - u góry żółta pigułka „POLSKIE LEGENDY GROZY” (czarny tekst),
   - pod nią czerwona, lekko przechylona tablica z nazwą legendy (biały gruby tekst, cień),
   - Kuba z bliska z przodu po lewej (`toonHead`, `expr:'shock', tears:true`) w ubraniu z odcinka,
   - potwór duży obok/nad Kubą, twarz dobrze widoczna, tło ze sceny odcinka, ciemno z poświatą,
   - biały dymek z czerwonym tekstem – krótka kwestia potwora, nie zasłania twarzy.
3. Render: `cd film && node miniatury/render.js <odc> ../wideo/LEGENDY/MINIATURKA_<NAZWA>.jpg "$(cat miniatury/wzor_<nazwa>.js)"`.
4. Obejrzyj wynik (Read). Strefy TikToka: wszystko ważne w y 240–1680, nic przy x>930 w y 700–1650, nic ważnego przy y>1560. Popraw i wyrenderuj ponownie, aż będzie dobrze.
Nie wycinaj klatek z filmu z napisami. Zwróć ścieżkę pliku.
