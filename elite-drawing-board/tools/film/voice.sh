#!/bin/bash
# speaks every line of script.json into voice/CUE.wav
W=$(dirname "$(dirname "$(readlink -f "$0")")"); mkdir -p $W/voice
python3 -c "
import json,sys
for c,t,g in json.load(open('$W/tools/script.json')): print(c+'\t'+t)" | while IFS=$'\t' read -r c t; do
  if [ "$(cat $W/voice/$c.txt 2>/dev/null)" != "$t" ]; then ~/oldcad-data/shared/voice/speak $W/voice/$c.wav "$t" </dev/null 2>/dev/null | cut -c1-8 | sed "s/^/$c /"; printf %s "$t" > $W/voice/$c.txt; fi
done
