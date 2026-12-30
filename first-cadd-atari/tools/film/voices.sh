#!/bin/bash
# inside tools/box: one WAV per line of script.txt into the work folder
T=$(dirname "$(readlink -f "$0")"); W=${FC_WORK:-~/work/first-cadd-atari}; D=$(cd "$T/../../../../.." && pwd)
mkdir -p $W/voice
while IFS='|' read -r n t; do timeout 120 $D/shared/voice/speak $W/voice/$n.wav "$t" </dev/null; done < $T/script.txt
