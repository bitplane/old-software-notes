#!/bin/bash
# start.sh [C:\path\FILE.FEM] - display, window manager and CADRE in a Wine desktop, boxed without network
. ~/work/cadre/s/env.sh; cd $W
[ -S /tmp/.X11-unix/X536 ] || { setsid Xvfb :536 -screen 0 1450x1000x24 -nolisten tcp -extension MIT-SHM </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1; }
[ -f wm.pid ] && kill -0 $(cat wm.pid) 2>/dev/null || { setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! >wm.pid; sleep .5; }
rm -f inwork
LANG=en_US.UTF-8 LD_LIBRARY_PATH=$P/lib32 WINEARCH=win32 WINEPREFIX=$W/pfx WINEDEBUG=${WD:-err+all,fixme-all} setsid $SHOP/tools/sandbox --display 536 $W -- nice $P/wine9/bin/wine explorer /desktop=cadre,1024x768 'C:\CADRE\CADRE.EXE' "$@" </dev/null >wine.log 2>&1 &
echo $! >cadre.pid
for i in $(seq 80); do xdotool search --onlyvisible --name "Wine Desktop" >/dev/null 2>&1 && break; sleep .5; done; sleep 4
