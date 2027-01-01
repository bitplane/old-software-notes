#!/bin/bash
# in the box: starts hidden display :539 and T-Square's PC in the sandbox
W=~/work/t-square; cd $W
export DISPLAY=:539
xdpyinfo -display :539 >/dev/null 2>&1 || { setsid Xvfb :539 -screen 0 1440x960x24 -nolisten tcp >xvfb.log 2>&1 < /dev/null & echo $! > xvfb.pid; sleep 1; }
setsid ${SHOP:?set SHOP to the workshop folder}/tools/sandbox --display 539 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy dosbox-x -conf $W/ts.conf -set "cpu cycles=fixed 25000" -c "mount c $W/c -freesize 20" -c "c:" > dosbox.log 2>&1 < /dev/null &
echo $! > sandbox.pid
for i in $(seq 60); do w=$(xdotool search --onlyvisible --class dosbox 2>/dev/null | head -1); [ -n "$w" ] && break; sleep .3; done
xdotool windowmove $w 0 0; xdotool windowfocus $w; sleep 4; echo started $w
