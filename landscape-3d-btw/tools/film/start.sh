#!/bin/bash
# run inside tools/box:  FILM_WORK=... WORKSHOP=... bash start.sh    (Xvfb :360 + DOSBox-X in the sandbox, no network)
W=$FILM_WORK
export DISPLAY=:360
if ! xdpyinfo >/dev/null 2>&1; then setsid nohup Xvfb :360 -screen 0 1280x960x24 -nolisten tcp -extension GLX -extension MIT-SHM > $W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 2; fi
sed "s#@W@#$W#g" $W/tools/dosbox.conf > $W/dosbox.run.conf
cd $W
setsid nohup bash -c '"$0" "$@"; exit $?' $WORKSHOP/tools/sandbox --display 360 $W -- dosbox-x -conf $W/dosbox.run.conf -fastlaunch -nomenu > $W/dosbox.log 2>&1 &
echo $! > $W/dosbox.pid
sleep 22
timeout 10 xdotool mousemove 640 480 click 1
echo 400 300 > $W/mouse.pos
