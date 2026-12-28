#!/bin/bash
# start the hidden display (once). pid goes to $PM_WORK/xvfb.pid
. "$(dirname "$0")/env.sh"
mkdir -p "$PM_WORK/shots"
if xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; then
    echo "display $DISPLAY already up (pid file: $(cat "$PM_WORK/xvfb.pid" 2>/dev/null))"; exit 0
fi
setsid Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp >"$PM_WORK/xvfb.log" 2>&1 < /dev/null &
echo $! > "$PM_WORK/xvfb.pid"
hidden_ready "$PM_DISPLAY"
