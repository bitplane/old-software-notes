#!/bin/sh
# xvfb.sh - start the hidden display :$DISP and note its process id in $WORK/work/xvfb.pid
. "$(dirname "$(readlink -f "$0")")/env.sh"
mkdir -p "$WORK/work" "$WORK/shots"
setsid Xvfb ":$DISP" -screen 0 1024x768x24 -nolisten tcp -noreset > "$WORK/work/xvfb.log" 2>&1 < /dev/null &
echo $! > "$WORK/work/xvfb.pid"; hidden_ready "$DISP" && echo "display :$DISP ready, pid $!"
