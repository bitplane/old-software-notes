#!/bin/bash
# inside the box: (re)start the MiniCAD 7 demo on display 350, 1024x576, from the Wine folder of the try job
W=$(dirname "$(readlink -f "$0")"); J=$W/../oc-try-minicad; cd $W   # J: the folder with the working Wine prefix
[ -f sandbox.pid ] && kill $(cat sandbox.pid) 2>/dev/null && sleep 4
if [ ! -S /tmp/.X11-unix/X350 ]; then
  setsid Xvfb :350 -screen 0 1024x576x24 -nolisten tcp -extension MIT-SHM > xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 3
  DISPLAY=:350 setsid openbox > openbox.log 2>&1 & echo $! > openbox.pid; sleep 2
fi
export DISPLAY=:350 WINEPREFIX=$J/prefix WINEDEBUG=-all
setsid ~/oldcad-data/tools/sandbox --display 350 $J -- bash -c 'J=$1; export LOWMEM_FILE=$J/steps/meminfo LD_PRELOAD=$J/steps/lowmem.so; cd $WINEPREFIX/drive_c/MC7Demo && wine MiniCAD.exe; wineserver -w' mc $J > run.log 2>&1 &
echo $! > sandbox.pid
for i in $(seq 60); do sleep 1; xdotool search --name "^Initialization" >/dev/null 2>&1 && break; done; echo waited $i
sleep 2; import -window root shots/s0.png
