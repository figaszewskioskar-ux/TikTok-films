#!/bin/bash
# render P18 i nowa sklejka
KL=$PWD/klatki PR=5 KROK=2 TR=1 SZYBKO=1 SZ=720 /opt/bl/v/bin/python kadry.py film P18 > logi/P18.log 2>&1
python3 montaz.py klatki PELNY3.mp4 && echo ok > sklejka.ok
