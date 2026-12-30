#!/bin/bash
# tools/box bash .../s/start.sh : Xvfb :314 + openbox + FelixCAD
W=$(cd "$(dirname "$0")/.." && pwd); SHOP=${SHOP:?workshop root}; N=314
if ! DISPLAY=:$N timeout 5 xdotool getmouselocation >/dev/null 2>&1; then
  setsid timeout 14400 Xvfb :$N -screen 0 1280x720x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 2
  DISPLAY=:$N setsid timeout 14400 openbox >$W/openbox.log 2>&1 & echo $! > $W/openbox.pid; sleep 2
fi
setsid timeout 14400 $SHOP/tools/sandbox --display $N $W -- env W=$W sh $W/tools/run.sh >$W/wine.log 2>&1 < /dev/null &
echo $! > $W/sandbox.pid
for i in $(seq 1 60); do sleep 2; DISPLAY=:$N xdotool search --name FelixCAD >/dev/null 2>&1 && break; done
sleep 6
