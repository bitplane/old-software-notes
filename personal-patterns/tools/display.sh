#!/bin/sh
# display.sh start|stop : the hidden X server :2530 and its window manager, stopped again by process id
W=$HOME/tmp/oc-try-personal-patterns
case $1 in
start)
  . "$HOME/tmp/oldcad-data/shared/tools/hidden-display.sh"
  if xdpyinfo -display :2530 >/dev/null 2>&1; then echo ":2530 is already up" >&2; exit 1; fi
  Xvfb :2530 -screen 0 1024x768x24 -nolisten tcp -extension GLX > "$W/xvfb.log" 2>&1 &
  echo $! > "$W/xvfb.pid"
  hidden_ready 2530 || exit 1
  DISPLAY=:2530 openbox > "$W/openbox.log" 2>&1 &
  echo $! > "$W/openbox.pid"
  ;;
stop) kill "$(cat "$W/openbox.pid")" "$(cat "$W/xvfb.pid")" ;;
*) echo "usage: display.sh start|stop" >&2; exit 1 ;;
esac
