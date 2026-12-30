# render.sh (put your take for TAKE): all pieces, join with the sound, list still stretches
for q in 0 1 2 3; do nice -n 10 timeout 900 python3 tools/cut.py TAKE x part $q 4 > part$q.log 2>&1 & done; wait; cat part?.log
nice -n 10 timeout 600 python3 tools/cut.py TAKE out/film.mp4
ffmpeg -hide_banner -nostats -i out/film.mp4 -vf freezedetect=n=0.001:d=4 -map 0:v -f null - 2>&1 | grep -E "freeze_(start|duration)" | awk '{print $NF}' | paste - -
