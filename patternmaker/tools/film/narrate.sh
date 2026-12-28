#!/usr/bin/env bash
set -euo pipefail

workshop=${1:?Supply the oldcad-data directory}
take=${2:?Supply the take directory}
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
mkdir -p -- "$take/voice"
while IFS= read -r line; do
    cue=${line%% | *}
    narration=${line#* | }
    "$workshop/shared/voice/speak" "$take/voice/$cue.wav" "$narration" 1.02
done < "$here/script.txt"
