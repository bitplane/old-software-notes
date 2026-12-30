#!/bin/bash
# tools/box bash W/scripts/start.sh   (SHOP = workshop folder)
W=$(cd "$(dirname "$0")/.." && pwd); N=384; SHOP=${SHOP:?set SHOP to the workshop folder}
export DISPLAY=:$N
if ! xdpyinfo >/dev/null 2>&1; then setsid Xvfb :$N -screen 0 1920x1080x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 2; fi
setsid $SHOP/tools/sandbox --display $N $W -- bash $W/scripts/wine.sh $1 >$W/wine.log 2>&1 </dev/null &
echo $! > $W/sandbox.pid
