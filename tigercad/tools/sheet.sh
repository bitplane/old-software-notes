#!/bin/bash
# inside box: sheet.sh OUT name... : montage of screenshots at half size
. ${W:-$HOME/work/tigercad}/tools/lib.sh; cd $W/shots; out=$1; shift
f=(); for n in "$@"; do f+=($n.png); done
montage -label %t "${f[@]}" -resize 512x384 -tile 2x -geometry +3+3 $out.png
