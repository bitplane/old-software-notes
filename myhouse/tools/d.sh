#!/bin/bash
# tools/box bash d.sh NAME action...   drive :114. actions: c:X,Y (click) dc:X,Y (double) rc:X,Y  k:KEY  t:TEXT  s:SECONDS  m:X,Y (move)
W=$HOME/work/myhouse; export DISPLAY=:114; n=$1; shift
for a in "$@"; do v=${a#*:}; case $a in
 c:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool mousedown 1; sleep .15; xdotool mouseup 1;;
 dc:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool click --repeat 2 --delay 80 1;;
 rc:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool click 3;;
 m:*) xdotool mousemove --sync ${v/,/ };;
 k:*) xdotool key --delay 80 $v;;
 t:*) xdotool type --delay 80 "$v";;
 s:*) sleep $v;;
esac; sleep .5; done
mkdir -p $W/shots; import -window root $W/shots/$n.png
xdotool search --onlyvisible --name . getwindowname %@ 2>/dev/null | head -20
