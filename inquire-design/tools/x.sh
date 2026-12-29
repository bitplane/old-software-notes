#!/bin/bash
# x.sh "c X Y" "k ctrl+s" "t text" "w 2" "s name" "d X Y" "r X Y" "drag X1 Y1 X2 Y2" : drive :121 (run in box)
export DISPLAY=:121
cd ~/work/inquire-design
for a in "$@"; do [ -z "$NOREM" ] && NOREM=1 bash scripts/dismiss.sh
 set -- $a; op=$1; shift
case $op in
 c) xdotool mousemove $1 $2; sleep .3; xdotool mousedown 1; sleep .15; xdotool mouseup 1; sleep .5;;
 r) xdotool mousemove $1 $2; sleep .3; xdotool click 3; sleep .5;;
 d) xdotool mousemove $1 $2 click --repeat 2 --delay 120 1; sleep .5;;
 m) xdotool mousemove $1 $2; sleep .5;;
 drag) xdotool mousemove $1 $2; sleep .3; xdotool mousedown 1; sleep .2; xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep .2; xdotool mousemove $3 $4; sleep .3; xdotool mouseup 1; sleep .6;;
 k) xdotool key "$@"; sleep .6;;
 t) xdotool type --delay 60 "${a#t }"; sleep .5;;
 w) sleep $1;;
 s) import -window root shots/$1.png;;
esac; done
