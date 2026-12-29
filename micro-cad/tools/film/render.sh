#!/bin/bash
# tools/box bash render.sh : four parts side by side, then join them and add the narration.
B=~/work/micro-cad
mkdir -p $B/parts
pids=()
for i in 0 1 2 3; do
  timeout 3400 python3 -u $B/scripts/cut.py $B/cap/microcad_001.avi $B/parts/p$i.mp4 $i 4 > $B/parts/p$i.log 2>&1 & pids+=($!)
done
for p in "${pids[@]}"; do wait $p || { echo "a part failed"; exit 1; }; done
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > $B/parts/list.txt
timeout 900 nice -n 10 ffmpeg -v error -y -f concat -safe 0 -i $B/parts/list.txt -i $B/narration.wav -c:v copy \
  -af "loudnorm=I=-16.5:TP=-1.5:LRA=11" -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart $B/film.mp4 && echo joined
