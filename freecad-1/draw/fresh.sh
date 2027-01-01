#!/bin/bash
# fresh.sh [start|stop|nap|wake] - in the box: hidden display :532, and freeCAD 1 in the sandbox. Only our own processes (by number).
W=~/work/freecad-1; cd $W; SHOP=${SHOP:?set it to the workshop folder}
tree() { local p=$1 c; echo $p; for c in $(cat /proc/$p/task/*/children 2>/dev/null); do tree $c; done; }
ours() { [ -f app.pid ] && [ -d /proc/$(cat app.pid) ] && grep -q oc-data-freecad-1 /proc/$(cat app.pid)/cmdline && tree $(cat app.pid); }
stop() { p=$(ours); [ "$p" ] && { kill -CONT $p 2>/dev/null; kill $p 2>/dev/null; sleep 1.5; p=$(ours); [ "$p" ] && kill -9 $p 2>/dev/null; }; : ; }
case ${1-start} in
 stop) stop; exit;;
 nap) p=$(ours); [ "$p" ] && kill -STOP $p; exit 0;;
 wake) p=$(ours); [ "$p" ] && kill -CONT $p; exit 0;;
esac
export DISPLAY=:532
if ! xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :532 -screen 0 1450x1000x24 -nolisten tcp -extension MIT-SHM </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid
  for i in $(seq 50); do xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
fi
[ -f wm.pid ] && [ -d /proc/$(cat wm.pid) ] && grep -q openbox /proc/$(cat wm.pid)/cmdline || { setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep .5; }
stop
WINEPREFIX=$W/pfx WINEDEBUG=-all setsid $SHOP/tools/sandbox --display 532 $W -- /opt/wine-stable/bin/wine explorer /desktop=cad,1400x960 'C:\freecad\freeCAD1.exe' 'C:\freecad\freeCAD1.im' </dev/null >wine.log 2>&1 &
echo $! > app.pid
for i in $(seq 60); do sleep .5; xdotool search --name freeCAD >/dev/null 2>&1 && break; done
sleep ${BOOT:-6}
