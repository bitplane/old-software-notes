#!/usr/bin/env bash
set -euo pipefail
work=${1:?Supply your private work directory}
archive=${2:?Supply the workshop root}
script_dir=$(cd -- "$(dirname -- "$0")" && pwd -P)
mkdir -p "$work/voice"
while IFS=$'\t' read -r cue text; do
    "$archive/shared/voice/speak" "$work/voice/$cue.wav" "${text//|/ }" 1.16
    if [[ $text == *'|'* ]]; then
        "$archive/shared/voice/speak" "$work/voice/$cue-a.wav" "${text%%|*}" 1.16
        "$archive/shared/voice/speak" "$work/voice/$cue-b.wav" "${text#*|}" 1.16
    fi
done < "$script_dir/narration.tsv"
