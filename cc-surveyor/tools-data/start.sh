#!/bin/bash
# start.sh [cycles] - hidden display :542 and DOSBox-X, C: = c/. Both keep running; their ids are in pids.
cd ~/work/cc-surveyor
export DISPLAY=:542
xdpyinfo >/dev/null 2>&1 || { setsid Xvfb :542 -screen 0 1440x960x24 >xvfb.log 2>&1 < /dev/null & echo $! > xvfb.pid; sleep 1; }
setsid $HOME/tmp/tools/sandbox --display 542 $PWD -- dosbox-x -conf $PWD/cc.conf -set "cpu cycles=fixed ${1:-25000}" -c "mount c $PWD/c" -c "c:" -c "cd \\cc" >dosbox.log 2>&1 < /dev/null &
echo $! > dosbox.pid
for i in $(seq 40); do w=$(xdotool search --onlyvisible --name DOS 2>/dev/null | head -1); [ -n "$w" ] && break; sleep 0.5; done
sleep 1; xdotool windowmove $w 0 0; xdotool windowfocus $w; sleep 1; echo window $w
