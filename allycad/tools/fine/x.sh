#!/bin/bash
# in the box: hidden display :1361 and openbox; ids go to scripts/x.pids
W=~/work/allycad; S=$(readlink -f $W/shop)
xdpyinfo -display :1361 >/dev/null 2>&1 && { echo already up; exit; }
. $S/shared/tools/hidden-display.sh
setsid Xvfb :1361 -screen 0 1024x768x24 -nolisten tcp >$W/scripts/xvfb.log 2>&1 & echo "Xvfb $!" >$W/scripts/x.pids
hidden_ready 1361 || exit 1
DISPLAY=:1361 setsid openbox >$W/scripts/openbox.log 2>&1 & echo "openbox $!" >>$W/scripts/x.pids
