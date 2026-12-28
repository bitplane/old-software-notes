#!/usr/bin/env bash
set -euo pipefail

film=$(cd -- "$(dirname -- "$0")/.." && pwd)
speak=${DEEDPLOT_SPEAK:-$film/../../../../shared/voice/speak}
mkdir -p -- "$film/wavs"
while IFS=$'\t' read -r cue line; do
    "$speak" "$film/wavs/$cue.wav" "$line" 1.06
done < "$film/script.tsv"
