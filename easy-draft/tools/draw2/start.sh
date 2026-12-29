#!/bin/bash
# start.sh FOLDER - hidden display :203 (in the box) and DOSBox-X in the sandbox, at C:\FOLDER
cd ~/work/easy-draft-data; . ./hidden-display.sh; export DISPLAY=:203
xdpyinfo >/dev/null 2>&1 || { setsid Xvfb :203 -screen 0 1440x960x24 >xvfb.log 2>&1 & echo $! > xvfb.pid; hidden_ready 203 || exit 1; }
[ -f dos.pid ] && kill $(cat dos.pid) 2>/dev/null && sleep 2
setsid ~/oldcad-data/tools/sandbox --display 203 $PWD -- timeout 3000 dosbox-x -conf $PWD/ed.conf -set "cpu cycles=fixed 25000" -c "mount c $PWD/c" -c "c:" -c "cd ${1:-T}" > dosbox.log 2>&1 &
echo $! > dos.pid
for i in $(seq 40); do w=$(xdotool search --onlyvisible --name DOS 2>/dev/null | head -1); [ -n "$w" ] && break; sleep .5; done
sleep 2; xdotool windowmove $w 0 0; xdotool windowfocus $w; sleep 1
