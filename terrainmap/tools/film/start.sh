#!/bin/bash
# run in the box: tools/box bash .../tools/start.sh
W=~/work/terrainmap; [ -d $W ] || W=$(dirname $(dirname $(readlink -f $0)))
D=313
if ! xdpyinfo -display :$D >/dev/null 2>&1; then setsid Xvfb :$D -screen 0 960x540x24 -nolisten tcp -extension MIT-SHM >$W/pids/xvfb.log 2>&1 & echo $! > $W/pids/xvfb.pid; sleep 2; fi
[ -p $W/tools/fifo ] || mkfifo $W/tools/fifo
setsid timeout 5400 ${WORKSHOP:?set to the workshop folder}/tools/sandbox --display $D $W -- bash tools/inside.sh >$W/pids/sandbox.log 2>&1 &
echo $! > $W/pids/app.pid; echo started
