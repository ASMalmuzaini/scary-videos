#!/bin/bash
# ./make.sh EP : narration must exist (engine/vo.py). Films, mixes, writes ../videos/EP.mp4
set -e; D=../episodes/$1; python3 audio.py $1; node film.mjs $1 film </dev/null
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $D/l.txt -i $D/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2 -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart ../videos/$1.mp4
rm -f $D/part*.mp4 $D/l.txt; ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../videos/$1.mp4
