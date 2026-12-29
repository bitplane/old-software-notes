#!/bin/bash
# sheet.sh OUT name... : crop the Amiga screen from shots and tile them 2 wide
S=${J:-$HOME/work/draw4d-pro/amiga}/shots; o=$1; shift
f=(); for n in "$@"; do f+=(-label "$n" "$S/$n.png[920x530+50+40]"); done
montage "${f[@]}" -tile 2x -geometry 690x398+4+4 "$S/$o.png"
