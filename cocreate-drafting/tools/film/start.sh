#!/bin/bash
# inside tools/box: hidden display 329 (1280x720), openbox, ME10 in the sandbox.
T=$(cd "$(dirname "$0")" && pwd); . $T/env.sh; mkdir -p $J/shots; cd $J
if [ ! -S /tmp/.X11-unix/X$N ]; then
  setsid Xvfb :$N -screen 0 1280x720x24 -nolisten tcp -extension MIT-SHM -fbdir $J/fb >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid
  sleep 2
  setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid
  sleep 1
fi
export WINEPREFIX=$J/wine WINEARCH=win64 WINEDEBUG=-all
setsid $WORKSHOP/tools/sandbox --display $N $J -- bash -c 'cd "$HOME/.."; wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f; cd "$WINEPREFIX/drive_c/Program Files (x86)/CoCreate/ME10"; wine me10.exe; wineserver -w' >$J/run.log 2>&1 </dev/null &
echo $! >$J/run.pid
