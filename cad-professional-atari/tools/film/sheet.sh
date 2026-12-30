#!/bin/bash
# sheet.sh CUE...   last picture of each cue, on one sheet run/o.png
W=~/work/cad-professional-atari; L=()
for c in "$@"; do ffmpeg -v error -y -sseof -0.3 -i $W/take/$c.avi -update 1 $W/run/shots/$c.png; L+=($W/run/shots/$c.png); done
montage "${L[@]}" -geometry 640x400+3+3 -tile 2x $W/run/o.png
