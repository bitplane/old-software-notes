#!/bin/bash
W=$(dirname "$(dirname "$(readlink -f "$0")")")
while IFS=$'\t' read -r id text; do timeout 120 "${SHOP:?set SHOP to the workshop folder}"/shared/voice/speak $W/voice/$id.wav "$text" </dev/null | cut -c1-20 | sed "s/^/$id /"; done < $W/t/script.tsv
