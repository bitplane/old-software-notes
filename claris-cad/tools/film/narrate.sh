#!/usr/bin/env bash
set -euo pipefail
if (( $# != 2 )); then
    echo 'Usage: narrate.sh /path/to/shared/voice/speak WORK_FOLDER' >&2
    exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
mkdir -p "$2/audio"
while IFS=$'\t' read -r cue seconds line; do
    "$1" "$2/audio/$cue.wav" "$line" 1.06
done < "$here/script.tsv"
