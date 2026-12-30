#!/bin/bash
# voice.sh WORK WORKSHOP : one wav per script line
while IFS=$'\t' read -r n t; do timeout 120 "$2/shared/voice/speak" "$1/voice/$n.wav" "$t" >/dev/null 2>&1 || echo FAIL $n; done < "$1/script.txt"
