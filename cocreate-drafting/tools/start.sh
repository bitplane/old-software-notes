#!/bin/bash
# inside tools/box: start ME10 in the sandbox (no network). GrabPointer=N or menu items do nothing.
T=$(cd "$(dirname "$0")" && pwd); . $T/env.sh; mkdir -p $J/shots
bash $T/x.sh
export WINEPREFIX=$J/wine WINEARCH=win64 WINEDEBUG=-all
setsid $WORKSHOP/tools/sandbox --display $N $J -- bash -c 'cd "$HOME/.."; wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f; cd "$WINEPREFIX/drive_c/Program Files (x86)/CoCreate/ME10"; wine me10.exe; wineserver -w' >$J/run.log 2>&1 </dev/null &
echo $! >$J/run.pid; cat $J/run.pid
