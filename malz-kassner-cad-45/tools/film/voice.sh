#!/bin/bash
# SHOP=workshop bash tools/voice.sh : one wav per line of script.txt
W=$(cd "$(dirname "$0")/.." && pwd)
while IFS='|' read -r id text; do
  [ -f $W/voice/$id.wav ] || timeout 120 "${SHOP:?workshop root}"/shared/voice/speak $W/voice/$id.wav "$text" >/dev/null 2>&1 < /dev/null || echo FAIL $id
done < $W/tools/script.txt
