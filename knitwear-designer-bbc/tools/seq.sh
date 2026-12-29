#!/bin/bash
# seq.sh OUT ITEM... : run k.sh items, then make a half-size sheet of the p: screenshots as shots/OUT.png
. "$(dirname "$0")/env.sh"
out=$1; shift
bash "$(dirname "$0")/k.sh" "$@"
l=(); for a in "$@"; do case $a in p:*) l+=($W/shots/${a#p:}.png);; esac; done
python3 -I "$(dirname "$0")/sheet.py" $W/shots/$out.png "${l[@]}"
