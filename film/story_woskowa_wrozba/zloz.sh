#!/bin/bash
# Składa film: obraz + dźwięk ze stałym wzmocnieniem i limiterem (bez loudnorm „na żywo”, który zjada ciszę przed uderzeniami)
cd "$(dirname "$0")/.."; O=story_woskowa_wrozba/out
I=$(ffmpeg -hide_banner -i $O/audio.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14-($I),2))"); echo "głośność $I LUFS, wzmocnienie $G dB"
ffmpeg -y -v error -i $O/video_noaudio.mp4 -i $O/audio.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -tune animation -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af "volume=${G}dB,aresample=192000,alimiter=limit=0.78:attack=2:release=60:level=disabled,aresample=48000" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart $O/final.mp4
