#!/bin/bash
# pełny render: 4 procesy, 720×1280, co druga klatka, tło raz; bezpieczny do wznowienia
cd "$(dirname "$0")"; export KL=$PWD/klatki SZ=720 PR=${PR:-5} KROK=2 TR=1 SZYBKO=1
run() { for p in $@; do /opt/bl/v/bin/python kadry.py film $p; done; }
run P05 P06 P02 P03 P07 P15 P22 P26 P10 P13 P25 P28 P14s P16s >log1.log 2>&1 &
run P02b P14 P19 P24 P01 P12 P17 P09 P29 P23 P17s P18 >log2.log 2>&1 &
run P05s P08s P27 P03b P16 P21 P20 P11s P25k >log3.log 2>&1 &
run P06t P04 P06s P03s P23s P21s P10s P12s >log4.log 2>&1 &
wait; echo KONIEC >render.log
