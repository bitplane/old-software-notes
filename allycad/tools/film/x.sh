#!/bin/bash
# in the box: hidden display :340 at 1280x720 with its picture in a file, and openbox
W=~/work/allycad; mkdir -p $W/fb
. $WORKSHOP/shared/tools/hidden-display.sh
xdpyinfo -display :340 >/dev/null 2>&1 && { echo up already; exit; }
setsid Xvfb :340 -screen 0 1280x720x24 -nolisten tcp -extension MIT-SHM -fbdir $W/fb >$W/scripts/xvfb.log 2>&1 & echo "Xvfb $!" >$W/scripts/x.pids
hidden_ready 340 || exit 1
DISPLAY=:340 setsid openbox >$W/scripts/openbox.log 2>&1 & echo "openbox $!" >>$W/scripts/x.pids
