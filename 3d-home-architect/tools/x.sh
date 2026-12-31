#!/bin/bash
# start our own hidden display :$D
source ${OC_WORKSHOP:-$(cd "$(dirname "$0")/../../../../.." && pwd)}/shared/tools/hidden-display.sh
W=${OC_WORK:-~/work/3d-home-architect-11}
D=${OC_DISPLAY:-2732}
[ -e /tmp/.X11-unix/X$D ] && { echo "display :$D socket exists"; exit 1; }
setsid nohup Xvfb :$D -screen 0 1280x960x24 -nolisten tcp -extension GLX > $W/xvfb.log 2>&1 &
echo $! > $W/xvfb.pid
hidden_ready $D && echo "Xvfb pid $(cat $W/xvfb.pid)"
