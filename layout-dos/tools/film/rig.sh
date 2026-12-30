#!/bin/bash
# rig.sh start|stop  - run inside tools/box. Starts Xvfb :300 and DOSBox-X with LayOut's folder as C:
W=${WORK:?the job's work folder}; D=300; SHOP=${SHOP:?the workshop}
case $1 in
 start) n=${2:-shop}
  [ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; }
  cat > $W/conf/dbx.conf <<C
[sdl]
autolock=false
clipboard_mouse_button=none
middle_unlock=none
output=surface
showmenu=false
[dosbox]
machine=svga_s3
memsize=16
[render]
aspect=false
scaler=none
[cpu]
cputype=pentium
cycles=20000
[autoexec]
mount c $W/hd/$n
c:
date 10/14/1993
time 07:30:00
cls
C
  setsid timeout 3600 $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/conf/dbx.conf -nomenu >$W/dbx.log 2>&1 & echo $! >$W/dbx.pid; sleep 5; DISPLAY=:$D xdotool mousemove 300 200;;
 stop) [ -f $W/dbx.pid ] && kill $(cat $W/dbx.pid) 2>/dev/null; sleep 1;;
 quit) kill $(cat $W/xvfb.pid);;
esac
