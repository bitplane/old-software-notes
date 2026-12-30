#!/bin/bash
# speak the lines named as arguments again, then rewrite voice/len.tsv
cd "$(dirname "$(readlink -f "$0")")/.."
shop=${SHOP:-~/oldcad-data}
for id in "$@"; do
  text=$(grep -P "^$id\t" tools/lines.tsv | cut -f2)
  nice timeout 120 "$shop/shared/voice/speak" "voice/$id.wav" "$text" 1.09 >/dev/null 2>&1 </dev/null
done
: > voice/len.tsv
while IFS=$'\t' read -r id text; do printf '%s\t%s\n' "$id" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice/$id.wav)" >> voice/len.tsv; done < tools/lines.tsv
