#!/bin/bash
# inside tools/box: sess.sh up | down | app | stopapp
W=~/work/tigercad; N=${N:-1730}; export DISPLAY=:$N WINEPREFIX=$W/prefix WINEDEBUG=-all
S=${SHOP:?set SHOP to the workshop folder}
cd $W
case $1 in
 up) [ -S /tmp/.X11-unix/X$N ] && { echo display in use; exit 1; }
   setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1.5;;
 app) setsid $S/tools/sandbox --display $N $W -- bash -c 'cd $WINEPREFIX/drive_c/draw; wine explorer /desktop=cad,1024x768 "C:\Program Files (x86)\TigerCad\tigercad.exe" "$@"; wineserver -w' _ "${@:2}" >app.log 2>&1 </dev/null & echo $! >app.pid
   for i in $(seq 280); do xdotool search --onlyvisible --name 'TigerCad from' >/dev/null 2>&1 && break; sleep .25; done; sleep 1
   xdotool mousemove 690 516 click 1; for i in $(seq 40); do xdotool search --onlyvisible --name '^TigerCad Help$' >/dev/null 2>&1 && break; sleep .25; done; sleep 1.5
   xdotool mousemove 800 316 click 1; sleep .3; xdotool key alt+F4; sleep 1;;
 stopapp) kill $(cat app.pid); sleep 2;;
 down) kill $(cat xvfb.pid);;
esac
