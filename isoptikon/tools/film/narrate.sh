#!/bin/bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
mkdir -p work/wavs
SPEAK=${ISO_SPEAK:-work/voice/speak}
while IFS='|' read -r chapter cue text extra; do
    [[ $chapter == "#"* || -z $chapter ]] && continue
    printf '%s\t' "$cue"
    timeout 30 "$SPEAK" "work/wavs/$cue.wav" "$text" "${ISO_LENGTH_SCALE:-1.17}"
done < plan/script.txt
