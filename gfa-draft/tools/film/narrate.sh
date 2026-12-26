#!/usr/bin/env bash
set -euo pipefail
scripts=$(cd -- "$(dirname -- "$0")" && pwd)
workshop=${OLDCAD_DATA:-$(realpath "$scripts/../../../../..")}
out=${1:?Pass the output directory for WAV files}
mkdir -p -- "$out"
while IFS='|' read -r at cue text; do
    [[ $at == "#"* || -z $cue ]] && continue
    cue=${cue// /}
    [[ -s "$out/$cue.wav" ]] && continue
    "$workshop/shared/voice/speak" "$out/$cue.wav" "${text# }" 1.17
done < "$scripts/script.txt"
