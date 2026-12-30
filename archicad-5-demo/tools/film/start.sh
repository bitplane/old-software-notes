#!/bin/bash
# tools/box timeout 120 bash start.sh : stop mine, start display :367 (1280x720), ArchiCAD in the sandbox, fit the window
W=~/work/archicad-5-demo; S=${SHOP:?set SHOP to the workshop root}; export DISPLAY=:367
bash $W/scripts/stop.sh; sleep 1
setsid Xvfb :367 -screen 0 1280x720x24 -nolisten tcp -extension MIT-SHM >$W/scripts/xvfb.log 2>&1 &
echo $! > $W/scripts/xvfb.pid; sleep 2
setsid openbox >$W/scripts/openbox.log 2>&1 &
echo $! > $W/scripts/openbox.pid; sleep 1
export WINEPREFIX=$W/wine WINEDEBUG=-all LANG=pl_PL.UTF-8 LC_ALL=pl_PL.UTF-8
setsid $S/tools/sandbox --display 367 $W -- bash -c 'cp -a '"$W"'/wine2 /tmp/wp; fallocate -l 200M /tmp/ballast; export WINEPREFIX=/tmp/wp; wine "$@"; wineserver -w' bash 'C:\ArchiCAD 5.NEW\ArchiCAD.exe' >$W/scripts/run.log 2>&1 </dev/null &
echo $! > $W/scripts/sandbox.pid
sleep 34; import -window root $W/shots/start.png
