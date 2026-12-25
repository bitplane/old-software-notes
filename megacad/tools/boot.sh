#!/bin/bash
# boot.sh - starts the hidden display, a window manager, and the box with one Wine session in it
. ~/tmp/megacad-learn/tools/env.sh; mkdir -p box/tmp shots
[ -S /tmp/.X11-unix/X461 ] || { nice setsid Xvfb :461 -screen 0 1024x768x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; }
hidden_ready 461 || exit 1
[ -f wm.pid ] && kill -0 $(cat wm.pid) 2>/dev/null || { nice setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; sleep 1; }
[ -f box/ready ] && [ -f box.pid ] && kill -0 $(cat box.pid) 2>/dev/null && { echo already up; exit; }
rm -f box/ready; export -f box; export D
setsid bash -c "box bash /box/init.sh" </dev/null >box.log 2>&1 & echo $! > box.pid
for i in $(seq 120); do [ -f box/ready ] && break; sleep 1; done; cat box/ready
