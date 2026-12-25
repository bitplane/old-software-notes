#!/bin/bash
# hand.sh - the pointer at normal hand speed, with a clock; source it after lib.sh. Positions in millimetres of paper in the opening view.
T0=$(date +%s.%N); HX=640; HY=480
clock() { printf '%6.1f s  %s\n' $(echo "$(date +%s.%N)-$T0" | bc) "$*"; }
glide() { local i x=$1 y=$2 n=14; for i in $(seq $n); do xdotool mousemove $((HX+(x-HX)*i/n)) $((HY+(y-HY)*i/n)); sleep .035; done; HX=$x; HY=$y; sleep .22; }      # about 0.7 s
mm() { python3 -c "print('%d %d'%(373.4+2.73*($1), 126.25-2.725*($2)))"; }
hc() { local q; for q in "$@"; do glide $(mm ${q%,*} ${q#*,}); xdotool click 1; sleep .3; done; }        # click at millimetres
hs() { local q; for q in "$@"; do glide ${q%,*} ${q#*,}; xdotool click 1; sleep .3; done; }              # click at screen positions
hr() { glide 900 800; xdotool click 3; sleep .5; }
ht() { xdotool type --delay 110 -- "$1"; sleep .2; }
hm() { glide $1 37; xdotool click 1; sleep .35; glide $2 $3; [ "$4" ] && { sleep .35; xdotool click 1; sleep .3; glide $4 $5; }; xdotool click 1; sleep .45; }     # menu at x, item, sub item
