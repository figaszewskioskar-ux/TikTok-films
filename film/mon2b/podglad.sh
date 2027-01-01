#!/bin/bash
# szybki podgląd otwarcia: 540×960, 12 kl./s
cd "$(dirname "$0")"; export KL=$PWD/podglad/klatki PR=4 KROK=2 TR=1 SZYBKO=1 SZ=540
printf '%s\n' N02 N07 N05 N04 N03 N06 N01 | xargs -P 4 -I{} sh -c '/opt/bl/v/bin/python kadry.py film {} >logi/p_{}.log 2>&1'
echo KONIEC
