#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "Usage: narrate.sh WORKSHOP TAKE_FOLDER" >&2
    exit 2
fi
script_dir=$(dirname "$(realpath "$0")")
mkdir -p "$2/voice"
while IFS='|' read -r cue words; do
    cue=${cue% }
    "$1/shared/voice/speak" "$2/voice/$cue.wav" "${words# }" 1.06
done < "$script_dir/script.txt"
