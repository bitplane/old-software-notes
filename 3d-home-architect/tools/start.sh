#!/bin/bash
# start.sh [seconds] - Windows 3.1 in DOSBox-X on display :$D, then capture the mouse
source ${OC_WORKSHOP:-$(cd "$(dirname "$0")/../../../../.." && pwd)}/shared/tools/hidden-display.sh
W=${OC_WORK:-~/work/3d-home-architect-11}
D=${OC_DISPLAY:-2732}
export DISPLAY=:$D
hidden_ready $D || exit 1
mkdir -p $W/home; cd $W
HOME=$W/home setsid nohup dosbox-x -conf $W/work.conf -fastlaunch -nomenu > $W/dosbox.log 2>&1 &
echo $! > $W/dosbox.pid; echo "dosbox pid $(cat $W/dosbox.pid)"
sleep ${1:-14}
xdotool mousemove 700 600 click 1
sleep 1
