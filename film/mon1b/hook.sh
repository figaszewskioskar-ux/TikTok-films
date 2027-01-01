#!/bin/bash
# tylko początek (HOOK): te same ustawienia co pełny render, klatki zostają do całości
cd "$(dirname "$0")"; export KL=$PWD/klatki SZ=720 PR=5 KROK=2 TR=1 SZYBKO=1; rm -f hook.log
run() { for p in $@; do /opt/bl/v/bin/python kadry.py film $p; done; }
run P05 P06 >h1.log 2>&1 & run P05s P07 >h2.log 2>&1 & run P06t >h3.log 2>&1 & run P06s >h4.log 2>&1 &
wait; echo KONIEC >hook.log
