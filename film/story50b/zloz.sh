#!/bin/bash
# złożenie obrazu i dźwięku: story50b/zloz.sh wyjscie.mp4
cd "$(dirname "$0")/out" && ffmpeg -v error -y -i video_noaudio.mp4 -i audio.wav -map 0:v -map 1:a -c:v libx264 -preset faster -crf 17 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$1"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$1"; ffmpeg -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:|LRA:" | tail -3
