#!/bin/bash
# inside tools/box: hidden display (ME_DISPLAY, default 196) and a window manager
. "$(dirname "$0")/env.sh"; cd "$J"
if [ ! -S /tmp/.X11-unix/X$N ]; then
  setsid Xvfb :$N -screen 0 1280x960x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid
  sleep 2
  DISPLAY=:$N setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid
  sleep 1
fi
cat xvfb.pid openbox.pid
