#!/bin/bash
# voices.sh - on the host: speak every line of W/script.txt (id<TAB>text) into W/voice/ID.wav
W=${W:-$(cd "$(dirname "$0")/.." && pwd)}; V=${SPEAK:-${SHOP:?set SHOP to the workshop folder}/shared/voice/speak}
while IFS=$'\t' read -r id text; do $V "$W/voice/$id.wav" "$text" </dev/null | head -1; done < "$W/script.txt"
