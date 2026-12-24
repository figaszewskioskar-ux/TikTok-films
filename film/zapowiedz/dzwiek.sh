#!/bin/bash
# dźwięk zapowiedzi i sklejenie obu wersji
cd "$(dirname "$0")/out"; S=../../cache/sfx
L=("wind 0 -20" "tension 0 -20" "mruk_olbrzym 0 -4" "riser 0 -14" "hit_low 1.3 0" "sting 0.1 -8" "lawina 2.7 -7" "krok_olbrzym 2.75 -2" "krok_olbrzym 3.6 0" "hit_low 4.3 -4" "warkot_olbrzym 4.35 -3" "hit_low 5.4 -5" "ryk_olbrzym 5.75 0" "hit_low 7.85 -2" "door_bang 8.25 -4" "heartbeat 8.3 -9" "oddech_olbrzym 9.2 -6")
I=(); F=""; M=""; n=0; for l in "${L[@]}"; do set -- $l; I+=(-i $S/$1.wav); ms=$(python3 -c "print(int($2*1000))"); cut=12; python3 -c "exit(0 if $2<7 else 1)" && cut=$(python3 -c "print(7.0-$2)"); F+="[$n]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$cut,volume=$3dB,adelay=$ms|$ms[s$n];"; M+="[s$n]"; n=$((n+1)); done
ffmpeg -y -v error "${I[@]}" -filter_complex "$F${M}amix=inputs=$n:normalize=0:duration=longest,apad,atrim=0:12,alimiter=limit=0.85,afade=t=out:st=11.5:d=0.5" dzwiek.wav
[ -f jutro.txt ] && for v in jutro dzis; do ffmpeg -y -v error -f concat -safe 0 -i $v.txt -i dzwiek.wav -map 0:v -map 1:a -c:v libx264 -preset faster -crf 17 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -ar 48000 -t 12 -movflags +faststart ../../../wideo/LEGENDY/ZAPOWIEDZ_$v.mp4; done; echo ok
