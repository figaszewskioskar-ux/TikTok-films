#!/bin/bash
# pełny render 1080×1920, można wznowić (gotowe klatki są pomijane). Plener bierze ~4 GB na proces, więc idzie pojedynczo.
# KL=katalog PLENER="S01 …" WNETRZA="S02 …" ./pelny.sh
export SZ=${SZ:-1080} PR=${PR:-3} KROK=${KROK:-2} TR=1 SZYBKO=1
r() { nice -n 5 /opt/bl/v/bin/python -u kadry.py film $1 2>&1 | grep --line-buffered -E "gotowe|okno|Error|error"; }; export -f r
: > $KL.log
(printf '%s\n' $PLENER | xargs -P 1 -I{} bash -c 'r {}' >> $KL.log 2>&1) &
(printf '%s\n' $WNETRZA | xargs -P 3 -I{} bash -c 'r {}' >> $KL.log 2>&1) &
wait; echo koniec >> $KL.log
