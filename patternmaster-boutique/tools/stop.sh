#!/bin/bash
# stop this prefix's wine processes and, with "all", the hidden display too
. "$(dirname "$0")/env.sh"
wineserver -k 2>/dev/null
if [ "$1" = all ] && [ -f "$PM_WORK/xvfb.pid" ]; then
    pid=$(cat "$PM_WORK/xvfb.pid")
    grep -q Xvfb /proc/$pid/cmdline 2>/dev/null && kill "$pid"
    rm "$PM_WORK/xvfb.pid"
fi
