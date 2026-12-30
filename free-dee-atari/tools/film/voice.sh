#!/bin/bash
# voice.sh SCRIPT.txt OUTDIR : one WAV per cue in the narrator voice, 3 at a time; skips lines already spoken
S=~/oldcad-data/shared/voice/speak; mkdir -p "$2"
while IFS='|' read -r c t; do c=${c// /}; t=${t# }; [ "$(cat "$2/$c.txt" 2>/dev/null)" = "$t" ] && continue
 while [ "$(jobs -rp | wc -l)" -ge 3 ]; do sleep .3; done
 { "$S" "$2/$c.wav" "$t" ${SCALE:-1.0} > "$2/$c.log" && printf '%s' "$t" > "$2/$c.txt"; } &
done < "$1"; wait
for f in "$2"/*.log; do echo "$(basename "$f" .log) $(cut -c1-300 "$f")"; done
