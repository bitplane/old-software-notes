#!/bin/bash
# start.sh : hidden display 392 and DOSBox-X in my folder (run in tools/box)
W=~/work/flash-cad; export DISPLAY=:392; SHOP=${WORKSHOP:?set WORKSHOP to the workshop folder}
[ -S /tmp/.X11-unix/X392 ] || { setsid Xvfb :392 -screen 0 1024x768x24 >$W/xvfb.log 2>&1 </dev/null & echo $! >$W/xvfb.pid; sleep 1.5; }
cat > $W/flash.conf <<C
[sdl]
autolock=false
output=surface
showmenu=false
quit warning=false
[dosbox]
machine=svga_s3
memsize=16
[render]
aspect=false
scaler=none
[cpu]
cputype=pentium
cycles=30000
[dos]
int33=false
[autoexec]
mount c $W/hd
mount d $W/un
c:
C
setsid $SHOP/tools/sandbox --display 392 $W -- dosbox-x -conf $W/flash.conf -nomenu >$W/dbx.log 2>&1 </dev/null & echo $! >$W/dbx.pid
sleep 8; xdotool mousemove 300 200
