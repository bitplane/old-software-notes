#!/usr/bin/env bash
set -euo pipefail
film=$(cd "$(dirname "$0")/.." && pwd)
shop=$(cd "$film/../../../.." && pwd)
out=${1:?give an output directory for the voice takes}
mkdir -p "$out"
while IFS=$'\t' read -r scene narration; do
    if [[ ! -s "$out/$scene.wav" ]]; then
        "$shop/shared/voice/speak" "$out/$scene.wav" "$narration"
    fi
done < "$film/plan/narration.tsv"
