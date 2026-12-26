#!/usr/bin/env bash
set -euo pipefail
script=$(cd "$(dirname "$0")" && pwd -P)
speak=${1:?Supply the workshop speak command}
work=${2:?Supply the private recording directory}
mkdir -p "$work/wavs"
while IFS='|' read -r cue framing line; do
    [[ -z $cue || $cue == \#* ]] && continue
    [[ -s $work/wavs/$cue.wav ]] && continue
    printf '%s\t' "$cue"
    "$speak" "$work/wavs/$cue.wav" "$line" 1.12
done < "$script/script.tsv"
