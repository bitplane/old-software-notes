#!/bin/bash
# run.sh PART : keep a copy of the drawing files as they were, then film the part
J=~/work/setra-piste; R=$J/wine/drive_c/routes
mkdir -p $J/snaps; [ -d $J/snaps/$1 ] || cp -a $R $J/snaps/$1
timeout 560 ~/oldcad-data/tools/box python3 $J/tools/film.py $J $1 2>&1 | grep -v "X Error\|opcode\|Resource id\|erial number" | tail -${2-25}
cd $J/shots; montage -label %t -pointsize 22 $(ls -tr [a-hz][0-9][0-9].png 2>/dev/null | grep "^$3") -tile 4x -geometry 480x+3+3 $J/shots/sheet_$1.png
