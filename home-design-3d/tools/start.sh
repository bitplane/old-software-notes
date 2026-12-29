#!/bin/bash
# tools/box bash $W/scripts5/start.sh   (opens the program once installed, Program Manager otherwise)
. "$(dirname "$0")/env.sh"; mkdir -p $W/shots
if ! [ -S /tmp/.X11-unix/X$D ]; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; fi
sed "s#/home/user/tmp/oc-try-home-design-3d#$W#g" "$(dirname "$0")/dosbox.conf" >$W/dosbox.run.conf
setsid $shop/tools/sandbox --display $D $W -- env SDL_AUDIODRIVER=dummy dosbox-x -fastlaunch -nomenu -conf $W/dosbox.run.conf >$W/dosbox.log 2>&1 &
echo $! >$W/dosbox.pid
# wait for Windows, then put the window at 0,0 and click once to capture the mouse
sleep ${HD3D_WAIT:-25}
id=$(xdotool search --name DOSBox | head -1); xdotool windowmove $id 0 0; sleep 1
xdotool mousemove 400 300; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1; sleep 0.5
