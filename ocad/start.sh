#!/bin/bash
# start.sh - display :535, window manager, OCAD in the sandbox; process numbers in pids
W=~/work/ocad; cd $W
[ -S /tmp/.X11-unix/X535 ] || { setsid Xvfb :535 -screen 0 1450x1000x24 -extension MIT-SHM -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 1; DISPLAY=:535 setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep .5; }
export WINEPREFIX=$W/box/pfx WINEDEBUG=-all
setsid "${SHOP:?set SHOP to the workshop folder}"/tools/sandbox --display 535 $W -- env FONTCONFIG_FILE=$W/box/fonts.conf bash -c 'wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /d N /f >/dev/null; wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v UseEGL /d N /f >/dev/null; exec wine explorer /desktop=cad,1024x768 "c:\\ocad6\\ocad.exe"' </dev/null >wine.log 2>&1 &
echo $! > sb.pid
for i in $(seq 80); do DISPLAY=:535 xdotool search --onlyvisible --name "Wine Desktop|cad" >/dev/null 2>&1 && break; sleep .5; done; sleep 4; s/settle 20
