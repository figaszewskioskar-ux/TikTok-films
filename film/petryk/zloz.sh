#!/bin/bash
# ./petryk/zloz.sh wyjscie.mp4 – łączy obraz z dźwiękiem i mierzy głośność
ffmpeg -y -v error -i petryk/out/video_noaudio.mp4 -i petryk/out/audio.wav -af "volume=${GL:-3.5}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=disabled,aresample=48000" -c:v libx264 -preset faster -crf 18 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$1"
ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$1"
