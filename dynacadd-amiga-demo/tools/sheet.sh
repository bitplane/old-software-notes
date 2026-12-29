#!/bin/bash
# sheet.sh NAME shot1 shot2 ... : labelled sheet of the Amiga screen from shots/r2/*.png, 2 columns
W=$(cd "$(dirname "$0")" && pwd); n=$1; shift; cd $W/shots/r2
args=(); for s in "$@"; do args+=(\( $s.png -crop 818x641+127+69 +repage -set label "$s" \)); done
montage "${args[@]}" -pointsize 20 -tile ${C:-2}x -geometry 640x501+3+3 ../$n.png
