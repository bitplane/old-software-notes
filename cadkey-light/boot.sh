#!/bin/bash
# boot.sh [CYCLES] - in the box: Xvfb :531 and DOSBox-X running CADKEY (C: = c/), kept alive after this script ends.
W=~/work/cadkey-light; cd $W || exit 1; : "${SHOP:?set SHOP to the workshop folder}"
export SDL_AUDIODRIVER=dummy
if ! xdpyinfo -display :531 >/dev/null 2>&1; then setsid nohup Xvfb :531 -screen 0 1024x768x24 > s/xvfb.log 2>&1 & echo $! > s/xvfb.pid; for i in $(seq 50); do xdpyinfo -display :531 >/dev/null 2>&1 && break; sleep .2; done; fi
cp ck.conf s/ck.conf; sed -i 's/^title=.*/title=DOS/' s/ck.conf
setsid nohup $SHOP/tools/sandbox --display 531 $W -- dosbox-x -conf $W/s/ck.conf -set "cpu cycles=fixed ${1:-25000}" -c "mount c $W/c" -c "c:" -c "cadkey" > s/dosbox.log 2>&1 &
echo $! > s/sandbox.pid
sleep 6; w=$(DISPLAY=:531 xdotool search --onlyvisible --name . 2>/dev/null | head -1); [ -n "$w" ] && DISPLAY=:531 xdotool windowmove $w 0 0 windowfocus $w
DISPLAY=:531 import -window root shots/boot.png
