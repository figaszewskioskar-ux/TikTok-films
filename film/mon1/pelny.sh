#!/bin/bash
# pełny render 1080×1920 na 4 procesach, można wznowić (gotowe klatki są pomijane): KL=katalog ./pelny.sh S01 S02 …
export SZ=${SZ:-1080} PR=${PR:-3} KROK=${KROK:-2} TR=1 SZYBKO=1
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'nice -n 5 /opt/bl/v/bin/python -u kadry.py film {} 2>&1 | grep --line-buffered -E "gotowe|okno|Error|error"' > $KL.log 2>&1; echo koniec >> $KL.log
