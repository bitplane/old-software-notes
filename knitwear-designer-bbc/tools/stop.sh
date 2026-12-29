#!/bin/bash
# stop b-em only; "stop.sh all" also stops the window manager and the X server
. "$(dirname "$0")/env.sh"
[ -f $W/bem.pid ] && kill $(cat $W/bem.pid) 2>/dev/null
[ "$1" = all ] && kill $(cat $W/openbox.pid) $(cat $W/xvfb.pid) 2>/dev/null
sleep 1; true
