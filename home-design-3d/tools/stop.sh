#!/bin/bash
# run in the box: stops only what start.sh started. "stop.sh all" stops the X server too.
. "$(dirname "$0")/env.sh"
kill $(cat $W/dosbox.pid) 2>/dev/null; sleep 2
[ "$1" = all ] && kill $(cat $W/xvfb.pid) 2>/dev/null; sleep 1
ps -eo pid,args | grep -E "dosbox.run.conf|Xvfb :$D " | grep -v grep
true
