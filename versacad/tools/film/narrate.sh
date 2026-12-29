#!/usr/bin/env bash
set -euo pipefail
scripts=$(dirname "$(realpath "$0")")
work=${1:?work directory}
speak=${VC_SPEAK:-oldcad-data/shared/voice/speak}
mkdir -p "$work/voice"
tail -n +2 "$scripts/script.tsv" | while IFS=$'\t' read -r cue seconds line; do
    line=${line//VersaCAD/Versa Cad}
    "$speak" "$work/voice/$cue.wav" "$line" 1.03
done
