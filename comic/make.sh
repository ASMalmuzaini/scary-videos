#!/bin/bash
# ./make.sh EP : needs episodes/EP/tl.json, mix.wav and comic_scenes.py -> videos/EP-comic.mp4
set -e; D=../episodes/$1; S=$(python3 -c "import json;print(*[s[0] for s in json.load(open('$D/tl.json'))['T']])")
printf '%s\n' $S | xargs -P2 -I{} python3 render.py $1 scene {}
for s in $S; do echo "file sc_$s.mp4"; done > $D/l.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 24 -preset veryfast -pix_fmt yuv420p -maxrate 9M -bufsize 18M -af loudnorm=I=-14:TP=-1.2 -ar 48000 -c:a aac -b:a 160k -movflags +faststart ../videos/$1-comic.mp4
rm -f $D/sc_*.mp4 $D/l.txt; ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../videos/$1-comic.mp4
