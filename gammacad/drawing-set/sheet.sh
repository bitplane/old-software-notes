#!/bin/bash
# sheet.sh OUT NAMES... - contact sheet of shots/NAME.png, cut to the drawing area
cd ~/work/gammacad; o=$1; shift; l=(); for n in "$@"; do l+=(-label $n "shots/$n.png[864x664+40+82]"); done
montage "${l[@]}" -geometry 288x221+3+3 -tile 5x shots/$o.png
