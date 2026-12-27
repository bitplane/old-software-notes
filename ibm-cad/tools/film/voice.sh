#!/usr/bin/env bash
# voice.sh narration.txt WAV_DIR WORKSHOP_DIR
set -euo pipefail
script=${1:?narration file}
wavs=${2:?output directory}
workshop=${3:?workshop directory}
mkdir -p "$wavs"
while IFS='|' read -r chapter cue offset line; do
    [[ $chapter == \#* || -z $chapter ]] && continue
    "$workshop/shared/voice/speak" "$wavs/$cue-$offset.wav" "$line" 1.09
done < "$script"
