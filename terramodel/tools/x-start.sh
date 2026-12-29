#!/bin/bash
# run in the box: hidden display :145 with a window manager
S=${WORKSHOP:?set to the workshop folder}; W=$HOME/work/terramodel
[ -d $W ] || W=$HOME/work/terramodel
. $S/shared/tools/hidden-display.sh
if ! xdpyinfo -display :145 >/dev/null 2>&1; then
  setsid Xvfb :145 -screen 0 1280x960x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid
  hidden_ready 145
  DISPLAY=:145 setsid openbox >$W/openbox.log 2>&1 & echo $! > $W/openbox.pid
fi
