#!/bin/bash
# run in the box from the workshop folder: start.sh [WxH]
W=~/work/fast-plans; [ -d $W ] || W=$(dirname "$(dirname "$(readlink -f "$0")")")
W=$(dirname "$(dirname "$(readlink -f "$0")")"); SHOP=~/oldcad-data
. $SHOP/shared/tools/hidden-display.sh
setsid Xvfb :316 -screen 0 ${1:-1024x576}x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 </dev/null & echo $! >$W/xvfb.pid
hidden_ready 316 || exit 1
DISPLAY=:316 setsid openbox >$W/openbox.log 2>&1 </dev/null & echo $! >$W/openbox.pid
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all WINEDLLOVERRIDES='winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml='
setsid timeout 5400 $SHOP/tools/sandbox --display 316 $W -- bash $W/t/session.sh >$W/session.log 2>&1 </dev/null & echo $! >$W/sandbox.pid
sleep 14
export DISPLAY=:316; xdotool search --name . getwindowname %@ 2>/dev/null | head; import -window root $W/shots/start.png
