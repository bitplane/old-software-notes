#!/bin/bash
# Drive it:  tools/box bash programs/multicad-atari/new/notes/tools/m.sh "c 88 9" "s NAME" ...
# Steps: D X1 Y1 X2 Y2 drag | m X Y move | c X Y left click | r X Y right click | k KEY | t TEXT | s NAME screenshot in work folder | w SECONDS
HERE=$(dirname "$(readlink -f "$0")"); W=${W:-$HOME/work/multicad-atari}; export DISPLAY=:${D:-125}
d() { python3 -I "$HERE/drive.py" --desktop "$W" $DISPLAY "$@"; }   # --desktop: it is a GEM program
for step in "$@"; do set -- $step
 case $1 in
  f) shift; for v in "$@"; do if [ "$v" != - ]; then xdotool key --delay 80 Escape; xdotool type --delay 90 -- "$v"; fi; xdotool key --delay 80 Tab; done;;
  save) xdotool key alt+s; sleep 2; xdotool key Escape; xdotool type --delay 90 -- "$2"; xdotool key Return; sleep 2;;
  load) xdotool key alt+l; sleep 2; xdotool key Escape; xdotool type --delay 90 -- "$2"; xdotool key Return; sleep 3;;
  clear) d move 88 9; d click 106 27; sleep 1.5; xdotool key Return;;
  down) xdotool mousedown ${2:-1};; up) xdotool mouseup ${2:-1};;
  D) d move $2 $3; xdotool mousedown 1; sleep 0.3; d move $4 $5; sleep 0.3; xdotool mouseup 1;;
  m) d move $2 $3;; c) d click $2 $3;; r) d click $2 $3 3;;
  k) xdotool key --delay 80 $2;; t) xdotool type --delay 90 -- "$2";;
  s) import -window root "$W/$2.png";; w) sleep $2;;
 esac; sleep 0.35
done
