#!/bin/bash
# run in the box: start the display (if it isn't up), then Windows 3.1 with RoadEng, and put the window at 0,0
W=${W:-$HOME/work/roadeng-early}; export W
d=$(dirname "$(readlink -f "$0")")
xdpyinfo -display :131 >/dev/null 2>&1 || bash "$d/x.sh" || exit 1
bash "$d/dos.sh"; sleep 25
export DISPLAY=:131
xdotool search --name DOSBox-X | while read w; do xdotool windowmove $w 0 0; done
sleep 1; xdotool mousemove 400 300 click 1; sleep 1
