#!/bin/bash
# voice.sh SCRIPT OUTDIR - one WAV per "NN | text" line, in the narrator voice (run inside the box)
S=${OLDCAD_DATA:?set it to the workshop folder}; mkdir -p "$2"
while IFS='|' read -r n t; do n=${n// /}; [ -n "$n" ] || continue; echo -n "$n "; timeout 120 $S/shared/voice/speak "$2/$n.wav" "${t# }" 1.1 | cut -c1-12; done < "$1"
