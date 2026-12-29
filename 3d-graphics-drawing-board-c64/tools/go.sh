#!/bin/bash
# tools/box timeout 500 bash ~/work/3d-graphics-drawing-board-c64/e2/go.sh DISK SCRIPT   (display 126)
W=$HOME/work/3d-graphics-drawing-board-c64; D=126; cd $W/e2
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 3; }
LANG=C.UTF-8 ~/oldcad-data/tools/sandbox --display $D "$W" -- timeout ${T:-450} python3 -I $W/e2/vm.py "$1" "$2"
