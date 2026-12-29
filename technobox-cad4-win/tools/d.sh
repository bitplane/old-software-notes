#!/bin/bash
# d.sh: drive the guest. Takes any number of actions in one call:
#   c X Y (click) | r X Y (right click) | dd X Y (double click) | m X Y (move) | k KEY (xdotool key name)
#   t 'TEXT' (type) | w SECONDS | s NAME (screenshot to $W/shots/NAME.png)
#   drag X1 Y1 X2 Y2 | sc X Y (shift+click) | cc X Y (ctrl+click)
# X Y are guest screen dots (800x600; needs MouseSpeed=0 in WIN.INI and sensitivity=100).
W=${W:-$HOME/tmp/oc-try-technobox-cad4-win}; export DISPLAY=:${D:-2734}
# where the guest picture sits inside the 1024x768 X screen
CROP=${CROP:-800x600+192+163}
step_() { xdotool mousemove_relative -- $1 $2; sleep .03; }
mv_() { for i in $(seq 25); do step_ -40 -40; done; sleep .2
  x=$1; y=$2
  while [ $x -gt 0 ] || [ $y -gt 0 ]; do a=$((x>20?20:x)); b=$((y>20?20:y)); step_ $a $b; x=$((x-a)); y=$((y-b)); done; sleep .3; }
btn() { xdotool mousedown $1; sleep .08; xdotool mouseup $1; sleep .4; }
while [ $# -gt 0 ]; do c=$1; shift
case $c in
 m) mv_ $1 $2; shift 2;;
 c) mv_ $1 $2; btn 1; shift 2;;
 r) mv_ $1 $2; btn 3; shift 2;;
 dd) mv_ $1 $2; xdotool mousedown 1; sleep .06; xdotool mouseup 1; sleep .1; xdotool mousedown 1; sleep .06; xdotool mouseup 1; sleep .5; shift 2;;
 sc) mv_ $1 $2; xdotool keydown Shift_L; sleep .1; btn 1; xdotool keyup Shift_L; shift 2;;
 cc) mv_ $1 $2; xdotool keydown Control_L; sleep .1; btn 1; xdotool keyup Control_L; shift 2;;
 drag) mv_ $1 $2; xdotool mousedown 1; sleep .2; dx=$(($3-$1)); dy=$(($4-$2))
   for i in $(seq 20); do step_ $((dx*i/20-dx*(i-1)/20)) $((dy*i/20-dy*(i-1)/20)); done; sleep .2; xdotool mouseup 1; sleep .4; shift 4;;
 k) xdotool key --delay 80 $1; sleep .35; shift;;
 t) xdotool type --delay 90 -- "$1"; sleep .4; shift;;
 w) sleep $1; shift;;
 s) sleep .4; import -window root -crop $CROP +repage $W/shots/$1.png; shift;;
 *) echo "unknown action $c" >&2; exit 1;;
esac; done
