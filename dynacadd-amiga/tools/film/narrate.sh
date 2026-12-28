#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 2 ]]; then echo "Usage: $0 WORKSHOP_DIRECTORY AUDIO_DIRECTORY" >&2; exit 2; fi
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
tail -n +2 "$here/../script.tsv" | while IFS=$'\t' read -r shot seconds framing words; do
    "$1/shared/voice/speak" "$2/$shot.wav" "${words//DynaCADD/Dye-nuh-Cadd}" 1.02
done
