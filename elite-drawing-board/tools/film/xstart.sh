#!/bin/bash
# start our hidden display (in the box)
source "$(dirname "$(readlink -f "$0")")/env.sh"
mkdir -p "$W/logs" "$W/shots"
if ! xdpyinfo -display ":$D" >/dev/null 2>&1; then
  setsid nice -n 0 Xvfb ":$D" -screen 0 1280x720x24 -extension MIT-SHM -nolisten tcp >"$W/logs/xvfb.log" 2>&1 &
  echo $! > "$W/logs/xvfb.pid"
fi
hidden_ready "$D"
if ! { p=$(cat "$W/logs/openbox.pid" 2>/dev/null); [ -n "$p" ] && grep -q openbox "/proc/$p/cmdline" 2>/dev/null; }; then
  DISPLAY=":$D" setsid openbox >"$W/logs/openbox.log" 2>&1 &
  echo $! > "$W/logs/openbox.pid"; sleep 1
fi
