mkdir -p out/f; for r in "0 165" "165 330" "330 495" "495 657"; do node render.js $r 1 out/f & done; wait
ffmpeg -v error -y -framerate 30 -i out/f/%04d.jpg -i out/mix.wav -vf "format=yuv420p" -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart ../../wideo/STORY_WARSZTAT_FILMOW.mp4; echo gotowe
