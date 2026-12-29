#!/bin/bash
# ui.sh SHOT "cmd;cmd;..."  cmds: c X Y (click) r X Y (right) d X Y (double) k KEYS  t TEXT  s SECS  drag X1 Y1 X2 Y2  m X Y
export DISPLAY=:198; W=$HOME/tmp/oc-learn-madori
IFS=';' read -ra A <<< "$2"
mv_() { xdotool mousemove $(($1-3)) $(($2-3)); sleep 0.1; xdotool mousemove $1 $2; sleep 0.2; }
SHOT=$1
for a in "${A[@]}"; do set -- $a; case $1 in
 c) mv_ $2 $3; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1;;
 r) mv_ $2 $3; xdotool mousedown 3; sleep 0.15; xdotool mouseup 3;;
 d) mv_ $2 $3; xdotool click --repeat 2 --delay 120 1;;
 m) mv_ $2 $3;;
 drag) mv_ $2 $3; xdotool mousedown 1; sleep 0.2; mv_ $4 $5; xdotool mouseup 1;;
 k) xdotool key --delay 150 $2;;
 t) b=${a# }; xdotool type --delay 80 "${b#t }";;
 s) sleep $2;;
 esac; sleep 0.25; done
import -window root $W/shots/$SHOT.png
xdotool search --onlyvisible --name . 2>/dev/null | while read i; do n=$(xdotool getwindowname $i); echo "$n | $(xdotool getwindowgeometry $i | tail -2 | tr -s '\n ' ' ')"; done
