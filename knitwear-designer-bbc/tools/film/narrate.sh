#!/bin/bash
# voice every line of script.tsv into wavs/ (run on the host, outside the old program)
W=$(cd "$(dirname "$0")/.." && pwd)
while IFS=$'\t' read -r cue line; do
  ~/oldcad-data/shared/voice/speak "$W/wavs/$cue.wav" "$line" 1.04 </dev/null >/dev/null || echo FAIL $cue
done < "$W/scripts/script.tsv"
