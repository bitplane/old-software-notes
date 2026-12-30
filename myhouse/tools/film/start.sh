#!/bin/bash
# in the box: start.sh  - hidden display :368 and a fresh myHouse demo
W=$(dirname "$(dirname "$(readlink -f "$0")")"); SHOP=${SHOP:?set SHOP to the workshop folder}
. $SHOP/shared/tools/hidden-display.sh
setsid Xvfb :368 -screen 0 1152x648x24 +extension GLX -nolisten tcp >$W/xvfb.log 2>&1 </dev/null & echo $! >$W/xvfb.pid
hidden_ready 368 || exit 1
DISPLAY=:368 setsid openbox >$W/openbox.log 2>&1 </dev/null & echo $! >$W/openbox.pid
export WINEPREFIX=$W/wp WINEDEBUG=-all WINEDLLOVERRIDES='winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml='
setsid timeout 7000 $SHOP/tools/sandbox --display 368 $W -- bash $W/t/session.sh >$W/session.log 2>&1 </dev/null & echo $! >$W/sandbox.pid
sleep 25
export DISPLAY=:368; xdotool search --name . getwindowname %@ 2>/dev/null | head; import -window root $W/shots/start.png
