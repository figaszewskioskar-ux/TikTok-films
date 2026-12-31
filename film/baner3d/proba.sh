#!/bin/bash
# proba.sh "A pion" … (zmienne SK skala, PR próbki)
S=/tmp/claude-0/s/730368322119/scratchpad/ban
for q in "$@"; do set -- $q; /opt/bl/v/bin/python scena.py $1 $2 $SK $PR 2>&1 | grep -E "Error|line .* in"; python3 skladaj.py $1 $2 $S/$1_$2.png 2>&1 | tail -1; done
convert \( $S/A_pion.png -resize x960 \) \( $S/B_pion.png -resize x960 \) +append $S/pi.png; convert \( $S/A_poziom.png -resize 1400x \) \( $S/B_poziom.png -resize 1400x \) -append $S/po.png
