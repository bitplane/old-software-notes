#!/bin/bash
# stop.sh WORK [all] - stops our Hatari by the id of its parent; "all" also our Xvfb
W=$1
[ -f $W/hatari.pid ] && kill $(cat $W/hatari.pid) 2>/dev/null; (cd "$W" && rm -f hatari.pid); sleep 1.5
if [ "${2:-}" = all ] && [ -f $W/xvfb.pid ]; then kill $(cat $W/xvfb.pid) 2>/dev/null; (cd "$W" && rm -f xvfb.pid); fi
