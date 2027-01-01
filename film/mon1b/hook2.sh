#!/bin/bash
# dokończenie haka po poprawce szyi i powiek
cd "$(dirname "$0")"; export KL=$PWD/klatki SZ=720 PR=5 KROK=2 TR=1 SZYBKO=1; rm -f hook2.log
(/opt/bl/v/bin/python kadry.py film P06t; /opt/bl/v/bin/python kadry.py film P05s) >h5.log 2>&1 & /opt/bl/v/bin/python kadry.py film P06s >h6.log 2>&1 &
wait; while [ ! -f hook.log ]; do sleep 5; done; echo KONIEC >hook2.log
