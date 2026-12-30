#!/bin/bash
# speak.sh WORK LINES : from the workshop folder; makes WORK/voice/ID.wav for every "ID|text" line
mkdir -p "$1/voice"; cp "$2" "$1/voice/lines.txt"
while IFS='|' read -r id text; do timeout 300 shared/voice/speak "$1/voice/$id.wav" "$text" >/dev/null || echo FAIL $id; done < "$2"
