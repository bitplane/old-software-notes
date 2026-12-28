#!/usr/bin/env bash
set -euo pipefail
script=${1:?Pass script.txt}
output=${2:?Pass the WAV directory}
speak=${3:?Pass the workshop shared/voice/speak path}
mkdir -p "$output"
while IFS='|' read -r time line; do
    [[ -n $line ]] || continue
    time=${time% }
    line=${line# }
    printf '%s  ' "$time"
    "$speak" "$output/$time.wav" "$line" 1.06
done < "$script"
