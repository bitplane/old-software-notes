#!/bin/sh
# setv.sh X Y INDEX - set the drop-down whose arrow is at X,Y to its list entry number INDEX (0 = first):
# click in its box, PageUp to the first entry, then Down INDEX times (the screen redraws at each step).
export DISPLAY=:${DISP:-2570}
x=$(($1-26)); xdotool mousemove --sync $x $2; sleep .15; xdotool click 1; sleep .4
xdotool key --delay 150 Prior Prior Prior Prior Prior Prior Prior Prior Prior Prior; sleep .4
i=0; keys=""; while [ $i -lt $3 ]; do keys="$keys Down"; i=$((i+1)); done
[ -n "$keys" ] && xdotool key --delay 150 $keys; sleep .8
