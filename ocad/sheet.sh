#!/bin/bash
# sheet.sh OUT NAME... - contact sheet of shots/mk-NAME.png (map part only)
cd ~/work/ocad/shots; o=$1; shift; a=(); for n in "$@"; do a+=(-label $n mk-$n.png); done
montage -crop 884x720+10+94 "${a[@]}" -tile 4x -geometry 400x325+3+3 -pointsize 16 $o.png
