#!/bin/bash
# czeka na klatki otwarcia, składa je i robi Story odc. 2
cd "$(dirname "$0")"; until [ -f kolejka.ok ]; do sleep 5; done
T=$(python3 -c "from plan import *; print(dict((n,a) for n,a,b in PLAN)['H10']-POCZ+.05)"); ILE=$T python3 montaz.py klatki podglad/otwarcie1080.mp4 1080 && python3 story.py podglad/otwarcie1080.mp4 podglad/story.mp4 proby/story_bus.png && ffmpeg -y -v error -i podglad/story.mp4 -c:v libx264 -preset slow -b:v 7800k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -c:a copy -movflags +faststart ../../wideo/STORY_MONITORING_02.mp4; ls -la ../../wideo/STORY_MONITORING_02.mp4; for d in klatki/N0*; do echo -n "$d:$(ls $d | grep -c '^0') "; done
