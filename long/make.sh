#!/bin/bash
# ./make.sh EP : needs episodes/EP/tl.json, mix.wav and long_scenes.py -> videos/EP.mp4 (1920x1080)
set -e; cd "$(dirname "$0")"; D=../episodes/$1; S=$(python3 -c "import json;print(*[s[0] for s in json.load(open('$D/tl.json'))['T']])")
for s in $S; do [ -f $D/sc_$s.mp4 ] || echo $s; done | xargs -r -P2 -I{} python3 render.py $1 scene {}
for s in $S; do echo "file sc_$s.mp4"; done > $D/l.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2 -ar 48000 -c:a aac -b:a 192k -movflags +faststart ../videos/$1.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../videos/$1.mp4
