#!/bin/bash
# start.sh - inside the box: hidden display :523, window manager, Isoptikon in the sandbox, maximised
W=~/work/isoptikon; cd $W
[ -S /tmp/.X11-unix/X523 ] || { setsid Xvfb :523 -screen 0 1450x1000x24 -nolisten tcp -extension MIT-SHM </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 1; }
export DISPLAY=:523
[ -f wm.pid ] && [ -e /proc/$(cat wm.pid) ] || { setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep 1; }
WINEPREFIX=$W/box/pfx WINEDEBUG=-all setsid $SHOP/tools/sandbox --display 523 $W -- bash -c 'export FONTCONFIG_FILE="$1"; wine explorer /desktop=cad,1024x768 start /wait /d "C:\\ISOP" Isoptikon.exe; sleep 100000' x $W/box/fonts.conf </dev/null >wine.log 2>&1 &
echo $! > sand.pid
for i in $(seq 80); do xdotool search --onlyvisible --name "Isoptikon$" >/dev/null 2>&1 && break; sleep .5; done; sleep 2
xdotool search --onlyvisible --name "Isoptikon$" >/dev/null || { echo "did not start"; tail -5 wine.log; exit 1; }
xdotool mousemove 300 38; sleep .1; xdotool click --repeat 2 --delay 80 1; sleep 1
