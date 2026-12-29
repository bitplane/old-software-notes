#!/bin/bash
# inside the box: start (or restart) the MiniCAD 7 demo. Optional argument: a drawing to open, as a Windows path.
export J=$HOME/work/minicad; cd $J
[ -f sandbox.pid ] && kill $(cat sandbox.pid) 2>/dev/null && sleep 5
bash steps/xstart.sh >/dev/null
export DISPLAY=:175 WINEPREFIX=$J/prefix WINEDEBUG=-all
[ -f steps/lowmem.so ] || gcc -shared -fPIC -O1 -o steps/lowmem.so steps/lowmem.c -ldl
SHOP=${SHOP:-$(cat steps/shop)}   # the workshop folder (the one with tools/sandbox)
setsid $SHOP/tools/sandbox --display 175 $J -- bash -c 'J=$1; shift; export LOWMEM_FILE=$J/steps/meminfo LD_PRELOAD=$J/steps/lowmem.so; cd $WINEPREFIX/drive_c/MC7Demo && wine MiniCAD.exe "$@"; wineserver -w' mc $J "$@" > run.log 2>&1 &
echo $! > sandbox.pid
sleep 30
xdotool mousemove 514 427; sleep 1; xdotool click 1; sleep 6   # OK on "no default printer"
W=$(xdotool search --name "^MiniCad DEMO" | head -1); xdotool windowsize $W 1018 735 windowmove $W 0 0; sleep 6
import -window root shots/start.png
