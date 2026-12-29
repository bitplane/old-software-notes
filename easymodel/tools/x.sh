#!/bin/bash
# drive: tools/box bash .../scripts/x.sh 'click X Y [button]' 'key ctrl+s' 'type text' 'sleep 1' 'shot NAME' 'move X Y' 'drag X1 Y1 X2 Y2' 'wins'
export DISPLAY=:${D:-118}; W=${W:-$HOME/work/easymodel}; mkdir -p $W/shots
for a in "$@"; do set -- $a; c=$1; shift
 case $c in
  click) xdotool mousemove $1 $2; sleep .15; xdotool mousedown ${3:-1}; sleep .1; xdotool mouseup ${3:-1};;
  move) xdotool mousemove $1 $2;;
  dbl) xdotool mousemove $1 $2; sleep .15; xdotool click --repeat 2 --delay 80 1;;
  drag) xdotool mousemove $1 $2; sleep .2; xdotool mousedown ${5:-1}; sleep .2; xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep .1; xdotool mousemove $3 $4; sleep .3; xdotool mouseup ${5:-1};;
  key) xdotool key --delay 100 "$@";;
  type) xdotool type --delay 80 -- "${a#type }";;
  sleep) sleep $1;;
  shot) import -window root $W/shots/$1.png;;
  wins) xdotool search --onlyvisible --name . 2>/dev/null | while read i; do echo "$i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tr '\n' ' ')"; done;;
 esac
 sleep .3
done
