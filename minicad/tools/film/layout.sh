#!/bin/bash
# after start.sh: answers the printer message, fills the screen, puts the palettes in a column at the left
export DISPLAY=:350; cd "$(dirname "$0")"
W=$(xdotool search --name "^Initialization" | head -1); xdotool windowactivate $W; xdotool key Return; sleep 4
W=$(xdotool search --onlyvisible --name "^MiniCad DEMO" | head -1); xdotool windowsize $W 1024 576 windowmove $W 0 0; sleep 4
for w in $(xdotool search --onlyvisible --name ""); do g=$(xdotool getwindowgeometry $w | awk '/Geometry/{print $2}'); case $g in
 65x265) xdotool windowmove $w 4 66;; 65x133) xdotool windowmove $w 4 333;; 65x111) xdotool windowmove $w 4 466;; esac; sleep 0.1; done
sleep 2; import -window root shots/s1.png
