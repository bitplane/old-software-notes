#!/bin/bash
# run in the box. Coordinates are points on the 800x600 guest screen.
# go X Y | click X Y | dbl X Y | rclick X Y | drag X1 Y1 X2 Y2 | key KEYS | type TEXT | sleep S | shot NAME
. "$(dirname "$0")/env.sh"
rel(){ local x=$1 y=$2; while [ $x -ne 0 ] || [ $y -ne 0 ]; do local dx=$(( x>$3?$3:(x<-$3?-$3:x) )) dy=$(( y>$3?$3:(y<-$3?-$3:y) )); xdotool mousemove_relative -- $dx $dy; sleep 0.12; x=$((x-dx)); y=$((y-dy)); done; }
go(){ for i in 1 2 3 4 5 6; do xdotool mousemove_relative -- -200 -200; sleep 0.12; done; sleep 0.1; rel $1 $2 100; sleep 0.2; }
press(){ xdotool mousedown ${1:-1}; sleep 0.08; xdotool mouseup ${1:-1}; }
while [ $# -gt 0 ]; do
  case $1 in
    go) go $2 $3; shift 3;;
    click) go $2 $3; press; sleep 0.6; shift 3;;
    rclick) go $2 $3; press 3; sleep 0.6; shift 3;;
    dbl) go $2 $3; press; sleep 0.1; press; sleep 0.8; shift 3;;
    drag) go $2 $3; xdotool mousedown 1; sleep 0.15; rel $(($4-$2)) $(($5-$3)) 20; sleep 0.2; xdotool mouseup 1; sleep 0.6; shift 5;;
    key) xdotool key --delay 120 $2; sleep 0.6; shift 2;;
    type) xdotool type --delay 100 "$2"; sleep 0.4; shift 2;;
    sleep) sleep $2; shift 2;;
    shot) import -window root -crop 800x600+0+0 +repage $W/shots/$2.png; shift 2;;
    *) echo "bad $1"; exit 1;;
  esac
done
