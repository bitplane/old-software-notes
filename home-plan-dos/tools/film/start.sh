#!/bin/bash
# start.sh  - hidden display and DOSBox-X with Home Plan 3.1 (run inside the box)
W=~/work/home-plan-dos; D=322; SHOP=~/oldcad-data
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 800x600x24 >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 2; }
cat > $W/conf/hp.conf <<C
[sdl]
autolock=true
output=surface
[dosbox]
machine=svga_s3
memsize=16
[render]
aspect=false
scaler=none
[cpu]
cputype=pentium
cycles=fixed 120000
[autoexec]
mount c $W/hd/home31
c:
C
setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/conf/hp.conf -nomenu >$W/dbx.log 2>&1 & echo $! >$W/dbx.pid
sleep 6
