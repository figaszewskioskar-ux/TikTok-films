#!/bin/bash
cd "$(dirname "$0")"; until grep -q KONIEC logi/podglad.log; do sleep 3; done
T=$(python3 -c "from plan import *; print(dict((n,a) for n,a,b in PLAN)['H10']-POCZ)"); ILE=$T python3 montaz.py podglad/klatki podglad/otwarcie.mp4 540; for d in podglad/klatki/*; do echo -n "$(basename $d):$(ls $d | grep -c '^0') "; done; date +%T
