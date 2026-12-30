#!/bin/bash
# voice.sh SCRIPT.tsv OUTDIR - one WAV per cue
mkdir -p "$2"
while IFS=$'\t' read -r id text; do timeout 120 $(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)/shared/voice/speak "$2/$id.wav" "$text" </dev/null >"$2/$id.txt" 2>&1 || echo "FAIL $id"; done < "$1"
