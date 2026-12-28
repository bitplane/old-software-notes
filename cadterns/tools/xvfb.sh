#!/bin/sh
# xvfb.sh - start the hidden display :$DISP and note its process id in $WORK/xvfb.pid
. "$(dirname "$(readlink -f "$0")")/env.sh"
mkdir -p "$WORK" "$WORK/shots"
setsid Xvfb ":$DISP" -screen 0 1024x768x24 -nolisten tcp -noreset > "$WORK/xvfb.log" 2>&1 < /dev/null &
hidden_ready "$DISP" || exit 1
tr -d " " < "/tmp/.X$DISP-lock" > "$WORK/xvfb.pid"   # the server's own id ($! is not it)
echo "display :$DISP ready, pid $(cat "$WORK/xvfb.pid")"
