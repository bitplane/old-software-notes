#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")" && pwd -P)
workshop=$1
work=$2
mkdir -p -- "$work/voice"
while IFS=$'\t' read -r cue words; do
    "$workshop/shared/voice/speak" "$work/voice/$cue.wav" "$words" 1.13
done < "$script_dir/../script.txt"
