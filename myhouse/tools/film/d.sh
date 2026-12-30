#!/bin/bash
# in the box: d.sh NAME action...   c:X,Y m:X,Y dc:X,Y rc:X,Y k:KEY t:TEXT s:SEC ; then a half-size screenshot shots/NAME.png
W=$(dirname "$(dirname "$(readlink -f "$0")")"); export DISPLAY=:368; n=$1; shift
for a in "$@"; do v=${a#*:}; case $a in
 c:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool mousedown 1; sleep .15; xdotool mouseup 1;;
 dc:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool click --repeat 2 --delay 80 1;;
 rc:*) xdotool mousemove --sync ${v/,/ }; sleep .3; xdotool click 3;;
 m:*) xdotool mousemove --sync ${v/,/ };;
 k:*) xdotool key --delay 80 $v;;
 t:*) xdotool type --delay 80 -- "$v";;
 s:*) sleep $v;;
esac; sleep .4; done
import -window root $W/shots/$n.png
