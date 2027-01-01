#!/bin/bash
# stop.sh [all] : stop the sandbox (and with all, the window manager and X server), by saved process ids
W=~/work/personal-patterns
[ -f $W/sandbox.pid ] && kill "$(cat $W/sandbox.pid)" 2>/dev/null
sleep 2
if [ "$1" = all ]; then kill "$(cat $W/openbox.pid)" "$(cat $W/xvfb.pid)" 2>/dev/null; fi
true
