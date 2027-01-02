# najpierw: KONTO=… node apka.js (nagranie aplikacji). Potem: bash rob.sh
python3 dzwiek.py; python3 dzwiek.py story; mkdir -p out/f out/g
for r in "0 222" "222 444" "444 666" "666 900"; do node render.js $r 1 out/f & done; wait
cp out/f/*.jpg out/g/; for r in "785 830" "830 876"; do STORY=1 node render.js $r 1 out/g & done; wait
k(){ ffmpeg -v error -y -framerate 30 -i out/$1/%04d.jpg -i out/$2.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 17 -preset medium -t $4 -c:a aac -b:a 192k -movflags +faststart ../../wideo/$3.mp4; }
k f mix REKLAMA_WARSZTAT_APLIKACJA 30; k g mix_story STORY_WARSZTAT_APLIKACJA 29.2; echo gotowe
