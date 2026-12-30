#!/bin/bash
# outside the box: voice.sh SCRIPT OUTDIR: one wav a line, four at a time (OLDCAD = the workshop's folder)
grep ' | ' "$1" | while IFS= read -r l; do printf '%s\0%s\0' "$2/${l%% | *}.wav" "${l#* | }"; done | xargs -0 -n2 -P4 "${OLDCAD:?}/shared/voice/speak"
