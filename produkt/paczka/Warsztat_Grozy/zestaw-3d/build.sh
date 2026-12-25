#!/bin/bash
# Pełny film 3D:  ./build.sh przyklad-3d            szybki szkic:  RS=.5 ./build.sh przyklad-3d
set -e
cd "$(dirname "$0")"; EP=${1:-przyklad-3d}; export EP
mkdir -p "$EP/out" cache/sfx; for f in ../dzwieki/*.wav; do [ -e "cache/sfx/$(basename "$f")" ] || cp "$f" cache/sfx/; done
if grep -q "^PREVIEW_NO_VOICE = True" "$EP/config.py"; then python3 preview_lines.py "$EP"; else python3 narr.py "$EP"; fi
python3 sfx.py "$EP"
node render.js cues
node render.js video ${N:-4}
python3 audio.py "$EP"
ffmpeg -y -v error -i "$EP/out/video_noaudio.mp4" -i "$EP/out/audio.wav" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -maxrate 5M -bufsize 10M -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$EP/out/final.mp4"
echo "Gotowe: $EP/out/final.mp4"
