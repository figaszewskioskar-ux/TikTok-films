#!/bin/bash
# czeka na ujęcia linijek 1–2, skleja test w pełnej jakości
cd "$(dirname "$0")"
for s in H01 H02 H03 Y04 Y05 H06; do until grep -q "$s gotowe" logi/$s.log 2>/dev/null; do sleep 5; done; done
T=$(python3 -c "from plan import PLAN; print(dict((n,a) for n,a,b in PLAN)['H07'])")
ILE=$T python3 montaz.py klatki test_surowy.mp4 1080 && ffmpeg -y -v error -i test_surowy.mp4 -c:v libx264 -preset slow -b:v 12000k -maxrate 16000k -bufsize 20000k -c:a copy -movflags +faststart ../../wideo/TEST_ODC2.mp4 && echo TEST GOTOWY $T
