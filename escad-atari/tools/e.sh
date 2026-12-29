#!/bin/bash
# e.sh sheetname CMD... : drive, then tile the listed s: shots into one sheet at half size
cd "${WORKSHOP:?set WORKSHOP to the workshop folder}"; S=$HOME/work/escad-atari/run/shots; n=$1; shift
python3 -I programs/escad-atari/new/notes/tools/drive.py "$@"
f=(); for c in "$@"; do case $c in s:*) x=${c#s:}; f+=($S/${x%%,*}.png);; esac; done
[ ${#f[@]} -gt 0 ] && montage -label %t -pointsize 14 "${f[@]}" -tile 2x -geometry 480x300+3+3 $S/_$n.png
