#!/bin/bash
# start.sh [PROGRAM] - (in the box) display :541, window manager, the sandboxed Wine session; ids in fine/*.pid
W=~/work/megacad; cd $W/fine
export DISPLAY=:541
[ -S /tmp/.X11-unix/X541 ] || { setsid Xvfb :541 -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; }
for i in $(seq 50); do xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep 1
setsid "$SHOP/tools/sandbox" --display 541 $W -- bash fine/session.sh $1 </dev/null >sandbox.log 2>&1 & echo $! > sandbox.pid
