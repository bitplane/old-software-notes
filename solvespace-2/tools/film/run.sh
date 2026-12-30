#!/bin/bash
# fresh program, then a take.  run.sh [take.py arguments]
W=${W:-~/work/solvespace-2}
bash $W/tools/stop.sh
n=1; while [ -e $W/frames-take$n ]; do n=$((n+1)); done     # earlier takes are kept
[ -e $W/frames ] && mv $W/frames $W/frames-take$n
[ -e $W/shots ] && mv $W/shots $W/shots-take$n
[ -e $W/wineprefix/drive_c/Shop/axleblock.slvs ] && mv $W/wineprefix/drive_c/Shop/axleblock.slvs $W/axleblock-take$n.slvs
mkdir -p $W/shots
timeout 250 bash $W/tools/start.sh > $W/start.log 2>&1 || { echo "start failed"; cat $W/start.log; exit 1; }
DISPLAY=:318 timeout 1500 python3 -I $W/tools/take.py $W "$@"
