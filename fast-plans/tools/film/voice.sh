#!/bin/bash
W=$(dirname "$(dirname "$(readlink -f "$0")")")
while IFS=$'\t' read -r id text; do timeout 120 ~/oldcad-data/shared/voice/speak $W/voice/$id.wav "$text" | cut -c1-7 | sed "s/^/$id /"; done < $W/t/script.tsv
