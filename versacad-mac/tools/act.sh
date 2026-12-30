#!/bin/bash
# act.sh SHOT ACTION... : actions on display :226, then screenshot shots/SHOT.png. Actions:
#   c:X,Y click   dc:X,Y double-click   m:X,Y move   drag:X1,Y1,X2,Y2   menu:X1,Y1,X2,Y2 (press on title, drag to item, release)
#   k:KEYS   t:TEXT   cmd:LETTER (Mac Command+letter)   s:SECONDS
export DISPLAY=:${D:-226}
mv_() { xdotool mousemove $1 $2; sleep 0.3; }
down() { xdotool mousedown 1; sleep 0.25; }
up() { xdotool mouseup 1; sleep 0.25; }
shot=$1; shift
W=$(xdotool search --name "Basilisk II" 2>/dev/null | tail -1); [ -n "$W" ] && xdotool windowactivate $W 2>/dev/null
for a in "$@"; do v=${a#*:}; IFS=, read -r x y x2 y2 <<<"$v"
 case $a in
  c:*) mv_ $x $y; down; up;;
  dc:*) mv_ $x $y; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1; sleep 0.08; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1;;
  m:*) mv_ $x $y;;
  drag:*|menu:*) mv_ $x $y; down; mv_ $(( (x+x2)/2 )) $(( (y+y2)/2 )); mv_ $x2 $y2; sleep 0.3; up;;
  hold:*) mv_ $x $y; down; mv_ $x $((y+20)); mv_ ${x2:-$x} ${y2:-$((y+30))};;
  k:*) xdotool key --delay 120 $v;;
  cmd:*) xdotool keydown ${CMDKEY:-Alt_L}; sleep 0.2; xdotool key $v; sleep 0.2; xdotool keyup ${CMDKEY:-Alt_L};;
  t:*) xdotool type --delay 120 -- "$v";;
  s:*) sleep $v;;
 esac; sleep 0.4
done
import -window root ~/work/versacad-mac/shots/$shot.png
