#!/bin/bash
# run in the box: m.sh NAME [step ...] for DOSBox-X: "k KEYS", "c X Y" (click at screen point X Y inside the guest window at 0,0),
# "m X Y" move only, "dc X Y", "rc X Y", "t TEXT", "s SECONDS"; then screenshot shots/NAME.png
export DISPLAY=:131
n=$1; shift
goto() { for i in $(seq 20); do xdotool mousemove_relative -- -60 -60; sleep .03; done; local x=$1 y=$(($2>20?$2-20:0)) dx dy; while [ $x -gt 0 ] || [ $y -gt 0 ]; do dx=$((x>40?40:x)); dy=$((y>40?40:y)); xdotool mousemove_relative -- $dx $dy; x=$((x-dx)); y=$((y-dy)); sleep .03; done; sleep .25; }
btn() { xdotool mousedown $1; sleep .08; xdotool mouseup $1; }
for s in "$@"; do set -- $s; case $1 in
 k) shift; for key in "$@"; do xdotool keydown $key; sleep .08; xdotool keyup $key; sleep .15; done;;
 c) goto $2 $3; btn 1;;
 m) goto $2 $3;;
 dc) goto $2 $3; btn 1; sleep .1; btn 1;;
 rc) goto $2 $3; btn 3;;
 t) xdotool type --delay 100 -- "${s#t }";;
 s) sleep $2;;
esac; sleep .5; done
import -window root -crop 800x600+0+0 +repage ${W:-$HOME/work/roadeng-early}/shots/$n.png
