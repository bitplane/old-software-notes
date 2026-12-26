#!/usr/bin/env bash
set -euo pipefail
repo=${1:?Supply the oldcad-data directory}
output=${2:?Supply the capture output directory}
here=$(cd "$(dirname "$0")" && pwd -P)
script="$here/script.txt"
[[ -f "$script" ]] || script="$here/../script.txt"
mkdir -p "$output/voice"
while IFS='|' read -r id framing seconds prose; do
    [[ "$id" =~ ^[0-9][0-9]$ ]] || continue
    prose=${prose# }
    printf '%s ' "$id"
    "$repo/shared/voice/speak" "$output/voice/$id.wav" "$prose" 1.13
done < "$script"
