#!/bin/bash
# run in the box: hidden display :362 (no window manager, so the emulator sits at 0,0) and Windows 3.1 in DOSBox-X
W=~/work/roadeng-early; SHOP=${SHOP:?set SHOP to the workshop folder}
xdpyinfo -display :362 >/dev/null 2>&1 || { setsid Xvfb :362 -screen 0 800x600x24 -nolisten tcp >$W/out/xvfb.log 2>&1 & echo "xvfb $!" >>$W/out/pids; sleep 2; }
setsid $SHOP/tools/sandbox --display 362 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy dosbox-x -conf $W/tools/dosbox.conf -nomenu >$W/out/dosbox.log 2>&1 &
echo "dosbox $!" >>$W/out/pids
sleep 20
export DISPLAY=:362
xdotool search --name DOSBox | while read w; do xdotool windowmove $w 0 0; done
sleep 1; xdotool mousemove 400 300 click 1; sleep 1
rm -f $W/out/pos
