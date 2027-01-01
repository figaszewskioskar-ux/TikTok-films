#!/bin/bash
# render podanego ujęcia, sklejka i plik do wysłania:  ./dokoncz.sh P16 PELNY4.mp4
KL=$PWD/klatki PR=5 KROK=2 TR=1 SZYBKO=1 SZ=720 /opt/bl/v/bin/python kadry.py film $1 > logi/$1.log 2>&1
python3 montaz.py klatki $2 && ffmpeg -v error -y -i $2 -c:v libx264 -preset fast -b:v 7800k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -c:a copy -movflags +faststart ../../wideo/MONITORING_01.mp4 && echo ok > sklejka.ok
