#!/bin/bash
# stop.sh - ends this prefix's Wine; "all" ends the window manager and hidden display too
. ~/tmp/mtcad-learn/tools/env.sh
export -f box; export D WD WA PF; timeout 20 bash -c 'box /opt/wine-stable/bin/wineserver -k' >/dev/null 2>&1; sleep 1; rm -f app.pid
[ "$1" = all ] && { kill $(cat wm.pid) $(cat xvfb.pid); rm -f wm.pid xvfb.pid; }; true
