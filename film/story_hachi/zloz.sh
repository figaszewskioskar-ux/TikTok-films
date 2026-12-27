#!/bin/bash
# składanie story_hachi z segmentów i dźwięku: ./story_hachi/zloz.sh <gain dB> <wyjście.mp4> (uruchamiać w film/)
cd /home/user/TikTok-films/film; O=story_hachi/out
ffmpeg -y -v error -i $O/video_noaudio.mp4 -i $O/audio.wav -map 0:v -map 1:a -c:v libx264 -preset faster -crf 20 -maxrate 4300k -bufsize 8600k -pix_fmt yuv420p -af "volume=$1dB,aresample=192000,alimiter=limit=.7:attack=5:release=80:level=disabled,alimiter=limit=.7:attack=1:release=40:level=disabled,aresample=48000,lowpass=f=17000" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart $2
