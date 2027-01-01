#!/bin/bash
# reszta filmu: zawsze najwyżej 4 procesy; następne ujęcie rusza, gdy jest wolne miejsce i pamięć. Gotowe klatki są pomijane,
# ujęcie przerwane (np. brak pamięci) wraca na koniec listy. Lista w kolejka.txt (można dopisywać i zmieniać w trakcie).
cd "$(dirname "$0")"; export KL=$PWD/klatki PR=${PR:-3} KROK=${KROK:-1} TR=1 SZYBKO=1; mkdir -p logi; rm -f kolejka.ok
ile() { pgrep -fc "^/opt/bl/v/bin/python kadry.py film"; }
wolne() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }
rozm() { case $1 in *s) echo 1080;; *) echo ${SZ:-1080};; esac; }   # sepia ma ziarno
jedno() { SZ=$(rozm $1) /opt/bl/v/bin/python kadry.py film $1 >logi/$1.log 2>&1 || { [ -f logi/$1.padl ] || { touch logi/$1.padl; echo $1 >>kolejka.txt; }; }; }
while :; do
  p=$(head -1 kolejka.txt)
  if [ -n "$p" ] && [ "$(ile)" -lt 4 ] && [ "$(wolne)" -gt 3000 ]; then sed -i 1d kolejka.txt; jedno $p & sleep 12; continue; fi
  [ -z "$p" ] && [ "$(ile)" = 0 ] && { sleep 3; [ -s kolejka.txt ] || { echo KONIEC >kolejka.ok; exit; }; }
  sleep 4
done
