#!/bin/bash
# narrate.sh : one WAV per line of script.txt
W=~/work/drafix-atari
while IFS='|' read -r id text; do id=${id// /}; $(cd "$(dirname "$0")/../../../../.." && pwd)/shared/voice/speak $W/voice/$id.wav "${text# }" 1.12 >/dev/null 2>&1; printf '%s %s\n' $id $(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/voice/$id.wav); done < $W/script.txt | tee $W/voice/lengths.txt | awk '{s+=$2; print} END {print "sum", s}'
