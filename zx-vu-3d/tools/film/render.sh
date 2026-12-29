#!/bin/bash
cd ~/work/zx-vu-3d
for i in 0 1 2 3; do nice -n 10 timeout 3000 python3 -u edit.py $i 4 > build/edit$i.log 2>&1 & done; wait
printf "file 'part%d.mp4'\n" 0 1 2 3 > build/list.txt
nice ffmpeg -y -v error -f concat -i build/list.txt -c copy build/picture.mp4
nice -n 10 ffmpeg -y -v error -i build/picture.mp4 -i build/voice.wav -map 0:v -map 1:a -c:v copy -af "volume=0.25dB,alimiter=limit=0.66:level=false,aresample=48000" -c:a aac -b:a 160k -ac 2 -movflags +faststart -shortest out/zx-vu-3d.mp4
grep -h . build/edit*.log | grep -vE '^a[0-9]+ '
echo RENDERED
