#!/bin/bash
SHOP=${SHOP:?set SHOP to the workshop folder}
# run inside tools/box: hidden display :114 and a fresh wine prefix with no links to any real folder
W=$HOME/work/myhouse
source $SHOP/shared/tools/hidden-display.sh
if ! xdpyinfo -display :114 >/dev/null 2>&1; then
  setsid Xvfb :114 -screen 0 1024x768x24 +extension GLX -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid
  hidden_ready 114 || exit 1
  DISPLAY=:114 setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid
fi
