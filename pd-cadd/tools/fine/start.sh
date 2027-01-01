#!/bin/bash
# run inside tools/box: starts Xvfb :480 (if needed) and PD CADD in the sandbox
W=~/work/pd-cadd
S=${WORKSHOP:?set WORKSHOP to the workshop folder}
export DISPLAY=:480
if ! xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :480 -nolisten tcp -extension GLX -screen 0 800x600x24 >$W/xvfb.log 2>&1 &
  echo $! > $W/xvfb.pid
  for i in $(seq 50); do xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
fi
setsid $S/tools/sandbox --display 480 $W -- bash -c "SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy exec dosbox-x -conf $W/tools/dosbox.conf -fastlaunch -nomenu -time-limit 14000 -c 'mount c $W/dos' -c 'config -securemode' -c 'c:' -c 'cd \PDC' -c PDC21A -c exit" >$W/dosbox.log 2>&1 &
echo $! > $W/dosbox.pid
for i in $(seq 60); do w=$(xdotool search --onlyvisible --name '^PD CADD - DOSBox' | tail -1); [ -n "$w" ] && break; sleep .5; done
sleep 4
xdotool windowmove $w 0 0 windowfocus $w
sleep .5
xdotool mousemove 300 200; sleep .3; xdotool mousemove 320 220; sleep .5
import -window $w $W/shots/start.png
echo win $w
